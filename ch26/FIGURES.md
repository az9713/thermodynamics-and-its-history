# Chapter 26 figures

12 drawn figures and 33 source images, for the chapter as written again on 2026-12-23. The [source manifest](img/MANIFEST.md) records source, maker, date and rights. The [plotting program](../code/ch26/figures.py) computes every curve and fails if two texts of a drawing overlap. Each drawing was rendered at 390 px width and looked at; each carries the words "modern reconstruction".

An anchor names a place in the assembled chapter. "Heading" places the figure after the heading line, "<Heading" before it, and "~words" before the one paragraph that begins with these words. `code/ch26/add_figures.py` reads the anchors, captions, text alternatives and links from this file.

## Drawings of the plan

| Plan | State |
|---|---|
| D1 | drawn |
| D2 | not drawn: no opened source for a density equation of carbon dioxide |
| D3 | drawn |
| D4 | drawn |
| D5 | drawn |
| D6 | not drawn: a geometry sketch, dropped to keep the number of drawings; the text carries the construction |
| D7 | drawn |
| B-1 | drawn |
| B-2 | drawn |
| B-3 | not drawn: the 30 points of thesis p. 77 were not transcribed |
| B-4 | drawn |
| B-5 | not drawn: number of drawings limited; p. 468 is placed as a picture |
| B-6 | drawn |
| B-7 | not drawn: dropped to keep the number of drawings |
| B-8 | drawn |
| B-9 | not drawn: the full series of readings of 10 July 1908 is not in the plan |

Also drawn: the Andrews readings and the equal areas.

## Drawings

## [trace-of-air.svg](fig/trace-of-air.svg) (§26.1, `~The volume $l$ here is that of the whole sample`)

**Text alternative.** Measured points at 13.1 °C rise slowly as the volume falls. Two model curves for 1/500 and 1/1000 of air rise more steeply at small volumes.

**Caption.** Modern reconstruction. The line that should be flat, enlarged. The model keeps all the air in the vapor space; for the last three points it gives too much.

**Data.** Plan A, Statement 3; points from the CSV. Plan number: D1.

## [andrews-pressure-proxy.svg](fig/andrews-pressure-proxy.svg) (§26.1, `<#### 8. Which temperature did three trials measure?`)

**Text alternative.** Volume of carbonic acid against the air-manometer reading for six temperatures. At 13.1 and 21.5 °C the curves have a nearly vertical part; above 31 °C they do not.

**Caption.** Modern reconstruction. The measurements of 1869 at six bath temperatures, joined by straight lines. The horizontal axis is the reading of the air manometer, not a true pressure.

**Data.** `andrews1869.csv` (83 rows, Appendix not drawn).

## [running-mean.svg](fig/running-mean.svg) (§26.2, `<#### 5. A planet, a spring, a molecule`)

**Text alternative.** Above, a running mean that keeps moving between 1/2 and 3/4. Below, a bound that falls toward zero.

**Caption.** Modern reconstruction. A bounded motion whose mean kinetic energy has no limit, while the difference of the two averages of the theorem still goes to zero. Logarithmic time.

**Data.** Amplitude 1 and 2 on blocks that grow by powers of 4; the joins of unit length are drawn as jumps. Plan number: D3.

## [three-loads.svg](fig/three-loads.svg) (§26.3, `<#### 7. A rigid vessel does not help`)

**Text alternative.** Above, the isotherm at 0.9 of the critical temperature with three horizontal loads. Below, g against volume for each load, with two minima and one maximum.

**Caption.** Modern reconstruction. The isotherm of the van der Waals equation at 0.9 of the critical temperature (§26.5), not the invented one of the example, with three loads. Each crossing above is a stationary point of g below. At the middle load the two minima are level.

**Data.** Reduced van der Waals equation at T_r = 0.9. Plan number: D4.

## [path-round-the-end.svg](fig/path-round-the-end.svg) (§26.3, `<#### 10. St Petersburg, November 1870`)

**Text alternative.** Above, the coexistence line in the temperature and pressure plane ends at a point; a path of three legs passes to the right of it. Below, the same path in volume and pressure passes over the two-phase region.

**Caption.** Modern reconstruction. From gas A to liquid D without crossing the line: heat, compress, cool. No surface appears on the way.

