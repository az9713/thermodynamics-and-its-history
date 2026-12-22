# Chapter 34 figures

10 drawn figures are made. The figure of §34.1 follows the final text of the section.

The [plotting program](../code/ch34/figures.py) takes the data from the section scripts and checks each take; [add_figures.py](../code/ch34/add_figures.py) holds captions and places. Each output was rendered at 390 px width and looked at. Each figure carries the words "modern reconstruction" in the drawing.

## Figures of the plan

| Plan | State |
|---|---|
| 34.1 whole triples in one octant, shell, unit cubes | drawn with two whole numbers |
| 34.2 isochromate at 12.3 μ | drawn |
| 34.3 line, parabola and sum | drawn |
| 34.4 five formulas at 51.2 μ | drawn |
| 34.5 the 15 complexions; the staircase | drawn, two figures |
| 34.6 S(U) for three frequencies; rings of equal area | drawn, two figures |
| 34.7 two lines for h and k | drawn |
| 34.8 the chain from k to e | drawn |

## [mode-points.svg](fig/mode-points.svg) (§34.1, '#### 5. June: the count of modes')

**Text alternative.** A square grid of whole-number points. A unit square is attached to each point within the distance R of the origin. Three quarter circles have the radii R minus root 3, R and R plus h; the points between the last two form the shell.

**Caption.** Modern reconstruction of the count in (34.2), drawn with two of the three whole numbers; in space the quarter circles are eighths of spheres and the squares are cubes. The squares stay inside the radius R and cover the smaller radius (dashed). The points between R and R + h are the shell.

**Data.** Computed in `figures.py` (R = 8, h = 2). `ep341_modes.py` counts in three dimensions and gives no points to plot.

**Spectrum.** No spectrum.

## [isochromate-12um.svg](fig/isochromate-12um.svg) (§34.2, '#### 8. What an isochromate can show')

**Text alternative.** Intensity at 12.3 micrometers against absolute temperature. The observed points rise from 0.040 at 287 degrees to 1.96 at 1650. Wien's values rise only to 1.23, and a horizontal line marks the limit 2.5 that Wien's formula cannot pass.

**Caption.** Modern reconstruction. Lummer and Pringsheim, 1900, Table III at 12.3 μm: observed values (circles) and the printed Wien column (squares). The dashed curve is Wien's formula with c = 14700, scaled to the printed value at 287 degrees. The limit, 64.3 times that value, is computed in this book.

**Data.** `ep342_longwaves.py`: `TS`, `TAB`, `cst`.

**Spectrum.** Not a spectrum: one wavelength against temperature (an isochromate); the intensity is per wavelength.

## [reciprocal-curvature.svg](fig/reciprocal-curvature.svg) (§34.3, '#### 3. Wien’s limit, and the choice')

**Text alternative.** Against the energy U of one resonator: a straight line, a parabola and their sum. Line and parabola cross at U equal to beta. The sum lies close to the line at small U; the parabola is the larger part at large U.

**Caption.** Modern reconstruction. The quantity −1/S″ as Planck's choice of 19 October gives it: the line βU/κ (Wien's limit) plus the parabola U²/κ (long waves). The two parts are equal at U = β.

**Data.** `ep343_formula.py`: `S`, `d2`, `kap`, `beta`.

**Spectrum.** No spectrum.

## [five-formulas-51um.svg](fig/five-formulas-51um.svg) (§34.4, '#### 7. The comparison')

**Text alternative.** Two panels against temperature at 51.2 micrometers. Above, five formulas and seven readings: the curves of Wien and Thiesen bend away from the readings, the other three lie close to them. Below, formula minus reading for Rayleigh, Lummer and Jahnke, and Planck, all between minus 5 and plus 6.

**Caption.** Modern reconstruction. Rubens and Kurlbaum, rock salt: the readings (circles) and the five formulas as this book recomputes them, on a scale with 132 at 1273 degrees. Below, the three closest formulas minus the readings. Wien's curve differs by up to 88 and Thiesen's by up to 21, outside the lower panel.

**Data.** `ep344_five.py`: `col`, `SALT`, `TT`, `OBS_S`.

**Spectrum.** Not a spectrum: one wavelength (51.2 μm) against temperature; the formulas are per wavelength.

