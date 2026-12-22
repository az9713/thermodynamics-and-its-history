# Task `wien` of chapter 33 (read BRIEF-common.md and BRIEF-paper.md first, in this folder)

Report: `~/Downloads/my_history_book/.ignore/step6/ch33/ch33-wien.md`
Parts: `~/Downloads/my_history_book/.ignore/step6/ch33/parts-wien/`
Scripts: `~/Downloads/my_history_book/code/ch33/step6-checks/wien/`
Scratch: `~/AppData/Local/Temp/claude/s/ch33/wien/`
Ledger prefix: `L33-W` (`### L33-W01`, ...)
Result ids that you own: none

## Persons

Wien, Paschen, Lummer, Pringsheim; also W. A. Michelson (input only).

## Sources (checked links)

1. **Wien 1893**, "Eine neue Beziehung der Strahlung schwarzer Körper zum zweiten Hauptsatz der Wärmetheorie", Sitzungsber. Berlin 1893, pp. 55 to 62. Scan `sitzungsberichte1893deut`, p. 55 = n74 (p. 56 = n75 IMG). Step 5 read OCR only.
2. **Wien 1894**, "Temperatur und Entropie der Strahlung", Wied. Ann. 52, pp. 132 to 165. Scan `sim_annalen-der-physik_1894_52_5`, p. 132 = n131 (IMG). The full displacement argument can be here: read all of it.
3. **Wien 1896**, "Ueber die Energievertheilung im Emissionsspectrum eines schwarzen Körpers", Wied. Ann. 58, pp. 662 to 669. Scan `sim_annalen-der-physik_1896_58_4`, p. 662 = n75 (IMG).
4. **Paschen 1896**, "Ueber Gesetzmässigkeiten in den Spectren fester Körper", Wied. Ann. 58, pp. 455 to 492, scan `sim_annalen-der-physik_1896_58_3`, p. 455 = n44 (IMG); **second part 1897**, Wied. Ann. 60, pp. 662 to 723, scan `sim_annalen-der-physik_1897_60_4`, p. 662 = n87 (IMG).
5. **Lummer and Pringsheim 1897**, "Die Strahlung eines 'schwarzen' Körpers zwischen 100 und 1300 C", Wied. Ann. 63, pp. 395 to 410, scan `sim_annalen-der-physik_1897_63`, p. 395 = n412 (IMG).
6. **Lummer and Pringsheim 1899**, "Die Vertheilung der Energie im Spectrum des schwarzen Körpers", Verhandlungen der Deutschen Physikalischen Gesellschaft 1, p. 23 ff., read 3 Feb. 1899: scan `verhandlungende63unkngoog`, p. 23 = n34 (title and date of this paper seen on the image; page number from the contents). Step 5 gives pp. 23 to 41 and 215 to 235 [R]. The second paper of 1899 (session of 3 Nov. 1899, about p. 215, about n226: OCR): read it. (The entry says "NO: Verh. DPG vol. 1"; this is the volume. `verhandlungende00goog` is a different, later volume.) Their notes of 1900, Ann. (4) 3, p. 159 ff., scan `sim_annalen-der-physik_1900_3_1`.
7. **Wien and Lummer 1895**, "Methode zur Prüfung des Strahlungsgesetzes absolut schwarzer Körper", Wied. Ann. 56 (REC: DOI 10.1002/andp.18952921103; confirm volume and pages; find the scan).

## Questions

