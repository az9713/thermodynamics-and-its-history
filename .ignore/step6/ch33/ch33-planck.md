STATUS: COMPLETE

# Chapter 33, source report: Planck on radiation (Berlin communications 1-5, Annalen 1900, Boltzmann's replies)

Access marks: IMG = read on the page image; OCR = machine text only; reprint is named as such. Scripts: code/ch33/step6-checks/planck/ (constants.py, entropy.py, reversal.py, resonator.py), all end in PASS.

## 1. Summary for the main agent

**Sequence.** Comm. 1 (4 Feb 1897, pp. 57-68): conjecture that a resonator without friction acts one-sidedly on radiation; equations only, no proof, no entropy. Boltzmann I (17 June 1897): Maxwell's equations are time-reversible; the one-sidedness comes from the chosen initial state. Comm. 2 (8 July 1897): Planck answers by name; reversal is a singular case that his regularity condition excludes. Boltzmann II (18 Nov 1897): that condition proves nothing. Comm. 3 (16 Dec 1897, pp. 1122-1145): spherical cavity; claims reversal "absolutely excluded" (p. 1139). Boltzmann III (3 March 1898): Planck reversed the wrong quantity; the true reverse satisfies all his equations (script reversal.py confirms this). Comm. 4 (7 July 1898, pp. 449-476): Planck concedes by name, "in seiner allgemeinen Form falsch" (p. 475), and introduces "natural radiation" (p. 469) as a hypothesis; an entropy for one special system. Comm. 5 (18 May 1899, pp. 440-480): any cavity; entropy S = -(U/(aν)) log(U/(ebν)); Wien's distribution; a, b, natural units; claims that Wien's law follows necessarily (p. 477). Annalen 1 (received 7 Nov 1899, pp. 69-122): revised account; credits an oral remark of Boltzmann (p. 88). Annalen 1, 719-737 (signed March 1900): retracts that the second law alone fixes the entropy; new argument with n resonators. 19 October 1900: doubts its premise.

**For chapters 34 and 36.** u_ν = (8πν²/c³)U. Planck's route and a modern proof with stated assumptions are in Q1. Planck prints it as 𝔎 = ν²U/c² and 𝔲 = 8π𝔎/c; I saw no page with the one-line modern form.

**Flags against the usual statement, step 5 and the chapter entry.**
1. Planck did not "prove irreversibility" in 1897. The 1897 proof was withdrawn in 1898. The later proof rests on a hypothesis assumed for all times.
2. The dispute is a tie in print in both directions. Step 5 had not seen Planck's answers: they are comm. 2 and comm. 4 § 26.
3. New direct contact: an oral remark of Boltzmann to Planck, printed in a paper received on 7 November 1899 (Ann. 1, p. 88). That it came after 18 May 1899 is an inference. No place or date is printed.
4. Planck himself likens natural radiation to Boltzmann's "molecular disorder" (Ann. 1, p. 75).
5. The claim of necessity of Wien's law has three stages (May 1899, March 1900, October 1900), not one claim and one withdrawal (row R4 corrected).
6. Gap located: the n-resonator step requires the same function f for n resonators as for one. That premise, not the second law, gives f ∝ 1/U.
7. b = 6.885e-27 confirmed (inputs give 6.8867e-27: rounding). Planck's b is the later h, not Wien's displacement constant.
8. Boltzmann I in the first printing spells "Consequenzen"; the step 5 quote has the reprint's "Konsequenzen".
9. Boltzmann III was read only in the 1909 reprint.

## 2. Heads

| paper | journal, pages | dates as printed | scan item | image index | tested on |
|---|---|---|---|---|---|
| Planck comm. 1 | Sitzungsber. 1897, 57-68 | session 4 Feb | sitzungsberichte1897deutsch | page + 17 | pp. 57, 58 |
| Boltzmann I, "Über irreversible Strahlungsvorgänge" | same, 660-662 | session 17 June, issued 24 June | sitzungsberichte1897deutsch | page + 29 | pp. 660, 661 |
| Planck comm. 2 | Sitzungsber. 1897, 715-717 | session 8 July | sitzungsberichte1897deut | page - 677 | pp. 715-717 |
| Boltzmann II | same, 1016-1018 | session 18 Nov | sitzungsberichte1897deut | page - 669 | pp. 1016, 1018 |
| Planck comm. 3 | same, 1122-1145 | session 16 Dec | sitzungsberichte1897deut | page - 669 | pp. 1125, 1139 |
| Boltzmann III, "Über vermeintlich irreversible Strahlungsvorgänge" | Berl. Ber. 1898, 182-187; read in WA 3 (1909), 622-628 | session 3 March | wissenschaftliche-abhandlungen | n641-n647 | pp. 622, 628 |
| Planck comm. 4 | Sitzungsber. 1898, 449-476 | session 7 July | sitzungsberichte1898deut | page - 435 | pp. 450, 468, 475 |
| Planck comm. 5 | Sitzungsber. 1899, 440-480 | session 18 May, issued 1 June | sitzungsberichte1899deutsch | page + 57 | pp. 478-480 |
| Planck, journal version | Ann. Phys. (4) 1, 69-122 (1900) | received 7 Nov 1899 | sim_annalen-der-physik_1900_1_1 | page + 12 | pp. 69, 88, 122 |
| Planck P6 | Ann. Phys. (4) 1, 719-737 | signed March 1900, received 22 March 1900 | sim_annalen-der-physik_1900_1_4 | page - 621 | pp. 719, 729-733 |
| Planck P7 | Verh. D. Phys. Ges. 2, 202-204 | presented 19 Oct 1900 | verhandlungende01goog | page + 10 | pp. 202, 203 |

Scan URLs: https://archive.org/details/ followed by the item name. Dates not listed (receipt, issue) are not printed on the pages read.

## 3. Symbols (comm. 5 and the Annalen papers)

| symbol | meaning in the paper | unit | first page | modern |
|---|---|---|---|---|
| f(t) | electric moment of the resonator dipole | esu cm | 441 | p(t) |
| Z | component of the exciting electric field along the resonator | esu | 441 | E_z |
| ν (ν0) | frequency, cycles per second | 1/s | 441 | ν |
| σ | logarithmic decrement of the amplitude | 1 | 441 | γ/(2ν) |
| U | energy of the resonator | erg | 441 | U |
| 𝔍_ν | intensity of the exciting vibration (spectrum of Z²) | esu² s | 449-451 | S_E(ν) |
| 𝔎 | intensity of one linearly polarised ray, per frequency | erg cm^-2 per steradian | 455-460 | B_ν/2 |
| K | total intensity in one direction | erg cm^-2 s^-1 sr^-1 | 456 | B |
| u, 𝔲 | energy density; per unit frequency | erg cm^-3; erg s cm^-3 | 457; 471 | u; u_ν |
| E_λ | total unpolarised intensity per wavelength | erg cm^-3 s^-1 sr^-1 | 475 | B_λ |
| S; 𝔏, L | entropy of a resonator; entropy radiation | erg/°C | 465-466 | S |
| ϑ | temperature (absolute) | °C | 470 | T |
| a | universal constant in the entropy | s °C | 465 | h/k |
| b | universal constant in the entropy | erg s | 465 | h |
| Communications 3-4: F, φ(t), f(t), T | field potential, incoming-wave function, dipole moment, 2R/c | | 1135-1137 | |

## 4. Page map and 5. chains

The page map and the chains are in the sections below: communications 1-4 (sheets), the dispute, natural radiation and the journal version, Q1, communication 5 (page by page), P6 (section by section, with the gap), P7, constants.

Chain of the main result of comm. 5: resonator (1) -> natural radiation -> (22) -> (34)/(49) -> entropy (41), postulated -> entropy increase § 18 -> equilibrium (50) gives 1/ϑ = dS/dU -> (51)-(55) Wien's distribution. A PhD reader can check every step except two: (41) is chosen, not derived; necessity is inferred from a failed search. A modern proof must add a probability model of the field and the limit σ -> 0; no proof of necessity can exist from these premises, since other entropy functions also satisfy the second law (P6 p. 730).

## 6. Inputs from other persons

