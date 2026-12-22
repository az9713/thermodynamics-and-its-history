STATUS: COMPLETE

# Chapter 33, task laws: Kirchhoff, Stefan, Bartoli, Boltzmann

## 1. Summary for the main agent

**Sequence.** Kirchhoff (Pogg. Ann. 109, pp.275-301, "Heidelberg, im Januar 1860"): the ratio of emissive to absorptive power is one function of wavelength and temperature (pp.276, 291); black body defined (p.277); proof by perfect mirrors, a thin non-absorbing plate and Fourier's theorem (pp.277-291); cavity statement (§16, pp.300-301). A less general proof went to the Berlin Academy on 15 December 1859 (footnote p.298).
Stefan (Wien. Ber. 79 II, pp.391-428, session 20 March 1879): assumes that the heat radiated is proportional to T^4 (p.392) and tests this on other persons' data (Dulong and Petit, pp.391-407; de la Provostaye and Desains, pp.407-410; Draper and Ericsson, pp.420-425); absolute value pp.411-420; Sun pp.425-428.
Bartoli (1876, reprinted in Nuovo Cimento 15, 1884, pp.193-202): a mirror cycle carries heat from cold to hot unless moving the mirrors costs work; pressure is the simplest of the hypotheses.
Boltzmann (Wied. Ann. 22, 1884): first paper (pp.31-39, "Graz, im März 1884") discusses Bartoli and goes from Stefan's law to a pressure; second paper (pp.291-294) goes from Maxwell's pressure, psi/3, and the second law to psi = c t^4.

**Flags.**
1. Boltzmann p.35 prints pi phi/c for the energy density; the correct value is 4 phi/c (ratio 1.27). The second paper uses 4 phi without saying that it corrects.
2. Boltzmann pp.293-294 supports the conjecture that each wavelength is a fixed fraction of the total at all temperatures. This is false.
3. Boltzmann p.35 reports a hole in an isothermal enclosure used as a black body (March 1884), with no results.
4. Stefan does not restrict the law to black bodies. His first prompt was Wüllner's remark on Tyndall's wire (p.421).
5. All fourth-power quotients of Stefan pp.407-410 recompute. His Dulong-Petit quotients use a^100 = 2.146 (18 of 19 rows). Print errors: p.416 "0·3416" for 0.3146; p.419 "0·915" against 0·905; Draper list has 12 values for 13 rows.
6. Bartoli's print reports no detected pressure in Bartoli's own experiments.
7. Ties: Boltzmann was Stefan's student and then assistant (Boltzmann, p.102 of Populäre Schriften). Boltzmann had one passing contact with Kirchhoff about 17 years before 1887 (same book, pp.51-52). No Bartoli-Boltzmann letter found.

**Corrections to the chapter entry.** Kirchhoff 1860 and Stefan 1879 are now IMG (not "NO"). Date Kirchhoff's law from 15 December 1859, full proof January 1860. Bartoli belongs in the inputs.

## 2 to 5. Heads, symbols, page maps, chains (one block for each paper)

### Paper: Kirchhoff 1860 (question 1)

#### Head

G. Kirchhoff, "IV. Ueber das Verhältniſs zwischen dem Emissionsvermögen und dem Absorptionsvermögen der Körper für Wärme und Licht", Annalen der Physik und Chemie (Poggendorff) 109, pp. 275-301. Signed "Heidelberg, im Januar 1860" (p. 301, IMG). Figures: Taf. III. Scan `https://archive.org/details/sim_annalen-der-physik_1860_109_2`; image index = page - 193 (p. 275 = n82; tested). IMG: pp. 275-277, 280, 281, 283, 291, 292, 296-298, 300, 301; the other pages were read in machine text (OCR). First printing. The year of this issue is 1860; month of issue not found.

#### Symbols

| symbol | meaning in the print | page | modern |
|---|---|---|---|
| E d lambda | intensity, between lambda and lambda + d lambda, of the component polarised in plane a, sent through the openings 1 and 2; E = "Emissionsvermögen" | 276-277 | spectral power of one polarisation in a given pencil |
| A | ratio of absorbed to incident intensity, "Absorptionsvermögen" | 277 | spectral directional absorptivity |
| e | E of a black body | 277 | |
| J | function of wavelength and temperature only: e = J w1 w2 / s^2 | 283 | B_lambda(T)/2 (one polarisation) |
| w1, w2; s | projections of the openings normal to the pencil; their distance | 283 | |
| r; rho; p | reflectivity factor of a thin plate P, r = rho sin^2(p/lambda) | 280-281 | |

**Which quantity.** J is the intensity of ONE polarised ray per unit projected areas and unit distance squared, per unit wavelength. It is not the cavity energy density and not the emissive power of a surface.

#### Page map and chain

