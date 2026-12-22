STATUS: COMPLETE
# Chapter 32 review A2 (proofs and numbers): §§32.5 to 32.8, Problems and Solutions 32.5 to 32.8, their symbol tables: 4 blocking, 17 non-blocking

**Verdict: 4 blocking items, 17 non-blocking items.** The displayed equations (32.241) to (32.247), (32.301) to (32.305), (32.361) to (32.369) and (32.421) to (32.433) agree with independent derivation. The blocking items are one inference from the sound data that omits a premise (A1), one claim about krypton that the data do not carry (A2), one summary that states more than the sections prove (A3), and one printed weight that does not follow from its volume and is passed on without remark (A4).

## 1. Scope

Text reviewed: `ch32/ep325.md` to `ep328.md`, the same text in `ch32/chapter32.md` (compared line by line; it differs only by figures and links), Problems and Solutions 32.5 to 32.8, the §§32.5 to 32.8 symbol tables. My recomputation: `~/AppData/Local/Temp/claude/s/ch32/rev-a2/c.py`; it imports nothing from `code/ch32/`.

Page images compared: *Phil. Trans.* A 186, pp. 230, 231, 235, 238, 239, 240; *Proc. R. Soc.* 59 (helium, Part II), pp. 327–329; *Proc. R. Soc.* 63, p. 407; *Phil. Trans.* A 197, pp. 62, 83; *Phil. Trans.* A 204, pp. 367, 369; *Proc. R. Soc.* A 84, pp. 538, 542, 543, 548–550.

Not checked: quotations other than those on these pages; the helium data of *J. Chem. Soc.* 67 (p. 696 read only through `EVIDENCE.md`); the two krypton densities 40·82 and 40·73 (their data are not in the text); the neon figures of the Bristol report; the critical temperatures behind the four ice-point coefficients other than oxygen (the printed table was compared, the factors were not recomputed); the differences "31.0 to 37.4" of §32.6; Tilden, Mendeleev and *Nature* pages; values of today; the labels inside the SVG figures.

Each item gives the line in the section file and the line in `chapter32.md`.

## 2. The five points to decide

1. **From 5/3 to one atom.** $\gamma=5/3$ exactly, with an ideal gas and constant $c_v$, gives only $\beta=1$. With classical equipartition and premise P it gives: no molecule of two or more atoms is present in any share (the additivity proof of (32.369) with $\delta=0$). §32.5 states P, proves the bound $7/5$, and keeps the sound data apart from P. That is correct. The defect is in the last step: the measured values are 1·61 to 1·659, not $5/3$, so "one atom" needs P **and** a reading of the measured values as low values of $5/3$. §32.6 says this; §32.5 (A1) and §32.8 (A3) do not.
2. **34·33 mm and 1·632.** Both confirmed on the page or in the arithmetic. 34·33 gives 1.669; the mean 34.3467 gives 1.667, whose first four figures are the printed 1·666 (B9). The seven half waves have the mean 98.51; 98·8 with density 2·218 gives 1.628, 98.51 gives 1.618. (The density and the proportion of p. 696 were read only in `EVIDENCE.md`.) The text is right that 1·632 does not reproduce, but omits the density 2·218 (B10).
3. **Neon and krypton.** (32.369) and its proof are correct. The text states that the ratios of 1898 cannot stand for pure neon or krypton. Two places then say more: the krypton "test" in §32.7 subsection 5 (A2) and "suggests it for neon and krypton" in §32.8 (A3).
4. **Small pressure and the ice point.** (32.426) to (32.428) are correct with the premises stated. (32.429) and (32.430) agree with p. 367; the oxygen factor is 1.239 from the printed inputs against the printed 1·236. The move to 0 °C is labeled as a model. For nitrogen the model multiplies the coefficient by 1.87 (−·00030 to −·00056, p. 367). The conclusion against 14·05 does not depend on it: the atom is 14.009 with both room values, 14.008 with the model and 14.010 with Chappuis. One wording point on the virial series (B11).
5. **Experiment 5 of 1911.** Both slips confirmed on pp. 548–549: $353/3996\times0.0969=0.00856$ and $17\times0.0887/3643=0.00041$. The result 219 is right when both are corrected; the text names only one (B12).

