## Modern proof of the fluctuation formula (question 3; agent's text, not from the sources)
Let Z(b) = integral of e^{-bH} over phase space (or the trace), b = 1/(kT). Then U = <H> = -d ln Z/db and var H = d^2 ln Z/db^2 = -dU/db = k T^2 dU/dT = k T^2 C.
Assumptions: (1) the state is canonical (postulated, or derived from a bath limit); (2) Z is finite on an open interval of b, which allows differentiation under the integral; (3) external parameters fixed, so C is the heat capacity at those parameters. No large-system assumption is needed. Einstein's derivation (p. 359-360) is this proof with 2 kappa = k; the gaps are convergence and differentiation under the integral. A PhD-level reader can check it.
For cavity radiation U = a v T^4 gives var H = 4 k a v T^5, so var H = U^2 at v = 4k/(a T^3): Einstein's [361-c].

## Symbol map to Gibbs (question 4; Gibbs was not opened)
| Einstein | Modern | Gibbs variable (modulus Theta) |
|---|---|---|
| 2 kappa | k | - |
| 2 kappa T | kT | Theta |
| h = 1/(4 kappa T) | 1/(2kT) | 1/(2 Theta) |
| <eps^2> = 2 kappa T^2 dE-bar/dT | k T^2 C | Theta^2 dE-bar/dTheta |
The last cell is algebra from Einstein's formula. Whether Gibbs's chapter VII prints this form is for the task `gibbs`. Einstein's h is not Planck's h.

## Step 5 rows
**E:Einstein:R1: confirmed, with one correction.** Canonical distribution: 1902 p. 422, 1903 p. 176. Equipartition: 1902 p. 428 (1903 p. 178 treats one gas molecule, with the error 1/(4h)). Temperature and entropy: 1902 pp. 428, 432; 1903 pp. 176, 182. Second law as a statement about probable distributions: 1903 pp. 182-187, 1904 pp. 355-357, **not 1902**. "From the equations of motion" holds for 1902; 1903 replaces the equations of motion by any first-order system with an energy integral (pp. 170-171). "Einstein did not know Gibbs's book": confirmed as Einstein's statement of 1910 (Ann. 34, p. 176).
**E:Einstein:R2: confirmed.** kappa = R/2N and 6.5e-17: p. 359 (recomputed 6.492e-17 from R = 8.31e7, N = 6.4e23). Formula: p. 360. 0.42/T: p. 361 (recomputed 0.419). 0.293/T: p. 362, no source cited. The argument is an order-of-magnitude argument by the author's own words (p. 361).

## Ledger

### L35-E01
- claim: Einstein's first paper is signed "Bern, Juni 1902", was received on 26 June 1902 and was issued on 18 September 1902.
- class: date
- source: A. Einstein, "Kinetische Theorie des Wärmegleichgewichtes und des zweiten Hauptsatzes der Thermodynamik", Ann. d. Phys. (4) 9, 1902, pp. 417, 433; first printing.
- type: D
- quote: "(Eingegangen 26. Juni 1902.)"; cover: "(Ausgegeben am 18. September 1902.)"
- translation: "(Received 26 June 1902.)"; "(Issued 18 September 1902.)"
- edition opened: https://archive.org/details/sim_annalen-der-physik_1902_9_2 , n188 and n0, IMG
- limits: none

### L35-E02
- claim: The 1902 paper assumes that the energy, or a function of it, is the only quantity of the single system that does not change with time.
- class: content of a paper
- source: as L35-E01, p. 418.
- type: D
- quote: "Wir machen die Voraussetzung, dass ausser der Energie E = L + V_a + V_i oder einer Function dieser Grösse, für das einzelne System keine Function der Zustandsvariabeln p und q allein vorhanden sei, welche mit der Zeit sich nicht ändert"
- translation: "We make the assumption that, apart from the energy or a function of it, there is for the single system no function of the state variables p and q alone that does not change with time."
- edition opened: same, n173, IMG
- limits: the paper shows only one direction of the equivalence that it states (gap G1)

### L35-E03
- claim: The 1903 paper states that it derives the foundations of the theory of heat without the kinetic theory.
- class: content of a paper
- source: A. Einstein, "Eine Theorie der Grundlagen der Thermodynamik", Ann. d. Phys. (4) 11, 1903, p. 170; first printing.
- type: D
- quote: "Es drängt sich nun naturgemäß die Frage auf, ob die kinetische Theorie auch wirklich notwendig ist, um jene Fundamente der Wärmetheorie herleiten zu können, oder ob vielleicht bereits Voraussetzungen allgemeinerer Art dazu genügen können."
- translation: "The question now naturally arises whether the kinetic theory is really necessary to derive those foundations of the theory of heat, or whether assumptions of a more general kind may already suffice."
- edition opened: https://archive.org/details/sim_annalen-der-physik_1903_11_1 , n177, IMG
- limits: none

