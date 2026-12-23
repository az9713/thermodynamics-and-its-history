# Review B of chapter 9 (reviewer V-B, independent)

Files read: `ch09/chapter09.md` (commit ad3067e; read in full except the 130 notes, of which about 45 were read), `ch09/BRIEF.md`, `ch09/FIGURES.md`, `ch09/img/MANIFEST.md`, `ch09/ASSEMBLY.md` (first 40 lines), the end of `ch08/chapter08.md` (§8.9, lines 855 to 865), `PIPELINE.md` (rules, stage V, W1b), `BOOK-DESIGN.md` Part 2, `ch08/REVIEW-B.md` (form).
Sources used: `EVIDENCE.md` PART 14 (grep of lines 34329 to 37230), `LEDGER.md` and `LIVES.md` (grep), archive.org page images (W. C. Henry 1854 p. 96, leaf 119; Dalton 1808 p. 220, leaf 236; Dalton, Memoirs vol. 5 p. 525, leaf 562; Dalton, Memoirs 2nd series vol. 1 p. 287, leaf 313), the live Commons wikitext of the 7 Commons files, the archive.org metadata of `b33286206_0001` and `illustratedcatal00anna`, the Library of Congress record 2002721982.
Method: I reran the 14 scripts of `code/ch09` that write nothing (`xref_check`, `symbol_scan`, `problems`, `units`, `ep91_numbers` to `ep99_numbers`, `ep910_numbers`): all print PASS. `git status` shows no change after the runs. I checked the weekday of 56 dates of the form "Weekday D Month YYYY" and 7 dates of the form "D Month YYYY was a Weekday" by Python: 0 errors. I recomputed by hand or by Python about 40 numbers (see section 2). I did not run `assemble.py`, `add_figures.py` or any script that writes.

## 1. Verdicts

| Axis | Score (0 to 4) | Reason |
|---|---|---|
| E evidence | 3 | Quotes and numbers agree with the page images and with PART 14 where I checked. One quotation has no named speaker and is called a "note" (B3). Two images do not meet the licence rule (B1, B2). |
| T ties | 3 | Ties are dated, typed and quoted (Davy 10 Jan. 1804; Thomson 13 Nov. 1809; Davy 15 Nov. 1809; Dalton in Paris, July 1822). The tie of Davy's words of 1811 is not shown as Davy's (B3). |
| L lives | 3 | Dalton and Gay-Lussac have dated marks. "Setback: none" is the entry for both at their first marks; the setbacks are later in the chapter (the refusal of 1810, the stroke of 1844). |
| W weave | 3 | People and science are in the same sections. The chapter does not state at its end what it found about its own question (N3). |
| O order | 4 | Forward uses carry the flag "(defined in §9.9)" or "(defined in §9.8)". Notation, units and problems agree with the text. |
| Reader surface | 2 | Working-process words in about 20 places (B6). One closing sentence misstates the chapter's own question (B5). One head number disagrees with the body (B4). |

Verdict: FAIL. Blocking defects: 6 (B1 to B6). Each fix is a text replacement. No section needs a rewrite.

## 2. Axis E checks

Usual stories tested against the text.

