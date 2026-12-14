# REVIEW-B, chapter 19: The theory goes back to the engine

Stage V-B. Reviewer: independent of REVIEW-A (not read). Date: 2026-12-14.
Files read: `chapter19.md` (2166 lines: head, 19.1 to 19.10 Situation and Consequence blocks, 19.2, 19.5, 19.7, 19.8 in full, all 98 notes, Notation, Not found), `img/MANIFEST.md`, `FIGURES.md`, `ASSEMBLY.md`, `BRIEF.md`, the end of `ch18/chapter18.md` (line 1710), `CH20-PLAN.md` section 10 (lines 177 to 196), the first block of `ch20/CH20-FRAME.md` (lines 1 to 26), `HANDOFF.md` lines 1 to 75.
Changed: this file only.

## 1. Verdict

**REVISE. 7 blocking defects, 8 non-blocking items.** All 7 blocking defects are small text edits. No image must be removed. No quote is wrong against its page image.

| Axis | Result | Blocking | Non-blocking |
|---|---|---|---|
| E, evidence | 15 page images opened; every quote agrees letter by letter. 2 defects: a title page that is a half-title, a wrong chapter reference | B4, B6 | N2, N3, N6 |
| T, text | 1 defect: a file name prints in a caption; 1 dangling phrase in the units table | B1, B2 | N1, N2 |
| L, licences | PASS. Every image is public domain by the book's rule. Both Clausius portraits settled (section 2.4). 1 caption states a wrong fact about the photographer | B7 | N5 |
| W, links, joins, form | PASS for links (78) and for the join to ch18. The join to ch20 has 2 wrong statements on the ch20 side | none | N4, N7, N8 |
| O, order, notation, problems | 1 defect: Notation N5 table row 19.10 | B5 | none |

Also blocking, in the text of the claim: B3 (a verb that says more than the print says).

Scripts (rerun, none writes a file):

| Script | Result |
|---|---|
| `code/ch19/xref_check.py` | PASS |
| `code/ch19/symbol_scan.py` | PASS. 0 undeclared symbols |
| `code/ch19/problems.py` | PASS. 80 checks |
| `code/ch19/check_links.py` | PASS. 78 links (the run takes more than 3 minutes) |
| `code/ch19/render_check.py` | PASS. 17 images; 0 wide blocks; 0 merror; 0 bad images |

Important: `xref_check.py` passes and does not see B1. It does not scan for `\.py`. Add that pattern to the script (N1).

## 2. Axis E

### 2.1 Relations between people

Every relation that I found has a source, a quote and a type. No citation, no printed reply and no printed claim is called a "tie".

| Relation | Where | Source and quote | Type | Result |
|---|---|---|---|---|
| Clausius to Rankine, 1856 | 19.5, (19.255), lines 855 to 859 | Annalen 97 pp. 469 and 470: "fast zu derselben Zeit ganz unabhängig" and "die Priorität verloren gegangen" for "diesen Theil meiner Entwicklungen" | D (print); R for the lectures of 1854 | Printed act. Text says "No letter and no meeting of the two men is documented". Pass. Both pages opened and read letter by letter. Wording defect at line 1355: B3 |
| Rankine to Clausius, 1854 | 19.3, line 527 | Phil. Trans. 144 p. 166: "contemporaneously and independently, by M. Clausius and myself, about four years since" | D | Printed act. Page opened. The text says the sentence concerns the liquefaction of vapour and carries no paper. Pass |
| Rankine to Clausius, 1859 | 19.9, line 1635 | Manual p. 386, art. 283: "contemporaneously and independently, by Professor Clausius and the Author of this work in 1849" | D | Printed act. Page opened. Text writes "a printed act of Rankine of 1859, Type D". Pass |
| Rankine on Clausius, 1858 | 19.8, lines 1425 to 1430, 1461 | Institution Transactions vol. 1 p. 115 | D | Printed act. Page opened. The date "Wed. 31 Mar. 1858" is not printed on p. 115. Section 19.8 and the caption of Fig. 19.13 say so and write "by position only". The head of the chapter (line 3) does not say so: N7 |
| Hirn to Clausius, 1858 | 19.7, line about (19.383) | Hirn 1858 p. 141: "je ne puis que remercier M. Clausius de la bienveillance qu'il a montrée partout dans son rapport" | D | Printed act, not a tie. Page opened. Pass |
| Clausius on Hirn, 1857 | 19.7, Fig. 19.12 | Hirn 1858 p. 138: "Signé: R. CLAUSIUS, Zurich, le 22 mars 1857" | D | Printed act. Page opened. Pass |
| Hirn's priority claim, 1865 | 19.4, 19.7, lines 713, 1355 | Hirn 1865 p. 140 | D | "two printed acts of one author, ten years apart". Page opened. Pass |
| Napier and Rankine, patent No. 1416 | 19.2, Fig. 19.3 | Abridgments of 1873, p. 182 | D (list printed 20 years later) | Joint legal act, with source. The abridgment is called "not the specification". I did not open this page (section 4) |
| Thomson (W.), Rankine, "Thomson (J.)", patent No. 2547 | 19.2, Fig. 19.4, line 11, note 192, N1 rule 11 | Thompson 1910 vol. 2 p. 1275: "Thomson (W.), Rankine (W. J. M'Q.), and Thomson (J.)"; vol. 1 p. 349 | H (a later list and a later life) | The text keeps "Thomson (J.)", prints no first name and says that the identity with James Thomson is not found. Both pages opened. Pass |
| Napier and the *Manual* | 19.9 and 19.10, line 1672 | preface p. vi; art. 289 p. 405 | D | "The name is an object that stands on two pages. It is not a relation". Pass |
| Rankine and Pambour | 19.1 | Trans. RSE 20 p. 180: "This principle was first applied to the steam-engine by the Count de Pambour" and "corresponds with Equation A. of M. DE PAMBOUR's theory" | D | A citation, not a tie. Page opened. Pass |
| Clausius and Hirn 1863; Clausius and Zeuner | 19.7, note 190-2 | "No letter, visit or joint act is documented" | D | Pass |

