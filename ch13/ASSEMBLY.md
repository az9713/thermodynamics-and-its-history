# Assembly of chapter 13 (stage W3), 2026-12-12

Product: `ch13/chapter13.md`, 86,106 words in the body (HTML comments removed), 8,870 words in the 94 notes (9 head notes 130-1 to 130-9 and 85 section notes), about 101,200 words by a plain count with notes and comments. 9 sections 13.1 to 13.9.

## 1. Order of work

1. `code/ch13/assemble.py` reads the head from `ch13/CH13-FRAME.md` (Part 1) and the sections from `ch13/ep131.md` to `ch13/ep139.md`. It applies 222 edits (blocks 0 to 20 in `apply_edits()`); each edit asserts that its old text occurs the stated number of times.
2. Without `--force` the script never overwrites `chapter13.md`. `chapter13.md` was made by one plain run with `--kept FILE` (the file did not exist). `--force` was never used. Later body changes were made in `assemble.py` and then the new build was copied over the file after a check that its end matter and all text outside the intended edits were the same; a plain rerun prints "identical to the file".
3. The first write put the two markers twice (the scratch file for `--kept` held them). The duplicate marker lines were removed by hand.
4. `code/ch13/xref_check.py`, `symbol_scan.py` and `problems.py` were written from the ch12 versions and run. `assemble.py` prints PASS.
5. The drafts, the frame, `BRIEF.md` and the files of other chapters were not changed. `AGENT-REPORTS.md` got a W3 paragraph.

## 2. AGENT-REPORTS items applied

- ep135 (13.178) quoted "qui rend beaucoup plus faciles": both images (edition p. 68, Comptes rendus p. 968) read "rendit". The text reads "rendit".
- The act of receipt that the record called "not found" is on Comptes rendus p. 967: the sentence says so.
- 425 is exactly 14.75 per cent above 370.37 (the frame said 14.8): the text and Problem 13.9(d) use 14.75.
- (13.357) points to (13.156), "dix ou quinze ans": kept.
- 13.8: English pp. 357 (the letter v for t) and 366 (the letter P) are added as two more misprints found at the images; the German "Berichtigung" at p. 586; English p. 371 on the image with 1,115 and 1,076; German pp. 579 and 580 with 1,115 and 1,076 in both places.
- "pdf pages one higher": a file counted from 0 against from 1 differ by one. I checked the renders: file page 85 is folio 68, 86 is folio 69, 113 is folio 94, 114 is folio 95. The text gives printed folios only (p. 69 for the letter, p. 95 for the note). The pdf numbers left the body.
- Not applied (open in the report): pp. 92 and 93 stay OCR only; the plate is read at display size; the join to chapter 14 is provisional.

## 3. Decisions on the open items

1. Chapter 17 labels D13.1 and D13.2 [model of the time, later rejected]; this chapter labels the same results [derivation inside the model]. Decision: no change in chapter 13 and none in chapter 17. (13.207) states that the two labels name different objects (the derivation, exact inside the model; the premise, the conservation of heat, later rejected) and that each chapter keeps its own label. The head note 130-6 points to (13.207).
2. 0,930 of Clausius. Chapter 17 (D13.3, Table I) gives 0,733; 0,828; 0,897; 0,930. Their inverses are 1,364; 1,208; 1,115; 1,075 (computed by this book; chapter 17 itself has no "1,364" or "1,075": a grep of `ch17/chapter17.md` finds neither). The memoir prints 1,365; 1,208; 1,115; 1,076 (p. 183) and 1,075 stands in none of the four places. 1/1,076 = 0.9294 and 1/1,075 = 0.9302. Decision: the text states both numbers and that 0,930 follows from none of the printed values ((13.207), (13.269), (13.326)); N3 repeats it; the head table says "1/1,076 = 0.929, not 0,930". The text of (13.207) was changed in this stage because it first said that chapter 17 itself gives the inverses.
3. The contradiction between 13.6 and 13.7 about (13.195): both now say that (13.195) is derived here and printed once, at p. 186 (13.277). The column naming of (13.198) and the retitle of (13.182) follow the page images.
4. Letters. The text uses the print's letters where it reads the memoir: $f$ and $F$, $T$ (the temperature of a body in section V), $k$ (the latent heat in the unit volume). The frame's $G$, $g$, $\Theta$, $\ell$, $t_A$, $t_B$ and $\mu_H$ were used by no section; N1 rules 2, 6, 7 and 10 and N2 were rewritten to the letters that the text uses, and the head table was changed ($G$, $g$ to $F$, $f$; $\ell$ to $k$; $\Theta_p$ to $T_p$). N6 lists the meanings that hold for one section.
5. Sections are called "section 13.k"; the numbered parts of a section are "subsection n". Step n of the print stays "Step n".
6. Sentences that named a saved-code file now read "the saved code" before the hidden comment (for example "Every computed number is in the saved code <!-- code: ... -->, which prints PASS"), so that the rendered text has no gap. A comment follows its word without a space, and a pair of brackets that held only a comment was removed.

## 4. Joins (checked by `xref_check.py`)

0 (13.1 to chapter 12: Dulong, Petit, 1838, 0,267), 1 to 8 (the last paragraphs of 13.k and the first of 13.k+1 share the dates and the numbers in `JOINS`), 9 (13.9 to chapter 14: Regnault, 1840; "not yet written" was removed). Sentences were added at the start of 13.3, 13.4 and 13.5 and at the end of 13.9. The closing paragraph of 13.7 was rewritten so that it does not contradict 13.8.

## 5. Duplicates (scan of 9-word shingles across sections; runs of 14 words or more)

