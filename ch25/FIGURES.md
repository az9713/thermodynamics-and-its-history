# Chapter 25 figures

11 drawn figures and 35 source images are placed. 10 drawings are those of plan 11.12; the helix drawing of §25.1 is kept and is now an SVG.

The [plotting program](../code/ch25/figures.py) takes the data from the section scripts and from the printed numbers of the sections, and checks each take; [add_figures.py](../code/ch25/add_figures.py) holds captions and places. Each output was rendered at 390 px width and looked at. Each drawing carries the words "modern reconstruction". Captions and records of the source images are in [img/MANIFEST.md](img/MANIFEST.md).

## Figures of the plan

| Plan | State |
|---|---|
| 25.1 developed cylinder | drawn; the number increases downward, as on the printed pages (the plan says up) |
| 25.2 grid of seven columns; histogram of S | drawn, two figures |
| 25.3 strip of the 1869 weights | drawn, in three columns, with the detail of Te and J |
| 25.4 atomic volume against weight | drawn; uranium at 60, 120 and 180. The plan also names 240, which is not in the printed table of §25.4 |
| 25.5 map of Table II; errors of two rules | drawn, two figures |
| 25.6 density of gallium against date | drawn |
| 25.7 Q against the decomposition number | drawn |
| 25.8 found divided by predicted | drawn |

## [telluric-screw.svg](fig/telluric-screw.svg) (§25.1, '#### 3. Which elements stand on one vertical line')

**Text alternative.** Above, a helix of two turns on a cylinder with points at the numbers 16, 24 and 32; 16 and 32 stand on one vertical line and 24 on the opposite side. Below, the same surface laid flat, where the helix is a straight line.

**Caption.** Modern reconstruction from equations (25.1) to (25.3). One turn holds 16 units. The points 16 and 32 share a generator and 24 stands opposite. The two drawings use different scales across and along the axis; the true pitch is given in the text.

**Data.** Turn of 16 units read from the section; points 16, 24 and 32 computed in `figures.py`.

## [helix-columns.svg](fig/helix-columns.svg) (§25.1, '#### 4. Other helices')

**Text alternative.** The cylinder laid flat: columns 0 to 16 across, numbers increasing downward. Bodies with their weights stand in and near the columns 0, 7 and 8. Three straight lines of different slope join magnesium to potassium, sodium to calcium, and sulfur through iron to tellurium.

**Caption.** Modern reconstruction. The surface laid flat, with the number increasing downward as on the printed pages. The weights are later values, those of the German abstract of 1869, and stand in for de Chancourtois’s numbers; rubidium 85 and 87 are his. The shape of a mark names the set of the section: circles for the oxygen set near column 0, triangles for the set near column 7, squares for the set near column 8. Bismuth at 210 lies below the frame.

**Data.** `ep251_helix.py`: `table`; rubidium 85 and 87 and the slopes −15, +17 and −3 read from §25.1.

## [newlands-grid.svg](fig/newlands-grid.svg) (§25.2, '#### 5. Foster's question as a test')

**Text alternative.** A grid of the numbers 1 to 56 in seven columns, one column for each remainder on division by 7, with the element symbols. Seven marks of different shapes show seven families; many families stand in one column. Eight cells have a heavy frame.

**Caption.** Modern reconstruction of the numbers of 1 March 1866, set out by the remainder on division by 7, not by the columns of the printed table. Each shape marks one of seven family sets of this book. The heavy frames are the eight cells that Newlands moved off their place.

**Data.** `ep252_orders.py`.

## [newlands-permutations.svg](fig/newlands-permutations.svg) (§25.2, 'The same count on the numbers of 1865')

**Text alternative.** A histogram of the count S over 100,000 random assignments. The counts lie between about 3 and 32, most near 13. A broken vertical line far to the right marks the value 58 of the printed table.

**Caption.** Modern reconstruction. The wide family list: the count S in 100,000 random assignments of the labels, with a fixed seed, and the count 58 of the table of 1866. No drawing exceeded 32.

**Data.** `ep252_orders.py`.

## [weight-order-1869.svg](fig/weight-order-1869.svg) (§25.3, '#### 7. Tellurium stands before iodine')

**Text alternative.** The 66 entries of the Russian table listed in order of weight in three columns, with the alkali metals, halogens and oxygen family marked by squares, triangles and circles. The three marks follow one another in groups. A detail shows iodine and tellurium in the two orders.

**Caption.** Modern reconstruction. The entries of the Russian table of 1869 in order of weight, with the print’s symbols and weights; equal weights are ordered by line. Oxygen family, halogen and alkali metal follow one another, except at iodine and tellurium (detail).

