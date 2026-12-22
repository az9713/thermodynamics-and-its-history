# Book specification: heat, steam and atoms, 1660 to 1911 (no title yet)

Status: written 2026-12-09, sixth session (plan step 7). The user accepted the chapter list on 2026-12-09 ("accept but subject to future changes"). The user made no separate statement on this file; the decisions in it stay open to change. This file is the governing specification. It is short on purpose: each chapter session loads it with one chapter entry of `CHAPTER-LIST.md`. The reasons and the full mechanisms are in `BOOK-DESIGN.md` Part 2 (rubric) and Part 3 (design). If this file and Part 3 disagree, this file is the later decision.

## 1. The user's statements that control the book (verbatim, 2026-12-09)

> "I intend this book is both an epic and a science text: a historical epic documenting the struggle, rivalry, friendship, ups and downs for the scientist and engineers and an in-depth advanced post-graduate rigorous textbook in the science involved. the textbook sections should be theoretical and mathematical with every step of every proof worked out. there wont be any qualitative, handwaving description of the science  involved. original papers published by the mentioned scientists should be cited. If in any doubt , refer to ~\Downloads\einstein_sean_carroll for reference and exceed its quality."

> "weave the epic and the hard science threads so that they interwine effortlessly."

> "Not all people in the book need to cross paths.  But some of them should else the story is not interesting." … "I just don't want them to be related by citations".

Reader's start level (the user's choice A, with the user's condition): PhD-level mathematics and classical mechanics; the reader has heard of the main laws of heat; no proof uses that awareness.

## 2. The question of the book

How did two questions become one theory, and where did that theory fail by 1911?
- Question 1: how much work can heat give? (the engine builders, then Carnot, Thomson, Clausius)
- Question 2: what is matter made of, and can the atoms be counted? (the chemists)
- The two questions join in the theory of gases (chapter 20). The joined theory fails for the heat of solids and gases and for radiation (chapters 28, 33 to 38). The book ends at Brussels in 1911.

Reader before the book: knows the names of the laws; has not seen where each law came from, what its first proof assumed, or who the persons were. Reader after the book: can derive each result from the data and assumptions of its time, can state the gap of each original proof and its modern repair, and can say which relations between the persons a document supports.

## 3. Scope

In scope: the results in the entries of `CHAPTER-LIST.md` (39 chapters, 6 parts, 1660 to 1911), each with its complete proof or its complete measurement record; the lives of the core persons; the documented ties.

