# Review B of chapter 14 "Regnault: the numbers for steam" (reviewer V-B, independent)

Scope: axes E, T, L, W, O of BOOK-DESIGN Part 2, plus the join to chapter 13, the join to chapter 15 (provisional), the images and the reader surface. Axis P and the numbers belong to V-A (commit 6f2b963: P4, PASS). Files read: `ch14/chapter14.md` (1981 lines, read in slices; the Work subsections of 14.3 and 14.5 to 14.9 were read only in part), `ch14/chapter14.html`, `ch14/img/MANIFEST.md`, `ch13/chapter13.md` lines 1655 to 1665. Model of form: `ch13/REVIEW-B.md`.

## 1. Verdict

| Axis | Score now | Score after the fixes of section 5 | Note |
|---|---|---|---|
| E (claims with source, place and label) | 3 | 4 | One wrong number (B1). Quotations opened on page images agree with the text. |
| T (ties) | 3 | 4 | One citation written as a tie (B2); one estimated date written as a fact (B3). The rest is exact: the one personal tie, Thomson with Regnault, has letters (D) and a limit stated. |
| L (lives) | 3 | 3 | Regnault is told whole (birth 21 July 1810, 1836, setback of 1856 and 1871, death 30 November 1878). Magnus and Thomson get the part that the record holds, and the text says so. |
| W (links forward and back) | 3 | 3 | Joins work. Internal vocabulary in the notes and the figure captions (B4 to B7) lowers the reader surface. |
| O (uses, notation, problems) | 3 | 3 | Notation N1 to N6, 10 problems with solutions, units and problems scripts PASS. |
| Reader surface | 2 | 3 | 15 places with working names (section 5, B4 to B7). |

**Verdict: FAIL, 7 blocking defects.** Each has an exact old and new text in section 5. After the 7 fixes I expect PASS. No defect needs new research.

## 2. Axis E: checks

### 2.1 Quotations tested on page images (7 pages: 4 of Regnault, 3 of Thompson)

| Chapter place | Source page opened | Result |
|---|---|---|
| 14.2, series means 1,36623; 1,36633; 1,36679; 1,36650; 1,36706 and the adopted 0,003665 and 0,003670 | Regnault, *Mémoires* t. 21, p. 73 (`mmoiresdelacad21memo`, leaf 107) | Agrees. The fourth mean prints 1,36650. This is why B1 is a defect: line 229 writes 1,3650. |
| 14.2, Rudberg 0,3646 and the footnote on Magnus (read in Berlin 25 November 1841; Regnault read 13 December 1841; first oral news 12 April 1841, *Comptes rendus* t. XII, p. 661) | same volume, p. 24 (leaf 58) | Agrees with lines 99, 103 and 347. |
| 14.4, note of Regnault on the memoir of Magnus ("j'ai reçu ces jours derniers un Mémoire imprimé de M. Magnus") | *Comptes rendus* t. XVIII, p. 538 (`comptesrendusheb18acad`, leaf 552) | Agrees with line 703. |
| 14.9 and 14.10, E = 436 km 08 from m = 1,3945 | Regnault, *Relation* t. 3, p. 574 (`relationdesexpr00regngoog`, leaf 586) | Agrees: "E = ... = 436 km 08", also H = 10333, M = 1,293187, c = 0,2377, alpha = 0,00367. |
| 14.4, Thomson letters (Biot at the Académie; letter of 16 March 1845; letter of Sunday 30 March 1845 naming Izarn and "the formulas necessary for the reduction of the experiments") | Thompson 1910, vol. 1, pp. 122, 124, 128 (`lifeofwilliamtho01thomuoft`, leaf = page + 30) | Agrees. The Biot sentence is on p. 122 (see N1). |

### 2.2 Dates

`python -X utf8 -I` script in the scratch folder: 41 distinct weekday-and-date phrases (198 uses) in the chapter are all correct weekdays. 34 stated day counts all recompute (examples: 6 July 1840 to 30 November 1878 = 14 026; 6 July 1840 to 21 April 1841 = 289; 19 January 1871 to 19 January 1878 = 2557; 19 January 1878 to 14 March 1881 = 1150; 7 May 1845 to 15 December 1845 = 222; 1 April 1844 to 15 December 1845 = 623). Thomson letters: Wednesday 5 March 1845 is a Wednesday; Sunday 16 March and Sunday 30 March 1845 are Sundays.

