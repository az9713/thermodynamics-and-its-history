# Chapter 32 figures

The [source manifest](img/MANIFEST.md) records source, maker and rights of each historical image (30 images); [add_figures.py](../code/ch32/add_figures.py) holds their captions and places. 9 drawn figures are added. All figures are numbered in reading order.

The [plotting program](../code/ch32/figures.py) takes the data from the section scripts and checks each take. Each output was rendered at 390 px width and looked at.

## Figures of the plan

| Plan | State |
|---|---|
| 32.1 globe and dummy with the forces | drawn |
| 32.2 two sets of weights on one line | drawn, one row for each source |
| 32.3 curve a(D−1) = 0.0049 with the measured point | drawn |
| 32.4 enrichment against the fraction left | drawn |
| 32.5 γ against the share of rigid pairs | drawn, with γ against β; a second figure shows the sound column |
| 32.6 atomic weights from chlorine to calcium with argon | drawn, as weight against share of pairs |
| 32.7 weights of the five gases | drawn, between halogens and alkali metals |
| 32.8 ρRT/p against p | drawn, relative to oxygen as 32 |

## [globe-dummy.svg](fig/globe-dummy.svg) (§32.1, '#### 1. A globe and its dummy')

**Text alternative.** A balance with a working globe and a dummy globe of the same outside volume, drawn twice: exhausted with more added weights, and full of gas with fewer. Arrows show equal lift of the air on both globes.

**Caption.** Modern reconstruction, a schematic, not to scale. The lift of the outside air on the two globes is equal and cancels. The added weights hang on the side of the working globe; the full globe needs fewer. One term stays: the exhausted globe shrinks.

**Data.** `ep321_weighing.py`: `c` (the shrinkage term, 0.00056 g). The drawing is a schematic of (32.1).

## [two-nitrogens.svg](fig/two-nitrogens.svg) (§32.2, '#### 6. What the scatter can say')

**Text alternative.** Dot plot of weights of one globe of nitrogen. All weights from air lie near 2.310 g; all weights from compounds lie between 2.298 and 2.302 g. The two means differ by 11.1 mg.

**Caption.** Modern plot of Rayleigh’s printed weights of 1892 to 1895, in grams for one globe without the correction of 0·0006 g. Circles: nitrogen from air. Squares: nitrogen from compounds. Dashed and dotted lines: the two means. Points that lie close together overlap. The runs with electrified gas are left out.

**Data.** `ep322_statistics.py`: `CU92`, `CUH92`, `FE`, `FH`, `NO`, `N2O`, `NIT`, `UREA`, `COLD`, `MG`, `ATM`, `CHEM95`.

## [one-equation.svg](fig/one-equation.svg) (§32.3, '#### 4. What one part in 120 allows')

**Text alternative.** A falling curve of the share of the unknown gas against its density. Marked points: 24 May, the London bound of 4 August, the Terling residue of 6 August, Cavendish’s bound and the later density 19.9.

**Caption.** Modern reconstruction. The share of 3.4 percent on 24 May is this book’s number; Ramsay estimated 3 percent. One weighing fixes only the product a(D − 1) = 0.0049, where D is the density in units of that of chemical nitrogen. London’s density is a lower bound, so the share is bounded from above. The Terling point takes the whole residue for the unknown gas. Cavendish’s bound rests on the premise that the bubble held all of it.

**Data.** `ep323_mixture.py`: `delta`, `share`, `d_N`, `D_low`, `a_R`, `Dc`, `D19`. The point of 24 May uses D = 16/14, as the section does.

## [pipe-enrichment.svg](fig/pipe-enrichment.svg) (§32.4, '#### 1. Tobacco pipes')

**Text alternative.** A falling curve of the excess weight against the fraction of nitrogen left in the pipe, from 9.9 mg at 0.019 to zero at 1. Six measured excesses between 1.4 and 4.9 mg stand at the margin, with means of 2.62 and 3.475 mg as lines.

**Caption.** Modern reconstruction. The curve is this book’s computation for ideal porous walls. The six points are the printed excesses of 1894 (circles: twelve pipes; squares: eight in series). The fraction left was not measured in the runs, so the points stand at the margin and not on the curve.

