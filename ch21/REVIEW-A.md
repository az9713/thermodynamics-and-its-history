# Chapter 21 - Stage V-A review (reviewer A)

Date: 2026-12-14. Scope: `ch21/chapter21.md` (about 106,000 words, 137 notes, 14 images), `chapter21.html`, ASSEMBLY.md, FIGURES.md, img/MANIFEST.md, AGENT-REPORTS.md, BRIEF.md, CH21-FRAME.md, CH21-PLAN.md, `code/ch21/`.
Rule: review only. I did not edit `chapter21.md`. I wrote this file only.

**Verdict: PASS after 2 blocking fixes (B1, B2).** Both fixes are small text edits. No number, date, quotation or proof step that I checked is wrong in a way that changes a conclusion.
Counts: blocking 2; non-blocking 15; checked and correct: all quotations, tables and date counts listed in sections 3 and 5.

## 0. Method

1. I read `PIPELINE.md`, `HANDOFF.md` lines 1-75 and `ch20/REVIEW-A.md` (the model of form).
2. I read the whole body of `chapter21.md` in order: head, 21.1 to 21.9, N1 to N6, Not found, Problems, Solutions.
3. I read 30 notes, spread over 21.1 to 21.9 (section 8).
4. I read 22 page images one at a time (section 5). I fetched Google scan VQOrAAAAIAAJ for the Italian print.
5. I recomputed every date, weekday and day count of 21.7 to 21.9 in one script (`dchk.py`, scratch). All 76 checks passed. I recomputed the 9 solutions that I could do by hand. All are correct.
6. I read the real end of `ch20/chapter20.md` (lines 1290-1311) and the Clausius p. 367 sentence (line 127). I read `CHAPTER-LIST.md` lines 326-355 for chapter 22.
7. I started no server. I used no subagent.

## 1. Results and proofs (emphasis list)

| Check | Result |
|---|---|
| Premises named at each proof step | PASS. Examples: 21.382 names P1, P2, P3 and gaps G1 to G4; 21.383 names the three pairs and says "coincidence, not proof"; 21.499 names P1 to P3; 21.502 names Premise 1 and 2 and says the move from mean of v squared to mean of v is not proved. |
| General claim proved or marked not proved | PASS. The law of atoms (It. p. 328) is stated in the print and not demonstrated; N4 and Not found item 2 say so. 21.505 and 21.488 mark "forgotten" and "learned from Piria" as not proved. |
| Number called "printed" read on the image | PASS. Meyer p. 33: all 13 rows, the 13 decimal counts (4,3,2,3,5,2,2,2,4,2,1,2,2) and the selenium D = 164,7 match the image. Revue p. 727 digit: the image shows a blurred "1b"; the chapter gives both readings (15 and 16). |
| Non-English quotation matches letter by letter, with a translation by this book | PASS on every passage I compared (section 5). Two points on translation consistency: N1, N2. |
| Relations: source, quote, D/R/H label; citation is not a tie; no priority verdict | PASS. 21.375, 21.378, 21.379, 21.380 give dates and sentences and no verdict. Pavesi, Piria, Meyer, Wurtz, Couper are labelled D, R or SEC. |
| Working-file words | PASS. Only "program" appears (74 hits). See N8, N9. |
| Copyrighted secondary book cited without a page read | FAIL in one place. See B2. |
| Join to chapter 20 | PASS. The head of ch21 matches the end of ch20 and the Clausius p. 367 sentence. |
| Join to chapter 22 | PASS. The last paragraph of 21.9 (speeds of molecules, Maxwell 1859, friction of gases) matches `CHAPTER-LIST.md` for chapter 22. |
| Claims about earlier chapters | PASS on the sample: ch10 arsenic 89 against 84.35 and ch10 anchors, ch12 date, ch20 Clausius. |
| Image rule (maker died before 1956, or a print before 1900 with page; no CC licence, no CC0, no Gallica or BnF) | PASS with two weak bases (N15). 14 of 14 images are prints before 1900 with a page, or a photograph by a maker who died in 1884. No CC licence, no CC0, no Gallica or BnF item. |
| Note reference that a reader can follow in the HTML | FAIL in one place. See B1. |

## 2. Known items from ASSEMBLY.md (not repeated as findings)

xref_check PASS, symbol_scan PASS, problems.py 72 checks PASS, render_check PASS (0 wide, 0 MathJax errors, 0 bad images, 14 images). The HTML has 137 footnotes and 140 references. The visible footnote number is a running number (1 to 137). The md ids (217-2) differ from it. That is by design (N5).

## 3. Measured findings