### 2.3 Ties

- No citation is shown as a personal tie, except at line 1593 (B2).
- The one personal tie of the chapter, Thomson in Regnault's laboratory from 3 March (introduction) or 15 March (work) to about 7 May 1845, rests on Thomson's letters (type D) and Thompson 1910 (type H). The chapter says "told from one side" (line 695). Correct.
- Regnault and Carnot, Regnault and Clapeyron: "no personal tie" (line 26). Correct and stated once, early.
- Regnault and Rudberg, Regnault and Magnus: "no letter, visit or reply" (lines 97, 703). Correct.

### 2.4 Labels

Every historical claim carries a type label (D, R or H) and a reading label (IMG or OCR). 96 ledger ids in the text. The notes `[^14k-n]` (80 notes) give the mode of reading per source. HTML: 176 note links, 0 missing targets, 0 duplicate ids.

## 3. Joins

| Join | Last or first text | Test | Result |
|---|---|---|---|
| Chapter 13 to chapter 14 | `ch13/chapter13.md` 1655 to 1665 ends on the sitting of Monday 16 December 1878 and the letter of 30 November 1878; chapter 14 line 26 begins "steps back 38 years, to 1840" | named person (Regnault), dated document (30 November 1878 letter, 6 July 1840 vote), numbered result (14 026 days) | PASS. The B1 fix of the ch13 review is applied. |
| Chapter 14 to chapter 15 (provisional; `ch15` has no file yet) | line 1645: "The next chapter, chapter 15, turns back to 1842 ... Mayer and Joule"; number 436 km 08 | named persons (Mayer, Joule), dated document (1842), numbered result (436,08) | PASS. `CHAPTER-LIST.md` line 225 gives chapter 15 the years 1842, 1843 to 1850 and the persons Mayer, Joule, Helmholtz: agrees. Re-test when chapter 15 exists. |
| Between the 10 sections | each section opener names the previous section's last result | 14.1 to 14.2 (air coefficient 0,003665), 14.4 to 14.5 (623 days), 14.8 to 14.9 (Regnault's claim of 1853 and 1862) | PASS, with B3 for 14.4 to 14.5. The 10 sections read as one story: vote of 1840, air, instruments, laboratory, steam, tables, 1853 note, 1870 tome, death. |

## 4. Images

- 12 figures, 12 captions in the HTML; captions equal the md captions (0 differ). 17 `src` entries, all files exist, 0 empty `alt`.
- 11 image files, each with a section in `img/MANIFEST.md`. Licences read from the Commons API: all 11 are public domain (no CC BY, CC BY-SA, CC BY-NC or CC0; no jstor, Gallica or BnF; no US-only PD claim).
- 4 linked archive.org items carry CC BY-NC 3.0 metadata (`comptesrendusheb12acad`, `comptesrendusheb13sean`, `mmoiresdelacad21memo`, `mmoiresdelacad26memo`). They are links only. The text is 1840 to 1881; the scanned work is public domain; no file of these items is in the book. No defect.
- The Bernard photograph is in the manifest and not in the text: non-blocking (N2).
- 21 distinct external links: 10 archive.org and 11 commons.wikimedia.org.
- Figure captions 14.7 (line 667) and 14.12 (line 1599) end with a working note to the editor: B5.

## 5. Blocking defects

### B1. Wrong number: series 4 mean (line 229)

Page 73 of Regnault, t. 21 prints the fourth mean as 1,36650, that is 1,3665.

| | Text |
|---|---|
| Old | `The number 0,003665 is the mean of series 4 (1,3650 on 1 + 100α)` |
| New | `The number 0,003665 is the mean of series 4 (1,3665 on 1 + 100α)` |

### B2. A citation written as a tie (line 1593)

Magnus and Regnault never met in a document read. A priority in print is a citation relation.