- **p. 275-276.** The one-kind-of-ray form of the law is old; De la Provostaye and Desains confirmed it for dark rays. Claim (p. 276, italic in print): "Das Verhältniſs zwischen dem Emissionsvermögen und dem Absorptionsvermögen ... ist für alle Körper bei derselben Temperatur dasselbe." Excluded: electrified, phosphorescent, fluorescent bodies; all absorbed rays become heat.
- **p. 277. Black body (definition; first use in this paper), IMG:** "Der Beweis ... beruht auf der Annahme, daſs Körper denkbar sind, welche bei unendlich kleiner Dicke alle Strahlen, die auf sie fallen, vollkommen absorbiren ... Ich will solche Körper vollkommen schwarze, oder kürzer schwarze, nennen." (translation by the agent: "... that bodies are conceivable which, at an infinitely small thickness, absorb all rays that fall on them ... I will call such bodies perfectly black, or more briefly black.") **A1:** existence of such bodies.
- **§2, pp. 277-279.** Body C in a black enclosure at one temperature, inside a perfectly reflecting shell (**A2: perfect mirrors**). Opening 2 closed by a black surface, then by a concave mirror. Equality of absorbed and emitted heat in both cases (**A3: thermal equilibrium persists; second-law type premise, not named**) gives: total intensity from C through 1 and 2 equals that of a black surface at 2. Diffraction is neglected (footnote p. 278).
- **§3, pp. 279-282. Each wavelength separately.** A thin plate P that neither emits nor absorbs (**A4**), at the polarising angle, with index infinitely close to 1; r = rho sin^2(p/lambda). Balance gives Int d lambda (e - e') r^2 = 0 (p. 280), then Int d lambda (e - e') rho^2 sin^4(p/lambda) = 0 for every p (p. 281). Kirchhoff writes sin^4 x = (cos 4x - 4 cos 2x + 3)/8, differentiates twice in p, sets alpha = 2/lambda, f(alpha) = (e - e') rho^2, gets Int d alpha f(alpha)(cos 2p alpha - cos p alpha) = 0, then by Fourier's theorem f(alpha/2) = 2 f(alpha); so f vanishes or grows without bound as alpha -> 0 (lambda -> infinity); e, e' stay finite and rho < 1, so e = e'. Agent check: the algebra is correct. **Gaps:** differentiation under the integral, uniqueness of the Fourier transform, boundedness at long wavelengths are assumed, not shown.
- **§4, pp. 282-283.** e has no linearly polarised part (rotate C about the pencil). The absence of circular polarisation is NOT proved: "Der Beweis dafür soll aber hier nicht geführt werden" (p. 283); the black bodies used are assumed to have this property. **Gap, stated by the author.**
- **§5, p. 283.** e = J w1 w2 / s^2, "wo J nur eine Function der Wellenlänge und der Temperatur bedeutet." §§6-7: C may be replaced by the surface filling opening 1; e is unchanged if 1 and 2 are exchanged.
- **§§8-10, pp. 283-290.** Reciprocity for any refracting, reflecting, absorbing bodies between 1 and 2, using the principle of least time and Helmholtz's reciprocity remark (Physiologische Optik, p. 169, quoted p. 286-287; footnote: not valid with magnetic rotation of polarisation or fluorescence). **A5.** [OCR]
- **§11, pp. 289-292.** Same plate method with an arbitrary body C: Int d lambda (E - A e) A r^2 = 0, hence **E/A = e = J w1 w2 / s^2** (p. 291, IMG). Restriction (no finite part of the pencil thrown back to surface 2) removed by an infinitely small turn of C (p. 291-292).
  - p. 292 (IMG): "Es ist eine Aufgabe von hoher Wichtigkeit, diese Function zu finden. ... trotzdem scheint die Hoffnung gegründet, sie durch Versuche ermitteln zu können, da sie unzweifelhaft von einfacher Form ist, wie alle Functionen es sind, die nicht von den Eigenschaften einzelner Körper abhängen, und die man bisher kennen gelernt hat." (translation by the agent: "It is a task of great importance to find this function ... the hope seems justified that it can be found by experiments, since it is without doubt of simple form, like all functions known so far that do not depend on the properties of particular bodies.")
- **§§12-15, pp. 292-300.** All bodies begin to glow red at the same temperature; reversal of the Li and Na lines; sodium in the solar atmosphere; tourmaline emits polarised light (tested by Kirchhoff).
  - p. 292 (IMG): as temperature rises "bei jeder Temperatur Strahlen von einer entsprechenden Wellenlänge auftreten, während die Intensität der Strahlen gröſserer Wellenlängen wächst."
- **§16, pp. 300-301 (IMG). The cavity statement:** "Wenn ein Raum von Körpern gleicher Temperatur umschlossen ist, und durch diese Körper keine Strahlen hindurchdringen können, so ist ein jedes Strahlenbündel im Innern des Raumes seiner Qualität und Intensität nach gerade so beschaffen, als ob es von einem vollkommen schwarzen Körper derselben Temperatur herkäme, ist also unabhängig von der Beschaffenheit und Gestalt der Körper und nur durch die Temperatur bedingt." (translation by the agent: "If a space is enclosed by bodies of equal temperature, and no rays can pass through these bodies, then each pencil of rays inside the space is in quality and intensity just as if it came from a perfectly black body of the same temperature; it is thus independent of the nature and shape of the bodies and fixed by the temperature alone.") Reason given: a reversed pencil is absorbed completely in its infinitely many successive reflections. Also holds with fluorescent bodies.

**Chain for "cavity radiation depends on temperature and wavelength only":** A1-A3 -> §2 (total) -> A4 + Fourier (§3, each wavelength, black bodies) -> §4 (polarisation) -> §5 (J) -> §16 (cavity = black pencil), where §16 uses the result E/A = e and the reversed-pencil argument. **Gaps:** the reversed pencil is absorbed completely only if the walls absorb at all at each wavelength (a perfectly mirroring enclosure is excluded silently; the walls let no ray through, but the argument needs absorption); perfect mirrors and a perfectly non-absorbing plate with adjustable thickness; circular polarisation assumed.

**Modern proof, assumptions (agent, not from the source):** (i) a closed system in equilibrium at T; (ii) the second law: no net energy flow between two cavities at equal T joined through a small opening with any lossless filter in frequency, polarisation or direction; (iii) ideal filters exist as a limit; (iv) at least a small absorbing body in the cavity, so that equilibrium is reached; (v) reversibility of ray paths (no magneto-optic media) for the detailed form E/A. Then the spectral intensity per polarisation in the cavity is a universal function of frequency and T, and emissivity = absorptivity follows from detailed balance.

#### Date and priority (IMG, footnote p. 298)

"In zwei Mittheilungen von mir, die der Berl. Acad. d. Wiss. am 27. Oct. und am 15. Dec. 1859 vorgelegt sind, befinden sich noch einige, hier nicht angeführte, Angaben ... In der zweiten dieser Mittheilungen ist auſserdem der Satz, der den Hauptinhalt dieser Abhandlung bildet, auf einem andern Wege, aber in geringerer Allgemeinheit als hier, bewiesen." (translation by the agent: "... In the second of these communications the theorem that is the main content of this paper is also proved, by another route but less generally than here.") So the law was presented to the Berlin Academy on **15 December 1859**; the general proof is dated January 1860. The Monatsberichte pages themselves: see the gaps list. Boltzmann 1884 cites Pogg. Ann. 109, p. 275, 1860 and "Sitzungsber. d. Berl. Acad. 1861".

**Balfour Stewart:** not named in the machine text of the whole issue scan (search "Stewart", "Balfour": no hit). The step 5 "[R] priority dispute with Balfour Stewart" is not tested by this paper.

#### The note of 1859 (found as a reprint; IMG of the reprint)

G. Kirchhoff, "Ueber den Zusammenhang zwischen Emission und Absorption von Licht und Wärme", first printed in the Monatsberichte of the Berlin Academy, December 1859 (pp. 783-787 by the catalogue of the Academy library and histmath-heidelberg.de; REC). **First printing not opened (NO):** the BBAW viewer link gave 404; HathiTrust and BHL refuse scripts. **Opened:** reprint in Ostwald's Klassiker Nr. 100, "Abhandlungen über Emission und Absorption", ed. Max Planck, Leipzig 1898, from the Gesammelte Abhandlungen of 1882; `https://archive.org/details/abhandlungenber00kircgoog`, leaves 16-20 (IMG: n16, n19; OCR: the rest), pp. 6-10. Bracket numbers [566]-[571] in the reprint are pages of the Gesammelte Abhandlungen.

- Assumptions (p. 6, IMG): a body that emits and absorbs only one wavelength is conceivable, and a perfect mirror: "Giebt man dieses zu und betrachtet überdies einen Spiegel, der alle Strahlen vollständig reflectirt, als möglich, so kann man aus den allgemeinen Grundsätzen der mechanischen Wärmetheorie sehr leicht beweisen, dass für Strahlen derselben Wellenlänge bei derselben Temperatur das Verhältniss des Emissionsvermögens zum Absorptionsvermögen bei allen Körpern dasselbe ist." (translation by the agent: "If this is granted, and a mirror that reflects all rays completely is also taken as possible, one can very easily prove from the general principles of the mechanical theory of heat that for rays of the same wavelength at the same temperature the ratio of emissive power to absorptive power is the same for all bodies.") ("einen" is read from the image where the print shows a spot.)
- Proof (pp. 7-8, OCR): two parallel unlimited plates C (one wavelength Lambda) and c (all wavelengths), outer faces mirrored; k = (1-A)(1-a). Balance of c: e = aE/(1-k) + a(1-A)e/(1-k), hence e/a = E/A. Agent check: e(1-k-a(1-A)) = aE and 1-k-a(1-A) = A, so eA = aE. Correct.
- p. 9 (IMG): "Das allen Körpern gemeinsame Verhältniss ... e/a ist eine Function der Wellenlänge und der Temperatur."
- Difference from 1860: 1859 needs a body that absorbs one wavelength only; 1860 replaces it by the thin plate and Fourier's theorem. This is what "geringerer Allgemeinheit" (1860, p. 298) refers to (agent's inference).
- The reprint gives no date of the session. The footnote of 1860 gives 15 December 1859; histmath-heidelberg.de (Beichel bibliography) gives session 15.12.1859 and signature date 11 December 1859 (SEC).

### Paper: Stefan 1879 (question 2)

### Head
- Title: "Über die Beziehung zwischen der Wärmestrahlung und der Temperatur." "Von dem w. M. J. Stefan." (p.391)
- Journal: Sitzungsberichte der mathematisch-naturwissenschaftlichen Classe der k. Akademie der Wissenschaften (Wien), vol. LXXIX, II. Abtheilung (volume line: signature foot of p.409), pp.391-428 as seen. First printing.
- Date: presented at the session of 20 March 1879 (heading "VIII. SITZUNG VOM 20. MÄRZ 1879", p.387; "Der Secretär Herr Hofrath J. Stefan überreicht eine Abhandlung", p.388; both IMG). Issue date of the Heft: not found.
- Scan: https://archive.org/details/sitzungsbericht543klasgoog ; image index = page + 19 (tested: p.391 = n410).
- Images viewed: pp.387, 388, 391, 392, 406-410, 414-416, 419-423, 428. Other pages: OCR only.

### Sections
I. Dulong and Petit's experiments (pp.391-411). II. Absolute value of radiation (pp.411-420). III. Draper and Ericsson (pp.420-425). IV. Temperature of the Sun (pp.425-428).

### Symbols
| print | meaning | modern |
|---|---|---|
| m a^u | heat radiated per unit time at temperature u (Dulong-Petit), a = 1,0077 | none |
| A | surface constant in A T^4 | emissivity times sigma |
| T1, T2 | absolute temperature (273 + t) of thermometer and shell | same |
| w1, w1' | cooling speed, bare and silvered bulb (deg per unit time) | dT/dt |
| r1, c, s | bulb radius, specific heat, density | same |
| H_t | heat emitted by 1 cm2 black surface at t, gram-cal per minute | sigma T^4 |
The quantity is the emission of a surface. It is not a cavity energy density.

### Inputs from others (none of the radiation data is Stefan's measurement)
| datum | from | as cited | page |
|---|---|---|---|
| law m a^u; cooling speeds of bare and silvered thermometer | Dulong and Petit | Annales VII (1817), pp.225-264, 337-367; J. Ecole polytech. XI, 234-294 (OCR) | 391-407 |
| cooling of cylinder and sphere thermometers: bare, silvered, gilded, blackened | de la Provostaye and Desains | names; OCR/IMG | 407-410 |
| cooling of metal spheres | Despretz | name (OCR) | 418-419 |
| glowing platinum wire, 525 to 1200 deg, intensity 10,4 to 122 | Tyndall, through Wüllner's textbook | names | 421 |
| platinum wire 1847, table | Draper | Scientific Memoirs p.44 | 421 |
| glowing iron block | Ericsson | Contributions to the centennial exhibition, p.49 | 422 |
| solar heat 84888 per cm2 per minute; atmosphere | Pouillet, Violle | names (OCR) | 425-427 |
| zirconia disc | Soret | name (OCR) | 427 |
| his own earlier result: conduction of air does not depend on pressure | Stefan | (OCR) | 394-396 |