### 2.2 Page images that I opened

I opened 15 page images: 14 from the links of the chapter and the title leaf from `img/`.

| # | Archive item and page | What the chapter quotes | Result |
|---|---|---|---|
| 1 | `recherchessurlq00hirngoog`, p. 132 (leaf 143) | report of Clausius, French | PASS letter by letter, accents included |
| 2 | same, p. 138 (leaf 149) | "Signé: R. CLAUSIUS, Zurich, le 22 mars 1857"; the decision of 10 July 1857 | PASS |
| 3 | same, p. 141 (leaf 152) | thanks to M. Clausius; "Quoiqu'il en soit, je ne puis que remercier M. Clausius de la bienveillance qu'il a montrée partout dans son rapport" | PASS |
| 4 | same, leaf 18 (`img/hirn-recherches-1858-titlepage.jpg`) | Fig. 19.11, "the title page" | DEFECT. The leaf prints "RECHERCHES / sur / L'ÉQUIVALENT MÉCANIQUE / DE LA / CHALEUR." and an ornament. It has no author, no place and no year. It is a half-title. B4 |
| 5 | `bub_gb_JY1EKAwlbToC`, Hirn 1865 p. 56 | 432 beside Joule's 424 | PASS |
| 6 | same, p. 140 | the claim "en 1853" | PASS |
| 7 | `sim_annalen-der-physik_1856_97_3`, p. 469 (leaf 132) | footnote of Clausius on Rankine | PASS letter by letter ("dafs", "naturgemäfs" kept) |
| 8 | same, p. 470 | end of the footnote | PASS |
| 9 | `lifeofwillthom02thomrich`, vol. 2 p. 1275 | "1854. 2547.—Thomson (W.), Rankine (W. J. M'Q.), and Thomson (J.)" | PASS |
| 10 | `lifeofwillthom01thomrich`, vol. 1 p. 349 | "The above patent was not actually Thomson's first ..." | PASS |
| 11 | `transactionsins25scotgoog`, p. 115 | head of the discussion; the minute on the share of credit due to Clausius | PASS. The date of the meeting is not on the page |
| 12 | Phil. Trans. 144, p. 166 | "contemporaneously and independently, by M. CLAUSIUS and myself, about four years since" | PASS |
| 13 | Pambour 1848 p. 321 | Wicksteed, Old Ford, 60 inches, 1841 | PASS |
| 14 | Trans. RSE 20, p. 180 | "corresponds with Equation A. of M. DE PAMBOUR's theory"; "first applied to the steam-engine by the Count de Pambour" | PASS |
| 15 | `amanualsteameng03rankgoog`, p. 386 | art. 283; "1109550 − 540·4 τ"; "461°·2 + 976°"; "contemporaneously and independently ... in 1849" | PASS |

