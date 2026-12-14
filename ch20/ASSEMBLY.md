# Assembly of chapter 20 (stage W3), 2026-12-14

Product: `ch20/chapter20.md`. A plain count with the HTML comments removed gives 103,527 words in all: 89,804 in the body (the head 2,205; the nine sections 83,194; the end matter 4,405) and 13,723 in the 206 notes. With the comments the count is 104,384 words (the script prints this figure). Body words per part (notes excluded; each part from its heading to the next "##" heading): head 2,205; 20.1 7,222; 20.2 5,349; 20.3 11,843; 20.4 7,609; 20.5 11,936; 20.6 8,686; 20.7 8,056; 20.8 8,728; 20.9 13,765; Notation 3,153; Not found 606; Problems 511; Solutions 135. The chapter has 10 figure blocks (Fig. 20.1 to 20.10) with 13 images, 191 code comments, 206 notes (head notes 200-1 to 200-4 and 202 section notes).

## 1. Order of work

1. `code/ch20/assemble.py` reads the head from `ch20/CH20-FRAME.md` (Part 1) and the sections from `ch20/ep201.md` to `ch20/ep209.md`. It applies 131 edits; each edit asserts that its old text occurs the stated number of times. The general rewrites that run last (working words "script", "episode", references to a program file, `[units.py ...]` tags, letter-suffixed equation numbers) assert their counts: units 21, program-part 28, "script §" 22, "scripts" 1, "script" 6, "episodes" 9, "episode" 107, "Episode" 3, renumbered letter numbers 64. The renumbering is strict: a letter number that is not in the table `RENUM` stops the run with a KeyError.
2. `chapter20.md` was made by one plain run with `--kept FILE`. The file did not exist before that run. `--force` was never used. A plain rerun prints "identical to the file" and PASS.
3. `xref_check.py`, `symbol_scan.py` and `problems.py` were made from the ch19 versions. `xref_check.py` has checks for chapter 20: the joins 0 to 9, the hand-on to chapter 21, each file of `ch20/img` placed once with a caption, the forms listed in section 3, and "Herapath" absent from chapter 19. `symbol_scan.py` reads the declared letters from the math cells of N2 and from the rows of N6 and fails on an undeclared letter (0 undeclared). `problems.py` runs 68 checks (the values of the Solutions and the weekdays of the dates of the Problems).
4. The drafts, the frame, `BRIEF.md`, `CH20-PLAN.md`, `img/MANIFEST.md` and the files of other chapters were not changed. Nothing was committed.

## 2. AGENT-REPORTS items (FIX AT ASSEMBLY) and frame errors

"Fixed" means that the assembly changed the text, a note or the head. "Left open" means that the item stays, with the reason.