### Page map and data
- p.391: "Die in der Zeiteinheit von einem Körper bei der Temperatur u ausgestrahlte Wärmemenge kann durch die Formel ma^u dargestellt werden [...] a die für alle Körper gleiche Zahl 1·0077." Dulong and Petit found it between "0° und 280°".
- p.392: the claim. "wenn man annimmt, dass die von einem Körper ausgestrahlte Wärmemenge der vierten Potenz seiner absoluten Temperatur proportional ist." (translation by the agent: if one assumes that the heat radiated by a body is proportional to the fourth power of its absolute temperature.)
  Table, shell at 0 deg. No column head over the first two columns; the text calls them temperature of the thermometer and Dulong-Petit cooling speed.

| t | observed | Berechnet | Differenz |
|---|---|---|---|
| 80° | 1·74 | 1·66 | +0·08 |
| 100 | 2·30 | 2·30 | 0 |
| 120 | 3·02 | 3·05 | −3 |
| 140 | 3·88 | 3·92 | −4 |
| 160 | 4·89 | 4·93 | −4 |
| 180 | 6·10 | 6·09 | +1 |
| 200 | 7·40 | 7·42 | −2 |
| 220 | 8·81 | 8·92 | −11 |
| 240 | 10·69 | 10·62 | +7 |

  The rule: ((273+t)^4 − 273^4)/6 with the decimal point moved. Recomputed: all 9 values agree. The single constant (divisor 6) is fitted. On this table Dulong-Petit is slightly better: sum of absolute differences 0.33 against 0.40 (computed by the agent from the differences printed on p.392).
- pp.393-405 (OCR): correction for heat conduction through the residual air (2 mm or 3 mm of mercury) and through the stem. Uncertainty statement p.397: 7 or 9 percent at 80 deg, 5 or 6 percent at 240 deg. Table p.401 recomputed (L column and the factor 25/27).
- pp.406-407 (IMG), the difference test. "Differenzen der Abkühlungsgeschwindigkeiten [...] mit nackter und mit versilberter Kugel": the subtraction removes stem, conduction and, nearly, convection. 720 mm, shell 20 deg; temperature = excess over shell.

| excess | Glas | Silber | Unterschied |
|---|---|---|---|
| 100° | 4·99 | 2·80 | 2·19 |
| 120 | 6·46 | 3·50 | 2·96 |
| 140 | 8·05 | 4·32 | 3·73 |
| 160 | 9·85 | 5·19 | 4·66 |
| 180 | 11·76 | 6·02 | 5·74 |
| 200 | 14·04 | 6·93 | 7·11 |

  Quotients by a^δ−1: 1·911, 1·977, 1·950, 1·947, 1·944, 1·972 (mean 1·95). Quotients by T1^4−T2^4: 1329, 1363, 1343, 1341, 1345, 1375 (mean 1350; "135.10^-12"). Stefan: both formulas fit these differences equally well ("Ebenso gut").
- pp.407-408 (IMG), de la Provostaye and Desains, cylinder, 6 mm, shell 14.7 deg, per second.

| t | Glas | Silber | Differenzen | /ΔT^4 | /(a^δ−1) |
|---|---|---|---|---|---|
| 75·1 | 0·05675 | 0·02035 | 0·03640 | 4648 | 6212 |
| 96·86 | 0·08318 | 0·02876 | 0·05442 | 4588 | 6236 |
| 108·6 | 0·09966 | 0·03333 | 0·06633 | 4621 | 6327 |
| 121·884 | 0·11934 | 0·03859 | 0·08075 | 4624 | 6373 |
| 136·584 | 0·14360 | 0·04479 | 0·09881 | 4641 | 6432 |

- pp.408-409 (IMG), same thermometer blackened and gilded, 24 cm balloon, 88 mm.

| t | Schwarz | Vergoldet | Differenzen | /ΔT^4 | /(a^δ−1) |
|---|---|---|---|---|---|
| 63°57 | 0·05057 | 0·01973 | 0·03084 | 5156 | 6818 |
| 108·58 | 0·11697 | 0·04346 | 0·07351 | 5123 | 7014 |
| 121·77 | 0·14070 | 0·05078 | 0·08992 | 5157 | 7109 |

  Bare minus gilded at 108·58 and 121·77 (bare 0·10864, 0·12960): 4542, 4521 against 6220, 6231.
- p.410 (IMG), sphere 3 cm, blackened and silvered, shell 14.7 deg.

| t | pressure | Schwarz | Versilbert | Differenz |
|---|---|---|---|---|
| 48°18 | 5 mm | 0·02901 | 0·00852 | 0·02049 |
| 55°55 | 156 | 0·04725 | 0·02132 | 0·02593 |
| | 76 | 0·04354 | 0·01749 | 0·02605 |
| | 5 | 0·03667 | 0·01062 | 0·02605 |
| 80°98 | 156 | 0·08598 | 0·03778 | 0·04820 |
| | 76 | 0·07849 | 0·03080 | 0·04769 |

  Quotients by ΔT^4: 5407, 5418, 5417 (mean "5414.10^-15"). By a^δ−1: 7044, 7105, 7277.
  Conclusion, p.410: "dass den Versuchen von Dulong und Petit, welche sich auf höhere Temperaturen beziehen, beide Formeln gleich gut entsprechen, dass aber den Versuchen von de la Provostaye und Desains [...] die von Dulong und Petit aufgestellte Formel sich weniger gut anschliesst, als die neue Formel der vierten Potenzen." (translation by the agent: both formulas fit Dulong and Petit's higher-temperature experiments equally well; Dulong and Petit's formula fits those of de la Provostaye and Desains less well than the new fourth-power formula.)
