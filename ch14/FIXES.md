# Chapter 14: repair after reviews A and B (2026-12-13)

Reviewed state: `ch14/chapter14.md` of commit f6f57d8 (1981 lines). Every edit was found by its text, not by its line number; each old text was checked to occur the expected number of times (30 replacements in `chapter14.md`, each once, all counts as expected) before any replacement was written. Review A (P4, PASS, 0 blocking, N1 to N9) and review B (FAIL, 7 blocking, B1 to B7) were applied together. Nothing is committed. `code/ch14/assemble.py` was never run. Line endings (LF) are kept.

**Scope limit.** Written: `ch14/chapter14.md`, `ch14/chapter14.html` (rebuilt by `build_html.py`), `ch14/FIGURES.md` (the caption source of Figs. 14.7 and 14.12 and one note), `ch14/FIXES.md`. The drafts `ep141.md` to `ep1410.md` and `code/ch14/assemble.py` were not changed. `assemble.py` holds the old wording in its `asub`/`usub` substitutions (for example lines 266 and 267 for the sentence on 24,663 and 25,125). If the chapter is built again from the drafts, the repairs below are lost; the main session must carry them into the drafts and `assemble.py` first.

## Blocking defects (review B): 7 of 7 fixed

| Id | Defect | Change |
|---|---|---|
| B1 | Series 4 mean written 1,3650; page 73 of Regnault, t. 21 prints 1,36650 | "(1,3650 on 1 + 100α)" is now "(1,3665 on 1 + 100α)" in 14.2. |
| B2 | A priority in print written as a tie (14.10) | Now: "the link between them is in print only, as a priority of 1841 to 1844 that 14.2 and 14.4 set out; it is a citation, not a personal tie." |
| B3 | 7 May 1845 written as the day Thomson left Paris (14.4) | Now: "222 days after about 7 May 1845, the day that Thomson's letters give for the end of his stay". The count 222 is unchanged (7 May to 15 December 1845). |
| B4 | "fixed numbers", "added" as names of the writing plan, 5 places (14.1, 14.2, 14.3, 14.5, 14.6) | The 5 sentences are as the review gives them: "state the results of the section", "the further results", "the proofs and the further results". |
| B5 | Editor notes "must be checked before print" in the captions of Figs. 14.7 and 14.12 | Sentence of Fig. 14.7 deleted. For Fig. 14.12 the text now says "the licence of the file is public domain, as the Commons record states" (`img/MANIFEST.md` line 34: Public domain, PD Old; Crémière died 1872). The same change is made in the caption source `ch14/FIGURES.md` (the caption lines of both figures, and the note 3 line that said the name must be checked), so a rerun of `add_figures.py` does not undo it. |
| B6 | References to an earlier version of the book, 6 places | Line 699 (14.4, "compared before this section was written") now "was read". The 299,48 note (N3) now "the rounding 299,48 is also possible". "of an earlier record" and "(row 4 alone was noted before the recomputation of this book)" deleted from N3 "Steam". N3 "Dates": "where the sitting is cited as p. 127 and the name is printed "V. Regnault"" (the earlier "F. Regnault" claim is no longer in the text). Line 974: see below. |
| B7 | "Block of numbers" and "reserved" in the header of the notation table (N5) | Header is now `| Section | Place, years | Equation numbers of the section | Numbers used |`. The rows below hold only ranges; no other change needed. |

### B6 at (14.290): the source of 24,663 and 25,125

The two values come from `LEDGER.md` lines 17959 and 17960 (section "Steam: table of numbers of the main results (steam report 7.1)": "18746,07 mm = 24,663 atm", "19097,04 mm = 25,125 atm"). The same two numbers stand in `EVIDENCE.md` lines 50707 and 50708 (step 6 steam report, table 5.5, whose column 3 is headed "Atmospheres (agent's division by 760)": 24,66325 and 25,12505). They are not printed in Regnault. They are a division by 760 made by the source-search agent, and it is wrong: 18746,07/760 = 24,6659 and 19097,04/760 = 25,1277. (The third row of that table, 20926,40/760 = 27,53474, is right.) The ledger table then lists them in its "Printed" column with the label IMG, which is the cause of the error: p. 626 has no atmosphere column (the chapter says so). The sentence at (14.290) now reads: "The values 24,663 and 25,125 are 0,003 lower than these and are not printed on p. 626. They come from a division by 760 that does not agree with the division above. This book has no page on which those two numbers stand, so they are not a conflict in the print." `units.py` lines 336 and 337 test the numbers and were not changed.

## Non-blocking items: applied

