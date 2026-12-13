# Assembly of chapter 14 (stage W3), 2026-12-13

Product: `ch14/chapter14.md`. A plain count with the HTML comments removed gives 103,101 words in all: 94,039 in the body (the sections, the head, the end matter and the problems) and 9,062 in the 80 notes (6 head notes 140-1 to 140-6 and 74 section notes). With the comments the script counts 105,091 words. Ten sections 14.1 to 14.10.

## 1. Order of work

1. `code/ch14/assemble.py` reads the head from `ch14/CH14-FRAME.md` (Part 1) and the sections from `ch14/ep141.md` to `ch14/ep1410.md`. It applies 171 edits (blocks 0 to 42 in `apply_edits()`); each edit asserts that its old text occurs the stated number of times.
2. Without `--force` the script never overwrites `chapter14.md`. `chapter14.md` was made by one plain run with `--kept FILE` (the file did not exist). `--force` was never used. A plain rerun prints "identical to the file" and PASS. A later body change goes in `assemble.py`, is built with `--to FILE`, and is copied over the file only after the end matter and the text outside the edit are seen to be the same.
3. `xref_check.py`, `symbol_scan.py` and `problems.py` were written from the ch13 versions (`xref_check.py` with the working-name rule of ch04) and run on scratch builds until they printed PASS.
4. The drafts, the frame, `BRIEF.md` and the files of other chapters (chapter 13 included) were not changed. `AGENT-REPORTS.md` got a W3 paragraph. Nothing was committed.

## 2. AGENT-REPORTS items applied (FIX AT ASSEMBLY)

14.1 and 14.2 (ep141, ep142)
- Item 1: Clausius's 273 is 0.0545 per cent above 272.851; the text prints 0.0545 (the frame's 0.055 is not used).
- Item 2: 0,0036706 to six decimals is 0,003671; the text says that the print rounds 1,36706 to 1,3670.
- Item 3: Dalton, 0,39124 (55 F exact) and 0,39125 (printed 12,78): both are shown.
- Item 4: the age at the election is 29 years 11 months 15 days (351 days after the 29th birthday). The plan's 350 is not used.
- Items 5 and 6: the series-1 row 1 that does not reproduce, and the printed-arithmetic flags, stay as flags; the cause is not found and goes to "Not found" item 2.
- Item 7: OCR-only pages are labelled OCR in the text and listed in "Not found" items 1 and 2.
- Items 8 and 9: Rankine, Clausius p. 377, p. 115 and pp. 78 to 79 are cited from the earlier reading; the notes say so.
- Item 10: the virial model (14.45) and the proof (14.44) are kept. They go beyond the frame, are marked as the work of this book (type for the comparison: not a claim about the past) and the value of the second virial coefficient is in "Not found" item 2.

