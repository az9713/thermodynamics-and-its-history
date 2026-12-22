STATUS: COMPLETE

# Chapter 33, late source task (ch33-src)

Access marks: `IMG` = read on the page image for this report; `OCR` = machine text only; `REC` = catalogue record; `SEC` = secondary page; `NO` = not opened. "NOT OPENED" does not mean "missing". Run date 2026-12-22. Scans: `https://archive.org/details/<item>`; image index `nK` = page image `https://archive.org/download/<item>/page/nK_w1000.jpg`.

## 1. Planck's resonator papers

**Short answer.** The papers of 1895 and 1896 give the resonator's absorption, emission and equation of motion. Neither paper gives a relation between the resonator energy $U$ and the radiation energy density or the intensity of black radiation. That relation is built in the fifth communication of 1899 (section 1.4). Plan section 9 says the relation $u_\nu=8\pi\nu^2U/c^3$ is built on the papers of 1895 and 1896. Correct reading: the 1895 and 1896 papers supply the resonator; the radiation relation is in 1899.

### 1.1 First paper: stationary resonance, 21 March 1895

M. Planck, "Absorption und Emission elektrischer Wellen durch Resonanz", Sitzungsber. Berlin 1895, pp. 289-301 (session of 21 March: minutes of the session, `OCR`). Item `sitzungsberichte1895deut`; page 289 = leaf 313 in the leaf map; p. 301 = n324 (`IMG`). Reprint by the author: Wied. Ann. 57 (1896), pp. 1-14, head (`IMG`): "Aus den Sitzungsberichten der k. preuss. Akad. der Wissensch. zu Berlin, phys.-math. Klasse vom 21. März 1895; mitgetheilt vom Hrn. Verf." Item `sim_annalen-der-physik_1896_57_1`; K = page + 11. `IMG`: pp. 1, 7, 8, 9, 14. Other pages `OCR`.

**What is derived.** A linear resonator, small against the wavelength, is driven by a periodic plane or general wave. Joule heat is neglected. In the stationary state the energy it radiates equals the energy it takes from the primary wave. The paper uses no differential equation of the resonator. The phase difference stays a free constant.