G. Kirchhoff (cavity theorem, comm. 5 p. 472 ff.); L. Boltzmann (T^4 law 1884, p. 474-475; molecular disorder, Ann. p. 75; oral remark, Ann. p. 88); W. Wien (Wied. Ann. 52, 133, 1894: comm. 5 p. 472; distribution law Wied. Ann. 58, 662, 1896: p. 475); F. Paschen (Wied. Ann. 60, 662, 1897; with H. Wanner, Berl. Ber. 12 Jan 1899; constant 14455, Berl. Ber. 27 April 1899); O. Lummer and E. Pringsheim (T^4, Wied. Ann. 63, 395, 1897; Verh. DPG 3 Feb 1899); F. Kurlbaum (Wied. Ann. 65, 754, 1898); F. Richarz and O. Krigar-Menzel (gravitation constant, 1898); E. Wiedemann (temperature of radiation, 1888, footnote); E. Zermelo (comm. 1 footnote); Thiesen (rival formula, P6 pp. 719, 731). Classes: Boltzmann = tie; all others = use of work.

## Communications 1 to 4: heads and sheets

All: Max Planck, "Über irreversible Strahlungsvorgänge", Sitzungsber. Preuss. Akad. Berlin; first printing; scans on archive.org. "Session" is the date of the class meeting. Issue dates were not recorded from these scans.

| No. | session | pages | scan item, image index | IMG pages |
|---|---|---|---|---|
| 1 | 4 Feb. 1897 | 57-68 | sitzungsberichte1897deutsch, n74-n85 (p.57 = n74) | 57, 58 |
| 2 | 8 July 1897 | 715-717 | sitzungsberichte1897deut, n38-n40 | all |
| 3 | 16 Dec. 1897 | 1122-1145 | sitzungsberichte1897deut, n453-n476 (p.1122 = n453) | 1125, 1135, 1139 |
| 4 | 7 July 1898 | 449-476 | sitzungsberichte1898deut, n14-n41 (p = K+435) | 450, 468, 469, 475, 476 |

Comm. 1. p. 57: the task is to derive one-sided changes from conservative actions; § 2: not yet solved in a single case. p. 58: kinetic gas theory gives no one-sidedness because states recur (footnote: Zermelo 1896, Boltzmann 1896-97). p. 58, § 3: "Einen lediglich aus conservativen Wirkungen bestehenden und dennoch einseitig verlaufenden Vorgang glaube ich erblicken zu müssen in den Wirkungen, welche ein ohne inneren Reibungs- oder Leitungswiderstand schwingender Resonator auf die ihn erregende Welle ausübt." Same page: the empty mirror cavity is exactly reversible, so no stationary state is reached. pp. 60-68 (OCR): expectation that the resonator evens out intensity and colour (flywheel comparison, p. 60); resonator equation (1), (6); Fourier solution (11)-(23); the wave after the resonator, (24)-(33). p. 68: further conclusions are announced for a second communication. No entropy function and no proof of one-sidedness is in this paper.

Comm. 2. Answer to Boltzmann (section "The dispute" below).

Comm. 3. p. 1123 (OCR): Planck calls the claim of comm. 1 a "Vermuthung" and lists three properties an irreversible process must have: no direct reversal; no return to an earlier state; a stationary state after long times. Special case: spherical waves, resonator at the centre of a mirror sphere. §§ 1-7 fields and the empty sphere; §§ 8-16 with resonator: (18)-(24), solution (26)-(27), § 12 reversal (p. 1139, later withdrawn), §§ 13-16 roots and smoothing of intensity "for waves not tuned to the system". p. 1125 (IMG): the processes have all essential properties of irreversible processes if certain special cases are excluded; the same is made "probable" for any cavity and many resonators.

Comm. 4. Introduction p. 449-450: irreversibility needs (a) a mathematical rule that excludes the special radiations and (b) "die physikalische Hypothese" that natural processes always obey it. Sections: spectral intensity for variable radiation; resonator equation; §§ 22-23 natural radiation, (69), (70) U = I_0 - (dI_0/dt)/(2σν_0), (74) wave after the resonator; § 23 p. 471 (OCR): intensity fluctuations behind the resonator are smaller than before it; § 24 p. 471-473 (OCR): an "entropy" of the sphere-and-resonator system, dS_total/dt > 0, valid only for this special system ("ohne jedoch damit derselben Function für allgemeinere Strahlungsvorgänge irgend eine Bedeutung zuschreiben zu wollen", p. 471); § 25 p. 473-475 (OCR): the integral equations cannot satisfy (69) for all times, so the hypothesis must rest on finer properties of the radiating centres; § 26 the concession to Boltzmann (IMG).

Gap in comm. 4 as an argument: (69) is assumed for all times; § 25 shows that the solution used cannot keep it for all times. Planck states this and answers that the integral solution holds only for limited times. An exact theory needs a statement about which fields keep the decorrelation, which the print does not give.
## The dispute, Berlin Academy 1897-98 (Boltzmann's three notes, Planck's two answers by name)

Scans: B-I sitzungsberichte1897deutsch n689-n691 (pp. 660-662; n689 and n690 IMG, n691 OCR); P-2 sitzungsberichte1897deut n38-n40 (pp. 715-717, IMG all three); B-II same volume n347-n349 (pp. 1016-1018; 1016 and 1018 IMG, 1017 OCR); P-3 same volume pp. 1122-1145 (n453 ff.; p. 1135 = n466 and p. 1139 = n470 IMG); B-III wissenschaftliche-abhandlungen n641-n647 = WA 3 pp. 622-628, no. 127 (n641, n647 IMG, rest OCR) REPRINT (1909): the first half-year 1898 of the Sitzungsberichte was not found on archive.org (advancedsearch identifier:sitzungsberichte1898* gives 3 items, none for Jan.-June of the Prussian Academy); P-4 sitzungsberichte1898deut (§ 26 pp. 475-476 = n40-n41, IMG).