| Story | What the chapter does | Result |
|---|---|---|
| Dalton's atomic theory came from gas mixing (diffusion, absorption), or from chemistry (multiple proportions) | Does not decide. §9.7 says that no document found gives the way the numbers of the notebook table (6 Sept. 1803) or of p. 287 were obtained, that the notebook date is not shown to be the date of the table, and that "atom" is not on pp. 271 to 287. §9.8 gives Thomson's account of 26 Aug. 1804 as type R. It does not name the two accounts (Thomson 1830, Roscoe and Harden 1896) as rival origins (N1). | Pass, with N1 |
| "Dalton's law of partial pressures" | Says in the head and in note N1 rule 4 that the words are not Dalton's. Quotes p. 544: "that part of the atmospheric pressure which the fluid A sustains". | Pass |
| "Dalton's table of 1803" / "first table" | Separates the notebook table (14 entries, 6 Sept. 1803, notebook p. 248) from p. 287 of 1805 (21 entries; I counted 21 on the page image of leaf 313: Hydrogen 1 to Olefiant gas 5.3, as printed in §9.7). The page has no "First" and no date. 747 days from 21 Oct. 1803 to 6 Nov. 1805: agrees with Python. | Pass |
| "Charles's law" | Quotes Gay-Lussac 1802 p. 157 word for word (agrees with PART 14, line 34745): Charles had noticed the same property "depuis 15 ans" and had not published. Says no text of Charles was found and that the sentence is a judgement in print, not a tie. Uses "Charles's law" only in the sentence that refuses it. The caption of Fig. 9.10 says the print shows 1 Dec. 1783 and not this observation. | Pass |
| Henry's law, priority of Henry or Dalton | Quotes each man crediting the other (Henry p. 33 and p. 274; Dalton pp. 279, 280, 281; the "dicovered [sic]" quote agrees with PART 14, line 35322). Says each credits the other, gives no date of a first thought, and makes no claim of priority. Does not use the phrase "Henry's law". | Pass |
| Gay-Lussac against Dalton (equal expansion) | The two papers do not name each other (checked: PART 14 line 34357). Dalton 1808 p. 9 "immediately succeeding" is quoted as Dalton's statement of the order, with no claim of priority. The comparison of the two rates (9.140) is labelled [comparison by this book] with its assumption. 6539/6280 = 1.0412: agrees. | Pass |
| The "blue pigment" in Dalton's eyes; "Gough dissuaded"; "Joule learned precision from Dalton"; "Davy and Gay-Lussac quarrelled"; "the dinner of 26 Dec. 1809" | Each is refused in the head or in the section. | Pass |

Quotations and numbers checked on page images:

| Item | Place | Result |
|---|---|---|
| "Now I have found by former experiments that a change of 50° in temperature effects a change of 1/10 nearly, in the capacity or bulk of air" and "about 50° of cold ... something more than 50° of heat" | Dalton 1800 p. 525 (leaf 562) | Agrees |
| Table of 21 entries, the figure of each | Dalton 1805 p. 287 (leaf 313) | Agrees (21 of 21) |
| p. 220: 28 and 42; 21 + 7 and 35 + 7; 75 and 25 per cent; 83.3 and 16.7; "for potash 17, and for soda, 26 parts in 100, and the smallest 13 and 19" | Dalton 1808 p. 220 (leaf 236) | Agrees. The figure is 26 on the image, as the chapter reads it. |
| Davy to Dalton, 15 Nov. 1809, "I shall be very glad to hear your new views of the atomic system ..." | W. C. Henry p. 96 (leaf 119) | Agrees |
| "I am, however, obliged to dissent from most of them ..." | W. C. Henry p. 96 | The words agree. The chapter does not say that they are Davy's (B3). |
| 21 Oct. 1803 to 6 Nov. 1805; 12 Nov. 1802 to 28 Jan. 1803; 28 Jan. to 21 Oct. 1803; 23 Dec. 1802 to 21 Oct. 1803; 21 June 1849 to 9 May 1850; 27 July 1844 to 21 June 1849 | Python | 747, 77, 266, 302, 322, 1790: all agree. July 1804 gives 597 to 627 days after 12 Nov. 1802: agrees. |
| Ages and day counts of §9.4 (35 y 1 m 25 d; 23 y 4 m 25 d; 23 y 1 m 25 d) | by hand | Agree |
| (9.123): Z = 157/(r - 1) - 23; 1547, 1573.4, 460.08; (9.123a) exponents 3/(q+2) and 3/q | by hand | Agree |
| (9.190b): 21/57 = 7/19, 21/93 = 7/31, N = 36(1 + x) | by hand | Agree |
| (9.191): 21 x 1.85 = 38.85; 14.245/126.945 = 11.22 per cent; 0.1075 and 0.1406 | by hand | Agree |
| Table of (9.290) to (9.293): 7 of 9; 10 of 13 entries with zero outside; the 4 falls of the order of print on p. 287 | by hand | Agree |
| Problems 9.7 and 9.8 and their Solutions | by hand | Agree |

I could not match every quotation of the 130 notes. About 45 notes were read.

Image licence check (W1b: public domain only; no CC BY, BY-SA, BY-NC, CC0; no jstor-* scan; no Gallica/BnF file; no file public domain only in the US; Google scans and Wellcome archive.org scans with the Public Domain Mark are allowed). The Commons wikitext was read live.