- Hertz function, p. 2 (`OCR`): $F=\frac{\alpha}{r}\sin\Theta$, $\Theta=2\pi\left(\frac{t}{\tau}-\frac{r}{\lambda}\right)+\delta$. $\alpha$ = amplitude of the resonator moment, $\tau$ = period, $\lambda=c\tau$.
- Condition of zero net outflow, p. 7, equation (10a) (`IMG`): $\alpha=\frac{3}{8\pi^3}\frac{\lambda^3}{\tau}\int_0^\tau dt\,Z'_0\cos\left(\frac{2\pi t}{\tau}+\delta\right)$. **Misprint:** the image prints $2\pi\tau$ in the argument of the cosine where $2\pi t$ is required.
- With $Z'_0=A\cos(2\pi t/\tau+\delta')$, p. 8 (`IMG`): $\alpha=\frac{3}{16\pi^3}\lambda^3A\cos(\delta'-\delta)$.
- Maximum resonance $\delta=\delta'$, p. 9, (12) and (13) (`IMG`): $\alpha=\frac{3}{16\pi^3}\lambda^3A$; energy absorbed in one period $\frac{16\pi^4}{3\lambda^3}\alpha^2=\pi\alpha A=\frac{3}{16\pi^2}\lambda^3A^2$. Checked.

**The motive, p. 14** (`IMG`; this is the page of the footnote of 1897):

> Jedoch haben weder akustische noch im engern Sinn elektrische Aufgaben zu der vorliegenden Untersuchung geführt.

(p. 13 end, `OCR`.) Then p. 14 (`IMG`):

> Dieselbe ist vielmehr angeregt worden durch die Frage nach den stationären Strahlungsvorgängen innerhalb eines mechanisch ruhenden Mediums, welches sich auf gleichmässiger constanter Temperatur befindet und von Körpern der nämlichen Temperatur umgeben ist.

> Jedes absorbirende bez. emittirende Theilchen wirkt ähnlich wie das oben behandelte secundäre Schwingungscentrum, es hat die Bedeutung, die auffallende und durch Resonanz in bestimmtem angebbarem Betrage absorbirte Strahlung immer auf's Neue nach allen Richtungen zu zerstreuen. Das Kirchhoff'sche Gesetz von der Proportionalität des Absorptions- und des Emissionsvermögens ist eine unmittelbare Folge dieses Verhaltens.

The same text is on Sitzungsber. 1895, p. 301 (`IMG`), which prints "angebbaren" where Ann. 57 prints "angebbarem". The sentence quoted in Sitzungsber. 1897, p. 59 ("die auffallende ... zu zerstreuen", footnote "diese Berichte S. 301, 1895. Wied. Ann. 57, S. 14, 1896", `IMG`, image n76 of `sitzungsberichte1897deutsch`) is this passage. The claim on Kirchhoff's law is the author's one sentence; the paper gives no separate proof of it.

### 1.2 Second paper: radiation damping, 20 February 1896

M. Planck, "Ueber electrische Schwingungen, welche durch Resonanz erregt und durch Strahlung gedämpft werden". First printing: Sitzungsber. Berlin 1896, p. 151 onward (session 20 February; `OCR`, item `sitzungsberichte1896deut`; pages not compared). Reprint: Wied. Ann. 60 (1897), p. 577 onward, head (`IMG`): "vom 20. Febr. 1896; mitgetheilt vom Hrn. Verf." Item `sim_annalen-der-physik_1897_60_4`; K = page - 575. `IMG`: pp. 577, 589, 591, 592, 593. Other pages `OCR`.

p. 577, footnote (`IMG`), names the first paper as "21. März 1895, p. 289; Wied. Ann. 57. p. 1. 1896".

**What is derived**, with the dipole moment $f(t)$, the exciting field component $Z'_0(t)$ at the resonator, $c$ = speed of light, electrostatic units:

- p. 589, (19) (`IMG`): resonator energy $U=\tfrac12Kf^2+\tfrac12Lf'^2$; $K$, $L$ positive constants of the resonator. This is an assumption ("Wir wollen nun in der Folge den einfachsten Fall voraussetzen", pp. 588-589, `OCR` for p. 588).
- p. 591, (25) (`IMG`): $Kf+Lf''-\frac{2}{3c^3}f'''=Z'_0$. The text says it differs from a friction-damped forced oscillation "nur dadurch ..., dass der Einfluss der Dämpfung nicht durch ein Glied mit $f'$, sondern durch ein Glied mit $f'''$ dargestellt wird."
- p. 592, (27) (`IMG`), after the runaway root is excluded and weak damping is used: $Lf''+\frac{2K}{3c^3L}f'+Kf=Z'_0$.
- p. 593, (28)-(30) (`IMG`): $\tau_0=2\pi\sqrt{L/K}$; logarithmic decrement $\sigma=\tau_0\frac{K}{3c^3L^2}=\frac{2\pi}{3c^3}\sqrt{K/L^3}=\frac{16\pi^4}{3\lambda^3K}$ with $\lambda=c\tau_0$.
- p. 593 (`IMG`): $L=\frac{4\pi^2}{3c^3\sigma\tau_0}$ and, as printed, $K=\frac{16\pi}{3c^3\sigma\tau^3}$. **Misprint:** (28)-(30) require $K=\frac{16\pi^4}{3c^3\sigma\tau_0^3}$. The script checks this.
- p. 593, (31) (`IMG`), **the equation of the resonator:**
$$f''+\frac{2\sigma}{\tau_0}f'+\frac{4\pi^2}{\tau_0^2}f=\frac{3c^3\sigma\tau_0}{4\pi^2}Z'_0 .$$

**The damping.** It is damping by radiation only. p. 579 (`OCR`) says earlier calculations left radiation out of the damping or included it in the resistance term. p. 579, footnote (`OCR`): Hertz (1889) first computed the radiated energy; Poincaré (1894) gave a method for the radiation damping, "die jedoch von der hier entwickelten gänzlich verschieden ist". p. 580 (`OCR`): radiation damping keeps energy conservation without a second kind of energy, so Planck calls it "conservative Dämpfung". p. 581 (`OCR`):

> Das Studium der conservativen Dämpfung scheint mir desshalb von hoher Wichtigkeit zu sein, weil sich durch sie ein Ausblick eröffnet auf die Möglichkeit einer allgemeinen Erklärung irreversibler Processe durch conservative Wirkungen [...]

(OCR text; compare with the image before print.) This states the aim one year before the first communication of 4 February 1897.

### 1.3 Ann. 60, p. 597-599 (`OCR`)

The paper compares the computed decrement ($o$ = 0,29 0,30 0,32 in the OCR text, with a doubtful third digit) with Bjerknes's measured 0,4 for a Hertz oscillator. It is a comparison for electric oscillators, not for heat radiation. Do not use the numbers without the image.

### 1.4 Where the relation between resonator energy and radiation is built

Sitzungsber. 1899, p. 461, equation (34) (`IMG`, item `sitzungsberichte1899deutsch`, n518): for a stationary, isotropic, unpolarised radiation,
$$U=\frac{c^2}{\nu^2}\,\mathfrak K .$$
The page reads: "Ist die Strahlung auch noch unabhängig von der Zeit, oder der Strahlungszustand »stationär«, so ist auch $U$ von der Zeit unabhängig und:". $\mathfrak K$ = spectral intensity of one polarised ray. With $u=4\pi K/c$ (eq. (28)) and $K=2\int\mathfrak K\,d\nu$ for unpolarised radiation (eq. (25); both in ch33-planck.md from p. 455-461) the result is $u_\nu=8\pi\nu^2U/c^3$. The last formula is modern notation; do not attribute it to the print. ch33-planck.md writes the equation as $\mathfrak K=\nu^2U/c^2$; this is the same equation solved for $\mathfrak K$, and the page image now confirms it.

## 2. The weak pages of plan section 9

All named pages were read as page images for this report (`IMG`). No report file was edited. Apply these changes to the text of the reports.

### 2.1 Corrections

| # | Place | The report says | The image shows | Image |
|---|---|---|---|---|
| 1 | ch33-wien.md:369 | Paschen's cavities "373-728 K" | **373° to 723° abs.** (728 is a machine-text error) | `verhandlungende63unkngoog` n237, p. 226 |
| 2 | ch33-wien.md:367 | deviations "nicht auf zufälligen Beobachtungsfehlern beruhen" (stated as fact) | The print hedges: "ist **wahrscheinlich gemacht**, dass die Abweichungen zwischen der beobachteten und nach Formel (3) berechneten Energiecurven nicht auf zufälligen Beobachtungsfehlern beruhen." | n234, p. 223 |
| 3 | ch33-planck.md:100 | the quotation "Nur darf man diese Sätze nicht so auffassen ..." is on p. 1017 | The sentence that leads to it ("Wenn daher Hr. Planck sagt, ...") is on p. 1017; the quoted sentence is on **p. 1018**, first lines. The words are correct. | `sitzungsberichte1897deut` n348, n349 |
| 4 | ch33-planck.md:98 | "p. 662: no entropy expression and no proof of one-sidedness is given" (reads as the agent's finding) | It is **Boltzmann's statement** about Planck's first communication. Quote it as his. | `sitzungsberichte1897deutsch` n691, p. 662 |

### 2.2 Page by page

**Verh. DPG 2, p. 37** (`verhandlungende01goog` n47; rule n = p + 10 holds here). The machine text in ch33-wien.md:375 agrees with the image in both quoted phrases. Additions from the image: the chair was E. Warburg; the title of Pringsheim's report is "über die Strahlung des schwarzen Körpers und des Platins für lange Wellen"; Planck discussed the premises "ausführlich"; the last words are "welche demnächst zur Veröffentlichung kommen wird." Full sentence:

> Hr. M. Planck bespricht darauf im Anschluss an die beiden vorangegangenen Vorträge ausführlich die Voraussetzungen, welche der von ihm entwickelten Strahlungstheorie zu Grunde liegen, und berichtet über eine neuerdings von ihm gefundene direkte Deduktion der Strahlungs-Entropie aus dem zweiten Hauptsatz der Thermodynamik, welche demnächst zur Veröffentlichung kommen wird.

**Verh. DPG 1, pp. 223-226** (`verhandlungende63unkngoog` n234-n237; rule n = p + 11; session of 3 November 1899).
- p. 222 (n233) states without a hedge that the deviations between theory and observation are systematic: "Dass die Abweichungen zwischen Theorie und Beobachtung systematischer Natur sind, tritt deutlich hervor, ...". The hedge of correction 2 belongs only to the p. 223 sentence about chance errors.
- p. 223: see correction 2. The series II radiator was not black (its maximum energy goes as the 5,2nd power of $T$), and its $c$ was nearly the same as in the other series.
- p. 224: "Der von uns benutzte elektrisch geglühte schwarze Körper giebt dieses Vertheilungsgesetz nicht exact wieder." The isochromates are "nach der $1/T$-Axe schwach convex gekrümmt". The authors say this curvature escaped them before. p. 224 also says Wien derived $E=C\lambda^{-5}e^{-c/\lambda T}$ "theoretisch einwandsfrei" under Stefan's law and the displacement law. That is the authors' 1899 judgement; plan section 7, point 4, forbids the book to state it.
- p. 225: the quotation "Soviel uns scheint, wäre die Planck'sche Theorie erst zwingend, ... der dem Entropiegesetz widerspricht." agrees word for word. **Misprint on p. 225:** the formula is printed $E=C\lambda^{-5}e^{-\lambda/cT}$; p. 224 and the context require $e^{-c/\lambda T}$. Do not copy the formula from p. 225.
- p. 226: "innerhalb 2—9 μ in vollkommener Uebereinstimmung mit der Wien-Planck'schen Gleichung" agrees; see correction 1. The authors also write that the deviations grow with temperature and exceed the errors from diffuse radiation considerably, and that a final judgement needs a wider range.

**Sitzungsber. 1899, p. 405** (`sitzungsberichte1899deutsch` n458; on this page n = p + 53). Head: "Von Prof. F. Paschen in Hannover. (Vorgelegt von Hrn. Planck.)". The account in ch33-wien.md:343 agrees for what p. 405 holds. From the page: in Paschen's earlier data the exponent $\alpha$ "nahm von 6.4 bis 5.2 ab, wenn man vom reflectirenden Platin zur gut absorbirenden Kohle ging."

**Boltzmann, Sitzungsber. 1897, pp. 661 and 662** (`sitzungsberichte1897deutsch` n690, n691). The quotation on p. 661, "Alle Einseitigkeiten, ... einseitige Anfangsbedingungen wählt.", agrees. p. 662 ends with "Ausgegeben am 24. Juni." and holds these words (see correction 4):

> Auf die Rechnungen Hrn. Planck's einzugehen, habe ich hier keine Veranlassung. Denn von der Aufstellung eines mathematischen Ausdrucks, der eine der Entropie analoge Rolle spielt, ja von einem Beweise, dass die Strahlung unbedingt einseitig verläuft, ist daselbst gar keine Rede.

**Boltzmann, Sitzungsber. 1897, p. 1017** (`sitzungsberichte1897deut` n348). Even for infinitely small resonators, each outgoing wave has an equally possible incoming reverse, "ist wieder jeder Vorgang reversibel." Footnote 2 refers to Wiener Sitzungsberichte II, Bd. 105, p. 911, and Wied. Ann. 60, p. 235. See correction 3.

**Boltzmann III, pp. 623-627** (**REPRINT**, Wissenschaftliche Abhandlungen 3, 1909, no. 127; `wissenschaftliche-abhandlungen` n642-n646; the first printing was not searched again). The equations in ch33-planck.md:102 agree: (a) $f_u(t)=f(-t)$; (b) $\varphi_u(\omega)=-\varphi(-\omega)-f(-\omega)$. p. 624: Planck's process B "ist daher nicht die Umkehr des Vorganges A". p. 627 states the error in one line: "Das Versehen Hrn. Plancks besteht also darin, daß er statt unserer Gleichung (b) $\varphi_u(t)=-\varphi(-t)$ setzt." The reason on pp. 626-627: Planck's exciting force $Z$ is a defined fraction of the total electric force, and this fraction changes under reversal. The spelling "daß" is the reprint's; do not give it as the spelling of 1898.

**Still machine text (not in this task):** comm. 5, pp. 443-453, 467-469, 472-475; A2, pp. 722-728; Wien's recollection (transcription).

## 3. Maxwell on the pressure of radiation

J. C. Maxwell, *A Treatise on Electricity and Magnetism*, vol. II, **first edition**, Oxford: Clarendon Press, 1873, Art. 792, p. 391, under the head "Energy and Stress of Radiation." Scan https://archive.org/details/electricandmagne02maxwrich ; title page n8 (`IMG`), p. 391 = n422 (`IMG`), p. 392 = n423 (`IMG`). Boltzmann's citation "vol. II Artikel 792. p. 391. 1873" agrees. Plan section 9 can move this item out of "Not opened".

Art. 792 derives from the electric and magnetic stresses that a plane wave exerts a pressure $2p$ along its direction, where $p$ is the electrostatic (or electrokinetic) energy per unit volume. The conclusion:

> Hence in a medium in which waves are propagated there is a pressure in the direction normal to the waves, and numerically equal to the energy in unit volume.

Art. 793, p. 391 (`IMG`):

> Thus, if in strong sunlight the energy of the light which falls on one square foot is 83.4 foot pounds per second, the mean energy in one cubic foot of sunlight is about 0.0000000882 of a foot pound, and the mean pressure on a square foot is 0.0000000882 of a pound weight. A flat body exposed to sunlight would experience this pressure on its illuminated side only, and would therefore be repelled from the side on which the light falls.

pp. 391-392 (`IMG`):

> It is probable that a much greater energy of radiation might be obtained by means of the concentrated rays of the electric lamp. Such rays falling on a thin metallic disk, delicately suspended in a vacuum, might perhaps produce an observable mechanical effect.

Limits: the statement is for a plane wave in one direction. The factor 1/3 for cavity radiation is not in Art. 792; Boltzmann derives it (ch33-laws.md, p. 291). Script check: $83.4/0.0000000882=9.46\times10^8$ ft/s, a velocity of $2.88\times10^8$ m/s (conversion 1 ft = 0.3048 m, modern, not from the source).

## 4. The first measurements of the radiation pressure

### 4.1 Lebedew 1901

P. Lebedew, "Untersuchungen über die Druckkräfte des Lichtes", *Annalen der Physik* (4) 6, 1901, begins p. 433; received 23 August 1901; Moscow. Scan https://archive.org/details/sim_annalen-der-physik_1901_6_3 ; rule on these pages n = p - 429. Pages 433 and 453-458 are `IMG` (n4, n24-n29); the text on the vanes and on Table I is `OCR`.

**The unit** (p. 454): the energy on the vane was measured with a calorimeter. The pressure that Maxwell and Bartoli give for a black body, $p=E/(3\cdot10^{10})$, is Lebedew's "MB-Einheit": $p=0{,}000\,025\,8$ dyn. A black vane therefore has the expected value **1,0 MB**.

**One absolute comparison** (p. 455), for the vane of his Table I:

$$p=\frac{0{,}000\,030\,8\pm0{,}000\,001\,7}{0{,}000\,025\,8}=(1{,}19\pm0{,}07)\,MB.$$

The machine text indicates that the Table I vane is the platinised (black) vane (2) of apparatus III; this identification is `OCR`. The script reproduces 1,19 and 0,07.

**Table "Resultate"** (p. 456, white light, MB units). Platinised vanes, thick and thin (the thick layer five times the thin one, `OCR`): apparatus I 1,8 and 1,3; apparatus III 1,5 and 1,2. The row "Berechnet" below them (1,2 and 1,1) is **not** the Maxwell value. The agent's inference: it is the value extrapolated to zero thickness of the platinum layer, $(5p_{thin}-p_{thick})/4$, which gives exactly these two numbers (script check). The pages read do not state the formula. The expected values for reflecting metals, from his photometry (Table V, p. 455): platinum 1,5; aluminium 1,6; nickel 1,4.

**Stated uncertainty** (p. 457, `IMG`): the absolute pressure "mit einer Genauigkeit von $\pm$ 8 Proc."; the calorimetric unit "wohl auf $\pm$ 7 Proc. genau"; the reflectivity about 10 %; "Für weisses Licht würde der noch zulässige absolute Fehler der Messung auf ca. $\pm$ 20 Proc. zu schätzen sein."

**His conclusion** (p. 458, `IMG`):

> Diese Druckkräfte des Lichtes stimmen innerhalb der Versuchsfehler quantitativ mit den von Maxwell und von Bartoli berechneten ponderomotorischen Kräften der Strahlung überein.

p. 433 quotes Maxwell, Art. 792, in German from the Weinstein translation (Berlin 1883), and names Bartoli (1876).

**Discrepancy** (p. 454, `IMG`, enlarged): $E=1{,}55^\circ\cdot3{,}61\cdot4{,}18\cdot10^{7}/300$ is printed as $7{,}74\cdot10^{5}$; the printed factors give $7{,}80\cdot10^{5}$ (0,8 % more). The source of the difference is not decidable from the page. It changes no conclusion.

### 4.2 Nichols and Hull 1903

E. F. Nichols and G. F. Hull, "Über Strahlungsdruck", *Annalen der Physik* (4) 12, 1903, begins p. 225 (German translation of their English manuscript); dated Dartmouth College, December 1902; received 2 March 1903. Scan https://archive.org/details/sim_annalen-der-physik_1903_12_2 ; pp. 261 and 263 are `IMG` (n40, n42), the opening `OCR`. The 1901 paper and the *Physical Review* printing: **NOT OPENED**.

**Method** (`OCR`): silvered glass vanes on a torsion balance in moderately rarefied gas.

**Observed against calculated** (p. 261, unit $10^{-5}$ dyn):

| Light | Observed | Calculated | Printed difference |
|---|---|---|---|
| through air | 7,01 ± 0,02 | 7,05 ± 0,03 | -0,6 % |
| through red glass | 6,94 ± 0,02 | 6,86 ± 0,03 | +1,1 % |
| through a water layer | 6,52 ± 0,03 | 6,48 ± 0,04 | -0,6 % |

The ± are probable errors (p. 263). **Misprint:** in the third row observed exceeds calculated, so the difference is +0,6 %, not -0,6 %. The footnote on p. 261 says the three rows are independent experiments; do not compare the rows with each other.

**Conclusion** (p. 263, `IMG`): "Die Maxwell-Bartolische Theorie ist somit innerhalb der wahrscheinlichen Beobachtungsfehler quantitativ bestätigt."

The authors write (`OCR`) that neither Lebedew's paper nor their own earlier one gave, in their opinion, a sufficient quantitative confirmation; their earlier agreement was accidental (an error in the bolometer resistance).

**For the writers.** 1901: Lebedew showed the pressure exists and agrees with Maxwell's value within errors that he put at about 20 % for white light. 1903: Nichols and Hull found agreement to about 1 % (rows: 0,6 %, 1,2 %, 0,6 %; the print says 1,1 for the second).

## 5. Balfour Stewart's paper of 1858

Balfour Stewart, "An Account of some Experiments on Radiant Heat, involving an extension of Prevost's Theory of Exchanges", communicated by Professor Forbes, *Transactions of the Royal Society of Edinburgh* 22, Part I, begins p. 1. **Read 15th March 1858.** Scan https://archive.org/details/transactionsofro22royal ; pp. 1, 2, 13, 14 are `IMG` (n24, n25, n36, n37). The year of publication of the volume was not read on its title page; give the date of reading only.

**What the paper does** (p. 1): it compares, with a thermopile, the heat radiated by polished plates of different substances and thicknesses with the heat from lamp-black at the same temperature, in quantity and in quality, and then connects the results with theory.

**What it claims** (p. 13): Art. 12 (not opened as an image) gives that a thin slice radiates as much as it absorbs; Art. 19 adds that this holds for each kind of heat:

> Considering, therefore, the heat of any temperature to consist of heterogeneous rays, we may state the law thus: "*The absorption of a plate equals its radiation, and that for every description of heat.*"

Art. 20 (pp. 13-14) gives "A more rigid demonstration": two equal plates inside a body at uniform temperature; the radiation that crosses them keeps the same intensity and the same quality, so "this equality between the radiation and absorption must hold for every individual description of heat" (p. 14). The argument assumes "an equal and independent radiation of each particle" (p. 14). Art. 24 (p. 14) says that reflection at the surfaces had not yet been taken into account up to that point.

**A safe sentence for 33.1:** "In March 1858 Balfour Stewart read to the Royal Society of Edinburgh a paper which stated, from experiments with a thermopile and an argument about plates at one temperature, that the absorption of a plate equals its radiation for every kind of radiant heat." No priority is decided here, and the paper was not compared with Kirchhoff's.

## 6. Rubens 1899

**Which paper.** H. Rubens, "Ueber die Reststrahlen des Flussspathes", *Wiedemann's Annalen* 69, 1899, pp. 576-588. Lummer and Pringsheim cite it in footnote 2 of Verh. DPG 1, p. 222 (`IMG`, `verhandlungende63unkngoog` n233): "H. Beckmann, Inaug.-Dissert. Tübingen 1898. Vgl. H. Rubens, Wied. Ann. 69. p. 576—588. 1899." Scan https://archive.org/details/sim_annalen-der-physik_1899_69_3 ; pp. 576 and 586 are `IMG` (n49, n59), the other pages `OCR`. A machine-text search for "Rubens" and "Beckmann" in the saved Sitzungsberichte volumes of 1897 to 1899 found no citation of this paper by Planck (a search can miss spaced-out names).

**What it measured.** Residual rays (Reststrahlen): radiation left after repeated reflection on fluorspar. p. 576: two earlier series (Rubens and E. F. Nichols, 1897) put the energy maximum at 24,4 μ and 23,7 μ. The new work, with a better spectrometer and a thermopile, studies the distribution in diffraction spectra after two to six reflections and resolves two maxima; pp. 583-585 (`OCR`) use bands at 24 and 31,6 μ.

**What it did with the radiation law.** It did not itself measure the temperature dependence. It re-analysed the dissertation of H. Beckmann (Tübingen 1898), who measured the residual rays of a black body after four reflections from 193 to 873° absolute. pp. 583-586:
- Beckmann, assuming one wavelength 24,4 μ, found that Wien's curve fits with $c_2=24250$, against 14500 from Paschen and from Lummer and Pringsheim at much shorter waves. (Lummer and Pringsheim, p. 222, give Beckmann's value as 24000.)
- Rubens, with two bands, finds that the data need $c_2=26000$ (`OCR`), and that with 14500 the calculated values are far outside the errors, "in einem Falle mehr als 100 Proc."
- p. 586 (`IMG`): one could conclude that Wien's law with $c_2=14500$ is completely wrong in the far infrared. Rubens argues that the absolute effect on the curve of a hot black body would be small and hard to see there.

**For the writers.** A safe sentence: "In 1899 Rubens, re-working Beckmann's measurements near 24 to 32 μ, showed that Wien's formula fitted them only if its constant was 26 000 instead of the 14 500 found at short waves." This is evidence against a single constant, a year before the measurements of 1900. Do not say that Rubens rejected Wien's law: the paper does not state that.

**A number not to copy** (p. 586, `IMG`, enlarged): "die Ordinate für 1 μ auf ca. 1/12" for $\vartheta=1000°$ and $c_2$ raised from 14500 to 26000. The printed formula gives $e^{-11{,}5}$, about $1/100000$. The same page gives a reduction of 36 per cent at 32 μ; the formula gives 30 per cent. The script checks both.

## 7. Access, not opened, and the check

**NOT OPENED (this does not mean missing):**
- Nichols and Hull, the paper of 1901 and the *Physical Review* printing of 1903 (the German printing of 1903 was opened).
- Stewart, Art. 12, as a page image (it is cited through Art. 19 only), and the title page of the Transactions volume.
- H. Beckmann's dissertation (Tübingen 1898).

**Refusals.** archive.org returned HTTP 503 for some downloads. Most of those item names were guesses that do not exist; the existing items (from a catalogue search) downloaded normally. No other route was used.

**Check.** `code/ch33/step6-checks/late/check.py`, run with `python -X utf8 -I`; last line PASS. It tests the absorbed-energy forms and the misprinted constant of section 1, the relation of section 1.4, Boltzmann's equations (e) and (g), Maxwell's numbers, Lebedew's quotient, extrapolation and calorimeter value, the Nichols-Hull differences, and the two exponentials of section 6.

STATUS: COMPLETE
