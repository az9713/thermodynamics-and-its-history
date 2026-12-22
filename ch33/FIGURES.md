# Chapter 33 figures

The [plotting program](../code/ch33/figures.py) takes the data from the section scripts and checks each take; [add_figures.py](../code/ch33/add_figures.py) holds captions and places. Each output was rendered at 390 px width and looked at. No figure uses a source of October 1900 or later, and no curve of a later law is drawn.

## Figures of the plan

| Plan | State |
|---|---|
| 33.1 two cavities with a filter | drawn |
| 33.2 fourth power and Dulong–Petit, 300 to 1500 | drawn |
| 33.3 cylinder with two pistons | drawn |
| 33.4 ray and receding mirror; one curve at three temperatures | drawn, two figures |
| 33.5 the two maxima | drawn |
| 33.6 c against the wavelength, February 1899 | OPEN: §33.6 and its script not yet written |
| 33.7 wave and resonator in the sphere | drawn |
| 33.8 S(U) and its slope | drawn |
| 33.9 | the plan names none |

## [two-cavities.svg](fig/two-cavities.svg) (§33.1, '#### 4. A modern proof')

**Text alternative.** Two closed cavities of different walls and shapes at one temperature, joined by a small window with a filter. An arrow for the intensity of each runs into the window.

**Caption.** Modern reconstruction, a schematic of (33.13). The filter passes one frequency, one cone of directions and one polarization, and reflects the rest.

**Data.** None: a schematic of (33.13) from the text of §33.1.

**Spectrum.** No spectrum.

## [two-cooling-laws.svg](fig/two-cooling-laws.svg) (§33.2, '#### 3. Why the table could not decide')

**Text alternative.** Emission against absolute temperature from 300 to 1500, on a logarithmic scale. The curves of the fourth power and of Dulong and Petit lie close together from 353 to 513 and part above; at 1500 they stand at 262 and 5680 times the value at 373.

**Caption.** Modern reconstruction. Total emission of one surface by the fourth power (solid) and by Dulong and Petit’s $a^t$ with a = 1·0077 (dashed), both set to 1 at 373 degrees absolute. These are the two laws, not measurements. The hatched band is the range of Stefan’s first table.

**Data.** `ep332_stefan.py`: `a` (1.0077), `Tstar` (the crossing of slopes). Normalization at 373 and axis range 300 to 1500 are those of the closing comment of §33.2.

**Spectrum.** Total emission, not a spectrum.

## [cylinder-pistons.svg](fig/cylinder-pistons.svg) (§33.3, '#### 4. The second paper: the fourth power')

**Text alternative.** A cylinder between a base B and a face G, drawn twice. First the piston S moves from B to the distance a. Then a second piston T shuts B off, and S moves on by x.

**Caption.** Modern reconstruction of the cylinder of 1884, a schematic of (33.129). S is pushed by the pressure of the radiation behind it.

**Data.** None: a schematic of (33.129) from the text of §33.3.

**Spectrum.** No spectrum.

## [receding-mirror.svg](fig/receding-mirror.svg) (§33.4, '#### 4. The modern proof: one reflection')

**Text alternative.** A ray strikes a mirror at the angle theta to the normal and leaves at the angle theta prime, while the mirror recedes with the speed v.

**Caption.** Modern reconstruction, the geometry of (33.189). The ray from a receding mirror has a lower frequency. The angles are not to scale.

**Data.** None: the geometry of (33.189). The angles are chosen for the drawing.

**Spectrum.** No spectrum.

## [scaled-curve.svg](fig/scaled-curve.svg) (§33.4, '#### 10. The temperature, and the law')

**Text alternative.** One curve of arbitrary shape, scaled to the temperatures T0, 1.2 T0 and 1.4 T0. The peaks move to shorter wavelengths and rise, along one dash-dot line.

**Caption.** Modern reconstruction of (33.201), per unit wavelength. The shape is arbitrary and is not a law of radiation: the theorem fixes only how one curve follows from another. Wavelength times T is constant at the peak, and the height goes as the fifth power of T.

**Data.** None: an arbitrary shape (log-normal), scaled by (33.201).

**Spectrum.** Per unit wavelength.

## [two-maxima.svg](fig/two-maxima.svg) (§33.5, '#### 6. Two maxima, the total, and the shape')

**Text alternative.** Two curves of the same radiation against wavelength at 1500 degrees absolute. The density per wavelength peaks at 1.93 micrometers, the density per frequency at 3.21.

**Caption.** Modern reconstruction of (33.241) at 1500 degrees absolute with 14455 micrometer degrees, Paschen’s value of April 1899. Above, per unit wavelength; below, per unit frequency. Each curve is shown as a share of its own peak.

**Data.** `ep335_distribution.py`: `c2` (14455), `T` (1500), `lw`; checked 1.93 and 3.21 μ.

**Spectrum.** Upper panel per unit wavelength, lower panel per unit frequency; both against wavelength.

## [reversed-wave.svg](fig/reversed-wave.svg) (§33.7, '#### 6. The oversight, 3 March 1898')

**Text alternative.** A resonator at the center of a mirror sphere, drawn twice. Forward, a wave leaves it and its moment dies down. Reversed, a wave closes in on it and its moment grows.

**Caption.** Modern reconstruction, a schematic of (33.369). The moment of the reversed motion is that of the forward motion read backward in time. Rings and traces are not computed fields.

**Data.** None: a schematic of (33.369). The damped trace is illustrative.

**Spectrum.** No spectrum.

## [entropy-slope.svg](fig/entropy-slope.svg) (§33.8, '#### 7. The equilibrium, and Wien's law')

**Text alternative.** Above, the entropy of one resonator against its energy, with a top at the energy b nu. Below, the slope of that curve, which falls through zero there.

**Caption.** Modern reconstruction of (33.430) and its slope, in units of b and a. The slope is the inverse temperature; it vanishes at U = bν, the limit of infinite temperature.

**Data.** `ep338_resonator.py`: `Se`, `dS`, `a`, `b`, `nu`; plotted in units of b/a, bν and 1/aν.

**Spectrum.** No spectrum.
