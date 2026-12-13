# Chapter 16 review, reviewer V-B: axes E, T, L, W, O

Scope. Reviewer V-B, alone, no subagent. I read `ch16/chapter16.md` (1128 lines) in full, in parts of at most 300 lines. I read `PIPELINE.md`, `HANDOFF.md` lines 1 to 75, `ch16/BRIEF.md`, `ch16/img/MANIFEST.md`, the captions of all 23 figures, the end of `ch15/chapter15.md` (lines 1140 to 1172) for the join, and the tie parts of `LEDGER.md` (T-V1 to T-V17) and `LIVES.md`. I did not read `ch16/REVIEW-A.md`. I did not read `ASSEMBLY.md` line by line or the whole of `EVIDENCE.md` PART 21. I wrote no other file in ROOT. Scratch scripts and downloaded page images are in `~\AppData\Local\Temp\claude\s\ch16rb\` and in `%TEMP%`. I started one server (`python -m http.server 8826`, PID 5488) for the render check and stopped it by that PID; `Get-Process -Id 5488` then finds no process.

## 1 Verdict

| Axis | Score now | Score after the fixes in section 5 | Note |
|---|---|---|---|
| E, claims with source, place and label | 4 | 4 | 35 distinct weekday phrases right; 32 day counts, ages and spans recomputed, 0 differ, except one count with no source (B1). 12 quotes and numbers compared, 9 page images viewed: all agree. One line says that a table is "typed in a saved file" (B2). |
| T, ties | 4 | 4 | Section 16.7 states "A citation is not a tie" and lists each act with source, quote and label. Two rows (Maxwell, Rankine) are citations and should say so (N6). No place calls a citation or a printed dispute a tie. |
| L, lives | 4 | 4 | Birth, death, family, posts and works of William and James Thomson are present with dates. Gordon, Forbes, Regnault, Clapeyron and Joule are given in the amount that the chapter needs; "Not found" lists the missing portraits. |
| W, links and joins | 3 | 4 | `xref_check.py`, `symbol_scan.py`, `problems.py` PASS (section 2). Render check PASS. The join with chapter 15 holds. Working-file wording stays in 9 notes and 4 other places (B3 to B7). One picture is public domain in the US only (B8). |
| O, uses, notation, problems | 4 | 4 | Notation N1 to N6, Problems and Solutions present; `problems.py` PASS. Small items in N4 and N5. |

Verdict: **FAIL**, 8 blocking defects (B1 to B8). B1 to B7 are wording fixes in `chapter16.md` (and the same text in `chapter16.html` after rebuild). B8 is the removal of one picture. None needs new research. After the fixes the verdict is PASS.

## 2 What I checked

Rerun scripts (they write nothing):

- `code/ch16/xref_check.py`: PASS.
- `code/ch16/symbol_scan.py`: PASS.
- `code/ch16/problems.py`: PASS.
- `code/ch16/render_check.py` with `RENDER_PORT=8826`: PASS (45 images, 23 figures, column 832, no overflow, 0 MathML errors, no bad image, 0 wide blocks).

HTML (`chapter16.html`), read by script: 45 `img` tags, 45 distinct files, all present in `img/`, all with alt text; no image file unused; 179 ids, 0 duplicate; 90 internal links, 0 broken; 28 external links, all to `archive.org`, none to jstor, Gallica or BnF; 0 raw `$$`, 0 backticks, 0 `[^` left over; 0 HTML comments in the visible text; viewport and `color-scheme` meta present. The phrase "saved code" is in the visible text 14 times (see B3 and N9).

### 2.1 Quotes and numbers against the record (12; 9 page images)

| # | Where | Quote or claim | Source | Check | Result |
|---|---|---|---|---|---|
| 1 | 16.1 | Footnote on Carnot's book, "never met with the original work" | Phil. Mag. 33 p. 313 (leaf 327) | page image | agrees |
| 2 | 16.1, 16.2 | Sentences quoted from pp. 316 and 317 of the paper of 1848 | Phil. Mag. 33 pp. 316, 317 | page images | agree |
| 3 | 16.4, line 535 | Table I, rows 1, 2, 36, 79, 100, 157, 231: 4.960, 4.946, 4.510, 4.028, 3.837, 3.451, 3.134; footnote "the actual values of mu for t = 1/2, 1 1/2 ..." | Trans. RSE 16 p. 560 (leaf 602) | page image | agrees (row 2 is on the image; see B2) |
| 4 | 16.4 | Table II sums | Trans. RSE 16 p. 561 | page image | agrees |
| 5 | 16.4, lines 640 to 644 | Fowey Consols: 125,089,000 foot-pounds; 156,556; 618 units; 253; 440; 57 1/2 per cent | Trans. RSE 16 p. 571 | page image | agrees |
| 6 | 16.5 | James Thomson's paper, first page and lines quoted | Trans. RSE 16 p. 575 | page image | agrees |
| 7 | 16.5 | Proceedings RSE 2, item 4, p. 267: title, "By Professor W. Thomson, Glasgow", 0.0135 | Proc. RSE 2 p. 267 (leaf 4) | page image | agrees |
| 8 | 16.6, lines 28 and 417 | Note of 4 Nov. 1881 on p. 105: first hundred numbers add to 135.7; "Mr William Steele ... of St Peter's College, Cambridge" | reprint p. 105 (leaf 127) | page image | agrees |
| 9 | 16.6 | Notes of Nov. 1881 on p. 106 and the formula | reprint p. 106 | page image | agrees |
| 10 | 16.3, line 405 | "I have sad intelligence to give you ... We have lost our father. He died this afternoon at two o'clock", letter of 12 January 1849 | Thompson vol. 1 p. 209 | page image | agrees. The page says the letter is to Dr King, the brother-in-law. |
| 11 | 16.3 | "Not until the end of the year 1848 did he see the book" | Thompson vol. 1 p. 133 (leaf 163) | page image | agrees |
| 12 | 16.7 | Gordon's copy: "A few months later", "I received a copy of Carnot's original work" | reprint p. 100 | page image | agrees |

Note on 10: the same page prints "Professor John Nichol" and Thomson's residence "No. 2, The College"; the chapter's use of them agrees.

### 2.2 Dates and counts

- Weekday phrases: all 35 distinct dated phrases checked by script (`wd16.py`); 0 wrong. The no-year phrases are right for the year the chapter states. 23 February 1892 is a Tuesday and 25 February a Thursday; no other year from 1890 to 1894 gives a Tuesday (line 922 states this).
- Day counts: 32 counts, ages and spans recomputed by script (`dc16.py`); all agree with the chapter, including 209 days (5 June to 31 December 1848), 268 days (10 February to 5 November 1881), 30 488 days and 83 years 5 months 21 days (26 June 1824 to 17 December 1907).
- Layer 2 numbers 372.9 and 433.7 recompute.
- One count has no source: "206 days after the sitting" (line 709). It comes from the date 15 August 1850 of a notebook entry (Thompson vol. 1 p. 223), which is not the day of issue of the *Philosophical Magazine*. See B1.
- One rounding: line 191 prints 1355.9 where the product 4.967 times 273 is 1355.99 (N1).

### 2.3 Ties (the T axis)

Section 16.7 (16.307) has the rule "A citation is not a tie". The four acts of its table each have a source, a quote and a label R or H. I checked these against `LEDGER.md` T-V1 to T-V17:

- Gordon sent a copy of Carnot's book: reprint p. 100 and Thompson p. 133 (image); the text says "No letter of Gordon was found". Correct.
- The brothers: "appended ... by his permission", two dates 268 days apart, "the book has no explanation of the two dates". Correct.
- Forbes and Thomson: the chapter says the documents read have no letter between them on the suggestion (the one printed letter, 15 August 1850, is on double stars). Agrees with T-V17.
- Faraday: "two letters of January 1850 ... the letters to Faraday are not printed, and no answer of Faraday was found." Agrees.
- Clausius: a note of 1850 that names James Thomson; no tie of Clausius with Thomson is claimed.
- Maxwell: "A tie between Thomson and Maxwell before 1851 has no document among those read." Correct. The table row still lists the act as a row of "persons / act" (N6).
- The father's letter of 10 May 1846 (line 407) has a date but no quote and no label (N3).

### 2.4 Reading labels

IMG and "machine text" labels are present on each quoted page. Where a page was read only in machine text, the chapter says so (lines 885, 887, 902 and 903 for the reprint). I found no page quoted with an IMG label that I could not match to a page image.

## 3 Joins

- Join with the end of `ch15/chapter15.md` (lines 1140 to 1172): chapter 15 ends on the letter of Saturday 30 November 1878, says that chapter 16 begins 11 135 days earlier, and lists D15.1 to D15.6 for chapter 17. Chapter 16 starts at 1848 and uses chapter 15's statement of Joule's principle in (16.306). Day count 11 135 days from 5 June 1848 to 30 November 1878 recomputes. The join holds.
- Join to chapter 17: line 933 and (16.306) name the question of Carnot's theorem when Q2 is not equal to Q1 as the question of chapter 17, and the object of chapter 18 (the formula of 1881 against Table II). Both are stated as questions, not as claims.
- Joins to chapters 13 and 14: the four C values "nach Thomson" of Clausius are said to be in chapter 13 and to be used in chapter 17 (line 19); the Regnault data of chapter 14 is cited (line 48). Links to these chapters resolve in `xref_check.py`.

## 4 Images

`img/MANIFEST.md` lists 35 kept files. The HTML has 45 `img` tags: these 35 files plus 10 drawn figures in `fig/`. Each file in `img/` is used once and none is unused. I read the licence data of the Commons files by the Commons API (extmetadata and templates), with a wait after each HTTP 429.

| Check | Result |
|---|---|
| No CC BY, CC BY-SA, CC BY-NC or CC0 file | None found in the files I could read. |
| No `jstor-*` item, no Gallica or BnF file | None. All 28 external links are `archive.org`. |
| No file that is public domain in the US only | **One file fails**: `thomson-age22-psm-1908.png`. Its templates are `PD-US`, `PD-US/en`, `PD-US/layout`, `SDC-PD-US` only (PD by publication date in the US). See B8. |
| Public domain by age or by mark, other files | Forbes calotype `PD-old-100`; Dickinson portrait `PD-Art`, `PD-old-X-expired`; Jeens engraving `PD-old-100`; Loggan engraving `PD-Art`, `PD-old-X-expired`; Watson Gordon portrait `PD-Art`; Regnault (Zeno) `PD-Art-Zeno`; Regnault, Primi elementi `PD-old-70-expired`; Joule ETH halftone `PD-old-70`; Joule NLW `PD-old-100`; Collier `PD-Art`, `PD-old-X-expired`; Carnot by Boilly `PD-old-100`. The papers are 1848 to 1910 prints. |
| Reused files (checked in chapters 13 to 17) | Not re-checked one by one: `thomson-glasgow-1860s`, `glasgow-college-1870`, `edinburgh-royal-institution-1829`, `regnault-amaury-duval`, `regnault-cremiere`, `clapeyron`, `carnot`, the Joule ETH engraving and PSM 1874 engraving, Joule Alfred Brothers. The Commons search for four of these (Clapeyron, Crémière, Joule ETH engraving, Joule PSM engraving, UGSP00039 portrait) returned no hit by my queries, so I could not read the template. They rest on the manifests of chapters 13 to 17. |
| Each caption carries its caveat in plain words | Yes. Each caption states the identity basis (file title, library caption), the doubtful date (Clapeyron "after 1839"; Thomson "[1852]"; Jeens "1876, not about 1865"), the Collier life-plus-70 caveat, the Google-scan note ("a request and not a licence"), and what the image does not show. |
| Working-file wording in captions | Yes, in 4 captions: see N7. |

Three images I looked at on the page: the Fowey Consols page (Trans. RSE p. 571), reprint p. 105, and Thompson p. 209. All three are the pages that the chapter quotes.

Doubts on images (not defects): the Collier portrait is public domain where the term is life plus 70 years, and not where it is life plus 100 years until 2035 (stated in the caption; the W1b rule is "public domain by age"); the Zeno Regnault pictures name Regnault as the author of a photograph of about 1851 on the Commons file only.

## 5 Blocking defects

Each defect gives the line in `chapter16.md`. The same change goes into `chapter16.html` on rebuild.

**B1. Line 709. A day count with no source.**

| | Text |
|---|---|
| Old | `... in August 1850, 206 days after the sitting<!-- code: code/ch16/ep165_numbers.py §A -->, with a footnote ...` |
| New | `... in August 1850; the day of issue is not printed, and 1 to 31 August is 192 to 222 days after the sitting<!-- code: code/ch16/ep165_numbers.py §A -->, with a footnote ...` |

Reason: 206 days is 21 January to 15 August 1850. 15 August is the date of a notebook entry (Thompson vol. 1 p. 223), not the day of issue. 21 January to 1 August is 192 days; to 31 August it is 222 days. Change the check `aug15` and A4 in `code/ch16/ep165_numbers.py` (lines 74 and 79) to these two counts.

**B2. Line 535. The text says a table is typed in a saved file.**

| | Text |
|---|---|
| Old | `The rows are typed in a saved file<!-- code: code/ch16/step6-checks/account/table1.csv -->; row 2, which is 4.946, is from that file.` |
| New | `Row 2, which is 4.946, is also read on the image of p. 560.` |

Reason: I checked row 2 on the image of p. 560: it is 4.946.

**B3. Lines 958 and 1050. The reader is told to look for a reference that the reader cannot see.** The references are HTML comments. They do not appear in the page.

| | Text |
|---|---|
| Old (958, rule 9) | `Every calculation of the chapter is printed with a reference to the saved code beside the number, or with the name of the saved code that the section adds.` |
| New | `Every calculation of the chapter is checked by a script that is kept with the book. The scripts are not printed in the chapter.` |
| Old (1050) | `Every number of the solutions is recomputed by saved code for the problems; the code also checks that the number stands in this text.` |
| New | `Every number of the solutions is recomputed by a script that is kept with the book; the script also checks that the number stands in this text.` |

**B4. Line 1101 (note 164-2). Visible working paths and working-file wording.**

| | Text |
|---|---|
| Old | `[^164-2]: Tables I and II. Files: `code/ch16/step6-checks/account/table1.csv` and `table2.csv` (231 rows each; typed from the images of pp. 560 and 561 in an earlier check of this chapter; in this section the rows 1, 36, 79, 100, 157, 231 of Table I and 21 rows of Table II, including 122 to 124, 131 to 134 and 145 to 147, were checked on the images, and all agree with the files). Other checks used: the saved code ..., the saved code ... and the saved code ...; and the saved code ..., which runs the saved code ... and counts its checks. Type D for the printed rows.` |
| New | `[^164-2]: Tables I and II, each of 231 rows, from the images of pp. 560 and 561. The rows 1, 36, 79, 100, 157 and 231 of Table I and 21 rows of Table II, including 122 to 124, 131 to 134 and 145 to 147, were checked on the images, and all agree with the typed tables. The numbers are checked by scripts that are kept with the book. Type D for the printed rows.` |

(Keep the HTML comments with the script names where they are; they do not show.)

**B5. Notes 164-5 (line 1107), 162-2 (line 1087), 165-1 (line 1111) and 166-1 (line 1121). Working-file wording.**

| Line | Old | New |
|---|---|---|
| 1107 | `read on the image in an earlier check of this chapter; p. 243 is machine text). In this section neither page was opened again.` | `read on the image; p. 243 is machine text).` |
| 1087 | `Number checks:<!-- ... -->, and the saved code <!-- ... --> for the earlier tests (Type D for the printed numbers, the tests and the percentages are the book's).` | `The numbers are checked by scripts that are kept with the book (Type D for the printed numbers; the tests and the percentages are the book's).` |
| 1111 | `... (84 checks).` | delete ` (84 checks)` and write `The numbers are checked by a script that is kept with the book.` |
| 1121 | `Number checks: <!-- ... --> (45 checks).` | `The numbers are checked by a script that is kept with the book.` |

**B6. Lines 19 and 933. A German phrase with no English translation.** The phrase "nach Thomson" is quoted twice. Lines 91, 111, 334, 349, 377, 672 and 833 do give "translation by this book" for other quotes, so the rule is known.

| Line | Old | New |
|---|---|---|
| 19 | `the four C "nach Thomson" of chapter 17` | `the four C "nach Thomson" (translation by this book: "after Thomson") of chapter 17` |
| 933 | `the four values of $C$ that Clausius prints "nach Thomson" at 35.5°, ...` | `the four values of $C$ that Clausius prints "nach Thomson" (translation by this book: "after Thomson") at 35.5°, ...` |

**B7. Notes 1067 to 1127. Ledger row ids and tie numbers in the visible notes.** Chapter 15 has no such ids (0 matches of "Row ids"). Chapter 16 prints them in notes at lines 1067, 1077, 1085, 1091, 1093, 1099, 1105, 1111, 1113, 1115, 1117, 1119, 1121 and 1125. They are names in a working file (`16:L-F16-1`, `16:A16-20`, `16:L-S16-9`, `16:T26`, `16:T-V8`, `T-V9`, `T-V10`, `T-V17`, `13:L-K13-13`). The reader has no such file.

Rule for the fix: delete every sentence that begins "Row ids:" and every phrase that names a row or a tie number. Exact changes:

| Line | Old | New |
|---|---|---|
| 1067 | `Row ids: `16:L-S16-1` to `16:L-S16-12`, `16:A16-1` to `16:A16-22` (no "L-" in these ids), `16:L-F16-1` to `16:L-F16-15`, `16:L-V16-1` to `16:L-V16-30`.` | (delete) |
| 1077, 1085, 1091, 1093, 1099, 1121 | the sentence `Row ids: ...` | (delete) |
| 1105 | `(rows `13:L-K13-13` and `13:L-K13-14`)` | (delete) |
| 1111 | `the lines of p. 575 are quoted from rows `16:L-F16-1` and `16:L-F16-2`)` and `Row ids: `16:L-F16-1` to `16:L-F16-6`; the tie of the brothers is `16:L-F16-2`; the sentence on the experiment `16:L-F16-3`; the footnote on heat `16:L-F16-4`; the 4.97 `16:L-F16-5`; the formula `16:L-F16-6`.` | `the lines of p. 575 are quoted from the page.` and (delete the second) |
| 1113 | `Row ids: `16:L-F16-7` to `16:L-F16-11`; the "predicted" sentence ...; "now established" `16:L-F16-11`.` | (delete) |
| 1115 | `The Forbes footnote: `16:L-F16-12`; tie `T-V10`.` and `in row `16:L-F16-7` (note)` and `(`T-V17`, item h: ...)` | `The Forbes footnote is on p. 124.`; `in the note of the first page`; `(the *Life* of Forbes prints one letter of Thomson, of 15 August 1850, on double stars)` |
| 1117 | `Rows: `16:L-V16-19`; tie `T-V9`. Faraday's answers: not found (`T-V17`, item c).` | `No answer of Faraday was found.` |
| 1119 | `(reuse of chapter 13 and of row `16:L-F16-14`; ...)` and `(1851; reuse; `16:L-F16-15`; type D)` and `16:L-V16-28` | delete the row names; keep "reuse of chapter 13" as "as in chapter 13" |
| 1125 | `are read in machine text (`16:A16-20`)` | `are read in machine text` |