### L35-E04
- claim: The 1903 paper was received on 26 January 1903 and issued on 16 April 1903.
- class: date
- source: as L35-E03, p. 187 and cover.
- type: D
- quote: "Bern, Januar 1903." "(Eingegangen 26. Januar 1903.)"; cover: "(Ausgegeben am 16. April 1903.)"
- translation: "Bern, January 1903. (Received 26 January 1903.)"; "(Issued 16 April 1903.)"
- edition opened: same, n194 and n0, IMG
- limits: none

### L35-E05
- claim: The irreversibility result of 1903 rests on the assumption that more probable distributions always follow less probable ones.
- class: content of a paper
- source: as L35-E03, p. 184.
- type: D
- quote: "wir werden anzunehmen haben, daß immer wahrscheinlichere Zustandsverteilungen auf unwahrscheinliche folgen werden, d. h. daß W stets zunimmt, bis die Zustandsverteilung konstant und W ein Maximum geworden ist."
- translation: "we shall have to assume that more probable state distributions will always follow improbable ones, that is, that W always increases until the distribution has become constant and W a maximum."
- edition opened: same, n191, IMG
- limits: the exact (fine-grained) integral is constant in time; the paper does not say this (agent's inference)

### L35-E06
- claim: The 1904 paper is signed 27 March 1904, was received on 29 March and issued on 2 June 1904.
- class: date
- source: A. Einstein, "Zur allgemeinen molekularen Theorie der Wärme", Ann. d. Phys. (4) 14, 1904, p. 362 and cover; first printing.
- type: D
- quote: "Bern, den 27. März 1904." "(Eingegangen 29. März 1904.)"; cover: "(Ausgegeben am 2. Juni 1904.)"
- translation: "Bern, 27 March 1904. (Received 29 March 1904.)"; "(Issued 2 June 1904.)"
- edition opened: https://archive.org/details/sim_annalen-der-physik_1904_14_2 , n157 and n0, IMG
- limits: none

### L35-E07
- claim: Einstein names the deviation of the energy from its mean the "Energieschwankung" and shows that its mean square is 2 kappa T^2 dE-bar/dT.
- class: content of a paper
- source: as L35-E06, p. 360.
- type: D
- quote: "Im allgemeinen unterscheidet sich der Momentanwert E der Energie von Ē um eine gewisse Größe, welche wir „Energieschwankung" nennen"
- translation: "In general the instantaneous value E of the energy differs from its mean by a certain quantity, which we call 'energy fluctuation'."
- edition opened: same, n155, IMG
- limits: none

### L35-E08
- claim: Einstein sets 2 kappa equal to R divided by the number of molecules in a gram-equivalent and obtains kappa = 6.5e-17 with O. E. Meyer's number 6.4e23.
- class: content of a paper
- source: as L35-E06, p. 359.
- type: D
- quote: "Setzt man mit O. E. Meyer N = 6,4.10^23, so erhält man κ = 6,5.10^-17."
- translation: "Setting with O. E. Meyer N = 6.4e23, one obtains kappa = 6.5e-17."
- edition opened: same, n154, IMG
- limits: Meyer's work was not opened and is not cited by title

### L35-E09
- claim: Einstein obtains the size 0.42/T for a radiation space whose energy fluctuation equals its energy, and sets it beside the measured 0.293/T.
- class: content of a paper
- source: as L35-E06, pp. 361-362.
- type: D
- quote: "Man sieht, daß sowohl die Art der Abhängigkeit von der Temperatur als auch die Größenordnung von λ_m mittels der allgemeinen molekularen Theorie der Wärme richtig bestimmt werden kann"
- translation: "One sees that both the kind of dependence on temperature and the order of magnitude of lambda_m can be correctly determined by the general molecular theory of heat."
- edition opened: same, n156-n157, IMG
- limits: the author doubts that a radiation space is a system of the assumed kind (p. 361)

### L35-E10
- claim: Paul Hertz wrote in 1910 that Einstein's assumption about the succession of probable distributions has no evidence and needs proof.
- class: judgement in print
- source: P. Hertz, "Über die mechanischen Grundlagen der Thermodynamik", Ann. d. Phys. (4) 33, 1910, p. 552; first printing.
- type: D
- quote: "Wenn man wie Einstein annimmt, daß wahrscheinlichere Verteilungen auf unwahrscheinlichere folgen, führt man damit eine besondere Annahme ein, die keinerlei Evidenz besitzt und durchaus des Beweises bedarf."
- translation: "If one assumes, as Einstein does, that more probable distributions follow less probable ones, one introduces a special assumption that has no evidence at all and certainly needs proof."
- edition opened: https://archive.org/details/sim_annalen-der-physik_1910_33_13 , n115, IMG
- limits: Hertz holds that Gibbs has given the proof; the Ehrenfests dispute that proof

### L35-E11
- claim: Einstein stated in print that the two points of Hertz had been settled in an oral discussion between them.
- class: tie
- source: A. Einstein, "Bemerkungen zu den P. Hertzschen Arbeiten", Ann. d. Phys. (4) 34, 1911, p. 175; first printing.
- type: D
- quote: "daß das hier Gesagte das Resultat einer mündlichen Besprechung mit Hrn. Hertz ist, in welcher wir uns über die beiden in Betracht kommenden Punkte vollkommen geeinigt haben."
- translation: "that what is said here is the result of an oral discussion with Mr Hertz, in which we came to complete agreement on the two points concerned."
- edition opened: https://archive.org/details/sim_annalen-der-physik_1911_34_1 , n186, IMG
- limits: one side's statement; place and date of the discussion not given

### L35-E12
- claim: Einstein wrote in October 1910 that knowledge of Gibbs's book would have kept them from publishing the earlier papers, apart from a few points.
- class: judgement in print
- source: as L35-E11, p. 176.
- type: R
- quote: "Wenn mir das Gibbssche Buch damals bekannt gewesen wäre, hätte ich jene Arbeiten überhaupt nicht publiziert, sondern mich auf die Behandlung einiger weniger Punkte beschränkt."
- translation: "If Gibbs's book had been known to me at that time, I would not have published those papers at all, but would have confined myself to the treatment of some few points."
- edition opened: same, n187, IMG
- limits: a statement six to eight years after the papers; signed "Zürich, Oktober 1910", received 30 November 1910

### L35-E13
- claim: The Ehrenfests describe Einstein's papers of 1902 and 1903 as using the ergodic hypothesis and microcanonical and canonical ensembles.
- class: use of work
- source: P. and T. Ehrenfest, Encykl. math. Wiss. IV 2, ii, art. 32, p. 72; first printing.
- type: D
- quote: "Das ist nun auch die Art, in der Einstein in zwei Arbeiten über die „kinetische Theorie des Wärmegleichgewichtes und des II. H. S. der Thermodynamik" (1902, 1903) [1, 2] von der Ergodenhypothese, von mikrokanonischen und kanonischen Scharen Gebrauch macht."
- translation: "This is also the way in which Einstein, in two papers on the 'kinetic theory of thermal equilibrium and of the second law of thermodynamics' (1902, 1903), makes use of the ergodic hypothesis and of microcanonical and canonical ensembles."
- edition opened: https://archive.org/details/p4encyklopdieder04akaduoft , n861, IMG
- limits: the title given belongs to the 1902 paper only; Einstein does not use the word "ergodic"

### L35-E14
- claim: The Ehrenfests object that Gibbs's analysis of the approach to equilibrium uses the word "density" now for the fine and now for the coarse density.
- class: judgement in print
- source: as L35-E13, pp. 61-62.
- type: D
- quote: "sie benützt die Bezeichnung „Dichte" schwankend im Sinne von ρ und P"
- translation: "it uses the term 'density' waveringly in the sense of rho and of P."
- edition opened: same, n850-n851, IMG
- limits: Hertz (1910, p. 552) holds Gibbs's proof correct

## Episode proposals
1. **Bern, June 1902 to April 1903.** Act: paper signed "Bern, Juni 1902", received 26 June 1902 (L35-E01). Work: canonical law and equipartition from one integral (1902 pp. 418-428). Consequence: a second paper, received 26 January 1903, that removes mechanics and asks whether the kinetic theory is needed (L35-E03, E04). No motive beyond the quoted question.
2. **March to June 1904.** Act: paper signed 27 March 1904, received 29 March (L35-E06). Work: the constant kappa, the fluctuation formula, the radiation estimate (pp. 359-362; L35-E07 to E09). Consequence: issued 2 June 1904. A later use of the fluctuation method was not checked in this task.
3. **1910.** Act: Hertz's two parts received 25 May 1910 and issued August and September (OCR). Work: criticism of two places (pp. 247-248, 552). Consequence: an oral discussion, then Einstein's note signed Zürich, October 1910, which grants one point and states a preference for Gibbs's way (L35-E10 to E12).

## Not found, not opened, not legible
- Not opened: Boltzmann, Gastheorie II (sections 32-37; 33, 34, 42); O. E. Meyer; Gibbs (task `gibbs`); Kroó 1911; Ehrenfest 1906, 1907; Zermelo 1906; Lorentz; any modern edition of Einstein's papers; any letter of Einstein.
- Not given in the source: a source for lambda_m = 0.293/T, for c = 7.06e-15 and for R.
- Not read on the image: Hertz outside pp. 225-227, 247-248, 274, 551-552; Ehrenfest pp. 59, 63-69, 75-76, 80-89 (machine text searched in part).
- Not checked: the print year of the Ehrenfest fascicle.
- No document of a tie between Gibbs and Einstein appeared in the texts read. No separate search for one was made.
- No page was illegible.

## Sites and tools
archive.org (search, page images, djvu text, page-number files); no request was refused. User-Agent `research-script/1.0`. Python with Pillow for crops. Check script: `code/ch35/step6-checks/einstein/check_einstein.py` (standard library, under 1 s, last line PASS).