1. Couper note, Comptes rendus 46 pp. 1157 and 1158: the quotations of 21.361 to 21.365 and 21.381 match the image letter by letter. The two formulae of the alcohols, the symbols nCM4, nCM4 - mM2 and the clause "m est < n" match.
2. Couper, Annales 53 p. 478: steps 1 to 3 of 21.382 match. The paper says "plus bas" for the development on oxygen. This confirms gap G3.
3. Kekulé reply, Comptes rendus 47 p. 379: the quotations match. The digit in the bracket of Kekulé's own formula looks like a small 4 with a thin stroke; the chapter states both readings (4 and 1) and the count 2n+2.
4. Revue germanique 11 p. 729: the 12 countries in the chapter's order, the sentences on Weltzien, Bunsen, Kekulé "de Gand" and "Une discussion assez vive" match.
5. Meyer p. 33: the table matches. Selenium: 28.943 x 5.68 = 164.40 against the printed 164.7. The chapter's FLAG is correct. The other 12 rows are inside the rounding range.
6. Day counts: 76 of 76 correct (dates, weekdays, intervals, ages). Solutions 21.1 to 21.9 that I redid by hand are correct.

## 4. Scripts

I did not rerun `code/ch21/` scripts that write files. I recomputed the dates of 21.7 to 21.9 in my own scratch script. The values agree with the chapter.

## 5. Page images compared

| Page | Used for | Result |
|---|---|---|
| Italian print It. pp. 321 to 332, 339, 343, 346, 347, 353 (Google VQOrAAAAIAAJ) | 21.1 to 21.4 tables and quotes | match |
| Comptes rendus 46 p. 1157, p. 1158 | 21.361 to 21.365, 21.381 | match |
| Comptes rendus 47 p. 379 | 21.368, 21.384 | match; digit doubt stated |
| Annales 53 p. 478 | 21.382 | match |
| Revue germanique 11 p. 727 | 21.421, 21.422 | match; day digit blurred ("1b") |
| Revue germanique 11 p. 729 | 21.424 | match |
| Meyer 1864 p. 33 | 21.499 | match |

Not seen on an image by me: Revue pp. 726, 728, 730 to 732; Moniteur pp. 984 to 986; Chemical News p. 226; Annales pp. 469, 473, 477, 479, 483; Meyer pp. 24, 29, 42, 52, 106, 145; the memoir of 1883 pp. 50 to 56 and 72; Wurtz p. 231; Faraday p. 941 to 955; the Kekulé papers (Zenodo returned 403).

## 6. Blocking defects

**B1. Wrong note reference in 21.7 "Situation" (md line 894).**
Text: "The letters of the prints are written in the book's plain form (note 2).[^217-2]". In the HTML, printed note 2 is note 210-2 (the lives of Cannizzaro and Couper). The intended note 217-2 is printed 81. A reader who goes to note 2 reads the wrong note. N5 says every reference to a note names the section and the first words, or the printed number.
Fix: replace
`(note 2).[^217-2]`
with
`(see the note of this section that begins "The letters of the print").[^217-2]`
Do not use a number. The printed numbers move when a note is added.

**B2. Copyrighted secondary books quoted or cited with no page and no statement of how they were read (21.430 and note 218-12; 21.431 and note 218-13; 21.373 and note 217-19).**
(a) 21.430 quotes Gordin (2018, "chapter 1") in 3 sentences and Pisarzhevsky (in Russian) in 1 sentence, inside quotation marks. Note 218-12 says the letter of Mendeleev "was not seen" and the two books are "SEC". The chapter gives no page and does not say if it read the book, a preview or a web excerpt. 21.431 takes the number "150" from "Gordin's quotation of Mendeleev". (b) Note 217-19 cites "Benfey 2004" for dates of Couper's life with no page.
Rule broken: no copyrighted secondary book is cited without a page read.
Fix (choose one, in this order of preference): (1) read the page, then add "p. N" and "read as printed page / read in a preview" to 21.430, 21.431 and note 218-12; (2) if no page can be read, delete the two quotation marks blocks and write: "Two modern books report that the letter of Mendeleev gives the vote as unanimous (none against) and as one hand against; this book did not read the letter or the pages of those books." Keep "150" only as "a number that a later book attributes to the letter". For Benfey, add the page or delete the name and keep "Anschütz 1909".

## 7. Non-blocking findings

**N1. One word, two translations (STE and N1 rule 1).** "signalée" is "signalled" in 21.363, 21.366 and 21.368, and "pointed out" in 21.375 (two places) and in the 21.7 Consequence. Fix: write "signalled" in 21.375 and in the Consequence of 21.7.

**N2. Typos.** 21.370: "Wurtz is a author of 1869"; 21.494: "by a author". Fix: "an author" in both.

**N3. Uncertain digit quoted as clean text.** The Situation of 21.8 (md line 987), the Consequence of 21.7 (line 981) and 21.421 quote "le 15 juin dernier" as the print. The image shows a blurred digit. Fix: quote the print as "adressée le 1? juin dernier" and add "(15 or 16 June, 21.421)". Fig. 21.3 caption already does this.