**Data.** `ep253_russian.py`.

## [atomic-volumes.svg](fig/atomic-volumes.svg) (§25.4, '#### 7. What Meyer did not do')

**Text alternative.** Atomic volume against atomic weight. A rising line joins silver, cadmium, tin, antimony and iodine, then falls to tellurium. Indium at 113.4 lies on the rising part between cadmium and tin; the other choices for indium, and those for uranium and cerium, stand apart.

**Caption.** Modern reconstruction, not Meyer’s plate III, which was not seen for this chapter. The values printed or divided in this section: the run from silver to iodine, with indium, uranium and cerium at each weight considered.

**Data.** The printed table of atomic volumes in §25.4; `ep254_tables.py` for the check.

## [table-two-map.svg](fig/table-two-map.svg) (§25.5, '#### 7. What a mean of neighbors assumes')

**Text alternative.** A map of groups I to VII and rows 1 to 12 of Table II. Four dashed cells with question marks are vacancies at 44, 68, 72 and 100. Filled cells with a star are elements whose weight or place was changed. Frames mark the four neighbors of selenium and of eka-aluminum.

**Caption.** Modern reconstruction of groups I to VII of Table II; group VIII and the repeats in parentheses are left out. Two dots mark the cell whose four neighbors are framed.

**Data.** `ep255_prediction.py`: `table_two`, `MOVED`.

## [rule-errors.svg](fig/rule-errors.svg) (§25.5, '#### 9. Eka-boron')

**Text alternative.** Two dot plots of the size of the error of a rule. For the mean of two row neighbors, most of 27 cells lie at 1 or below. For the mean of four neighbors, 7 cells spread from 0 to 2.75. Three broken lines mark the later errors for germanium, scandium and gallium.

**Caption.** Modern reconstruction. The errors of two rules on the cells of Table II whose neighbors have printed weights, rounded to the nearest eighth for stacking. The broken lines are the errors of the printed weights found later: germanium 0.32, scandium 1, gallium 1.865. A parenthesized repeat is not used as a neighbor. The paper states its rule of four neighbors for properties; the mean of weights is this book's use of its selenium example.

**Data.** `ep255_prediction.py`; later errors from `ep258_germanium.py`: `errors`.

## [gallium-density.svg](fig/gallium-density.svg) (§25.6, '#### 6. Two rules and one balance')

**Text alternative.** Density of gallium against date. In May 1876 the value is 4.7, near the line 4.8. In September 1876 the values 5.935 and 5.956 lie between the predicted lines 5.9 and 6.0.

**Caption.** Modern reconstruction. The densities of May and September 1876 against three expectations: Lecoq’s mean of aluminum and indium, and Mendeleev’s two printed predictions. The values 5.935 and 5.956 differ by 0.021, so their marks overlap.

**Data.** `ep258_germanium.py`: `table`; the value 4.8 read from §25.6.

## [scandium-q.svg](fig/scandium-q.svg) (§25.7, '#### 4. A place between tin and thorium')

**Text alternative.** The quantity Q against the number of the decomposition. Six determinations fall from 127.6 at the thirteenth to 105.83 at the twenty-first, below a line at 132 for ytterbia and far above a line at 45.94 for Cleve’s scandia.

**Caption.** Modern reconstruction. Nilson’s six values of Q = 80 m_o/(m_s − m_o) with the value for ytterbia and Cleve’s later value for pure scandia. The two values on decomposition 13 differ by 0.04 and overlap.

**Data.** The weighings table of §25.7 and `ep257_scandium.py`.

## [found-predicted.svg](fig/found-predicted.svg) (§25.8, '#### 7. What did not come')

**Text alternative.** Found divided by predicted for 15 quantities of gallium, scandium and germanium. Most lie within 3 percent of 1. The two gallium densities of May lie near 0.8, the boiling point of germanium chloride at 0.86, and the scandium oxide density at 1.09. A list below names what was open or not confirmed.

**Caption.** Modern reconstruction of the table of this section, with a list of the open and unconfirmed entries. The ratio of two Celsius temperatures depends on the zero of the scale, so the two boiling point ratios measure less than the others.

**Data.** `ep258_germanium.py`: `table`; the open items read from §25.8.

## Open

No image is placed for these wanted items:

- Portrait of Maria Dmitrievna Mendeleeva (§25.3): the Commons file is CC BY-SA 2.0. The view of Tobolsk stands in its place.
- Portrait of Winkler (§25.8): only a United States status was found.
- Engraving of the mineral argyrodite (§25.8): none found.
- Images of the Russian page 70 and of the minutes, page 35 (§25.3): no scan with an established licence.
- Printed dedication of 1887 (§25.3): none found.
