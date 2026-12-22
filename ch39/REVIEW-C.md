STATUS: COMPLETE
VERDICT: repair needed. 6 blocking, 16 non-blocking.

# Review C: Section 39.9 against the whole book

Line numbers: "399" = ch39/ep399.md, "39" = ch39/chapter39.md. Paths chNN = chNN/chapterNN.md. B5, B6 and N12 to N16 come from the second pass, which also corrected N2, N7 and N10.

## Blocking

### B1. Table, "What is heat?": heat is called a function of the state
- Lines: 399:94; 39:2543. The drawing shows no answer, so it is not affected.
- Cell: "A fixed ratio to work, §§15.4, 15.6, 15.8; an energy of the state, §17.2".
- §17.2 says the opposite. ch17:515: "the \"Gesammtwärme\" (total heat, the sum of free and latent heat) of a body cannot be a function of its present state". The function of state is $U$, which is free heat plus heat used in inner work.
- Replacement cell: `A quantity that work produces and consumes at a fixed ratio, §§15.4, 15.6, 15.8; not a function of the state, as $U$ is, §17.2`

### B2. Part 7, the premises of the pressure (20.307)
- Lines: 399:124; 39:2578.
- Text: "If the molecules are small bodies far apart that keep their energy in collisions, the pressure is (20.307)."
- §20.6 does not use this. ch20 §20.6, Layer 2: "P2: the molecules do not meet" and "P4: the directions of the molecules are spread evenly over all directions, with the speed $u$ the same for all." The text omits P4, without which the factor 1/3 does not follow. The text also adds collisions, which P2 excludes. The Consequence (39.483) states the premises correctly.
- Replacement: `If the molecules do not meet, rebound elastically from the walls, and move equally often in every direction with one speed, the pressure is (20.307).`

### B3. Part 7, the premises of the law of speeds
- Lines: 399:124; 39:2578.
- Text: "The law of speeds follows if the three components of a velocity are independent (§22.1), or if the encounters balance one by one (§22.8)."
- Independence alone does not give the law. ch22 (22.24) uses "(a) the same function $f$ for the three axes; (b) independence of the three components; (c) isotropy". ch22 (22.430a) uses for 1866: "(i) that the number of line ends depends on the speed only", with (ii) the balance and (iii) the rules of the collisions.
- Replacement: `The law of speeds follows if the density of the velocities depends on the speed only and the three components are independent (§22.1), or if it depends on the speed only and the encounters balance one by one (§22.8).`

### B4. (39.482): a premise of Theorem 1 is missing
- Lines: 399:146 to 155; 39:2600 to 2609.
- Text: Planck's law, exact at all $T$, "and premises P1 to P4" give equal steps, and "What stands behind the arrow is proved."
- §39.8, 39:2276: "Assume P1 to P4, the weight $w$ independent of the temperature, and (39.421)." 39:2379 ff. shows why the premise matters: the weight of Planck's model of July depends on $T$ and has no equal steps.
- Replacement of the third line of the display: `\text{premises P1 to P4, and a weight}\\ \text{that does not depend on}\ T\\`

### B5. Part 6, the count: "most belong to one distribution"
- Lines: 399:118; 39:2572.
- §28.4 says the opposite for its example: "most admissible words lie outside the most probable row" (ch28:701; 420 of 1716 words are in that row). What the book proves is different. ch28:1120 (§28.5): "as the number of molecules grows nearly all admissible words lie close to it".
- Replacement: `Of all the ways to share an energy among very many molecules, nearly all give a distribution close to one distribution, and for a monatomic ideal gas the logarithm of the count changes in equilibrium as the entropy does (§§28.4 to 28.6).`

### B6. Parts 2 and 3: §34.5 is given a rule that it says it does not state
- Lines: 399:50 and 68; 39:2494 and 2517.
- Text: "The first form is that of §34.5 and §36.6, in which the energy of a resonator is a whole multiple of $h\nu$" and "In §34.5 the quantity is the energy of a resonator."
- ch34:1098 (§34.5): the rule says that the energy of a *group* of resonators is a whole number of elements. "They state no rule on the energies that one vibrating resonator can have".
- Replacement at line 50: `The first form is that of §36.6, in which the energy of a resonator is a whole multiple of $h\nu$; the count of §34.5 states this only for the energy of a group of resonators.` At line 68: `In §36.6 the quantity is the energy of a resonator.`

## Non-blocking

