# Chapter 38 figures

The [source manifest](img/MANIFEST.md) records source, maker and rights of each historical image. In the list of [add_figures.py](../code/ch38/add_figures.py), all 33 have a place; their captions are the manifest's text. 10 drawn figures are added. Each drawing is a modern reconstruction and carries that mark.

The [plotting program](../code/ch38/figures.py) takes the data from the section scripts. Each output was rendered at 390 px width and looked at.

| File in fig/ | Section, place | Caption | Text alternative | Data |
|---|---|---|---|---|
| [heat-of-diamond.svg](fig/heat-of-diamond.svg) | 38.1, `#### 4. Diamonds at red and white heat` (before) | Modern reconstruction from Weber’s nine groups. Above, the heat per gram of diamond; below, the specific heat as difference quotients, with the last one at the printed and at the right midpoint. The line is the formula of 1872. | Two panels against temperature. Above, the heat per gram of diamond counted from 0 degrees rises ever more steeply through nine measured points. Below, nine difference quotients rise from 0.064 to 0.303; the last is marked twice, at the printed temperature 247 and at 257 degrees. A thin line for the formula of 1872 runs from 0 to 200 degrees. | `ep381_diamond.py`: t, H, pts_t, pts_H, LAB, GAM, quad; midpoint 257.0 checked |
| [free-constant.svg](fig/free-constant.svg) | 38.2, `### Consequence` (before) | Modern reconstruction for sulfur, per gram, with B in calories per gram and degree. Both laws allow all three curves of the greatest work $A$; the hypothesis selects the one with $B=0$, which starts level. | Against temperature from 0 to 500 K, one rising curve for the heat given out and three curves for the greatest work. All four start at 1.57 calories. Only the work curve with B equal to zero starts level. The three work curves cross zero at 293, 369.5 and 466 K. | `ep382_constant.py`: U0s, b1, the three B of its loop; zeros checked |
| [diamond-band.svg](fig/diamond-band.svg) | 38.4, `#### 7. The diamond` (before) | Modern reconstruction. Bands of allowed energy differ from Weber’s twelve values by 0.115 calories (root mean square), the best single sharp frequency by 0.123; that one has θ = 1293 K, not the value plotted here. The rise of the dashed curve in the cold belongs to the formula with bands (see the text); none of the twelve values lies there. | Atomic heat against temperature from 20 to 1300 K. The curves for one frequency and for bands of finite width run together above 300 K. Below 150 K the curve with bands turns upward, to 5.15 calories at 23 K, while the curve for one frequency falls to zero. | `ep384_oscillator.py`: one, band, qb, ab, D; rms 0.115 and 0.123 as checked there |
| [diamond-curve.svg](fig/diamond-curve.svg) | 38.4, `#### 8. What the paper itself doubts` (before) | Modern reconstruction. The formula with one frequency beside the twelve values from Weber’s measurements, and the one value moved to its right temperature. | Atomic heat of diamond against temperature from 0 to 1300 K. One curve rises from zero toward the line at 5.94. Twelve points lie near it, the coldest above it. A diamond mark at 530 K shows the corrected value of one point. | `ep384_oscillator.py`: one, thP, D; Weber's sum H from `ep381_diamond.py`; the recomputed 46.54 typed |
| [ammonia-yield.svg](fig/ammonia-yield.svg) | 38.5, `### Consequence` (before) | Modern reconstruction of the printed formulas and values. The curves are computed; the round points are measured; the open diamond is the value that was chosen in 1905. | Ammonia at equilibrium at one atmosphere against temperature from 600 to 1050 degrees, on a logarithmic scale. Haber’s formula runs through the measured points. Jost’s fit lies below it. At 1000 degrees the formula with the theorem lies 7 times below the measured point and 4.6 times below Jost. A single mark for the value chosen in 1905 lies above all. | `ep385_ammonia.py`: x_line, jost, haber, y_exact, T_C, the printed volume percents of its loop; 1905 value 0.012 at 1020 °C as in the script; 1020 °C and 0.012 typed |
| [two-spheres.svg](fig/two-spheres.svg) | 38.7, `#### 3. The energy of the swing at the melting point` (before) | Modern reconstruction, a schematic of Lindemann’s picture: at the melting point each sphere swings far enough to close half of the gap. The gap is drawn large. | Two neighbor spheres with a gap between them, drawn at rest and, dotted, after each has swung inward by half the gap, so that they touch. | schematic of Lindemann's picture; no data, gap 0.3 r chosen |
| [twenty-six.svg](fig/twenty-six.svg) | 38.7, `#### 8. Einstein: a spring to each of 26 neighbors` (after the heading) | Modern reconstruction. The 26 neighbors of one atom in a simple cubic block, and the sphere of radius $d$ on which the computation of Einstein places all of them. Einstein’s $d$ is 1.24 times the spacing of the block, so the sphere passes outside the six neighbors at the faces. | A block of three by three by three points. Around the middle atom are 6 face neighbors, 12 edge neighbors and 8 corner neighbors, with a dashed sphere that passes outside the six face neighbors and inside the edge and corner neighbors. | `ep387_frequency.py`: nb (6, 12, 8 checked); d/spacing = (6/π)^(1/3) |
| [silver-wavelengths.svg](fig/silver-wavelengths.svg) | 38.7, `#### 12. The note of 30 January 1911` (before) | Modern reconstruction. The wavelength for silver depends on the length chosen in the model of springs; the last mark comes from the measured heats. | A wavelength axis with four marks for silver, at 58.6, 72.7, 84.4 and 90.0 micrometers. The first three come from spring models, the last from the measured heats. | `ep387_frequency.py`: base, factor, ratio_real, lam, lam_h; four values checked |
| [copper-two-terms.svg](fig/copper-two-terms.svg) | 38.8, `#### 6. Diamond, and frequencies read from light` (before) | Modern reconstruction. Measured values of copper, two of them at 87 K, beside the computed curves with one term and with two terms. | Atomic heat of copper from 20 to 92 K on a logarithmic scale. At 23.5 K the measured value is about 1.4 times the curve with two terms and about 10 times the curve with one term. | `ep388_hydrogen.py`: one, two, cu (six measured values) |
| [slow-share.svg](fig/slow-share.svg) | 38.9, `#### 5. Heat conduction, which neither theory explains` (before) | Modern reconstruction. A share of slow vibrations changes the fall in the cold. The density shown is the example of this book, not a computation for a real solid. | Heat against temperature, both on logarithmic scales. The curves for one frequency and for two frequencies drop ever more steeply in the cold. The curve for a spread of frequencies becomes a straight line that falls as the third power of the temperature. | `ep389_theorem.py`: g, heat, K; the T^3 end checked against 3 K_2 |