Sequence (dates as printed):
1. 4 Feb. 1897, Planck, comm. 1 (pp. 57-68). p. 58 (IMG): a resonator without resistance in a mirror cavity is "ein lediglich aus conservativen Wirkungen bestehenden und dennoch einseitig verlaufenden Vorgang" (the wording "glaube ich erblicken zu müssen"); The footnote of p. 58 (IMG) cites Zermelo and Boltzmann 1896-97.
2. 17 June 1897 (issued 24 June), Boltzmann I. p. 660: "Den Consequenzen aber, welche er daraus für die Erklärung oder schematische Darstellung irreversibler Vorgänge zieht, kann ich nicht beipflichten." OBJECTION 1: Maxwell's equations with resonators without Joule heat stay satisfied if time and all magnetic quantities are reversed; a conducting resonator is only part of the mirror boundary. p. 661: "Alle Einseitigkeiten, welche Hr. Planck in der Wirkung der Resonatoren findet, rühren also daher, dass er einseitige Anfangsbedingungen wählt." Analogy: a fixed sphere hit by parallel small balls. p. 662 (OCR): no entropy expression and no proof of one-sidedness is given; only a specially chosen excitation.
3. 8 July 1897, Planck, comm. 2 (pp. 715-717). p. 715: "Hr. L. Boltzmann einen Aufsatz vorgelegt, in welchem er die Schlussfolgerungen ... für unzulässig erklärt. Im Folgenden beabsichtige ich klarzustellen, dass es sich hiebei nur um eine missverständliche Deutung der von mir entwickelten Theorie handelt." ANSWER: the exciting primary wave at the resonator is assumed finite and continuous at all times; reversal turns the emitted spherical wave into a primary wave that is unbounded there. p. 716: "Der Boltzmann'sche Einwand bezieht sich also auf einen singulären Fall, der in meiner Theorie von vorneherein ausdrücklich ausgeschlossen ist". p. 717: F = f(t - r/c)/r + g(t + r/c)/r, the regularity condition makes g = 0: "Dieser Satz bildet in gewissem Sinne den Kernpunkt meiner Theorie". Ends: his way offers more prospect than the view "welche die Bedingungen der Irreversibilität ausschliesslich in den Anfangszustand der Welt verlegt."
4. 18 Nov. 1897, Boltzmann II (pp. 1016-1018). p. 1016: the scattering calculations are correct ("deren Richtigkeit ich niemals in Zweifel gezogen habe"); but with Planck's kind of side condition one gets irreversibility in mechanics too. p. 1017 (OCR): in a closed mirror cavity the reverse is always possible; "Nur darf man diese Sätze nicht so auffassen, als ob Hr. Planck einen Grund für seine Ansicht angeführt hätte." p. 1018: OBJECTION 2 in three points: (1) conducting resonators are part of the wall, so they cannot create irreversibility; (2) mechanical models of the ether exist mathematically, so Planck's claim would refute Poincaré; (3) "Ebenso wie in der Gastheorie könnte man auch bei der Strahlung einen wahrscheinlichsten Zustand bestimmen ... Doch kann die Unmöglichkeit hievon bei der Strahlung so wenig wie in der Gastheorie bewiesen werden."
5. 16 Dec. 1897, Planck, comm. 3 (pp. 1122-1145): resonator at the centre of a spherical mirror cavity. Boltzmann is NOT named (machine text searched with several spellings, pp. 1122-1145). p. 1135: F = [φ(t - r/c) - φ(t + r/c)]/r + f(t - r/c)/r, (19)-(20). (24): φ(t + T) - φ(t) = f(t), T = 2R/c (p. 1137, OCR). § 12, p. 1139 (IMG): "eine Umkehrung des hier behandelten Strahlungsvorgangs absolut ausgeschlossen ist." p. 1125 (IMG): the processes "thatsächlich alle wesentlichen Eigenschaften irreversibler Processe besitzen, vorausgesetzt, dass man gewisse specielle Fälle ausschliesst."
6. 3 March 1898, Boltzmann III, "Über vermeintlich irreversible Strahlungsvorgänge" (Berl. Ber. 1898, pp. 182-187; read in WA 3, 622-628). OBJECTION 3: p. 622 "Daß er aber aus seinen Formeln die Irreversibilität des betreffenden Vorganges ableiten zu können glaubt, scheint mir auf einem Versehen zu beruhen". Planck reversed the exciting force; the true reverse is f_u(t) = f(-t), φ_u(t) = -φ(-t) - f(-t), which satisfies all his equations. p. 628 example: a resonator that rings down into a medium at rest; reversed, waves run in and excite it.
7. 7 July 1898, Planck, comm. 4, § 26 (pp. 475-476, IMG). THE CONCESSION: "Diese Bedingung ist jedoch, — worauf Hr. L. Boltzmann inzwischen hingewiesen hat — für die Umkehrung unwesentlich ... Aus diesem Grunde ist der an die Nichterfüllbarkeit einer unwesentlichen Bedingung geknüpfte Beweis der Unmöglichkeit lückenhaft und dem entsprechend auch der am Eingang dieses Paragraphen citirte Satz in seiner allgemeinen Form falsch." p. 476: f_u(t) = f(-t), φ_u(t) = -φ(-t) - f(-t): "Es gibt also in der That zu jedem Strahlungsvorgang einen correspondirenden, der die vollständige Umkehrung desselben vorstellt." New statement: if a resonator is excited at some time by natural radiation of variable intensity, the reverse process is excluded for all later times "so lange die erregende Welle die Eigenschaften der natürlichen Strahlung behält".

Check (reversal.py, PASS): Boltzmann's pair satisfies (24) and gives F_u(t,r) = F(-t,r); Planck's pair φ_u(t) = -φ(-t) of December 1897 does not satisfy (24).

What Planck changed: (a) he dropped the absolute exclusion of reversal; (b) he moved irreversibility from the equations plus a regularity condition to the added hypothesis of natural radiation (comm. 4, § 22); (c) he kept: no change of the rest of comm. 3 ("Im Übrigen wird dadurch aber keine Änderung der Darstellung bedingt").
Boltzmann's point 3 of Nov. 1897 (most probable state, disorder) is close to what natural radiation became; no print read says that Planck took it from that point (inference only; do not state it).
Verdict on the class: tie, in print in two directions by name (B -> P three times; P -> B in comm. 2 and comm. 4). No letter seen on this subject by this task. Contact outside the prints: the oral remark of Ann. 1, p. 88 (section "Natural radiation"); Planck recalls a private correspondence (REPORT 37.1, type R).
## Natural radiation (question 2) and Ann. Phys. (4) 1, 69-122

### Head of the journal version
Max Planck, "Ueber irreversible Strahlungsvorgänge", Ann. Phys. (4) 1 (1900), 69-122. Head note p. 69: from the Berlin communications of 4 Feb. 1897, 8 July 1897, 16 Dec. 1897, 7 July 1898, 18 May 1899 and a lecture at the 71st Naturforscher-Versammlung in Munich, "für die Annalen bearbeitet vom Verfasser". p. 122: "(Eingegangen 7. November 1899.)". Issue date: not seen. Scan sim_annalen-der-physik_1900_1_1, image index K = page + 12. IMG: pp. 69, 75, 88, 90, 91, 122; rest of what is cited: OCR.

### Where and when
First print of the name and of a definition: communication 4 (session 7 July 1898), p. 450 announces "die Einführung des Begriffs der natürlichen Strahlung" (IMG); § 22, pp. 468-469, defines it (IMG). The word does not occur in the two 1897 volumes (machine-text search, 0 hits).

Definition of July 1898 (conditions (69), p. 468): Planck first shows that the resonator energy U is NOT fixed by the intensity of the exciting wave ("dass ein bestimmter allgemein gültiger Zusammenhang ... garnicht existirt", p. 468). He then assumes that the sums over the fluctuating parts xi, eta of the Fourier amplitude-phase products, weighted with the resonance factors gamma and gamma^2, vanish: "als nächstliegende Annahme die wählen, dass Σ η_n γ = 0, Σ ξ_{n,a} γ = 0, Σ η_{n,a} γ = 0, Σ ξ_{n,a} γ^2 = 0, Σ η_{n,a} γ^2 = 0". p. 469: "eine jede Strahlung, welche diesen Gleichungen Genüge leistet, als »natürliche Strahlung«, dagegen jede andere als »auf den Resonator abgestimmt« bezeichnen". Result (70): U = I_0(t) - (1/(2σν_0)) dI_0/dt, where this I_0 is Planck's spectral intensity of July 1898 (his normalisation makes U = I_0 for steady radiation).

Form of May 1899 (p. 451-453, n508-n510, OCR) and of the Annalen (§ 9, pp. 89-91, IMG pp. 90-91): p. 90: "Die Hypothese, welche wir jetzt als die nächstliegende und wohl einzig mögliche einführen ... besteht in der Annahme, dass bei der Berechnung von U_0 ... für die schnell veränderlichen Grössen C_{ν+μ}C_ν sin(θ_{ν+μ} - θ_ν) und C_{ν+μ}C_ν cos(...) ... ohne merklichen Fehler ihre langsam veränderlichen Mittelwerte ... gesetzt werden können." p. 91: "wollen wir jede Art Strahlung, auf welche die hier eingeführte Hypothese passt, als »natürliche« Strahlung bezeichnen." Second wording, p. 91: the deviations of the unmeasurable fast quantities from their measurable slow means "gänzlich unregelmässig sind".

What it assumes (statement by the agent): the products of Fourier amplitudes and phase differences that cannot be measured may be replaced by their local average over neighbouring frequencies, in every place where the resonator samples them. It is a condition on the exciting wave, not a theorem; it must hold at all later times. A modern statement is: the field is a stationary (or slowly varying) random process whose Fourier components at different frequencies have no fixed phase relation on the scale of the resonance width.

### Link to Boltzmann's gas theory (new for the chapter)
Ann. p. 75 (IMG): the second law is rescued in gas theory by "eine besondere Hypothese ... in der Ausdrucksweise von L. Boltzmann die Hypothese der »molecularen Unordnung«" (footnote: Vorlesungen über Gastheorie 1, p. 21, 1895 [the year as printed]). Same page: for natural radiation between mirror walls "würde sich übrigens wahrscheinlich eine ganz ähnliche Schwierigkeit ... ergeben, falls man auf die Natur der ... elementaren Oscillatoren näher eingehen wollte". Planck names an analogy; he does not write that natural radiation is taken from Boltzmann.