ep201 and ep202
- Chapter 19 never names Herapath (CH20-PLAN line 185, CH20-FRAME line 20): fixed. The head and the Situation of 20.2 say that chapter 19 does not name him.
- CH20-FRAME line 25, chapter 18 and not chapter 19 ends on 24 April 1865: fixed. The head says that chapter 18 ends with the paper of Clausius of Monday 24 April 1865, and that section 19.10 bounds its span by the same day (19.552).
- 23 May 1820 is on p. 416 of the print and not in the head of the memoir: fixed. The head dates the memoir at p. 416.
- The print gives 6:7, 100:117, 579:679 and not 0.8528 for the ratio: fixed in 20.2 (the number 0.85280 is the book's own computation, in Problem 20.2 (d)).
- Frame title "London" for 20.2: the frame already reads "Strasbourg, Bristol and London"; fixed in the head table.
- Frame (20.75) is not used in the text: left open. The number does not occur in `chapter20.md`; N5 does not list it as a gap.
- Notes carry no ledger ids (as in chapter 19): confirmed.
- Forward references to 20.3, 20.4, 20.6, 20.7, 20.9: fixed. Each reference now names the section that reads the passage. A pointer to a part of the same section is written "part 3 below" and not "section 3 below".
- Letter-suffixed line numbers: fixed (see section 4).

ep203 and ep204
- The join from 20.2 to 20.3 and the section that reads the English print: fixed; the English print is read in 20.9 (20.504).
- The date "1 September 1845" is the end of the introduction of Waterston's memoir (p. 6) and not the date of the whole memoir: fixed. The head, 20.3 and Problem 20.3 say so.
- The speed 485 m/s of Clausius belongs to 20.6: fixed. 20.3 says "read in section 20.6", and the Solutions give 485/0.3048 = 1591.2 ft/s.
- Frame error "see 20.4" should be 20.1: fixed.

ep205
- "(5) is the force on one wall, not both" and "Krönig announces the dropped factor": fixed in 20.5 (the frame error list of the draft was followed).
- The Fortschritte XII review runs pp. 352 to 354 and contains "wo A eine Constante": confirmed.
- The notice of 28 August 1858 belongs to the Giessen Jahresbericht and not to the Fortschritte XIII: confirmed in 20.9. The issue date of 28 August 1858 (20.322 in the draft, now (20.505)) is not confirmed: left open, because only the notice on pp. 324 and 325 was read and its heading on p. 323 was not read on the image.
- Archive ids for the Fortschritte XII and XIII (notes 205-18 and 205-19): left open; no id was found in the files of this chapter.
- The page of the Abhandlungen of 1864 and the page of the sentence with "veranlassen" (draft numbers 20.323 and 20.255a): left open; the pages were not read on the image.
- Print slips "v2 = v2" (Krönig p. 318) and "=" for "-" (p. 319): confirmed as printed.
- The licence of each scan at image time: fixed; every caption carries the caveat of `img/MANIFEST.md`.

ep206 and ep207
- "S. 377 sec. 19" against the number on p. 380: confirmed. Section 19 begins on p. 377 and the number stands on p. 380.
- The print "Gastheilcheu" in the quotation of Clausius: confirmed as printed.
- The ratio of the print is gamma'/gamma and the frame has c'/c: left as in the print; 20.7 states the two symbols in N2 (rows "c, \gamma").
- 235130 as printed against 235135.75: one form in the whole chapter. The text writes "235130" for the printed number and "235135.75" for the product of the printed factors (3 x 9.80896 x 10333 x 0.7733); the earlier "235135.7" (20.1) and the value 235135.7465 were changed to the one form of two decimals. Problem 20.6 (a) and (c) recompute both.
- Note 207-23 is out of sequence (it stands before 207-22 in the draft): left as it is. The numbers of the notes are labels and not a sequence. The note is of type D with OCR.
- The year of printing of the Bonn report: left open; the report was read in machine text only.
- Cross-references to 20.4 to 20.9 and to the pages of chapters 11 and 12 for the ratios: fixed.

ep208 and ep209
- "Buijs-Ballot" is the spelling in the text; "Buys Ballot" stands only in quotation marks and in the caption of the portrait, where it repeats the file name of the manifest: fixed.
- Karlsruhe 1858: the frame's "15 to 17 Sept." is wrong. The general sessions were on 16, 18 and 22 September and Section V on 17 and 18 September. One form in the whole chapter, "16 to 22 September 1858": fixed. Chapter 21 receives this form (the hand-on of 20.9 and the head).
- The last sentence of the frame was replaced by the hand-on to chapter 21 (Cannizzaro's Sunto, 1858): confirmed in the head and in (20.509).
- Date 14 August 1858 of the second paper: confirmed by the print (p. 258) and recomputed (Problems 20.5 (b), 20.8 (a), 20.9 (b) and (c)).
- 61 lambda (p. 250) and 62 lambda (p. 251): both stand, with the page of each, and the quotient 62.035 (20.495). Not unified, as the task says.
- Optional pointer in 20.8 to the halving of the stretch by the law (5) (20.498): done. 20.8 now says that 20.9 takes the number up again and that the needed length is 2.26 x 10^-4 m, half of 4.52 x 10^-4 m.
- "Root mean square" in (20.197): kept, with the label [modern]; the paragraph says that the print has no such term.

## 3. Other repairs

- Head: the persons list, the question of the chapter and the hand-on. The head and 20.1 say that chapter 19 ends in section 19.10 with the hand-forward (19.554) and the sentence that chapter 20 takes the gas.
- Premises: the proofs of 20.9 that had no named premises (the steps of the equal-speed proof, the numbers of the law (5)) now name them (P1 to P3). The other proofs were checked in the same way by a spot read of the opening of each proof; the check is not a line-by-line audit of all 9 sections.
- Wording: "the section 20.6 read the passage" and "The sections that this episode read" were corrected; "episode" and "script" are not in the chapter (the general rewrites).
- Foreign quotations: each quotation of 25 characters or more with three or more foreign function words has "translation by this book" within 900 characters (`xref_check.py`).
- Repeated passages: the repeated quotations were collapsed to a quotation at the first place and a cross-reference at the later places.
- Euler's number is the upright $\mathrm{e}$ in all sections (`symbol_scan.py` EULER).
- N2 (table of symbols) was rewritten with the letters in math cells; N6 (letters of each section) has one row for each of the sections 20.1 to 20.9. The letter H has two meanings in 20.8 and N6 says so at (20.432).

## 4. Equation numbers with a letter

All numbers with a letter after them were renumbered to the free numbers at the end of the block of the section (the head of each block has 60 numbers; 30 numbers or more stay free):

20.4a to 20.17, 20.5a to 20.18, 20.5b to 20.19, 20.6a to 20.20, 20.9a to 20.21, 20.10a to 20.22, 20.66a/b/c to 20.77/78/79, 20.68a/b to 20.80/81, 20.121a to 20.143, 20.122a/b/c to 20.144/145/146, 20.123a/b to 20.147/148, 20.124a to 20.149, 20.181a to 20.207, 20.190a to 20.208, 20.197a to 20.209, 20.245a to 20.266, 20.248a to 20.267, 20.255a/b to 20.268/269. The frame's own example "(20.62a)" in the notation text was reworded because the form no longer occurs. The code comments of the drafts are not changed by the renumbering.

## 5. Images

13 of 13 images of `ch20/img` are placed once, in the 10 figure blocks Fig. 20.1 to 20.10, each with the caveat of `img/MANIFEST.md` in the caption (the weak provenance of the Herapath portrait, the unnamed maker of the Buys Ballot portrait, the card of ETH-Bibliothek without a date or a sitter name, the plates of Waterston as charts). `xref_check.py` fails when a file is missing or placed twice.

## 6. For the reviewer

- Herapath portrait (`herapath-portrait-1815.jpg`): the sitter, the date and the medium rest on the Commons file title and its description and on the Substack page that the manifest names; no other source was read. Review it before print.
- Clausius card of ETH-Bibliothek (`clausius-portrait-eth-c1886.jpg`): the card has no printed date and no printed name of the sitter; the date c. 1886 and the identity come from the ETH record (and the studio mark of Schafgans, Bonn). The photographer's death date was not read.
- Buys Ballot portrait (`buijs-ballot-portrait-pre1923.jpg`): the maker is unknown; the public-domain status rests on the date tag.
- 8 of the 13 image files were not viewed again after download (the manifest says so); the page numbers come from the scandata of the items.
- The plates of Waterston (Plate 1, Plate 2) are charts and are described as charts.
- Items left open in section 2: the archive ids of the Fortschritte XII and XIII (notes 205-18 and 205-19), the issue date 28 August 1858, the page of the Abhandlungen and the page of "veranlassen", the year of printing of the Bonn report, note 207-23 out of sequence, the equation number (20.75) unused.
- The numbers out of order (21) are listed in N5 and agree with `xref_check.py`.
- The Layer 2 proofs were audited for named premises by spot reads (see section 3). The code file named in each comment recomputes the numbers of its proof (all scripts of `code/ch20` print PASS); `problems.py` recomputes 68 values.
- Waterston's "6gn" against "3gn" (pp. 29 and 21) and the zero -448 against 491 are kept as flags in 20.3 and the head table of results.

## 7. Stage W4 (2026-12-14): links, figures, HTML

- Links: `code/ch20/add_links.py` (197 rules, 21 items) and `check_links.py`. N of each link is the viewer index found by MD5 match of the page image (the method of ch18). 83 (item, leaf) pairs and 94 link targets: PASS. Leaf offsets were checked on page headers (see `FIGURES.md`, section 3). The file of page numbers of `bub_gb_uHoEAAAAYAAJ` is wrong by one leaf at pp. 281 and 283 and was not used.
- Closed: note 205-18 now names `diefortschritte36gesegoog` (Fortschritte XII, leaf = page + 80); note 205-19 names `bub_gb_uHoEAAAAYAAJ` (Fortschritte XIII, leaf = page + 43). Both FIX comments are removed. Identification: the text of the machine file and the page numbers on the images.
- Closed (no change needed): the sequence of note 207-23. Its marker stands in the text between 207-10 and 207-11, as the text order requires; the definition is the last of the block. The list of "numbers out of order" in `xref_check.py` has only equation numbers, and note markers out of order are 201-13/201-7, 201-18/201-17, 202-10/202-9, 203-19/203-18, 203-20/203-17 and 207-23/207-11, all by text order.
- Left open: the issue date 28 August 1858, the page of the Abhandlungen and the page of "veranlassen", the year of printing, and the other items of section 2 that need a scan not served. Reason: no short lookup closes them.
- New fact, not applied to the text: the key of volume XII of the Fortschritte lists "Professor Dr. Helmholtz in Heidelberg. (Hm.)". This supports "Hm." = Helmholtz. The body and the notes 205-18, 716 and 746 of the text still call the key "not found". The main session may change them.
- Figures: all 13 images viewed; each matches its caption and the manifest. `FIGURES.md` written. The 8 captions with "not looked at again after it was downloaded" are stale.
- HTML: `build_html.py`, `render_check.py`, `break_wide.py` (14 wide display equations broken into lines). `chapter20.html` built; `render_check.py 8800`: PASS.
- `xref_check.py`, `symbol_scan.py`, `problems.py`: PASS. `assemble.py` was not run.