| Image | Basis today | Result |
|---|---|---|
| Fig. 9.1 left: Worthington engraving, `Dalton_John_desk.jpg` | Commons tag `{{PD-US}}` only; the Commons page warns that the file "might not be in the public domain outside of the United States" | FAIL (B1) |
| Fig. 9.1 right: Joseph William Allen, Harris Manchester College | `{{PD-Art|PD-old-auto-expired|deathyear=1852}}` | Pass |
| Fig. 9.3: Eaglesfield, Popular Science Monthly 1903, `PSM_V63_D285_John_dalton_birthplace.png` | Commons tag `{{PD-US}}` only | FAIL (B2) |
| Fig. 9.7: Gay-Lussac lithograph, `Gaylussac.jpg` | `{{PD-Art|PD-old-100-1923}}`; source chemistryland.com; no Gallica, BnF, jstor or Wellcome word in the description | Pass |
| Fig. 9.10: Charles and Robert print, Library of Congress | "No known restrictions on publication" (LoC record read live) | Pass |
| Fig. 9.13 left: Thomson, anonymous | `{{PD-old}}` | Pass |
| Fig. 9.13 right: Thomson, Annan photograph of Gilbert painting | `{{PD-scan}}`; the work is a photograph of a painting in a catalogue of 1868 (archive.org date 1868); the basis by age is not stated in the caption | Pass, with N4 |
| Fig. 9.14: Men of Science 1807-8, NPG 1075 | `{{PD-Art|PD-old-100}}` | Pass |
| Fig. 9.15: Appleton 1884 balloon | Science History Institute, Public Domain Mark 1.0 | Pass |
| Fig. 9.16: Plate 4, `b33286206_0001` leaf 243 | archive.org rights field: Public Domain Mark; contributor and sponsor Wellcome Library; no jstor item, no non-commercial notice | Pass (allowed class) |

No jstor-* image, no Gallica/BnF file, no CC BY, BY-SA, BY-NC or CC0 file is used. The manifest and the captions say so, and I found no contrary tag. The caption of each image agrees with its manifest entry, with two points: the manifest of the Dalton engraving gives "1823" and the caption correctly gives no year; the manifest names no holder of the Gay-Lussac lithograph other than chemistryland.com and the caption gives the same.

## 3. Blocking defects

### B1. Fig. 9.1 left: the file is public domain only in the US (lines 15 to 19; `ch09/img/MANIFEST.md` lines 13 to 20; `ch09/FIGURES.md` lines 16 to 22)

The Commons wikitext of `Dalton_John_desk.jpg` carries `{{PD-US}}` and no other public-domain tag. The caption itself says "the Commons licence tag is the US tag (PD-US), so the file may not be public domain in every country". The rule of PIPELINE W1b and the task rule say: no file public domain only in the US. The Allen painting at the right has a worldwide tag and stays.

Fix: remove the engraving from Fig. 9.1 and keep the painting. In `chapter09.md`:

Old (line 15): `Fig. 9.1 shows two portraits of John Dalton, the person of the chapter.`
New: `Fig. 9.1 shows a portrait of John Dalton, the person of the chapter.`

Old (line 18, the first `<img>` tag, whole): `<img src="img/dalton-worthington-allen-1895.jpg" alt="Black and white engraving of a seated man with round spectacles and a finger at his temple, a glass jar with an apparatus on a stand at the left and a sheet with rows of small circles on a table" style="flex:0.753">`
New: (empty; keep the second `<img>` tag of the painting)

Old (line 19, caption): `Left: an engraving, the frontispiece of Roscoe, <em>John Dalton and the Rise of Modern Chemistry</em> (1895), by W. H. Worthington after Joseph Allen (the Commons credit); the Commons record dates the file 1895 and gives no date for the engraving, so no year is given here for it; the Commons licence tag is the US tag (PD-US), so the file may not be public domain in every country (<a href="https://commons.wikimedia.org/wiki/File:Dalton_John_desk.jpg">Wikimedia Commons</a>, public domain). Right: an oil portrait`
New: `An oil portrait`

Old (line 19): `Seen by eye: both show a seated man`
New: `Seen by eye: a seated man`

Old (line 19): `a sheet with small circles on a table at the left. The pair is one composition and not two views of the man; the book did not establish which of the two follows the other. The circles on the sheet were not read,`
New: `a sheet with small circles on a table at the left. The circles on the sheet were not read,`