## 3. Blocking items

### A1. The measured ratios need a second premise for "one atom", and the data set no lower limit on pairs (§32.5)

`ep325.md:121` and `:198`; `chapter32.md:909` and `:1001`.

"The sound data ... allow between 1.7 and 13.9 percent of pairs" excludes zero pairs. The data do not: 1·659 lies about one standard error below $5/3$ (subsection 8), and §32.6 says that 39·8 rests on $x=0$. In the Consequence, "The third needs premise P. It says that the molecule of argon has one atom" omits that the ratio must also be read as $5/3$; the next sentences say that under P the data leave room for pairs.

Replacement for the two sentences of subsection 6 ("The sound data, taken by themselves, ... room for."):

> Read at face value, the five ratios therefore correspond to shares of pairs from 1.7 to 13.9 percent. They set no lower limit: a share of zero needs only that the readings are low, and the highest, 1·659, lies about one standard error of its readings below $5/3$ (subsection 8). The higher the reading, the fewer pairs it leaves room for.

Replacement for the paragraph of the Consequence that begins "The third needs premise P":

> The third needs premise P and a second step: that the measured ratios are values of $5/3$ measured low. It then says that the molecule of argon has one atom. The data test neither step. The paper rests P on the improbability of a group of atoms that does not rotate. If P holds and the ratios are taken as measured, they correspond to between 2 and 14 percent of pairs among single atoms.

### A2. The krypton sample does not test how many atoms krypton has (§32.7)

`ep327.md:99`; `chapter32.md:1313`.

"So the measurement does bear on krypton, under these premises, though by a margin of less than 1 percent." The margin is between 1.617 and the lowest pairing of two or three readings, 1.631. Pairings of readings are not a bound on the error. For argon the two tubes gave 1·644 and 1·61, 2 percent apart, and 1.617 lies inside the range of the argon values. The conclusion does not follow.

Replacement, from "The value 1.617 lies below that range." to the end of the paragraph:

> The value 1.617 lies below that range, by less than 1 percent. That is not a test. Five readings do not bound the error of the method, and for argon two tubes gave ratios 2 percent apart (§32.5). The note states no uncertainty for either number. The sound measurement of 1898 therefore does not show how many atoms the molecule of krypton has.

### A3. The closing summary says that the ratio shows one atom (§32.8)

`ep328.md:218`; `chapter32.md:1629`.

"The ratio of specific heats shows it for argon and helium, suggests it for neon and krypton." The chapter shows that the inference needs premise P (§32.5) and that the ratios of 1898 "cannot stand for pure neon or pure krypton" (§32.7). The last sentence of the paragraph also lacks "at constant volume".

Replacement, from "Helium, neon, argon" to the end of the paragraph:

> Helium, neon, argon, krypton, xenon and the emanation are taken to have molecules of one atom. For argon and helium the ratios of specific heats support this, on the premise about rotation of §32.5 and with the measured ratios read as $5/3$. For neon and krypton the ratios belong to samples that were not pure, and in the krypton sample argon was probably the larger part. No ratio for xenon was found in the pages read (§32.7), and the paper on niton reports none. At constant volume, heat given to a gas of single atoms goes into the motion of the atoms from place to place. These gases come back in Chapters 35 and 38.

### A4. 0·1 cubic millimeter of niton does not weigh less than 1/1400 milligram (§32.8)

`ep328.md:165`; `chapter32.md:1571`.

At atomic weight 222, $0.1\times222/22400=0.00099$ mg, about 1/1000 mg. The fraction 1/1400 is printed (p. 538) and fits about 0.072 cubic millimeter. The book passes it on as a fact.

Replacement for "collected every eight days it came to about 0·1 cubic millimeter, weighing less than 1/1400 of a milligram if the atomic weight is near 222.":

> collected every eight days it came to about 0·1 cubic millimeter. The paper gives the weight of this volume, for an atomic weight of 222, as less than 1/1400 of a milligram. This book finds about 1/1000 of a milligram, so the printed fraction does not follow from the volume.

## 4. Non-blocking items

**B1.** `ep325.md:7`; `chapter32.md:780`. "a molecule of two atoms with weight 20" reads as a molecule of weight 20. Replace with: "a molecule of two atoms of weight 20 each".