Result: 14 quotes agree with the page. 1 caption (Fig. 19.11) states more than its page shows.

### 2.3 Non-English quotations

All the French and German quotations that I compared (rows 1 to 8) agree letter by letter, with the accents and with the print's "fs" for ß. Each carries "translation by this book" (`xref_check.py`).

### 2.4 The two Clausius portraits (Fig. 19.9)

I read the two Commons file pages.

1. Photograph by Theodor Schafgans, Bonn. The Commons page names him "Theo Schafgans (1859–1907), Bonn". The catalogue of the Deutsches Literaturarchiv Marbach lists a Theodor Schafgans, photographer, 1859 to 1907. The page dates the work "prior or equal 1889" and carries the tags "public domain" and "Public Domain Mark 1.0". A second Bonn photographer of the same name lived 1892 to 1976 (museum catalogues). He cannot have taken a photograph of a man who died in 1888. Basis: public domain by age. The author died in 1907, so life plus 70 years ended in 1977. The work is also older than 1929. Pass.
2. Engraved oval portrait, Popular Science Monthly vol. 35 (Commons file page "PSM V35 D010"). The page gives "Unknown author", "between 1888 and 1889" and the tags "public domain" and "Public Domain Mark 1.0". An anonymous work first printed in 1888 or 1889 is older than 70 years from publication, so it is public domain by age in the countries of the 70-year rule, and it is older than 1929 in the United States. It is not a work that is public domain in the United States only. Pass.

The Commons page of the second file states the Mexican 100-year term as a caveat. The book's rule does not make a Mexican term a bar.

The caption of Fig. 19.9 states the dates of the photographer wrongly: B7.

## 3. Blocking defects

### B1. A file name prints in the caption of Fig. 19.1 (T, line 35)

Old: `Drawn by this book (<code>code/ch19/figures.py</code>).`
New: `Drawn by this book.`

The other plots (Figs. 19.6, 19.8, 19.10, 19.14) end with "Drawn by this book." and name no file.

### B2. Dangling phrase in the units table (T, line 77)

The phrase "are those of" has no object.

Old: `| Dates | | New Style. Weekdays and day counts are those of <!-- code: code/ch19/units.py §1 --> | |`
New: `| Dates | | New Style. Weekdays and day counts are this book's arithmetic on the printed dates. <!-- code: code/ch19/units.py §1 --> | |`

### B3. "gives up the priority for the equations" says more than the print says (E, line 1355, (19.368))

The print says "für diesen Theil meiner Entwicklungen die Priorität verloren gegangen" (p. 470): the priority was lost to him by the earlier publication. The print has no act of giving up. Section 19.5, (19.255) says correctly "The footnote gives up the priority for one thing" and then names that thing. Line 1355 has the shorter and stronger form.

Old: `the footnote of Clausius of 1856, in which he gives up the priority for the equations;`
New: `the footnote of Clausius of 1856, in which he writes that for this part of his developments the priority was lost to him by the earlier publication of Rankine's paper;`

### B4. Fig. 19.11 and two notes call a half-title a title page (E, lines 1207, 2047, 2093)

Row 4 of section 2.2: leaf 18 has the title and no author, no place, no year. The three places disagree with each other and with the image. Note 194-2 says "the title page was not opened" while Fig. 19.11 prints a "title page". Note 197-1 says "the title page that this section read".

Old (line 1207, caption): `the title page of G.-A. Hirn, <em>Recherches sur l'équivalent mécanique de la chaleur</em> (1858), the book that holds the report of Clausius. The archive record calls this leaf a half-title; the image shows the title.`
New: `the half-title page of the book of G.-A. Hirn, <em>Recherches sur l'équivalent mécanique de la chaleur</em>, which holds the report of Clausius. The leaf prints the title and no author, no place and no year; the year 1858 is not on this leaf.`

(If the italics in the file are written with `*...*`, keep that form. I read the plain text of the line.)

Old (line 2047, note 194-2): `the title page was not opened, and the book is called here "the book of 1858" (type D, IMG).`
New: `the full title page was not read (leaf 18, Fig. 19.11, is a half-title), and the book is called here "the book of 1858" (type D, IMG).`

Old (line 2093, note 197-1): `Hirn gives no place on the title page that this section read.`
New: `The leaf that this section read (Fig. 19.11) is a half-title and prints no place.`

### B5. Notation N5, table row 19.10: wrong numbers used (O, line 1887)

The row gives "19.1 to 19.150". The head of the chapter (line 59) and section 19.10 use (19.541) to (19.560).

