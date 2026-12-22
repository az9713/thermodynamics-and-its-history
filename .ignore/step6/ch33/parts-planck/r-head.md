STATUS: COMPLETE

# Chapter 33, source report: Planck on radiation (Berlin communications 1-5, Annalen 1900, Boltzmann's replies)

Access marks: IMG = read on the page image; OCR = machine text only; reprint is named as such. Scripts: code/ch33/step6-checks/planck/ (constants.py, entropy.py, reversal.py, resonator.py), all end in PASS.

## 1. Summary for the main agent

**Sequence.** Comm. 1 (4 Feb 1897, pp. 57-68): conjecture that a resonator without friction acts one-sidedly on radiation; equations only, no proof, no entropy. Boltzmann I (17 June 1897): Maxwell's equations are time-reversible; the one-sidedness comes from the chosen initial state. Comm. 2 (8 July 1897): Planck answers by name; reversal is a singular case that his regularity condition excludes. Boltzmann II (18 Nov 1897): that condition proves nothing. Comm. 3 (16 Dec 1897, pp. 1122-1145): spherical cavity; claims reversal "absolutely excluded" (p. 1139). Boltzmann III (3 March 1898): Planck reversed the wrong quantity; the true reverse satisfies all his equations (script reversal.py confirms this). Comm. 4 (7 July 1898, pp. 449-476): Planck concedes by name, "in seiner allgemeinen Form falsch" (p. 475), and introduces "natural radiation" (p. 469) as a hypothesis; an entropy for one special system. Comm. 5 (18 May 1899, pp. 440-480): any cavity; entropy S = -(U/(aν)) log(U/(ebν)); Wien's distribution; a, b, natural units; claims that Wien's law follows necessarily (p. 477). Annalen 1 (received 7 Nov 1899, pp. 69-122): revised account; credits an oral remark of Boltzmann (p. 88). Annalen 1, 719-737 (signed March 1900): retracts that the second law alone fixes the entropy; new argument with n resonators. 19 October 1900: doubts its premise.

**For chapters 34 and 36.** u_ν = (8πν²/c³)U. Planck's route and a modern proof with stated assumptions are in Q1. Planck prints it as 𝔎 = ν²U/c² and 𝔲 = 8π𝔎/c; I saw no page with the one-line modern form.

**Flags against the usual statement, step 5 and the chapter entry.**
1. Planck did not "prove irreversibility" in 1897. The 1897 proof was withdrawn in 1898. The later proof rests on a hypothesis assumed for all times.
2. The dispute is a tie in print in both directions. Step 5 had not seen Planck's answers: they are comm. 2 and comm. 4 § 26.
3. New direct contact: an oral remark of Boltzmann to Planck between May and November 1899 (Ann. 1, p. 88). No place or date is printed.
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

