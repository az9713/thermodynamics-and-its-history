# Chapter 27 figures

10 drawn figures and 30 source images. The [source manifest](img/MANIFEST.md) records source, maker, date and rights of each image and holds its caption.

The [plotting program](../code/ch27/figures.py) takes functions and values from the section scripts or from the section text, and checks each take; [add_figures.py](../code/ch27/add_figures.py) holds the places, and the captions and text alternatives of the drawings. Each drawing was rendered at 390 px width in Chrome and looked at. Each carries the words "modern reconstruction" in the drawing.

## Drawings of the plan

| Plan | State |
|---|---|
| 1. One cell in (p,V) and (T,S) | drawn |
| 2. Section of the surface, plane, envelope, weight 1/8 | drawn |
| 3. Available energy and capacity for entropy | not drawn: Gibbs's own Fig. 3 (p. 402) is placed there |
| 4. Tilted model with a grazing ray | drawn |
| 5. Two criteria, two branches | drawn |
| 6. U(S) with tangent, and F(T) | drawn |
| 7. Water: three lines and one point | drawn |
| 8. g(x) with common tangent, and w against x | drawn |
| 9. Two vessels with two walls | drawn |
| 10. Entropy of mixing of two gases | drawn |
| 11. Favre's six cells | drawn |
| 12. U-tube with hydrogen | not drawn: Gibbs's page 510 is placed, and the text describes the tube |

## [cell-two-diagrams.svg](fig/cell-two-diagrams.svg) (§27.1, '~In the entropy–temperature diagram the cycle')

**Text alternative.** Above, a curved four-sided loop ABCD in the volume and pressure plane. Below, the same loop as a rectangle in the entropy and temperature plane. Isotherms are solid and isentropes dashed. Both areas are 0.5.

**Caption.** Modern reconstruction. One cycle of an ideal gas in scaled units (gas constant 1, heat capacity at constant volume 3/2), between T = 1 and 1.5 and between S = 0 and 1, drawn twice. The curved cell and the rectangle have the same area, 0.5.

**Data.** Area checked with `circuit_work` of `ep271_areas.py`; the ideal-gas cell is the one of that script.

## [supporting-plane.svg](fig/supporting-plane.svg) (§27.2, '~**A midpoint.** At $(s,v)=(3,2)$')

**Text alternative.** Energy against volume along the line s = 2 + v/2. The curve of homogeneous states rises from 47 at v = 1 to 48 at v = 2 and falls back to 47 at v = 3. A dashed level line at 47 joins the two contacts. A point at v = 5/4 lies above this line.

**Caption.** Modern reconstruction. The surface (27.77) cut along s = 2 + v/2, where the supporting plane has the constant value 47. The homogeneous state at (s, v) = (21/8, 5/4) has the energy 47 + 49/256. A mixture with weight 7/8 on (5/2, 1) and 1/8 on (7/2, 3) has the same entropy and volume and the energy 47.

**Data.** `u`, `envelope` of `ep272_contacts.py`. It replaces the former `supporting-plane.png`.

## [grazing-ray.svg](fig/grazing-ray.svg) (§27.3, '<#### 4. From slope lines to contacts')

**Text alternative.** Two views of a curved profile of the model. Above, the model is level and two parallel rays fall at 26.57 degrees; the lower ray touches the profile at one point, with shadow on one side and light on the other. Below, the model is tilted and the rays are level.

**Caption.** Modern reconstruction. The profile s = 5/2 of the model (27.127), with 1 cm for one unit of v and 0.05 cm for one unit of u. A ray at 26.57° grazes it where the pressure is 10 (above). Lowering the large-volume end by the same angle does this with the sun on the horizon (below).

**Data.** `u` of `ep272_contacts.py` (the same polynomial as (27.127)); the length per unit of u and the angle are read from `ep273.md` and checked.

## [two-criteria.svg](fig/two-criteria.svg) (§27.4, '~Take the state on A with')

**Text alternative.** Entropy against energy: a solid curve A from the origin and a dashed curve B two units higher. No point of B lies at entropy 1. At energy 1 an arrow goes up from A at entropy 1 to B at entropy 3.

**Caption.** Modern reconstruction of the two families of states (27.186). The state (1, 1) on A passes the energy test, since B never has the entropy 1. It fails the entropy test, since B has the entropy 3 at the same energy.