Old (line 19): `Neither image shows the years 1800 to 1808 that the chapter reads. The Wellcome Collection copies of the engraving carry a CC BY licence and were not used.`
New: `The image shows none of the years 1800 to 1808 that the chapter reads.`

Also: delete the entry of `dalton-worthington-allen-1895.jpg` from `ch09/img/MANIFEST.md` (section A) and list it under "Not used" with the reason "Commons tag PD-US only"; remove `img/dalton-worthington-allen-1895.jpg ;;` and its alt text from the `img-dalton-portraits` entry of `ch09/FIGURES.md`, and apply the same caption changes there (the figure plan feeds `add_figures.py`).

### B2. Fig. 9.3: the file is public domain only in the US (lines 106 to 111; manifest lines 92 to 99; FIGURES.md lines 32 to 38)

The Commons wikitext of `PSM_V63_D285_John_dalton_birthplace.png` carries `{{PD-US}}` only. The caption says "public domain, PD-US". The same rule applies. The manifest says no other picture of Eaglesfield is public domain (the Geograph files are CC BY-SA), so no replacement exists in the record.

Fix: remove the figure.

Old (line 106, one line): `Fig. 9.3 shows a photograph of 1903 of the house at Eaglesfield that a magazine names as the birthplace of Dalton.`
New: (empty)

Old (lines 108 to 111): the whole block from `<figure id="img-eaglesfield" class="fig gallery">` to its closing `</figure>`.
New: (empty)

Also remove `### img-eaglesfield` from `ch09/FIGURES.md` and move the file to "Not used" in the manifest. The figures after it take the numbers by order of appearance (the `{n}` mechanism of `add_figures.py`); the body text names figures only in the lead sentences, so no cross reference needs a change. Check with `render_check.py` after the repair.

### B3. The words of Davy of 1811 have no named speaker and are called a "note" (line 1397; note `[^99-11]`, line 1906)

On the page image of W. C. Henry p. 96 the page head is "SIR H. DAVY'S OBJECTIONS", and the text reads: "In the year 1811 Davy thus expressed his matured objections to the doctrines of Dalton: 'I shall enter no further at present into an examination of the opinions, results, and conclusions of my learned friend; I am, however, obliged to dissent from most of them, and to protest against the interpretations that he has been pleased to make of my experiments; and I trust to his judgment and candour for a correction of his views. ....... It is impossible not to admire the ingenuity and talent with which Mr. Dalton has arranged, combined, weighed, measured and figured his atoms; but it is not, I conceive, on any speculations upon the ultimate particles of matter, that the true theory of definite proportions must ultimately rest.'" The footnote is "Phil. Trans. 1811, p. 17, note". The chapter prints the words with no speaker ("W. C. Henry prints a note that he dates 1811"), so a reader cannot tell who dissents or from whom. The words are not in PART 14, `LEDGER.md` or `LIVES.md` by my grep; they were taken from the page image. They are the one printed objection of Davy to Dalton in the chapter, and the chapter's own account of the tie of Davy and Dalton (§9.8, §9.9, §9.10) needs them.

Old (line 1397): `On the same page W. C. Henry prints a note that he dates 1811 and that he draws from the *Philosophical Transactions* of 1811 (p. 17, note; the original not opened): "I am, however, obliged to dissent from most of them,`
New: `On the same page W. C. Henry prints words of Davy of 1811 with the reference "Phil. Trans. 1811, p. 17, note" (the volume of 1811 was not opened; Henry's page is read on the image). Henry introduces them with "In the year 1811 Davy thus expressed his matured objections to the doctrines of Dalton". Davy writes of Dalton: "I am, however, obliged to dissent from most of them,`

Old (note `[^99-11]`, line 1906): `The letter is Type D, and the note of 1811 is Type D at second hand: Henry cites "Phil. Trans. 1811, p. 17, note", and that page was not opened.`
New: `The letter is Type D. The words of 1811 are Davy's, in print, and are Type D at second hand: Henry introduces them with "In the year 1811 Davy thus expressed his matured objections to the doctrines of Dalton" and cites "Phil. Trans. 1811, p. 17, note"; that page was not opened. They are a judgement in print and not a tie event.`

