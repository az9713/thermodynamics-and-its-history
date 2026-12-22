# Chapter 39 figures

The [source manifest](img/MANIFEST.md) records source, maker and rights of each historical image. In [add_figures.py](../code/ch39/add_figures.py), 28 images and 18 drawings have a place. The captions of the images are the manifest's text. Each drawing is a modern reconstruction and carries that mark.

The [plotting program](../code/ch39/figures.py) takes the data from the section scripts. Where a script does not hold them, it reads a section file (39.1, the table of acts; 39.6, the method names; 39.9, the table of questions) or the script of 37.10 (the values of May 1911). Each output was rendered at 390 px width and looked at.

| File in fig/ | Section, place | Caption | Text alternative | Data |
|---|---|---|---|---|
| [invitation-line.svg](fig/invitation-line.svg) | 39.1, before `#### 2. June 1910: the time is early` | Modern reconstruction. The dated acts from the first letter to the first printed account. Filled circles are prints of the time; open squares are letters known through later writers, and later histories. | A vertical time line from June 1910 to November 1911. Open squares mark the letter of 11 June 1910, two acts of July 1910 and the invitation of 15 June 1911. Filled circles mark the opening of 30 October 1911 and the account of 16 November. A bar reaches sixteen months back from the end of October 1911 to the end of June 1910. | table of part 1 of ep391.md; `ep391_invitation.py` (sixteen months, checked) |
| [two-emission-laws.svg](fig/two-emission-laws.svg) | 39.2, before `#### 8. Entropy and temperature in July` | Modern reconstruction. One random run of each law of 1911, with the same steady absorption. In February one element leaves at any moment; in July the whole energy leaves, and only at a level. | Two panels of energy against time. Above, the energy rises steadily and drops by one element at random moments. Below, it rises steadily and drops to zero, only when it stands at a whole number of elements. | one random run of each law as §39.2 states it (seed 1911); not a measurement |
| [number-law.svg](fig/number-law.svg) | 39.2, before `#### 7. The law of July` | Modern reconstruction. The probabilities under the law of February beside those of the count with the same mean of one element. The two laws are computed, not measured. | Bars for zero to four elements. The law of February gives 0.262, 0.504, 0.207, 0.026 and 0.001. The count with the same mean gives 0.500, 0.250, 0.125, 0.062 and 0.031. | `ep392_emission.py`: P, G |
| [slow-filling.svg](fig/slow-filling.svg) | 39.3, before `### Consequence` | Modern reconstruction. The simplest law of approach to the full value, and its first order for short times, which is the line that rises without bound. | A share of kT against time. The exact curve rises and levels off at one. A dashed straight line leaves zero with the same slope and passes above it. | the law of `ep393_ether.py` (line checked) |
| [charge-against-c2.svg](fig/charge-against-c2.svg) | 39.4, before `#### 5. The long waves` | Modern reconstruction. The charge that follows from the radiation constants, with the two values of the second constant in question, beside four other values of the charge drawn as level lines. | The unit of charge against the second radiation constant, a rising curve. Points at 14200 and 14600 give 4.32 and 4.69. Four horizontal lines of different styles mark 4.23, 4.65, 4.79 and 4.89. | `ep394_constant.py`: e, s_planck |
| [slope-factor.svg](fig/slope-factor.svg) | 39.4, before `#### 3. The constant from two temperatures` | Modern reconstruction. The factor that says how strongly a change of the second constant shows, with the ranges of the long waves and of the short ones. | A curve that starts at one and approaches the straight line of its argument. A narrow band below one is marked for Rubens, a wide band from 8 to 29 for Warburg. | `ep394_constant.py`: S; ranges from the closing comment |
| [equal-rings.svg](fig/equal-rings.svg) | 39.5, before `#### 2. Four calculations from one premise` | Modern reconstruction, a schematic. Ellipses of constant energy that bound rings of equal area; the marked energies are whole multiples of one element. | Four concentric ellipses in the plane of the two coordinates of an oscillator, each ring between neighbors of equal area, with one point marked on each and at the center. | schematic of (39.241) |
| [turned-axes.svg](fig/turned-axes.svg) | 39.5, before `#### 11. Exchange, rest energy, and the constant` | Modern reconstruction. One motion in two systems of axes: all the energy on one axis, or half on each of the turned axes, which is not a whole multiple. | A horizontal swing drawn twice. Along the first axes it lies on one axis. With axes turned by 45 degrees it splits into two equal dashed parts. | schematic of (39.249) |
| [thirteen-numbers.svg](fig/thirteen-numbers.svg) | 39.6, before `#### 2. What is new, and what has no line any longer` | Modern reconstruction. The thirteen numbers of the report, marked by shared input, with the values that stood in May 1911 as open rings. | Thirteen values of N on lines from 55 to 80, between 60 and 75. Squares mark four that use the alpha count, diamonds two from one set of grains. Rings mark five values of May 1911 near the same lines and four with no line. | `ep396_perrin.py`: table; `ch37/ep3710_drops.py`: standing |
| [grains-on-wall.svg](fig/grains-on-wall.svg) | 39.6, before `#### 6. An equation without molecules` | Modern reconstruction with the data of the experiment. Grains near an absorbing wall, and the number stuck there: the exact line above, and the line from the root mean square displacement below. | Above, the density of grains against the distance from an absorbing wall at three times; the depleted layer widens. Below, the number stuck against the square root of the time, two straight lines, the upper one exact. | `ep396_perrin.py`: f, n, D, tau |
| [two-atoms.svg](fig/two-atoms.svg) | 39.7, before `#### 6. Two frequencies, and three degrees of freedom` | Modern reconstruction, a schematic. Two atoms between fixed neighbors have two frequencies, one for motion in phase and one for opposed motion. | Two atoms joined by springs to each other and to fixed walls, drawn moving the same way and moving opposite ways. | schematic of (39.372) |
| [plate-of-lorentz.svg](fig/plate-of-lorentz.svg) | 39.7, before `#### 10. Rotation, and a pendulum` | Modern reconstruction, a schematic of the plate of Lorentz. The outgoing beam on one side is a mixture of two incoming beams. | A plate struck by a beam from above and a beam from below. One outgoing beam is made of a reflected share of the first and a passed share of the second. | schematic of (39.382) |
| [fingers-and-peg.svg](fig/fingers-and-peg.svg) | 39.7, before `### Consequence` | Modern reconstruction, a schematic. A slow shortening keeps the ratio of energy to frequency; a sudden one by a peg does not. | Two pendulums. On the left two fingers slide down the thread. On the right a peg stops the thread at the lowest point. | schematic of (39.383) and the peg |
| [finite-total.svg](fig/finite-total.svg) | 39.8, before `#### 7. What the finite total does not give` | Modern reconstruction. Three weights whose total energy is finite: the area under each curve measures that total, and only the first is the law of Planck. | Three curves that rise from zero to a top and fall. The curve for points at whole multiples is highest, with area 6.494. The two other weights give areas 4.354 and 2.656. | `ep398_poincare.py`: planck, yA, yB, areas |
| [points-and-boxes.svg](fig/points-and-boxes.svg) | 39.8, before `#### 8. The second theory of Planck` | Modern reconstruction. Sharp points and narrow boxes give mean energies that agree at high temperature and part in the cold. | Above, arrows at whole numbers; in the middle, boxes of width 0.4 that start at whole numbers; below, the mean energies on a logarithmic scale, which agree for small q and part for large q. | `ep398_poincare.py`: planck, extra; δ = 0.4 chosen for the drawing |
| [would-be-weight.svg](fig/would-be-weight.svg) | 39.8, before `#### 9. Berlin, January 1912` | Modern reconstruction. The density of the July model divided by the canonical factor depends on the temperature, so no fixed weight produces it. | Above, a density in steps beside a falling exponential curve. Below, their quotient for two temperatures, a saw-tooth that is different for the two. | `ep398_poincare.py`: wt |
| [question-map.svg](fig/question-map.svg) | 39.9, before `#### 6. Heat, work and direction` | Modern reconstruction. The fifteen questions of the table, with the chapters that hold each answer. The shape of the outline shows the kind of answer, and a broken line marks what was open. | Fifteen boxes in one column in four groups: heat, work and direction; gases, mixtures and elements; molecules; radiation and light. Each box holds a question, the kind of its answer and the chapters. The outline shows the kind, and a broken outline marks an open question. | table of part 5 of ep399.md |
| [two-factors.svg](fig/two-factors.svg) | 39.9, after display (39.484) | Modern reconstruction. A larger number of molecules gives more impacts, each with a smaller push; the pressure does not change, so it cannot give the number. | Three lines against the number of molecules from 60 to 75. The number of impacts rises, the push of each falls, and their product stays level. | `ep399_close.py`: spring |

