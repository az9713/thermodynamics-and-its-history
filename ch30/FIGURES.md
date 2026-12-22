# Chapter 30 figures

The [source manifest](img/MANIFEST.md) records source, maker and rights of each historical image; [add_figures.py](../code/ch30/add_figures.py) holds their captions and places. Six drawn figures are added. All figures are numbered in reading order.

The [plotting program](../code/ch30/figures.py) takes the data from the section scripts and checks each take. The timeline of earlier chapters is not drawn: the plan does not list one.

## [transport-cell.svg](fig/transport-cell.svg) (§30.1, "#### 2. What Hittorf's experiment measures")

**Text alternative.** A vessel in three parts with silver electrodes. Silver ions cross each boundary toward the cathode and nitrate ions toward the anode. The salt falls at the cathode, is unchanged in the middle and rises at the anode.

**Caption.** Modern reconstruction. Transport of ions in silver nitrate between silver electrodes, for one mole of charge. The shares 0.474 for silver and 0.526 for nitrate are this book’s mean of five values that Hittorf measured in 1853 on dilute solutions, subtracted from 1 for nitrate. No uncertainty is printed.

**Data.** `ep301_active.py`, list `five` (Hittorf's five dilute values).

## [two-columns.svg](fig/two-columns.svg) (§30.3, '#### 3. How close the columns come')

**Text alternative.** Scatter plot of i from freezing points against i from conductivity for 86 substances, with the line on which the two values are equal. Most points lie near the line; phosphoric acid and hydrofluosilicic acid lie far above it.

**Caption.** Modern reconstruction. The two columns of 1887 for the 86 substances that have both values, out of 90 listed. On the line the two methods agree. No uncertainties are printed.

**Data.** `ep303_table.py`, list `both` (86 rows).

## [dilution-law.svg](fig/dilution-law.svg) (§30.5, '#### 3. One split fraction for each concentration')

**Text alternative.** Three curves of the split fraction against concentration on a logarithmic scale, with measured points on each. The fraction rises on dilution, and the curve with the larger constant lies higher.

**Caption.** Modern reconstruction. The dilution law for three acids, each with the mean of Ostwald’s printed constants of 1888, converted to mol/L. Points are the fractions that Ostwald prints. The lines are not an independent test: each constant comes from the same readings.

**Data.** `ep305_dilution.py`, table `T` (Ostwald's rows and printed C; K = mean C / 10⁴ mol/L, v in liters).

## [two-ions.svg](fig/two-ions.svg) (§30.6, '#### 4. Two ions, one speed')

**Text alternative.** Arrows for the speeds of hydrogen and chloride ions. Alone, under the same force, hydrogen is five times as fast. Together, without current, both move at one speed between the two.

**Caption.** Modern reconstruction for hydrochloric acid, with the mobilities 315 and 63 of 1888 in the unit of that paper. The arrows are to scale. The electric field that the difference of speeds builds up gives both ions the speed 2·315·63/(315 + 63) = 105.

**Data.** `ep306_diffusion.py`, `U['H']` = 315 and `V['Cl']` = 63.

## [cell-voltages.svg](fig/cell-voltages.svg) (§30.7, '#### 4. Adding the three voltages')

**Text alternative.** Scheme of a cell with two equal electrodes and two solutions, marked with three voltages, and bars of the electrode part, the junction and their sum for a silver cell and a calomel cell.

**Caption.** Modern reconstruction. Computed voltages at 18 °C: a silver cell with silver nitrate 0.1 and 0.01 mol/L and a nitrate transport number 0.527, and a calomel cell with hydrochloric acid in the ratio 10 to 1 and the mobilities of 1889. The two electrode voltages are shown only as their sum, which does not contain the unknown solution tension. The junction has the sign of the electrode part in both cells and adds 3.1 and 38.6 mV to it.

**Data.** `ep307_cell.py`, `el`, `jn`, `el_c`, `jn_c`.

## [rate-temperature.svg](fig/rate-temperature.svg) (§30.8, '#### How much the fits test')

**Text alternative.** Three graphs against 1000 over T. Hood's nineteen rate values lie near a straight line. A second set, sodium chloroacetate, lies near a straight line too, but its distances from the line are positive at both ends and negative in the middle.

**Caption.** Modern reconstruction. Above: Hood’s 19 values of 1885, the formula of 1889 with A = 7695 K, and Hood’s own rule of a factor 1.093 per degree. Middle and below: the sodium chloroacetate set from the paper of 1889 with its least-squares straight line, and the distance of each point from the line. The points lie above the line at both ends and below it between them. The observers print no uncertainties.

**Data.** `ep308_rate.py`, `HT`, `HR` and set 6 of `S`.