**B2.** `ep325.md:89`; `chapter32.md:872`. In premise P, "no other motion inside the molecule gives back energy when the gas is heated" is hard to read. Replace with: "and the mean energy of no other motion inside the molecule falls when the gas is heated."

**B3.** `ep325.md:176`; `chapter32.md:974`. Ramsay's 1·648 (p. 240) is close to a straight average: $0.95\times1.66+0.05\times1.41=1.6475$. Add after "The page does not say how the figure was computed.": "A straight average of 1·66 and 1·41 with these shares, the method of the letter below, gives 1.6475; that this was the method is this book's guess."

**B4.** `ep326.md:167`; `chapter32.md:1188`. The density 18·8 agrees with $38/2.016=18.85$. Add after "the page does not say where it comes from.": "It agrees with 38 divided by 2.016, the density that belongs to the weight 38; that reading is this book's."

**B5.** `ep327.md:43`; `chapter32.md:1252`. The computed value is offered for the bröggerite row only. With 2.069 for the samarskite row (confirmed: 0·02860 g, 771·4 mm, 18·60°) the samarskite values spread 0.052, not 0.008. Replace "The samarskite values spread over 0.008, inside that bound." with: "The printed samarskite values spread over 0.008, inside that bound. With the value computed from the data, 2.069, for the row that does not agree, they spread over 0.052, more than three times the bound."

**B6.** `ep327.md:61`; `chapter32.md:1270`. "holds for any system in thermal equilibrium" is used for the internal part alone; that needs the internal motion to be separate from the translation. Replace the sentence with: "The third premise holds for a gas in thermal equilibrium whose molecules do not act on one another: the internal motion is then separate from the translation, and the rate of change of its mean energy with temperature is the variance of that energy divided by $k_{\rm B}T^2$."

**B7.** `ep327.md:29–31`; `chapter32.md:1240`, and the symbol table `END-MATTER.md:72`, `chapter32.md:1702`. $\rho=(m/V)\dots$ is in g/l only with $V$ in liters; the table and the text give cubic centimeters. In the table replace "its volume (cm³)" with "its volume (cm³; liters in (32.361))", and after the display add "with $V$ in liters".

**B8.** `ep327.md:53`; `chapter32.md:1262`. 1.863 is 2.7 percent below 1.916. Replace "2.8 percent" with "2.7 percent".

**B9.** `ep327.md:87`; `chapter32.md:1301`. The text does not class the misfit (rule 9). Add after "that mean gives 1.667.": "The page does not decide whether 34·33 is a misprint for 34·35 or an error in the mean; with the mean of the readings the ratio is 1.6667, which begins with the printed figures."

**B10.** `ep327.md:65`; `chapter32.md:1274`. The density of the first set is missing, so 1.618 and 1.628 cannot be reproduced; 4·84 and 2·133, the densities in the text, give other values. Replace "The first set of seven half waves is printed with the mean" with "The first set of seven half waves, for a sample of density 2·218, is printed with the mean".

**B11.** `ep328.md:103`; `chapter32.md:1509`. A straight line in $p$ is not the series in $1/V_m$ cut after two terms; they agree to first order. Replace "and his straight line is the virial series cut after its second term." with "and to first order in $p$ his straight line is the virial series cut after its second term."

**B12.** `ep328.md:198`; `chapter32.md:1604`. The base volume 0·0969 is missing, and 0.0727 needs both corrections. Replace from "The activities" to "inside the spread of the five." with: "The activities, 353 divisions pumped off out of 3996 for a total of 0·0969 cubic millimeter, give a volume removed of 0.0086 cubic millimeter, not the printed 0·0082; and $(17\times0{\cdot}0887)/3643$, the part held in the walls, is 0.0004, not the printed 0·0005.[^328-32] With both figures corrected the volume weighed would be 0.0727 cubic millimeter and the atomic weight 219 instead of 218, inside the spread of the five."

**B13.** `ep328.md:196`; `chapter32.md:1602`. The reader's table has no columns to add. (The printed rows do add.) Replace "The table adds correctly in every row." with "The printed table also gives the corrections, and each of its rows adds correctly."