## Images without a place

| File in img/ | Reason |
|---|---|
| brussels-grand-place-photochrom.jpg | no section names the Grand Place |
| brussels-boulevard-du-nord-photochrom.jpg | no section names the boulevard; the Place de Brouckère view already shows the café |
| brussels-exhibition-1910-facade.jpg | no section names the exhibition |
| curie-pierre-marie-laboratory.jpg | no section names Pierre Curie or the laboratory |

## Open

- The closing comment of 39.9 asks for lines that join a box of the map to the box that takes its question on. No file lists these links, so the map has none.
- The comment of 39.9 asks for the table of p. 249 beside Boyle's tube at the end. The table has its one place in 39.6; the figure of Chapter 1 is not copied.
- Images that a closing comment wants and the manifest does not have: proceedings pp. 213 (39.6), 265, 309 (figure 14), 412 (figure 21), 450 (39.7); Comptes rendus 153 p. 1103 and Annalen 37 p. 645 (39.8).
- Not drawn: the copper curves of the closing comment of 39.7. A two-term curve with θ = 240 and θ/2 gives 0.487 cal at 23.5 K against 0.223 measured, and 1.235 against 0.538 at 33.4 K. Chapter 38 has the drawing with 240 (one term) and 320 (two terms), `ch38/fig/copper-two-terms.svg`.
- `tag_check.py` reports FAIL for one line only, ep396.md:237, display `D_{(39.305)}/D_exact`: a reference used as a subscript, not a formula number.
- `chapter_checks.py`: note [^393-17] of ep393.md has no "Type" label, and the check stops there. The later checks of notes, Problems and Solutions have not run. The symbol check needs END-MATTER.md.
- `chapter_checks.py` now lets a section have no tag, because §39.1 has no numbered display.
- `check_links.py`: the link to ladigitheque.ulb.ac.be in ep391.md is http, and the check refuses it.