- A-N1 (14.116): "which is 0,000505 with the printed logarithms (the two-point $c$ of (14.114) gives 0,000504)". Checked: 2 x 2,52222e-8 x 10^4 = 5,04444e-4.
- A-N3 (14.209, Watt's row 4): "1177,78 gives 636,54" and "0,56 from the centigrade value". Checked: (1177,778 - 32) x 5/9 = 636,543; 637,1 - 636,543 = 0,557. `ep145_numbers.py` §B does not print this value; no script changed.
- A-N4 (14.426): "Carnot's, 195 of 3920, is 0,0497; the first is 4,7 per cent above the second". `ep148_numbers.py` line 62 asserts the direction "0,0521 is 4.7 per cent above 0,0497".
- A-N5 (14.506): header now "print's $m=1{,}3945$ against it, per cent of that $m$".
- A-N6 (14.505): "the derivative of $\ln E$ with respect to $\ln m$ is $-1/(m-1)=-2{,}535$, and with respect to $\ln V_0$ it is $-2/(m-1)=-5{,}070$". Checked: E is proportional to m/(m-1) (the rectangle of (14.499) gives E from $c_p-c_v=c(1-1/m)$), so $d\ln E/d\ln m=-1/(m-1)$; with respect to $m$ itself it is $-1/(m(m-1))=-1{,}818$, as review A says.
- A-N7 (note 140-1): "leaf = page + 34 for pp. 3 to 209; + 36 for pp. 237 to 427; + 38 for pp. 539 to 767; each tested on the pages that the notes name". The ranges come from the leaves that the notes of the chapter give: p. 13 leaf 47, p. 154 leaf 188, p. 192 leaf 226, pp. 208 and 209 leaves 242 and 243 (+34); p. 237 leaf 273, p. 239 leaf 275, pp. 300 and 312 leaves 336 and 348, pp. 326 to 328 leaves 362 to 364, p. 420 leaf 456 (+36, note 147-2 and the p. 420 image of review A); pp. 539 and 540 leaves 577 and 578, pp. 596 to 639 (+38). Pages 210 to 236 and 428 to 538 are not tested; the text says so by naming only the tested ranges.
- A-N9 (N1 rule 2): "...and in the model of (14.44); in Layer 2 of (14.499) it is $T=t+1/\alpha$ with the print's $\alpha$". The model of (14.44) also uses $T$ with 273.15; the rule said "only in a comparison", so both places are now named.
- B-N1 (14.4, Thompson vol. 1 pp. 122 to 123): the label now says that the page image of p. 122, which carries the sentence on Biot, was read, and that p. 123 is OCR. I did not open the page myself; the label follows review B section 2.1.
- B-N3 (14.10): "Thomson worked in Regnault's laboratory from 15 March to about 7 May 1845".
- B-N4 (flags): "printed-arithmetic flag" is "printed error of arithmetic"; "flag A27" and "flag A26" deleted from note 141-7 (the numbers stay).
- B-N7 (N1 rule 10): the sentence no longer shows a code mark that the converter dropped; it says "carries, in the source file, a code reference beside the number (for example "code/ch14/units.py §n")".

## Non-blocking items: not applied

- A-N2 ((14.100), line 413: 0,0473 g against 0,0477 g in review A). `ep143_numbers.py` line 88 asserts 0,0473 within 2e-4; review A's 0,0477 differs by 4e-4, which is outside that tolerance, so the two computations use different data or rounding. I could not tell which holds without the data of the control. Not changed. The ratio (4.8 parts per million) and the factor 2.9 do not change on either value.
- A-N8 (row alpha = 0,003665 of (14.505): -0,5941 against -0,5942): review A says no fix is needed; `ep149_numbers.py` line 156 asserts -0,5941 within 5e-4.
- B-N2 (the Bernard photograph is in `img/MANIFEST.md` and not in the text): either a new sentence in 14.8 or 14.10 or the removal of the file from the manifest. Both are the user's choice (PIPELINE W4 says to use every image once; the rule of this book is not to delete a file without a decision). Not changed.
- B-N5 (line 43, "The chapter holds more dates than these 23."): review B says keep or delete. Kept; it is the end of a figure caption and says what the figure leaves out.
- B-N6 (line 616: a worked count with a saved-code remark): optional, no error. Not changed.
- B-N8, B-N9, B-N11: review B says no change.
- B-N10 (the joint memoir of Joule and Thomson is not in the "Not found" list): it is. Item 10 ends "the memoir of Joule and Thomson and any reply to p. 678 of tome 3 (§14.10)", and doubt 11 of note 1410-3 says the same. No change.

## Scripts

All run with `python -X utf8 -I` from ROOT. No check script was changed: no number that a script tests changed (the two corrected numbers, 1,3665 and 636,54 with 0,56, are not tested by a script; `ep142_numbers.py` and `ep145_numbers.py` do not hold them).

PASS: `xref_check.py` (31 numbers out of order, information), `symbol_scan.py` (0 undeclared), `problems.py` (61 checks), `units.py` (279 checks), `figures.py` (156 assertions), `ep141_numbers.py` to `ep1410_numbers.py` (10 scripts), `ch14_modern_values.py`. Then in order: `add_links.py` (0 new links), `add_figures.py` (0 inserted, 12 figures, 5 drawn, 11 of 11 photographs and scans), `break_wide.py` (0 broken), `build_html.py` (`ch14/chapter14.html`, 678 327 bytes, 2752 math items), `render_check.py` (it starts its own `http.server` on port 8814, keeps its handle and stops only that process): PASS, 0 wide blocks, 0 MathJax errors, 0 bad images, 16 images, 12 figures.

## Grep after the repair (`chapter14.md` and `chapter14.html`, same counts)

| Text | Count |
|---|---|
| "must be checked" | 0 |
| "Block of numbers" | 0 |
| "fixed numbers", "earlier record", "earlier note", "earlier computation" | 0 each |
| "reserved" | 3 (the body of 14.8, "Not found" item 8 and note 148-3: "the reserved memoirs" of the volume of 1862, a plain historical sense, not a working name) |
| "of this book" | 37 (all are the plain sense: "the work of this book", "a computation of this book", "chapter 17 of this book", or the sentence on the CC BY-NC scan; none refers to an earlier version) |

## Doubts

- Line 95 and line 504 still say "The record of this book has no report" and "is not in the record". These are plain uses (the documents that this book read); review B did not name them.
- The sentence that explains 24,663 and 25,125 says they "come from a division by 760 that does not agree with the division above". The proof is in `EVIDENCE.md` line 50694 (column "agent's division by 760") and `LEDGER.md` 17959 and 17960; I did not look at the page of Regnault again. The chapter already says that p. 626 prints no atmosphere column.
- The note 140-1 offsets for pages 210 to 236 and 428 to 538 are untested; the note now names only the tested ranges.
- B-N1 follows review B on the page image of p. 122 of Thompson; I did not open it.
- The join to chapter 15 stays provisional (review B D5).