### Boltzmann's oral remark (new; direct tie evidence)
Ann. p. 88, footnote 1 to the deduction of the spectral intensity (IMG): "Diese Deduction ist gegen die frühere Darstellung (Sitzungsber. d. k. Akad. d. Wissensch. zu Berlin vom 18. Mai 1899, p. 450), Dank einer mündlichen Bemerkung des Hrn. Boltzmann, etwas verändert worden."
Meaning: before 7 Nov. 1899 Boltzmann said something to Planck by word of mouth that changed one deduction of the paper of 18 May 1899 (after that day: inference). The print gives no place and no date. A meeting at the Munich assembly of 1899 is NOT shown by this text; do not state it.

### Differences from communication 5 that matter here
- Deduction of the spectral intensity changed (footnote above).
- Introduction compares with gas theory and molecular disorder (p. 75).
- Unchanged: the necessity claim for Wien's law (p. 117-118, n129-n130, OCR: "Ich habe mich wiederholt bemüht ..."; "die Grenzen der Gültigkeit dieses Gesetzes ... mit denen des zweiten Hauptsatzes ... zusammenfallen"), the constants a = 0.4818e-10, b = 6.885e-27, c = 3.00e10, f = 6.685e-8 and the four units 4.13e-33 cm, 5.56e-5 g, 1.38e-43 s, 3.50e32 °C (p. 121-122; p. 122 IMG).
## Question 1: resonator energy U and radiation density u_nu (for chapters 34 and 36)

Result: u_ν = (8πν²/c³) U, Gaussian units, u_ν = energy per volume per unit frequency (all directions, both polarisations), U = mean energy of one linear resonator of frequency ν. The damping decrement σ drops out.

### A. Planck's route (communication 5; same in Ann. 1, §§ 1-10 and following)
| step | content | equation, page | assumption |
|---|---|---|---|
| 1 | resonator f'' + 2σν f' + 4π²ν² f = (3c³σ/(4π²ν)) Z | (1), p. 441 | dipole small against the wavelength; damping only by radiation; σ small |
| 2 | energy U = K f²/2 + L f'²/2, K = 16π⁴ν³/(3c³σ), L = 4π²ν/(3c³σ) | (2)-(3), p. 441-442 | |
| 3 | Z as Fourier integral on 0<t<T, forced solution with phase γ, cot γ ≈ 2π(ν0-ν')/(σν0) | (5)-(6), OCR | narrow resonance |
| 4 | U0 as a double integral over pairs of partial waves; unmeasurable products replaced by their means | pp. 451-453 | natural radiation |
| 5 | dU/dt + 2σνU = (3c³σ/(16π²ν)) 𝔍 | (22), p. 455 (IMG) | 𝔍 "slowly variable" |
| 6 | constant 𝔍: U = 3c³𝔍/(32π²ν²) | p. 455 | stationary |
| 7 | unpolarised isotropic field: 𝔍 = (32π²/(3c)) 𝔎, 𝔎 = intensity of one polarised ray | p. 460 (IMG) | ∫sin²ϑ dΩ = 8π/3 |
| 8 | 𝔎 = ν²U/c²; u_ν = 8π𝔎/c | (34) p. 461, (49) p. 470; pp. 471 | |
Together: U = c²𝔎/ν² = c³u_ν/(8πν²). Every step follows; step 4 is a hypothesis, not a result.

### B. Modern derivation (by the agent; NOT from the source)
Assumptions: (1) the dipole model of step 1 (first-order damping; the Abraham-Lorentz third derivative is reduced to it for σ << 1); (2) Z(t) is a zero-mean, wide-sense stationary random process with one-sided spectral density S(ν), continuous at ν0 and nearly constant over the width σν0/(2π); ensemble means equal time means (ergodicity, an assumption); (3) the field is isotropic and unpolarised; (4) the transient has decayed (t >> 1/(σν0)).
1. Linear response: f has spectrum |H(ν)|² S(ν), H = (3c³σ/(4π²ν0)) / (4π²(ν0²-ν²) + 4πiσν0ν).
2. U = ∫0^∞ dν (K + L(2πν)²)/2 · |H|² S.
3. ∫0^∞ dx/((a²-x²)² + b²x²) = π/(2a²b) and ∫0^∞ x² dx/(...) = π/(2b). With a = ν0, b = σν0/π: ∫|H|² dν = 9c⁶σ/(512π⁶ν0⁵) and <f'²> = 4π²ν0² <f²> (exact for constant S).
4. σ → 0: |H|² acts as a delta function at ν0, so U = K<f²> = 3c³ S(ν0)/(32π²ν0²).
5. Isotropy: <Z²> = <E²>/3 per frequency. With <E²> = <H²>, u_ν = <E²>_ν/(4π), so S = 4πu_ν/3.
6. U = c³u_ν/(8πν²). QED in the limit σ → 0, with these assumptions.
What an exact proof adds to Planck's: a probability model for the field (stationarity gives uncorrelated Fourier components, which is what "natural radiation" assumes), and the limit σ → 0 with a stated condition on S.

Check: code/ch33/step6-checks/planck/resonator.py, PASS. Flat S: ratio to the formula within 2e-3 for σ = 0.5, 0.05, 0.005. Curved S: relative error 2.1e-2, 2.1e-3, 2.1e-4 for σ = 0.1, 0.01, 0.001 (error proportional to σ).
## Communication 5 (Sitzungsber. 1899, pp. 440-480; session 18 May; issued 1 June): sheet and chain

Scan https://archive.org/details/sitzungsberichte1899deutsch ; K = page + 57. Images read: pp. 441, 442, 455, 460, 465, 466, 470, 471, 476, 477, 478, 479, 480. All other pages: OCR (djvu.xml). Equations below are from the images unless marked OCR.

Title p. 440: "Über irreversible Strahlungsvorgänge. Von Max Planck. Fünfte Mittheilung (Schluss)." (OCR). Scope p. 440-441: arbitrary waves in a cavity of any shape with perfectly reflecting walls; one resonator, then any number at sufficient distances; identification of the electromagnetic with Clausius's entropy.

Symbols: f(t) dipole moment of the resonator; Z component along the resonator of the electric field of the waves at its place (electrostatic units); ν0 frequency (cycles per time); σ "logarithmische Decrement der Schwingungsamplituden", small; c light speed; U0 energy; 𝔎 intensity of one linearly polarised ray of frequency ν in one direction; 𝔎, 𝔎' the two principal intensities; K total intensity in a direction = ∫dν(𝔎+𝔎'); u spatial energy density (all frequencies); 𝔲 density per unit frequency; 𝔍_ν spectral intensity of Z^2 ("Intensität der erregenden Schwingung"); ϑ temperature; S entropy of a resonator; L, 𝔏 entropy radiation.