### N1. Part 6, "U ... for a gas and for a vapor (§17.2)"
- 399:114; 39:2568. ch17:697: "For \"die Dämpfe im Maximum der Dichte\" Clausius could not use (I.) and limited himself to the principle alone". ch17:797: "the first law for a gas with the function $U$, (17.25); and the equation of the saturated vapour".
- Replacement: `Clausius's function $U$ is its form for a gas (§17.2).`

### N2. Part 6, equivalence (17.105)
- 399:116; 39:2570. (17.105) holds "Under (Ex), (Sc), (Fr) and (17.100)". In §17.6, (Ex) says that an engine with $W>0$ exists between any two temperatures, (Sc) that an engine can be built on any scale with the same ratio (ch17:1686), (Fr) that work can be spent wholly in friction, and (17.100) is the first law.
- Replacement: `the two are equivalent, by (17.105), given the first law, if engines that do work exist, an engine can be built on any scale, and work can be turned wholly into heat by friction.`

### N3. Part 9, premises of the two radiation theorems
- 399:142; 39:2596. "Their premises are the two laws of heat and the pressure of radiation." §33.4 (Wien's premises) also names "Doppler's principle for light", and black and reflecting bodies.
- Replacement: `Their premises are the two laws of heat and the pressure of radiation, and for the second also Doppler's principle at a moving mirror.`

### N4. Part 7, "For salts in water ... 21 of 86 rows"
- 399:130; 39:2584. ch30 §30.3: "Twelve non-conductors, 15 bases, 23 acids and 40 salts make 90 rows. In 86 of them both values of $i$ are given."
- Replacement: `For substances dissolved in water, the count ...`

### N5. Part 7, "92 rows of a table"
- 399:128; 39:2582. ch21 (21.139): the 92 rows are in seven tables.
- Replacement: `92 rows of tables in which ...`

### N6. The list of open questions omits two items that the table marks as open
- 399:104, 98, 161 to 171; 39:2553, 2547, 2620 ff. Table: rate constants "these are **open**"; gas "dense gases open". Neither is among the nine.
- Replacement: add `10. What fixes the two constants of the rate of a reaction (§30.8).` and `11. How a dense gas behaves (§26.4).` Or say at line 161 that the list is a selection.

### N7. Open question 5 does not name the later answer that the book gives
- 399:167; 39:2626. §28.7 is of 1875 to 1876. §38.4 (ch38:1269) has Einstein's answer for high frequencies: a vibration with a wavelength below 4,8 µm "does not count at room temperature". §39.7, part 10 (39:2171) reports the discussion of 1911 on the heat of hydrogen and on rotation: Lorentz, Poincaré, Langevin and Lindemann give different views and none settles it.
- Replacement: `5. Why some motions inside a molecule take no heat. Quanta give a reason for fast vibrations (§38.4); for rotation the discussion of 1911 did not settle it (§§28.7, 39.7).`

### N8. Drawing question-map.svg: the broken outline does not show all open rows
- code/ch39/figures.py, `question_map()`: `box(..., "**open**" in kind)`. Only bold "open" gets a broken line. Rows "Why does heat go one way?" ("the start is open") and "What is a gas?" ("dense gases open") have a solid line. The caption says "a broken line marks what was open". The SVG has 5 `stroke-dasharray` entries, which agrees with 4 rows and the legend.
- Also: the shape uses only the first word of the kind, so "Hypothesis; law of measurement" (atoms) is drawn as "another kind".
- Replacement: make the two words bold in the table (`**open**`), then run the figure script again. The caption can stay.

### N9. Table, "How many molecules?": sections that answer part of the question are missing
- 399:105; 39:2554. The first numbers (Chapter 23, Loschmidt and Maxwell) and the count from radiation (§34.8) are not cited.
- Replacement: `60 to 75, times $10^{22}$, §§37.6–37.10, 39.6; earlier counts, Chapter 23 and §34.8`. The drawing then adds Chapters 23 and 34.

### N10. Table, "How fast does a reaction run?": only the temperature is answered
- 399:104; 39:2553. §29.1 gives the dependence on the amount, $-dC/dt=kC^n$ (29.8), with $n$ found by experiment. §29.4 proves that equilibrium leaves a common factor of the two rate constants free.
- Replacement answer cell: `A power of the amount, §29.1; an exponential in $1/T$, §30.8`

### N11. Consequence, the tube on the stairs
- 399:205; 39:2684. "used a glass tube too tall for a chamber on a pair of stairs" can be read as "a chamber on a pair of stairs".
- Replacement: `Robert Boyle had a glass tube so tall that it could not be used in a chamber, and used it on a pair of stairs;`

### N12. Part 6, "ideal gas" in the entropy of the count
- 399:118; 39:2572. §28.6 computes for a monatomic ideal gas (ch28:1389: "What has been computed at this point is (65) for a monatomic ideal gas without external forces").
- Replacement: `for a monatomic ideal gas`. The replacement in B5 includes it.

### N13. Part 7, premises of equilibrium and of its change with temperature
- 399:130; 39:2584. (a) §27.4: equal potentials need passage in both directions; a passage in one direction only gives an inequality. (b) §29.3: both proofs use the gas law. "This holds for ideal gases, and he does not state it"; the proof from potentials assumes "Ideal gases and ideal mixture".
- Replacement: `each substance that can pass both ways between two phases has equal potentials in them (§27.4). From it, or from a cycle, follows for ideal gases how an equilibrium moves with temperature (§29.3).`

### N14. Part 7, "proved for hard spheres at low density, and not further"
- 399:124; 39:2578. §26.4 proves the first correction at low density and says that the higher powers "did not follow from the two-particle calculation". It does not say that no further proof exists.
- Replacement: `This book proves its volume correction for hard spheres at low density, and not further.`

### N15. Part 7, what Regnault did
- 399:124; 39:2578; also the Consequence, 399:236, 39:2720. "Regnault pressed gases from a pressure of one meter of mercury to a sixteenth of their volume". In §14.7 each experiment nearly halves the volume. The value at one sixteenth is a product of four factors, for air and nitrogen read from curves ((14.374), (14.375)). The three percentages agree with the table of §14.7.
- Replacement: `Regnault halved the volume of gases at several starting pressures and joined the results by calculation. From a pressure of one meter of mercury to a sixteenth of the volume, the product of pressure and volume differs from its first value by ...`

### N16. Table, "What is the law of heat radiation?": the test by measurement is not cited
- 399:107; 39:2556. The kind is "law of measurement", but §§34.5 to 34.7 give the derivation and the constants. The comparisons of the formula with readings are in §§34.3 and 34.4.
- Replacement: `Planck's law, §§34.3–34.7`

## Checked, no fault found
- Sections and results: §§10.4 (hypothesis and masses); 27.5, 27.6 (equilibrium test and phase rule); 28.8 and 35.7 (equal shares, with their premises); 29.3 and 29.4 (statements and premises read); 34.6 (premises of the entropy of a resonator); 36.7 (36.361); 36.8 (two terms from Planck's law); 37.6 (distribution in height, equal mean energy); 37.7 (displacement and rotation, rough agreement for rotation).
- §§15.6, 15.8 (772.692, 772.55); (18.303) and 273.7; (18.550) and the statement that it is this book's inference; §31.4; §31.8; (−1.22, −12.96, +1.01 percent); 282.42 and 337.18; 3.174 of 340.889; 1,3748; tellurium 128 and iodine 127; argon against potassium; §30.3 (21 rows above 10 percent); (38.62); Lorentz's abandoned proof (39:2066); §30.8 two fitted constants; 59.2 to 70.6 (39:2628); 60 to 75, 67, 3 percent and no speaker disputing the molecules (§39.6); (35.61); 5/3 and Kundt and Warburg; (34.242); (33.421) and the contradiction in §39.5 part 3; (39.421) and Theorem 1; (20.304), (20.306), (34.423), (39.483); arithmetic of (39.485), 29.9 inches, 2.6 percent, 3.25 and 4.06·10²³, 8 percent; §39.3 (end of Lorentz); Chapter 32 (Rayleigh, 30 June 1919).
- Open questions 1 (§§39.2, 39.5), 2 (§36.9), 3 (§§36.7, 39.8), 4 (§§38.2, 39.7), 6 (§§38.8, 38.9), 7 (§§25.3, 32.6), 8 (§§37.10, 39.6), 9 (§31.8) are left open. 5: see N7.
- The fifteen rows and their chapters in the drawing follow the table by script.

## Not checked
- The sections were read at the lines that state the result and its premises, not line by line through each proof.
- Part 8: what "Jeans ... Lorentz to the foundation, Einstein ..., Planck ..." rests on in each case.
- Parts 1 to 4 quotations of the Brussels volume, the lives in part 11, the Onnes paper: outside this review.
- The CHAPTER-LIST entry of Chapter 39. The drawing was not rendered to an image.