**N4. N1 rule 11 names the wrong object.** It says "the digit 4 or 1 in the date of a letter of Kekulé". The doubt is a digit in the bracket of Kekulé's formula in his reply of 1858 (21.368). The digit 1 of "12th" in the letter of Cannizzaro (note 211-2) is a different case and is settled. Fix: "the digit 4 or 1 in the bracket of the formula of Kekulé's reply of 1858 (21.368)".

**N5. 21.381: the print and the reading do not agree on the alcohols.** The print gives "les alcools" as examples of the first type nCM4. For ethyl alcohol the print's drawn formula has 6 units (OH, H2, H3) and n = 2; 4n - 2m = 6 with m = 1 is the second form in the reading of Kekulé's reply. Fix: add to the Gap of 21.381: "The print lists the alcohols as examples of the first type. For ethyl alcohol the drawn formula has 6 units, which is 4n - 2m with n = 2 and m = 1, the second type in this reading. This book does not decide if the print is consistent."

**N6. Three rounding slips in 21.499.** 28.943 x 5.54 = 160.344, so write 160.34 and not 160.35. The rounding range of selenium starts at 164.25 and not 164.26. The range of mercury starts at 203.32 and not 203.33. No conclusion changes.

**N7. Stray "program ()" in the note on the 92 rows in 21.2 (HTML).** A code comment lost its name. Fix: fill the name of the program of the section, or delete "program ()". (Location by section label; I did not reread the exact line after the context change.)

**N8. N1 rule 8 refers to a code tag that a reader cannot see.** The tag `<!-- code: ... -->` is an HTML comment. Fix: write "Every calculation is made by a script kept with the book, in `code/ch21/`" and remove the tag text.

**N9. "program section n" and "computed by the program" in the visible text (21.374, 21.435, many notes).** A reader has no way to open it. Same convention in ch20. Fix (book-wide): name the file once in N1 ("the programs are in `code/ch21/`") and keep "the program of this section" in the text.

**N10. 21.124 "draws from it".** 3 of the 14 rows of hydrogen compounds are not in the table of 34. Fix: write "draws 11 of its 14 rows from it; 3 rows are not in the table of 34".

**N11. 21.131 zinc: the Gap omits one sentence of It. p. 347.** The print says "Ciò è una conseguenza necessaria ... due atomi d'idrogeno". Fix: add it to the Gap with the translation by this book.

**N12. 21.131: the reconciliation of "tutti questi metalli" is the book's own reading.** Fix: add the label [H] before the reconciliation sentence.

**N13. 21.192: "same atomic weight" for iron.** The wording is stronger than the print. Fix: write "the same weight on the scale of the table" and give the page.

**N14. 21.129: "head of its first column".** The head is on the third column. Fix: "head of its third column".

**N15. Two image bases are weaker than the others.** Fig. 21.6 (Lothar Meyer, photograph by "W. Hornung, Tübingen, 1883"): the link between the Tübingen studio and the photographer Wilhelm Hornung (1834 to 1884) rests on Wikidata and a Commons category. Fig. 21.1 (Kekulé portrait): the Commons file rests on the uploader's tag, and N3 lists two dates (about 1856 or 1862). Both are public domain on either date (maker died before 1956, or a photograph before 1900). Fix: keep both. Add to the captions one sentence: "If the link or the date is wrong, the item stays public domain because the print or photograph is older than 1900." Remove the portraits if the user wants zero doubt.

## 8. Sample of notes read (30)

211-2, 211-7, 211-14, 212-3, 212-9, 213-2, 213-8, 214-4, 214-10, 215-3, 215-8, 216-2, 216-6, 216-11, 217-2, 217-3, 217-7, 217-12, 217-16, 218-4, 218-6, 218-9, 218-11, 218-16, 218-17, 219-7, 219-10, 219-12, 219-13, 219-19.
All 30 give page, type (D, R, SEC, IMG, OCR) and a gap. Faults: 217-2 (target of B1), 218-12 and 217-19 (B2). The others are correct.

## 9. What I did not do

- I did not open the Kekulé papers on an image (Zenodo 403). Their quotations in 21.6 stand on my reading of the chapter text and its notes only.
- I did not read on an image: Revue pp. 726, 728, 730 to 732; Moniteur; Chemical News; Annales pp. 469, 473, 477, 479, 483; Meyer pp. 24, 29, 42, 52, 106, 145; memoir of 1883; Wurtz p. 231; Faraday Lecture.
- I did not rerun the writing scripts in `code/ch21/`. I did not rebuild the HTML.
- I did not reread the exact md lines for N7, N10 to N14 after the context change. The fix text is by section label.
- I did not check the 18 numbers out of order of N5 one by one.