Resonator (pp. 441-442):
(1) f'' + 2σν0 f' + 4π²ν0² f = (3c³σ/(4π²ν0)) Z
(2) U0 = K f²/2 + L f'²/2 ; (3) K = 16π⁴ν0³/(3c³σ), L = 4π²ν0/(3c³σ)
(4) dU0 = Z (df/dt) dt - (8π²ν0²/(3c³)) f'² dt (first term absorbed, second emitted; absorbed can be negative).
p. 442-443 (OCR): Z = ∫0^∞ dν C_ν cos(2πνt - ϑ_ν) on 0<t<T, (5); forced solution with phase γ_ν, cot γ_ν ≈ 2π(ν0-ν)/(σν0) (6).
p. 443-445 (OCR): intensity J = mean of Z² over τ with 1/ν0 << τ << T; assumption that J depends on t only; no very slow periods in Z.
p. 446-448 (OCR): slow and fast quantities; U0 = ∫dμ (a_μ sin 2πμt + b_μ cos 2πμt); emitted energy (14) 2σν0 U0 dt.
p. 449-451 (OCR): 𝔍_{ν0} defined by the energy taken by an analysing resonator of decrement ρ with σ<<ρ? (print: ρ small against 1 but ρν large against all μ); ∫𝔍_ν dν = J (17).
pp. 451-453 (OCR, text quoted in the section "Natural radiation" above): hypothesis of natural radiation (§ 9).
pp. 453-455: (21) absorbed energy in dt = (3c³σ/(16π²ν0)) 𝔍0 dt ; (22) dU0/dt + 2σν0 U0 = (3c³σ/(16π²ν0)) 𝔍0 [IMG p. 455]; solution U0 = (3c³σ/(16π²ν0)) ∫_{-∞}^t 𝔍0(x) e^{2σν0(x-t)} dx; constant 𝔍0: U0 = 3c³ 𝔍0/(32π²ν0²).
Field (pp. 455-461): (23) energy through dσ' ; (24)-(25) K = ∫dν(𝔎+𝔎'), unpolarised K = 2∫𝔎 dν; (27) u = (1/c)∫K dΩ, (28) u = 4πK/c; (29) u = (X²+Y²+Z²)/(4π) (means); (33) 𝔍_ν = (4π/c)∫ sin²ϑ dΩ (𝔎 sin²ω + 𝔎' cos²ω); isotropic unpolarised [IMG p. 460]: ∫sin²ϑ dΩ = 8π/3, 𝔍 = (32π²/(3c)) 𝔎, dU/dt + 2σνU = (2c²σ/ν) 𝔎. Stationary: (34) 𝔎 = ν²U/c² (p. 461, OCR; repeated as (49) p. 470 IMG).
Entropy (pp. 465-466 IMG):
(41) S = -(U/(aν)) log(U/(e b ν)), "wobei a und b zwei universelle positive Constanten bezeichnen" (e "nur aus äusseren Zweckmässigkeitsgründen hinzugefügt").
(43) 𝔏 = -(𝔎/(aν)) log(c²𝔎/(e b ν³)).
(44) L = 2∫dν 𝔏 ; (45) s = 4πL/c.
§ 18 (pp. 467-469, OCR): total entropy S_t = Σ S + ∫ s dτ never decreases; uses (22), convexity of x log x. This is the proof for the resonator model under natural radiation only.
§ 19 (p. 470 IMG): stationary (49) 𝔎 = 𝔎' = 𝔎'' = 𝔎''' = (ν²/c²) U. Maximum: move energy δU between two resonators of frequencies ν, ν1: (50) -(1/(aν)) log(U/(bν)) = 1/ϑ, same for all.
p. 471 IMG: U = bν e^{-aν/ϑ}; (51) 𝔎 = (bν³/c²) e^{-aν/ϑ}; (52) K = 2∫𝔎dν = 12bϑ⁴/(c²a⁴); (53) u = 4πK/c = 48πbϑ⁴/(c³a⁴); 𝔲 = 8π𝔎/c = (8πbν³/c³) e^{-aν/ϑ}; S = b(ν/ϑ + 1/a) e^{-aν/ϑ}; 𝔏 = (bν²/c²)(ν/ϑ+1/a)e^{-aν/ϑ}; L = 16bϑ³/(c²a⁴); (54) s = 64πbϑ³/(c³a⁴).
§ 20-21 (pp. 472-474, OCR): identification of the electromagnetic with thermodynamic entropy (Kirchhoff, Wien); ds = du/ϑ, so ϑ is the absolute temperature. Ray temperature p. 474: 1/ϑ = -(1/(aν)) log(c²𝔎/(bν³)).
§ 23 (pp. 475-477): (55) E_λ = (2c²b/λ⁵) e^{-ac/(λϑ)}, "genau das von Hrn. W. Wien aufgestellte Energievertheilungsgesetz" (OCR p. 475).
Necessity (p. 476 IMG): "die Frage nach der Nothwendigkeit des Gesetzes fällt also zusammen mit der Frage nach der Nothwendigkeit jener Definition. Ich habe mich wiederholt bemüht, den Ausdruck (41) ... so abzuändern bez. zu verallgemeinern, dass er immer noch allen theoretisch wohlbegründeten elektromagnetischen und thermodynamischen Gesetzen Genüge leistet, aber es ist mir diess nicht gelungen." Example: S = -(U/f(ν)) log(U/φ(ν)) with positive f, φ: increase of entropy still holds; then 1/ϑ = -(1/f) log(eU/φ), U = (φ/e) e^{-f/ϑ}, (56) 𝔎 = (ν²φ/(c²e)) e^{-f/ϑ}, "gerade diejenige Form ... zu welcher Hr. Wien ... gelangte" and from which Wien showed the special form follows (displacement law: f = aν, φ = e b ν). "Versucht man dagegen irgend eine von (56) abweichende Form ... so trifft man immer auf Widersprüche mit dem im § 18 bewiesenen Satze".
p. 477 IMG: "Ich glaube hieraus schliessen zu müssen, dass die im § 17 gegebene Definition der Strahlungsentropie und damit auch das Wien'sche Energievertheilungsgesetz eine nothwendige Folge der Anwendung des Princips der Vermehrung der Entropie auf die elektromagnetische Strahlungstheorie ist und dass daher die Grenzen der Gültigkeit dieses Gesetzes, falls solche überhaupt existiren, mit denen des zweiten Hauptsatzes der Wärmetheorie zusammenfallen."
Gap: the conclusion rests on a failed search ("Ich habe mich ... bemüht"), and "Versucht man ... immer auf Widersprüche" is asserted without proof. The family x log x with free f, φ is shown to satisfy the increase law; no theorem excludes every other function S(U,ν).
## P6: Planck, "Entropie und Temperatur strahlender Wärme", Ann. d. Phys. (4) 1 (1900), pp. 719-737

Scan https://archive.org/details/sim_annalen-der-physik_1900_1_4 ; K = page - 621 (p. 719 = n98). Head: "9. Entropie und Temperatur strahlender Wärme; von Max Planck." The minutes of 2 February 1900 (Verh. DPG 2, 37, OCR) already announce this deduction (REPORT 37.3, section K). The divergences named on p. 719 are cited from Verh. DPG 1, 215 (1899), not from the long-wave text of 1900. Signed p. 737 "Berlin, März 1900."; "(Eingegangen 22. März 1900.)" (OCR p. 737). Issue date: not found on the pages. Images read: pp. 719, 729, 730, 731, 732, 733. Others OCR.

p. 719 (IMG): the earlier attempts to generalise the entropy "führten mich durch ihren negativen Erfolg zu der Ansicht, dass der aufgestellte Ausdruck, und daher auch das Wien'sche Energieverteilungsgesetz, eine notwendige Folge der Anwendung des Principes der Vermehrung der Entropie auf die elektromagnetische Strahlungstheorie ist." Then: Paschen confirms Wien; Lummer and Pringsheim found "Divergenzen" at longer wavelengths; Thiesen proposed another formula (p. 720 OCR: hence the new scrutiny of the premises).
§ 2 (pp. 722-725, OCR): Kirchhoff's theorem; resonators at large distances; natural radiation "wohl als ein unumgängliches Postulat des zweiten Hauptsatzes der Wärmetheorie zu betrachten" (p. 723); disorder lies in the ray bundles, not in many molecules (p. 724); a resonator holds many nearly equal partial vibrations, or one with irregularly varying phase (p. 725); Hertz waves are ordered and have no entropy (p. 725); footnote p. 724 contrasts W. Wien (Wied. Ann. 58, 662) and J. D. van der Waals jr. (Amsterdam 10 Jan. 1900).
§ 3-4 (pp. 726-728, OCR): no definition of S or L assumed. Energy: (1) dU/dt + (3σc²/(4πν)) ∫dΩ(𝔎''+𝔎'''-𝔎-𝔎') = 0; (2) 𝔎'' and 𝔎''' as (38)-(39); (3) dS_t = dS + (3σc²/(4πν)) dt ∫dΩ(L''+L'''-L-L'); stationary field 𝔎=𝔎'=𝔎0; (5)-(8): U0 = c²𝔎0/ν², U = U0 + ΔU, (8) dU/dt + 2σνΔU = 0.
pp. 729-730 (IMG): Taylor expansion to order (ΔU)², ∫sin⁴ϑ dΩ = 32π/15. For dS_t > 0 with dU of either sign and ΔU arbitrarily small: (9a) (dL/d𝔎)_0 = (dS/dU)_0; (10) L0 = (ν²/c²) S0; (11) (d²L/d𝔎²)_0 = (c²/ν²)(d²S/dU²)_0. Then dS_t = dU ΔU (3/5) d²S/dU². (12) (3/5) d²S/dU² = -f(U), f positive; (13) dS_t = -dU ΔU f(U). f may depend on ν, not on σ.
p. 730-731 (IMG), THE RETRACTION: "Weitere Schlüsse auf den Wert der Entropie lassen sich aus dem Satze der Entropievermehrung allein nicht ziehen, weder in dem hier betrachteten speciellen, noch in dem allgemeineren Falle..." Any positive f makes dS_t of (3) positive (asserted; proof not printed: "würde ... hier zu viel Raum in Anspruch nehmen"; footnote 1: Thiesen's formula also satisfies the condition). "dass der Satz der Entropievermehrung an sich nicht hinreicht, um den Ausdruck der Entropie als Function der Energie zu berechnen ... Insofern bedarf also die im vorletzten Absatz des § 23 meiner vorigen Arbeit gemachte Bemerkung einer Berichtigung."
§ 6 (pp. 731-733, IMG): n equal independent resonators, U_n = nU, ΔU_n = nΔU, dU_n = n dU, S_n = nS. Planck rejects that S_n depends on U_n as S on U, then assumes: "Denn der notwendige physikalische Zusammenhang zwischen Energieänderung und Entropievermehrung würde wohl kaum begreiflich erscheinen, wenn man nicht annehmen wollte, dass die Entropievermehrung bei [p. 732] der betrachteten Strahlung der n Resonatoren vollständig bestimmt ist durch ihre Energie U_n, deren Abweichung ΔU_n vom stationären Wert, und die in der Zeit dt erfolgende Energieänderung dU_n, und dass infolge dessen die Grösse der Entropievermehrung auch dann erhalten wird, wenn man in den Ausdruck (13) überall U_n statt U setzt." Also = n times (13). So dU_n ΔU_n f(U_n) = n dU ΔU f(U); f(nU) = f(U)/n; "die Lösung dieser Functionalgleichung ist" f(U) = const/U (footnote: integer n does not limit generality), hence d²S/dU² = -α/U, α>0 depending on ν only.
(14) S = -αU log(βU). (15) L = -α𝔎 log(βc²𝔎/ν²). p. 733: 1/ϑ = dS/dU = -α log(βeU); (16) 1/ϑ = -α log(βec²𝔎/ν²); 𝔎 = (ν²/(βec²)) e^{-1/(αϑ)}. With 1/α = f(ν), 1/β = φ(ν) this is (56) of comm. 5; "nach den thermodynamischen Untersuchungen von W. Wien" (footnote: Wied. Ann. 58, p. 662, 1896) f and φ proportional to ν: 1/α = aν, 1/β = ebν. (17) 1/ϑ = (1/(aν)) log(bν³/(c²𝔎)).
p. 733: "Die nach den Messungen von F. Kurlbaum und denen von F. Paschen von mir berechneten Zahlenwerte von a und b sind: a = 0,4818·10^-10 [sec x Celsiusgrad], b = 6,885·10^-27 [erg x sec]." (OCR gives 6,835: wrong; the image gives 6,885.)

GAP (script entropy.py, PASS). For independent resonators, S_n(x) = n S(x/n), so f_n(x) = f(x/n)/n for EVERY f, and n dU ΔU f(U) = dU_n ΔU_n f_n(U_n) is an identity. Planck's step requires f_n to be the same function f as for one resonator ("in den Ausdruck (13) überall U_n statt U"). That extra premise, not the second law, gives f ∝ 1/U. It is the premise that he had just refused for S_n itself. No argument for it except that the connection "would hardly be comprehensible" otherwise.
Flag: footnote cites Wien 1896 (distribution paper) for the thermodynamic step; comm. 5 p. 472 cites Wien, Wied. Ann. 52, S. 133, 1894. A writer should not repeat the p. 733 citation as the source of the displacement law.
## P7 (only the withdrawal; chapter 34 owns the paper): M. Planck, "Ueber eine Verbesserung der Wien'schen Spectralgleichung", Verh. D. Phys. Ges. 2, Nr. 13, pp. 202-204, "Vorgetragen in der Sitzung vom 19. October 1900"

Scan https://archive.org/details/verhandlungende01goog ; image n212 = p. 202, n213 = p. 203 (IMG, both; the scanned copy has pencil marks). p. 204 by OCR.
p. 202: "Da ich selber die Ansicht von der Notwendigkeit des Wien'schen Gesetzes auch an dieser Stelle vertreten habe ..." and "Ich habe indes schon in meiner letzten Arbeit über diesen Gegenstand hervorgehoben [fn 2: M. Planck, Ann. d. Phys. 1. p. 730. 1900], dass der Satz der Entropievermehrung an und für sich noch nicht hinreicht, um diese Function vollständig anzugeben".
p. 203: "In jener Functionalgleichung stellt der Ausdruck auf der rechten Seite sicher die genannte Entropieänderung dar ... Dagegen würde ich es wohl für möglich, wenn auch immer noch für nicht leicht begreiflich und jedenfalls schwer beweisbar ansehen, dass der Ausdruck links nicht allgemein die ihm früher von mir zugeschriebene Bedeutung besitzt, mit anderen Worten: dass die Werte von U_n, dU_n und ΔU_n gar nicht hinreichen, um die fragliche Entropieänderung zu bestimmen, sondern dass dazu auch U selber bekannt sein muss."
This is exactly the premise of the gap found in P6 § 6 (entropy.py).
p. 202 footnote 1: Paschen told Planck by letter of noticeable deviations from Wien's law.

Correction to step 5 row R4: "Planck withdraws the claim of necessity in P7" is incomplete. There are TWO steps: (1) P6 p. 730-731 (signed March 1900) corrects comm. 5 § 23: the second law alone does not fix S(U); (2) P6 § 6 then puts a new necessity argument (n resonators); (3) P7 p. 203 (19 October 1900) doubts the premise of that argument. The reference "p. 730" in P7 is to the first correction, not the withdrawn claim.
## Q4 / R3: the constants of 18 May 1899 (IMG: pp. 478, 479, 480 = sitzungsberichte1899deutsch n535-n537)

Page to image rule of this volume: K = printed page + 57 (tested on pp. 478-480).

p. 478, § 25 "Zahlenwerthe": "Die Werthe der universellen Constanten a und b lassen sich mit Hülfe der vorliegenden Messungen mit ziemlicher Annäherung berechnen."
Input 1: "Hr. F. KURLBAUM hat gefunden, dass, wenn man mit S_t die gesammte Energie bezeichnet, die von 1^qcm eines auf t° Cels. befindlichen schwarzen Körpers in 1 Secunde in die Luft gestrahlt wird: S_100 - S_0 = 0.01763 gr. cal." Footnote 2: "WIED. Ann. 65, S. 754, 1898."
Printed theory line (from eq. (52)): $\int K\cos\vartheta\,d\Omega = \pi K = 12\pi b\vartheta^4/(c^2a^4)$, with vartheta the temperature.
Mechanical equivalent "419·10^5" (erg per gr. cal); c = 3·10^10. Equation: 12 pi b (373^4 - 273^4)/(c^2 a^4) = 0.01763·419·10^5, and eq. (57): b/a^4 = 1.278·10^15.
p. 479, input 2: "von Hrn. F. PASCHEN als Mittel aus seinen besten Beobachtungen der Werth der Constanten im Exponenten der WIEN'schen Formel (55) zu 14455 [u x Celsiusgrad]". Footnote 1: "Diese Berichte, Sitzung vom 27. April 1899." Then: ac = 1.4455; a = 0.4818·10^-10 [sec x Celsiusgrad]; "und daraus nach (57): b = 6.885·10^-27 [erg x sec]."

Recomputation (script constants.py, PASS):
| quantity | from printed inputs | printed | note |
| a | 4.81833e-11 | 0.4818e-10 | rounding |
| b/a^4 | 1.27769e15 | 1.278e15 | rounding |
| b | 6.8867e-27 | 6.885e-27 | 2.5e-4 low in print; no printed input gives 6.885 exactly (rounded inputs give 6.8865 to 6.8884): a rounding in the arithmetic, not a physics error |
| length sqrt(bf/c^3) | 4.1288e-33 cm | 4.13e-33 | |
| mass sqrt(bc/f) | 5.5586e-5 g | 5.56e-5 | |
| time sqrt(bf/c^5) | 1.3763e-43 s | 1.38e-43 | 0.3 % (computed value rounds to 1.376, i.e. 1.38) |
| temperature a sqrt(c^5/(bf)) | 3.5008e32 | 3.50e32 °Cels. | |

p. 480 inputs: f = 6.685·10^-8 cm^3/(gr sec^2), footnote 1 "F. RICHARZ und O. KRIGAR-MENZEL, Anhang zu den Abhandlungen dieser Akademie vom Jahre 1898 S.110, im Auszug: Wied. Ann. 66, S.190, 1898."
p. 480: "Diese Grössen behalten ihre natürliche Bedeutung so lange bei, als die Gesetze der Gravitation, der Lichtfortpflanzung im Vacuum und die beiden Hauptsätze der Wärmetheorie in Gültigkeit bleiben". Foot: "Ausgegeben am 1. Juni." Session: "Gesammtsitzung vom 18. Mai."
p. 479 § 26: the units are "unabhängig von speciellen Körpern oder Substanzen, ihre Bedeutung für alle Zeiten und für alle, auch ausserirdische und [p. 480] aussermenschliche Culturen nothwendig behalten und welche daher als »natürliche Maasseinheiten« bezeichnet werden können."

Modern comparison (modern, not from the source; CODATA h, k): b/h = 1.039; a/(h/k) = 1.004. Kurlbaum's datum gives sigma = 5.35e-5 erg cm^-2 s^-1 K^-4, 5.6 % below the modern 5.6704e-5.

Step 5 row R3: confirmed (values, pages); the [S-ocr] use of Kurlbaum on p. 478 is now IMG: confirmed. Correction: the row's "b is derived from Wien's law, with Paschen's constant ... and Kurlbaum's radiation constant" is right; the unit of b on p. 480 is printed cm^2 gr/sec (dimensionally erg·sec requires cm^2 gr/sec: consistent).
"Natural units" quote of the row "for all times and all cultures": the print says "für alle Zeiten und für alle, auch ausserirdische und aussermenschliche Culturen".
## 7. Step 5 rows

| row | verdict | pages |
|---|---|---|
| E:Planck:R3 | confirmed; Kurlbaum input now IMG. Quote of "natural units" to be taken from p. 479-480 ("für alle Zeiten und für alle, auch ausserirdische und aussermenschliche Culturen"). a and b are values computed from two measurements; no uncertainty is printed | comm. 5 pp. 478-480; repeated Ann. 1 pp. 121-122 |
| E:Planck:R4 | corrected: entropy and Wien's law confirmed (41), (55); "withdraws the claim in P7" is incomplete: P6 pp. 730-731 first corrects comm. 5 § 23, P6 § 6 argues necessity anew, P7 p. 203 doubts that premise. All formulas now IMG | comm. 5 pp. 465, 475-477; P6 pp. 719, 729-733; P7 pp. 202-203 |
| Event "dispute on irreversible radiation processes" | confirmed and extended: Planck's answers are comm. 2 pp. 715-717 and comm. 4 § 26 pp. 475-476, both by name; quote spelling "Consequenzen" | see above |
| h first printed as b (line 2232) | confirmed: the value is at p. 479; the letter b and the law are at pp. 465, 475 | comm. 5 |

## 8. Ledger entries

### L33-P01
- claim: In February 1897 Planck stated as his belief that a resonator without resistance acts one-sidedly on the wave that excites it.
- class: content of a paper
- source: M. Planck, Über irreversible Strahlungsvorgänge (Erste Mittheilung), Sitzungsber. Preuss. Akad. 1897, p. 58; first printing.
- type: D
- quote: "Einen lediglich aus conservativen Wirkungen bestehenden und dennoch einseitig verlaufenden Vorgang glaube ich erblicken zu müssen in den Wirkungen, welche ein ohne inneren Reibungs- oder Leitungswiderstand schwingender Resonator auf die ihn erregende Welle ausübt."
- translation: "I believe I must see a process that consists only of conservative actions and still runs one way in the actions that a resonator vibrating without internal friction or conduction resistance exerts on the wave that excites it." (by the agent)
- edition opened: archive.org/details/sitzungsberichte1897deutsch, n75, IMG
- limits: none

### L33-P02
- claim: On 17 June 1897 Boltzmann rejected the consequences Planck drew for irreversible processes.
- class: judgement in print
- source: L. Boltzmann, Über irreversible Strahlungsvorgänge, Sitzungsber. 1897, p. 660; first printing.
- type: D
- quote: "Den Consequenzen aber, welche er daraus für die Erklärung oder schematische Darstellung irreversibler Vorgänge zieht, kann ich nicht beipflichten."
- translation: "But I cannot agree with the consequences that he draws from this for the explanation or schematic description of irreversible processes." (by the agent)
- edition opened: same scan, n689, IMG
- limits: none

### L33-P03
- claim: On 8 July 1897 Planck answered Boltzmann by name and called the objection a misunderstanding.
- class: tie
- source: M. Planck, same title (Zweite Mittheilung), Sitzungsber. 1897, p. 715; first printing.
- type: D
- quote: "Im Folgenden beabsichtige ich klarzustellen, dass es sich hiebei nur um eine missverständliche Deutung der von mir entwickelten Theorie handelt."
- translation: "In what follows I intend to make clear that this is only a mistaken reading of the theory that I developed." (by the agent)
- edition opened: sitzungsberichte1897deut, n38, IMG
- limits: Planck later conceded a point (L33-P07).

### L33-P04
- claim: On 18 November 1897 Boltzmann held that the impossibility of a return cannot be proved for radiation, as it cannot in gas theory.
- class: judgement in print
- source: L. Boltzmann, Über irreversible Strahlungsvorgänge II, Sitzungsber. 1897, p. 1018.
- type: D
- quote: "Doch kann die Unmöglichkeit hievon bei der Strahlung so wenig wie in der Gastheorie bewiesen werden."
- translation: "But the impossibility of this can be proved for radiation as little as in gas theory." (by the agent)
- edition opened: sitzungsberichte1897deut, n349, IMG
- limits: none

### L33-P05
- claim: On 16 December 1897 Planck stated that reversal of the radiation process in his spherical cavity is absolutely excluded.
- class: content of a paper
- source: M. Planck, Dritte Mittheilung, Sitzungsber. 1897, p. 1139.
- type: D
- quote: "dass eine Umkehrung des hier behandelten Strahlungsvorgangs absolut ausgeschlossen ist."
- translation: "that a reversal of the radiation process treated here is absolutely excluded." (by the agent)
- edition opened: sitzungsberichte1897deut, n470, IMG
- limits: withdrawn (L33-P07).

### L33-P06
- claim: On 3 March 1898 Boltzmann wrote that Planck's derivation of irreversibility rested on an oversight.
- class: judgement in print
- source: L. Boltzmann, Über vermeintlich irreversible Strahlungsvorgänge, Berl. Ber. 1898, pp. 182-187; reprint (F. Hasenöhrl, ed.), Wissenschaftliche Abhandlungen 3, 1909, p. 622.
- type: D
- quote: "Daß er aber aus seinen Formeln die Irreversibilität des betreffenden Vorganges ableiten zu können glaubt, scheint mir auf einem Versehen zu beruhen"
- translation: "But that he believes he can derive from his formulas the irreversibility of the process seems to me to rest on an oversight" (by the agent)
- edition opened: wissenschaftliche-abhandlungen, n641, IMG
- limits: reprint; the editor (Dr. Fritz Hasenöhrl) is named at the front of the scan (machine text).

### L33-P07
- claim: On 7 July 1898 Planck accepted Boltzmann's point and declared his own theorem of December 1897 false in its general form.
- class: tie
- source: M. Planck, Vierte Mittheilung, Sitzungsber. 1898, p. 475.
- type: D
- quote: "Aus diesem Grunde ist der an die Nichterfüllbarkeit einer unwesentlichen Bedingung geknüpfte Beweis der Unmöglichkeit lückenhaft und dem entsprechend auch der am Eingang dieses Paragraphen citirte Satz in seiner allgemeinen Form falsch."
- translation: "For this reason the proof of impossibility, tied to the failure of an inessential condition, has a gap, and accordingly the theorem quoted at the start of this section is false in its general form." (by the agent)
- edition opened: sitzungsberichte1898deut, n40, IMG
- limits: Planck replaces it with a restricted theorem for natural radiation (p. 476).

### L33-P08
- claim: The first printed definition of "natural radiation" read in this series is in July 1898.
- class: content of a paper
- source: same, p. 469.
- type: D
- quote: "eine jede Strahlung, welche diesen Gleichungen Genüge leistet, als »natürliche Strahlung«, dagegen jede andere als »auf den Resonator abgestimmt« bezeichnen"
- translation: "to call every radiation that satisfies these equations 'natural radiation', and every other one 'tuned to the resonator'" (by the agent)
- edition opened: sitzungsberichte1898deut, n34, IMG
- limits: "first" is limited to Planck's series; no wider search for the term.

### L33-P09
- claim: On 18 May 1899 Planck computed a = 0.4818e-10 s °C and b = 6.885e-27 erg s from Kurlbaum's and Paschen's data.
- class: content of a paper
- source: M. Planck, Fünfte Mittheilung, Sitzungsber. 1899, pp. 478-479.
- type: D
- quote: "Die Werthe der universellen Constanten a und b lassen sich mit Hülfe der vorliegenden Messungen mit ziemlicher Annäherung berechnen."
- translation: "The values of the universal constants a and b can be computed with fair approximation from the measurements at hand." (by the agent)
- edition opened: sitzungsberichte1899deutsch, n535-n536, IMG
- limits: recomputed b = 6.8867e-27 (rounding).

### L33-P10
- claim: In the same paper Planck proposed units of length, mass, time and temperature that keep their meaning for all cultures.
- class: quote
- source: same, pp. 479-480.
- type: D
- quote: "ihre Bedeutung für alle Zeiten und für alle, auch ausserirdische und aussermenschliche Culturen nothwendig behalten und welche daher als »natürliche Maasseinheiten« bezeichnet werden können."
- translation: "necessarily keep their meaning for all times and for all cultures, including extraterrestrial and non-human ones, and can therefore be called 'natural units of measure'." (by the agent)
- edition opened: n536-n537, IMG
- limits: none

### L33-P11
- claim: In May 1899 Planck concluded that Wien's distribution law follows necessarily from entropy increase in electromagnetic radiation theory.
- class: content of a paper
- source: same, p. 477.
- type: D
- quote: "dass daher die Grenzen der Gültigkeit dieses Gesetzes, falls solche überhaupt existiren, mit denen des zweiten Hauptsatzes der Wärmetheorie zusammenfallen."
- translation: "that therefore the limits of validity of this law, if any exist at all, coincide with those of the second law of the theory of heat." (by the agent)
- edition opened: n534, IMG
- limits: corrected in March 1900 (L33-P14).

### L33-P12
- claim: Before 7 November 1899 an oral remark of Boltzmann led Planck to change one deduction.
- class: tie
- source: M. Planck, Ueber irreversible Strahlungsvorgänge, Ann. Phys. (4) 1, 1900, p. 88, footnote 1.
- type: D
- quote: "Diese Deduction ist gegen die frühere Darstellung (Sitzungsber. d. k. Akad. d. Wissensch. zu Berlin vom 18. Mai 1899, p. 450), Dank einer mündlichen Bemerkung des Hrn. Boltzmann, etwas verändert worden."
- translation: "Thanks to an oral remark of Mr. Boltzmann, this deduction has been changed somewhat from the earlier account (Berlin Academy, 18 May 1899, p. 450)." (by the agent)
- edition opened: sim_annalen-der-physik_1900_1_1, n100, IMG
- limits: place and date of the remark are not printed.

### L33-P13
- claim: Planck compared his hypothesis with Boltzmann's hypothesis of molecular disorder.
- class: use of work
- source: same, p. 75.
- type: D
- quote: "Es ist dies in der Ausdrucksweise von L. Boltzmann die Hypothese der „molecularen Unordnung“."
- translation: "In L. Boltzmann's way of speaking this is the hypothesis of 'molecular disorder'." (by the agent)
- edition opened: n87, IMG
- limits: the sentence speaks of gas theory; the next paragraph draws the analogy to natural radiation.

### L33-P14
- claim: In March 1900 Planck corrected his statement of 1899: entropy increase alone does not determine the entropy function.
- class: act
- source: M. Planck, Entropie und Temperatur strahlender Wärme, Ann. Phys. (4) 1, 1900, p. 731.
- type: D
- quote: "Insofern bedarf also die im vorletzten Absatz des § 23 meiner vorigen Arbeit gemachte Bemerkung einer Berichtigung."
- translation: "To this extent the remark made in the last paragraph but one of § 23 of my previous work needs a correction." (by the agent)
- edition opened: sim_annalen-der-physik_1900_1_4, n110, IMG
- limits: none

### L33-P15
- claim: The new necessity argument of March 1900 assumes that the expression for the entropy change of one resonator holds with U_n put for U for n resonators.
- class: content of a paper
- source: same, pp. 731-732.
- type: D
- quote: "dass infolge dessen die Grösse der Entropievermehrung auch dann erhalten wird, wenn man in den Ausdruck (13) überall U_n statt U setzt."
- translation: "and that in consequence the size of the entropy increase is also obtained if U_n is put for U everywhere in expression (13)." (by the agent)
- edition opened: n111, IMG
- limits: the judgement that this is the gap is the agent's (entropy.py).

### L33-P16
- claim: On 19 October 1900 Planck doubted that premise.
- class: act
- source: M. Planck, Ueber eine Verbesserung der Wien'schen Spectralgleichung, Verh. D. Phys. Ges. 2, p. 203.
- type: D
- quote: "dass die Werte von U_n, dU_n und ΔU_n gar nicht hinreichen, um die fragliche Entropieänderung zu bestimmen, sondern dass dazu auch U selber bekannt sein muss."
- translation: "that the values of U_n, dU_n and ΔU_n are not at all sufficient to determine the entropy change in question, but that U itself must also be known." (by the agent)
- edition opened: verhandlungende01goog, n213, IMG
- limits: Planck calls this possible, though not easy to understand and hard to prove.

## 9. Episode proposals

1. "The theorem that did not survive". Situation: 16 Dec 1897, Planck prints that reversal is absolutely excluded (L33-P05). Work: 3 March 1898, Boltzmann constructs the reversed process (L33-P06). Consequence: 7 July 1898, Planck calls his theorem false and builds on natural radiation (L33-P07, P08).
2. "Two constants from two measurements". Situation: 27 April 1899, Paschen's value of the exponent constant is in the Berlin Sitzungsberichte (footnote, comm. 5 p. 479). Work: 18 May 1899, a, b and natural units (L33-P09, P10). Consequence: 14 Dec 1900 paper with h (step 5 line 2232; chapter 34; not read here).
3. "Necessary, then not". Situation: May 1899 claim (L33-P11). Work: March 1900 correction and new argument, after reports of divergences at long waves (P6 p. 719). Consequence: 19 Oct 1900, the premise is doubted and a new formula proposed (L33-P16; chapter 34).

## 10. Not found, not legible, not checked

- Berl. Ber. January-June 1898 (first printing of Boltzmann III): not found on archive.org.
- Issue dates of communications 1-4 and of the Annalen issues: not seen.
- Place and date of Boltzmann's oral remark: not printed. No meeting is shown by the text.
- Letters between Planck and Boltzmann on radiation: not searched.
- Paschen's own papers: see REPORT 37.3. The letter to Planck: known from the footnote of P7, p. 202 only.
- P6 p. 730: the proof that every positive f gives entropy increase is not printed.
- OCR only (no image): comm. 1 pp. 59-68; Boltzmann I p. 662; Boltzmann II p. 1017; comm. 3 pp. 1122-1124, 1137; comm. 4 pp. 449, 471-474; comm. 5 and Annalen pages not listed in their sheets; Boltzmann III pp. 623-627.
- "Comm. 3 does not name Boltzmann" rests on a machine-text search of its 24 pages.
- No page was illegible.

## 11. Sites and tools

archive.org only (page images, djvu.xml, advancedsearch, metadata). No request was refused. User-Agent "research-script/1.0". Python scripts in the chapter check folder; scans and helpers in the scratch folder only.
