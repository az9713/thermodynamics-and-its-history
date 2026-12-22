# Chapter 35 repair pass, part 2: sections 35.4 to 35.6

Files changed: `ep354.md`, `ep355.md`, `ep356.md`, `code/ch35/ep354_shell.py`, `code/ch35/ep355_stirring.py`. `chapter35.md` and `chapter35.html` were not touched.

Checks: the scripts of 35.4, 35.5 and 35.6 end in PASS; `tag_check.py` ends in PASS. The four split formulas were measured in a scratch page at 390 px: none is wider than the column. `render_check.py` was not run on the chapter.

## A1 (proofs)

| Item | Status | Line |
|---|---|---|
| A1 oscillating bath | done; new density tested in the script (spread, change of modulus, ratios 1.0001 and 0.3334 at m = 2000, exact mixture) | 354:96 |
| A2 (35.249) needs the return of the external coordinates | done, with the halved frequency (-3/8) in text and script, also in the Consequence | 355:177, 355:207 |
| A3 force on one wall | not mine (35.2, 35.3) | - |
| A4 derivative of the period | done, with proof; checked against a finite difference | 355:104 |
| B1 forward reference (35.441) | done | 355:173 |
| B2 data of the coupled oscillators | done with the data of the script, added energy (3/10)(q1-q2)^2, not the review's 1/4 | 355:173 |
| B3 cells fill the region | done | 355:130 |
| B4 premise on V1 | done | 354:171 |
| B5 symbol tables | sent to ch35-fix-3 | - |
| B6 "§" for subsections | done | 355:83, 113, 119, 146 |
| B7 missing article | not mine (35.2) | - |

## A2 (part on 35.6)

| Item | Status | Line |
|---|---|---|
| B12 two premises | done | 356:29, 356:64 |
| B13 Stirling | both lines are in `ep358.md` and `ep359.md`; sent to ch35-fix-3. The same wording for odd m added at 354:163 | - |

## B2 (history, 35.4 to 35.6)

| Item | Status | Line |
|---|---|---|
| B1 Gibbs's own step, note 354-23 | done (pp. 184, 185 read on the images) | 354:207, 354:261 |
| B2 what the Ehrenfests grant | done (pp. 57-60 read; the list is (57), (58), (60), (XII)-(XIV)) | 355:191, 355:207 |
| N1 author of the paper of 1871 | done (preface p. viii read) | 354:9 |
| N2 footnote of p. 182 | done | 354:94, note 354-7 |
| N3 empty proviso | done; p. 181 has no proviso; a one-clause reason added | 354:92 |
| N4 order log n | done; the misprint of p. 106 put in note 354-12 | 354:163 |
| N5 quotation of the Ehrenfests | done (pp. 61-62 read); the print has "Kalkul", not the review's "Kalkül", and the text follows the print | 355:193 |
| N6 footnote 186 | done | 355:195 |
| N7 time needed | done | 355:195 |
| N8 condition dropped | done | 355:195 |
| N9 Hertz, "judged otherwise" | done (p. 552 read) | 355:197 |
| N10 Hertz's reservation | done; "probably has no physical meaning", as the German has it | 355:201 |
| N11 note types | done | notes 355-16 to 355-18 |
| N12 Gibbs's reason for the spreading | done | 355:121 |
| N13 last argument of Chapter XII | done, placed after subsection 8, where it closes the chapter | 355:150 |
| N14 "mixing" before its definition | done; also "even mixing" at 355:75 | 355:119, 355:75 |
| N15 pointer to §27.7 | done | 356:7 |
| N16 page of Bumstead | done; the note says that p. xiii is inferred | note 356-17 |
| N17 pencil marks in captions | sent to ch35-fix-3 | - |

## B3

| Item | Status | Line |
|---|---|---|
| 14 date of Gibbs's book | done for 35.4 to 35.6, also the month in notes 354-1, 355-1, 356-1 and the last paragraph of 35.5; wording sent to ch35-fix-1 | 354:5, 355:5, 356:5, 355:209 |
| 15 (35.181), (35.182), (35.187), (35.310) | done | 354:31, 58, 156; 356:125 |
| 15 displays below 55 px in 35.4 to 35.6: (35.184), (35.241), (35.245) to (35.247), (35.311) | not done, by the decision of the main session | - |
| 16 inline formulas | none of the four is in 35.4 to 35.6; sent to ch35-fix-1 (ep352, ep353). The table of pairs in 35.4 still scrolls; the review asks for no change | - |

## Notes

- "analogue" (354:13; 356:91, 147) is kept: it is Gibbs's own spelling.
- `ep354.md` had three stray carriage returns, which made blank lines inside the displays (35.181) and in the proof of (35.185). Both are gone. Git shows the whole file as changed; `git diff --ignore-cr-at-eol` shows the 21 added and 17 removed lines.
- The wording for item 14 was proposed to ch35-fix-1; no reply had come when this file was written. No item had come from ch35-fix-1 or ch35-fix-3.