93 runs. Result:
- Convention sentences repeated in 13.7, 13.8 and 13.9 ("A computed number is written with a decimal point ...", "Every computed number is in ..., which prints PASS ..., the comments of the form ... name its sections", "No result of this section is a measurement ...") became pointers to N1 rule 12 or "As in 13.8", or lost the clause about the form of the comments. The labels sentence of 13.7 points to 13.5 and 13.6. The type and label definitions of 13.5 and 13.6 stay in both (they differ in one word: "text layer" and "machine text layer", and SEC is defined in 13.6 as "read as text").
- Quotations of the print that two sections both quote: the engines and coal figures of Carnot in 13.1 and 13.3 (13.3 computes from them); the theorem of p. 38 in 13.2 and 13.4 (13.4 reads the minutes against it); the notes of Carnot in 13.5 and 13.9 (13.9 compares the letter of 1878 with the notes in a table). They stay: the second section uses the quotation for a comparison or a computation, and each cites the equation numbers of the first.
- Short repeats of 14 to 17 words (the 7000 units of heat in the first-law model in 13.3 and 13.4; the premise of (13.229) in 13.6 and 13.7; the unit of motive power in 13.3 and 13.9) are restatements of a premise for the reader of one section and were not changed.

## 6. Working names removed from the body; relaxations of the checks

Ledger ids and `.py` names left the body; notes keep ledger ids (13:L-...) beside original sources, as in ch11 and ch12. Words changed: frame, plan, writer, script, ledger, episode, "earlier reader/reading", "Step 6 report", agent (outside quotations), page map, LIVES.md, `ch17/chapter17.md`, "grepped", a line number of another file, a scan file name (`clapeyron1834.pdf`). Three comments of a writer to the next writer were deleted.

`xref_check.py` (docstring lists them): the lists of working words; a citation of another chapter has 1 to 3 digits after the point; a heading with several numbers anchors each; KNOWN macros add blacksquare, square and qed; the JOINS table. `symbol_scan.py`: the exemption of ch12 for the italic e in 12.8 was removed (Euler's number is `\mathrm{e}` in all of chapter 13; one $e^{-x}$ in 13.6 was changed); the option `--context` was added; N6 has one row for the letters of the points of the figures (a, b, c, d, e, f, g, h, k, m, n) in 13.1, 13.2, 13.3 and 13.6, which lets those letters pass in those sections without a row for each. `problems.py` takes an optional file name.

## 7. Planted-copy tests of `xref_check.py` (copies in a scratch folder)

| Plant | Result |
|---|---|
| "the frame of the section" in the body | FAIL |
| "The Step 6 report ..." in the body | FAIL |
| "The agent found it" in the body | FAIL |
| `Carnot writes "agent" for the substance.` in the body | PASS (quoted text is skipped) |
| LEDGER.md, EVIDENCE.md, W2, brief, PART, REPORT, PLAN, LIVES.md, one at a time in the body | FAIL each |
| note 132-1 with "Type D." removed | FAIL (no type letter) |
| "The W2 agent wrote this from LEDGER.md." in note 132-2 | FAIL (W2, agent, ...) |

## 8. Checks run (`python -X utf8`, from ROOT)

`assemble.py` (identical to the file; PASS), `xref_check.py` PASS (228 anchors, 795 citations, 94 notes, 38 numbers out of order listed in N5), `symbol_scan.py` PASS (0 undeclared uses), `problems.py` PASS (45 checks), `units.py` PASS (214 checks), and `ep131_numbers.py`, `ep132_numbers.py`, `ep133_numbers.py`, `ep134_dates.py`, `ep135_dates.py`, `ep136_chain.py`, `ep137_numbers.py`, `ep138_dates.py`, `ep138_numbers.py`, `ep139_numbers.py` all PASS.

## 9. End matter

N1 (14 rules), N2, N3 (conflicts; the list of misprints now has the seven places of 13.6 to 13.8), N4, N5 (numbers out of order and the block table; unused reserved numbers are written without parentheses), N6, "Not found" (9 items), Problems 13.1 to 13.9 with Solutions (4 parts each). The "Not found" lists of the sections moved there. Items narrowed because a later check had found the thing: the English print at (13.216) and (13.224) and the German print at (13.216) (compared in 13.8); Clausius pp. 505 to 507 (13.8); English pp. 360 and 375 and German pp. 449 and 584 (compared at the images in a check that 13.8 did not repeat; removed from the list). Item 9 points to (13.359), which holds the list for 13.9.

## 10. Doubts and open items

1. The join to chapter 14 is provisional (chapter 14 has no plan for a tie to Clapeyron). The pointer from this chapter is the table of four vapours on p. 183.
2. Chapter 17 is not changed. It gives 0,930 (D13.3) with no remark; if its author wants the remark, it is in (13.207) and (13.326).
3. No `<figure>`, link or HTML page was made in this stage; the images are for stage W4.
4. 161 numbers are anchored only by a bold label; 38 numbers stand out of order.
5. Problems 13.5(c), 13.8(c) and 13.8(d) are data checks of this stage (2995 days from 12 June 1824 to 24 August 1832; 0.81 per cent; 2138 days from 22 March 1858 to 28 January 1864) and are not claims of the text.
6. The "Not found" items 1 to 5 and 8 were merged from the sections as they stood; I did not search for later finds in the body for each of the items (spot checks on the register of deaths, Robelin, Henwood, Baudot, the translator and the Bulletin universel found none).
7. About 240 places had a space before a comment; these spaces were removed. The rendered text may still show a space before a full stop where a closing bracket or a math display sits next to a comment.