**Data.** `ep324_separation.py`: `pipe`, `ex`.

## [sound-column.svg](fig/sound-column.svg) (§32.5, '#### 1. From two lengths to a ratio')

**Text alternative.** Two standing waves in a tube, drawn to scale over 100 mm. In air the nodes are 19.60 mm apart, in argon 18.08 mm.

**Caption.** Modern reconstruction of the standing waves in the narrow tube. Dust gathers at intervals of half a wavelength. Air: 19·60 mm. Argon: 18·08 mm, the mean of five readings. The height of the loops is not data.

**Data.** `ep325_sound.py`: `readings`, `gamma`, `g_n`. The half wavelength of air, 19.60 mm, is the value that the script passes to `gamma`; it is repeated and checked through `g_n`.

## [gamma-share.svg](fig/gamma-share.svg) (§32.5, '#### 6. Pairs among single atoms')

**Text alternative.** Above, a straight line of the ratio of specific heats against the share of heat in translation, with air low and five argon values near the top. Below, the ratio against the share of rigid pairs, falling from 5/3, with the five argon values from 1.7 to 14 percent.

**Caption.** Modern reconstruction. Above: Clausius’s relation between the ratio and the share of heat in translation; the air value is assumed, not measured here. Below: the share of rigid pairs among single atoms that corresponds to each argon ratio. The points lie on the curve by construction; only the ratios are measured.

**Data.** `ep325_sound.py`: `beta`, `pairs`, `mix`, `g_w`, `runs`.

## [argon-window.svg](fig/argon-window.svg) (§32.6, '#### 5. A share of pairs and the atomic weight')

**Text alternative.** The atomic weight that follows from density 19.900 falls from 39.8 as the share of pairs grows. It lies between chlorine and potassium for shares from 1.8 to 12.1 percent.

**Caption.** Modern reconstruction. If the gas is single atoms with a share of pairs of the same element, the atomic weight is 2 × 19.900 / (1 + share). The weights of chlorine and potassium are those printed in the argon paper; that of calcium, 40·1, is from Ramsay’s table of 1898.

**Data.** `ep326_forty.py`: `weight`, `D_ALL`, `lo`, `hi`, `A_CL`, `A_K`. Calcium 40.1 is from Ramsay's table of 1898, not from the argon paper; it is repeated and checked against `series['Be-Ca']`.

## [group-places.svg](fig/group-places.svg) (§32.7, '#### 9. A group, on a condition')

**Text alternative.** Three rows on a scale of atomic weight: halogens, the five new gases and the alkali metals. Neon, krypton and xenon stand between a halogen and an alkali metal. Argon at 40 stands above potassium at 39, not between chlorine and potassium. The plot shows no halogen lighter than helium.

**Caption.** Modern plot of the printed atomic weights. The five gases are taken as one atom in each molecule. The memoir’s table puts hydrogen in the halogen row, in the place beside helium; the plot shows no halogen lighter than helium. Argon, at 40, stands above potassium, at 39.

**Data.** `ep327_companions.py`: `printed`; the halogen and alkali rows are read from the two `diffs([...])` lines of the source.

## [pressure-limit.svg](fig/pressure-limit.svg) (§32.8, '#### 4. The limit')

**Text alternative.** Two panels of apparent molecular weight against pressure. Above, carbon dioxide and nitrous oxide fall from about 44.27 at one atmosphere to 44.01 and 44.00 at zero. Below, nitrogen rises from 28.005 to 28.016 and carbonic oxide from 28.000 to 28.003.

**Caption.** Modern reconstruction of Rayleigh’s reduction of 1905. Each curve is ρRT/p relative to oxygen as 32, taking pv as a straight line in p. Filled marks: the values at one atmosphere. Open marks: the limit at very small pressure, labeled with the values that Rayleigh printed. The coefficients come from measurements between half and one atmosphere; the part below is carried on by the assumption of the line.

**Data.** `ep328_limits.py`: `atm`, `lim`, `pr`, `aO`, `T`.

## Places

All 30 images and 9 drawings have a place. The places were checked against the finished sections. Run add_figures.py on the assembled chapter; it names each heading that is not found.
