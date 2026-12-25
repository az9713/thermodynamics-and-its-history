# Thermodynamics and its history

A textbook of heat, steam and atoms, from Robert Boyle's tables of 1662 to the Solvay conference of 1911, in 39 chapters.

The book has two threads in one text:

- **A post-graduate textbook.** Each result is derived step by step, with its assumptions, its units and its uncertainty. Chapters end with problems and solutions.
- **A documented history.** Each section starts at a place and a date, with the question that the person had. Most quotations come from the original print, with the page and a link to the scan; the notes name the second-hand ones. The people are joined by letters, shared work, patronage and disputes, not only by citations.

The first and second laws, absolute temperature and entropy are in Chapters 13 to 18. Their explanation by molecules is in Chapters 20 to 24, 28, 31 and 35. Nernst's heat theorem, now called the third law, is in Chapter 38.

## Editorial and code review

**[Read the editorial and code review online](https://az9713.github.io/thermodynamics-and-its-history/review.html)**

The review covers all 39 chapters and includes 27 prioritized recommendations. It was created in Codex using GPT-6.3 Astra with medium reasoning effort on revision `59e5864`.

## Two chapters to read now

### [Chapter 27. Gibbs and the equilibrium of heterogeneous substances](https://az9713.github.io/thermodynamics-and-its-history/ch27/chapter27.html)

*What decides equilibrium when several phases may exchange heat, volume and matter?* The chapter goes from Gibbs's diagrams of 1873 to the phase rule, the mixing of gases and the electric cell. It has 199 numbered equations, 192 notes and 40 pictures and drawings.

| [![Portrait of Josiah Willard Gibbs and the start of Section 27.1](readme/ch27-gibbs.png)](https://az9713.github.io/thermodynamics-and-its-history/ch27/chapter27.html#fig27-1) | [![Graph of an energy surface with a plane that touches it at two points](readme/ch27-tangent-plane.png)](https://az9713.github.io/thermodynamics-and-its-history/ch27/chapter27.html#fig27-9) |
|---|---|
| Section 27.1, New Haven, 1873 | One plane touches the energy surface twice: two phases in equilibrium |

### [Chapter 37. The atoms counted](https://az9713.github.io/thermodynamics-and-its-history/ch37/chapter37.html)

*Can the motion of a visible particle give the number of molecules?* Einstein, Sutherland, Smoluchowski, Perrin, Rutherford, Geiger and Millikan estimate the same number by different roads. The chapter also follows the mistake in Einstein's thesis of 1905 until it was found. It has 127 numbered equations, 242 notes and 54 pictures and drawings.

| [![Perrin's drawing of the recorded positions of grains, joined by straight lines](readme/ch37-perrin-paths.png)](https://az9713.github.io/thermodynamics-and-its-history/ch37/chapter37.html#fig37-33) | [![Six simulated random walks, and the spread of 20,000 walks beside a Gaussian curve](readme/ch37-random-walks.png)](https://az9713.github.io/thermodynamics-and-its-history/ch37/chapter37.html#fig37-9) |
|---|---|
| Perrin's grains, from the print of 1910 | The same idea as a simulation: 20,000 random walks |

## What is different in this book

- **The page image is the witness.** Claims about history are labeled in the notes: a document of the time, a later recollection, or a historian's argument. The notes also say what was not found or not opened.
- **The numbers are recalculated.** Printed tables and results are checked by about 1,700 Python scripts in `code/`. Some of them find arithmetic errors in the original prints, and the text reports these errors.
- **Failures stay in the story.** Wrong proofs, bad measurements and unsettled disputes are part of the chapters.

Size: about 2.77 million words with formulas and notes, 3,314 numbered equations, 6,248 notes and 1,304 pictures and drawings.

## Contents

The links open the text files. GitHub does not show all formulas correctly there. For the full layout, clone the repository and open `chNN/chapterNN.html` in a browser; the formula script is included.

**Part I. Air, fire and the degree of heat (1660 to 1804)**

1. [The spring of the air](ch01/chapter01.md)
2. [Fire and the weight of the atmosphere](ch02/chapter02.md)
3. [The degree and the quantity of heat](ch03/chapter03.md)
4. [Watt: steam measured and the separate condenser](ch04/chapter04.md)
5. [Airs weighed](ch05/chapter05.md)
6. [Water is not an element](ch06/chapter06.md)
7. [Heat by the pound of ice](ch07/chapter07.md)
8. [Rumford: heat without limit](ch08/chapter08.md)

**Part II. Atoms by weight and by volume (1800 to 1840)**

9. [Dalton: gases, vapours and the weights of atoms](ch09/chapter09.md)
10. [Volumes and molecules](ch10/chapter10.md)
11. [Sound and the two specific heats of a gas](ch11/chapter11.md)
12. [Dulong and Petit: the heat of atoms](ch12/chapter12.md)

**Part III. The motive power of heat (1824 to 1865)**

13. [Carnot and Clapeyron: the motive power of fire](ch13/chapter13.md)
14. [Regnault: the numbers for steam](ch14/chapter14.md)
15. [The equivalent of heat](ch15/chapter15.md)
16. [Thomson: an absolute scale and Carnot's theory in numbers](ch16/chapter16.md)
17. [Two laws](ch17/chapter17.md)
18. [Absolute temperature, dissipation and entropy](ch18/chapter18.md)
19. [The theory goes back to the engine](ch19/chapter19.md)

**Part IV. Molecules in motion; the atoms ordered and counted (1856 to 1878)**

20. [The kind of motion we call heat](ch20/chapter20.md)
21. [Cannizzaro and the congress of Karlsruhe](ch21/chapter21.md)
22. [Maxwell: the law of speeds and the friction of gases](ch22/chapter22.md)
23. [The size and the number of molecules: Loschmidt, Stoney, Thomson and Maxwell](ch23/chapter23.md)
24. [Boltzmann: equilibrium and the H-theorem](ch24/chapter24.md)
25. [Mendeleev: the periodic law](ch25/chapter25.md)
26. [The continuity of gas and liquid](ch26/chapter26.md)
27. [Gibbs and the equilibrium of heterogeneous substances](ch27/chapter27.md) ([web page](https://az9713.github.io/thermodynamics-and-its-history/ch27/chapter27.html))
28. [Reversal and probability](ch28/chapter28.md)

**Part V. Chemistry by the laws of heat; new gases (1884 to 1898)**

29. [Van 't Hoff: chemical dynamics and osmotic pressure](ch29/chapter29.md)
30. [Ions](ch30/chapter30.md)
31. [The second law: a principle or a probability](ch31/chapter31.md)
32. [Argon](ch32/chapter32.md)

**Part VI. Where the joined theory fails (1893 to 1911)**

33. [Radiation and the second law](ch33/chapter33.md)
34. [The energy element and the count of atoms](ch34/chapter34.md)
35. [Statistical mechanics](ch35/chapter35.md)
36. [Light quanta and the failure of equipartition](ch36/chapter36.md)
37. [The atoms counted](ch37/chapter37.md) ([web page](https://az9713.github.io/thermodynamics-and-its-history/ch37/chapter37.html))
38. [Specific heats and the heat theorem](ch38/chapter38.md)
39. [Brussels, 1911](ch39/chapter39.md)

## How it was made, and its limits

AI agents wrote the book under the direction of one person, from 9 to 23 December 2026. Other agents reviewed each chapter, and the errors that they found were repaired. [DEVELOPMENT-JOURNEY.md](DEVELOPMENT-JOURNEY.md) tells this work with its errors and costs.

- No subject expert has reviewed the book. Compare a claim with its linked source before you rely on it.
- The repairs did not get a second review.
- Chapters 1 to 24 are too wide for a phone screen.

## Files

| Path | Content |
|---|---|
| `chNN/` | One chapter: text, web page, pictures, drawings, reviews and repairs |
| `code/chNN/` | The check scripts and the build scripts of the chapter |
| `EVIDENCE.md`, `LEDGER.md`, `LIVES.md` | Source reports, claims with their evidence, and lives (large files) |
| `BOOK-SPEC.md`, `BOOK-DESIGN.md`, `CHAPTER-LIST.md` | The rules, the design and the plan of the book |
| `HANDOFF.md` | The present state of the project |

## Rights

The pictures are historical works that the project treats as public domain; `chNN/img/MANIFEST.md` gives the source and the reason for each picture. For a few anonymous pictures the reason is marked as doubtful. No license has been chosen for the text and the code.
