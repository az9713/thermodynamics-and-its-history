# Assembly of chapter 22 (stage W3), 2026-12-19

Product: `ch22/chapter22.md`. A plain count with the HTML comments removed gives 59,860 words in all: 48,449 in the body (the head 2,318; the nine sections 5,883, 4,440, 4,312, 3,304, 4,131, 8,671, 5,063, 6,868 and 3,450 words, with their notes after the ninth) and 11,411 in the end matter. The text has 90 notes, 180 numbered results (22.1 to 22.490 in blocks of 60 per section), 22 images in `ch22/img` that stage W4 places.

## 1. Order of work

1. `code/ch22/assemble.py` reads the head from `ch22/CH22-FRAME.md` (from "## Chapter 22." to "# Part 2.") and the sections from `ch22/ep221.md` to `ch22/ep229.md`. It applies 105 edits; each asserts its count. The generic rewrite changes "episode" to "section" and "script" to "program" outside quotations, moves the program names and the ledger ids into HTML comments, and writes Euler's number as `\mathrm{e}`.
2. `chapter22.md` was made by one plain run with `--kept FILE`; the file did not exist before it. `--force` was never used. A plain rerun prints "identical to the file" and PASS. The hand-written end matter (N1 to N6, Not found, Problems, Solutions) stands between the two END MATTER markers and is kept from the file. Never rerun `assemble.py --force`: the repairs of stages W4, V and R are made in `chapter22.md`.
3. `xref_check.py`, `symbol_scan.py` and `problems.py` were made from the chapter 21 versions. `xref_check.py` checks anchors and citations (no number of chapter 23 or later is cited), the type letter of each note, working words in the body and in the notes, the translations of 24 non-English quotations, the three sentences that deny a tie, the joins 0 to 9, three claims about chapter 21, the town spelling and the figures. `symbol_scan.py` finds 0 undeclared symbols (N2 for the chapter, N6 for the letters that a section changes). `problems.py` recomputes 60 values and the weekdays of the Problems.
4. The drafts, the frame, `BRIEF.md`, `CH22-PLAN.md`, `img/MANIFEST.md` and the files of other chapters were not changed. One edit was made to `ep229.md`: a quotation that stood around a display equation in (22.482) was closed before the equation.

## 2. Corrections made at assembly

- The head: the table of results gives the true ranges of the nine blocks; the label "R1" to "R10", "TEST" and "flags" and the draft term "episode" are removed; "Katherine Maxwell" is "mentioned in passing".
- Note 220-4: 1 January 1860 was a Sunday (not a Monday); 2,230 days from there to Thursday 8 February 1866.
- N3 and N4 of the head: the table of p. 75 of the paper of 1867 is described by the values of section 22.8 (3x10^-5 at T and .0876 at 12T against the printed .01193 and .08845), not by the draft's sentence; the working references to steps and to ledger marks are removed.
- 22.1: "The model and the plan" is "The model and the order of the argument". 22.4: "A flag in the print" is "A number of the print that differs from its recomputation".
- The 24 German and French quotations of sections 22.6 and 22.7 each have a translation in the form `(translation by this book: "...")`; 11 translations are new.
- N2: the row "R, 3R" (a molar constant, used nowhere) is the constant of a gas in $p = R\rho\theta$ of section 22.9. N1 rule 7: $\theta$ is the absolute temperature in 22.8 and 22.9 and the half-angle of the deflection in 22.8 only; N6 lists both. 
- N5 lists the two numbers out of order: 22.39 and 22.362. N6 has 33 rows, one or more for each section.
- Problems 22.1 to 22.9, four parts each, with solutions that `problems.py` recomputes. A first run found 441162 against a typed 441161 in Solution 22.4 (d): corrected to 441162. Problem 22.8 was reworded so that $s$ does not appear.

## 3. Figures

Placed in stage W4 (2026-12-19): 17 figure blocks with all 22 images, links in the notes, 4 wide equations broken; see `ch22/FIGURES.md`. Stage W4 changed `chapter22.md` only by inserting figures and links and line breaks, and by writing `\mathbf\Omega` for `\boldsymbol\Omega` (10 places; the MathJax of `vendor/` has no `boldsymbol` extension). `assemble.py` and `ep223.md` hold the old form, so a plain run of `assemble.py` now says "differs from the file"; never `--force`.

## 4. Left open, and points for the reviewers

The gaps of section W2 stay in the text and in "Not found" (9 groups). The main ones: the value of $Q$ of case 2 and experiment 80 of Table IV (22.6); the diffusion table of p. 75 (two printed series differ and the tube model is not fully read); the input that gives 3525 for iron; carbonic acid 7/9 not recomputed; the "4356" of Niven (machine text only); a report of Thomson on the paper of 1866 and Maxwell's letters to Thomson (not found); the second-order constants $r$ and $r'$ of Clausius p. 45 (not recomputed); the derivation of (143) from (75), (77) and (54) (not repeated).
Checks (2026-12-19): `xref_check.py` PASS, `symbol_scan.py` PASS (0 undeclared), `problems.py` PASS (60 checks), `assemble.py` "identical to the file". W4 checks: see `ch22/FIGURES.md` section 5.