| | Text |
|---|---|
| Old | `their tie is in print, in the priority of 1841 to 1844 that 14.2 and 14.4 set out.` |
| New | `the link between them is in print only, as a priority of 1841 to 1844 that 14.2 and 14.4 set out; it is a citation, not a personal tie.` |

### B3. An estimated day written as a fact (line 707)

7 May 1845 is the day Thomson says he will leave; line 713 and line 43 already say "about". Line 707 drops the caveat.

| | Text |
|---|---|
| Old | `That Monday is 222 days after Thomson left Paris and 623 days after the note on Magnus` |
| New | `That Monday is 222 days after about 7 May 1845, the day that Thomson's letters give for the end of his stay, and 623 days after the note on Magnus` |

### B4. Working names for equation numbers (lines 116, 189, 369, 723, 908)

"Fixed numbers" and "added" are names of the writing plan. A reader needs the range and the content.

| Line | Old | New |
|---|---|---|
| 116 | `Equations (14.1) to (14.8) are fixed numbers of the chapter; (14.9) to (14.12) are added, and the days come after the sensitivity because they use no equation of it.` | `Equations (14.1) to (14.8) state the results of the section; (14.9) to (14.12) are the further results, and the days come after the sensitivity because they use no equation of it.` |
| 189 | `The numbers (14.25) to (14.38) are the fixed numbers of the chapter; (14.39) to (14.45) are the proofs and added results.` | `The equations (14.25) to (14.38) state the results of the section; (14.39) to (14.45) are the proofs and the further results.` |
| 369 | `The numbers (14.85) to (14.93) are the fixed numbers of the chapter. The numbers (14.94) to (14.120) are the derivations and the added results.` | `The equations (14.85) to (14.93) state the results of the section. The equations (14.94) to (14.120) are the derivations and the further results.` |
| 723 | `The fixed numbers are (14.205) to (14.220). The proofs and added results are numbered (14.221) to (14.235).` | `The results of the section are (14.205) to (14.220). The proofs and further results are (14.221) to (14.235).` |
| 908 | `The fixed numbers are (14.285) to (14.298). The proofs and added results are numbered (14.299) to (14.308).` | `The results of the section are (14.285) to (14.298). The proofs and further results are (14.299) to (14.308).` |

### B5. Editor notes inside two figure captions (lines 667 and 1599)

The HTML repeats them (captions are equal).

| Line | Old | New |
|---|---|---|
| 667 | `The name must be checked before print.` | (delete the sentence) |
| 1599 | `the page of the museum may carry its own open-access label, which was not read, and it must be checked before print.` | `the licence of the file is public domain, as the Commons record states.` |

If the editor prefers to keep a flag, it belongs in `img/MANIFEST.md`, not in the reader's caption. For line 1599 the manifest (checked through the Commons API) already records public domain.

### B6. References to an earlier version of the book (lines 699, 974, 1693, 1695 twice, 1699)

The reader has no "earlier note", "earlier record" or "earlier computation" of this book. These are the writing history.

| Line | Old | New |
|---|---|---|
| 699 | `the page image was compared before this section was written, with the ends of some lines cut at the gutter` | `the page image was read, with the ends of some lines cut at the gutter` |
| 974 | `The two values 24,663 and 25,125 that an earlier record of this book gives for these cells are 0,003 lower and are not printed on p. 626.` | `The values 24,663 and 25,125 are 0,003 lower than these and are not printed on p. 626.` |
| 1693 | `; an earlier computation prints 299,48)` | `; the rounding 299,48 is also possible)` |
| 1695 (a) | `the atmosphere cells 24,663 and 25,125 of an earlier record against 24,666 and 25,128 by mm/760 at 224 and 225 degrees` | `the atmosphere cells 24,663 and 25,125 against 24,666 and 25,128 by mm/760 at 224 and 225 degrees` |
| 1695 (b) | `(row 4 alone was noted before the recomputation of this book)` | (delete) |
| 1699 | `where an earlier note of this book gave p. 127 and "F. Regnault"` | `where the sitting is cited as p. 127 and the name is printed "V. Regnault"` |