## [fifteen-complexions.svg](fig/fifteen-complexions.svg) (§34.5, '#### 3. The complexions')

**Text alternative.** Fifteen rows of four dots and two bars, in four groups: figures 4 0 0 (3 cases), 3 1 0 (6), 2 2 0 (3) and 2 1 1 (3).

**Caption.** Modern reconstruction. All 15 complexions of 4 elements on 3 resonators. A dot is an element; a bar parts one resonator from the next.

**Data.** `ep345_count.py`: `words`, `rows`.

**Spectrum.** No spectrum.

## [staircase.svg](fig/staircase.svg) (§34.5, '#### 8. How many elements one resonator has')

**Text alternative.** Probability that one resonator has n elements, for n from 0 to 40. A falling staircase for many resonators and dots for 10 resonators with 100 elements follow each other closely.

**Caption.** Modern reconstruction, this book's step. The probability Pr(n) with 10 elements a resonator on average: the exact values (34.254) for N = 10, P = 100 (dots) and the limit (34.255) (staircase).

**Data.** `ep345_count.py`: `p`.

**Spectrum.** No spectrum.

## [entropy-scaling.svg](fig/entropy-scaling.svg) (§34.6, '#### 4. The displacement law for a resonator')

**Text alternative.** Above, the entropy of one resonator against its energy for three frequencies: three separate rising curves. Below, the same entropy against energy divided by frequency: points of all three frequencies lie on one curve.

**Caption.** Modern reconstruction. The entropy (34.301) of one resonator, at the frequencies ν₀, 2ν₀ and 3ν₀, against U (above) and against U/ν (below).

**Data.** `ep346_element.py`: `g`.

**Spectrum.** No spectrum.

## [rings-1906.svg](fig/rings-1906.svg) (§34.6, before '### Consequence')

**Text alternative.** Four concentric circles around the origin in the plane of the moment and the impulse, bounding rings of equal area. The boundaries are labeled U equal to 1, 2, 3 and 4 times h nu.

**Caption.** Modern reconstruction of the construction of § 150 of the book of 1906, not of 1900 or 1901. The curves U = nhν in the plane of the moment f and the impulse p, with the axes scaled so that the ellipses are circles. Each ring has the area h.

**Data.** `ep346_element.py`: `area`, `U`, `nu` (area of the ellipse is U/ν).

**Spectrum.** No spectrum.

## [h-k-two-lines.svg](fig/h-k-two-lines.svg) (§34.7, '#### 8. How well?')

**Text alternative.** On logarithmic scales for h and k, a line of slope three quarters and a line of slope one cross at a small angle, at h = 6.5485 and k = 1.3458. A second point, the present values, lies above both lines.

**Caption.** Modern reconstruction. The emission fixes k⁴/h³ (solid line) and the maximum fixes h/k (dashed line). The scales give equal lengths to equal ratios, so the lines cross at 8.1 degrees and a small shift of one line moves the crossing far. The diamond marks the present values.

**Data.** `ep347_constants.py`: `hk(7.31e5, .294)`, `hm`, `km`.

**Spectrum.** No spectrum.

## [chain-k-to-e.svg](fig/chain-k-to-e.svg) (§34.8, '#### 5. The arithmetic')

**Text alternative.** A chain of boxes. From k, divided by the gas constant R, comes the mass ratio omega. From omega come the molecules in a gram-molecule, the mass of a hydrogen atom, the molecules in a cubic centimeter and the elementary charge. A separate branch from k gives alpha. Each arrow names its outside input.

**Caption.** Modern reconstruction. From the k of radiation to the constants of atoms, with the input that each step takes from outside radiation. The print does not give the charge of a gram-ion; 9654 is supplied in this book.

**Data.** `ep348_atoms.py`: `k`, `R`, `w`, `n0`, `al`, `e`.

**Spectrum.** No spectrum.

## Open

- The 34.1 figure shows the count with two whole numbers, not the solid octant of the plan: a solid drawing of the points cannot be read at 390 px.

## Images not placed

The three plans of the Berlin university physics institute (Guttstadt 1886: `guttstadt-1886-p137-institute-site-plan.jpg`, `guttstadt-1886-p146-institute-floor-plans.jpg`, `guttstadt-1886-p148-institute-section.jpg`) are not in the chapter. No section names that institute or work done in it. The files and their manifest rows stay.
