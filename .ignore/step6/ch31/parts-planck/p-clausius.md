## Paper P5: Clausius, Die kinetische Theorie der Gase (ed. Planck and Pulfrich), D:Clausius:R11

### Head
- R. Clausius, "Die kinetische Theorie der Gase" = Die mechanische Wärmetheorie, 2nd ed., Dritter Band, "herausgegeben von Dr. Max Planck, Professor an der Universität zu Berlin, und Dr. Carl Pulfrich, Privatdocent an der Universität zu Bonn". Braunschweig: Vieweg, 1889-1891 (title pages on image in both scans). There is NO preface by Clausius: the volume opens with the editors' preface and goes to the contents; Clausius's own introduction is § 1 of Section I. Editors' preface pp. V-XI, "Berlin und Bonn, im November 1890" (IMG).
- Scan: https://archive.org/details/diemechanischew04claugoog (second scan of the same volume: diemechanischew02claugoog). PDF index (0-based) = page + 22 (p. 1 = index 23; p. 96 = index 118).
- Read: preface V-XI, contents XIII-XVI, pp. 1-4, 35-36, 62-63, 95-98, 102-103, 155-156 on the image; the rest by OCR search. Not read line by line.

### Planck's share (pp. V-XI, IMG)
- Clausius promised a print-ready volume for autumn 1888 and died on 24 August 1888; about one quarter was print-ready, the rest a detailed draft (p. V-VI). The two editors worked "den Wünschen der Familie entsprechend"; Pulfrich had been Clausius's pupil and assistant (p. VI).
- p. VI: "dass wir, was den Inhalt der vorgetragenen Theorien betrifft, keinen einzigen Satz in den Text aufzunehmen brauchten, der nicht vom Verfasser selbst niedergeschrieben wäre"; explanations only in footnotes.
- p. VII: they unified the notation and hold themselves responsible "Für die Zuverlässigkeit sämmtlicher Formeln, Zahlenrechnungen und Citate".
- p. VIII: "haben wir uns einer sachlichen Ergänzung oder gar Kritik der in dem Werke entwickelten Theorie vollständig enthalten"; polemical passages left without comment. The kinetic theory is "von so viel Hypothesen durchsetzt" and open to objections in a way the two laws of volume 1 are not.
- p. XI: one of the two editors (not named) translated the paper against Hirn back into German.
- The preface is signed by both. It does not say which editor did which section. Planck's personal opinion of gas theory cannot be taken from it beyond the joint sentence on p. VIII.