1. Displacement law: the premises (mirror cylinder, slowly moving piston, Doppler shift, angle of reflection, entropy), each step, each gap. Which form of the law is printed in 1893 (lambda T = const for corresponding wavelengths, or the form of the distribution function)? Where is the form lambda^-5 phi(lambda T) first printed? Give the exact modern proof route (adiabatic invariance of modes, or relativistic treatment of the moving mirror) with assumptions.
2. Law of distribution 1896: each assumption (Maxwell velocities of radiating molecules, wavelength and intensity depend on velocity only), each step, where it uses Stefan-Boltzmann and displacement; name each assumption with no reason. What does Wien say of its range? Paschen's independent form: quote and date (which paper, which letter).
3. Data: the apparatus of Paschen (1896, 1897) and of Lummer and Pringsheim (cavity with a hole, bolometer, fluorspar prism), who measured, each table of lambda_max T and of the energy maximum, the four items for one series of each group; recompute lambda_m T and E_m T^-5. State the first printed systematic deviation from Wien's law (page, date, wavelength range). Do not give Rubens and Kurlbaum (chapter 34).
4. Ties: Wien with Helmholtz, Lummer, Holborn at the Reichsanstalt; Lummer and Pringsheim (joint work); Paschen with Wien, Planck, Lummer (letters reported in prints: quote them).

## Step 5 material for this task (copied; claims of one agent: test each)

(EVIDENCE.md line 2290, word for word)

- **Wilhelm Wien.** P1 | 1893 | Eine neue Beziehung der Strahlung schwarzer Körper zum zweiten Hauptsatz der Wärmetheorie | Sitzungsber. Berlin 1893, 55–62 | https://archive.org/details/sitzungsberichte1893deut | `[S-ocr]` (end page from the next page head 62). P2 | 1896 | Ueber die Energievertheilung im Emissionsspectrum eines schwarzen Körpers | Annalen der Physik und Chemie (3) 58, 662–669 | — | `[S-ocr]` title ADP-TOC-58; `[C]` Crossref 10.1002/andp.18962940803
  R | P1: displacement law (λ·T constant for corresponding wavelengths; spectrum = T⁵·ψ(λT)); P2: φ = C·λ⁻⁵·e^{−c/λT} | P1 derivation; P2 model (molecular hypothesis) | P2 fails at long waves (1899–1900) | `[R]`
  Reason: Planck's P5–P9 are built on P1 and first aimed at P2.

(EVIDENCE.md line 2293, word for word)

- **Friedrich Paschen.** P | 1896, 1897 | Ueber Gesetzmässigkeiten in den Spectren fester Körper (two parts) | Annalen der Physik und Chemie (3) 58, 455–492; 60, 662–723 | — | `[S-ocr]` titles ADP-TOC-58, -60; `[C]` Crossref 10.1002/andp.18962940703, .18972960408
  R | measured energy curves; exponential law confirmed for 1–8 μm; the constant 14455 μm·°C that Planck uses in 1899 (`[S]` in Planck P5, p. 479) | measurement | tables and uncertainty not checked | `[R]`
  Reason: the source of Planck's first value of b (= h).

(EVIDENCE.md line 2296, word for word)

- **Otto Lummer and Ernst Pringsheim.** P1 | 1899 | Die Vertheilung der Energie im Spectrum des schwarzen Körpers [and: … und des blanken Platins] | Verh. Deutsch. Phys. Ges. 1, 23–41 and 215–235 | no scan found | `[R]` (a reference list seen as a search extract). P2 | 1900 (read 2 February 1900) | Ueber die Strahlung des schwarzen Körpers für lange Wellen | Verh. Deutsch. Phys. Ges. 2, 163–180 | https://archive.org/details/verhandlungende01goog | `[S]` (title page 163, end page 180)
  R | deviations from Wien's law at long waves (to 18 μm); λ_max·T = 2940 μm·grad (used by Planck, `[S]` in Planck P8) | measurement | tables and uncertainty not checked | `[R]`
  Reason: first proof that Wien's law fails; one of the two inputs of Planck's h and k.

(EVIDENCE.md line 2264, word for word)

11. **"Wien's law" is two laws.**
    Usual: "Wien's law, 1893" or "1896".
    Found: the displacement law is Sitzungsber. Berlin 1893, 55–62 (`[S-ocr]` start page 55, session of 9 February 1893). The distribution law φ = C·λ⁻⁵·e^{−c/λT} is Ann. Phys. (3) 58, 662–669 (1896) (`[S-ocr]` title; `[C]` Crossref).