Also in note `[^99-11]` change `and the note of 1811: W. C. Henry 1854, p. 96` to `and the words of Davy of 1811: W. C. Henry 1854, p. 96`.

### B4. Head: "103 flags" for §9.3 against 90 in the section (lines 32 and 68)

The body of §9.3 (lines 550 and 554) says: 90 flags in this section, 13 more in later sections, 103 in the chapter. Problem 9.3(c) and Solution 9.3(c) give 90. The head bullet for 9.3 and the row of the table of results give 103 for §9.3.

Old (line 32): `103 differences between a printed number and its recomputation`
New: `90 differences between a printed number and its recomputation (103 in the chapter)`

Old (line 68): `the 103 flags;`
New: `the 90 flags of this section;`

### B5. Closing sentence of §9.10 states a question that chapter 9 did not begin with (line 1465)

The question of the chapter is "Why do gases mix, and what do the mixing rules say about the particles?" (line 24). "Heat or motion" is the question that chapter 8 handed on (§8.9, line 861 of chapter 8). The last sentence says that "the question with which chapter 9 began, heat or motion", is closed "only to the extent that its last person ... is a pupil". This is wrong in its first clause, and "closed to the extent" is a rhetorical phrase with no measured content.

Old: `The question with which chapter 9 began, heat or motion, is closed here only to the extent that its last person in this chapter is a pupil whose own work is not in it.`
New: `The question that chapter 8 handed on, heat or motion, is not answered in this chapter. The one document of this chapter that touches it is Reynolds's report of Dalton's lessons to Joule, which ended on 18 Apr. 1837 (type H); Chapter 15 takes up Joule's own work.`

### B6. Working-process words in the body and the notes (about 20 places)

The reader surface may carry ids such as `9:L-E9-1`. It may not carry words about how the chapter was made ("not opened again for this section", "the record of this section", "the first list of symbols", "fixed before the sections were written", "the lesson of chapters 6 to 8", "a search of the texts of chapters 1 to 8 found"). `xref_check.py` does not test these phrases. The same class was blocking in chapter 8 (B3). Plain statements that a source was not consulted ("was not opened", "OCR; page image not seen") are not in this class and are listed in N6.

Replace as follows (line numbers are of `chapter09.md`):

1. Line 53. Old: `and the pages of Crawford were not opened again.` New: `and the pages of Crawford are not cited at first hand here.`
2. Line 56. Old: `The pages of those authors were not opened again.` New: `The pages of those authors are not cited at first hand here.`
3. Line 538. Old: `were not opened again for this section.[^93-13]` New: `are not cited at first hand here.[^93-13]`
4. Line 669. Old: `were not opened for this section.[^94-9]` New: `are not cited at first hand here.[^94-9]`
5. Line 1000. Old: `; a search of the texts of chapters 1 to 8 found no use of them.` New: `.`
6. Line 1240. Old: `It is the date to which the book reckons, because chapter 10 starts from it.` New: `It is the date of the memoir with which chapter 10 begins.`
7. Line 1463. Old: `The record of this section is a list of dated acts and has no result of an experiment.` New: `This section is a list of dated acts and has no result of an experiment.` And old: `What the record did not have is as follows:` New: `What this section does not have is as follows:`
8. Line 1480. Old: `**Symbols that were not kept.** The first list of symbols was $T$ (degrees Fahrenheit), $w$ (relative weight), $z$ (the zero of heat), $e$ (the increase of 100 parts between ice and boiling water, Gay-Lussac's 37.50), $j$, $\eta$, $\xi$, $\omega$, $\theta$, $\mathcal W$, $\mathcal T$, $\mathcal B$. Each clashes with an earlier chapter or has a different meaning there:` New: `**Letters not used for these quantities.** The chapter does not use $T$ for degrees Fahrenheit, $w$ for relative weight, $z$ for the zero of heat, $e$ for the increase of 100 parts between ice and boiling water (Gay-Lussac's 37.50), or $j$, $\eta$, $\xi$, $\omega$, $\theta$, $\mathcal W$, $\mathcal T$, $\mathcal B$. Each has a different meaning in an earlier chapter:` Also in the same paragraph, old: `A search of the texts of chapters 1 to 8 found no use of $\mathcal D$, $\mathcal P$, $\mathcal S$, $\mathcal H$ or $\mathcal L$;` New: `Chapters 1 to 8 do not use $\mathcal D$, $\mathcal P$, $\mathcal S$, $\mathcal H$ or $\mathcal L$;`
9. Line 1554. Old: `**Rule of the chapter (the lesson of chapters 6 to 8):**` New: `**Rule of the chapter:**`
10. Line 1575. Old: `Each section has a block of numbers that was fixed before the sections were written, and a number keeps its place in the block; it is not moved to follow the order of the text.` New: `Each section has its own block of numbers, and a number keeps its place in the block; it is not moved to follow the order of the text.`
11. Note `[^92-2]` (line 1714). Old: `Law XX, the rule of the quarterly meeting, was not read again for this section; the statement` New: `Law XX is the rule of the quarterly meeting; the statement`
12. Note `[^93-10]` (line 1756). Old: `page images (IMG) read earlier in the chapter and not opened again for this section.` New: `page images (IMG).`
13. Note `[^93-11]` (line 1758). Old: `page image (IMG), not opened again for this section.` New: `page image (IMG).`
14. Note `[^93-12]` (line 1760). Old: `page images (IMG), not opened again for this section.` New: `page images (IMG).`
15. Note `[^93-13]` (line 1762). Old: `their pages were not opened for this section, so that no reading label applies to them here` New: `their pages are not cited at first hand here, so that no reading label applies to them`
16. Note `[^94-9]` (line 1782). Old: `and were not opened again.` New: `and are not cited at first hand here.`
17. Note on §9.4 (line 1796). Old: `(as read in §9.1; not opened again)` New: `(as read in §9.1)`
18. Note (line 1886). Old: `that row first took the date from the text of the scan, and the page image was read for this section.` New: `the date printed here is read from the page image and not from the text of the scan.`
19. Note (line 1896). Old: `were read from the image of the plate for this section;` New: `were read from the image of the plate;`
20. Note (line 1928). Old: `they were not opened again here.` New: `they are not cited at first hand here.`

