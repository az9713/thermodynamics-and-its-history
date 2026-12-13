# Assembly of chapter 16 (stage W3), 2026-12-13

Product: `ch16/chapter16.md`. A plain count with the HTML comments removed gives 51,128 words in all: 46,923 in the body (the head 1,985, the six sections 41,179, the end matter 3,759) and 4,205 in the 31 notes (5 head notes 160-1 to 160-5 and 26 section notes). With the comments the count is 51,753 words. Body words per part (notes excluded): head 1,985; 16.1 5,406; 16.2 3,407; 16.3 8,090; 16.4 9,646; 16.5 9,692; 16.6 4,938; Notation 2,646; Not found 553; Problems 440; Solutions 120.

## 1. Order of work

1. `code/ch16/assemble.py` reads the head from `ch16/CH16-FRAME.md` (Part 1) and the sections from `ch16/ep161.md` to `ch16/ep166.md`. It applies 165 edits (blocks 0 to 36 in `apply_edits()`); each edit asserts that its old text occurs the stated number of times.
2. `chapter16.md` was made by one plain run with `--kept FILE` (the file did not exist). `--force` was never used. A plain rerun prints "identical to the file" and PASS.
3. `xref_check.py`, `symbol_scan.py` and `problems.py` were made from the ch15 versions and were run on scratch builds until they printed PASS.
4. The drafts, the frame, `BRIEF.md`, `CH16-PLAN.md`, `EVIDENCE.md`, `LEDGER.md`, `LIVES.md` and the files of other chapters were not changed. `AGENT-REPORTS.md` got a W3 paragraph. Nothing was committed.

## 2. AGENT-REPORTS items (FIX AT ASSEMBLY): 18 items

15 items concern the text, the notes or the head and were applied or confirmed. 3 items (or parts of them) are for the main session (section 11). "Changed" means that the assembly changed the text, a note or the head; "confirmed" means that the section already had the right text and the assembly checked it and carried it into N3.

ep161 and ep162 (3 items)
- Item 1 (135.7 against 136.06 and 132.80): confirmed. 16.2 and 16.3 (16.156) give the three numbers and no cause; N3 holds the set and the two further tests with Regnault's pressures (132.95 and 132.58). The note of 1881 on "reduced from metres to feet" is in 16.1 (note 161-4, marker added at assembly).
- Item 2 (frame wording "step 6", "frame agent"): confirmed. `xref_check.py` (working phrases and working names in the body and the notes) finds none, and a plain search of `chapter16.md` for "Step N", "ledger", "BRIEF", "EVIDENCE", "LIVES" and "HANDOFF" finds none.
- Item 3 (leaf rule -259 in note 160-1): changed. The head note 160-1 states the settled rule: leaf = page - 263 (`Proc. RSE` 2, leaf 4 shows printed p. 267, read on the image). The EVIDENCE.md line is for the main session.

ep163 and ep164 (6 items)
- Item 1 (density .036869 at 0 deg or 100 deg): confirmed. 16.4 uses 100 deg and 760 mm, as the formula of section 36 does; N3 holds the pair.
- Item 2 (two misprint flags: "3 1/2 temperatures" for atmospheres, p. 571 footnote dagger; "131" for 121, p. 572 footnote *): confirmed in 16.4 (the two flags stand at the places of the print); N3 lists them.
- Item 3 (Table III coefficients are below the formula from 20 deg, not from 100 deg): confirmed. 16.4 (16.197) says "in every row from 20° to 230°" and gives the percentages; N3 holds the pair. The head does not state the 100 deg rule.
- Item 4 (air entry: the misprint may be in 4.377 or in .383): confirmed. Both readings stand, neither is decided (N3, N4).
- Item 5 (extras (16.201) to (16.210) out of order): no renumbering. The 19 numbers that stand out of order are listed in N5 (the same 19 that `xref_check.py` finds).
- Item 6 ("item N", not "step N" in the proofs of 16.3): confirmed; the check for working phrases finds no "step N".