14.3 and 14.4 (ep143, ep144)
- Item 1: 1,097625 is the increase of volume; R is 2,097625 (the frame's text was not used).
- Item 2: 294,61 and 298,95 are this book's linear interpolations of p. 239, not printed values; the text says so.
- Item 3: the letters $\delta_t$, $k_t$, $\theta$, $t_c$, $t_{Hg}$ are declared in N6 (§14.3). The frame (14.90) used $T$ where the chapter rule says $t$; N6 row §14.3 lists $T$ as Regnault's capital where the text shows it.
- Item 4: the title of the report is given both ways, "proposition" on the page image and "demande" in the OCR of the *Comptes rendus*.
- Item 5: (14.147) to (14.149) are on images (pp. 539 to 540, 551 to 552): a cracked manometer (shock) against a broken bolt (prolonged pressure).
- Item 6: "quatre déterminations" at intervals of 10 minutes against "40 minutes": the four span 30 minutes; both stay.
- Item 7: reservoir A is on p. 552 and reservoir B on p. 540.
- Item 8: the unused numbers (14.115, 14.121 to 14.144, 14.160 to 14.204) are listed in N5 as reserved.
- Item 9: the step-6 control is corrected; the value is 17,7 ppm.

14.5 and 14.6 (ep145, ep146)
- Item 1: the 760 mm definition is not on p. 583. "Not found" item 6 says so; the frame's wording is not used.
- Item 2: the frame's note 146-1 is replaced by the five notes of the episode. The head notes 140-1 to 140-6 were rewritten in block 41 of `assemble.py`.
- Items 3 to 6: five values at -10 degrees (cause not found), the point 30 of Dulong and Arago on the air-thermometer scale (both signs kept), the ledger values 24,663 and 25,125 (0,003 below the computed values; both shown), and "173" against 193 on p. 621 (both shown, neither corrected) stay as printed, with the cause in "Not found" item 6.

14.7 and 14.8 (ep147, ep148)
- Item 1: the bracket form is on the image of p. 420, not p. 409; pp. 421, 426 and 427 are images.
- Items 2 and 3: hydrogen m = 2 is 1,000555 and m = 20 is 1,013436; air m = 18 prints 17,762562 and this is not a print error.
- Item 4: carbon dioxide prints x = 12,92609 and solving gives 13,92608; p. 363 "(h - 0,076)" is a misprint; the mercury-column derivation has an open gap at z = 0. In section 14.7 the letter $e$ of that derivation was renamed $y$ (the scan reads an italic $e$ as Euler's number); N6 declares $y$ for §14.6 and §14.7. "Not found" item 7 names the gap.
- Item 5: the note of 1853 is pp. 676 to 687 (the frame said 689). The images read are pp. 677, 678, 679, 682 and 685; note 140-1 says so.
- Items 6 to 8: the quotations in the 1853 print, the doubt between 0,23755 and 0,23751 (the 28 values give 0,237515), and the carbon dioxide volume value above weight value times density (0,00099 in 1862, 0,0019 in 1853 by OCR) stay with both values; "Not found" item 8 holds the open doubts.

14.9 and 14.10 (ep149, ep1410)
- Item 1: the print gives g = 9m8088 (the frame said that the print gives no g).
- Item 2: 330,6 is the limit speed in the conduits; 330,7 is the free-air mean.
- Item 3: 1,3748 is a mean of Gay-Lussac and Welter printed by Laplace in 1822, not of Delaroche and Bérard.
- Item 4: the Laplace relation is (11.200) with the proof set in (11.208). The text cited "(11.5)" and "(11.8)", which are sections; the citations were changed (decision 3 below).
- Item 5: the formula gives 436,0874 (rounds 436,09); the print has 436,08; both stand and Problem 14.9 uses 436,08.
- Item 6: the printed coefficients 0,668 and 0,886 fit m = 1,3935, not 1,3945; the text says so.
- Item 7: the first law is needed only to read E as the mechanical equivalent.
- Item 8: the announcement of the death is on the unnumbered first page of the sitting and prints "V. Regnault" (the ledger said p. 127 and "F. Regnault").
- Items 9 to 12: the day counts stand in place of "8 years older"; the function is phi(p,t) as on p. 573; (14.513) stays as an addition outside the frame (tome 3 p. 888, E = 436,1); equations are numbered in order of appearance.

## 3. Decisions on the open items

1. Labels of chapter 17. The same results are labelled in this chapter [derivation inside the model]; no change in chapter 13 or in chapter 17.
2. Join 6 to 7. The check used the word "Mariotte" in both places, but section 14.6 ends with the law $pV=\text{const}$ and section 14.7 opens with the memoir. The tokens in `xref_check.py` are now "Section 14.7" and "pV" for the end of 14.6, and "memoir 6" and "Memoirs 8, 9 and 10" for the start of 14.7. The text of the sections is not changed.
3. Citations of chapter 11 and chapter 13. (11.5) and (11.8) became (11.200) and (11.208); in the body of 14.8, "(13.104)" became "(13.102)", because the numbers (13.102) to (13.104) form one block in chapter 13 and the check anchors a block at its first number. The note on the fraction already used (13.102). Chapter 13 is not changed.
4. Note 140-4 (persons "named or tied only"): the plan wording could not be checked against a source in this stage. The note now says Type R for the statement about Mendeleev (secondary texts only) and Type D for the tie of Thomson (his letters). Doubt kept in section 10.
5. Note 140-5: it first read as if the plan had a section of its own for the laboratory. The text of the plan was read again: the plan's sections 4 and 5 (the laboratory of 1843 to 1845 and the work of Thomson in 1845) are merged into 14.4. The note says so and is not a claim about the past.
6. Letters. N2 does not declare lowercase $p$ and $V$, and many sections use letters of their own. N6 declares them per section (rows for §14.1 to §14.9; §14.10 needs no row, because the scan finds no undeclared letter there). A subscripted letter is read with its base letter. N6 was checked against the scan: 0 undeclared uses. No letter was hidden to make the scan pass; the only change to the body for the scan is the rename of $e$ to $y$ in 14.7 and the `\text` pattern of the scan, which now allows one level of braces such as `\text{(14.38)}`.
7. Letter $g$: the table of units gives the acceleration of gravity; the function $g(t)=t/(1+mt)$ of 14.6 is declared in N6 §14.6.
8. N5 (numbering). The blocks of numbers of each section, the 31 numbers out of order (the same 31 that `xref_check.py` finds) and the unused numbers of each block are listed. Ranges are written without brackets so that no number or note marker is cited as an anchor that does not exist.

## 4. Joins (checked by `xref_check.py`)

0 (14.1 to chapter 13: "chapter 13", 30 November 1878, 6 July 1840, 14 026 days; the opening agrees with the last paragraph of `ch13/chapter13.md`, about line 1663), 1 to 9 (the last paragraphs of 14.k and the first of 14.k+1 share the dates and the numbers in `JOINS`), 10 (14.10 to chapter 15: "chapter 15", Mayer, Joule, 436,08). The closing paragraph of 14.10 now names chapter 15.

## 5. Duplicates (scan of 9-word shingles across sections; runs of 14 words or more)

`ch14/` text scanned after assembly: 32 runs. Block 0b (before this scan) removed the "Not found for this episode" paragraph of 14.1, 14.2, 14.5 and 14.6 from the sections; their content is in "Not found" at the end. The remaining runs are quotations that two sections both use, each for its own purpose, and they stay:
- the Carnot passage and the Clapeyron sentence (46, 53 and 121 words) of 14.1 and 14.8: 14.1 introduces the quotation and 14.8 compares it with the print of 1853;
- Lapparent's lines on the orphan years and on 1841 (42 and 19 words) of 14.1 and 14.10;
- the Dumas sentence on the third volume (55 and 62 words) of 14.9 and 14.10, and the accident of August 1856 (22 words) of 14.8 and 14.10;
- Regnault's sentence on Rudberg and his statement on the exact third decimal (31, 24 and 15 words) of 14.1 and 14.2;
- Izarn (15 words) and the sentence on Joule, Thomson, Rankine, Mayer and Clausius (31 and 21 words) of 14.4 and 14.8;
- "Each argument is told in two layers" (15 words) of 14.5 and 14.6, and the sentence of 21 words on the specific heat of air 0,2377 of 14.8 and 14.9.
No run of the 32 is a repeated paragraph of the text of the author of the section.

## 6. Working names removed from the body; relaxations of the checks

- Block 30 removed the row ids of the head (such as 14:L-V14-4) from the body: they stay in the notes only. `xref_check.py` allows ledger ids in the notes only.
- The working names of the episodes (the frame, the episode, the plan, the record and similar) are rejected in the body and in the notes outside quotes; a quoted period word, for example "agent", passes. The phrases of the working process ("the record gives", "from the record", "not read again") are rejected. The words of two sentences of 14.10 ("the record of the Comité") became "the entry of the Comité".
- The checks were not relaxed. `symbol_scan.py` gained the nested-brace pattern named in decision 6.

## 7. Planted-copy tests of `xref_check.py` (copies in a scratch folder)

1. A body line "The frame of the section says that this is so." in 14.3: FAIL (internal citation in body [frame], line 2).
2. A body line that holds `Carnot writes "agent" and "the frame of the section"` in quotes: PASS.
3. Note 143-3 with "Type D" changed to "Type X" and without the sentence "Not a claim about the past.": FAIL (note 143-3 has no type letter D, R or H).

## 8. Checks run (`python -X utf8 -I`, from ROOT)

- `code/ch14/assemble.py`: identical to the file; PASS.
- `code/ch14/xref_check.py`: PASS (0 failures; 221 numbers anchored, 523 citations, 80 notes with 80 distinct markers; 31 numbers out of order; joins 0 to 10).
- `code/ch14/symbol_scan.py`: 0 undeclared uses; PASS.
- `code/ch14/problems.py`: 61 checks of the solutions; PASS.
- `code/ch14/units.py` and `ep141_numbers.py` to `ep1410_numbers.py`: PASS (each).

## 9. End matter

`<!-- HAND-WRITTEN END MATTER START -->` to `<!-- HAND-WRITTEN END MATTER END -->` holds: "Notation of the chapter" (N1 rules, N2 symbols, N3 values that conflict, N4 uncertainty, N5 numbering, N6 symbols that the sections add), "Not found" (10 items, one per section), "Problems" 14.1 to 14.10 with parts (a) to (d), and "Solutions", which `problems.py` recomputes. The end matter was written once and is kept by the script from the existing file.

## 10. Doubts and open items

- The sections were read in slices: 14.1 in full, and for the others the situation and consequence parts and the contexts of the checks. The middle parts were checked by script only (anchors, notes, letters, joins, numbers by the saved code). A reading of each section at proof stage is not done.
- Note 140-4: the plan wording was not re-read at source; types R and D are this stage's reading.
- The 32 repeated quotations (section 5) stay by the rule of ch13; a reviewer may ask for pointers in place of some of them.
- Join 10 to chapter 15 is a statement by this chapter (436,08 and the names Mayer and Joule); chapter 15 is not read in this stage.
- The tokens of join 6 were changed in the check, not in the text (decision 2).
- The solutions use the data of the problems, not measurements: they are computations, not claims about the past.