**B8. Fig. 16.4, picture 1. A file that is public domain in the US only.** Rule: W1b of `PIPELINE.md`, "No file that is public domain in the US only ({{PD-US}} by publication date)". The file `img/thomson-age22-psm-1908.png` (Commons "PSM V72 D191 William thomson lord kelvin at the age of twenty two") carries only `PD-US`, `PD-US/en`, `PD-US/layout`, `SDC-PD-US` among the licence templates. The photographer is unknown, so no date of death gives public domain by age. Fix: remove the picture from the figure.

| Where | Old | New |
|---|---|---|
| Line 93 | `Fig. 16.4 shows two likenesses of William Thomson from the years about the paper of 1848: a small oval photograph that a magazine gives as his portrait at the age of 22, and a half-length photograph of 1852.` | `Fig. 16.4 shows a half-length photograph of William Thomson of 1852, some years after the paper of 1848.` |
| Line 96 | the `<img src="img/thomson-age22-psm-1908.png" ...>` tag | (delete the tag) |
| Line 97 (caption) | `William Thomson, in the order of the files. (1) A small oval photograph ... the image itself has no name. (2) A half-length photograph, seated, ...` | `William Thomson. A half-length photograph, seated, ...` (delete part (1) and the label "(2)") |
| Line 97, last sentence | `the two pictures show him some years before and after that day.` | `the picture shows him some years after that day.` |
| `img/` and `img/MANIFEST.md` | file and row 28 | delete the file; move the row to "Rejected" with the reason "public domain in the US only (PD-US)" |
| `FIGURES.md` lines 41 to 44 | the two-file entry | one file: `img/thomson-portrait-1852-thompson1910-leaf269.jpg` |