**B14.** `ep328.md:153` and `:216`; `chapter32.md:1559` and `:1627`. The memoir has one author. Replace "that the authors do not state" with "that Rayleigh does not state". (32.428) does not start from two pressures; replace "and (32.428) says how to reach it from two pressures, on premises" with "and (32.428), with the coefficient that (32.424) takes from two pressures, says how to reach it, on premises".

**B15.** Solution 32.8(b), `END-MATTER.md:142`; `chapter32.md:1772`. The problem asks for "the change of the atomic weight"; the natural reading is the change from one atmosphere, and the solution compares the two temperatures. ("Almost forty times" is right for that comparison: 0.042/0.0011.) Replace (b) with: "(b) From one atmosphere, 14.0025, to vanishing pressure, 14.008, the change is about 0.005. The value 14·05 lies 0.042 above 14.008, about eight times as far. The two temperature pairs differ by only 0.001, and 14·05 lies almost forty times as far as that."

**B16.** `ep328.md:141`; `chapter32.md:1547`. Page 369 adds that the numbers for hydrogen are "a little, perhaps nearly one thousandth part, too high" by the work of Leduc and Morley. Add after "the temperature of his comparison with oxygen.": "He added that the work of others made it probable that his figures for hydrogen were high by nearly one part in a thousand."

**B17.** Argon does not stand between chlorine and potassium in weight (§32.7). `ep327.md:160`; `chapter32.md:1379`. Also the alt text of Fig. 32.36, `chapter32.md:1354` (source `code/ch32/add_figures.py:110`, `ch32/FIGURES.md:78`).

"With the printed neighbors, it holds for 20, 40, 82 and 128, which fall next to ... chlorine 35·5 and potassium 39" reads as false for 40, which lies above 39. It is non-blocking because the next paragraph states the exception and the printed table of the memoir sets argon between the two. The paragraph also omits that the memoir (p. 83) says that the argument does not apply to helium, which at its density would fill the gap between hydrogen and lithium.

Replacement, from "With the printed neighbors" to "the other does not.":

> With the printed neighbors, it holds for 20, between fluorine 19 and sodium 23, for 82, between bromine 80 and rubidium 85, and for 128, between iodine 127 and cesium 133. For argon it fails as an order of weights: 40 is above potassium 39, not between chlorine 35·5 and potassium, and the memoir places argon there in spite of that. Helium at 4 stands between hydrogen and lithium. For the densities, neon, argon, krypton and xenon find no place; the memoir grants that helium, at its density, would also fit between hydrogen and lithium. The argument therefore shows that one reading fits an orderly table, with one exception, and the other does not.

Replacement for the last sentence of the alt text:

> Neon, krypton and xenon stand between a halogen and an alkali metal. Argon at 40 stands above potassium at 39, not between chlorine and potassium. Helium has no halogen below it.

## 5. Checked and found correct

- §32.5: (32.241) to (32.247); the controls 1.272 and 1.3715, and 1.649 with 14.43; the β and pair tables; the four runs, means, standard deviations and 0.007; the two mixture values 1.645 and 1.648 at 4.3 percent; the thermometer ranges and the one row that does not recompute (all 13 rows computed).
- §32.6: 39.80, 39.88, 0.067, 0.027; (32.304) and its ends; the weights 34.9 to 39.1; (32.305).
- §32.7: 4.02 from the printed data and 3.89 at 7.62°; all eight helium rows of Part II; 0.0145; (32.366), (32.367), (32.368), (32.369); neon 10.19 and 10.14; xenon 64.0; the column differences.
- §32.8: (32.421) to (32.433); the table of $B$ and coefficients against p. 367; the molecular weights against p. 369; carbon and nitrogen cross-checks; the five niton rows, 223, standard deviation 4, standard error 1.8, 2.7; xenon 567 and 573.
- Symbol tables of §§32.5 to 32.8: compared with the symbols of each section; B7 is the only item.
- Captions of Figs. 32.24 to 32.39 in `chapter32.md`: the numbers agree with the text, apart from the alt text in B17. Fig. 32.31 gives calcium 40·1 with its source (Ramsay's table of 1898) and the table of §32.6 gives 40·0 from the argon paper; both are sourced, no item.
- Problems 32.5 to 32.8 have the data that their solutions use. Solutions 32.5, 32.6, 32.7 are complete and agree.