ep165 and ep166 (9 items)
- Item 1 (leaf = page - 263 for `Proc. RSE` 2): confirmed in 16.5 and the head note 160-1 (see ep161, item 3).
- Item 2 ("no printed calibration of the pressure gauge"; the thermometer tube has a "rough calibration"): confirmed in 16.5 (gaps list: "no printed calibration of the pressure gauge (the thermometer tube has the "rough calibration" described above)").
- Item 3 (Thompson, 1910, also uses the word "prediction"): confirmed in 16.5 (Thompson vol. 1, p. 221, IMG: "James Thomson's singular prediction"; Larmor 1912 also).
- Item 4 (reprint p. 155 note ends "= 1/5.49 x 1390" on the image): confirmed in 16.6 ((16.302): "1/5.49 x 1390" is in the quotation of the note; the divisions include 1/5.49 = .18215 and 1390/5.49 = 253.2).
- Item 5 (frame 16.308 "reprint not reached" is outdated): confirmed. 16.6 (16.308) quotes the notes of the reprint (pp. 100, 105 and 106, IMG) and the formula as read on the image; the frame is for the main session.
- Item 6 ("32 and 30 years"): confirmed. 16.6 gives 11 995 days (32 years, 10 months and 3 days) from Tuesday 2 January 1849 to Saturday 5 November 1881, and 30 years, 7 months and 21 days from Saturday 15 March 1851 to the same day; it does not use "32 and 30" for the notes of 1851.
- Item 7 (10 Feb 1881 is 268 days before 5 Nov 1881): confirmed in 16.6 and "Not found" (no explanation found).
- Item 8 (peerage gazetted 23 Feb; four rows from machine text to image): main session (section 11). The text states that the year 1892 is not on the page of Thompson and rests on weekdays only.
- Item 9 (Thomson-Maxwell tie "asks Maxwell to make specimens"): confirmed. The tie is kept out of the text; the head note says that a citation is no tie and names the document that does not exist.

## 3. Other repairs of the text, the notes and the head