**Data.** Reduced van der Waals equation: T_r 0.85 to 1.15, p_r 0.30 to 1.30. Plan number: D5.

## [second-coefficient.svg](fig/second-coefficient.svg) (§26.4, `<#### 11. The size of a molecule of air`)

**Text alternative.** Four rising curves of pv/RT against b/v that share their first slope.

**Caption.** Modern reconstruction. Spheres without attraction. All four agree at first order; the model lies above the hard-sphere series with 5/8.

**Data.** Formulas; 5/8 is the hard-sphere third coefficient, cited from Boltzmann in §26.4. Plan number: D7.

## [three-volumes.svg](fig/three-volumes.svg) (§26.5, `<#### 3. The unstable volumes and the liquid below zero pressure`)

**Text alternative.** Temperature and pressure plane with the two turning-pressure curves meeting at (1,1) and the coexistence curve between them.

**Caption.** Modern reconstruction. The reduced equation has three volumes in the shaded part: below the upper curve, and above both the lower curve and zero pressure. The lower curve crosses zero pressure at T_r = 27/32.

**Data.** Plan B, (26.248). Plan number: B-1.

## [minimum-and-cooling.svg](fig/minimum-and-cooling.svg) (§26.5, `<#### 9. Close to the critical point`)

**Text alternative.** Two arches in the temperature and pressure plane, the larger one for cooling, with vertical lines for helium and air.

**Caption.** Modern reconstruction. The curve of the minima of pv and the border of cooling of the model, in reduced units. The parts near low temperature are not all stable states.

**Data.** Plan B, Theorems 26.5-C and D; helium with T_c = 5.3 K, air with −157.9 °C. Plan number: B-2.

## [covolume-functions.svg](fig/covolume-functions.svg) (§26.6, `~The second display shows a property`)

**Text alternative.** Three curves against the share of filled volume; the logarithm is the steepest.

**Caption.** Modern reconstruction. Maxwell's two-term logarithm, a constant b, and the first-order line of slope 4.

**Data.** Formulas (26.312) to (26.315) of Plan B. Plan number: B-4.

## [equal-areas.svg](fig/equal-areas.svg) (§26.7, `<#### 6. The least free energy of all mixtures`)

**Text alternative.** Isotherm with a horizontal line that cuts off two equal shaded areas.

**Caption.** Modern reconstruction. The horizontal line at p_r = 0.6470 cuts off equal areas of 0.0618 above and below.

**Data.** Computed from the reduced equation. Plan number: keeps Fig. 26.15.

## [free-energy-distance.svg](fig/free-energy-distance.svg) (§26.7, `~Equation (26.373) is the *lever rule*`)

**Text alternative.** Above, D(v) is never negative and touches zero twice. Below, its slope crosses zero three times.

**Caption.** Modern reconstruction. The distance of the free energy from the line through the two contacts, at T_r = 0.9. Dotted lines mark the two turning points of the slope.

**Data.** Reduced van der Waals equation. Plan number: B-6.

## [carbon-dioxide.svg](fig/carbon-dioxide.svg) (§26.7, `~*The inference.* At 0° the rule`)

**Text alternative.** Three curves of the model against temperature and the measured points, which cross above the upper curve near 17 °C.

**Caption.** Modern reconstruction. Carbon dioxide with a = 0.00874 and b = 0.0023. From about 17 °C the measured pressure is above the greatest pressure of the calculated loop, so no choice of the line can repair these constants.

**Data.** Plan B, Table B; α = 1/273; measured values of 1875 (air manometer) and values that the thesis cites on p. 121. Plan number: B-8.

# Source images

### §26.1