After the fix the HTML has 44 `img` tags, and `render_check.py` and `xref_check.py` must run again.

## 6 Non-blocking items

- **N1. Line 191.** `1355.9` should be `1356.0` (4.967 times 273 is 1355.99; `ep161_numbers.py` line 206 checks 1356.0).
- **N2. Lines 417, 676, 684.** The label `[measured finding]` stands on a result that the book computes from printed numbers. Use `[comparison by this book]`.
- **N3. Line 407.** The letter of the father of 10 May 1846 has a date, no quote and no label. Add a quote and the label D, or write "not quoted here".
- **N4. Line 399.** "region without holes" should be "simply connected region" (the term is defined in Notation).
- **N5. Line 995.** The sentence that lists the out-of-order numbers and the block numbering reads as a note for the editor. Move it to the end matter or delete it.
- **N6. Lines 903 and 904.** The rows for Maxwell and Rankine are citations in notes of 1881 and not acts between two persons. Change the column "act" to "act or citation" and write "a citation, not a tie" in the two rows.
- **N7. Captions.** Delete "in the order of the files" (Figs. 16.1, 16.4, 16.9, 16.10, 16.11, 16.13, 16.16, 16.17, 16.21, 16.23); "In the source of chapter 14" (Fig. 16.11) to "In chapter 14"; "The pages are copies of the files of chapter 13" (Fig. 16.13) to "The pages are those of chapter 13"; "the chapter does not cite it" (Fig. 16.10) to "this chapter does not cite it".
- **N8. "machine text".** The phrase stands about 30 times. A reader can read it, but "text layer of the scan (OCR)" is clearer. Define it once in the Notation or in the Dates row of the head.
- **N9. "saved code".** The phrase stands at lines 48, 74, 373, 391 and 1087 in the visible text. Chapter 15 passed with the same phrase 16 times. Change to "a script that is kept with the book" when the file is next edited.
- **N10. "Life of Lord Kelvin" and "Life of William Thomson".** The two titles of Thompson's book both appear. Use the title of the 1910 book: *The Life of William Thomson*.
- **N11. Fig. 16.10 and Fig. 16.13.** The picture of Carnot's p. 38 is not cited by the chapter (said in the caption). Keep it, or cite p. 38 in 16.3.