### Results of Sections I-IV
- **I, "Art der Bewegung, welche wir Wärme nennen"** (pp. 1-45; Pogg. Ann. 100, 353, 1857): translation, rotation and internal vibration of molecules; p = n m u² / 3v; u0 = 485 m / sqrt(specific gravity): O 461, N 492, H 1844 m/s (p. 35); dK/dU = (3/2)(Cp/Cv - 1) = 0.615 for diatomic gases with Cp/Cv = 1.410 (p. 36); Maxwell's velocity law (§§ 17-18).
- **II, mean free path** (pp. 46-83; 1858): l = V ubar / (N pi sigma² rbar) (12), with the size correction factor 1 - (5/16) N (4 pi sigma³/3)/V (12a, p. 63); the first paper assumed equal speeds (rbar/u = 4/3).
- **III, internal friction** (pp. 84-104; new): η = (1/3) δ l (rbar/ubar) ∫(u²/r_u) f du (9, p. 98); η = 0.395 sqrt(m) sqrt(p/N)/(pi sigma²) (19); η = 0.559 l sqrt(p δ) (20); η = 0.5588 ε sqrt(p0 δ0) sqrt(T/T0) (23); η = 20.23 ε sqrt(ρ) sqrt(T/273) (25). Independent of density (§ 7, with the limit: not for extreme dilution, where the mean path is not small). p. 98 judgement in print: Maxwell (Phil. Mag. 19, 31, 1860) "hat das Versehen gemacht", taking mean u and mean r_u before forming the fraction.
- **IV, heat conduction** (pp. 105-156; Pogg. Ann. 115, 1, 1862): § 22 (p. 155-156): (1) air conducts about 1400 times less than lead (with Maxwell's mean path); (2) conduction grows with temperature as the speed of sound; (3) independent of pressure within limits; (4) larger in light gases. FOOTNOTE D. H. (p. 155): § 22 is from the first edition and was not in Clausius's draft; the editors added it. The 1400 was not recomputed.

### The second law in Sections I-IV
No statement and no limitation of the second law, and no "Entropie", in Sections I-IV (OCR search of the whole volume; the words "zweiten Hauptsatze" occur once, in the appendix paper VI on vapour pressure). § 1, p. 1 (IMG), on the conclusions of volume 1: "Alle dort gezogenen Schlüsse beruhen auf einigen allgemeinen Sätzen, die man als richtig anerkennen kann, ohne eine bestimmte Annahme über die Natur der Wärme zu machen." (translation by the agent: all conclusions drawn there rest on some general propositions that can be accepted as right without a definite assumption on the nature of heat). Clausius thus keeps the two laws independent of the kinetic picture; he does not discuss in this volume whether the second law is exact.

"Virial": occurs once, in appendix VIII against Hirn (p. 264, OCR), not in Sections I-IV. The step 5 row R11 (mean path, conduction, virial) is wrong on the virial.

### Test of the claim "Section III was left with errors in the drafts" (EVIDENCE.md, step 5 row R11)
p. IX (IMG): "Völlig neu erscheint der dritte Abschnitt, über die innere Reibung der Gase. Leider zeigt sich gerade er am wenigsten ausgeführt, wenn er auch inhaltlich vollständig durchgearbeitet ist [...]. So finden sich in dem Entwurfe zu diesem Abschnitt einige Ungereimtheiten, unnöthige Wiederholungen und Verweisungen auf Stellen, die noch nicht abgehandelt sind."
- The preface reports inconsistencies, repetitions and references to unwritten passages, not wrong results; the content is called complete. The entry "left with errors in the drafts" overstates.
- Closing note p. 104: the draft ends with eq. (25); temperature and density discussion missing.
- Recomputed (clausius_vol3.py, PASS): with Maxwell speeds η = 0.3502 δ l ubar (Clausius's mean-path method, a model of the time; the first Chapman-Enskog approximation for hard spheres is 5π/32 = 0.491, from standard theory, not from a source opened here), = 0.5588 l sqrt(pδ) = 0.3952 sqrt(m p/N)/(pi sigma²); 36.204, 20.23, 48500 cm/s, dK/dU = 0.615, u0 values (H differs by 1 m/s, density rounding), and factor (5/16) = modern first-order Enskog contact correction (5/12) pi n sigma³ (sigma = centre distance at contact: radius of the "Wirkungssphäre", p. 48, IMG). No error found in the equations tested (not all equations were tested).

### The editors' own text in Sections I-IV
- **p. 87 (IMG):** the footnote signed D. H. derives M F(u) = N P f(u); the main text of p. 96 (IMG) uses it as "(S. 86 und 87, Anm. d. H., abgeleitete) Gleichung". So one equation used in the chain of Section III rests on a derivation in the editors' note. This qualifies the p. VI sentence, which speaks of the text "den Inhalt der vorgetragenen Theorien" and allows explanations in notes.
- **p. 104 (IMG), closing note on (25):** "Mit dieser fundamentalen Gleichung schliesst der Entwurf des Abschnittes über die Reibung der Gase." The editors state what the author would still have discussed (temperature and density, the first determination of the mean path).
- **p. 103 (IMG):** note converting the units of p. 34 to C.G.S. **p. 155 (IMG):** § 22 added from the first edition.
- **Other D. H. notes (OCR):** in Section II, soon after p. 48, the point where the author's own fair copy ends; near p. 56, the manuscript order kept; near p. 66, 68: cross-reference and a number; near p. 76, the introduction moved from the draft of Section I; near p. 78, a passage reconstructed "mit theilweiser Benutzung durchstrich" (struck-out) sentences; near p. 113, a note of the editors on a note.
- **Preface decisions:** the later papers on the subject were added as an appendix (pp. IX-X); the loose definition of E, F, G (p. 124 f.) is flagged, not changed (p. VII).

### Two quotations for R11
- p. 98 (IMG), on Maxwell: "Maxwell aber hat das Versehen gemacht, dass er diesen Bruch überhaupt nicht in solcher Weise bildet"
