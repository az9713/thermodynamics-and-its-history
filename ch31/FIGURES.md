# Chapter 31 figures

The [source manifest](img/MANIFEST.md) records source, maker and rights of each historical image (31 images); [add_figures.py](../code/ch31/add_figures.py) holds their captions and places. Seven drawn figures are added. All figures are numbered in reading order.

The [plotting program](../code/ch31/figures.py) takes the data from the section scripts and checks each take.

The plan asks for the time of return in 31.7. It is drawn for the urn model (balls and steps), where each value is exact. For molecules the section gives one estimate, at n = 10^18, and a fixed number of digits per molecule; a line through that would show one number.

## [dice-curve.svg](fig/dice-curve.svg) (§31.3, '#### 5. The dice')

**Text alternative.** Above, the mean ordinate falls from 1 on both sides of the starting point, near a dashed line of slope one third. Below, three bars: the ordinate rises with probability 1/9, stays with 11/18 and falls with 5/18.

**Caption.** Modern reconstruction. Above: the mean of y, computed exactly for n = 30, after and before a place where the window of 180 throws holds 60 ones. It falls in both directions. Below: what one step of one throw does. These are probabilities for independent throws of a die, not for a gas.

**Data.** `ep313_letters.py`: `dist_after(30, v)` for v = 0 to 10; `down`, `up` (one throw).

## [reversed-gas.svg](fig/reversed-gas.svg) (§31.4, '#### 8. The reversed gas')

**Text alternative.** H against time. It falls until the velocities are reversed, climbs back to its starting value and falls again. A run with slightly turned velocities stays low.

**Caption.** Modern reconstruction, this book’s computation with 400 disks in a square, not Boltzmann’s spheres. H is taken over rings in the velocity plane. All velocities are reversed at t = 0.2. The values return to the start at t = 0.4 and then fall again. When each reversed velocity is also turned by a random angle of about 0.01 rad, the value at t = 0.4 stays low.

**Data.** `ep314_htheorem.py`: `forward`, `backward`, `H_disturbed`, `H_maxwell`, `T1`; checked against the table of the section.

## [carnot-work.svg](fig/carnot-work.svg) (§31.5, '#### 4. Berlin, December 1895: a quantity that is no quantity')

**Text alternative.** Pressure against volume for a Carnot cycle of one mole of gas. Two isotherms and two adiabats enclose a narrow hatched area of 576.3 J.

**Caption.** Modern reconstruction. A Carnot cycle of one mole of a monatomic ideal gas between 373.15 K and 273.15 K, with an isothermal volume ratio of 2. The hatched area is the integral of p dV around the cycle, 576.3 J. It is not zero.

**Data.** `ep315_energetics.py`: `R`, `T1`, `T2`, `r`, `W`, `carnot`, `adiabat_end`.

## [region-images.svg](fig/region-images.svg) (§31.6, '#### 3. Theorem I')

**Text alternative.** Eleven rows show an interval of length 0.1 and its ten images on a circle of length 1. The fifth image is the first that overlaps the starting interval.

**Caption.** Modern reconstruction. A motion that keeps length: each step moves a point by 0.618… around a circle of length 1. Eleven pieces of length 0.1 cannot all be separate, so two of them must overlap. Here the fifth image already meets the starting interval.

**Data.** `ep316_recurrence.py`: `alpha`, `m_overlap(0.1)`, `first_returns(0.1)`.

## [closed-balls.svg](fig/closed-balls.svg) (§31.6, '#### 4. The step that needs closed sets')

**Text alternative.** Above, open intervals from 0 to 1/j with no common point. Below, three stages of closed intervals, each magnified, each chosen inside the overlap of the one before with its image.

**Caption.** Modern reconstruction. Above: nested open intervals need not have a common point. Below: the repair on the circle of the text. Each closed interval K is the middle half of the overlap W found for the one before. Each row is magnified to the width of its own K.

**Data.** `ep316_recurrence.py`: `alpha`, `Ns`, final `lo`, `hi`. The script keeps only these; `figures.py` repeats its rule and checks that it reproduces them.

## [urn-peak.svg](fig/urn-peak.svg) (§31.7, before the paragraph 'Here a difficulty that Zermelo had raised')

**Text alternative.** Above, the mean number of balls before and after a visit to 75 falls toward 50 on both sides, inside a band. Below, the chance that a visit to a height is a top rises with the height and is 9/16 at 75.

**Caption.** Modern reconstruction. The steady urn model with 100 balls, not a gas. Above: mean and range from 10% to 90% at each step before and after a visit to k = 75, computed exactly. The two sides are mirror images. Below: the chance that a visit to height k is a top, a bottom or a point on a slope.

**Data.** `ep317_returntime.py`: `chain(100)`; the laws at m steps are its powers.

## [urn-returns.svg](fig/urn-returns.svg) (§31.7, before '#### 9. Boltzmann's own finite model, 1898')

**Text alternative.** Mean return time against number of balls on a logarithmic scale. The state with all balls in one urn climbs along a straight line to 1.27·10³⁰ steps; the even split stays below 13 steps.

**Caption.** Modern reconstruction. The urn model, not a gas: the mean number of steps until a state returns, 1/πₖ, where πₖ is the steady chance of the state, for the state with all balls in one urn and for the even split, computed for N from 4 to 100.

**Data.** `ep317_returntime.py`: `chain(N)`, `hitting`.