Old: `| 19.10 | Glasgow, Colmar, 1859 to 1865 | 19.541 to 19.600 | 19.1 to 19.150 |`
New: `| 19.10 | Glasgow, Colmar, 1859 to 1865 | 19.541 to 19.600 | 19.541 to 19.560 |`

### B6. The paper of Clausius of 1856 is not "of chapter 18" (E, lines 1800 and 2147)

Chapter 19 reads that paper itself, in sections 19.5 and 19.6. Chapter 18 cites it once (line 1710 of chapter 18) and reads no page of it.

Old (line 1800, (19.553)): `in the paper of 1856 of chapter 18, with the work of a measured engine.`
New: `in the paper of 1856 (sections 19.5 and 19.6), with the work of a measured engine.`

Old (line 2147, note 199-12): `and the paper of Clausius of 1856 read in chapter 18. The divisor $T=273+t$ is that of chapter 18 and is cited from it.`
New: `and the paper of Clausius of 1856 read in sections 19.5 and 19.6. The divisor $T=273+t$ is that of Clausius 1854 (chapter 18); the paper of 1856 prints it on p. 448 (section 19.5).`

### B7. Fig. 19.9: the dates of the photographer are called dates of his photographs; the licence words rest on a tag only (L, line 729)

"1859 to 1907" are the years of the life of the photographer (section 2.4). They are not the dates of his photographs. The licence basis in the caption is "the Commons tag". The basis that the book's rule needs is age.

Old: `(the Commons category dates his photographs from 1859 to 1907)`
New: `(Commons names him as Theo Schafgans, 1859 to 1907, Bonn)`

Old: `public domain (the Commons tag, and Clausius died in 1888).`
New: `public domain by age (the photograph is of 1889 or before and its author died in 1907; Commons tags it public domain).`

Old: `the engraver is unknown; public domain (the Commons tag, and publication before 1929);`
New: `the engraver is unknown; public domain by age (an anonymous print of 1888 or 1889; Commons tags it public domain);`

## 4. Joins

| Join | Result |
|---|---|
| End of ch18 (line 1710) to the head of ch19 (lines 14 and 16) | PASS. Chapter 18 ends on the paper of 24 April 1865 and on the words "in der Abhandlung über die Dampfmaschinen". Chapter 19 starts from that sentence and asks the question of the engine. No sentence is repeated |
| Ch19 to ch18 in the text ("From chapter 18", line 44) | PASS. The exchanges of 1856 are cited, not retold |
| End of ch19 (line 1816 and (19.554), line 1802) to ch20 | The hand-forward is the gas, 432 beside 424, Table IV and −274 °C, the closed cycle of art. 265, and Manual p. xxxi (Helmholtz and Waterston). Chapter 19 does not name Herapath or Waterston's paper and does not read Rankine's art. 57 (grep: 0 hits for "Herapath"). `CH20-PLAN.md` line 185 says that chapter 19 "also handed on Rankine's art. 57 (1853), which names Herapath and Waterston". `CH20-FRAME.md` line 20 says that Rankine's "words on Herapath and Waterston come from chapter 19". Both statements are wrong. The fix belongs to chapter 20 (N4) |
| Last sentence of 19.10 against the first sentence of 20.1 | The last sentence of ch19 is "Chapter 20 takes the gas: it reads the paper of Clausius of 1857 on the kind of motion that heat is." `CH20-PLAN.md` line 185 already forbids a repeat of it. PASS |
| Ch20 question of the chapter ("Chapter 19 ends with ... a paper of Clausius of Monday 24 April 1865") | Chapter 19 ends on two engines of 1859 and on Hirn's 432. The date 24 April 1865 appears in ch19 only as the end of a span (19.552: 2041 days from 22 September 1859). Chapter 18 ends on that paper. Wrong statement on the ch20 side (N4) |

## 5. Non-blocking items

N1. **Working wording.** "machine text" stands in 40 lines of the text and notes, "the program" in 16 lines (for example 685, 779, 811, 819, 1313, 1315, 1446, 1832). The same as ch18 N5. "machine text" is tied to the OCR mark that N1 rule 9 defines, so I do not block. Replace "the program" by "the calculation" in the text. Add `\.py` and `figures\.py` to `xref_check.py`.

N2. **"the evidence" as a source word.** Line 278: "the words are as the evidence gives them". Better: "the words are as the scan gives them". Line 2005: "the year is from the evidence of the volume". Better: "the year is from the volume".