- Block 6 and blocks 30 to 32: working wording replaced. "The record" became "the documents read", "not re-read" and "re-open" were removed, "machine text" and "not read on the image" are the words for text that was not read on a page image, row ids and "Part 4" were taken out of the body, and ellipses of lists became full lists.
- Block 32: the sentences with "tie" were rewritten so that a citation, a use of work or a printed dispute is never called a tie ("a citation is no tie"); each French or German quotation has an English translation marked "translation by this book".
- Block 32 also added the markers `[^161-4]` and `[^163-4]` (two notes had no marker in the text).
- Block 33: notes 160-1 to 160-5, 164-2 rewritten with a type letter (D, R or H) or "Not a claim about the past"; notes 161-1 to 161-3, 162-2, 163-2, 163-3, 164-1 to 164-5, 165-1 to 165-5, 166-1, 166-3, 166-4 lost working names (ledger, plan, frame, file names).
- Block 34: decimal commas outside quotations became points; "Table II records" became "gives" where Table II is a table of this book's computation.
- Block 35: the join with chapter 15 (section 5).
- Block 36 (scan of 9-word runs): a later section points to the earlier one instead of repeating long runs of text (the 13 rows of (16.156), the full note of 1881, Joule's sentence in 16.2/16.3, the Gordon quotation, the text of p. 568 in 16.6, the title of the table of 16.6).

## 4. Decisions

1. Numbers out of order. The numbers keep the place that the block of their section gave them. The 19 numbers that stand out of order are listed in N5.
2. Letters. N2 gives one meaning to each letter of the chapter (the scales $\theta$, $t$, $T$ of 1848, 1881 and the book; heat $Q$ and work $W$; the coefficient $\mu$; the function $\mathrm{II}(t)$). Where a section uses a letter in another meaning, N6 gives the section a row. `symbol_scan.py` finds 0 undeclared uses. No letter was hidden to make the scan pass; the base letter $f$ of 16.2 and the base letters of subscripted keys were added as rows.
3. N5 has no brackets or marker forms, so that no number is cited as an anchor that does not exist.
4. Head notes 160-1 to 160-5 were rewritten with types; 160-1 states the leaf rules of the sources.
5. Joins. `JOINS` in `xref_check.py` has the tokens that the text states; join 0 (chapter 15 to 16.1) and join 6 (16.6 to chapter 17) are in the check.
6. The issue date of the abstract is "not before Monday 30 April 1849" (N3); the plan wording of 19 March is not used.
7. Line endings: LF.

## 5. Join with chapter 15

Chapter 15 ends (15.8) on the letter of Hippolyte Carnot of Saturday 30 November 1878 and on Joule's numbers in the units of (15.303); it names Thomson only as a member of the committee of 1870 (subsection 8 of section 15.8) and gives 11 135 days from Monday 5 June 1848 to 30 November 1878. The head and the Situation of 16.1 say the same: the letter of Saturday 30 November 1878, Joule's numbers in the units of (15.303), Thomson as a member of the committee of 1870, and the 11 135 days. `xref_check.py` join 0 checks these tokens. Chapter 16 was written to the end of 15.8 as read in `ch15/chapter15.md`.

## 6. Duplicates (scan of 9-word shingles across sections)

The scan found 553 repeated runs at the first build and 238 after block 36 (12-word runs: about 35). What remains is (a) quotations that two sections use for two purposes (Thomson's note of 1881 in 16.1, 16.2 and 16.6; the footnote on Joule in 16.2 and 16.3; the Gordon quotation in 16.3, 16.4 and 16.6); (b) titles of papers that two sections cite (Trans. RSE 16 and Proc. RSE titles in 16.3 and 16.5); (c) conversion rules and table headings. No run is a repeated paragraph of one author.

## 7. Working names removed; relaxations of the checks

- The body and the notes have no working name outside quotation marks. A quoted period word passes.
- The checks were not relaxed. Changes of the check are changes of data: the chapter numbers (16, with 6 sections), the range of the equations of section 16.1 ((16.1) to (16.60)) and the tokens of the joins. Two checks were added for the lessons of the review of chapter 15: (a) a sentence outside quotations with "tie" and a word for a citation, a use of work or a printed judgement must say that it is no tie; (b) a quotation in French or German has the words "translation by this book" within 900 characters after it.

## 8. Planted-copy tests of `xref_check.py` (copies in a scratch folder)

1. A body paragraph with "The record of the HANDOFF shows this.": FAIL (detected).
2. A body paragraph "Gordon cited this paper, so this is a tie between them.": FAIL (detected).
3. Note 161-2 with its type words replaced: FAIL (note has no type letter).
4. A French quotation without the translation marker: FAIL (detected).

## 9. Checks run (`python -X utf8 -I`, from ROOT)

- `code/ch16/assemble.py`: identical to the file; PASS.
- `code/ch16/xref_check.py`: PASS (31 notes with 31 distinct markers; 265 citations, 116 distinct; 57 citations of (16.1) to (16.60), all equations of 16.1; 19 numbers out of order; joins 0 to 6).
- `code/ch16/symbol_scan.py`: 0 undeclared uses; PASS.
- `code/ch16/problems.py`: 37 checks of the solutions; PASS.
- `code/ch16/units.py` and `code/ch16/ep161_numbers.py` to `ep166_numbers.py`: PASS (each, rerun at the end).

## 10. End matter

`<!-- HAND-WRITTEN END MATTER START -->` to `<!-- HAND-WRITTEN END MATTER END -->` holds: "Notation of the chapter" (N1 rules, N2 symbols, N3 values that conflict, N4 uncertainty, N5 numbering, N6 symbols that the sections add), "Not found" (6 items, one per section), "Problems" 16.1 to 16.6 with parts (a) to (d), and "Solutions", which `problems.py` recomputes (the weekdays of the dates in the problems are checked too). The end matter was written once and is kept by the script from the existing file. The source of the end matter at the first write was a scratch file outside the project (`--kept`); the file `chapter16.md` is now the only copy.

## 11. For the main session (files that this stage did not change)

1. `EVIDENCE.md`: the leaf rule of `Proc. RSE` 2 is leaf = page - 263, not page - 259 (the frame note [^160-1] and the EVIDENCE.md line that carries the older rule).
2. `LIVES.md` and chapter 17: the peerage of Thomson was gazetted 23 February, not "1 Jan. 1892" (the year 1892 is not on the page of Thompson read; it rests on the weekdays only).
3. Chapter 17, four rows: Thompson pp. 97, 133, 184 and 220 were read on page images in chapter 16; the rows say "OCR" or machine text.
4. `LEDGER.md` and the plan against the chapter text (N3 holds each pair): (a) 132.95 and 132.58 (tests with Regnault's pressures) against the 132.80 of the table of this book; (b) Table III "up to 12.5 per cent" against 10.98; (c) the issue date of the abstract, 19 March, against "not before Monday 30 April 1849"; (d) the density .036869 "at 0 deg" against 100 deg.
5. The frame (item 16.308, "reprint not reached"; item 16.306, "32 and 30 years"): outdated; the chapter text has the corrected wording (section 2, ep165 and ep166, items 5 and 6).

## 12. Doubts and open items

- The sections were checked by script (anchors, notes, letters, joins, numbers by the saved code) and read in slices at the places of the edits. A reading of each section at proof stage is not done.
- The year 1892 of the peerage, the "February 1850" of the *Phil. Mag.* footnote against the sitting of 21 January 1850, and the two dates of the permission of 1881 (268 days apart) stay open ("Not found").
- The reading of .2713 as the part of the heat turned into work is the book's reading and is marked as such.
- The 12-word repeated runs of section 6 stay by the rule of ch13 to ch15.
- The solutions use the data of the problems, not measurements: they are computations, not claims about the past.
- Join 6 (16.6 to chapter 17) is a statement by this chapter; chapter 17 was not read in this stage.