The note ids of items 11 to 20 are: `[^92-2]`, `[^93-10]`, `[^93-11]`, `[^93-12]`, `[^93-13]`, `[^94-9]`, `[^94-16]` (item 17), `[^99-1]` (item 18), `[^99-6]` (item 19) and `[^910-8]` (item 20); I checked them against the line numbers. Apply by the Old text, which is unique on its line.

## 4. Joins

| Join | Result |
|---|---|
| End of chapter 8 §8.9 to the head and §9.1 | Consistent. Chapter 8 (lines 861 to 865) hands on the question "heat or motion", the person Davy, and the object (a rise of temperature by a mechanical act), and says "Chapter 9 begins in 1800, before this section ends". The head and §9.1 begin in June 1800, name the same three things, give the two dates (Davy's preface of 25 June 1800, which chapter 8 gives as "June 25th, 1800" at its note 89-3; Dalton's reading of 27 June 1800, a Friday: checked) and the one person, and say that no document ties Dalton to Rumford. Joule's lessons of 1834 to 1837 and the date 21 June 1849 agree with chapter 8. Chapter 8 §8.9 says the "tie" to Joule is type H; chapter 9 §9.10 treats it as type H. |
| §9.1 to §9.2 | One author, one place. 462 days: agrees. |
| §9.3 to §9.4 | The table with 30 inches at 212 F. Agrees. |
| §9.4 to §9.5 | The cube conjecture and principle 1. Agrees. |
| §9.5 to §9.6 | The reading order is stated and broken on purpose, with the day counts (36, 266 and 302 days: agree). |
| §9.6 to §9.7 | Page 286 and the table of p. 287. Agrees. |
| §9.9 to §9.10 | Dalton and Gay-Lussac as two persons named together; the visit of July 1822. Agrees. |
| End of §9.10 to chapter 10 | The last sentence is wrong (B5). The hand-over of the weights and of the combining volumes (31 Dec. 1808, a Saturday: checked) is correct. |

## 5. Non-blocking items

