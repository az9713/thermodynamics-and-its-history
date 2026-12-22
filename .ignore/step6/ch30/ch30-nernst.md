STATUS: COMPLETE

# Chapter 30. Ions: Nernst 1888 and 1889 (E:Nernst:R1, R2, R3)

Source search, stage S6b. Access marks: IMG = page image read; OCR = machine text only; NO = not opened. Page numbers are printed pages. English marked as translation is by the agent. "Agent" marks a finding or computation that the source does not print.

## 1. Summary for the main agent

**1888, ZPC 2, 613–637 (dated July 1888).** Osmotic pressure drives each ion against its own friction; neutrality gives a potential; D follows. It is compared with 20 salts (pp.627–628). Section 8 (p.635) already gives the junction potential.

**1889, ZPC 4, 129–181 (dated May 1889).** Junction by reversible work (pp.136–139), liquid chains (pp.140–147), reversible electrodes and "Lösungstension" (pp.147–153), concentration cell (pp.154–160), Helmholtz (pp.162–165), two electrolytes (pp.165–169), thermocells (pp.169–176), general cells and close (pp.176–181).

**Extract, Sitzungsberichte 1889, 83–95** (presented by Helmholtz, 17 January). Earliest printing found of the cell theory and of "elektrolytische Lösungstension".

Ids: R1 = diffusion (1888); R2 = electrode, solution tension, no E°; R3 = junction and concentration cell. All three have chains (part F) and a modern proof (part E).

**Flags against the usual account, step 5 and the chapter entry**

1. The junction formula is in the **1888** paper, not first in 1889.
2. The earliest printing found of the cell theory is in the Sitzungsberichte (February 1889), before the ZPC memoir. Step 5 does not list this item.
3. "D = 2uvRT/(u+v)" is **not printed**; no R occurs. Printed: p₀ and 1.121 × 10⁻⁴, in cm² per day.
4. **No standard potential E° and no modern activity** occur. "Aktivitätskoeffizient" (1888) is Arrhenius's dissociated fraction.
5. Step 5 row R3 prints ln(p1/p2) for the concentration cell; p.154 prints ln(p₂/p₁).
6. The silver test "0.0608 V" recomputes to 0.0607 V.
7. The dependence on transport number and on the log of the concentration ratio is Helmholtz's (1877/1878). Do not credit it to Nernst.
8. **HCl data.** Tab. VI treats 0.086 normal HCl as equal in ion pressure to 0.1 normal salt. By 1890 HCl counted as only as dissociated as the salts; Nernst sent revised values to Planck (p.575). With that dissociation and an electrode term, the 1889 data fit within 0.002 V (agent). The combined cell (p.169) is then 8% above observation, against 3.6% as printed.
9. Print errors and author slips: 1888 p.629 says the potassium salts have larger k; the table shows all five smaller. Two "Diff." entries and one LiCl k₁₈ wrong; 0.0367 for 0.00367. 1889: ClO₃ 43 for 42; "KCl" for "HCl" (p.167); combined cell 0.0613 for 0.0607; NaOH thermocell quotient 0.91 for 0.74; exponent of 0·02542 (p.163).
10. 1888 multiplies Kohlrausch's mobilities by 1.16; 1889 does not. Kohlrausch's values are for m = 0.1, not limiting values.
11. Fick 1855 p.66 prints ∂y/∂t with a minus sign; the sign must be plus.
12. **Chapter entry.** "from Boltzmann's and Ostwald's laboratories": these papers show Ostwald as "Chef" (thanks, p.181). For Boltzmann they show only a citation (p.168); see the lives task. 1888 p.637 names Nernst with Hall and Ettingshausen on metals. The source line should add Sitzungsberichte 1889, 83–95.

**Agreement measured.** Diffusion: mean deviation 5.6% over 20 salts, mostly theory above measurement (14 of 20). Cells (Tab. V, conductivity ratio): within 2% for HCl, HBr, KCl, NaCl; about 3–9% for LiCl, NH₄Cl, NaBr, NaAc and NaOH (2.7%); 17% and 28% for the bracketed KOH and NH₄OH. Liquid chains: ratio good to 1%; absolute values 0.80 of eq.(4).

**Exact or approximate.** Exact as c → 0 with full dissociation and a constant mobility ratio. At 0.01–0.1 normal, approximate.

**Files.** Parts in `parts-nernst/`; scripts in `code/ch30/step6-checks/nernst/` (`diffusion_1888.py`, `numbers_1889.py`, `cells.py`).

## A. Paper N1 (1888): diffusion

### A.1 Head

| Item | Value | Where seen |
|---|---|---|
| Title | "Zur Kinetik der in Lösung befindlichen Körper." Von W. Nernst. "I. Theorie der Diffusion." | p. 613, IMG |
| Journal | Zeitschrift für physikalische Chemie 2 (1888) 613–637 | p. 613 (no page number printed) and p. 637, IMG |
| Dateline | "Leipzig, Physikalisch-chemisches Laboratorium. Juli 1888." | p. 637, IMG |
| Date of issue | ZPC 2, Heft 9, "Ausgegeben am 11. September 1888." The contents list of that issue names Nernst's paper | OCR of the contents leaf of the volume scan |
| Date read | none printed | |
| Scan | https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2 | metadata: not access-restricted |
| Page to leaf | leaf = printed page + 15; tested on p. 615 (leaf 630) and on every leaf 628–652 | IMG |

The task file asks to confirm the title. The print has no words "Erste Abhandlung". The series title is followed by "I. Theorie der Diffusion."

The paper has 9 sections: 1 Einleitung (613), 2 Nichtelektrolyte (615), 3 Elektrolyte (617), 4 temperature coefficient (622), 5 absolute diffusion speed (625), 6 mixtures of salts (630), 7 higher concentrations (634), 8 electrostatic charges (634), 9 general forces on ions (636).

### A.2 Symbol table (words and units of the paper)

| Symbol | Meaning | Unit as printed | First page | Note for the book |
|---|---|---|---|---|
| S | amount of salt that crosses the section | g-Molekel (p. 615) | 613 | flux × area × time |
| k' | diffusion coefficient in Fick's law | cm² Sek.⁻¹ (p. 615) | 613 | modern D |
| k | the same coefficient | cm² Tag⁻¹ (p. 615, 622) | 615 | D × 86400 s |
| z | time | s or day | 613 | not a valence |
| q | cross-section of the diffusion cylinder | cm² | 613 | |
| c | concentration | "die im ccm enthaltene Anzahl g-Molekeln" | 615 | mol/cm³ |
| m | concentration with the normal solution as unit | p. 627 prints "m = c⁻³" | 627 | means m = 10³ c; misprint or odd notation |
| p | osmotic pressure | kg-Gew./cm² (p. 616) | 615 | |
| p₀ | pressure of a solution of concentration 1 (1 g-molecule or 1 g-ion per ccm) | 23080(1 + 0.00367 t) kg-Gew./cm² | 615, 616 | RT per mole |
| K | force that moves 1 g-molecule at 1 cm/s | kg weight | 615 | molar friction coefficient |
| J_α, J_κ | the same force for 1 g-anion, 1 g-cation (α anion, κ cation) | kg weight | 618, 619 | |
| u, v | Kohlrausch mobilities, cation and anion | relative to mercury; table gives u × 10⁷, v × 10⁷ | 618 (J), 620 | **u = cation, v = anion** |
| n | Hittorf transport number of the anion | pure number | 618 | u = (1−n)λ, v = nλ |
| λ | limiting specific molecular conductivity | relative to mercury | 618 | |
| a | Aktivitätszahl, Aktivitätskoeffizient: fraction of dissociated molecules (Arrhenius) | pure number | 622 | **not** the modern activity |
| P | potential of the electrostatic charge | force units per g-ion | 621 | **sign opposite to the modern φ** (see A.4) |
| α, α_u, α_v, α_a | temperature coefficients | 1/°C | 622 | |
| E | potential difference of two solutions | cgs, Volt | 635 | |

### A.3 Page map

**pp. 613–614.** Historical frame: Berthollet (1803), then Fick (Pogg. Ann. 94, 59, 1855). Eq. (1) is Fick's law, S = −k'qz dc/dx. Nernst: Fick's law "ist rein formaler Natur und sagt nichts über die Natur der bei der Hydrodiffusion in Wirksamkeit tretenden Kräfte aus" (p. 613) (it is purely formal and says nothing about the forces; translation by the agent). He takes van 't Hoff's osmotic pressure (ZPC 1, 481, 1887) as the force. Because gases equalize at once and solutions take days, "so müssen wir annehmen, dass der Bewegung der letzteren sich bedeutende Reibungswiderstände entgegen stellen" (p. 614). Earlier guesses of a link between diffusion and conduction: G. Wiedemann, Long, Lenz; "ohne jedoch zu überzeugenden Gesetzmässigkeiten zu gelangen" (p. 614). Model of the time.

**p. 615, non-electrolytes.** Force on the matter in the slab q dx: −q dp. Moles in the slab: q dx c. Force per mole: −(1/c) dp/dx. Terminal speed: that force divided by K. Then S = −(qz/K) dp/dx. With p = p₀c (no polymerization): eq. (2), S = −(qzp₀/K) dc/dx. Result: **k' = p₀/K**. Assumptions stated: dilute solution, so K does not depend on c; p proportional to c. Nernst's words: Fick's law "beansprucht hiernach für verdünnte Lösungen strenge Gültigkeit" (p. 615). The step follows. This is D = RT/f per mole.

**p. 616.** k = (p₀/K) 8.64 × 10⁴. p₀ from Regnault's gas densities as given in Ostwald, Allg. Chemie 1, 131 (1885): 22380 atm for 2 g H₂ per cm³ and 22320 atm for 32 g O₂; mean 22350; × 1.033 = 23080 kg/cm². **Misprint:** the page prints (1 + 0.0367 t) twice; p. 622 and p. 624 print 0.00367. Then K = (1/k)·1.99 × 10⁹ (1 + 0.0367 t) kg (23080 × 8.64 × 10⁴ = 1.994 × 10⁹: agrees).

Tab. 1 (measurements of J. D. Scheffer, ZPC 2, 401, 1888; K computed by Nernst). Column heads: "t", "k", "K × 10⁹ kg-Gew."

| | t | k | K×10⁹ printed | recomputed |
|---|---|---|---|---|
| Harnstoff | 7.5° | 0.81 | 2.5 | 2.52 |
| Chloralhydrat | 9 | 0.55 | 3.8 | 3.74 |
| Mannit | 10 | 0.38 | 5.5 | 5.43 |