- pp.411-420 (pp.414-416, 419, 420 IMG; rest OCR): absolute value of H100−H0 for a black surface, gram-cal per cm2 per minute. p.414: A is "eine von der Beschaffenheit der Oberfläche des Körpers abhängige Grösse".
  - p.414, D-P glass thermometer, fourth power: 0·981 (Dulong-Petit treatment 1·010 or 0·981 as printed there). p.419 summary: Dulong-Petit data give "1·002 und 0·981".
  - p.415, sphere of de la Provostaye and Desains: m−m' = 0·862, 1·012 (Dulong-Petit formula); A−A' = 7313·10^-14, (A−A')T0^4 = 0·4062, with A' = A/40, AT0^4 = 0·4163, H100−H0 = 1·0367 (fourth power). Recomputed: 7309 and 1.0345 (rounding).
  - p.416, cylinder: 0·7818 (fourth power), 0·7961 (Dulong-Petit); divided by 0·88: 0·888, 0·905. MISPRINTS: p.416 prints AT0^4 = "0·3416"; the chain needs 0·3146 (= 1·03 × 0·3054, and 0.3146 gives 0·7818). p.419 prints "0·888 und 0·915" against 0·905 on p.416.
  - p.419, Despretz metals: iron 1·112; brass, zinc, tin 1·014, 1·071, 1·015. Stefan: the cylinder is 10 percent lower and no decision is possible; take 1 "als angenähert richtig".
  - p.420: "Nimmt man H100−H0 = 1, so folgt aus dem Gesetze von Dulong und Petit H0 = 0·87, aus dem Gesetze der vierten Potenzen hingegen H0 = 0·40." These have "nur eine hypothetische Bedeutung" until radiation to a very cold body is measured.
  - Difference from modern values (modern, not from the source): sigma(373^4−273^4) = 1.12 cal/(cm2 min), so "1" is about 11 percent below; sigma 273^4 = 0.452, so 0.40 is about 11 percent below.
- p.421 (IMG), how he got the idea: "welche Wüllner in seinem Lehrbuche an die Mittheilung der Tyndall'schen Versuche [...] anknüpft, weil diese Bemerkung mich zuerst veranlasste, die Wärmestrahlung der vierten Potenz der absoluten Temperatur proportional anzunehmen." (translation by the agent: the remark which Wüllner in his textbook attaches to Tyndall's experiments, because this remark first caused me to assume the radiation proportional to the fourth power.) Tyndall: ×11·7; (1473/798)^4 = 11·6 (recomputed 11.73 and 11.61). Stefan calls the older high-temperature data "sehr unsicher" (p.420-421).
- pp.421-422 (IMG), Draper, columns "Absolute Temp. des Drahtes", "Intensität der Wärmestrahlung I., II., Mittel": 800: 0·75, 1·00, 0·87; 864: 1·00, 1·20, 1·10; 927: 1·40, 1·60, 1·50; 991: 1·60, 2·00, 1·80; 1055: 2·20, 2·20, 2·20; 1119: 2·75, 2·85, 2·80; 1183: 3·65, 3·75, 3·70; 1247: 5·00, 5·00, 5·00; 1311: 6·70, 6·90, 6·80; 1375: 8·60; 1439: 10·00; 1502: 12·50; 1566: 15·50 (I = II = mean for the last four).
  Printed quotients I/T^4: 21, 20, 20, 19, 18, 19, 21, 23, 24, 23, 25, 25 (12 values for 13 rows). Recomputed: 21, 20, 20, 19, 18, 18, 19, 21, 23, 24, 23, 25, 26. The value of the 1119 row is missing; the last one is 25.8, printed 25. Stefan says they "gehen wohl sehr weit aus einander" but the measurements are not precise.
- p.422 (IMG): ratios at 800, 1200, 1600: fourth power 1:5:16, Dulong-Petit 1:21·5:462·2 (recomputed, agree).
- pp.422-425 (pp.422, 423 IMG; 424-425 OCR): Ericsson, iron block and calorimeter; heat in kg-cal per square foot of base per minute against temperature difference (Contributions to the centennial exhibition, p.49).

| Δt | heat | Δt | heat |
|---|---|---|---|
| 100° | 3·1 | 900° | 62·3 |
| 200 | 6·5 | 1000 | 78·7 |
| 300 | 10·2 | 1100 | 98·2 |
| 400 | 14·8 | 1200 | 120·5 |
| 500 | 20·5 | 1300 | 146·0 |
| 600 | 27·9 | 1400 | 174·8 |
| 700 | 37·2 | 1500 | 206·9 |
| 800 | 48·5 | 1600 | 242·9 |

  p.423: measured ratio 1600/100 about 80; Dulong-Petit 177000; fourth power 805, "doch ist diese noch 10mal grösser als die den Daten der Tabelle entsprechende". The assumption that only radiation heats the calorimeter is wrong (conduction); after a conduction correction (pp.424-425, OCR) Stefan obtains agreement with about 805. The agreement depends on this correction.
- pp.425-428 (OCR; p.428 IMG): Sun. Dulong-Petit 1461 deg (emissivity 1), 1761 (0.1); fourth power 5586 deg and 10147 deg (recomputed); Soret 5307 to 5565 deg. p.428: Rosetti has a different formula; Stefan had not seen the paper.

### Recomputation: code/ch33/step6-checks/laws/stefan.py (PASS)
- All 19 fourth-power quotients of pp.407-410 agree.
- All 19 Dulong-Petit quotients of pp.407-410 differ from a = 1,0077; 18 agree with a^100 = 2,146 (a = 1.007666; p.413 prints it; 1·0077^100 = 2.153). Table rounding of the author. The exception is the 48.18 row: 7034, printed 7044. The same value gives 177000 (with 1.0077: about 185000). No conclusion changes.
- Errors in print: p.416 "0·3416" (digits transposed); p.419 "0·915" (p.416: 0·905).
- Draper quotients: 12 printed for 13 rows; one of the two equal values 18 (rows 1055 and 1119) is absent; the last is 25.8, printed 25.
- p.421 mean at 800 is 0.875, printed 0·87.
- The script takes the Dulong-Petit residuals of p.392 as +2, −3, −3, −1, +2, +7, +6, −8, +1; the sign of the seventh is unclear on the image.

### Inference and limits
- Stefan's statement is an assumption fitted to other persons' data. He gives no derivation.
- He does not restrict it to black bodies: A depends on the surface; he applies it to glass, silver, gilding, soot, platinum. The black surface enters only in the absolute value (division by 0.88).
- Uncertainty: no error bars. He states conduction-correction uncertainty (p.397) and calls the high-temperature data unsure (p.421).

### Step 5 rows
- Line 2287 (Stefan): confirmed (pp.391-392, 421). The wording "from measurements of others" holds; his own prior work enters only through the air-conduction correction.
- Case 12: confirmed with two additions. (1) The first prompt was Wüllner's remark on Tyndall's wire (p.421), not Dulong and Petit. (2) The numerically most constant tests are the de la Provostaye-Desains differences (pp.408-410), so "Stefan's best case was Tyndall" is not supported as stated: Tyndall is the first case, one ratio only. Verdict for case 12: corrected.

### Paper: Bartoli (question 3)

#### Sources

- **1876 memoir**, "Sopra i movimenti prodotti dalla luce e dal calore e sopra il radiometro di Crookes", Florence, Le Monnier (56 pages by the HathiTrust record). **Not opened: NO.** The only copy found is at HathiTrust, which refuses scripts (not tried). No archive.org scan.
- **1884 note (opened, IMG, all 10 pages):** "Il calorico raggiante e il secondo principio di termodinamica; nota di Adolfo Bartoli", Nuovo Cimento, serie 3, vol. 15, pp. 193-202. Scan `https://fisica.unipv.it/percorsi/pdf/bartoli-NC-1884.pdf` (University of Pavia; PDF page i = printed page 192 + i). Pages 193-200 dated "Firenze 1. Maggio 1884" (p. 200). It reprints word for word pp. 22-27 of the 1876 memoir ("senza levarci od aggiungerci sillaba", p. 194), itself part of an 1875 manuscript (p. 193 fn. 1). Thus the 1876 text is a **reprint by the author (1884)** here.

#### What the reprinted 1876 text does (pp. 194-198, IMG; Italian, summary and translation by the agent)

- **Sphere cycle (pp. 194-195).** Two thin concentric mirrors A (radius R_A) and B (R_B > R_A), reflecting on both sides. A black sphere C (radius < R_A; "completamente nero (nel senso dato alla parola dal Kirchhoff, Pogg. Ann. Bd CIX, 1275)", where "1275" is read as 275) at the centre; a black sphere surface b (radius > R_B) outside. (1) destroy B: b fills the space down to A with heat; (2) restore B, remove A; (3) shrink B to radius R_A. Repeated, heat passes from b to C; with C hotter than b: "si verrebbe così a far passare una quantità di calore grande quanto si vuole da un corpo più freddo ad uno più caldo" (p. 195).
- **Heat gained (p. 195):** Theta = (2K/varpi) Int_s ds Int_varpi t cos(theta) d varpi, with K heat emitted per second per unit area, varpi the unit hemisphere, t the flight time back to C. For C a sphere of radius nu in a mirror sphere of radius R >> nu: **Theta = 2KRs/v**, s = 4 pi nu^2 (as printed; "s = 4 pi v^2" in the image is nu), v the speed of a heat ray. Agent check: correct for the radiation that C itself emits into the sphere.
- **Cylinder cycle (p. 196):** mirror cylinder F, two black pistons A, B, two movable mirror diaphragms a, b: no destruction of walls, so physically possible; a long cylinder is needed for a measurable amount.
- **The step to pressure (pp. 196-197).** Shrinking the envelope from R to R' gives C q = (2K/v)(R - R')s. "Le considerazioni precedenti e il secondo principio di termodinamica esigono che in questo caso per deformare l'involucro sia necessario spendere una quantità di lavoro = Eq" (E mechanical equivalent). "in tal caso per ispiegare la spesa di un tal lavoro l'ipotesi più semplice è che ... ciascun elemento di superficie provi una pressione, una repulsione per effetto dei raggi calorifici" (p. 197). With Q the heat reaching 1 m^2 per second: p dR = (2Q/v) E dR, **(1) p = E 2Q/v**.
- **Number (pp. 197-198):** sunlight on a perfect mirror at normal incidence: Q = 0,293 833 "calorie" (Pouillet), E = 428 kgm (Joule), v = 298 000 000 m: p = 0,84 milligram per m^2 ("0,0084 milligrammi" per dm^2). Agent: 2 x 0.293833 x 428 / 2.98e8 kgf = 8.44e-7 kgf/m^2 = 0.844 mg/m^2. Correct (large calorie; incidence normal; the factor 2 is for reflection).

#### What it gives and what it does not give (pp. 198-202)

- **Gives:** a second-law demand for work when a mirror moves against radiation. "Pressure" is the simplest hypothesis, not a proof. p. 201, hypothesis 2: "basterebbe supporre in tutti questi casi che occorresse un lavoro per muovere una superficie speculare perpendicolarmente alle radiazioni alle quali è esposta, lavoro il cui minimum sarà facile determinare in armonia col secondo principio."
- **Four hypotheses (pp. 201-202):** (1) pressure on struck surfaces; (2) work to move the mirror, without that; (3) the emissive power of a body depends also on its surroundings (zero inside a perfect mirror), against the mobile equilibrium theory ("ipotesi poco probabile"); (4) the ether as a material medium with a temperature and a kind of friction on radiation.
- **Does not give:** the law of temperature, the factor for isotropic radiation, a measured pressure. Bartoli's own experiments (Bologna, 1874; 1876 memoir pp. 49-53, quoted p. 199-200) with aluminium vanes in vacuum found no rotation: "Mi sembra quindi vittoriosamente dimostrato che non si può attribuire alla luce ordinaria come alla luce polarizzata nessun sensibile potere impulsivo sopra i corpi su cui cade" (p. 200), with the reservation of p. 54 that a very weak action, too small for his means, is not excluded. 1884 conclusion (p. 200): "anche concesso che le radiazioni producano una pressione sulle superficie, questa essere così piccola e di tal senso da non potere spiegare i fenomeni osservati prima dal Fresnel e poi dal Crookes e da me." A lever-and-mirror test (p. 201) gave logarithmic decrement 0,35 984 (dark) and 0,34 439 (sunlight), which he calls uncertain; further results were put in a sealed packet with "una illustre Accademia" in March 1882.
- **Purpose of 1884:** "il mio scopo essendo principalmente quello di stabilire la mia priorità (di otto anni) sull'Eddy" (p. 200). H. T. Eddy, "Radiant heat an exception to the second law of termodinamics", Proc. Ohio Mechanics' Inst., July 1882, pp. 105-114 (as cited p. 193).
- **P.S. (p. 202), after the date:** "Mentre spediva per la stampa questo manoscritto mi è giunto il n.o 5 degli Annalen der Physik del Wiedemann. Quivi a pag. 31 è una memoria del Boltzmann avente per titolo ... che non ho ancora avuto il tempo di esaminare attentamente, ma dove la mia priorità sull'Eddy è indubbiamente riconosciuta." (translation by the agent: "... which I have not yet had time to examine carefully, but where my priority over Eddy is undoubtedly acknowledged.")

#### Flags

1. The usual statement "Bartoli showed that radiation must press" is too strong for the print: he shows that the second law asks for work, names pressure as the simplest of several hypotheses, and reports that his own experiments did not find it. Carazza and Kragh, Annals of Science 46 (1989), abstract (SEC): Bartoli "was himself reluctant to admit the existence of light pressure and soon rejected the hypothesis".
2. **Boltzmann's objection to Theta = 2KRs/v** (B84a p. 35: it covers only nearly radial rays; chords also exist once the sphere emits or absorbs): the radiation that b puts into the space before B closes is in all directions, and rays that miss C are not counted by 2KRs/v (agent: with u = 4K/v the whole content of the sphere is (16 pi/3) K R^3 / v).
3. Treccani (M. Gliozzi, Dizionario Biografico degli Italiani 6, 1964; SEC): born Florence 19 March 1851, died Pavia 18 July 1896; pupil of Betti and Felici at Pisa. (For task `lives`.)

### Paper: Boltzmann 1884, two papers (questions 3 (part), 4; row D:Boltzmann:R13)

#### Heads

**B84a.** Ludwig Boltzmann in Graz, "Ueber eine von Hrn. Bartoli entdeckte Beziehung der Wärmestrahlung zum zweiten Hauptsatze", Annalen der Physik und Chemie, N.F. 22 (issue 5), pp. 31-39; dated at end "Graz, im März 1884" (p. 39). Scan `https://archive.org/details/sim_annalen-der-physik_1884_22_5`, image index = page - 1 (p. 31 = n30, tested). IMG: pp. 31, 32, 34, 35, 36, 37, 38, 39. OCR: p. 33. First printing. Date of issue: not found.

**B84b.** Same author, "XV. Ableitung des Stefan'schen Gesetzes, betreffend die Abhängigkeit der Wärmestrahlung von der Temperatur aus der electromagnetischen Lichttheorie", same volume 22 (issue 6), pp. 291-294. Scan `.../sim_annalen-der-physik_1884_22_6`, p. 291 = n146. IMG: all four pages. No signature date on p. 294. First printing.

#### Symbols

| symbol | meaning in the print | first use | modern |
|---|---|---|---|
| t | absolute temperature | B84a p.34 | T |
| f(t) | pressure of radiation on unit area, always normal | a p.34, b p.291 | P |
| phi(t) | heat emitted in unit time by unit area of a perfectly black surface | a p.35 | sigma T^4 (emissive power), in heat units |
| c | speed of radiant heat, "für alle Strahlen als gleich vorausgesetzte" (a p.35) | a p.35 | c |
| c (b p.294) | a constant of the entropy equation, later also the constant in psi = c t^4 (b p.292) | | two other meanings of "c" |
| J | "das thermische Arbeitsäquivalent" | a p.36 | 1/J = 43000 g-weight cm per cal (a p.38) |
| psi(t) | energy in unit volume of ether due to heat radiation; (b p.292) "die gesammte lebendige Kraft der Strahlen in der Volumeneinheit" | b p.291 | u(T), all directions, all wavelengths |
| v, w, dv | volumes; l = natural logarithm | a p.36-37 | |

#### B84a page map (Bartoli's cycle and f in terms of phi)

- **pp. 31-32.** Occasion: Boltzmann's abstract of Eddy (Beibl. 7, p. 251, 1883); E. Wiedemann drew his attention to Bartoli, "Sopra i movimenti prodotti dalla luce e dal calore", Florence, Le Monnier, 1876 (p. 31 fn. 2). He writes (p. 32): "Obwohl meine Ansichten über diesen Gegenstand ... noch nicht zum Abschlusse gelangt sind, so glaube ich doch ... einige darauf bezügliche Ueberlegungen mittheilen zu dürfen, um entweder Hrn. Bartoli selbst oder andere Physiker zur weiteren Discussion dieses Gegenstandes anzuregen." (IMG; translation by the agent: "Although my views on this subject are not yet settled, I believe I may give some considerations here, to move either Mr. Bartoli himself or other physicists to discuss it further.")
- **pp. 32-33. Bartoli's cycle in Boltzmann's general form.** Four closed surfaces, B inside A, C inside B, D inside C. A and D perfectly black; B and C perfectly reflecting inside and outside and non-conducting; D hotter than A; vacuum between A and D. (1) B has a hole, so A fills the space between B and C. (2) B closes, C gets a hole. (3) B shrinks until the space between B and C is very small: almost all the energy there goes to D. (4) The hole of C closes, that of B opens. (5) B takes its old form. Result (p. 33): heat passes "ohne Compensation von einem kälteren zu einem heisseren Körper". "Hält man daher die Richtigkeit des zweiten Haupsatzes fest, so muss irgend eine der benutzten Vorstellungen einer Correctur bedürfen." [OCR for p. 33; "Haupsatzes" as machine text.] Footnote p. 33: Bartoli gives only two special cases: concentric spheres that vanish and re-form, and a cylinder with two black end faces and two mirror pistons; Bartoli (his p. 25) promises other mechanisms "doch ist mir die betreffende Arbeit nicht bekannt".
- **pp. 33-34. Objections answered.** No perfect mirror exists: make B and C of three layers; heat stored in walls goes as the area, radiation energy as the volume, so large volumes make the walls negligible; holes can be closed by rock salt; the speed of contraction must not fall below a limit, or conduction through B and C wins. So "Der Widerspruch mit dem zweiten Hauptsatze scheint mir also hierdurch noch nicht aufgehoben zu sein" (p. 34, IMG). "Ein Ausweg scheint mir blos in der Annahme zu liegen, dass die Wärmestrahlung selbst, oder das dieselbe vermittelnde Medium Kräfte auf die Körper ausübt. Bartoli nimmt an, dass die Wärmestrahlen einen Druck auf die Körper ausübten, wie dies ähnlich bei den Schallwellen vielfach beobachtet wurde." (p. 34, IMG.)
- **p. 34 bottom to p. 35.** Assumptions: (A1) pressure always normal; (A2) in an enclosure of bodies at one temperature the pressure is f(t) only; (A3) by "dem Kirchhoff'schen Satze" the radiant heat there is v times a function of t. Energy density: of phi emitted, "die Wärmemenge phi(t) cos theta d theta" goes between theta and theta + d theta [p35-a]; an element of height eps holds phi cos theta d theta eps / (c cos theta) [p35-b]; integrate 0 to pi/2, times 2, divide by eps: **pi phi(t)/c** [p35-c] (IMG).
  - **ERROR of the author (not in the usual accounts).** The angular law [p35-a] omits the factor sin theta of the solid angle. For a black (Lambert) surface the share is 2 phi sin theta cos theta d theta, and the result is **4 phi/c**, not pi phi/c (ratio 4/pi = 1.273). Boltzmann's own second paper gives "4 phi(t)/cJ" and cites "p. 35" (b p. 292 fn. 2, IMG, zoomed). No erratum found by a machine-text search for "Berichtig" in the two issue scans (OCR search, not proof of absence).
- **p. 35, objection to Bartoli (IMG):** "Die Gleichung Bartoli's Θ = 2KRs/v auf p. 24 scheint mir blos diejenigen Wärmestrahlen zu umfassen, welche nahe radial die Kugel durchlaufen; zu diesen kommen aber noch unendlich viele andere in den Richtungen aller möglichen Kugelsehnen hinzu, sobald die Kugel nur das mindeste Emissionsvermögen und Absorptionsvermögen besitzt."
- **p. 35 (aside).** Boltzmann says he has for some time studied heat rays experimentally, "indem ich die Strahlung eines rings mit gleichtemperirten Wänden umgebenen Raumes aus einem kleinen Loche oder Spalte dieser Wände für die eines schwarzen Körpers substituirte, ein Princip benutzend, welches unlängst Christiansen [Wied. Ann. 21, p. 364, 1884] zur Erklärung der stärkeren Strahlung geritzter Metalle anwandte." (IMG for the start; translation by the agent: "by taking the radiation that leaves a small hole or slit of an enclosure with walls at one temperature in place of that of a black body".) This is a cavity-with-hole black body in print in March 1884. No result of these experiments is given.
- **p. 36. Reversible form of the cycle.** B grows by v from the volume of C (C open), irradiated inside by D (t2) and outside by A (t1). D gives J v f(t2) + pi v phi(t2)/c; A receives J v f(t1) + pi v phi(t1)/c. C closes; B grows until the space between B and C has temperature t1 (the walls have "eine Spur von Emissionsvermögen" and negligible mass), then by w more; A receives J w f(t1) + pi w phi(t1)/c.
- **p. 37.** Adiabatic step [p37-a]: (pi/c) d[v phi(t)] = - J f(t) dv; hence [p37-b] phi'(t) dt / (a f(t) + phi(t)) = - dv/v with a = Jc/pi (the print has "af(t) + (t)": **misprint**, phi missing). [p37-c] l(v+w) - lv = Int_{t1}^{t2} phi' dt / (a f + phi). Third step: B gets a hole and shrinks back at one temperature; no work, no heat. Second law [p37-d]: [a f(t1) + phi(t1)](v+w)/t1 = [a f(t2) + phi(t2)] v/t2. Since t1, t2 are free [p37-e]: d[(a f + phi)/t] = phi' dt / t. Checked by the agent: follows.
- **p. 38.** [p38-a] printed: f(t) = (pi/c)[t Int phi(t) dt / t - phi t] = (pi/c) t Int phi(t) dt / t^2. **Two misprints** in the middle member (phi' needed in the integral; "phi t" must be "phi"), and J is missing (work units). The last member is right in form: f = (pi/(cJ)) t Int phi dt/t^2; with the correct p. 35 factor it is (4/(cJ)) t Int phi dt/t^2.
  - **For phi = A t^4** ("Für das Stefan'sche Strahlungsgesetz", fn. 1: Stefan, Wien. Ber. 79, p. 423): constant of integration times t "welche aus diesen Betrachtungen nicht bestimmt werden kann und wohl am zweckmässigsten gleich 0 gesetzt wird: f(t) = pi phi(t)/3c, was abgesehen vom numerischen Factor mit dem Resultate Bartoli's übereinstimmt." So in the FIRST paper the direction is: Stefan's law -> pressure.
  - **Pressure number.** p = [phi(t2) - phi(t1)] pi/3c. With phi(100 C) - phi(0 C) = 0.0167 g cal/(sec cm^2) (fn. 2: Stefan p. 419; Christiansen, Wied. Ann. 19, p. 280, 1883), 1/J = 43000 g-weight cm per g cal, c = 3*10^10 cm/sec: p = 0.00002 mg weight per cm^2. Agent: 2.5*10^-5 mg with the printed factor; **3.2*10^-5 mg with the correct factor 4**. He says the value is 10000 times larger at t2 = 3000 (agent: (3273^4 - 273^4)/(373^4 - 273^4) = 8.3*10^3).
  - Other escape (p. 38-39): a friction-like resistance of the medium. p. 39: "so schien es mir doch von hohem Interesse zu sein, wenn sich deren Existenz aus dem zweiten Hauptsatze a priori beweisen liesse." (IMG)

#### B84b page map (the derivation of the law)

- **p. 291.** Maxwell's result (fn. 2: Treatise, "vol. II Artikel 792. p. 391. 1873"; the machine text and image read "Artikel 792", printed page 391): a ray at normal incidence presses on unit area with a force equal to the energy in unit volume. **A1.** Walls opaque to heat radiation at absolute temperature t round an "absolut leerer Raum"; psi(t) energy per unit volume. Method after Krönig (Pogg. Ann. 99, p. 315, 1856): cube, one third of the radiation along each axis. **[b291] f(t) = psi(t)/3.**
- **p. 292. Angular check [b292-a].** Oblique ray, reflected: only the normal part counts, factor cos^2 theta. Energy of rays between theta and theta + d theta moving to the wall = (1/2) psi sin theta d theta, the same moving away; together psi sin theta d theta; pressure psi cos^2 theta sin theta d theta; integral 0 to pi/2 = psi/3. Verified (agent). Here sin theta is present. The force law for oblique incidence is argued by analogy with a gas molecule, not derived from Maxwell's equations.
  - **[b292-b]** From B84a (p. 38) "die Beziehung f = t Int psi dt/t^2, deren Differential lautet: t df - f dt = psi dt" (psi = "4 phi(t)/cJ", fn. 2). The image shows the fraction with an unclear exponent; the differential fixes it as t^2.
  - **[b292-c]** f = psi/3 gives t d psi/3 = 4 psi dt/3, so **psi = c t^4**, "ein Gesetz, welches bekanntlich schon vor längerer Zeit von Stefan empirisch aufgestellt und in guter Uebereinstimmung mit den Beobachtungen gefunden wurde." (pp. 292-293, IMG.)
- **p. 293. The provisional character (quote, IMG):** "Es folgt also aus der electromagnetischen Lichttheorie und dem zweiten Hauptsatze unmittelbar das Stefan'sche Gesetz der Abhängigkeit der Wärmestrahlung von der Temperatur, ein gewiss bemerkenswerthes Resultat, wenn auch sicher niemand den vielfach provisorischen Charakter der hier durchgeführten Rechnungen verkennen wird." (translation by the agent: "... a surely remarkable result, although no one will fail to see the in many ways provisional character of the calculations carried out here.")
  - **Converse:** second law + Stefan's law give pressure psi/3, hence psi for one ray at normal incidence on an absorber, 2 psi (incident plus reflected) on a mirror. Under the emission theory the pressure would be twice as large, against the view of Hirn that Bartoli cites.
- **pp. 293-294. A conjecture that is FALSE (flag):** with hypotheses like Kirchhoff's one "könnte" also prove that the law holds "nicht blos für die gesammte ausgestrahlte Wärmemenge, sondern auch für jede einzelne Strahlengattung für sich ..., sodass bei allen Temperaturen die von einem schwarzen Körper ausgesandte Wärme einer gewissen Strahlengattung der gleiche Bruchtheil der gesammten ausgesandten Wärme sein müsste, wie unter anderen Lecher [Wien. Ber. 85, p. 441; Wied. Ann. 17, p. 477, 1882] vermuthete." (IMG.) That is: each wavelength would be a fixed fraction at all temperatures. Wien's displacement law (1893) excludes this: the spectrum shifts with temperature. The step 5 words "no spectrum" are right for the proof, but the paper does make this wrong remark on the spectrum.
- **p. 294. Second route [b294], Bartoli process in a cylinder** (IMG; wording "Sei in einem Hohlcylinder von absolut schwarzer, Wärme undurchlässiger Umhüllung ein eben solcher Stempel S verschiebbar"). Base B of area one at t0; piston S moves from B to distance a: B gives a psi(t0) + a f(t0) (heat measured in work units). A second piston T shuts off B; S moves by x, adiabatic: **d[(a+x) psi(t)] = - f(t) dx**. The face G on the right of S always has the final temperature t and takes up (a+x)[psi(t) + f(t)]. Reversible: **(a+x)[psi(t)+f(t)]/t = a[psi(t0)+f(t0)]/t0 = c**. Adding d[(a+x) f(t)] to both sides of the adiabatic equation and using the differential of the last equation gives **psi(t) dt + f(t) dt = t df(t)**, "was mit der obigen Gleichung übereinstimmt."
  - Agent check: d[(a+x)(psi+f)] = (a+x) df; left side is c dt = (a+x)(psi+f) dt/t; so t df = (psi+f) dt. Correct.

#### Chain to psi = c t^4 and its gaps

1. Radiation in the enclosure is isotropic, unpolarised, and psi depends on t only, not on the walls or the shape. **Gap:** taken over from Kirchhoff (a p. 34-35 names "Kirchhoff'sche Satz"; b p. 291 assumes it silently).
2. f = psi/3, from Maxwell's normal-incidence pressure (Art. 792) and an averaging over directions. **Gap:** the oblique-incidence law by gas analogy; Maxwell's pressure had no measurement cited.
3. Reversible cycle with movable black pistons; the radiation in an adiabatic space stays at a temperature (stays of the equilibrium kind). **Gap, not stated:** that radiation compressed by a mirror or black piston keeps the spectrum of a temperature. A black wall of negligible heat capacity ("Spur von Emissionsvermögen", a p. 36) is what allows it.
4. Second law in the Clausius form for heat taken from and given to bodies at t.
5. t df = (psi + f) dt, then psi = c t^4.

A reader with PhD mathematics can check each step. **Modern proof (agent, not from the source):** assume (i) equilibrium radiation in an enclosure, energy U = u(T) V, with u independent of V and wall material (Kirchhoff); (ii) isotropy and electromagnetic stress give p = u/3; (iii) reversible changes, dS = (dU + p dV)/T exact. Then dS = (V u'/T) dT + (4u/(3T)) dV; equal mixed derivatives give T u' = 4u, so u = a T^4, S = (4/3) a T^3 V; the emissive power is c u/4 = sigma T^4 by Lambert's law. Integration needs a small black body present for equilibrium to be reached. The constant a is not fixed by these assumptions.

#### Step 5 row D:Boltzmann:R13: **corrected** (result confirmed; apparatus and remarks corrected)

- f = psi/3: confirmed, p. 291. Maxwell Art. 792: confirmed as Boltzmann's citation (the Treatise itself not opened by this agent). Equation on p. 294 "psi(t) dt + f(t) dt = t df(t)": confirmed (IMG). psi = c t^4: p. 292. "vielfach provisorischen Charakter": p. 293 (IMG).
- "Radiation in a cylinder with a piston": two pistons S and T; the walls are absolutely black, not mirrors (p. 294).
- "It gives no value of c": confirmed. "no spectrum": the proof gives none; pp. 293-294 carry the false conjecture above.
- "Maxwell's radiation pressure (not measured before 1900 [R])": **not testable** here (no measurement paper is in this task); record as recollection only.
- Step 5 P8 "pp. 291-294, vol. 22, 1884": confirmed.

### Ties (question 5)

Source for both quotes: Ludwig Boltzmann, Populäre Schriften (Leipzig: Barth, 1905), reprint of speeches; scan https://archive.org/details/populreschrifte00boltgoog (NOT_IN_COPYRIGHT); image index = page + 9 (tested: p.51 = n60, p.102 = n111).

### Stefan and Boltzmann: teacher and assistant (tie)
- Speech at the unveiling of the Stefan monument, 8 December 1895, p.102 (IMG): "Obwohl zuerst Student und dann jahrelang Assistent, hörte ich von ihnen nie ein anderes Wort, als es der Freund zum Freunde spricht". ("ihnen" = Stefan and Loschmidt.) Translation by the agent: although first a student and then for years an assistant, I never heard from them any word other than a friend speaks to a friend.
- Post: "Von Dr. Ludwig Boltzmann, Assistenten am k. k. physikalischen Institute." (Wien. Ber. 58 II, 1868; held in chapter 24, ch24-early.md, IMG there; not re-opened by me).
- Cited in 1884: Boltzmann cites Stefan, Wien. Ber. 79 p.391 (p.291). A citation; it does not show a tie. No act of Stefan on the 1884 derivation was found. Neither 1884 paper thanks him.
- A search of the OCR of the 1905 volume for "vierten Potenz", "Strahlungsgesetz", "Bartoli" gave no hit (OCR, not a proof of absence).

### Kirchhoff and Boltzmann: brief personal contact (tie)
- Speech "Gustav Robert Kirchhoff", Graz, 15 November 1887, pp.51-52 (IMG): "ich wäre sonst, da ich nur einmal vor etwa 17 Jahren ganz flüchtig und vorübergehend mit Kirchhoff verkehrte, in der mißlichen Lage eines Malers, der ein Porträt ganz aus dem Gedächtnisse entwerfen soll". Translation by the agent: since I had dealings with Kirchhoff only once, about 17 years ago, quite fleetingly and in passing, I would otherwise be in the awkward position of a painter who must draw a portrait entirely from memory.
- About 17 years before 1887 is about 1870. The quote names no place. LIVES.md V24-B8 (web lead, not opened) puts Boltzmann in Heidelberg in June 1870.
- Do not describe Boltzmann as Kirchhoff's pupil.

### Bartoli and Boltzmann
- No letter found. Exchange in print with names: Boltzmann 1884 (Wied. Ann. 22, pp.31-39) invites "Hrn. Bartoli selbst oder andere Physiker" (p.32); Bartoli adds a P.S. on Boltzmann (Nuovo Cimento, p.202), which says the author had not yet had time to examine the paper with attention (section "Paper: Bartoli"). Not a quarrel.

## 6. Inputs from other persons

- Boltzmann 1884: Bartoli (cycle); Eddy (occasion, through Boltzmann's abstract); E. Wiedemann (reference to Bartoli); Kirchhoff (function of t only); Maxwell, Treatise II Art. 792 (pressure); Krönig, Pogg. Ann. 99 p.315 (one third); Stefan, Wien. Ber. 79 pp.391, 419, 423 (law and data); Christiansen (value 0.0167 and hole principle).
- Stefan 1879: see the table "Inputs from others" above.
- Kirchhoff 1860: De la Provostaye and Desains (earlier one-kind-of-ray form); Helmholtz (reciprocity).
- Bartoli 1884: Pouillet (solar heat 0,293 833), Joule (E = 428), Kirchhoff (black body).

## 7. Step 5 rows

| row | verdict | pages and note |
|---|---|---|
| D:Boltzmann:R13 | corrected | f = psi/3 (p.291), psi = c t^4 (p.292), equation and "provisorischen Charakter" (pp.293-294) confirmed. Two black pistons and black walls, not one piston. The paper makes a false remark on the spectrum. |
| D:Boltzmann:R13, "pressure not measured before 1900 [R]" | not testable | no measurement paper in this task |
| P8 (Wied. Ann. 22, 291-294, 1884) | confirmed | |
| Kirchhoff, publication and result rows (EVIDENCE line 2284) | confirmed | pp.276, 277, 300-301 |
| Kirchhoff, first note Monatsberichte Dec 1859 | confirmed | 1860 footnote p.298 and 1898 reprint; page numbers 783-787 REC only |
| Kirchhoff, proof criticised later; dispute with Balfour Stewart | not testable | Stewart not named in the 1860 issue (OCR) |
| Stefan rows (line 2287) | confirmed | pp.391-392; his text starts at image n410, not n409 |
| Stefan, "first exact radiation law"; constant used by Planck through Kurlbaum | not testable | other task |
| Case 12 (line 2268) | corrected | analysis of others' data: confirmed; first prompt is Tyndall through Wüllner (p.421); "best case Tyndall" not supported |
| Item 10 (line 4233) | confirmed | p.291 cites p.391; Bartoli named in the title; the year 1876 is in footnote p.31, not in the title |

## 8. Ledger entries

### L33-K01
- claim: Kirchhoff states that the ratio of emissive to absorptive power is the same for all bodies at the same temperature, for rays of one kind.
- class: content of a paper
- source: Kirchhoff, Ueber das Verhältniss zwischen dem Emissionsvermögen und dem Absorptionsvermögen, Annalen der Physik und Chemie 109, 1860, first printing, p.276
- type: D
- quote: "Das Verhältniſs zwischen dem Emissionsvermögen und dem Absorptionsvermögen [...] ist für alle Körper bei derselben Temperatur dasselbe."
- translation: "The ratio of emissive power to absorptive power is the same for all bodies at the same temperature." (by the agent)
- edition opened: https://archive.org/details/sim_annalen-der-physik_1860_109_2, n83, IMG
- limits: excluded bodies: electrified, phosphorescent, fluorescent

### L33-K02
- claim: Kirchhoff submitted the theorem, proved less generally, to the Berlin Academy on 15 December 1859.
- class: date
- source: Kirchhoff, Ueber das Verhältniss zwischen dem Emissionsvermögen und dem Absorptionsvermögen, Annalen der Physik und Chemie 109, 1860, first printing, p.298 footnote
- type: D
- quote: "In der zweiten dieser Mittheilungen ist auſserdem der Satz, der den Hauptinhalt dieser Abhandlung bildet, auf einem andern Wege, aber in geringerer Allgemeinheit als hier, bewiesen."
- translation: "In the second of these communications the theorem that is the main content of this paper is also proved, by another route but less generally than here." (by the agent)
- edition opened: https://archive.org/details/sim_annalen-der-physik_1860_109_2, n105, IMG
- limits: the two dates, 27 Oct and 15 Dec 1859, are in the sentence before; the Monatsberichte were not opened

### L33-K03
- claim: Kirchhoff states that radiation in an enclosure at one temperature is that of a black body at that temperature.
- class: content of a paper
- source: Kirchhoff, Ueber das Verhältniss zwischen dem Emissionsvermögen und dem Absorptionsvermögen, Annalen der Physik und Chemie 109, 1860, first printing, pp.300-301
- type: D
- quote: "so ist ein jedes Strahlenbündel im Innern des Raumes seiner Qualität und Intensität nach gerade so beschaffen, als ob es von einem vollkommen schwarzen Körper derselben Temperatur herkäme"
- translation: "each pencil of rays inside the space is in quality and intensity just as if it came from a perfectly black body of the same temperature." (by the agent)
- edition opened: https://archive.org/details/sim_annalen-der-physik_1860_109_2, n107-n108, IMG
- limits: the walls must let no ray through; absorption at each wavelength is used silently

### L33-K04
- claim: Stefan presented the paper to the Vienna Academy at the session of 20 March 1879.
- class: date
- source: Stefan, Über die Beziehung zwischen der Wärmestrahlung und der Temperatur, Sitzungsber. Akad. Wien, math.-naturw. Cl. 79 (II), 1879, first printing, p.388
- type: D
- quote: "Der Secretär Herr Hofrath J. Stefan überreicht eine Abhandlung"
- translation: "The secretary, Hofrath J. Stefan, submits a paper." (by the agent)
- edition opened: https://archive.org/details/sitzungsbericht543klasgoog, n407, IMG
- limits: session date from the heading on p.387; issue date not found

### L33-K05
- claim: Stefan puts the fourth-power law forward as an assumption that reproduces Dulong and Petit's cooling speeds.
- class: content of a paper
- source: Stefan, Über die Beziehung zwischen der Wärmestrahlung und der Temperatur, Sitzungsber. Akad. Wien, math.-naturw. Cl. 79 (II), 1879, first printing, p.392
- type: D
- quote: "wenn man annimmt, dass die von einem Körper ausgestrahlte Wärmemenge der vierten Potenz seiner absoluten Temperatur proportional ist"
- translation: "if one assumes that the heat radiated by a body is proportional to the fourth power of its absolute temperature." (by the agent)
- edition opened: https://archive.org/details/sitzungsbericht543klasgoog, n411, IMG
- limits: Dulong-Petit's own formula fits that table slightly better

### L33-K06
- claim: Stefan says that Wüllner's remark on Tyndall's experiments first led Stefan to the assumption.
- class: act
- source: Stefan, Über die Beziehung zwischen der Wärmestrahlung und der Temperatur, Sitzungsber. Akad. Wien, math.-naturw. Cl. 79 (II), 1879, first printing, p.421
- type: R
- quote: "weil diese Bemerkung mich zuerst veranlasste, die Wärmestrahlung der vierten Potenz der absoluten Temperatur proportional anzunehmen"
- translation: "because this remark first caused me to assume the radiation proportional to the fourth power of the absolute temperature." (by the agent)
- edition opened: https://archive.org/details/sitzungsbericht543klasgoog, n440, IMG
- limits: Wüllner's textbook not opened

### L33-K07
- claim: Boltzmann derives Stefan's law from the electromagnetic theory of light and the second law and calls the calculations provisional.
- class: content of a paper
- source: Boltzmann, Ableitung des Stefan'schen Gesetzes, Annalen 22, 1884, first printing, p.293
- type: D
- quote: "ein gewiss bemerkenswerthes Resultat, wenn auch sicher niemand den vielfach provisorischen Charakter der hier durchgeführten Rechnungen verkennen wird"
- translation: "a surely remarkable result, although no one will fail to see the in many ways provisional character of the calculations carried out here." (by the agent)
- edition opened: https://archive.org/details/sim_annalen-der-physik_1884_22_6, n148, IMG
- limits: uses Kirchhoff (function of t only) without proof

### L33-K08
- claim: By March 1884 Boltzmann had used radiation from a small hole of an isothermal enclosure in place of black-body radiation.
- class: act
- source: Boltzmann, Ueber eine von Hrn. Bartoli entdeckte Beziehung, Annalen 22, 1884, first printing, p.35
- type: R
- quote: "indem ich die Strahlung eines rings mit gleichtemperirten Wänden umgebenen Raumes aus einem kleinen Loche oder Spalte dieser Wände für die eines schwarzen Körpers substituirte"
- translation: "by taking the radiation that leaves a small hole or slit of an enclosure with walls at one temperature in place of that of a black body." (by the agent)
- edition opened: https://archive.org/details/sim_annalen-der-physik_1884_22_5, n34, IMG
- limits: no result given; he says the investigation was begun; not a claim of first use

### L33-K09
- claim: Boltzmann's first paper prints pi phi(t)/c for the radiant heat in unit volume; the correct value is 4 phi/c.
- class: content of a paper
- source: Boltzmann, Ueber eine von Hrn. Bartoli entdeckte Beziehung, Annalen 22, 1884, first printing, p.35
- type: D
- quote: "liefert für die in der Volumeneinheit in Form von Strahlung vorhandenen Wärme den Werth πφ(t)/c"
- translation: "gives for the heat present as radiation in unit volume the value pi phi(t)/c." (by the agent)
- edition opened: https://archive.org/details/sim_annalen-der-physik_1884_22_5, n34, IMG
- limits: the correction is the agent's calculation; the second paper (p.292 fn.) uses 4 phi(t)/cJ

### L33-K10
- claim: Boltzmann reports Bartoli's formula as covering only nearly radial rays.
- class: judgement in print
- source: Boltzmann, Ueber eine von Hrn. Bartoli entdeckte Beziehung, Annalen 22, 1884, first printing, p.35
- type: D
- quote: "Die Gleichung Bartoli's Θ = 2KRs/v auf p. 24 scheint mir blos diejenigen Wärmestrahlen zu umfassen, welche nahe radial die Kugel durchlaufen"
- translation: "Bartoli's equation on p. 24 seems to me to cover only those heat rays that cross the sphere nearly radially." (by the agent)
- edition opened: https://archive.org/details/sim_annalen-der-physik_1884_22_5, n34, IMG
- limits: 'p. 24' is the 1876 memoir

### L33-K11
- claim: Bartoli reports experiments that showed no sensible pushing action of light.
- class: content of a paper
- source: Bartoli, Il calorico raggiante e il secondo principio di termodinamica, Nuovo Cimento (3) 15, 1884, p.200, reprint and continuation of 1876
- type: D
- quote: "Mi sembra quindi vittoriosamente dimostrato che non si può attribuire alla luce ordinaria come alla luce polarizzata nessun sensibile potere impulsivo sopra i corpi su cui cade"
- translation: "It seems to me victoriously shown that no sensible impulsive power on the bodies it falls on can be attributed to ordinary or polarised light." (by the agent)
- edition opened: https://fisica.unipv.it/percorsi/pdf/bartoli-NC-1884.pdf, PDF page 8, IMG
- limits: he does not exclude a very weak action

### L33-K12
- claim: Boltzmann was first Stefan's student and then for years Stefan's assistant.
- class: tie
- source: Boltzmann, Populäre Schriften, Leipzig: Barth, 1905, reprint of speeches, speech of 8 Dec 1895, p.102
- type: R
- quote: "Obwohl zuerst Student und dann jahrelang Assistent, hörte ich von ihnen nie ein anderes Wort, als es der Freund zum Freunde spricht"
- translation: "Although first a student and then for years an assistant, I never heard from them any word other than a friend speaks to a friend." (by the agent)
- edition opened: https://archive.org/details/populreschrifte00boltgoog, n111, IMG
- limits: 'ihnen' is Stefan and Loschmidt; spoken after Stefan's death

### L33-K13
- claim: Boltzmann had one passing contact with Kirchhoff about 17 years before November 1887.
- class: tie
- source: Boltzmann, Populäre Schriften, Leipzig: Barth, 1905, reprint of speeches, speech of 15 Nov 1887, pp.51-52
- type: R
- quote: "da ich nur einmal vor etwa 17 Jahren ganz flüchtig und vorübergehend mit Kirchhoff verkehrte"
- translation: "since I had dealings with Kirchhoff only once, about 17 years ago, quite fleetingly and in passing." (by the agent)
- edition opened: https://archive.org/details/populreschrifte00boltgoog, n60-n61, IMG
- limits: the year about 1870 is an inference; no place named

## 9. Episode proposals

1. **The clerk of the Academy hands in a paper (20 March 1879).** Situation: Stefan, secretary of the class, submits the Stefan paper (p.388). Work: the fourth power tested on cooling data from 1817 onward and on the data of others. Consequence: a rule with no derivation that Boltzmann cites in 1884.
2. **Boltzmann corrects and derives (March 1884 and after).** Situation: first paper dated "Graz, im März 1884" (p.39), occasioned by Bartoli and Eddy. Work: second paper, pp.291-294. Consequence: psi = c t^4, with Boltzmann's own words on its provisional character (p.293).
3. **Bartoli claims priority (Florence, 1 May 1884).** Situation: Bartoli reprints 1876 pages to establish priority over Eddy (p.200) and adds a postscript when Annalen no.5 arrives (p.202). Consequence: an exchange in print; no reply of substance found.

## 10. Not found, not legible, not checked

- Bartoli, 1876 memoir: not opened (only copy found is at HathiTrust, which refuses scripts).
- Kirchhoff 1859 note, first printing in the Monatsberichte: not opened (BBAW link 404; other sites refuse scripts). Read in the 1898 reprint.
- Issue dates of the Annalen parts and of the Stefan Heft.
- Maxwell, Treatise Art. 792: not opened; cited as Boltzmann cites it.
- Any measurement of radiation pressure; the Balfour Stewart dispute.
- A letter between Bartoli and Boltzmann; an act of Stefan on the 1884 derivation; place of the Kirchhoff contact.
- Stefan pp.393-405, 411-413, 417-418 and 424-427: machine text only (tables and the Sun numbers recomputed where stated).
- Stefan p.392: the sign of the seventh Dulong-Petit residual is unclear.

## 11. Sites and tools

archive.org (page images, machine text); fisica.unipv.it (Bartoli PDF, rendered with PyMuPDF); web search (SEC only: Carazza and Kragh 1989 abstract; Treccani, Bartoli); histmath-heidelberg.de (SEC); bibliothek.bbaw.de (404). Client name research-script/1.0. Refusals were not bypassed. Scripts, all PASS: code/ch33/step6-checks/laws/boltzmann.py, stefan.py, bartoli.py, kirchhoff.py.