If the writer knows that 24,663 and 25,125 are values in a printed source, the new text of line 974 must name that source. I could not tell from the text; see doubt D3.

### B7. Planning vocabulary in the notation table (line 1728)

| | Text |
|---|---|
| Old | `\| Section \| Place, years \| Block of numbers \| Numbers used (the unused numbers of the block are reserved and are not used) \|` |
| New | `\| Section \| Place, years \| Equation numbers of the section \| Numbers used \|` |

Check the rows below it for the same note (the table rows give ranges; no other change found).

## 6. Non-blocking items

N1. Line 682 reads "(Thompson 1910, vol. 1, pp. 122 to 123, OCR; page image not seen; type D)". The page image of p. 122 was opened in this review and the Biot sentence is on it. Change the label to `IMG` for p. 122, or keep OCR for p. 123. The date "Wednesday 5 March" is Thompson's headnote, not part of the letter text.
N2. The Bernard photograph is in the manifest and not in the text. Either add a one-line mention in 14.8 or 14.10, or remove the file from the manifest.
N3. Line 31 gives Thomson at the laboratory from "Monday 3 March", line 1567 "from 15 March". Both are right (introduction, then work). Line 1567 should say "worked in the laboratory from 15 March".
N4. Line 1847 and line 99 use the word "flag" (flag A26, flag A27). These are internal ledger flags. Delete "flag A26" and "(flag A27, kept, not corrected)" and keep the numbers; line 99 "printed-arithmetic flag" can read "printed error of arithmetic".
N5. Line 43 says "The chapter holds more dates than these 23." This is a status statement. Keep or delete.
N6. Line 616 mixes a worked count with a saved-code remark; the text is correct. Optional: move the comment mark `<!-- code ... -->` after the sentence end.
N7. HTML: one visible pair of backticks (`` beside the number) in the notation list: "Every calculation of the chapter is printed with `` beside the number". The md source has a code mark that the converter dropped. Fix the md sentence to name the mark, for example "printed with a code reference after the number".
N8. HTML: 7 matches of "XXX" are the Roman numeral XXXVI in "Comptes rendus t. XXXVI". No TODO or FIXME marker is visible. No change.
N9. Line 1823: first note lists the ledger rows `14:L-S14-1 to 14:L-S14-26` and so on. Ledger ids are acceptable in notes; no change.
N10. The "Not found" list (10 items) and the Doubts note (`[^1410-3]`, 11 items) agree in content. Doubt 11 (joint memoir of Joule and Thomson) is not in the "Not found" list. Add it there for symmetry.
N11. Words that carry an impression, checked by search: `remarkable` (line 251, a quotation from Rudberg and line 1024 from Regnault) and `heroically` (lines 1591, 1610, quotations of the Académie) are quotations. No change.

## 7. What already works

- The chapter question is answered with numbers: air coefficient 0,003665 (series 4 mean), 0,003670 (series 5), 1/ 0,003665 = 272,851, the gap between Regnault's number and the older numbers.
- Every unknown date is shown as unknown with the stated alternatives (death of Magnus 4 or 5 April 1870; last blow 1873 or end of 1874; accident or fall in August 1856).
- Scripts rerun: `xref_check.py` PASS; `symbol_scan.py` PASS (0 undeclared uses); `problems.py` PASS (61 checks); `units.py` PASS (279 checks). All with `python -X utf8 -I`.
- Public-domain rule: 11 of 11 images pass.
- 10 problems with solutions; solutions recomputed by saved code.

## 8. Doubts

D1. The Work subsections of 14.3 and 14.5 to 14.9 were not read line by line. A search for working names covered the whole file; a search of the numbers rests on V-A and the scripts.
D2. I opened 4 Regnault pages and 3 Thompson pages. The chapter cites many more pages; those rest on V-A and on the reading labels in the text.
D3. B6, line 974: I do not know whether the "earlier record" values 24,663 and 25,125 come from a printed source. If they do, the sentence needs a source.
D4. The HTML was not rendered in a browser. Checks were on the file: ids, links, captions, images.
D5. The join to chapter 15 is provisional until chapter 15 exists.