| File | Anchor | Caption | Source |
|---|---|---|---|
| [andrews-portrait.jpg](img/andrews-portrait.jpg) | ~Andrews was born in Belfast | Thomas Andrews (1813–1885), with a facsimile signature. Frontispiece of his *Scientific Papers* (1889). | [1889 frontispiece, IA direct n7](https://archive.org/download/cu31924012212019/page/n7/mode/1up) |
| [cagniard-1822-p127.jpg](img/cagniard-1822-p127.jpg) | #### 2. Liquids that vanished upward | Cagniard de la Tour, 1822, p. 127: the memoir opens with the question whether the expansion of a heated liquid has a limit. No portrait of the author was found. | [*Annales de chimie et de physique* 21, p. 127](https://archive.org/details/s3id13207890) |
| [andrews-apparatus.jpg](img/andrews-apparatus.jpg) | #### 3. Two tubes and one screw | Plate LXIII of the lecture of 1869: the compound apparatus with its two capillary tubes and screws. Lithograph from a teaching copy. | [1869 first print, Notre Dame PDF p. 17](https://www3.nd.edu/~powers/ame.20231/andrews1869.pdf#page=17) |
| [mendeleev-1861-p11.jpg](img/mendeleev-1861-p11.jpg) | ~**The definition.** On the last page | Mendeleev, Heidelberg, 1861, p. 11: the "absolute boiling temperature". The next article begins at the foot of the page. | [Original *Annalen der Chemie und Pharmacie* 119 p. 11, direct n22](https://archive.org/download/annalenderchemi26liebgoog/page/n22/mode/1up) |
| [andrews-isotherms.jpg](img/andrews-isotherms.jpg) | #### 7. Thirty-one degrees: no surface | Andrews's curves of carbonic acid. The page is printed sideways: pressure, read on the air manometer, runs vertically. | [1889 *Scientific Papers*, p. 308, direct n393](https://archive.org/download/cu31924012212019/page/n393/mode/1up) |

### §26.2

| File | Anchor | Caption | Source |
|---|---|---|---|
| [clausius-weierstrass-album.jpg](img/clausius-weierstrass-album.jpg) | #### 1. A society for nature and medicine | Rudolf Clausius (1822–1888), from a photograph album given to Weierstrass. Taken between 1870 and 1885; the photographer is not known. | [Commons](https://commons.wikimedia.org/wiki/File:Das_Fotoalbum_f%C3%BCr_Weierstra%C3%9F_2_4_(Rudolf_Clausius).jpg) |
| [clausius-1870-p128.jpg](img/clausius-1870-p128.jpg) | <#### 8. The wall | Clausius, 1870, p. 128: the theorem with the pressure term, printed above the start of the proof. | [Original *Annalen* 141 p. 128](https://archive.org/details/sim_annalen-der-physik_1870_141_9) |

### §26.3

| File | Anchor | Caption | Source |
|---|---|---|---|
| [thomson-notes-1862-p322.jpg](img/thomson-notes-1862-p322.jpg) | ~Three cautions belong to these pages | James Thomson's notes of June 1862, printed in 1912: curves of constant pressure with a fold, the unstable part dotted. These are not isotherms. | [*Collected Papers* (1912), p. 322](https://archive.org/details/collectedpapersi00thomrich/page/n431/mode/1up) |
| [thomson-models.jpg](img/thomson-models.jpg) | <#### 1. A block of wood in June 1862 | Thomson's two wooden surfaces, of 1862 and 1869, from the volume of 1912. | [1912 *Collected Papers*, p. 277, direct n386](https://archive.org/download/collectedpapersi00thomrich/page/n386/mode/1up) |
| [thomson-portrait.jpg](img/thomson-portrait.jpg) | #### 2. An engineer who thinks in surfaces | James Thomson (1822–1892), engineer, older brother of William Thomson. | [1912 frontispiece, direct n7](https://archive.org/download/collectedpapersi00thomrich/page/n7/mode/1up) |
| [thomson-reflex-curve.jpg](img/thomson-reflex-curve.jpg) | ~The drawing has pressure along the horizontal axis | Thomson's continuation of an isotherm (reprint of 1912). The rising part is a supposed homogeneous state. | [1912 *Collected Papers*, p. 281, direct n390](https://archive.org/download/collectedpapersi00thomrich/page/n390/mode/1up) |
| [mendeleev-kramskoi-1878.jpg](img/mendeleev-kramskoi-1878.jpg) | #### 10. St Petersburg, November 1870 | Mendeleev painted by Ivan Kramskoi in 1878, eight years after the reply to Andrews. | [Commons](https://commons.wikimedia.org/wiki/File:Kramskoy_Mendeleev_01.jpg) |
| [mendeleev-1870-p622.jpg](img/mendeleev-1870-p622.jpg) | ~Read as a measured finding | Mendeleev's reply, 1870, p. 622. The range measured in sealed tubes and the extrapolation must be kept apart. | [Original *Annalen der Physik* 141 p. 622, n141](https://archive.org/details/sim_annalen-der-physik_1870_141_12/page/n141/mode/1up) |

### §26.4

| File | Anchor | Caption | Source |
|---|---|---|---|
| [waals-young.png](img/waals-young.png) | ~Aptitude did not open the examinations | Van der Waals as a younger man. Wikimedia Commons describes him as around 35 years old and dates the picture about 1882, when he was 44 or 45; the two statements do not agree. The photographer is unknown. | [Commons](https://commons.wikimedia.org/wiki/File:Heike_Kamerlingh_Onnes_-_10_-_Johannes_Diderik_van_der_Waals_(1837-1923),_around_35_years_old.png) |
| [waals-1873-title.jpg](img/waals-1873-title.jpg) | ~The preface does not begin with continuity | Title page of the thesis, with the date and hour of the defense, 14 June 1873. | [ETH Rar 24694, e-rara PDF p. 6](https://www.e-rara.ch/zut/download/pdf/24374531#page=6) |
| [leiden-laboratory-1859.jpg](img/leiden-laboratory-1859.jpg) | ~There are two accounts of where the work began | The laboratory building at the Steenschuur, Leiden. Wikimedia Commons describes the picture as taken shortly after the completion of the building in 1859. | [Commons](https://commons.wikimedia.org/wiki/File:Heike_Kamerlingh_Onnes_-_19_-_The_laboratory_at_the_Steenschuur_in_Leiden,_the_Netherlands,_shortly_after_completion_in_1859_The_physics_department_resided_in_the_right_wing.png) |
| [leiden-academiegebouw.jpg](img/leiden-academiegebouw.jpg) | #### 12. A thesis in Dutch | The Academy building of Leiden University, lithograph of about 1865–1875. | [Rijksmuseum RP-F-F01127-CD](https://id.rijksmuseum.nl/200336854) |
| [waals-1873-equation.jpg](img/waals-1873-equation.jpg) | ~His $v$ is the volume of a fixed quantity | Thesis p. 56: equation (δ) in the notation of the author. | [ETH Rar 24694, e-rara PDF p. 69](https://www.e-rara.ch/zut/download/pdf/24374531#page=69) |

### §26.5

| File | Anchor | Caption | Source |
|---|---|---|---|
| [waals-1873-plate.jpg](img/waals-1873-plate.jpg) | ~One page of the thesis shows what was at stake | The folding plate of the thesis. The figures have different status: some are measured curves, some constructions; Figs. 7 and 8 are taken from Maxwell. | [ETH Rar 24694, e-rara PDF p. 150](https://www.e-rara.ch/zut/download/pdf/24374531#page=150) |
| [waals-1873-p86.jpg](img/waals-1873-p86.jpg) | ~**The volume.** Andrews had estimated | Thesis p. 86: the computed critical temperature 32°.5 stands beside the measured 30°.9. In Dutch. | [ETH Rar 24694, e-rara PDF p. 99](https://www.e-rara.ch/zut/download/pdf/24374531#page=99) |

### §26.6

| File | Anchor | Caption | Source |
|---|---|---|---|
| [horstmann-1899.jpg](img/horstmann-1899.jpg) | #### 2. Horstmann, 1873: one molecular weight | August Horstmann, in a portrait printed in 1899, about 26 years after his paper. | [Commons](https://commons.wikimedia.org/wiki/File:August_Friedrich_Horstmann_01.jpg) |
| [maxwell-1874-p480.jpg](img/maxwell-1874-p480.jpg) | ~The argument follows: | Maxwell's review in *Nature*, 1874, p. 480, on the pressure at the walls and the virial. The publisher's line at the foot is modern. | [Original *Nature* 10 p. 480, IA article p. 4](https://archive.org/details/paper-doi-10_1038_010477a0) |
| [maxwell-to-andrews-1874.jpg](img/maxwell-to-andrews-1874.jpg) | ~State the premises of the hypothetical case | Maxwell's letter to Andrews, printed in 1889; the editors date it November 1874. | [1889 Andrews memoir, p. liv, direct n63](https://archive.org/download/cu31924012212019/page/n63/mode/1up) |
| [andrews-to-thomson-1874.jpg](img/andrews-to-thomson-1874.jpg) | ~On 15 April Andrews had a disagreement | Andrews to James Thomson, 5 February 1874; the postscript mentions the Dutch thesis. | [1912 *Collected Papers*, p. lxxi, direct n76](https://archive.org/download/collectedpapersi00thomrich/page/n76/mode/1up) |
| [andrews-mixture-p468.jpg](img/andrews-mixture-p468.jpg) | ~At 13°.2 the share of carbonic acid | Andrews, p. 468: for a mixture with nitrogen, the pressures at which the liquid appears and reappears. Manometer pressures. | [*Scientific Papers* (1889), p. 468](https://archive.org/details/cu31924012212019/page/n553/mode/1up) |

### §26.7

| File | Anchor | Caption | Source |
|---|---|---|---|
| [maxwell-1875-equal-areas.jpg](img/maxwell-1875-equal-areas.jpg) | #### 2. Maxwell's lecture | Maxwell's figure of 1875: the curve and the horizontal line with lettered points. The statement on equal areas is on the next page. | [Original *Nature* 11 p. 358, IA article p. 2](https://archive.org/details/paper-doi-10_1038_011357a0) |
| [andrews-1875-p385.jpg](img/andrews-1875-p385.jpg) | #### 11. The rule beside the measured pressures | Andrews, p. 385: seven pressures at which carbonic acid liquefies, read on an air manometer. | [*Scientific Papers* (1889), p. 385](https://archive.org/details/cu31924012212019/page/n470/mode/1up) |

### §26.8

| File | Anchor | Caption | Source |
|---|---|---|---|
| [amsterdam-university-c1875.jpg](img/amsterdam-university-c1875.jpg) | #### 1. A teacher becomes a professor | Courtyard of the later university building at the Oudemanhuispoort, Amsterdam, about 1875. The city's Athenaeum became a university in 1877. Photograph by A. T. Rooswinkel. | [Commons](https://commons.wikimedia.org/wiki/File:A_T_Rooswinkel,_Afb_010005001357.jpg) |
| [onnes-1908-apparatus.jpg](img/onnes-1908-apparatus.jpg) | #### 6. Friday 10 July 1908 | The helium apparatus as published in the report of 1908 (Plate I). | [Proceedings XI, PDF p. 209](https://upload.wikimedia.org/wikipedia/commons/e/ec/Proceedings_of_the_section_of_sciences_%28IA_proceedingsofsec111koni%29.pdf#page=209) |
| [onnes-1908-plate3.jpg](img/onnes-1908-plate3.jpg) | ~At first the fall of the helium thermometer | Plate III of the report: the liquefier in section. | [*Proceedings* XI, PDF p. 213](https://upload.wikimedia.org/wikipedia/commons/e/ec/Proceedings_of_the_section_of_sciences_%28IA_proceedingsofsec111koni%29.pdf#page=213) |
| [onnes-1908-p181.jpg](img/onnes-1908-p181.jpg) | ~Professor Kuenen arrived at this moment | The report, p. 181: the surface of the liquid "stood out sharply defined like the edge of a knife". | [*Proceedings* XI, PDF p. 205](https://upload.wikimedia.org/wikipedia/commons/e/ec/Proceedings_of_the_section_of_sciences_%28IA_proceedingsofsec111koni%29.pdf#page=205) |
| [onnes-and-van-der-waals.jpg](img/onnes-and-van-der-waals.jpg) | ~The law did not give the boiling point | Onnes (seated) and van der Waals at the helium apparatus. The Leiden archive dates the photograph 1911; other sources give 1908 or 1909. It does not show the run of 10 July 1908. | [Commons](https://commons.wikimedia.org/wiki/File:Heike_Kamerlingh_Onnes_and_Johannes_Diderik_van_der_Waals.jpg) |
| [waals-about-1900.jpg](img/waals-about-1900.jpg) | #### 9. The attraction of helium | Van der Waals in a portrait that the archive dates to about 1900. | [Commons](https://commons.wikimedia.org/wiki/File:Portret_van_de_Nederlandse_fysicus_Prof_van_der_Waals,_SFA022800173.jpg) |