N3. **Type labels.** Note 190-2 gives "Type R for the dates of the lives, from secondary sources". Line 537 gives "type H" for the same dates. The book defines R as a later recollection by a participant and H as a later history or life. A life from a secondary source is H. Note 192-7 types the Royal Society entry and MacLehose (1886) as R and the DNB (1894) as H. Type all three H. Change "Type R for the dates of the lives" to "Type H for the dates of the lives" in note 190-2, and "Type R for the first two; type H for the third" to "Type H for all three" in note 192-7.

N4. **Two wrong statements about chapter 19 in the ch20 files.** `CH20-PLAN.md` line 185 and `CH20-FRAME.md` line 20 (see section 4); `CH20-FRAME.md` line 25 says that chapter 19 ends with the paper of 24 April 1865. Edit the ch20 files. Chapter 19 needs no change. The alternative is one sentence in (19.554): "Rankine's art. 57 of 1853 names Herapath and Waterston; this chapter did not read it." That sentence would be true only if a ch19 reader opened art. 57. I did not check.

N5. **Fig. 19.4 and Fig. 19.7 licence words.** Fig. 19.7 rests on the Rijksmuseum Public Domain Mark 1.0, which the caption says was read on the object page. I did not reopen that page. The mark is a PD mark and satisfies the book's rule.

N6. **"relation of printed acts" (line 2093).** "The relation of the two men in this section is a relation of printed acts" uses "relation" for printed acts. Better: "The acts of the two men in this section are printed acts, Type D".

N7. **Head of the chapter, line 3.** It lists "Wednesday 31 March 1858 (the Institution of Engineers in Scotland)" as a dated document. Section 19.8 says that p. 115 does not print the day. Old: `Wednesday 31 March 1858 (the Institution of Engineers in Scotland)`. New: `Wednesday 31 March 1858 (the Institution of Engineers in Scotland; the day is known by the place of the minute in the volume, not by the page)`. The same for the dot of Fig. 19.1 and for line 25.

N8. **Leaf rule in note links.** Chapter 18 builds some links as `/page/n{leaf}` and chapter 19 notes as `/page/n{leaf−k}` with k that depends on the item. The chapter 19 links PASS (78 links, and the 14 that I opened show the right page). I did not check the chapter 18 links of this kind.

## 6. What I did not do

1. I did not read `ch19/REVIEW-A.md` (rule of the task).
2. I did not read the Layer 2 proofs of 19.1, 19.3, 19.5, 19.6 and 19.9 line by line. I rely on `problems.py` (80 checks, PASS) and `symbol_scan.py` for them. I read the Situation and Consequence blocks of every section.
3. I did not open: the abridgment page of Fig. 19.3 (leaf 240 of `patentsforinven92offigoog`), the portrait page of Fig. 19.2, Tait p. xxii, Bulletin 133 p. 139, Hirn 1865 pp. 44 to 47, Clausius vol. 97 No. 4 pages. The Pambour book of 1839 was not available.
4. I did not recompute the problems and solutions by hand.
5. I did not reopen the Rijksmuseum object page of Fig. 19.7 and I did not open the Commons category page for Schafgans. I used the two Commons file pages and the DLA Marbach record.
6. I did not run `check_links.py` in a second way. It prints 78 links and PASS.
7. I changed no file except this one.

## 7. Report

REVISE. 7 blocking defects and 8 non-blocking items. All 5 scripts PASS: `xref_check.py`, `symbol_scan.py` (0 undeclared), `problems.py` (80 checks), `check_links.py` (78 links), `render_check.py` (17 images, 0 bad). I opened 15 page images. All French and German quotes agree letter by letter.

Both Clausius portraits are settled: the photograph by Schafgans is public domain by age, and the Popular Science Monthly engraving is an anonymous print of 1888 or 1889, public domain by age. The Institution p. 115 date, 31 March 1858, is not printed on that page. Section 19.8 says so; the head of the chapter does not (N7).

Worst three items:
1. B4. Fig. 19.11 calls a half-title (no author, no place, no year) a title page. Note 194-2 says that the title page was not opened.
2. B3. Line 1355 says that Clausius "gives up the priority for the equations". The print says that the priority "was lost" to him for "this part of my developments".
3. B6. Lines 1800 and 2147 say that chapter 18 reads the paper of Clausius of 1856. Chapter 19 reads it in 19.5 and 19.6. Also B1: the file name `code/ch19/figures.py` prints in the caption of Fig. 19.1.