Out of scope:
- Electricity, magnetism and light, where no result of the chain uses them. Used and proved in place: the pressure of radiation (chapter 33), the count of radiation modes (chapters 34 and 36).
- The work of a core person that serves neither question (examples: Thomson's telegraph, Rayleigh's sound and optics other than the two papers named in `HANDOFF.md`, Laplace's celestial mechanics).
- Quantum theory after 1911, the atom of 1913, relativity. The other book has them.
- Organic structure theory beyond the facts that chapter 21 needs. Valence and the periodic law stay as data (design 3.6 rule 7).
- A plain-language account of the science. The user rejected it.

## 4. Structure

- **Unit:** the episode (situation, work, consequence), design 3.4. No section is only life. No section is only derivation. No boxes, no derivation appendices, no life pages.
- **Chapter:** head, episodes, chapter end (design 3.11). One question for each chapter.
- **Order of chapters: by time.** The order key of a chapter is the date of the work of its first main result. The date of the work is used when a document gives it; the entry states the type of that document (D or R) and the date of the first print. Example: Black's latent heat (work about 1757 to 1764 by documents of 1780 and 1803; first print 1770, not by Black). An episode inside a chapter is placed by the same rule.
- **Teaching order:** the dependency list of each chapter points to earlier chapters only. The script `check_chapters.py` tests this.
- **Parts:** I Air, fire and the degree of heat (chapters 1 to 8). II Atoms by weight and by volume (9 to 12). III The motive power of heat (13 to 19). IV Molecules in motion; the atoms ordered and counted (20 to 28). V Chemistry by the laws of heat; new gases (29 to 32). VI Where the joined theory fails (33 to 39). The three fields alternate inside each part; no field has a part of its own.

## 5. Levels of persons

The test of the earlier draft ("published a quantitative argument or a measurement that the book reconstructs") does not separate the levels: about 40 persons who are not core pass it (an estimate by the main agent; not counted; examples: D. Bernoulli, Richmann, Kirchhoff). This rule replaces it. It uses the science only. It is applied in the same way to persons on the map and to persons not on the map.

1. A **main result** is a result that the head of a chapter lists as an answer to the question of that chapter. A chapter has one to three main results.
2. A result is **not** a main result when it is in the chapter for one of these reasons: a main result uses it (input: data, instrument, definition, lemma); it states the main result earlier, later or less completely (parallel); it tests the main result (test).
3. **Core** = the person is an author of a main result, in print under the person's name or first printed from the person's own papers. **Supporting** = the person is an author of an input, a parallel or a test, or acts on a core person in a tie event. **Brief** = one or two events. Each author of a joint main result is core (examples: Lavoisier and Laplace; Joule and Thomson). Exception: a co-author who was the assistant or the student of the other author, or who is an author of one part only, stays supporting. The entry names each exception. There are 3: Meusnier, Travers, Lindemann. This exception is a judgement, not a rule of science.
4. The level sets the depth of the life. It does not set the depth of the proof: each result that the book uses is proved in full.
5. The number of ties of a person is not used. No person goes in or out of the core list to change a score.
6. Which results are main is a design decision of the chapter list. It can be checked: each entry names its main results and their authors, and puts each other result in a class. The script `check_chapters.py` compares the authors with the table of core persons. The 11 border cases are listed at the end of `CHAPTER-LIST.md`.

Result: **37 core map points (38 persons).** The 32 of the earlier draft all stay. Five enter: Papin (chapter 2 has no other author of a main result), Helmholtz (chapter 15), van der Waals (chapter 26), Wien (chapter 33), Perrin (chapter 37: Einstein's formula gives no number without Perrin's measurement; his table is a main result of chapter 39; reason corrected by step 6 on 2026-12-22, `CH37-PLAN.md`: Einstein's thesis gives N without Perrin, and Perrin's value 70,5 comes from the law of heights; Perrin stays core for the counts of 1908 to 1909 and the table). Each new core person adds one full life.

## 6. Mathematical contract

Design 3.6 applies in full. In short:
- Each claim has a status label: definition; model of the time; exact theorem with its conditions; approximation with its range; measured finding; historical claim; open or not found.
- Two layers: the original argument with page numbers and each gap named; the modern proof with each assumption, when the original has a gap.
- A measured finding has four items: measurement equation, data from the original paper, inference, uncertainty by the first method of design 3.6 rule 6 that the paper permits.
- A model that was later rejected (caloric, phlogiston) is derived inside the model, with the place and date of its failure.
- Forbidden: "it can be shown", "see another book", a step left to a problem, a number that the reader cannot compute again.
- Each printed number and each figure comes from saved code that was run.

## 7. Historical contract

Design 3.7 and 3.8 apply in full. In short:
- The evidence ledger has one row for each claim about the past. A claim needs a source and a location. A tie claim and a motive claim also need a quote, word for word, in the original language, with a translation.
- Three classes join two persons: tie, judgement in print, use of work. Only a tie is shown as a relation. A citation is never a relation.
- The text invents no dialogue, no motive and no cause. "No tie found" is written where the search found none.
- A quote goes into the text only after a comparison with the page image. A machine-read text is not sufficient (step 5 found errors in it).
- Original publications are cited with the title in the original language, journal, volume, pages and year, and with the edition that was opened.

## 8. Overlap with the other book

The other book (`einstein_sean_carroll`) has these chapters on the same papers: chapter 1 (Planck, October 1900 to 1901; 5,399 words), chapter 2 (Einstein's light quanta, 1905; 8,739 words), chapter 3 (Brownian motion and the specific heat of 1907; 8,496 words). The handoff named chapter 1 only. Chapter 4 of the other book (section titles read; 4,797 words) is on radiation as a kinetic process: transition coefficients, radiation drag, recoil. It is after 1911 and outside this book. The year 1909 is not in its text.

Decision: chapters 34, 36, 37 and 38 of this book prove these results in full. Rule 8 of design 3.6 forbids "see another book", and the chain of this book ends in these results. No text is copied from the other book. This book differs in four ways: (1) the lives and the ties are in the episodes, with quotes; (2) each result is the end of a chain that the earlier chapters proved (Wien's law, Boltzmann's complexions, equipartition); (3) the count of atoms is a main result (Planck 1901, Perrin 1909, the table of Brussels); (4) the measurements have their four items (Rubens and Kurlbaum, Weber's diamond data, Nernst's low-temperature data). The head of each of the four chapters names the chapter of the other book that continues it. One notation table gives the symbols of the two books side by side.

## 9. Sample chapter

**Chapter 17, "Two laws" (1850 to 1851).** Reasons, by what the sample must test:
- Proof: three derivations at the level of the book (Clausius's first law with the function U; Carnot's theorem from an axiom; the condensation of saturated steam).
- Evidence at the source: the pages of Clausius 1850 (503, 523) and of Thomson 1851 (265, 266) were compared with the page image in step 5.
- Ties with quotes: three events of Rankine and Thomson, 1850 to 1851; the quotes were compared with the page image.
- Visitor: Thomson (home chapter 16) and Joule (chapter 15) act in it.
- Cross-over: Rankine, an engineer.
- **Not tested by this chapter:** the four-item record of a measured finding. The equivalent of heat from Regnault's steam table (Clausius, pp. 522 to 523) is a derivation with the data of another person; the entry puts it under inputs. The first chapter with a four-item record is the next test of that part of the design.
- Limit: the chapter depends on chapters 13 to 16, which are not written. The sample states each result that it takes from them, with the planned section.
- Alternative: chapter 18. It has a measured finding (the porous-plug experiment), more pages compared with the page image, and two disputes with quotes. It has no cross-over, and it needs chapter 17.
- Alternative: chapter 3 (Black). It has more pages compared with the page image, and no earlier chapter that it needs. Its mathematics is elementary, so it does not test the proof standard.

## 10. Voice of the story thread: decided by the main agent (eighth session, 2026-12-09); the user can change it

Decision: the default below, plus four points. Third person; no "we" in the history, "we" only in the proofs. No invented dialogue, thought or motive: a motive is stated only in the words of a document, as a quote. Each quote in the original language first, then an English translation by this book, marked so. Tension comes from the dated documents (two readings 14 days apart, a dispute in print), not from adjectives. Default until the sample chapter: plain US English; mathematics in the present tense; history in the past tense with dates; no adjective that a document does not support; no hype. The user reads the sample chapter and names each passage that has the wrong voice. Those corrections go into this section.

## 11. Size (estimate, not a measurement)

39 chapters. The other book has a mean of 8,659 words for one chapter (649,406 words in 75 chapters). A chapter of this book also carries lives, two proof layers, measurement records and quotes in two languages. Planning estimate: 12,000 to 20,000 words for one chapter, 470,000 to 780,000 words for the book. The sample chapter gives the first measured value. The user decides on the full run after the sample chapter.

## 12. Format and method

- Reader surface: dark HTML with MathJax, numbered equations, one file for each chapter, as in the other book. Internal files are Markdown.
- A reviewer on a different model derives each result first and then compares; it opens the sources of the history claims (design 3.6 rule 10, 3.12). Codex CLI, tested in the eighth session (see `HANDOFF.md` gate 7).
- The acceptance check of design 3.12 applies to each chapter.

## 13. Order of work

1. The user reviews `CHAPTER-LIST.md`.
2. Step 6 for chapter 17: open its sources in full, make the episodes, the ledger rows and the life sheets of Clausius, Rankine and Thomson.
3. Step 8: write chapter 17. The user reads it and decides on the full run.
4. Then one chapter at a time. After each chapter, compute `a`, `b` and `m` again.

## 14. Departures from the `book-writing` skill

Used: the book specification (section 3), the dependency order (6.1), the chapter architecture (8, with the tests 8.1 and 8.2). Not used: the start interview and the market steps (the user gave the requirements; this is not a book for sale yet); the `book/` folder tree (the folder is made when the first chapter file exists); the author persona (section 10 holds the open point). No author experience is invented: the book has none.
