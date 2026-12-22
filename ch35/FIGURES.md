# Chapter 35 figures

The [source manifest](img/MANIFEST.md) records source, maker and rights of each historical image; 33 have a place. 8 drawn figures are added. Each drawing is a modern reconstruction and carries that mark.

The [plotting program](../code/ch35/figures.py) takes the data from the section scripts and checks each take; [add_figures.py](../code/ch35/add_figures.py) holds captions, text alternatives and places. Each output was rendered at 390 px width and looked at.

| File in fig/ | Section, place | Caption | Text alternative | Data |
|---|---|---|---|---|
| [pendulum-cell.svg](fig/pendulum-cell.svg) | 35.1, `### Consequence` (before) | Modern reconstruction. A box of phases of the pendulum: the area stays 0.25, and the boundary grows from 2.00 to 7.11. | Four panels of the angle and momentum plane at times 0, 5, 10 and 20. A small square becomes a long curved band between two closed curves of constant energy. | `ep351_density.py`: square, pend, flow; lengths checked against the table of 35.1 |
| [energy-spread.svg](fig/energy-spread.svg) | 35.3, `#### 6. The higher powers` (before) | Modern reconstruction. The density in energy of the canonical ensemble for $n$ squares, the energy divided by its mean. | Three curves of the density of energy divided by its mean, for 2, 20 and 200 squares. The curve for 2 falls from the left edge; the curve for 200 is a narrow peak at 1. | `ep353_spread.py`: gdens |
| [shell-and-bath.svg](fig/shell-and-bath.svg) | 35.4, `#### 3. Gibbs's argument for the bath` (before) | Modern reconstruction. One square with a bath of $m$ squares and one total energy $E=(m+1)\Theta/2$: the exact density and the canonical limit. | Density on a logarithmic scale against the square of the coordinate. The canonical law is a straight line; the exact curve for a bath of 10 squares falls away and ends; the curve for 100 squares stays near the line. | `ep354_shell.py`: ratio(m, x) |
| [stirred-cylinder.svg](fig/stirred-cylinder.svg) | 35.5, `#### 5. The two orders` (before) | Modern reconstruction of the cylinder with a black sector, angular velocity $r^2$. Each point keeps its color; the value from the 32 fixed cells falls from 1.386. | Four disks at times 0, 10, 30 and 100 with 32 fixed cells. A black quarter is drawn out into thinner and thinner spiral bands. | `ep355_stirring.py`: share, coarse |
| [rigid-turn.svg](fig/rigid-turn.svg) | 35.5, `The pendulum is Gibbs` (before) | Modern reconstruction. Equal periods: the disk turns rigidly, and the value from the cells falls to 1.040 and returns to 1.386. | Three disks with a black quarter turned by zero, an eighth and a quarter of a half turn, with 32 fixed cells. | `ep355_stirring.py`: share, coarse |
| [generic-phases.svg](fig/generic-phases.svg) | 35.6, `#### 2. Numbers that vary` (before) | Modern reconstruction. Two like molecules on a line of length 2: specific phases with density 1/4 and generic phases with density 1/2. | Left, a square of the two positions with its diagonal and two points that mirror each other. Right, the triangle above the diagonal with one of the two points. | schematic (segment, square, triangle); densities from `ep356_generic.py` |
| [two-chains.svg](fig/two-chains.svg) | 35.8, `#### 9. A modern argument for the inequality` (before) | Modern reconstruction. Premises of the papers of 1902 and 1903 up to the density on the shell, and premise B4; the premises on the contact of two parts and on the size of the bath are not drawn. A dashed box is assumed; a solid box is derived. | Two columns of boxes joined by arrows. The column of 1902 goes from mechanics to the uniform density on the shell; the column of 1903 goes from any equations through premises B1 to B4. | none: premises from the texts of 35.7 and 35.8 |
| [size-of-space.svg](fig/size-of-space.svg) | 35.9, `#### 6. Later: the comment of 1910` (before) | Modern reconstruction. The edge of the space, $\sqrt[3]{v}$, and the printed $\lambda_m=0.293/T$. Each line varies as $1/T$; the constant depends on $q$. | Three parallel falling lines on logarithmic scales: the edge of the radiation space for q of 0.1 and of 1, and the printed wavelength of the maximum. | `ep359_kappa.py`: edge, kap, c_print; 0.293 is the number printed in the paper, not computed |

## Figures of the plan

All figures of plan section 8 are drawn. The closing comment of 35.7 assigns none ("possible" shell of the joint system): not drawn. 35.2 has none.

## Placement of three images

- `leipzig-university-mendebrunnen.jpg` stands in the chapter head, at the sentence that names Leipzig. The manifest lists it under 35.9, which does not name Leipzig.
- `einstein-1905-p921.jpg` stands in 35.8, at the paragraph that names Besso and quotes this page. The manifest lists it under 35.9, which does not name Besso.
- `einstein-habicht-solovine-1903.jpg` stands in 35.9, at the paragraph that names Habicht and Solovine. The manifest lists it under 35.7, which does not name them.

## Open

- The shell panel of 35.4 is the m = 10 case seen in two directions; it is a schematic.
