# Chapter 35 repairs, part 3 (35.7 to 35.9, end matter, figures)

"7:52" is ep357.md line 52; 8 = ep358.md; 9 = ep359.md; EM = END-MATTER.md; AF = code/ch35/add_figures.py. "Sent" = the item sits in a file of another agent.

## REVIEW-A2, blocking

| Item | Status | Line |
|---|---|---|
| A1 thin shell | done; "uniqueness follows" reworded, next paragraph says "this uniqueness"; the B1 sentence of 35.8 made to agree | 7:52, 8:29 |
| A2 two oscillators | done; "a quarter" asserted | 7:56 |
| A3 maximum inside the range | done | 7:143 |
| A4 "at that time, and not at others" | done | 8:235 |
| A5 Problem 35.8 | done | EM:165 |

## REVIEW-A2, non-blocking

| Item | Status | Line |
|---|---|---|
| B1 which kappa gives 0.4190 | done, asserted | 9:159 |
| B2 coupling in (35.431) | done; Hamilton equations asserted; "only the total energy is kept" stays marked as not proved | 8:144 |
| B3 cycle needs preserved volume | done | 8:235 |
| B4 premises of (35.440) | done | 8:218 |
| B5 theorem and machine | done; placed before "Let the parts be specified", so that "Then" keeps its antecedent | 9:96 |
| B6 two temperatures | done | 9:79 |
| B7 premises of (35.492) | done | 9:124 |
| B8 Problem 35.7 | done | EM:163 |
| B9 sentence on B3 | done | 8:61 |
| B10 L and its mean | done; also dL/L-bar in (35.377), tag unchanged | 7:191, 7:193 |
| B11 symbol tables | done | EM:102, EM:112 |
| B12 | sent to ch35-fix-2 | ep356.md |
| B13 Stirling | done | 8:166, 9:37 |

## REVIEW-B3

| Item | Status | Line |
|---|---|---|
| 1, 2 chapter head | sent to ch35-fix-1 | CH35-FRAME.md |
| 3 Weber and Aarau | done; note 357-4 pp. 145-146 | 7:7, 7:234 |
| 4 post advertised | done; page opened; new note 357-30; Grossmann sentence of 35.9 made to agree | 7:11, 7:260, 9:7 |
| 5 note of 1910 | done | 7:13 |
| 6 entropy argument | done | 7:17 |
| 7 notes 357-2, -3, -7 | done with pages that were opened; "swissinfo" removed (no address found); links also in 358-2 and 359-2 | 7:232, 7:233, 7:237, 8:250, 9:210 |
| 8 "until 1907" | done; caption gives the building dates (e-rara record, opened) and the Patent Office in June 1902 (einstein-website, opened) | AF:29, img/MANIFEST.md:57 |
| 9 note 358-3 type | done | 8:251 |
| 10 note 358-4 | done | 8:252 |
| 11 "Between the two papers" | done as "By the time the third paper was issued" (the son was born after the paper was sent) | 9:7 |
| 12 Thiesen's c | done; the page image prints Log sigma_1 = 15-bar,849, not the number 7,06, so the text says logarithm; asserted; 0,293 stays "not found" | 9:163 |
| 13 Hertz's sentence | done | 9:185 |
| 14 publication dated once | sent to ch35-fix-1 and fix-2. The 35.7 sentence "Three months before ..." stays: it relates the book to Einstein's paper, and a figure of the chapter head is anchored on the same words | |
| 15 wide displays | done: (35.367) (35.370) (35.373) (35.427) (35.428) (35.429) (35.484) (35.485) (35.486); measured at 390 px on a scratch build. (35.187), (35.182), (35.181), (35.123), (35.310) sent | 7:97, 7:125, 7:158, 8:92, 8:105, 8:120, 9:43, 9:56, 9:68 |
| 16 inline formulas | "probability of ending in M_i" done; the others and the two tables sent | 9:85 |
| 17 caption of Fig. 35.33 | done | AF:127, FIGURES.md:15 |
| 18 photograph of the three friends | done; moved to 35.9 | AF:79, AF:100, FIGURES.md |

## Other reviews

| Item | Status | Line |
|---|---|---|
| A1 B5 symbol tables 35.1 to 35.5 | done; also the 35.3 row for A and a, and the variable s in the 35.8 row | EM:16, 34, 46, 60, 73 |
| B2 N17 reader's marks | done for title page and pp. x, 33, 115, 145, 188. Not done for p. 146: the image shows no mark. Pp. 44, 72: no mark; p. 43: a speck after "equation", not clearly pencil, no sentence | AF:23 and following |
| Captions and copyright | the public-domain sentence removed from the three photochrom captions; it stays in the manifest | AF |

Added after the report:
- Item from the main session (Chapter 36): done. ep359.md, last paragraph of the Consequence: the sentence no longer says that Chapter 36 takes up the entropy 2κ log ω; it now states what §36.2 does (ep362.md, subsection 7, (36.70)).
- From ch35-fix-1 and ch35-fix-2 (symbol rows, captions of Figs. 35.14, 35.16 and 35.20, B13 wording, B3 16 formula): done. No caption sentence about a reader's mark for Fig. 35.17 (p. 146): the image shows none. END-MATTER row of §35.3 reworded for $A$. (35.249): no row or solution of Problems cites it.
- B3 14: nothing to change in ep357.md to ep359.md; the one remaining date (ep359.md, "Gibbs had printed the formula in 1902") carries a comparison.

## Checks

ep357_bern.py, ep358_general.py, ep359_kappa.py, solutions.py, figures.py, tag_check.py: PASS. figures.py left fig/ unchanged. A scratch copy of the chapter (assemble, add_figures, build_html, render_check), made after the other two agents had finished: PASS at 1400, 768 and 390 px. chapter35.md and chapter35.html not touched.