**Data.** The two branches (27.186), checked against `ep274.md`.

## [tangent-intercept.svg](fig/tangent-intercept.svg) (§27.5, '<#### 7. Which test holds when the temperature is held?')

**Text alternative.** Above, a rising curve U of S with a dashed tangent of slope 22 that meets the vertical axis at minus 19. Below, a falling curve F of T with the point (22, minus 19) and its dashed tangent of slope minus 4.

**Caption.** Modern reconstruction. The constructed surface (27.77) at fixed volume v = 2. Above: the tangent to U at S = 4 has the slope T = 22 and meets the axis at F = −19. Below: that intercept, for each temperature, is F(T); its slope is minus the entropy. The polynomial is drawn beyond the range |y| ≤ 1 of (27.77).

**Data.** `u` of `ep272_contacts.py`; F is solved from it.

## [water-lines.svg](fig/water-lines.svg) (§27.6, '~The inference: from successive differences')

**Text alternative.** Above, vapor pressure minus a straight line, against temperature, for ice (squares) and water (circles); the two curves cross near minus 0.36 degrees, where a dashed line for ice and water rises steeply. Below, the ice pressure minus the water pressure, which passes through zero at the same point.

**Caption.** Modern reconstruction. The values of Table 27.6a joined by straight lines. Above, the line 4.600 + 0.34 t millimeters (t in degrees Celsius) is taken from both pressures, so that the two curves can be told apart; the stable part of each vapor line is solid and the other part dotted. The values cross at −0.36 °C, the difference of 0.010 mm at 0 °C being left in them. The third line, of ice with water, shows its direction only.

**Data.** Table 27.6a, read from `ep276.md` (the script keeps the numbers inside a function).

## [common-tangent.svg](fig/common-tangent.svg) (§27.6, '~Gibbs has a section')

**Text alternative.** Above, a curve with two minima and a dashed horizontal line touching both; two squares mark the spinodal points. Below, in the plane of x and w, a solid coexistence curve and a dashed spinodal curve meet at the lowest point, x = 1/2 and w = 2.

**Caption.** Modern reconstruction of the model (27.329). Above: g/RT for w = 5/2, with the common tangent (circles) and the spinodal points (squares). Below: the coexisting fractions and the spinodal fractions for each w; the two curves meet at the critical point.

**Data.** The model (27.329); the printed fractions are read from `ep276.md` and checked.

## [two-walls.svg](fig/two-walls.svg) (§27.7, '~The premises are these. Such walls')

**Text alternative.** Three positions of a fixed vessel A and a sliding vessel B. When they coincide, both gases share one volume. Half drawn out, there is gas 1 alone, the mixture, and gas 2 alone. Fully drawn out, the two gases are apart.

**Caption.** Modern reconstruction of the arrangement of this heading. The pressures under each part are those on the walls there. On vessel B they add to p₂ − (p₁ + p₂) + p₁ = 0, so drawing it out takes no work.

**Data.** A drawing of the arrangement of (27.361f); no data.

## [mixing-entropy.svg](fig/mixing-entropy.svg) (§27.7, '~**A small admixture.**')

**Text alternative.** A symmetric arch that rises from zero at x = 0 to its greatest value at x = 1/2 and falls to zero at x = 1. A point at x = 1/3 is marked with the value 0.6365.

**Caption.** Modern reconstruction. The entropy of mixing of two ideal gases per mole of mixture, −x log x − (1 − x) log(1 − x). One mole with two moles gives 0.6365; equal amounts give log 2, the greatest value.

**Data.** `mix` of `ep277_mixing.py`.

## [favre-cells.svg](fig/favre-cells.svg) (§27.8, '~**The measurement equation** is the energy')

**Text alternative.** Three bars for each of six cells: decrease of energy, electrical work and heat received. The heat bar is positive for the Grove cell with seven equivalents of water, the cadmium cell and one zinc series, and negative for the other three.

**Caption.** Modern reconstruction as a chart of Favre's numbers as Gibbs prints them. The three cells with a printed work of the atmosphere (290 calories) are the last three; that term is not drawn.

**Data.** The table of the six cells, read from `ep278.md`; each row is checked against the balance (27.422h).