Tab. 2 (k computed by Stefan, Wiener Sitzungsber. 79, 161, 1879, from Graham's measurements). Column heads: "t", "k", "K × 10⁹".

| | t | k | K×10⁹ printed | recomputed |
|---|---|---|---|---|
| Caramel | 10° | 0.047 | 44 | 43.9 |
| Albumin | 13 | 0.063 | 33 | 33.1 |
| Rohrzucker | 9 | 0.312 | 6.7 | 6.59 |
| Gerbsäure | 10 | 0.101 | 20 | 20.4 |
| Arabisch. Gummi | 10 | 0.130 | 16 | 15.9 |

Recomputed with 0.00367. Differences are at most 2% (rounding of intermediate figures). Conclusion printed: friction grows with molecular weight, "aber langsamer als dieses".

**pp. 617–618, electrolytes.** Basis: Hittorf and Kohlrausch on conduction; Clausius, Ostwald, Arrhenius on the constitution of electrolytes. Kohlrausch (Wied. Ann. 6, 160, 1879) computed absolute ion speeds with all salt conducting; 35.5 g Cl need 1.8 × 10⁹ kg for 1 cm/s at 18°. Nernst: that is about 0.85 times the value for urea "auf gleiche Temperatur umgerechnet" (the temperature reduction that he used is not printed; not recomputed). By Arrhenius's hypothesis only dissociated molecules take part, so Kohlrausch's law and the absolute speeds are strictly valid only at great dilution (p. 618).

Scope, p. 618: only monobasic acids and their salts; extension to more than two ions "fällt es nicht schwer"; complete dissociation assumed, "d. h. ich berechne den Grenzwert, welchem sich die Diffusionsgeschwindigkeit mit zunehmender Verdünnung nähert."

Eq. (3), p. 618, as printed:

J = [1 / (u · 1.063 × 10⁻⁵ · 0.1037)] × [1 / (981000 × 1.037 × 10⁻⁴)] = (1/u) · 0.8917 × 10⁺⁴ kg Gew.

Here 1.037 × 10⁻⁴ is the mass of hydrogen carried by 1 cgs unit of electricity; 981000 reduces dynes to kg weight; u · 1.063 × 10⁻⁵ × 0.1037 is the absolute molecular conductivity of the ion. u = nλ for the anion, (1−n)λ for the cation (**here u stands for either ion; from p. 620 on, u is the cation and v the anion**). Recomputed: 0.89174 × 10⁴. Agrees.

**p. 619.** Both ions have the same osmotic pressure p. Eq. (4): S'_α = −(qz/J_α) dp/dx = −(qzp₀/J_α) dc/dx, and the same with κ. p₀: "ein g-Jon (z. B. 1 g H) im ccm". The forces J differ, so the two ions would separate. "Nun verlangt aber das Grundgesetz der Elektrostatik, dass im Innern eines Leiters freie Elektrizität nicht bestehen kann; auf Elektrolyte angewendet sagt dasselbe aus, dass die Jonen im Innern der Lösung stets in äquivalentem Verhältnis vorhanden sein müssen." Footnote: Ostwald, ZPC 2, 271 (1888). This is **local neutrality, an assumption**.

**p. 620.** The added forces are electrostatic; they come from charges "auf der Oberfläche der diffundierenden Flüssigkeit". Example HCl: H moves about six times faster than Cl under the same force; the dilute side becomes positive, the concentrated side negative.

**p. 621.** u and v are now the speeds of cation and anion under equal forces. Eq. (5), zero net current:

u[(1/c) dp/dx − dP/dx] = v[(1/c) dp/dx + dP/dx].

Eq. (6): dP/dx = (1/c) · (u−v)/(u+v) · dp/dx.

Eq. (7): S''_α = −(qz/J_α)·(u−v)/(u+v)·dp/dx ; S''_κ = −(qz/J_κ)·(v−u)/(u+v)·dp/dx.

Superposition S = S' + S''. Eq. (8): S_α = −(qzp₀/J_α)·2u/(u+v)·dc/dx ; S_κ = −(qzp₀/J_κ)·2v/(u+v)·dc/dx.

Eq. (9): S_α = S_κ = −1.121 × 10⁻⁴ qzp₀ · 2uv/(u+v) · dc/dx. So Fick's law holds strictly for dilute salt solutions also. All steps follow (checked: from (5) by algebra; SymPy in `cells.py`). The sign of P: the cation force in (5) is −(1/c)dp/dx + dP/dx, so **P = −φ** in modern signs.

**p. 622.** Eq. (10): k = 1.121 × 10⁻⁴ · 8.64 · 10⁴ p₀ · 2uv/(u+v) = uv/(u+v) · 0.04768 × 10⁷ [cm² Tag⁻¹], p₀ taken at 18° (with 0.00367). Recomputed: 0.04766 × 10⁷. Agrees. Footnote 1: diffusion plus conductivity data would give an "Ohmbestimmung" (a determination of the ohm).

**The formula in the form "D = 2uvRT/(u+v)" is not printed.** No R occurs in the paper. The printed forms are (9) and (10) with p₀ and the factor 1.121 × 10⁻⁴.

**pp. 622–625, temperature.** λ_t = (u₀(1+α_u t) + v₀(1+α_v t)) a(1+α_a t). α_a is small against α_u, α_v (dissociation can add at most 5% to 10% per the page; observed change is 2.2% to 2.4% per degree). Sign of α_a: the page argues from Kohlrausch's rule and Ostwald (ZPC 2, 36) that the combination of two ions is endothermic (p. 623). Nernst measured the temperature dependence of the transport number of very dilute AgNO₃ himself; he gives no numbers, because they are not yet accurate enough; n changes very little (pp. 623–624). So α_u = α_v = α = 0.022 (K, Na, Li, NH₄, Cl, I, NO₃, C₂H₃O₂), OH 0.018, H 0.015, at 18°. With p₀ (0.0034 at 18°) the factor is (1+α_v t')(1+α_u t')/(1+αt') · (1+0.0034 t'). Eq. (12) salts: k_t = k₁₈(1 + 0.026(t−18)). Eq. (13) acids and bases: k_t = k₁₈(1 + 0.024(t−18)). Recomputed linear terms: salts 0.0254 (with 0.022), HCl 0.0242, KOH 0.0243.

Comparisons printed (p. 624–625), all recomputed and in agreement: de Heen KNO₃ 1.24(1+0.027(t−18)), NaCl 1.16(1+0.025(t−18)); Schumeister KCl 0.02, NaCl 0.027, KJ 0.03, mean 0.026; Long (NaCl, 25° about 1½ times 10°) 0.026; H. F. Weber (ZnSO₄, Wied. Ann. 7, 536) k₁₈(1+0.028(t−18)).

**pp. 625–626, ion speeds.** Kohlrausch's mobilities (l.c. 214, 1885) refer to c = 10⁻⁴ (in his unit), where not all salt is dissociated. **Nernst multiplies all of them by 1216/1047 = 1.16**, the dissociation ratio of KCl (Kohlrausch l.c. 195). So the u, v below are Nernst's corrected numbers, not Kohlrausch's print. Br, COOH (formate) and C₆H₅SO₃ are computed by Nernst from Ostwald's measurements (ZPC 1, 97, 1887).

| Cation | K | NH₄ | Na | Li | Ag | H |
|---|---|---|---|---|---|---|
| u × 10⁷ | 60 | 58 | 37 | 28 | 49 | 315 |

| Anion | Cl | J | NO₃ | ClO₃ | C₂H₃O₂ | OH | Br | COOH | C₆H₅SO₃ |
|---|---|---|---|---|---|---|---|---|---|
| v × 10⁷ | 63 | 64 | 56 | 49 | 30 | 166 | 64 | 43 | 27 |

(p. 625 also prints "c = 10⁻³" for λ, p. 626 "c = 10⁻⁴" for the ion speeds.)

### A.4 Tab. 3 (pp. 627–628): computed against measured k at 18°, the central test

Column heads, word for word: "m", "t", "k", "k₁₈", "Mittel", "k₁₈ theor.", "Diff." (first column: observer). Observers (p. 626): Sche. = Scheffer; Schu. = Schumeister; de Heen; Wroblewski; Gr. St. = Stefan's computation from Graham. k is in cm²/day. "Mittel": mean for each observer, then mean of the observers (p. 627). Measured = the observers; reduced to 18° and averaged = Nernst; theory = eq. (10).

| Salt | Rows: observer, m, t, k, k₁₈ | Mittel | theor. | Diff. | Recomputation |
|---|---|---|---|---|---|
| Salzsäure | Sche 0.4, 0°, 1.39, 2.45; 0.4, 5°, 1.55, 2.25; 0.5, 11°, 1.84, 2.21 | 2.30 | 2.49 | −0.26 | theor 2.50; **Diff should be −0.19 (printed table values) or −0.20** |
| Salpetersäure | Sche 0.9, 5.5°, 1.53, 2.19; 0.8, 8.5°, 1.74, 2.25; 0.01, 9°, 1.73, 2.21 | 2.22 | 2.27 | −0.03 | **Diff should be −0.05** |
| Kali | Sche 0.03, 13.5°, 1.66, 1.85 | 1.85 | 2.10 | −0.25 | k₁₈ = 1.86 |
| Natron | Sche 0.17, 8°, 1.06, 1.40 | 1.40 | 1.45 | −0.05 | theor 1.44 |
| Chlornatrium | Sche 0.5, 6°, 0.76, 1.11; de Heen verd., 18°, 1.16, 1.16; Gr.St. 1, 9.5°, 0.93, 1.19; Wroblewski 1.2, 8.5°, 0.66, 0.88; Schu 2.5, 9.2°, 0.82, 1.07; 2.3, 14.6°, 0.92, 1.01; 2.3, 17.2°, 1.02, 1.04 | 1.08 | 1.12 | −0.04 | theor 1.11 |
| Bromnatrium | Schu 3.7, 10°, 0.87, 1.10; 3.0, 13°, 0.96, 1.10 | 1.10 | 1.13 | −0.02 | theor 1.12; mean − theor = −0.03 |
| Jodnatrium | Schu 1.0, 8.2°, 0.78, 1.05 | 1.05 | 1.12 | −0.07 | agrees |
| Salpetersaures Natron | Sche 0.6, 12°, 0.86, 1.03 | 1.03 | 1.06 | −0.03 | k₁₈ = 1.02 |
| Natriumformiat | Sche 0.6, 8.8°, 0.72, 0.95 | 0.95 | 0.95 | ±0.00 | agrees |
| Natriumacetat | Sche 0.2, 4.5°, 0.52, 0.80; 0.4–0.8, 14.5°, 0.69, 0.76 | 0.78 | 0.79 | −0.01 | agrees |
| Benzolsulfonsaures Natrium | Sche 0.3, 14.5°, 0.67, 0.74 | 0.74 | 0.74 | ±0.00 | agrees |
| Chlorkalium | Schu 1.1, 18.8°, 1.32, 1.29 | 1.29 | 1.47 | −0.18 | agrees |
| Bromkalium | Schu 1.4, 10.6°, 1.21, 1.50; 1.4, 20.5°, 1.39, 1.31 | 1.40 | 1.48 | −0.08 | agrees |
| Jodkalium | Schu 1.0, 15.8°, 1.26, 1.34; 1.4, 13.3°, 1.18, 1.34 | 1.34 | 1.48 | −0.14 | agrees |
| Salpetersaures Kalium | de Heen —, 18°, 1.24, 1.24; Sche 0.5, 7°, 0.92, 1.30; Schu 1.6, 8°, 0.79, 1.06; 1.7, 13.8°, 0.95, 1.07; 0.8, 21.7°, 1.38, 1.26 | 1.22 | 1.38 | −0.16 | Sche k₁₈ = 1.29 |
| Chlorammonium | Sche 0.9, 17.5°, 1.31, 1.33; Schu 2.4, 20.5°, 1.34, 1.26 | 1.30 | 1.44 | −0.143 | agrees (−0.14) |
| Chlorlithium | Schu 3.2, 5.4°, 0.65, 0.93; 3.3, 8.8°, 0.76, 1.00 | 0.97 | 0.92 | +0.05 | **first k₁₈ should be 0.97, not 0.93** (from k = 0.65, t = 5.4°) |
| Bromlithium | Schu 2.2, 8.1°, 0.78, 1.05 | 1.05 | 0.93 | +0.12 | agrees |
| Jodlithium | Schu 1.2, 9.9°, 0.80, 1.01; 0.9, 13.2°, 0.77, 0.88 | 0.94 | 0.93 | +0.01 | agrees |
| Silbernitrat | Sche 0.13, 3.5°, 0.81, 1.31; 0.29, 7.5°, 0.90, 1.23 | 1.27 | 1.25 | +0.02 | agrees |

Three separate cases. **Rounding** (≤ 0.01): KOH, NaOH, NaNO₃, KNO₃ row, NaBr, NaCl theor. **Error of subtraction by the author or the printer:** HCl Diff (−0.26 against −0.19) and HNO₃ Diff (−0.03 against −0.05); both read again on an enlarged crop. **Error of one reduced number:** LiCl 0.93 (the print of k or t can be the wrong item; the page does not decide). HCl theory: uv/(u+v)·0.04768 = 52.5 × 0.04768 = 2.503, printed 2.49.

Over the 20 electrolytes (my count): mean signed deviation −3.5%, mean absolute deviation 5.6%, largest 12.9% (LiBr; KCl −12.2%). 14 negative, 4 positive, 2 zero.

**p. 628–629, inference and uncertainty as the author states them.** "Die Übereinstimmung … lässt nichts zu wünschen übrig" (p. 628). Error of a measured k "auf mindestens 5%—8%" (p. 629). u and v good to 2%—3% "im allgemeinen"; a 6% error of u(H) enters k with about 1% or less. Effect of finite concentration: in a cylinder with m nowhere above 0.1 and a salt of large activity coefficient, probably less than 1% from the limit. NaCl: Scheffer, Schumeister, de Heen give 1.11, 1.04, 1.16, mean 1.10, theory 1.12; Wroblewski (0.88) and "Stephan" [sic] (1.19) could be left out.

**Error in the prose, p. 629** (read on an enlarged crop): "Auffallend scheint mir hingegen, dass die Kalium-Verbindungen sämtlich grössere k aufweisen, als der theoretischen Formel entspricht." In the table all five potassium rows have measured k **smaller** than theory (−0.25 KOH, −0.18 KCl, −0.08 KBr, −0.14 KJ, −0.16 KNO₃). Translation of the sentence (by the agent): "It seems striking to me, however, that all the potassium compounds show larger k than corresponds to the theoretical formula."

**pp. 630–633, mixtures (Marignac, Ann. chim. phys. (5) 2, 546, 1874).** Three ions, common ion 1, concentrations c₁, c₂ in g-equivalents per cm³; zero current gives dP/dx. Printed with slips: dP/dx denominator "v₁(c₁ + c)" for v₁(c₁ + c₂) (p. 630); S₁ numerator "c₁(v₁ + v₂'')" for c₁(v₂' + v₂''); in S₂' "vc₁" for v₁c₁; in S₂'' the second derivative is printed dc₂/dx for dc₁/dx (p. 631). Eq. (15), the ratio S₂'/S₂'', is printed correctly. Approximation (p. 632): S₂'/S₂'' = c₁v₂'/(c₂v₂''), so with equal weights g₁/g₂ = v₂'/v₂''.

Tab. 4: "I" salts, "II" weight ratio found in the outer vessel (Marignac), "III" ratio of ion speeds (Nernst), "Diff."

| I | II | III | Diff. | III recomputed |
|---|---|---|---|---|
| KCl/KNO₃ | 1.06 | 1.12 | −0.06 | 63/56 = 1.125 |
| NaCl/NaNO₃ | 1.04 | 1.12 | −0.08 | 1.125 |
| NH₄Cl/NH₄NO₃ | 1.05 | 1.12 | −0.07 | 1.125 |
| KBr/KNO₃ | 1.08 | 1.14 | −0.06 | 64/56 = 1.143 |
| KJ/KNO₃ | 1.10 | 1.14 | −0.04 | 1.143 |
| KCl/NH₄Cl | 1.16 | 1.03 | +0.13 | 60/58 = 1.03 |
| KNO₃/NH₄NO₃ | 1.02 | 1.03 | −0.01 | 1.03 |

Tab. 5 (p. 632–633), the cases with very different speeds, where the approximation fails as expected:

| I | II | III |
|---|---|---|
| AgNO₃/NaNO₃ | 1.17 | 1.32 |
| KCl/NaCl | 1.43 | 1.62 |
| KNO₃/NaNO₃ | 1.47 | 1.62 |
| NH₄Cl/NaCl | 1.15 | 1.57 |
| HCl/KCl | 3.0 | 5.3 |
| HNO₃/KNO₃ | 3.0 | 5.3 |

All III values recompute from the table of speeds. Marignac's rule (the difference of rates is larger in the mixture than apart) follows (p. 633). Measured finding (Marignac) with an approximate theory (Nernst).

**p. 634, higher concentrations.** Undissociated salt diffuses as a non-electrolyte with force κ per g-molecule; fraction 1−a by (2), fraction a by (8). The printed formula has a bracket in the wrong place: −p₀qz must multiply both terms. Not carried out. Relation of a to c from conductivity or from Ostwald's relation (ZPC 2, 270).

**pp. 634–636, section 8: the liquid-junction potential. THE EARLIEST PRINTING FOUND IS HERE, 1888, not 1889.** From (6), with c = p/p₀, integrate from p₂ to p₁ (p. 635):

(16) P₁ − P₀ = p₀ (u−v)/(u+v) log. p₁/p₂ .

(The index "P₀" does not match "p₂": a slip.) "log." is the natural logarithm. p₀ for unit electricity: 1.037·10⁻⁴ × 23100 × 981000 = 2.35 × 10⁶, so

E = 2.35 × 10⁶ (u−v)/(u+v) log. p₁/p₂ (cgs) = **0.0235 (u−v)/(u+v) log. p₁/p₂ Volt**.

Recomputed: 2.350 × 10⁶ erg-units; 0.0235 V = RT/F at 273 K (modern 0.02354 V). The value holds at 0° only; the text does not say so.

The page continues (p. 635): these forces act in concentration currents, "sie sind aber deshalb nicht die einzig wirksamen", because of the two metal–liquid surfaces. v. Helmholtz treated concentration currents thermodynamically, from transport numbers and vapour pressures. Nernst: "Ich bin seit längerer Zeit damit beschäftigt, die Konzentrationsströme in Säuren und solchen Salzen … zu messen", with mercury electrodes covered by the insoluble mercury salt. He reports that the heat of dilution of sulphuric acid from the cell Hg, Hg₂SO₄, conc. H₂SO₄, dil. H₂SO₄, Hg₂SO₄, Hg came out "sehr weit" from the truth and that he will return to it (p. 635–636). p. 636: Helmholtz's formula and eq. (16) are both "a constant times the logarithm of the concentration ratio"; Helmholtz found an infinite e.m.f. against pure water thermodynamically, Nernst the same "durch rein mechanische Betrachtungen geleitet".

**pp. 636–637, section 9.** Five kinds of force on ions: electrostatic, osmotic (potential p₀ log p), gravity and centrifugal, para- and diamagnetic, electromagnetic. Force 1 alone = conduction (Hittorf, Kohlrausch). Forces 1 and 2 = diffusion, this paper; "hierbei mussten … die van't Hoffsche Hypothese vom osmotischen Druck und die Arrheniussche Hypothese von der elektrolytischen Dissociation herangezogen werden; dieselben schienen in der That sich auch hier auf das Beste zu bewähren." (p. 637). Translation by the agent: "van 't Hoff's hypothesis of osmotic pressure and Arrhenius's hypothesis of electrolytic dissociation had to be drawn on; they indeed seemed to prove themselves here too in the best way." He announces further papers on the other forces and predicts analogues of the Hall and Ettingshausen effects in electrolytes.

Persons on the pages of N1 (all "use of work" unless said): Berthollet, Fick, Wroblewski, van 't Hoff, G. Wiedemann, Long, Lenz, Regnault, Ostwald, Scheffer, Stefan, Graham, Hittorf, Kohlrausch, Clausius, Arrhenius, Planck (p. 618 footnote, "vgl. auch"), de Heen, Schumeister, Weber, Marignac, Coulomb, Moser, Helmholtz, Hall, v. Ettingshausen. **No thanks to any person occurs on pp. 613–637.**

## B. Paper N2 (1889): the electromotive action of the ions

### B.1 Head

| Item | Value | Where seen |
|---|---|---|
| Title | "Die elektromotorische Wirksamkeit der Jonen." Von Walther Nernst. "(Mit 3 Holzschnitten.)" | p. 129, IMG |
| Journal | Zeitschrift für physikalische Chemie 4 (1889) 129–181 | p. 129, IMG |
| Earlier print | "[Kapitel 3, 5, 6, 7 im Auszuge bereits mitgeteilt: Berl. Sitzungsber. S. 83—95. 1889.]" | p. 129, IMG |
| Dateline | "Leipzig, Zweites (physikalisch-)chemisches Laboratorium, Mai 1889." | p. 181, IMG |
| Date of issue | ZPC 4, Heft 2, "Ausgegeben am 20. August 1889." | OCR of the contents leaf |
| Scan | https://archive.org/details/sim_zeitschrift_physikalische_chemie_1889_4 | |
| Page to leaf | p. 129 = leaf 142, p. 130 = leaf 143, … p. 181 = leaf 194 (leaf = page + 13); tested on leaves 142–152 and 194 | IMG |

The 12 sections (p. 129): 1 Fundamentalhypothesen; 2 general principle; 3 potential difference of two concentrations; 4 liquid chains; 5 e.m.f. at reversible electrodes; 6 dissolution of solids; 7 theory of concentration cells; 8 Messungen; 9 comparison with v. Helmholtz; 10 boundary of two electrolytes; 11 thermocells; 12 galvanic cells.

### B.1a Symbol table of the 1889 memoir (that of 1888 is in part A.2)

| Symbol | Meaning in the paper | Unit | First page | Note for the book |
|---|---|---|---|---|
| u, v | mobility of cation, of anion (Kohlrausch, at m = 0,1) | relative to mercury | 133 | not the factor 1.16 of 1888 |
| p, p₁, p₂ | osmotic pressure of the ion | pressure | 136 | p = p₀c |
| p₀ | pressure of a solution with unit ion charge in unit volume; "elektrolytische Gaskonstante" | 0.860 T × 10⁻⁴ volt | 137–138 | RT/F |
| P (pp.133–137) | electric potential in the solution | | 135 | sign opposite to modern φ |
| P, P′ (pp.147 ff.) | electrolytic solution tension of the cation electrode, of the anion electrode | pressure | 148, 149 | **same letter as the potential** |
| ε′, ε″ | charge carried by cation and anion, u/(u+v), v/(u+v) | unit charge | 137 | transference numbers t+, t− |
| n | transport number of the anion | | 145 | |
| μ₁, μ₂ | concentration | g-equivalents per litre | 158 | |
| k₁, k₂ (agent's letter) | measured conductivity of a solution | mercury units | 160 | ratio used for p₁/p₂ |
| π₀, π, V₀ | vapour pressure of water, of solution, vapour volume | | 162 | |
| T | temperature | absolute | 138 | |
| E, E_I … E_VII | e.m.f. of the numbered chain | volt | 138 | |
| w, w′ | valence of cation, anion | | 176 | |
| A | contact term of the two metals | volt | 177 | |

### B.2 Page map, pp. 129–139

**pp. 129–130.** Helmholtz 1879 computed the e.m.f. of concentration currents from vapour pressures and Hittorf numbers, by mechanical theory of heat "mit teilweiser Hinzuziehung des zweiten Hauptsatzes". The mechanism and seat of the force stayed open. The year 1879 is Nernst's word ("Bedeutend später, im Jahre 1879", p.129, IMG, no footnote there); the paper that he cites on p.162 is of November 1877. Nernst: his diffusion paper (ZPC 2, 613) shows that van 't Hoff's theory, with free ions "nach dem Vorgange von Clausius", gives a simple picture of one class of e.m.f.

**p. 131, assumptions (model of the time).** (a) van 't Hoff: dissolved molecules have the partial pressure of the same substance as a gas in the same volume; so the gas laws hold. (b) Equivalent: the reversible work of a change in solution equals that of the gas. (c) Real solutions deviate from "idealer Lösungen".

**p. 132.** All calculations are for "ideale Lösungen" of binary electrolytes, fully dissociated (Arrhenius, ZPC 1, 631; also from thermodynamics: "Ostwald und Nernst: ib. 3, 120. 1889"). Real electrolytes would need a correction, mostly not applied. Mobilities: Kohlrausch; here only ratios enter.

**p. 133, mobilities at 18°** (Kohlrausch, Wied. Ann. 26, 214, 1885, **without** the factor 1.16 of 1888):

| | K | NH₄ | Na | Li | Ag | H |
|---|---|---|---|---|---|---|
| cation u | 52 | 50 | 32 | 24 | 42 | 272 |

| | Cl | Br | J | NO₃ | ClO₃ | C₂H₃O₂ | OH |
|---|---|---|---|---|---|---|---|
| anion v | 54 | 55 | 55 | 48 | 43 | 26 | 143 |

Error "meistens weniger als eine Einheit der letzten Stelle". Check named by Nernst: Loeb and Nernst (ZPC 2, 956, 1888) found the transport number of AgClO₃ = 0·505; "aus obigen Werten" 42/(42+42) = 0·50. The table above the sentence prints ClO₃ = 43; Kohlrausch p. 214 prints 42 (see part D.1). So 43 is a misprint.

**pp. 133–136, superposition principle.** Two equal-shaped systems that differ only in that all ion partial pressures are n times larger have the same e.m.f. at corresponding points. Proof from zero net ion flux through closed surfaces, with p₀ ln p + P for cations and p₀ ln p − P for anions, giving eqs. (α)–(ε) (p. 135). The author states the gap: uniqueness of P₁ from (γ) and (ε) is not proved; he says that he has made the independence of n only "wahrscheinlich" (p. 136). Label: argument with a stated gap, tested by experiment.

**pp. 136–137, eq. (1), a reversible-work derivation.** Work to move +ε′ from potential P₁ to P₂ and −ε″ back: (P₂ − P₁)(ε′ + ε″). With ε′ = u/(u+v), ε″ = v/(u+v), ε′+ε″ = 1; cations go from p₁ to p₂ and anions from p₂ to p₁; work = ε′∫V dp + ε″∫V dp with pV = p₀ (p₀: pressure with unit charge of the ion per unit volume):

(1) P₁ − P₂ = (u−v)/(u+v) · p₀ ln (p₁/p₂).

For u > v and p₁ > p₂, P₁ − P₂ > 0 and the current goes "von der konzentrierten zur verdünnten Lösung". The dilute side becomes positive (p. 139). Therefore P is not the modern φ of the solution at the point; the modern φ(dilute) − φ(conc.) = +(u−v)/(u+v)(RT/F) ln(c_conc/c_dil).

**p. 138, eqs. (2) and (3).** 1.037 × 10⁻⁴ g H per unit charge (cgs); p of 1 g-molecule per ccm = 23080 × 981000 (cgs) at 0°; p₀ = 23080 × 981000 × 1.037 × 10⁻⁴; divide by 10⁸ for volts.

(2) E₁ − E₂ = 0.02347 (u−v)/(u+v) ln (p₁/p₂) Volt (at 0°).
(3) E₁ − E₂ = 0.860 T (u−v)/(u+v) ln (p₁/p₂) × 10⁻⁴ Volt.

Recomputed: p₀ = 2.3480 × 10⁶, so 0.02348 V; /273 = 0.8601 × 10⁻⁴. Modern R/F = 0.8617 × 10⁻⁴ V/K (difference 0.2%). Name: "elektrolytische Gaskonstante". Nernst: these equations he had already obtained "durch wesentlich andere Betrachtungen" (footnote: l.c. 635. 1888). Against pure water the formula gives an infinite value (footnote: unless the water itself dissociates).

**p. 139.** Largest observable junction value: with a normal solution against 1/1000 normal and (u−v)/(u+v) → 1 "höchstens 0.15 Volt" (recomputed limit at 0°: 0.162 V; at 18°: 0.173 V; for HCl with p. 133 values: 0.11–0.12 V). A direct electrostatic test is possible but not decisive (surface charges).

### B.3 Page map, pp. 140–148 (leaves 153–161, IMG)

**p. 140, liquid chains, eq. (4).** Scheme (I): p₁,u₁,v₁ | p₂,u₁,v₁ | p₂,u₂,v₂ | p₁,u₂,v₂ | p₁,u₁,v₁. Printed example: 0·1 KCl | 0·01 KCl | 0·01 HCl | 0·1 HCl | 0·1 KCl (g-equivalents per litre). Of four boundaries, the two between different electrolytes at the same p are equal by the superposition principle and act against each other. Only the two diffusion layers of one electrolyte stay:

(4) E_I = 0.860 T ( (u₁−v₁)/(u₁+v₁) − (u₂−v₂)/(u₂+v₂) ) ln(p₁/p₂) × 10⁻⁴ Volt.

E_I > 0: current flows through (I) from left to right.

**p. 141, apparatus (Fig. 1).** Worm Müller did not study such chains; Nernst measured them himself. End electrodes: mercury under calomel (chlorides); 0·1-normal K₂SO₄ with mercury under Hg₂SO₄ (silver salts). The e.m.f. between the two end electrodes alone was also measured and removed. Lippmann electrometer, compensation method, 1/10000 V; standard: Clark element, also calibrated with a silver voltameter (Loeb and Nernst, l.c. 953, 1888).

**p. 142, Tab. I** (measured by Nernst). Chain: AgClO₃ | AgClO₃ | AgO₃SC₆H₅ | AgO₃SC₆H₅ | AgClO₃.

| concentrations | | | | | E.M.F. / Volt |
|---|---|---|---|---|---|
| 0·025 | 0·0025 | 0·0025 | 0·025 | 0·025 | 0·0146 |
| 0·01 | 0·002 | 0·002 | 0·01 | 0·01 | 0·0101 |

Printed test: ratio must be ln 10 : ln 5 = 1·43; observed 0·0146/0·0101 = 1·45. Recomputed: 1.4307 and 1.4455. Agreement 1%. Absolute values (agent, not printed by Nernst; (u−v)/(u+v) = −0.010 and +0.308, 18°): eq. (4) gives 0.0183 and 0.0128 V, so observed/predicted = 0.80 and 0.79.

**pp. 142–143, Tab. II** (observed by Nernst at 18°; p₁ = 1/10 normal, p₂ = 1/100 normal; sign + = current left to right; column III from Kohlrausch's numbers; anion of pseudocumenesulfonic acid from the Loeb–Nernst transport number 0.287, (0.287/0.713)·42 = 16·9).

| Elektrolyte | E. K. beob. in Volts | (u₁−v₁)/(u₁+v₁) − (u₂−v₂)/(u₂+v₂) | quotient |
|---|---|---|---|
| KCl, NaCl | +0·0111 | +0·237 | 0·0469 |
| KCl, LiCl | +0·0183 | +0·366 | 0·0500 |
| KCl, NH₄Cl | +0·0004 | +0·019 | 0·0211 |
| NH₄Cl, NaCl | +0·0098 | +0·218 | 0·0450 |
| KCl, HCl | −0·0357 | −0·688 | 0·0519 |
| KCl, HNO₃ | −0·0378 | −0·719 | 0·0526 |
| KCl, HO₃SC₉H₁₁ | −0·0469 | −0·902 | 0·0520 |

Recomputed: column III agrees with the p. 133 mobilities within 0.001; column IV agrees except row 1 (0.0111/0.237 = 0.0468, printed 0·0469). All seven signs agree with theory. Nernst rejects the two rows with small mobility differences (KCl,NH₄Cl; NH₄Cl,NaCl) as not decisive (1% error in u, v is enough).

**p. 144, the gas constant from measurement.** Quotient / [(273+18) ln 10 = 670]. Acids, mean 0·0522 → 0·78 × 10⁻⁴; other two rows, mean 0·0485 → 0·72 × 10⁻⁴; theory 0·860 × 10⁻⁴. Correction: use conductivity ratio instead of concentration ratio, because "inaktive Molekeln" grow with concentration. KCl (Kohlrausch, l.c. 195, 1885): ln(10·47/1·147) = 2·303 × 0·960. "about 4%" for the others too: 0·81 and 0·75. "Discrepanz von 6 bez. 13%" stays; cause "muss hier unerörtert bleiben" (ion mobilities, "was jedoch nicht wahrscheinlich", or superposition applied to non-ideal electrolytes). All recomputed values agree.

**pp. 144–145, the author's priority claim (historical claim, D).** "Wenn man sich erinnert, dass wir hier zum ersten Male auf Grund eingehender Vorstellungen über die Wirkungsweise einer galvanischen Kette deren elektromotorische Kraft aus anderweitigen physikalischen Grössen mit ziemlicher Annäherung berechnet [...] haben ..." (translation by the agent: "... that here for the first time, from detailed ideas on how a galvanic chain acts, we have computed its e.m.f. with fair approximation from other physical quantities ...").

**p. 145, eq. (5) and Tab. III, IV.** n = anion transport number; (u−v)/(u+v) = 1 − 2n.

(5) E_I = 0.860 T · 2(n₂ − n₁) ln(p₁/p₂) × 10⁻⁴ Volt.

Tab. III, n at 18° (Loeb and Nernst, l.c. 958, 1888): AgClO₃ 0·505; AgNO₃ 0·527; AgClO₄ 0·516; AgO₃SC₉H₁₁ 0·287; AgO₃SC₆H₅ 0·346.

Tab. IV (observed by Nernst; 0·025 and 0·0025):

| Elektrolyte | E. K. beob. | 2(n₂−n₁) | quotient |
|---|---|---|---|
| AgClO₃, AgNO₃ | +0·0026 | +0·044 | 0·0591 |
| AgClO₃, AgClO₄ | +0·0016 | +0·022 | 0·0727 |
| AgClO₃, AgO₃SC₉H₁₁ | −0·0214 | −0·436 | 0·0491 |
| AgClO₃, AgO₃SC₆H₅ | −0·0146 | −0·318 | 0·0460 |

Recomputed: column III exact; quotients 0.0591, 0.0727, 0.0491, 0.0459 (last digit of row 4 differs by 1). Nernst gives no weight to rows 1–2 (p. 146: small n₂−n₁). Rows 3–4 give 0.73 and 0.69 × 10⁻⁴ (agent, /670), that is 15% and 20% below 0.860.

**p. 146.** Qualitative account: a liquid chain is like a compressed-gas reservoir with a leaking piston; "ein nicht umkehrbarer und von ihr untrennbarer Vorgang verbunden, nämlich die Diffusion". So the author says that the liquid chain is not reversible.

**pp. 147–148, §5, eqs. (6) and (7).** Definition: an electrode is reversible if a charge sent out and back needs no work. Work to move charge ε from P₁ to P₂ is (P₂−P₁)ε; charge +1 (cgs) carries 0·01118 g Ag. E = potential difference metal–electrolyte, the work to take +1 from the solution into the metal; p = osmotic partial pressure of the metal's ions. Change p to p+dp: dE = −V dp (compress the ions that move with +1 from p+dp to p); with pV = p₀: E = A − p₀ ln p, that is

(6) E = p₀ ln (P/p), "wo P dann eine andere Konstante ist";
(7) E = 0.860 T ln (P/p) × 10⁻⁴ Volt.

Assumptions: reversible electrode; ideal ion solution (pV = p₀); monovalent metal; P independent of p. No name for P on p. 148. Sign: E falls when p rises, so in modern terms E = φ(solution) − φ(metal), or φ_M − φ_S = (RT/F) ln(p/P). Electrodes reversible to the anion (silver coated with AgCl in a chloride) are introduced on p. 148.

### B.4 Page map, pp. 149–154 (leaves 162–167, IMG)

**pp. 148–149, electrodes reversible to the anion.** A metal coated with its insoluble salt, in a solution with the same anion (Ag with AgCl in KCl; Hg with calomel in ZnCl₂, "von Herrn v. Helmholtz [...] mehrfach angewendet"). It behaves "wie wenn sie etwa aus einer metallisch leitenden Modifikation des Chlors gefertigt wäre".

(8) E′ = p₀ ln (p/P′) = 0.860 T ln (p/P′) × 10⁻⁴ Volt (p: anion pressure).

p. 149–150: P and P′ belong to the electrode alone, not to the electrolyte; dimension of a pressure.

**pp. 150–153, §6, what P is (model of the time).** Analogy with vapour tension: in van 't Hoff's theory a dissolving body drives molecules into solution until their osmotic partial pressure equals its "Lösungstension" (p. 150; "was übrigens schon mehrfach vermutet worden ist"). p. 151: metals can go into solution as ions; "Hiernach besässe jedes Metall in Wasser eine eigentümliche Lösungstension, deren Grösse mit P bezeichnet werden möge." For P > p cations leave the metal; the solution becomes positive; a double layer forms (Helmholtz, Wied. Ann. 7, 337, 1879) and its field stops the process. p. 152: for P < p ions deposit; for P = p no potential difference; the amounts that move are very small; eqs. (6), (7) follow "auf einem neuen Wege". For p = 0 (pure water) every metal would take an infinite negative charge; Nernst links this to Helmholtz's result for a concentration cell with pure water (Berl. Sitzungsber. 1882, S. 836) and concludes that metals and pure water cannot coexist. The anion electrodes get an "elektronegative Lösungstension" P′; they are named "Elektroden zweiter Gattung" (the metal electrodes "erster Gattung").

p. 153, the author's own limit on P: the nature of the forces "kann bis zu einem gewissen Grade vorläufig unentschieden gelassen werden; viel wichtiger ist es zunächst, die mit ihm verbundene Arbeitsleistung zu berechnen." One may operate "mit dem Begriff der „elektrolytischen Lösungstension" [...] wenn man über seine physikalische Deutung auch noch im Unklaren ist" (translation by the agent: "... with the concept of electrolytic solution tension, even if its physical meaning is still unclear"). Other accounts named: Helmholtz (specific attraction of metals for electricity); G. Wiedemann, Elektrizität 1, 251 ff. (attraction between metals and ions); see also L. Sohncke, ZPC 3, 1, 1889.

Label: P enters as an integration constant (p. 148); "solution tension" is its interpretation (model of the time). No value of P is measured or printed on pp. 147–154.

**p. 154, §7, concentration cells, eqs. (9), (10).** Two kinds:
(II) Ag, 0·1 AgNO₃, 0·01 AgNO₃, Ag
(III) Hg, Hg₂Cl₂, 0·1 HCl, 0·01 HCl, Hg₂Cl₂, Hg
Many measurements exist for kind II. For kind III Nernst pointed out its theoretical use (l.c. 635, 1888); he knows of no measurement. The e.m.f. is the sum of the liquid junction (eq. 3) and the two electrode terms (eq. 7 or 8):

(9) E_II = p₀ ( ln (P/p₁) + (u−v)/(u+v) · ln (p₁/p₂) − ln (P/p₂) ) = p₀ · 2v/(u+v) · ln (p₂/p₁)
(10) E_II = 0.860 T · 2v/(u+v) · ln (p₂/p₁) × 10⁻⁴ Volt

p₁, p₂: osmotic pressure of the cation at the two electrodes. P cancels. The algebra is exact. Step 5 row R3 prints ln(p1/p2); the page prints ln(p₂/p₁).

### B.5 Page map, pp. 155–160 (leaves 168–173, IMG)

**p. 155, eq. (11).**

E_III = p₀ ( ln (p₁/P′) + (u−v)/(u+v) · ln (p₁/p₂) − ln (p₂/P′) ) = p₀ · 2u/(u+v) · ln (p₁/p₂)
(11) E_III = 0.860 T · 2u/(u+v) · ln (p₁/p₂) × 10⁻⁴ Volt

So the e.m.f. of concentration cells follows "aus den Gasgesetzen und den Überführungszahlen im absoluten Mass". For p₁ > p₂: E_III > 0 (current from concentrated to dilute), E_II < 0 (from dilute to concentrated). Divalent metals "durchaus keine Schwierigkeit"; §§ 7–8 keep to binary univalent electrolytes (a form with the valences is printed later, eqs. (18), (19), p. 176 and p. 179).

**pp. 155–156, the silver test.** Cell Ag | AgNO₃ 0·1 ‖ AgNO₃ 0·01 | Ag at 18°: observed (mean of many determinations, by Nernst) 0·055 V. v/(u+v) = 0·527 "nach übereinstimmenden Messungen von Hittorf, sowie von Loeb und mir". Printed:

E_II = 0.860 × 291 × 2 × 0.527 × 2.302 × 10⁻⁴ = 0·0608 Volt

Recomputed product: **0.06072**, which rounds to 0.0607, not 0.0608 (last-digit slip; 0.13%). Correction by conductivity: ln(8·86/1·017) = 2·302 × 0·940 (Kohlrausch, l.c. 195, 1885); printed E_II = 0·0572 V; recomputed 0.0571. Observed minus computed: −0.0021 V (4% of computed). Nernst: much less than the observational error, because of unequal silver electrodes in dilute solution.

**pp. 156–158, method for chains of type III.** Mercury under its insoluble salt ("Depolarisator"); Fig. 2, two tube pairs, four combinations averaged, repeated over 1–2 days; mean reliable "bis auf 1% bis 2%" in most cases. Test on KCl 0·1/0·01 (resistance readings, proportional to e.m.f.): without depolarizer 308, 314, 328, 329, 322 (means 320 / 323·2); with Hg₂Cl₂ 319, 326, 338, 332, 325 (328 / 330·2); with HgO 362, 351, 334, 334, 315 (339 / 333·5). The second mean leaves out the first reading; the paper states this and why. All six means recompute.

**pp. 158–160, definitive measurements** (by Nernst; μ₁, μ₂ in gram-equivalents per litre; E in volts). HCl: (0·105; 0·0180) 0·0710; (0·100; 0·0100) 0·0926; (1·00; 0·100) 0·0965; (1·00; 0·0010) 0·284, only the first two called fit for an exact test. AgCl–silver electrodes, 1·0/0·1: about 0·099. HBr (0·126; 0·0132) 0·0932. KCl (0·125; 0·0125) 0·0532. NaCl (same) 0·0402. LiCl (0·1; 0·01) 0·0354. NH₄Cl (0·1; 0·01) 0·0546 (uncertain). NaBr (0·125; 0·0125) 0·0417. Sodium acetate (same) about 0·066 (uncertain). NaOH (0·235; 0·0300) 0·0178. NH₃ (0·305; 0·0320) about 0·024 (uncertain). KOH (0·100; 0·010) about 0·034.

**p. 160, the two computed columns of Tab. V.** Column 5: eq. (11), Kohlrausch u, v of p. 133, with p₁/p₂ = k₁/k₂ (ratio of measured conductivities, Kohlrausch; for HBr and NaBr the values of HCl and NaCl are used). Column 6: p₁/p₂ = μ₁/μ₂, "d. h. ideale Elektrolyte".

### B.6 Page map, pp. 161–166 (leaves 174–179, IMG)

**p. 161, Tab. V** (IV observed by Nernst; V and VI computed by Nernst; square brackets mark values that he calls unsafe).

| I Elektrolyt | II μ₁ | III μ₂ | IV E beob. | V E ber. korr. | VI E ber. unkorr. |
|---|---|---|---|---|---|
| HCl | 0·105 | 0·0180 | 0·0710 | 0·0717 | 0·0736 |
| „ | 0·1 | 0·01 | 0·0926 | 0·0939 | 0·0962 |
| BrH | 0·126 | 0·0132 | 0·0932 | 0·0917 | 0·0940 |
| KCl | 0·125 | 0·0125 | 0·0532 | 0·0542 | 0·0565 |
| NaCl | 0·125 | 0·0125 | 0·0402 | 0·0408 | 0·0429 |
| LiCl | 0·1 | 0·01 | 0·0354 | 0·0336 | 0·0355 |
| NH₄Cl | 0·1 | 0·01 | 0·0546 | 0·0531 | 0·0554 |
| NaBr | 0·125 | 0·0125 | 0·0417 | 0·0404 | 0·0425 |
| [NaO₂C₂H₃ | 0·125 | 0·0125 | 0·066] | 0·0604 | 0·0636 |
| NaOH | 0·235 | 0·030 | 0·0178 | 0·0183 | 0·0188 |
| [NH₄OH | 0·305 | 0·032 | 0·024] | 0·0188 | 0·0293 |
| [KOH | 0·1 | 0·01 | 0·0348] | 0·0298 | 0·0307 |

Author's inference: apart from the bracketed rows the agreement of IV and V is "vortreffliche", "grossenteils bis auf weniger als 2 %", all differences inside the errors of observation and of u, v. Recomputed (IV − V)/V for the nine unbracketed rows: HCl −1.0% and −1.4%, HBr +1.6%, KCl −1.8%, NaCl −1.5%; LiCl +5.4%, NH₄Cl +2.8%, NaBr +3.2%, NaOH −2.7%. So 5 of 9 are within 2%. For LiCl the uncorrected value (0·0355) is nearer to observation than the corrected one.

**pp. 161–162, parts of the e.m.f.** Junction part 0.860 T (u−v)/(u+v) ln(p₁/p₂); electrode difference 0.860 T ln(p₁/p₂). For HCl the junction is 0·67 of the electrode part; for u ≫ v both are equal and add; for v ≫ u they cancel and the e.m.f. goes to zero; of the measured electrolytes NaOH comes nearest; LiOH would come nearer, "0·72fache" (recomputed (143−24)/167 = 0.713, so 0·71: last digit).

**pp. 162–164, §9, comparison with Helmholtz (cited: Berl. Sitzungsber. v. 26. November 1877; formula from J. Moser, Wied. Ann. 14, 61, 1881).** Helmholtz solved the problem "mittelst thermodynamischer Behandlungsweise", from vapour pressures; his formulas are not limited to dilute solutions but do not split the force into parts. Dilute form:

(12) E_II = (π₀−π)/π₀ · MS/H₂O · 0.000933 · π₀V₀ · v/(u+v) · ln(c₂/c₁) × 10⁻⁸ Volt

With M = 2m and Regnault's numbers at 20°, 2 × 0.000933 × π₀V₀ is printed as "0·02542 × 10⁻⁸ in absoluten cgs-Einheiten" (checked on an enlarged crop; the exponent must be +8, because eq. (12) multiplies by 10⁻⁸ to give volts). Then

(13) E_II = (π₀−π)/π₀ · mS/18 · 0.867 T · v/(u+v) · ln(p₂/p₁) × 10⁻⁴ Volt

(13) agrees with (10) only if (π₀−π)/π₀ · mS/18 = 2, that is

(14) (π₀−π)/π₀ = 2 ν₁/ν₂ (ν₁ = 1/m solute molecules, ν₂ = S/18 solvent molecules).

0.867 against 0.860 (0.8%): Nernst assigns this to non-ideal water vapour (Helmholtz) and H₂, O₂ (Nernst). The algebra of (14) is correct. The logic: consistency of two theories gives van 't Hoff's vapour-pressure law with the factor 2 of full dissociation.

p. 164, persons (quote, D): "Nun haben zuerst Herr van't Hoff, später Herr Planck den Satz durch thermodynamische Betrachtungen abgeleitet ..."; "Bekanntlich hat daher Herr Arrhenius die van't Hoffsche Dampfdruckformel dahin interpretiert, dass bei Elektrolyten die Jonen als freie Moleküle zu behandeln sind [...] und der gleiche Anlass war es, welcher Herrn Planck eine Dissociation in verdünnten Lösungen vermuten liess." Footnotes: van 't Hoff, Sv. Vet. Ak. Handlingar 21, Nr. 17, 1886, and ZPC 1, 494, 1887; M. Planck, Wied. Ann. 32, 489, 1887; Arrhenius, ZPC 2, 1888. Nernst lists four results: full agreement with Helmholtz; agreement with experiment (Tab. V); a better test of van 't Hoff's formula if Helmholtz is right; "ein dritter, neuer Weg" to that formula after van 't Hoff and Planck.

**pp. 164–165, judgement on Moser and Miesler.** Moser confirmed Helmholtz as far as vapour-pressure measurements allow (Wied. Ann. 14, 62, 1881); his later "elektromotorische Verdünnungskonstanten" (Wien. Sitzungsber. 92, 1885) Nernst calls "mindestens zwecklos". Miesler (Wien. Sitzungsber. 95 and 96, 1887; Monatshefte 8, 371, 1887): silver acetate 0·0107 V, silver nitrate 0·0162 V for a concentration ratio 1:2; eq. (10) at 18° gives 0·0129 and 0·0183 V; Miesler's numbers are good to 10–20% only. Recomputed: AgNO₃ (v/(u+v) = 0.527) 0.0183, exact. Silver acetate with the p. 133 mobilities (u = 42, v = 26) gives 0.0133, not 0.0129; 0.0129 needs v/(u+v) = 0.372; the number used is not stated (open).

**pp. 165–166, §10, two electrolytes.** (IV) Hg, Hg₂Cl₂, p KCl, p NaCl, Hg₂Cl₂, Hg, with equal chloride pressure p. By eq. (8) the two electrode forces are equal and opposite; only the liquid boundary acts. By superposition (p. 140) it does not depend on the common concentration. Measured (Nernst): 0·098 HCl / 0·100 KCl: E = 0·0275; 0·0098 HCl / 0·010 KCl: E = 0·0276.

Tab. VI (18°, gram-molecules per litre, calomel electrodes; the first electrolyte at the negative pole):

| Kombination | E.M.K. / Volt |
|---|---|
| 0·086 HCl, 0·1 KCl | 0·0215 |
| 0·086 HCl, 0·1 NaCl | 0·0265 |
| 0·086 HCl, 0·1 LiCl | 0·0299 |
| 0·1 KCl, 0·1 NaCl | 0·0040 |
| 0·1 KCl, 0·1 LiCl | 0·0069 |
| 0·1 NaCl, 0·1 LiCl | 0·0027 |

### B.7 Page map, pp. 167–181 (leaves 180–194, IMG)

**pp. 166–167, meaning of Tab. VI.** Each number is uncertain to 0·001 V. The HCl solution was chosen weaker (0·086 n) because strong acids are a little more dissociated than neutral salts. The page prints "In einer 0·086 normalen KCl-Lösung [...] wie derjenige in einer 0·1 normalen KCl-Lösung": the first "KCl" must be "HCl" (misprint). The left electrolyte always has the faster cation; the e.m.f. grows with the difference of cation mobilities. p. 167 footnote: a calculation of these junctions is not given here; "Implizite ist dies bereits in meinen Formeln der gemischten Diffusion geschehen." So the paper prints **no formula for the junction of two different electrolytes**. The later history of the HCl rows is in part D.2 (Planck 1890, p.575).

**p. 168.** "Diffusionsketten": the work comes from mixing without pressure change; comparison with the reversible processes of Boltzmann for the diffusion of two gases (L. Boltzmann, Wien. Sitzungsber. 78, 1878). Class: use of work.

**pp. 168–169, a combined cell (test of addition).** Hg, Hg₂Cl₂, 0·103 HCl, 0·0091 HCl, 0·0091 KCl, Hg₂Cl₂, Hg: observed E = 0·118 V at 18°. Printed parts: (1) electrodes, 0.860 T ln (0·103/0·0091) × 10⁻⁴ = 0·0613; (2) junction in HCl, with the conductivity ratio, 0·0394; (3) HCl|KCl from Tab. VI, 0·0215; sum 0·1222. Recomputed: part (1) is **0.0607**, not 0.0613; sum 0.1216. Also (1) uses the concentration ratio and (2) the conductivity ratio. With one ratio for both (from the printed 0·0394, ln(k₁/k₂) = 2.354), part (1) is 0.0589 and the sum 0.1198, against 0.118 observed (agent).

**Part (3) depends on the dissociation of HCl.** Nernst takes 0·0215 from the pair 0·086 HCl / 0·1 KCl, which in his 1889 model has equal ion pressures (p.169: "gleich konzentrierten (sehr verdünnten und daher vom gleichen Partialdruck der Ionen)"), so the choice was consistent for him. If HCl is as dissociated as KCl (the view of 1890), equal concentrations are equal ion pressures; the value then is near the observation at 0·0098 HCl / 0·010 KCl, 0·0276 V (p.166), and the sum is 0.0607 + 0.0394 + 0.0276 = 0.1277 V, 8% above the observed 0·118 V (the printed sum 0·1222 is 3.6% above). p.168 also says that taking out the 0·0091 HCl solution lowered the e.m.f. "um etwa 6 %". See part D.2.

**pp. 169–175, §11, thermocells** (outside the three ids). van 't Hoff: p = aμT. Chain V gives

(15) E_V = 0.860 [ T₁ (u₁−v₁)/(u₁+v₁) − T₂ (u₂−v₂)/(u₂+v₂) ] ln (μ₁/μ₂) × 10⁻⁴

(the line above (15) prints aT₁ for aT₂ in one logarithm). Chain VI: E_VI = ε + 0.860 (T₁ ln (aμT₁/P₁′) − T₂ ln (aμT₂/P₂′)) × 10⁻⁴; ε (thermal force in the solution), P₁′, P₂′ unknown (eq. 16). Two such chains against each other:

(17) E_VII = 0.860 (T₁ − T₂) ln (μ₁/μ₂) × 10⁻⁴ Volt

Tab. VII–IX test (17) through the quotient (E₂−E₁)/((t₂−t₁) ln(μ₁/μ₂)), units 10⁻⁴. Data by Nernst.

| electrolyte | μ₁; μ₂ | t₂−t₁ | E₁; E₂ | printed | recomputed |
|---|---|---|---|---|---|
| HCl | 0·2; 0·1 | 30−0 | 0·0104; 0·0132 | 1·3 | 1.35 |
| HCl | 0·2; 0·01 | 22−8 | 0·0050; 0·0085 | 0·83 | 0.83 |
| HCl | 0·1; 0·01 | 30−0 | 0·0132; 0·0179 | 0·69 | 0.68 |
| HCl | 0·1; 0·01 | 24−5 | 0·0082; 0·0115 | 0·76 | 0.75 |
| NaOH | 0·24; 0·06 | 37−0 | 0·0154; 0·0192 | **0·91** | **0.74** |
| NaOH | 0·24; 0·015 | 22−5 | 0·0072; 0·0099 | 0·58 | 0.57 |
| NaOH | 0·06; 0·015 | 37−0 | 0·0192; 0·0223 | 0·60 | 0.60 |
| LiCl | 0·1; 0·01 | 30−0 | 0·0195; 0·0254 | 0·86 | 0.85 |
| LiCl | 0·1; 0·01 | 22−8 | 0·0094; 0·0126 | 0·99 | 0.99 |

Printed means: 0·89, 0·70, 0·92; general mean 0·84, raised to 0·87 by the 3–4% dissociation correction, against 0·86. The first NaOH quotient is an arithmetic error on the page (checked on an enlarged crop). With recomputed rows the means are 0.90, 0.64, 0.92 and the general mean 0.82 (0.85 after the same correction).

p. 172: the current in the solution always went from the colder to the warmer electrode. Tab. X (NaCl, KCl) gives e.m.f. values only; the quotients "schwankten in ganz regelloser Weise von 0·4 bis 1·4 × 10⁻⁴" (p. 174).

**pp. 176–180, §12, galvanic elements; general valence is printed here.** Cell with one electrode reversible to the cation (valence w) and one to the anion (valence w′):

(18) E = (p₀/w) ln (P/p) + (p₀/w′) ln (P′/p′) + A

A: possible contact force of the two metals, "wahrscheinlich [...] Null oder wenigstens sehr klein" (G. Wiedemann). Consequences: at high dilution E can be made as large as we like (seen by A. Wright for the Clark cell and Helmholtz for the calomel cell). Calomel cell with ZnCl₂ (w = 2, chloride pressure 2p): E₁ − E₂ = (3/2) p₀ ln (μ₂/μ₁); comparison with Helmholtz (Berl. Sitzungsber. 2. Februar and 27. Juli 1882) gives (π₀−π)/π₀ = 3 ν₁/ν₂ (three ions). p. 178: Hg, Hg₂Cl₂, HCl, AgCl, Ag: E = p₀ ln (P₂′/P₁′) + A, independent of concentration; "fand ich bestätigt" (no numbers). Daniell cell (equal mobilities of Zn²⁺ and Cu²⁺, u; v of SO₄):

(19) E = (p₀/2) ( ln (P₁p₂ / (P₂p₁)) + (u−v)/(u+v) · ln (p₁/p₂) ) + A

concentration part p₀ · v/(u+v) · ln (p₂/p₁) (recomputed: exact). Tests by Wright and Thompson (data in Wiedemann, Elektrizität 4, II, 1255–1259, 1885).

**pp. 180–181, the author's close.** "Ausgehend von den Anschauungen [...] nach den Arbeiten von Hittorf, Clausius, Kohlrausch und in neuerer Zeit vornehmlich von van't Hoff, Ostwald und Arrhenius [...]". He calls the discrepancy in the liquid chains the only one, "nur nach wenigen Prozenten zählend" (his own p. 144 gives 6% and 13%). He asks for the solution tensions "im absoluten Masse zu ermitteln": they are **not determined** in this paper.

Thanks (p. 181, quote): "Zum Schlusse dieser Arbeit erfülle ich die angenehme Pflicht, meinem hochverehrten Chef, Herrn Professor W. Ostwald, für die vielfache Anregung bei Ausführung dieser Arbeit meinen herzlichsten Dank auszusprechen. Auch meinem verehrten Kollegen, Herrn Dr. J. Wagner, bin ich für die freundliche Überlassung titrierter Lösungen grossen Dank schuldig."

Dateline: "Leipzig, Zweites (physikalisch-)chemisches Laboratorium, Mai 1889."

## Part E. The modern proof that the chapter needs (agent; E.2 and E.3 checked in `cells.py`; E.4 by hand, its 1:1 case also in `cells.py`)

### E.1 Assumptions

| | Assumption | Kind | What Nernst has |
|---|---|---|---|
| A1 | Each ion is an ideal dilute solute: μ_i = μ_i° + RT ln c_i | approximation (limit c → 0) | p_i = p₀c_i (1888 p.615; 1889 p.131) |
| A2 | Speed = (D_i/RT) × force per mole; the same D_i for the osmotic force and the electric force: J_i = −D_i(∇c_i + z_i c_i F∇φ/RT) | model; the equality of the two frictions was justified later (Einstein 1905, later knowledge) | one force constant J per ion (1888 pp.618–621) |
| A3 | D_i does not depend on c; no ion acts on another except through φ; all salt is dissociated | approximation (limit c → 0) | stated, 1888 p.618 |
| A4 | Local neutrality Σ z_i c_i = 0 | approximation: holds over lengths much larger than the screening length | 1888 p.619, from "das Grundgesetz der Elektrostatik" |
| A5 | No net current: Σ z_i J_i = 0 | condition of the experiment | 1888 p.621, eq.(5) |
| A6 | No flow of the solvent | approximation | not stated |

A4 does not say that there is no field. The charges that make the field are too small to change the concentrations (Nernst puts them "auf der Oberfläche der diffundierenden Flüssigkeit", p.620; Planck 1890 criticises the assumption of no free charge in the interior).

### E.2 Diffusion of one salt M(ν+) X(ν−), charges z and −w, with ν+z = ν−w

c is the salt concentration, c+ = ν+c, c− = ν−c. D+, D− are the ion diffusivities.

1. Zero current, z J+ = w J−, gives D+(∇c + z c ∇ψ) = D−(∇c − w c ∇ψ), with ψ = Fφ/RT.
2. Therefore **∇φ = −(RT/F) · (D+ − D−)/(zD+ + wD−) · ∇ln c**.
3. Put this into J = J+/ν+: **J = −D ∇c with D = D+D−(z + w)/(zD+ + wD−)**.
4. For a 1:1 salt: D = 2D+D−/(D+ + D−). With D = RT × (mobility per mole) this is D = 2uvRT/(u + v). Nernst prints eq.(9), 1888 p.621, with p₀ and the factor 1.121 × 10⁻⁴; the letter R does not occur.

Status: exact theorem under A1–A6. Fick's law with a constant D is a result, not an assumption.

### E.3 The liquid junction

With the transference numbers t+ = zD+/(zD+ + wD−), t− = 1 − t+, step 2 reads ∇φ = −(RT/F)(t+/z − t−/w)∇ln c. The right side is a total differential, so the integral depends only on the two end concentrations and not on the shape of the boundary layer:

**φ(II) − φ(I) = (RT/F)(t+/z − t−/w) ln(c_I/c_II).**

1:1 salt: φ(II) − φ(I) = (RT/F) (u − v)/(u + v) ln(c_I/c_II). With c_I > c_II and u > v the dilute side is positive (1889 p.139). Status: exact theorem under A1–A6 for ONE electrolyte at two concentrations. It was first printed, as the earliest printing that this search found, in 1888 eq.(16), p.635, with 0.0235 V (the value at 0°).

The same junction for two different 1:1 electrolytes with a common anion, at equal total concentration c (Planck 1890 did the general case; 1889 prints no formula): the total c stays constant, so zero current gives ∇ψ = −(D1 − D2)∇c1/((D1 − D2)c1 + (D2 + D−)c). Integration from c1 = c (side I) to c1 = 0 (side II):

**φ(II) − φ(I) = (RT/F) ln((u1 + v)/(u2 + v)).**

### E.4 The concentration cell from reversible work (no P, no solution tension)

Take electrodes reversible to the anion (calomel), solution I of concentration c_I, solution II of c_II, with a liquid junction. Pass one faraday reversibly.

1. At the electrodes 1/w mole of anion goes into solution on one side and leaves solution on the other side.
2. At the junction the current is carried in the fractions t+ (cations) and t− (anions).
3. The net result is the transfer of t+/(ν+z) mole of salt from the concentrated solution to the dilute solution.
4. One mole of salt carries ν = ν+ + ν− moles of ions, so ΔG = ν RT ln(c_II/c_I) per mole of salt.
5. The electrical work F E is −ΔG (chapter 27: reversible electrical work at constant T and p). So

**E = t+ · (ν/(ν+z)) · (RT/F) ln(c_I/c_II).**

For a 1:1 salt: E = 2t+(RT/F) ln(c_I/c_II) = (2u/(u + v))(RT/F) ln(c_I/c_II). For electrodes reversible to the cation (silver): E = t− (ν/(ν−w))(RT/F) ln(c_I/c_II), for 1:1 = 2v/(u + v). These are Nernst's eqs. (9)–(10), (11) and, for general valence, (18)–(19).

The electrode constant P (solution tension) does not enter this derivation. P is needed only to split E into two electrode terms and one junction term.

### E.5 What is exact and what is approximate

| Statement of 1889 | Status |
|---|---|
| E = (2v/(u+v)) (RT/F) ln of the ratio, two solutions of one 1:1 salt | limiting law: exact as c → 0 |
| Factor 2 for full dissociation into two ions | exact in the limit |
| Use of the conductivity ratio in place of the concentration ratio (p.144) | approximation of the model of the time: it counts "inaktive Molekeln" and takes the free ions as ideal |
| Exact thermodynamic form at finite c | E = (ν/(ν+z)) (RT/F) ∫ t+ dln a±, with t+ inside the integral and a± the mean activity; it needs no separate junction potential (later knowledge) |
| Separate junction potential (u−v)/(u+v) | exact only in the ideal limit; at finite c the split into single-ion terms is a convention (later knowledge) |
| Values at 0.01–0.1 normal | approximate. Interionic forces lower the activity coefficient (Debye and Hückel 1923; later knowledge, not in the record of this chapter). |
| 0.860 × 10⁻⁴ T volt | RT/F = 0.8617 × 10⁻⁴ T volt today (0.2% more) |

Nernst's own route to eq.(1) is already a reversible-work argument (1889 pp.136–137): move ε′ = u/(u+v) of cation and ε″ = v/(u+v) of anion and integrate V dp. It is correct under the same assumptions.

## Part F. Chains of the result ids

### E:Nernst:R1. Diffusion of an electrolyte (1888)

| Step | Content | Where | Label |
|---|---|---|---|
| 1 | Osmotic pressure p = p₀c drives each dissolved substance; force per mole −(1/c)dp/dx | ZPC 2, p.615 | model of the time (van 't Hoff) |
| 2 | Terminal speed = force/K; so S = −(qz p₀/K) dc/dx, and Fick's law follows with k' = p₀/K | p.615, eq.(2) | exact under the assumptions |
| 3 | Ionic friction from conductivity: J = 0.8917 × 10⁴/u kg | p.618, eq.(3) | measurement equation (Kohlrausch) |
| 4 | Both ions have the same p (local neutrality) | p.619 | assumption |
| 5 | A potential P acts on both ions; zero current fixes dP/dx = (1/c)(u−v)/(u+v) dp/dx | p.621, eqs.(5),(6) | exact under the assumptions |
| 6 | Eq.(9): S = −1.121 × 10⁻⁴ qz p₀ · 2uv/(u+v) · dc/dx | p.621 | exact under the assumptions |
| 7 | Eq.(10): k = uv/(u+v) · 0.04768 × 10⁷ cm²/day at 18° | p.622 | number (recomputed 0.04766) |
| 8 | Comparison with 20 salts | pp.627–628, Tab.3 | measured finding against theory |

Gaps in the print: the signs and the single-ion potential P are handled by force balance, not by a flux equation; the no-solvent-flow assumption is not stated. The modern proof adds: the flux equation J_i with one D_i for both forces, A1–A6 of part E, general valence (the 1888 paper says that this "fällt es nicht schwer" but does not print it).

### E:Nernst:R2. The electrode, the "solution tension", and no E°

| Step | Content | Where | Label |
|---|---|---|---|
| 1 | Definition of a reversible electrode | ZPC 4, p.147 | definition |
| 2 | dE = −V dp with pV = p₀ gives E = A − p₀ ln p | pp.147–148 | exact for ideal ions |
| 3 | E = p₀ ln (P/p), P "eine andere Konstante" | p.148, eqs.(6),(7) | integration constant |
| 4 | P read as a pressure, the "elektrolytische Lösungstension" of the metal | pp.150–153; earliest printing found: Sitzungsber. 1889, pp.86–88 | model of the time |
| 5 | Electrodes reversible to the anion: E′ = p₀ ln (p/P′) | pp.148–149, eq.(8) | same |
| 6 | Eq.(18): E = (p₀/w) ln (P/p) + (p₀/w′) ln (P′/p′) + A | pp.176 ff. | A is the metal–metal contact term |

No standard electrode potential and no activity occur. The memoir has P, P′ (dimension of a pressure) and leaves their absolute values open (pp.180–181). The word "Aktivitätskoeffizient" occurs in 1888 in the sense of Arrhenius (fraction of dissociated molecules), not in the modern sense. The 1889 memoir does not use it (OCR search of the memoir text; only "inaktiven Molekeln", p.144). A modern reader can write P as exp of a standard potential, E° = (RT/nF) ln(P/p_ref), but that is a later translation.

### E:Nernst:R3. Junction and concentration cell (1888, 1889)

| Step | Content | Where | Label |
|---|---|---|---|
| 1 | Junction by integration of (6): 0.0235 (u−v)/(u+v) ln p₁/p₂ volt | 1888 p.635, eq.(16) | earliest printing found |
| 2 | Superposition principle: e.m.f. unchanged when all ion pressures are multiplied by n | 1889 pp.133–136 | argument with a gap that the author states (p.136), tested by experiment |
| 3 | Junction again by reversible work, eqs.(1)–(3): 0.860 T (u−v)/(u+v) ln(p₁/p₂) × 10⁻⁴ V | pp.136–138 | exact under the assumptions |
| 4 | Electrode forces (7), (8) | pp.147–149 | see R2 |
| 5 | Sum: E_II = 0.860 T · 2v/(u+v) · ln(p₂/p₁) × 10⁻⁴ (cation-reversible); P cancels | p.154, eqs.(9),(10) | exact algebra |
| 6 | E_III = 0.860 T · 2u/(u+v) · ln(p₁/p₂) × 10⁻⁴ (anion-reversible) | p.155, eq.(11) | same |
| 7 | General valence: eqs.(18),(19) | pp.176–180 | printed for valences w, w′ |
| 8 | Test of the silver cell: 0.0608 V computed (recomputed 0.0607), corrected 0.0572, observed 0.055 | pp.155–156 | measured finding |

The modern proof adds: the reversible-work derivation with the transference number (part E.4), which needs no P; the statement of the limit c → 0; activities for finite c.

## Part G. Measured findings

For each finding: (a) measurement equation; (b) data and who measured or averaged; (c) inference; (d) uncertainty.

**G1. Diffusion coefficients (1888, Tab.3).** (a) k from Fick's law. (b) Full table in part A.4. Measured: Scheffer, Schumeister, de Heen, Wroblewski; Graham computed by Stefan. Reduced to 18° and averaged: Nernst. Theory: eq.(10). (c) The authorʼs: agreement "lässt nichts zu wünschen übrig" (p.628). Agent's recomputation: mean signed deviation −3.5%, mean absolute 5.6%, largest 12.9%. (d) Author: k at least 5–8%, u and v 2–3%.

**G2. Mixed diffusion (1888, Tab.4, 5).** (a) weight ratio in the outer vessel against the ratio of ion speeds. (b) Marignac measured; Nernst computed III (part A). (c) Approximate theory: agreement for similar speeds (differences −0.08 to +0.13), disagreement as expected for very different speeds (HCl/KCl 3.0 against 5.3). (d) none given.

**G3. Liquid chain of one kind (1889, Tab. I).** (a) eq.(4). (b) Nernst: 0.0146 V and 0.0101 V. (c) Ratio 1.45 against ln10/ln5 = 1.43. Absolute values are 0.80 and 0.79 of eq.(4) (agent). (d) Electrometer and compensation to 1/10000 V (p.141); no error of the result printed.

**G4. Gas constant from liquid chains (Tab. II–IV).** (a) eqs.(4),(5) solved for the constant. (b) Part B.3; e.m.f. by Nernst; transport numbers by Loeb and Nernst. (c) Nernst finds 0.78 and 0.72 × 10⁻⁴ against 0.860 ("Discrepanz von 6 bez. 13%" after a conductivity correction). (d) Author: 1% error in u, v is enough to spoil the rows with small differences.

**G5. Silver concentration cell.** (a) eq.(10). (b) 0.055 V, mean of many determinations by Nernst; v/(u+v) = 0.527 from Hittorf and from Loeb and Nernst. (c) computed 0.0572 after correction. (d) none printed.

**G6. Twelve electrolytes with calomel electrodes (Tab. V).** (a) eq.(11) with conductivity ratio (column V) and with concentration ratio (column VI). (b) Part B.6; e.m.f. by Nernst, conductivities by Kohlrausch. (c) (observed − column V)/column V: HCl −1.0, −1.4%, HBr +1.6, KCl −1.8, NaCl −1.5, LiCl +5.4, NH₄Cl +2.8, NaBr +3.2, NaAc +9.3, NaOH −2.7, KOH +16.8, NH₄OH +27.7%. (d) means reliable to 1–2% in most cases (pp.156–158). Column V recomputes within 0.0003 V in 11 of 12 rows from Kohlrausch's conductivities interpolated in log m; the exception is the bracketed NH₄OH row: 0.0161 V recomputed against 0·0188 V printed (part D.1).

**G7. Junction of two electrolytes (§10, Tab. VI).** (a) By eq.(8) the electrode terms cancel. (b) Nernst, 18°. HCl|KCl 0.0275 V at 0.098/0.100 and 0.0276 V at 0.0098/0.010. (c) Independent of the common concentration. (d) each Tab. VI value uncertain to 0.001 V. The HCl rows are read at 0.086 normal; their meaning depends on the dissociation assigned to HCl (part D.2).

**G8. Thermocells (Tab. VII–IX).** (a) quotient (E₂−E₁)/((t₂−t₁) ln(μ₁/μ₂)), theory 0.860 × 10⁻⁴. (b) Nernst. (c) printed means 0.895, 0.697, 0.925, total 0.839; recomputed 0.904, 0.639, 0.923, total 0.822. (d) none printed.

**G9. Combined cell (pp.168–169).** (a) sum of three parts. (b) Nernst: 0.118 V at 18°. (c) printed sum 0.1222 V; part (1) recomputes 0.0607, not 0.0613; if HCl is as dissociated as KCl, part (3) is 0.0276 and the sum is 0.1277 V, 8% above observation (part B.7). (d) none printed.

## Part H. What Nernst says of the persons named in the task

| Person | 1888 | 1889 | Class |
|---|---|---|---|
| van 't Hoff | the osmotic-pressure "Hypothese" (pp.613, 637) | the basis (p.131); his vapour-pressure law (p.164) | use of work |
| Arrhenius | dissociation and "Aktivitätskoeffizient" (pp.618, 622, 637) | full dissociation (p.132); interpretation of van 't Hoff's law (p.164) | use of work |
| Ostwald | footnote on neutrality (p.619), temperature data (p.623) | "Ostwald und Nernst" (p.132); unpublished zinc data (Sitzungsber. p.89); thanks (p.181) | tie (D) and use of work |
| Planck | "vgl. auch Planck, Wied. Ann. 32, 499" (p.618) | second to derive van 't Hoff's law; his suspicion of a dissociation (p.164) | use of work |
| Boltzmann | not named | process for the work of gas diffusion (p.168) | use of work |

**Thanks (tie, quote, ZPC 4, p.181, IMG):** "Zum Schlusse dieser Arbeit erfülle ich die angenehme Pflicht, meinem hochverehrten Chef, Herrn Professor W. Ostwald, für die vielfache Anregung bei Ausführung dieser Arbeit meinen herzlichsten Dank auszusprechen. Auch meinem verehrten Kollegen, Herrn Dr. J. Wagner, bin ich für die freundliche Überlassung titrierter Lösungen grossen Dank schuldig." The 1888 paper thanks nobody.

## C. The earliest printing found of the cell theory: the Berlin Academy extract (January–February 1889)

Step 5 does not have this item. It is the earlier print of the e.m.f. theory.

- W. Nernst, "Zur Theorie umkehrbarer galvanischer Elemente", Sitzungsberichte der Königlich Preussischen Akademie der Wissenschaften zu Berlin 1889, pp. 83–95. "(Vorgelegt von Hrn. von Helmholtz am 17. Januar [s. oben S. 13].)" (p. 83, IMG, leaf 105). The issue with the Gesammtsitzung of 7 February ends on p. 95 "Ausgegeben am 14. Februar." (IMG, leaf 117).
- The minute (p. 13, IMG, leaf 33): 17 January, Gesammtsitzung, item 2: "Hr. von Helmholtz legte vor eine Abhandlung von Hrn. Dr. Nernst in Leipzig zur Theorie umkehrbarer galvanischer Elemente."
- Scan: https://archive.org/details/sitzungsberichte1889deut (leaf = page + 22 at pp. 83–95; p. 13 = leaf 33). Access: pp. 13, 83, 89, 95 IMG; other pages OCR.
- Content (page numbers from the OCR running heads): junction potential by reversible work, eqs. (1)–(3), pp. 84–85; thermocell, eq. (4), pp. 85–86; "Lösungstension" and earliest printing found of "elektrolytische Lösungstension", pp. 86–88; electrode force eq. (5), p. 88; concentration cell eq. (6), p. 89; silver test against Miesler, p. 90; comparison with Helmholtz and the vapour-pressure law with factor 2, pp. 90–92; calomel chains, eq. (11), p. 93; first table of measured against computed (HCl, HBr, LiCl, KCl), p. 94; split into parts, p. 95.
- p. 83 (quote, IMG): "Gelegentlich von Betrachtungen, welche ich kürzlich, anknüpfend an die in neuester Zeit vornehmlich von Hrn. van 't Hoff und Hrn. Arrhenius ausgearbeitete Theorie der Lösungen, angestellt habe, um einen Einblick in die Mechanik der Hydrodiffusion zu gewinnen, scheint sich in einfacher Weise eine Anschauung dafür ergeben zu haben, wie eine Gattung elektromotorischer Kräfte in Wirksamkeit tritt."
- p. 89 (quote, IMG), on a value of P: "Wie ich mir von Hrn. Ostwald gütigst mitgetheilten, noch nicht publicirten Beobachtungen entnehme, ladet sich Zink in seinen Salzen (ZnSO₄, ZnCl₂, ZnBr₂) bei den Concentrationen 1/2, 1/20 und 1/200 normal negativ; daraus wäre zu schliessen, dass die elektrolytische Lösungstension des Zinks in Wasser noch erheblich grösser, als der osmotische Druck dieses Metalls in einer 1/2 normalen Zinksalzlösung, etwa 2—3 Atmosphaeren anzunehmen ist." Label: a lower bound only, from unpublished data of Ostwald. The ZPC memoir does not repeat this passage.
- p. 90: the formula is derived for very high dilution and binary univalent electrolytes; for ZnSO₄ the factor is halved.
- p. 95 (IMG): LiCl junction/electrode ratio "0.39fache" (recomputed 30/78 = 0.385).
- The four cells of p. 94 are rows of Tab. V of May (HCl 0.0710/0.0717; HBr 0.0932/0.0917; LiCl 0.0354/0.0336; KCl 0.0532/0.0542).

## D. Inputs from other persons

### D.1 Kohlrausch 1885 (opened)

F. Kohlrausch, "Ueber das Leitungsvermögen einiger Electrolyte in äusserst verdünnter wässeriger Lösung", Ann. Phys. Chem. (Wiedemann) 26 (1885) 161 ff. Scan https://archive.org/details/sim_annalen-der-physik_1885_26_10 (leaf = page − 161 on pp. 195–197 and 214).

- p. 214 (IMG, leaf 53): "Ich setze die Beweglichkeiten der Ionen" K 52, NH₄ 50, Na 32, Li 24, Ag 42, H 272, ½Ba 30, ½Mg 26, ½Zn 24; Cl 54, J 55, NO₃ 48, **ClO₃ 42**, C₂H₃O₂ 26, OH 143. The page gives them for the concentration m = 0,1, the largest dilution with known transport numbers: they are **not** limiting mobilities.
- Nernst p. 133 prints ClO₃ = **43** (checked on an enlarged crop) and then uses 42/(42+42) = 0.50. So 43 is a copying error of the 1889 print. Nernst's list adds Br 55, which p. 214 does not give.
- pp. 195–197 (IMG, leaves 34–36), Tab. IV, 10⁸ k/m, mercury units, at m = 0,01 and 0,1: KCl 1147, 1047; NH₄Cl 1142, 1035; NaCl 962, 865; LiCl 875, 775; AgNO₃ 1017, 886; HCl 3416, 3244; KOH 2124, 1986; NaOH 1870, 1700; KC₂H₃O₂ 879, 784.

Result (agent): with these values, linear interpolation in log m, and eq. (11), column V of Tab. V recomputes within 0.0003 V for 11 of 12 rows (script `numbers_1889.py`). The exception is NH₄OH (0.0161 against 0.0188; conductivity of ammonia changes steeply with m; bracketed row). The two conductivity ratios printed on pp. 144 and 156 (10·47/1·147; 8·86/1·017) are m·(k/m) from p. 195 exactly.

### D.2. Planck 1890 (two papers) and Scheffer 1888

#### Planck, first paper (named only; outside the result ids)

M. Planck, "Ueber die Erregung von Electricität und Wärme in Electrolyten", Annalen der Physik und Chemie (Wiedemann), N. F. 39 (1890) 161 ff. Dateline "Berlin, December 1889" (OCR). Scan: https://archive.org/details/sim_annalen-der-physik_1890_39_2 (p.161 = leaf 0). Read: pp.162–163 (OCR only).

What the pages say (historical claim, D, OCR): Planck credits Nernst with the diffusion coefficients and the voltages that follow from the combined action of the partial osmotic pressures and the electrostatic forces of the ionic charges ("Nernst hat nämlich lediglich aus dem Zusammenwirken der osmotischen Partialdrucke und der von den Ladungen der Ionen ausgehenden electrostatischen Kräfte..."). Planck judges Nernst's assumption (no free electricity in the interior) as very nearly correct and sufficient for Nernst's purpose, but exact only for infinitely large ionic charges. Planck then gives a stricter treatment with electrostatics and hydrodynamics. Class: Judgement in print. The paraphrase after the quoted words is by the agent; check the image before the chapter quotes more.

#### Planck, second paper

M. Planck, "Ueber die Potentialdifferenz zwischen zwei verdünnten Lösungen binärer Electrolyte", Wied. Ann. 40 (1890) 561–576. Dateline "Berlin, Mai 1890". Read in part to the Physikalische Gesellschaft zu Berlin on 18 April 1890. Scan: https://archive.org/details/sim_annalen-der-physik_1890_40_8 (p.561 = leaf 0; p.575 = leaf 14).

p.561 (IMG), first words: "Die von Nernst aufgestellte und dann von mir strenger begründete Theorie der Electricitätserregung in verdünnten electrolytischen Lösungen..." Planck says that for two different solutions, Nernst's work and Planck's first paper covered only the same electrolyte at two concentrations. The new paper does the general case.

What it adds (exact theorem within the model; not derived again here): the potential difference between two dilute solutions of different binary electrolytes. For equal total concentration it reduces to 0,0577 Volt times the logarithm of a ratio of mobility sums (IMG/OCR as read; p.574 prints a formula with "0,02507 .log").

p.575 (IMG), table "beobachtet Volt / berechnet Volt":

| pair | observed (V) | computed (V) |
|---|---|---|
| HCl, KCl | +0,0285 | +0,0282 |
| HCl, NaCl | +0,035 | +0,0334 |
| HCl, LiCl | +0,040 | +0,0358 |
| KCl, NaCl | +0,0040 | +0,0052 |
| KCl, LiCl | +0,0069 | +0,0077 |
| NaCl, LiCl | +0,0027 | +0,0024 |

Text on p.575, word for word: "die drei ersten verdanke ich einer gütigen brieflichen Mittheilung des Hrn. Nernst, welcher seine Beobachtungen, die mit einer HCl-Lösung vom Gehalte 0,086 normal angestellt wurden, auf den Gehalt 0,1 normal umgerechnet hat." A footnote says that solubility observations made it very probable that HCl is only as strongly dissociated as the salts. Another footnote cites Nernst, ZPC 4, 166.

Footnote 2 on p.575 (IMG), word for word: "Erstere Verdünnung hatte Hr. Nernst deshalb gewählt, weil aus dem Leitungsvermögen folgen würde, dass eine HCl-Lösung dieser Concentration ebenso viel freie Cl-Ionen enthält, wie eine 0,1 normale Lösung von KCl, NaCl oder LiCl. Inzwischen hat sich aber aus Beobachtungen über die Beeinflussung der Löslichkeit von Salzen als höchst wahrscheinlich ergeben, dass HCl nur ebenso stark dissociirt ist, wie die genannten Salze, sodass äquivalente Lösungen auch gleichviel freie Ionen enthalten würden. Demgemäss ist in der Tabelle auch für HCl die Concentration 0,1 normal eingeführt. Die Zahl für HCl | KCl ist berechnet auf Grund der l. c. p. 166 mitgetheilten Beobachtungen für die Concentrationen 0,086 und 0,098 normal durch eine kleine Extrapolation; die beiden anderen Zahlen sind aus den Beobachtungen einfach durch Vergrösserung um denselben Bruchtheil erhalten und demgemäss unsicherer."

What follows (checked in `cells.py`):
1. Tie (D): by May 1890 Nernst had sent Planck recalculated values by letter. The date of the letter is not printed.
2. The method reproduces from Nernst's p.166: 0,0215 V (0·086 n HCl) and 0,0275 V (0·098 n HCl, both against 0·1 KCl) extrapolate to 0,0285 V at 0·1 n. The factor 1,326 applied to 0·0265 and 0·0299 gives 0,0351 and 0,0396 V.
3. **The two HCl data fit one theory if HCl is as dissociated as the salts** (Planck's footnote 2). Then the two calomel electrodes do not see equal chloride pressures, and eq.(8) gives an electrode term: E = junction − (RT/F) ln(0.1/c_HCl). With the Henderson mixture formula for the junction (later knowledge), the p.133 mobilities and 18°:

| HCl (normal) against salt (0.1) | junction | full cell | observed | observed − calculated |
|---|---|---|---|---|
| 0.086 / KCl | 0.0265 | 0.0227 | 0.0215 | −0.0012 |
| 0.098 / KCl | 0.0280 | 0.0275 | 0.0275 | 0.0000 |
| 0.086 / NaCl | 0.0320 | 0.0282 | 0.0265 | −0.0017 |
| 0.086 / LiCl | 0.0345 | 0.0307 | 0.0299 | −0.0008 |

Nernst states 0.001 V for each value; the residuals are 0 to 0.0017 V.
4. In Nernst's model of 1889, 0·086 n HCl has the same chloride-ion pressure as 0·1 n salt, so the electrode term is zero and each Tab. VI value is a pure junction. Under that model the values are low (for HCl|KCl, 0.0215 against 0.0282 of the equal-concentration formula of 1890). The difference comes from the dissociation assigned to HCl, which was revised by 1890. Planck's conversion uses one factor, 1.326, for all three rows; the formula above gives 1.240, 1.187 and 1.168, so his NaCl and LiCl values are the "unsicherer" ones, as he says.

#### Scheffer 1888

J. D. R. Scheffer, ZPC 2 (1888), p.401 (IMG, leaf 416 of the vol. 2 scan). Printed values: Harnstoff 7°5, k = 0·81; Chloralhydrat 9°, 0·55; Mannit 10°, 0·38. They agree with Nernst's Tab. 1 of 1888. The footnotes on p.401 cite Graham, Weber and Schuhmeister (Wien. Ber. 79, 603). Scheffer's electrolyte values that Nernst uses in Tab. 3 were not checked (not opened).

### D.3. Inputs: Fick 1855, Helmholtz 1877, Hittorf 1853

#### Fick 1855 (IMG, p.66)

A. Fick, "Ueber Diffusion", Annalen der Physik und Chemie (Poggendorff) 94 (1855) 59 ff. Scan: https://archive.org/details/sim_annalen-der-physik_1855_94_1 (p.59 = leaf 98; p.66 = leaf 105, tested).

p.66, the fundamental law, word for word: in time dt there passes from the layer at x to the next higher layer a quantity of salt "= −Q.k.(dy/dx) dt, wo Q die Oberfläche der Schicht und k eine von der Natur der Substanzen abhängige Constante bedeutet." (model of the time, built "Genau nach dem Muster der Fourier'schen Entwickelung für den Wärmestrom").

Misprint or sign slip on the same page (agent's finding): equations (1) and (2) are printed ∂y/∂t = −k(∂²y/∂x² + (1/Q)(dQ/dx)(∂y/∂x)) and ∂y/∂t = −k ∂²y/∂x². Conservation of salt with the flux −Qk ∂y/∂x gives the sign PLUS: ∂y/∂t = +k ∂²y/∂x². With the printed sign the equation would un-mix a solution. The book must not copy the printed sign without a note. Nernst 1888 uses the flux law (p.614, eq.(1)), not Fick's eq.(2), so Nernst's argument does not depend on the sign.

Not read: Fick's measurements (pp.67 ff.).

#### Helmholtz 1877 (IMG, pp.840, 845, 848, 849 of the collected edition)

H. v. Helmholtz, "Ueber galvanische Ströme, verursacht durch Concentrationsunterschiede; Folgerungen aus der mechanischen Wärmetheorie", Monatsberichte der Berliner Akademie, 26 November 1877; Wied. Ann. 3, 201–216; reprinted with a reworked ending as no. XLIV of Wissenschaftliche Abhandlungen, vol. 1, pp.840 ff. (a LATER printing; its footnote says the end was rewritten). Scan: https://archive.org/details/wissenschaftlic00helmgoog (p.840 = leaf 843; p.845 = leaf 848; p.848 = leaf 851; p.849 = leaf 852). The 1877 Monatsberichte and the Wied. Ann. 3 text were NOT opened.

- p.840: n is the "Ueberführungszahl ... auf das Kation bezogen"; the anion moves the share 1 − n.
- p.845: the work is the electrical work J(P_a − P_k) plus the work of the expanding water vapour, over a reversible process whose total mechanical work is zero.
- p.848, eq.(5a), "angenähert richtige Formel" for constant n: P_k − P_a = b · V₀ · (1 − n) · log (q_a/q_k), where q is the quantity of water per equivalent of salt and b is Wüllner's constant of vapour-pressure lowering (p₀ − p = b/q). The formula before it, (5), keeps a term q₀ = b/p₀.
- p.849: table for copper sulphate with copper electrodes, J. Moser's observations against the formula ("A beobachtet / A berechnet": 27/27,4; 25/23,8; 21/21,4; 16/15,8; 10/10,3, in thousandths of a Daniell cell).

Comparison with 1889: Nernst's §9 (pp.162–164, eqs. (12)–(14); part B) puts van 't Hoff's vapour-pressure law with the factor 2 for two ions into Helmholtz's formula and obtains his own cell formula, with the numerical check 0.867 against 0.860 (recomputed). Helmholtz did not count free ions; he took the constant b from vapour-pressure measurements. So the factor that Nernst derives from the number of ions is inside Helmholtz's measured b.

Nernst's footnote of 1888 (p.635, IMG) cites "Ges. Abh. 1, 840. 1882": Nernst read the reprint that is opened here.

Note for the chapter: the dependence on the transport number and the logarithm of the concentration ratio are Helmholtz's results of 1877/1878 (read here in the reprint with a rewritten ending; eq.(5a) is not checked against the 1877 Monatsbericht or Wied. Ann. 3). Nernst p.129 cites Helmholtz 1879; p.162 cites "Berl. Sitzungsber. v. 26. November 1877". Do not credit them to Nernst. Nernst's additions are the free-ion mechanism, the constant from the gas law (no vapour-pressure datum needed) and the cells with a second, sparingly soluble salt or two electrolytes.

#### Hittorf 1853 (IMG, p.203)

W. Hittorf, "Ueber die Wanderungen der Ionen während der Elektrolyse", Pogg. Ann. 89 (1853) 177 ff. Scan: https://archive.org/details/sim_annalen-der-physik_1853_89_6 (p.203 = leaf 30, tested).

Table for silver nitrate, column "Ueberführung des Silbers", nine solutions from 1 part salt in 2,48 parts water to 1 in 247,3: 53,2; 52,2; 50,5; 49; 47,5; 47,3; 47,4; 47,4; 47,6 percent. Hittorf's mean of the last five (dilute) solutions: "47,44 Proc. Mittel". Hittorf's words: "Bei der Lösung V. erreicht die Einwirkung des Wassers eine Gränze. Eine gröfsere Verdünnung ändert die Zahl nicht weiter."

Recomputation: the mean of 47,5; 47,3; 47,4; 47,4; 47,6 is 47,44. The anion share is 100 − 47,44 = 52,56 %, against Nernst's v/(u+v) = 0·527 "nach übereinstimmenden Messungen von Hittorf, sowie von Loeb und mir" (p.156). The difference 0.0014 is within the spread of Hittorf's five dilute values (47,3 to 47,6). Loeb and Nernst's numbers were not opened.

#### Inputs not opened (record)

Kohlrausch 1879 (Wied. Ann. 6); Loeb and Nernst, ZPC 2, 948/956 (transport numbers); Ostwald and Nernst, ZPC 3, 120; J. Moser, Wied. Ann. 14, 61 (1881); Miesler, Wien. Sitzungsber. 95, 642; Boltzmann, Wien. Sitzungsber. 78 (1878); Helmholtz, Berl. Sitzungsber. 1882 and Wied. Ann. 7 text; the diffusion measurers other than Scheffer (Graham, Long, Schuhmeister, de Heen, H. F. Weber).

## Part I. Ledger entries (prefix L30-N)

### L30-N01
- claim: Nernst dated the diffusion paper July 1888 at the physical-chemical laboratory in Leipzig; the issue with it was given out on 11 September 1888.
- class: date
- source: W. Nernst, "Zur Kinetik der in Lösung befindlichen Körper. I. Theorie der Diffusion", Zeitschrift für physikalische Chemie 2 (1888) 613–637, first printing, p. 637.
- type: D
- quote: "Leipzig, Physikalisch-chemisches Laboratorium. Juli 1888."
- translation: "Leipzig, physical-chemical laboratory. July 1888." (translation by the agent)
- edition opened: https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2, leaf 652, IMG
- limits: The date of issue is read by OCR on the contents leaf of the volume, not on an image.

### L30-N02
- claim: The diffusion paper of 1888 already prints the potential difference between two solutions of one salt at two concentrations, 0.0235 (u−v)/(u+v) log. p1/p2 volt.
- class: content of a paper
- source: W. Nernst, "Zur Kinetik der in Lösung befindlichen Körper. I. Theorie der Diffusion", Zeitschrift für physikalische Chemie 2 (1888) 613–637, first printing, p. 635, section 8.
- type: D
- quote: "wir finden somit für den Potentialunterschied E zweier Lösungen desselben Salzes aber verschiedener Konzentration"
- translation: "thus we find for the potential difference E of two solutions of the same salt but of different concentration" (translation by the agent)
- edition opened: https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2, leaf 650, IMG
- limits: Earliest printing that this search found; the constant holds at 0 degrees C.

### L30-N03
- claim: Nernst wrote that the diffusion theory drew on the hypotheses of van 't Hoff and Arrhenius and that they held up well.
- class: content of a paper
- source: W. Nernst, "Zur Kinetik der in Lösung befindlichen Körper. I. Theorie der Diffusion", Zeitschrift für physikalische Chemie 2 (1888) 613–637, first printing, p. 637.
- type: D
- quote: "hierbei mussten, um von anschaulichen Vorstellungen geleitet zu werden, die van't Hoffsche Hypothese vom osmotischen Druck und die Arrheniussche Hypothese von der elektrolytischen Dissociation herangezogen werden; dieselben schienen in der That sich auch hier auf das Beste zu bewähren."
- translation: "here, to be guided by clear pictures, van 't Hoff's hypothesis of osmotic pressure and Arrhenius's hypothesis of electrolytic dissociation had to be drawn on; they indeed seemed to prove themselves here too in the best way." (translation by the agent)
- edition opened: https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2, leaf 652, IMG
- limits: A use of work, not a meeting.

### L30-N04
- claim: In 1888 Nernst named Hall, von Ettingshausen and the author as observers of effects in metals that have an analogue in electrolytes.
- class: cross-over
- source: W. Nernst, "Zur Kinetik der in Lösung befindlichen Körper. I. Theorie der Diffusion", Zeitschrift für physikalische Chemie 2 (1888) 613–637, first printing, p. 637.
- type: D
- quote: "mit den von Hall, von v. Ettingshausen und mir an Metallen, die von einem galvanischen oder Wärmestrome durchflossen und der Einwirkung eines Elektromagnets ausgesetzt sind, beobachteten Erscheinungen in einer überraschenden Analogie stehen."
- translation: "stand in a surprising analogy to the phenomena observed by Hall, by von Ettingshausen and by me on metals that carry a galvanic or heat current and are exposed to an electromagnet." (translation by the agent)
- edition opened: https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2, leaf 652, IMG
- limits: The paper does not say where or when the work on metals was done.

### L30-N05
- claim: On 17 January 1889 Helmholtz presented an extract of Nernst's cell theory to the Berlin Academy.
- class: act
- source: Sitzungsberichte der Königlich Preussischen Akademie der Wissenschaften zu Berlin, 1889, p. 13, minute of the Gesammtsitzung of 17 January.
- type: D
- quote: "Hr. von Helmholtz legte vor eine Abhandlung von Hrn. Dr. Nernst in Leipzig zur Theorie umkehrbarer galvanischer Elemente."
- translation: "Mr von Helmholtz presented a paper by Dr Nernst of Leipzig on the theory of reversible galvanic elements." (translation by the agent)
- edition opened: https://archive.org/details/sitzungsberichte1889deut, leaf 33, IMG
- limits: The act does not show that Nernst was in Berlin or that the two met.

### L30-N06
- claim: Ostwald communicated unpublished observations on zinc to Nernst, and Nernst inferred from them a lower bound of the solution tension of zinc.
- class: tie
- source: W. Nernst, "Zur Theorie umkehrbarer galvanischer Elemente", Sitzungsberichte der Königlich Preussischen Akademie der Wissenschaften zu Berlin, 1889, 83–95, first printing, p. 89.
- type: D
- quote: "Wie ich mir von Hrn. Ostwald gütigst mitgetheilten, noch nicht publicirten Beobachtungen entnehme, ladet sich Zink in seinen Salzen"
- translation: "As I take from observations, not yet published, that Mr Ostwald kindly communicated to me, zinc in its salts becomes charged" (translation by the agent)
- edition opened: https://archive.org/details/sitzungsberichte1889deut, leaf 111, IMG
- limits: The sentence continues with the salts, the concentrations and the sign (negative).

### L30-N07
- claim: Nernst left the physical meaning of the solution tension open and used it as a quantity of work.
- class: content of a paper
- source: W. Nernst, "Die elektromotorische Wirksamkeit der Jonen", Zeitschrift für physikalische Chemie 4 (1889) 129–181, first printing, p. 153.
- type: D
- quote: "mit dem Begriff der „elektrolytischen Lösungstension" operieren darf, wenn man über seine physikalische Deutung auch noch im Unklaren ist."
- translation: "one may operate with the concept of electrolytic solution tension, even if one is still unclear about its physical meaning." (translation by the agent)
- edition opened: https://archive.org/details/sim_zeitschrift_physikalische_chemie_1889_4, leaf 166, IMG
- limits: The earliest printing found of the name "elektrolytische Lösungstension" is the extract of January 1889.

### L30-N08
- claim: Nernst thanked Ostwald as chief for much stimulation and J. Wagner for titrated solutions.
- class: tie
- source: W. Nernst, "Die elektromotorische Wirksamkeit der Jonen", Zeitschrift für physikalische Chemie 4 (1889) 129–181, first printing, p. 181.
- type: D
- quote: "Zum Schlusse dieser Arbeit erfülle ich die angenehme Pflicht, meinem hochverehrten Chef, Herrn Professor W. Ostwald, für die vielfache Anregung bei Ausführung dieser Arbeit meinen herzlichsten Dank auszusprechen. Auch meinem verehrten Kollegen, Herrn Dr. J. Wagner, bin ich für die freundliche Überlassung titrierter Lösungen grossen Dank schuldig."
- translation: "To close this work I fulfil the pleasant duty of expressing to my much honoured chief, Professor W. Ostwald, my most cordial thanks for the manifold stimulation in carrying out this work. I also owe great thanks to my esteemed colleague Dr J. Wagner for kindly letting me have titrated solutions." (translation by the agent)
- edition opened: https://archive.org/details/sim_zeitschrift_physikalische_chemie_1889_4, leaf 194, IMG
- limits: none

### L30-N09
- claim: The 1889 memoir does not determine the constants that characterise the electrodes and gives no standard potential.
- class: content of a paper
- source: W. Nernst, "Die elektromotorische Wirksamkeit der Jonen", Zeitschrift für physikalische Chemie 4 (1889) 129–181, first printing, p. 181.
- type: D
- quote: "welche die umkehrbaren Elektroden charakterisieren, im absoluten Masse zu ermitteln, einen wesentlichen Fortschritt in der Beantwortung der Fragen versprechen dürfen"
- translation: "[methods] to determine in absolute measure [the quantities] that characterise the reversible electrodes may promise an essential advance in answering the questions" (translation by the agent)
- edition opened: https://archive.org/details/sim_zeitschrift_physikalische_chemie_1889_4, leaf 194, IMG
- limits: The sentence begins on p. 180. The absence of a standard potential is a finding from a reading of the whole memoir and an OCR search.

### L30-N10
- claim: For concentration cells with mercury salt electrodes, Nernst wrote in 1888 that measurements had been in progress for some time.
- class: act
- source: W. Nernst, "Zur Kinetik der in Lösung befindlichen Körper. I. Theorie der Diffusion", Zeitschrift für physikalische Chemie 2 (1888) 613–637, first printing, p. 635.
- type: D
- quote: "Ich bin seit längerer Zeit damit beschäftigt, die Konzentrationsströme in Säuren und solchen Salzen, deren Metalle als Elektroden nicht verwendet werden können, in der Weise zu messen"
- translation: "I have been occupied for some time with measuring the concentration currents in acids and in such salts whose metals cannot be used as electrodes, in the following way" (translation by the agent)
- edition opened: https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2, leaf 650, IMG
- limits: No numbers are printed in 1888.

### L30-N11
- claim: By May 1890 Nernst had sent Planck by letter the HCl observations recalculated from 0.086 to 0.1 normal.
- class: tie
- source: M. Planck, "Ueber die Potentialdifferenz zwischen zwei verdünnten Lösungen binärer Electrolyte", Annalen der Physik und Chemie 40 (1890) 561–576, first printing, p. 575.
- type: D
- quote: "die drei ersten verdanke ich einer gütigen brieflichen Mittheilung des Hrn. Nernst, welcher seine Beobachtungen, die mit einer HCl-Lösung vom Gehalte 0,086 normal angestellt wurden, auf den Gehalt 0,1 normal umgerechnet hat."
- translation: "the first three I owe to a kind written communication from Mr Nernst, who has recalculated the observations, made with an HCl solution of 0.086 normal, to 0.1 normal." (translation by the agent)
- edition opened: https://archive.org/details/sim_annalen-der-physik_1890_40_8, leaf 14, IMG
- limits: The date of the letter is not printed; the letter was not found.

### L30-N12
- claim: Planck described the theory in 1890 as set up by Nernst and then founded more strictly by Planck.
- class: content of a paper
- source: M. Planck, "Ueber die Potentialdifferenz zwischen zwei verdünnten Lösungen binärer Electrolyte", Annalen der Physik und Chemie 40 (1890) 561–576, first printing, p. 561.
- type: D
- quote: "Die von Nernst aufgestellte und dann von mir strenger begründete Theorie der Electricitätserregung in verdünnten electrolytischen Lösungen"
- translation: "The theory of the excitation of electricity in dilute electrolytic solutions, set up by Nernst and then founded more strictly by me" (translation by the agent)
- edition opened: https://archive.org/details/sim_annalen-der-physik_1890_40_8, leaf 0, IMG
- limits: This is Planck's own account of the relation; a judgement in print.

### L30-N13
- claim: Nernst compared the diffusion cell with a process that Boltzmann devised to get the maximum work from the diffusion of two gases.
- class: content of a paper
- source: W. Nernst, "Die elektromotorische Wirksamkeit der Jonen", Zeitschrift für physikalische Chemie 4 (1889) 129–181, first printing, p. 168.
- type: D
- quote: "so werden wir auf die von Herrn Boltzmann zu dem Zweck ersonnenen Prozesse hingewiesen, um die bei der Diffusion zweier Gase unter gleichem Druck in maximo zu gewinnende Arbeit zu erhalten."
- translation: "so we are referred to the processes that Mr Boltzmann devised to obtain the maximum work that can be gained in the diffusion of two gases at equal pressure." (translation by the agent)
- edition opened: https://archive.org/details/sim_zeitschrift_physikalische_chemie_1889_4, leaf 181, IMG
- limits: A use of work (Wien. Sitzungsber. 78, 1878); it does not show that Nernst worked in Boltzmann's laboratory.

## Part K. Episode proposals

**K1. Diffusion (July 1888).** Dated act: Nernst dates the paper in Leipzig, July 1888 (ZPC 2, 637; issued 11 September 1888). Work: D from osmotic pressure and ion mobilities, E:Nernst:R1 (pp.613–633), and the junction formula (pp.634–636). Next dated act: 17 January 1889, Helmholtz presents the extract.

**K2. The cell (January to May 1889).** Dated act: Helmholtz lays the extract before the Berlin Academy on 17 January 1889 (Sitzungsber. p.13); the last part is issued on 14 February. Work: electrode and concentration cell, "elektrolytische Lösungstension", first table of measured against computed (pp.83–95), E:Nernst:R2, R3. Next dated act: the full memoir, dated Leipzig, May 1889, with the thanks to Ostwald and J. Wagner; issued 20 August 1889.

**K3. Planck takes it up (December 1889 to May 1890).** Dated act: Planck dates the first paper Berlin, December 1889. Work: stricter theory, then the junction of two different electrolytes (Wied. Ann. 40, 561–576, dated May 1890; read in part 18 April 1890), with HCl values that Nernst sent by letter. Next dated act: none fixed by this search.

No motive is given in any of these; do not add one.

## Part L. Not found, not opened, open

- **Habilitation.** EVIDENCE.md row P2 has, marked as recollection, that the 1889 text was also the Leipzig Habilitation thesis. The pages opened do not say this. Not checked.
- **Dates of receipt** of the two ZPC papers: none printed.
- **Nernst's letter to Planck:** not found; only Planck's report of it.
- **Ostwald's zinc data:** not published at the time of the extract; not found.
- **Silver acetate** (p.165): 0.0129 V needs v/(u+v) = 0.372; the p.133 mobilities give 0.0133 V. Which number Nernst used is open.
- **Dissociation of HCl:** Planck (1890) names solubility observations as the reason for the revision; those observations were not looked up.
- **Discrepancy of the liquid chains** (6% and 13%, p.144): Nernst leaves it open. The activity correction is later knowledge; this search did not compute it.
- **Planck 1890, first paper:** end page not determined.
- **Junction uniqueness** in the superposition argument: the author states the gap (p.136).
- **Thermocell theory** (§11) and Tab. X: read for the page map only; not proved again (outside the three ids).
- **Scans:** the printed text of the 1877 Monatsbericht and of Wied. Ann. 3 (Helmholtz) was not opened. Other unopened inputs are listed in part D.3.
- **Planck 1890, first paper:** read pp.162–163 by OCR only.
- **Sitzungsberichte:** pp.13, 83, 89, 95 on images; other pages by OCR.
- **Sites:** no site refused a request. All scans are from archive.org.
- **Lives** (where Nernst studied and worked, including Boltzmann's and Ettingshausen's laboratory): not searched here; see the lives task.