## 7 What already works

- Every statement of a relation between persons names the act, the source and the label, and the chapter says which documents were not found (Gordon's letter, Faraday's answers, a Forbes letter on the suggestion, the Maxwell tie).
- The four dates in dispute or inferred are flagged with both dates and the source: the Proceedings page with no date (21 January 1850), the peerage year 1892 read from the weekday fit, the month of issue of the Phil. Mag. paper, the brothers' two permission dates.
- Quotes, numbers and page images agree in all 12 checks.
- The Layer 1 and Layer 2 split is kept, with a gap named at the end of each argument.
- All 23 figures have alt text, a caption with a plain-words caveat, and a lead sentence.
- The render check passes with no overflow and no MathML error.

## 8 Doubts (not blocking)

- The Commons search did not give the template of five reused files (Clapeyron photograph, Crémière carte, UGSP00039 portrait, Joule ETH engraving, Joule PSM engraving). Their licence rests on the manifests of chapters 13 to 17. A reviewer of those chapters has the evidence.
- Collier's portrait of Joule: the caption states the life-plus-70 caveat; if the W1b rule is read as "public domain in every country", replace it by one of the other five Joule pictures. The chapter does not need it.
- I did not compare the Clausius German text of 1850 or the Larmor lines against a page image. I compared 12 quotes and numbers, 9 on images, and the rest of the quotes by their agreement with the chapters I read around them; I did not check every one.
