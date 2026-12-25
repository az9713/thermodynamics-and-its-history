# Thermodynamics and its history

A textbook of heat, steam and atoms, from Robert Boyle's tables of 1662 to the Solvay conference of 1911, in 39 chapters. Section 39.8 follows the debate into January 1912. Later recollections, including Onnes’s 1913 Nobel lecture in §26.8, are retrospective evidence.

**[Read all 39 chapters online](https://az9713.github.io/thermodynamics-and-its-history/)** · **[Study guide and exercises](https://az9713.github.io/thermodynamics-and-its-history/study.html)** · [Search the notes](https://az9713.github.io/thermodynamics-and-its-history/sources.html) · [Table of contents](#contents)

[Search all chapters](https://az9713.github.io/thermodynamics-and-its-history/search.html) · [Glossary](https://az9713.github.io/thermodynamics-and-its-history/glossary.html) · [Interactive diagrams](https://az9713.github.io/thermodynamics-and-its-history/lab.html)

**[Phase 9 · Mathematical audit and verification ledger](https://az9713.github.io/thermodynamics-and-its-history/phase9.html)** · Six corrections, independent checks in all 39 chapters and 896 table comparisons. The third pass added evidence for 474 comparisons. The ledger identifies 24,047 still open. Historical notation is preserved.

**[How the reading edition was built · All eight phases](https://az9713.github.io/thermodynamics-and-its-history/phases.html)** · Changes, rationale, implementation and verification for 25 December 2026.

**Download the complete reading edition** · [PDF (656 MB)](https://github.com/az9713/thermodynamics-and-its-history/releases/download/reading-v1/thermodynamics.pdf) · [EPUB (426 MB)](https://github.com/az9713/thermodynamics-and-its-history/releases/download/reading-v1/thermodynamics.epub)

The PDF has linked contents and chapter bookmarks. The EPUB uses MathML for equations. Both include all 39 chapters, figures, notes, exercises and solutions. The interactive diagrams and full-text search are online.

On a phone, swipe across a wide equation or table to see the rest. The surrounding text stays in place.

The book has two threads in one text:

- **A post-graduate textbook.** Each result is derived step by step, with its assumptions, its units and its uncertainty. Chapters end with problems and solutions.
- **A documented history.** Each section starts at a place and a date, with the question that the person had. Most quotations come from the original print, with the page and a link to the scan; the notes name the second-hand ones. The people are joined by letters, shared work, patronage and disputes, not only by citations.

The first and second laws, absolute temperature and entropy are in Chapters 13 to 18. Their explanation by molecules is in Chapters 20 to 24, 28, 31 and 35. Nernst's heat theorem, now called the third law, is in Chapter 38.

## Study the book

Follow [the laws of heat](https://az9713.github.io/thermodynamics-and-its-history/study.html#heat) or [the evidence for atoms](https://az9713.github.io/thermodynamics-and-its-history/study.html#atoms). A [collision exercise](https://az9713.github.io/thermodynamics-and-its-history/study.html#reverse) connects reversible mechanics with the statistical assumptions behind the second law.

Each online chapter now opens with a worked example, a short exercise, an optional hint and a hidden answer. The [practice index](https://az9713.github.io/thermodynamics-and-its-history/study.html#practice) lists all 39 questions. Each of the 333 original problems links to its solution and back.

## Editorial and code review

[Phases 5–8 and the publishing guide](PUBLISHING.md) covers navigation, diagrams, automated checks and building the downloadable editions.

[Phase 4 prose revisions and research appendix](PHASE-4.md) covers the new chapter openings, shorter headings, historical wording and checks against the previous edition.

[Phase 3 teaching notes and checks](PHASE-3.md) explains how the exercises are added to the reading edition.

[Phase 2 historical sources and corrections](PHASE-2.md) covers all 6,248 footnotes and explains the difference between page labels, OCR matches and visual checks.

**[Read the editorial and code review online](https://az9713.github.io/thermodynamics-and-its-history/review.html)**

The review covers all 39 chapters and includes 27 prioritized recommendations. It was created in Codex using GPT-6.3 Astra with medium reasoning effort on revision `59e5864`.

[Phase 1 scientific checks and corrections](PHASE-1.md) covers independent selections from every chapter, the 533-script verification run and the remaining limits of the review.

## Featured chapters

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

Size: about 2.77 million words with formulas and notes, 3,305 tagged displays, 6,248 notes and 1,304 pictures and drawings.

## Contents

Each title opens the full chapter with formulas and pictures. For offline reading, clone the repository and open `chNN/chapterNN.html` in a browser.

**Part I. Air, fire and the degree of heat (1660 to 1804)**

1. [The spring of the air](https://az9713.github.io/thermodynamics-and-its-history/ch01/chapter01.html)
2. [Fire and the weight of the atmosphere](https://az9713.github.io/thermodynamics-and-its-history/ch02/chapter02.html)
3. [The degree and the quantity of heat](https://az9713.github.io/thermodynamics-and-its-history/ch03/chapter03.html)
4. [Watt: steam measured and the separate condenser](https://az9713.github.io/thermodynamics-and-its-history/ch04/chapter04.html)
5. [Airs weighed](https://az9713.github.io/thermodynamics-and-its-history/ch05/chapter05.html)
6. [Water is not an element](https://az9713.github.io/thermodynamics-and-its-history/ch06/chapter06.html)
7. [Heat by the pound of ice](https://az9713.github.io/thermodynamics-and-its-history/ch07/chapter07.html)
8. [Rumford: heat without limit](https://az9713.github.io/thermodynamics-and-its-history/ch08/chapter08.html)

**Part II. Atoms by weight and by volume (1800 to 1840)**

9. [Dalton: gases, vapours and the weights of atoms](https://az9713.github.io/thermodynamics-and-its-history/ch09/chapter09.html)
10. [Volumes and molecules](https://az9713.github.io/thermodynamics-and-its-history/ch10/chapter10.html)
11. [Sound and the two specific heats of a gas](https://az9713.github.io/thermodynamics-and-its-history/ch11/chapter11.html)
12. [Dulong and Petit: the heat of atoms](https://az9713.github.io/thermodynamics-and-its-history/ch12/chapter12.html)

**Part III. The motive power of heat (1824 to 1865)**

13. [Carnot and Clapeyron: the motive power of fire](https://az9713.github.io/thermodynamics-and-its-history/ch13/chapter13.html)
14. [Regnault: the numbers for steam](https://az9713.github.io/thermodynamics-and-its-history/ch14/chapter14.html)
15. [The equivalent of heat](https://az9713.github.io/thermodynamics-and-its-history/ch15/chapter15.html)
16. [Thomson: an absolute scale and Carnot's theory in numbers](https://az9713.github.io/thermodynamics-and-its-history/ch16/chapter16.html)
17. [Two laws](https://az9713.github.io/thermodynamics-and-its-history/ch17/chapter17.html)
18. [Absolute temperature, dissipation and entropy](https://az9713.github.io/thermodynamics-and-its-history/ch18/chapter18.html)
19. [The theory goes back to the engine](https://az9713.github.io/thermodynamics-and-its-history/ch19/chapter19.html)

**Part IV. Molecules in motion; the atoms ordered and counted (1856 to 1878)**

20. [The kind of motion we call heat](https://az9713.github.io/thermodynamics-and-its-history/ch20/chapter20.html)
21. [Cannizzaro and the congress of Karlsruhe](https://az9713.github.io/thermodynamics-and-its-history/ch21/chapter21.html)
22. [Maxwell: the law of speeds and the friction of gases](https://az9713.github.io/thermodynamics-and-its-history/ch22/chapter22.html)
23. [The size and the number of molecules: Loschmidt, Stoney, Thomson and Maxwell](https://az9713.github.io/thermodynamics-and-its-history/ch23/chapter23.html)
24. [Boltzmann: equilibrium and the H-theorem](https://az9713.github.io/thermodynamics-and-its-history/ch24/chapter24.html)
25. [Mendeleev: the periodic law](https://az9713.github.io/thermodynamics-and-its-history/ch25/chapter25.html)
26. [The continuity of gas and liquid](https://az9713.github.io/thermodynamics-and-its-history/ch26/chapter26.html)
27. [Gibbs and the equilibrium of heterogeneous substances](https://az9713.github.io/thermodynamics-and-its-history/ch27/chapter27.html)
28. [Reversal and probability](https://az9713.github.io/thermodynamics-and-its-history/ch28/chapter28.html)

**Part V. Chemistry by the laws of heat; new gases (1884 to 1898)**

29. [Van 't Hoff: chemical dynamics and osmotic pressure](https://az9713.github.io/thermodynamics-and-its-history/ch29/chapter29.html)
30. [Ions](https://az9713.github.io/thermodynamics-and-its-history/ch30/chapter30.html)
31. [The second law: a principle or a probability](https://az9713.github.io/thermodynamics-and-its-history/ch31/chapter31.html)
32. [Argon](https://az9713.github.io/thermodynamics-and-its-history/ch32/chapter32.html)

**Part VI. Where the joined theory fails (1893 to 1911)**

33. [Radiation and the second law](https://az9713.github.io/thermodynamics-and-its-history/ch33/chapter33.html)
34. [The energy element and the count of atoms](https://az9713.github.io/thermodynamics-and-its-history/ch34/chapter34.html)
35. [Statistical mechanics](https://az9713.github.io/thermodynamics-and-its-history/ch35/chapter35.html)
36. [Light quanta and the failure of equipartition](https://az9713.github.io/thermodynamics-and-its-history/ch36/chapter36.html)
37. [The atoms counted](https://az9713.github.io/thermodynamics-and-its-history/ch37/chapter37.html)
38. [Specific heats and the heat theorem](https://az9713.github.io/thermodynamics-and-its-history/ch38/chapter38.html)
39. [Brussels, 1911](https://az9713.github.io/thermodynamics-and-its-history/ch39/chapter39.html)

## How it was made, and its limits

AI agents wrote the book under the direction of one person, from 9 to 23 December 2026. Other agents reviewed each chapter, and the errors that they found were repaired. [DEVELOPMENT-JOURNEY.md](DEVELOPMENT-JOURNEY.md) tells this work with its errors and costs.

- No subject expert has reviewed the book. Compare a claim with its linked source before you rely on it.
- The repairs did not get a second review.

## Checks

Run `python3 code/qa.py` from a clean checkout with Node installed to build and check the site. The [publishing guide](PUBLISHING.md) explains the full calculation and WebKit tests.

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