- N1. The chapter does not say what the two usual accounts of the origin of the atomic theory are (Thomson 1830 and 1831 on the chemical route; Roscoe and Harden 1896 on the gas route) and does not say that it decides neither. Add one sentence at the end of §9.7: "Two later accounts give a path to the weights of 1805 and 1808, one from the analyses of gases and one from the absorption of gases; this book decides between them by no document."
- N2. §9.3 (line 550) says 13 of the 103 flags are in later sections (8 from Henry's table, 4 from the absorption tables, 1 from the diffusion tubes). §9.5 and §9.6 do not list them ("the recomputation finds no flag in these two tables", §9.5; the nine values of $q$ "are inside their boxes", §9.6). A reader cannot recompute 13 from the text. List them or drop the parenthesis. This is axis P, for review A.
- N3. The chapter states its question at the head and never states at the end what it found. The §9.9 head says that the question "is not asked again". Add a short paragraph at the end of §9.9 or §9.10 with the measured facts that bear on it: diffusion to 1.2 per cent in 900 minutes (9.200), the cube rule within 3.1 per cent for 3 of 6 gases (9.250), 17 of 17 sums on the plate with no derivation (9.376).
- N4. Fig. 9.13 right carries the Commons tag `{{PD-scan}}` only. The basis by age is: a photograph in a catalogue of 1868 (archive.org date) of a painting by Gilbert, who died in 1866. Say this in the caption.
- N5. Fig. 9.1 right: the manifest line 29 and the caption agree. No change needed.
- N6. "was not opened", "not opened for this section" and "(OCR; page image not seen)" stand in about 35 other places. They state what was consulted, as in chapter 8, and I did not block them. A reader may ask why "this section" is in the sentence.
- N7. Item 7 of "Not found" lists the heading of p. 290 ("tertiary" against "ternary") as a not-found item, then says that the image of the page settles it. Move it to §9.8, where it is already said.
- N8. Chapter 8 Fig. 8.3 (Woburn, Boston Public Library, Commons `{{PD-US}}`) is in the same class as B1 and B2 of this review. I did not touch chapter 8. The main session should check it.
- N9. In the head, the "Results that the chapter proves" table gives the number blocks "(9.1) to (9.11)", "(9.30) to (9.41)", "(9.60) to (9.90)" and so on. The numbers jump by blocks and 20 numbers stand out of order (N5 of the chapter lists them). This is stated and the check passes. A reader may find it hard; renumbering is a larger change than a repair pass should make.

## 6. What I did not do

- I did not read the 130 notes line by line (about 45 read) and did not compare every quotation with a page image (7 quotations on 4 page images, plus PART 14 for 6 more).
- I did not read §9.3 body (lines 386 to 557) and §9.2 body from (9.31) on, apart from the numbers of its summary and the flag count. The scripts print PASS for them.
- I did not open Thomson, History of Chemistry vol. 2 p. 289, Gay-Lussac 1802 (Notre Dame PDF), Henry's Phil. Trans. paper, or the 1805 volume pp. 244 to 286 on page images. I used PART 14 for them.
- I did not test the Commons pages of the images for names of holders as I did for the Kellerhoven page of chapter 8. I read the licence tags and the description text for Gallica, BnF, jstor and Wellcome words.
- I did not edit any file except this one. I did not touch `REVIEW-A.md`. I did not commit.

## 7. Report

Chapter 9, review B: verdict FAIL, 6 blocking defects. Every fix is a text replacement given above with exact Old and New text.
- B1: Fig. 9.1 left (Worthington engraving) is public domain only in the US (`{{PD-US}}`); remove it, keep the Allen painting.
- B2: Fig. 9.3 (Eaglesfield, Popular Science Monthly 1903) is public domain only in the US (`{{PD-US}}`); remove the figure.
- B3: Davy's words of 1811 (W. C. Henry p. 96) are printed with no speaker and called a "note"; name Davy.
- B4: the head gives 103 flags for §9.3; the section has 90.
- B5: the last sentence of §9.10 gives the wrong question for chapter 9.
- B6: working-process words in about 20 places (not opened again for this section; the record of this section; the first list of symbols; fixed before the sections were written; and others).

The four usual stories (table of 1803, Charles's law, Henry's law, Gay-Lussac against Dalton) and the "partial pressure" story pass. The origin of the atomic theory is not decided, which is correct, but the two accounts are not named (N1). The 14 scripts print PASS. The weekdays of 63 dates are right. The join with the end of chapter 8 is consistent. Scores: E 3, T 3, L 3, W 3, O 4, reader surface 2.