## Letters that change their meaning (for the end matter)

This is a selection from the symbol blocks of the sections, not a complete list.

| Letter | Meanings |
|---|---|
| η | 39.2: rate of February (1/s), probability from July; 39.5: probability of July; 39.8: energy of one resonator, and in parts 8 and 9 the probability |
| x | 39.2: hν/kT, and ητ in part 6; 39.3: coordinates of matter; 39.6: distance from the wall, and values x_i |
| n | 39.2: whole number of elements; 39.6: grains per volume; 39.8: resonators, or quanta |
| N | 39.2, 39.5: number of oscillators; 39.6: molecules per gram-molecule; 39.7: atoms per gram-atom |
| P | 39.2, 39.5: number of elements; 39.3: shifted momenta; 39.5 part 7: excess weight of a particle; P_n: probability |
| σ | 39.2, 39.5: damping decrement; 39.3: scattering area; 39.4: constant of total radiation; 39.6: standard deviation; 39.7: departure of an energy |
| c, V | 39.4 and 39.5: V is also the speed of light (as printed); elsewhere V is a volume |
| S | entropy; 39.3: mass table of the matter coordinates; 39.4: S(φ); 39.7 part 9: energy through an area |
| D | 39.3: table of the kinetic form; 39.6: diffusion constant |
| A | 39.3: table of the kinetic form; 39.7: constant of a substance, and free energy of a reaction |
| W | 39.5: probability; 39.7: resistance W_T; 39.3 note: energy in a mode; 39.8: density of energies (w) |
| ε | 39.2, 39.5: element hν; 39.3: twice the mean energy of a square; 39.7: departure of an energy |
| U | energy of one oscillator; 39.7: energy of a body |
| K | 39.5: constant of the oscillator; 39.8: 8π/c³, and Planck's K; 39.2: number of cycles |
| θ | 39.3: Θ = kT; 39.6: temperature of the emulsion; 39.7: hν/k |
| β | 39.2, 39.8: mean number of whole elements; 39.6 part 7: recoil atoms per alpha particle; 39.7: βν = hν/k |
| p | momentum; 39.6, 39.7: pressure; 39.8: number of atoms |
| R | gas constant; 39.2 part 7: Planck's density; 39.3: radius |
| q | field coordinate (39.3), electric moment (39.5), particles (39.6), hν/kT (39.8) |
| T | temperature; 39.5 part 7: also a length of time |
| a | 39.2: absorbed power; 39.3: level share; 39.6: radius of a grain; 39.7: force constant |
| m | mass; 39.6: number of values (13) |
| s | 39.3: number of effective squares per atom; 39.6: sample standard deviation |
| α | 39.6 and 39.7: alpha particles or a departure of an energy; 39.8: 1/kT |