## Drawings of the plan and of the closing comments

- 38.3 asks for none. 38.6 lists only page images.
- `silver-wavelengths.svg` shows four numbers on one axis. The closing comment of 38.7 asks for it. Delete it if such a drawing is not wanted.
- 38.9: `slow-share.svg` uses the density 3x^2 of the exercise.

## Checked after the sections were final

Anchors, the ammonia drawing, the 38.9 drawing and the tags of 38.3, 38.5 and 38.9 were checked on the assembled page. Captions of the Bunsen plate, the diamond plate, Eucken's vessel and Nernst p. 435 differ from the manifest (US spelling, curly quotation marks): see `CAPTIONS` in `code/ch38/add_figures.py`.

## Open

- The photochroms, the Göttingen postcard of 1904 and Zurich 1893 are accepted (team lead).
- `diamond-meyers-plate-c1885.jpg` shows an encyclopedia plate, not Weber's stones; it stands at 38.1, part 2.
- `nernst-1911-p398.jpg` is a print of 1911 in 38.6, which uses values of 1910; its caption gives the year.
- The Einstein desk photograph and the Berlin university photochrom were removed from img/.

## For the end matter: letters that change their meaning

From the closing comments and the frame.

| Letter | Meanings (section) |
|---|---|
| $C$ | atomic heat; chemical constant $C_i$ (38.3); heat capacity $C_i=1.5\,n_i$ in (38.75) (38.2); pure number in (38.369) and Madelung's fitted factor (38.7) |
| $K$ | mass-action constant (38.3, 38.5); heat capacity of the calorimeter (38.6, part 4); Nernst's compressibility in 1911 |
| $E$ | internal energy; energy of one oscillator (Einstein, 38.4); cell voltage (38.3); electrical energy of a run (38.8, part 3) |
| $p$ | pressure (38.3, 38.8 part 8); local power $d\ln C/d\ln T$ (38.8 part 5); $p=P/K$ (38.6 part 4) |
| $R$ | gas constant; $R=p\tau$ (38.6 part 4) |
| $\theta$ | $h\nu/k$; temperature of the calorimeter from the start of heating (38.6 part 4) |
| $\beta$ | $h/k$; a coefficient of a heat in the memoir of 1905 ($\beta_1$) |
| $a$ | coefficient in $U$ (38.2); a number of the vapor curve and $\sum\nu\alpha_0$ (38.3); band width $\alpha/k$ (38.4); leak constant (38.6); spring constant (38.7); amplitude (38.8) |
| $\alpha$ | limit of $dA/dT$ (38.2); part of a molar heat (38.3); width of a band (38.4); expansion coefficient (38.8) |
| $x$ | dissociated fraction or partial pressure (38.3); $T/\theta$ (38.4); partial pressure of ammonia (38.5); displacement (38.7) |
| $y$ | fraction of ammonia (38.5); $\theta/2T$ (38.7) |
| $\kappa$ | compressibility; the number $3\sqrt3/16$ (38.5) |
| $\lambda$ | wavelength; heat of evaporation (38.3) |
| $\mu$ | $1/kT$ (38.4); chemical potential (38.5) |
| $h$, $q$ | Planck's $h$ against Weber's constants $q$, $h$ (38.1); $q$ is also a heat of reaction (38.2) and the heat lost by the lead wires (38.6) |
| $m$ | midpoint of an interval (38.1); degree of a potential (38.4); mass of an atom (38.7, 38.8) |
| $n$ | gram-atoms (38.6, 38.8); amount in molecules (38.5); a count (38.4) |
| $G$, $W$, $Q$ | mass, heat and water equivalent in 38.1; $G$ free energy (38.5); $W$ heat that stays (38.6), work in Chapter 29; $Q$ heat of reaction (38.3), quadratic energy (38.4) |
| $t$ | degrees centigrade |
| $A$ | greatest work; amplitude (38.7, 38.9); constant of Nernst's approximation for $C_p-C_v$ (38.8); Weber's constant (38.1) |
| $B$ | free constant in $BT$ (38.2, 38.6); Weber's constant (38.1) |
| $N$ | atoms in a gram-atom; displacement of the thermometer thread (38.1) |
| $\nu$ | frequency; numbers of a reaction $\nu_i$ (38.2, 38.3, 38.5) |
| $\tau$ | time of heating (38.6); critical temperature (38.3); $T/(\beta\nu_0)$, and in a quoted formula a specific heat (38.9); $\Delta\tau$ temperature rise of the water calorimeter (38.1) |
| $\xi$ | concentration of a vapor (38.3); extent of reaction (38.5); intermediate temperature (38.2); change of a distance (38.9) |
| $d$ | width of an interval (38.1); distance of neighbors (38.7, 38.9) |
| $r$ | relative error (38.1); distance of centers (38.7) |
| $k$ | Boltzmann's constant; leak constant (38.6); heat conductivity (38.9) |
| $P$, $V$ | total pressure (38.5) and electrical power (38.6); volume of a gram-atom and voltage (38.6) |

## Build state

Assembled with the end matter. 9 sections, 128 equations, 252 notes, 9 solutions, 43 figures. `chapter_checks.py`, `check_links.py` (source addresses not requested), `tag_check.py`, `render_check.py`, `solutions.py` and the nine section scripts pass. At 390 px one display formula, (38.247), scrolls by 2 px.
