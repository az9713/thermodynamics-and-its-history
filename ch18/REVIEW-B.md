# REVIEW-B, chapter 18: Absolute temperature, dissipation and entropy

Stage V-B. Reviewer: independent of REVIEW-A (not read). Date: 2026-12-13.
Files read: `chapter18.md` (2006 lines), `chapter18.html`, `FIGURES.md`, `ASSEMBLY.md`, `BRIEF.md`, `img/MANIFEST.md`, the end of `ch17/chapter17.md`, the join section of `CH19-PLAN.md`, `HANDOFF.md` lines 1 to 75.
Changed: this file only.

## 1. Verdict

**REVISE. 5 blocking defects, 13 non-blocking items.** All 5 blocking defects are small text edits. No image must be removed. No quote is wrong against its page image.

| Axis | Result | Blocking | Non-blocking |
|---|---|---|---|
| E, evidence | 4 of 5 checks pass; 2 defects in notes, 1 in a caption, 1 contradiction between two reading statements | B1, B2, B3, B5 | N2, N6, N7, N8, N13 |
| T, text | 1 defect: ledger ids "E16" and "E17" print in the reader's text | B4 | N4, N5, N12 |
| L, licences | PASS. Every image is public domain under the book's rule. 3 caption repairs | none | N1, N2a, N3 |
| W, links, joins, form | PASS. 64 notes, 0 broken joins, HTML renders | none | N11 |
| O, order, notation, problems | PASS. Problems recompute | none | N9, N10 |

Scripts (rerun, none writes a file):

| Script | Result |
|---|---|
| `code/ch18/xref_check.py` | PASS. 64 notes; 387 quoted lines skipped; 137 non-English quotations, each with "translation by this book"; joins 0 to 10; 2 sentences with "tie" and a citation word, each says it is no tie |
| `code/ch18/symbol_scan.py` | PASS. 0 undeclared symbols |
| `code/ch18/problems.py` | PASS. 80 checks |
| `code/ch18/render_check.py` (port 8800) | PASS. col 832; overflow []; merror 0; badimg []; wideblocks 0; 41 images |

Important: `xref_check.py` reports 0 ledger ids and passes, but "E16" and "E17" are printed at line 41 (B4). The script does not scan the head block for this pattern. Add `\bE\d+\b` to it.

## 2. Axis E: what I checked

### 2.1 Relations between people

Every relation in the chapter that I found has a source, a quote and a label D, R or H.

| Relation | Where | Source and quote | Label | Result |
|---|---|---|---|---|
| Rankine to Joule, 11 Dec 1852 | line 378, note 183-x | "I return you my best thanks for the papers you have sent me" | D | One direction only; the reply was not found and the text says so. Pass. See N6 for one phrase |
| Thomson to Helmholtz, 24 Jul 1855 | line 1237 | Thompson vol. 1 p. 309, every quoted word equals the image | H (printed in a life) | Pass |
| Clausius and Joule, Clausius and Thomson, 1856 | §18.8 | Phil. Mag. 12 p. 463, Clausius, Zurich, 16 Nov 1856 | D | Each has date, place, quote. Called an "exchange" and defined as "not a tie" (lines 1226, 1469). Pass |
| Thomson, Rankine, "J. Thomson": patent No. 2547 | line 1336, note 188-6 | Thompson vol. 1 p. 349; vol. 2 p. 1275 | D for the patent; H for the biographer | Joint legal act, with source and quote. The identity of J. Thomson is left open. Pass. See N8 for the label |
| Clausius and Rankine 1865-66 | §18.10, line 1689 | printed papers | none | Called "a printed exchange of views". Not called a tie. One sentence needs a rewrite (N7) |
| Clausius and Thomson, a priority claim | line 81 | "A citation is not a tie, and this paper has no tie to any of the four" | none | Pass |
| Clausius and Hirn, replies | lines 1469, 1324 | the paper of 1863 answers Hirn; "dispute of another kind" | none | Printed replies are not called a tie. Pass |
| Clausius and Mayer, letters 1862 | §18.9, note 189-22 | Weyrauch pp. 365 to 368 | D | Pass; page opened (section 2.2) |

I found no citation or printed dispute that the text calls a "tie". Both sentences that the script reports say "no tie".

### 2.2 Spot check of linked page images

I opened 14 page images from the links of the chapter, and compared quote and page.

| # | Link target (archive item, leaf) | Page | What the chapter quotes | Result |
|---|---|---|---|---|
| 1 | `lifeofwillthom01thomrich` n349 | vol. 1 p. 309 | the letter "CREUZNACH, BEI BINGEN, July 24th, 1855" | PASS, word for word |
| 2 | `lifeofwillthom01thomrich` n389 | vol. 1 p. 349 | "The above patent was not actually Thomson's first. He had in 1854, along with Rankine, taken out a patent, No. 2547 ... For some reason this patent was abandoned." | PASS. Note 188-6 gives the wrong leaf in words (B2) |
| 3 | `lifeofwillthom01thomrich` leaf 382 | vol. 1 p. 342 | (the leaf that note 188-6 names) | Not the patent page. B2 |
| 4 | `lifeofwillthom02thomrich` n727 | vol. 2 p. 1275 | "1854. 2547.—Thomson (W.), Rankine (W. J. M'Q.), and Thomson (J.). Improvements in electrical conductors for telegraphic communication." | PASS |
| 5 | `lifeofwillthom02thomrich` leaf 720 | (other page) | (the leaf that note 188-6 names) | Not the patent page. B2 |
| 6 | `lifeofwillthom01thomrich` leaf 266 | vol. 1 p. 232 | "Margaret Crum has consented to be mine, and from to-day we are engaged to be married"; "Tuesday night, July 13, 1852"; footnote "Mrs. William Bottomley of Belfast, second daughter of Dr. James Thomson"; "Thomson was now twenty-eight years old"; "The summer of 1852 witnessed the culmination of his hopes" | PASS. The note 183-2 link has no leaf (N11) |
| 7 | `sim_annalen-der-physik_1865_125_7` leaf 47 | Annalen 125 p. 400 | "1) Die Energie der Welt ist constant. 2) Die Entropie der Welt strebt einem Maximum zu." and the sentence with "Entropie" and "Energie" in italics | PASS |
| 8 | `londonedinburg4301865lond` n258 | Phil. Mag. 30 p. 244 | par. 13: "which corresponds to what Professor Clausius calls *entropie*"; "Glasgow University, September 4, 1865" | PASS. Footnote ‡ names the paper of April 1865 |
| 9 | `londonedinburghd12lond` n477 | Phil. Mag. 12 p. 463 | "Reply to a Note of Mr. Joule ..."; "Zurich, Nov. 16, 1856" | PASS |
| 10 | `transactionsofro23royal` leaf 197 | Trans. RSE 23 p. 157 | "(Read 28th April 1862.)" | PASS |
| 11 | `kleinereschrifte00mayeuoft` n391 | Weyrauch p. 365 | "Zürich, 15. Juni 1862"; "Hochgeehrter Herr!"; footnote on Clausius | PASS |
| 12 | `lifeofwillthom01thomrich` leaf 270 | vol. 1 p. 234 | (offset check) | leaf minus page is 36 here |
| 13 | `lifeofwillthom01thomrich` leaf 272 | vol. 1 p. 236 | (offset check) | leaf minus page is 36 here |
| 14 | `lifeofwillthom01thomrich` leaf 267 | portrait plate "[1852]", Emery Walker Ph. Sc. | (plate between pp. 232 and 233) | The plate sits between leaf 266 and leaf 269 |

Result: 11 quotes agree with the page. 2 notes (B2, B3) give a wrong leaf rule in words, while their links are right. The leaf offset in vol. 1 changes along the volume: 34 at p. 232 (leaf 266), 36 at pp. 234 and 236, 40 at pp. 309 and 349. A single rule is valid only for a short range of pages.

### 2.3 Non-English quotations

137 non-English quotations; each carries "translation by this book" (script, and my read of lines 1712, 1226 to 1240, 1469, 1689). The German of Clausius on p. 400 ("Die Energie der Welt ist constant ...") agrees with the image in section 2.2.

## 3. Blocking defects

### B1. Fig. 18.4, item (1): the caption says "bearded"; the face is not bearded (E, line 333)

I opened `img/joule-1860.jpg`. The man is clean-shaven with side whiskers. It is a crop of the portrait by Patten of 1863. The same face is item (6) of the same figure, "George Patten, A.R.A. pinx 1863". So the identity has a second source in the same figure, and the statement "not confirmed by a second source" is wrong.

Old (line 333): `(1) A close view of a bearded man, c. 1860, which the ETH-Bibliothek record names "J. P. Joule"; the identity comes from that caption only and is not confirmed by a second source; public domain.`

New: `(1) A close view of a man with side whiskers and no beard, c. 1860, which the ETH-Bibliothek record names "J. P. Joule"; the face is the face of item (6), the portrait by Patten of 1863, which names Joule on the print; public domain.`

Also change the word "bearded" in the row of `img/MANIFEST.md`, and in `add_figures.py` if it asserts the wording.

### B2. Note 188-6: the leaf numbers in words are wrong (E, line 1943)

The note says "image n382 of the viewer" and "image n720 of the viewer". Leaf 382 is vol. 1 p. 342. Leaf 720 of vol. 2 is not p. 1275. The links use n389 and n727, and those are right (section 2.2, rows 2 to 5).

Old: `image n382 of the viewer` and `image n720 of the viewer`.
New: `image n389 of the viewer` and `image n727 of the viewer`.

### B3. Note 188-3: the leaf rule is wrong (E, line 1937)

Old: `for pp. 309 and 310 the page of the print is the leaf number minus 37`.
New: `for pp. 309 and 310 the page of the print is the leaf number minus 40`.

Leaf 349 is p. 309. The link `/page/n349` is right. The offset is not the same elsewhere in the volume (section 2.2); the words "for pp. 309 and 310" must stay.

### B4. Ledger ids "E16" and "E17" print in the reader's text (T, line 41)

The bullet "From chapter 17" prints `(E16, letter of 7 June 1852)` and `(E17, dates and the two quotations; ...)`. The reader of chapter 18 cannot find an "E16". These are ids of the working file. The script `xref_check.py` does not catch them. The HTML has the same text.

Old: `the ten days at Manchester, 14 to 24 May 1852 (E16, letter of 7 June 1852); Clausius and Thomson in 1856 (E17, dates and the two quotations; both texts are quoted in §18.8).`
New: `the ten days at Manchester, 14 to 24 May 1852 (the letter of 7 June 1852, §17.8); Clausius and Thomson in 1856 (dates and the two quotations; both texts are quoted in §18.8).`

Chapter 17 prints the same ids (see N12). That is a defect of chapter 17, not a reason to keep them here.

### B5. "Not found", item 1, contradicts note 181-1 (E, lines 1817 and 1887)

Line 1817 says that "the pages of V-20 that were read in machine text only (§18.1)" are missing as page images. Note 181-1 says "all eight pages read on the image" for Trans. RSE 20 pp. 475 to 482. I found no OCR mark in the work of §18.1 (lines 100 to 224). Both statements cannot be true. The note and the work agree with each other, so the "Not found" line is the wrong one.

Old (line 1817): `1. The head of the sitting of the Royal Society of Edinburgh of the abstract of 1851 (*Proc. RSE* 3 pp. 90 to 91) and the day of that sitting; the page images of the pages of V-20 that were read in machine text only (§18.1).`
New: `1. The head of the sitting of the Royal Society of Edinburgh of the abstract of 1851 (*Proc. RSE* 3 pp. 90 to 91) and the day of that sitting; the pages of Part IV (*Trans. RSE* 20, part II, §80 at p. 297), which were not opened (note 181-1).`

The author must check which pages of V-20 are not read on the image. If some pages are read in OCR only, change note 181-1 and keep line 1817.

## 4. Axis T: working words

I searched the text without HTML comments for: "the record", "frame", "agent", "ledger", "step", "PART", "REPORT", file names, ledger ids.

| Search | Result |
|---|---|
| "ledger", "PART", "REPORT", "agent", ".md", "plan", "session" | 0 hits |
| "frame" (as a working word) | 0 hits |
| `E\d+` ids | 2 hits, line 41 (B4) |
| `.py` | only inside `<!-- code: ... -->` comments, which the reader does not see; one visible hit at line 34 (N4) |
| "G1" to "G6", "flag", "(G6)" | defined terms of the book's own method (gap, flag); accepted |

## 5. Axis L: images

All 20 figures: 37 images and 4 SVG plots. The rule is: public domain by age or by a PD mark; no CC BY, BY-SA, BY-NC, CC0; no `jstor-*`; no Gallica or BnF; nothing public domain in the US only.

| Check | Result |
|---|---|
| Commons API, licence tags of the Commons files | PD-old, PD-old-70, PD-old-70-expired, PD-old-70-1923, PD-old-100-1923, PD-old-100-expired, PD-Art, PD-self; no CC tag on any file |
| Archive items for scans | No `licenseurl` or `rights` field on any item. The Phil. Trans. volumes (`philosophicaltra1431roya`, `1441`, `1501`, `1521`) state "Public domain. The BHL considers that this work is no longer under copyright protection". The `sim_*` scans are allowed by the decision of 2026-12-13 |
| `jstor-*`, Gallica, BnF | none |
| Phil. Mag. vol. 4 and 11 items (CC BY-NC) | linked in notes 182-1, 183-1, 188-2, not reproduced; the notes say so |
| Hirn statue (Fig. 18.17) | The Commons tag `{{PD-self}}` is the release of the photographer (Khero). The statue is by Bartholdi (died 1904), public domain by age. Passes. See N2a |
| "Collier portrait" | The Collier portrait of 1882 in the chapter is of **Joule** (Fig. 18.4 item (5)), not of Thomson. Tag `{{PD-Art|PD-old-auto-expired|deathyear=1934}}`. The caption's caveat is accurate: public domain where the term is life plus 70 years, not under life plus 100 years until 2035. This is not a "US only" case. Passes |
| Rade photograph (Fig. 18.14 (5)) | `{{PD-old-100-1923|1931}}`. Rade died in 1931. Passes. The caption lacks the caveat that the Collier caption has (N1) |
| Zurich print of 1865 (Fig. 18.16) | Settled, see below |

**Zurich print, 1865.** Tag `{{PD-old}}` (uploader); author "C. Huber"; source "Hundert Jahre ... Band 1, Zürich 1914". The list of illustrations (vol. 1, no. 37, "Polytechnikum 1865", pp. 300/301) names no artist. I found no biography of this C. Huber, so his death date is not read. The print is signed and dated 1865. A person who signs a print in 1865 was born in 1850 at the latest. He died before 1955 unless he lived past 105 years. That is more than 70 years ago. The reproduction of 1914 adds no copyright. Verdict: public domain by age; the print passes the rule. The caption must say this, not "not confirmed" (N3).

## 6. Joins

| Join | Check | Result |
|---|---|---|
| Chapter 17 to §18.1 | `ch17/chapter17.md` ends with "Solutions" after the "Forward links" paragraph (line 2472). That paragraph names the question, the three documents, (17.31), (17.63), (17.140), the proposal of 21 April 1851 (17.146) and the Manchester ten days. Line 15 of chapter 18 begins "Chapter 17 ends on a gas that expands with no outside work" and line 41 says it does not repeat the last sentence of chapter 17 | PASS, after B4 |
| Chapter 17 ids | Chapter 17 prints "event E16" at lines 2466 and 2695, and "LEDGER.md, tie event E11" in note 178-24 (line 3349) | Defect of chapter 17 (N12) |
| §18.10 to chapter 19 | `CH19-PLAN.md` line 57 expects the last paragraph to end on p. 385 ("weil in meinen ersten Abhandlungen ..."), the *Manual* (pp. 91, 99, 100; p. 436) and Hirn (p. 441). Line 1712 of chapter 18 holds all of them. The plan says 19.1 cites the two statements of p. 400 in one line. Line 1712 says chapter 19 does not repeat them. The two agree | PASS |
| Day counts of the plan | 24 Apr 1865 is a Monday; 4113 days after 19 Jan 1854; 3322 days after 20 Mar 1856 (recomputed) | PASS |
| Chapter 18 sections 18.1 to 18.10 | `xref_check.py` joins 0 to 10 | PASS |
| HTML | `chapter18.html`, 539,711 bytes; the table of "Results that the chapter proves" renders as a table (the markdown rows are indented, the HTML is right) | PASS |

## 7. Non-blocking items

- **N1 (L, line 1232).** The Rade caption has no term caveat. Add: `Rade died in 1931; public domain where the term is life plus 70 years or less, and not where it is life plus 100 years (until 2032).` (Raised before as ch15 N9; not fixed.)
- **N2 (E, L; line 1530).** The Hirn statue caption says the date of the statue "was not read". Colmar tourism sources give 1894 for the inauguration, and a list of works of Bartholdi gives 1890. Write: `inaugurated 1894 by the sources of Colmar tourism; 1890 in another list of the works of Bartholdi`. Keep "It is a statue and not a likeness of Hirn from life". `add_figures.py` asserts the caption; change the script with it.
- **N2a (L).** Note in the manifest that the tag PD-self is the photographer's release, and that the statue is public domain by age.
- **N3 (L, line 1358).** Zurich caption. Old: "public domain by age is not confirmed". New: `public domain by age: the print is signed and dated 1865; the death date of the artist was not found, but any life span below 105 years puts his death before 1955`. `add_figures.py` asserts the old wording; change the script with it.
- **N4 (T, line 34).** The Fig. 18.1 caption prints `code/ch18/figures.py`. Write "Drawn by this book."
- **N5 (T).** "machine text" occurs 32 times. Replace it with "OCR text", the label defined at line 1224. "program" in visible text (lines 71, 354, 462, 499, 540, 591, 1726, 1854, 1905, 1915, 1945) is the book's computation; rule 8 of N1 refers to "an HTML comment", which the reader cannot see. Write "the code listed with the chapter".
- **N6 (E, line 378).** Delete "in the polite form of a colleague". The text of the letter ("I return you my best thanks ...") gives a correspondence and no form of address.
- **N7 (E, line 1689).** "It states no tie beyond these printed acts" can be read as "the printed acts are a tie". Write: `No tie is found. The printed acts are an exchange of views in print.`
- **N8 (E, note 188-6, line 1943).** "type D for the printed list of patents" is a list that the biographer compiled in 1910. Write: `type H for the printed list of patents (a list compiled by the biographer in 1910)`.
- **N9 (O, Notation N1).** Rule 1, "One symbol has one meaning in the chapter", contradicts N2 and N6, which give section-local meanings (for example S, H, K, a, c, P, T, D, M, N, F). Write "One symbol has one meaning in a section, unless N2 or N6 says otherwise."
- **N10 (O).** 20 numbers out of order, listed in N5 of the chapter; the script accepts them. No change.
- **N11 (W, note 183-2, line 1903).** The link has no leaf. Write `https://archive.org/details/lifeofwillthom01thomrich/page/n266` (leaf 266 is p. 232).
- **N12 (join, chapter 17).** Chapter 17 prints ledger ids at lines 2466, 2695 and 3349. Fix at the next pass of chapter 17.
- **N13 (E, line 325).** "13 July 1852, 52 days before Belfast": 52 days after 13 July is 3 September; 1 September is 50 days. The text must say which day of the Belfast meeting it counts. I did not check the day.

## 8. What I did not do

- I did not open the page images for Phil. Mag. vol. 5 pp. 6 to 9 (the Rankine letter, "p. 6") or Phil. Trans. 144 p. 349 (the table with 289.68). They are not in the 14 above.
- I did not find the death date of C. Huber (section 5). I settled the licence by the age argument.
- I did not query the Commons file of the Dickinson portrait (Peterhouse) because of rate limits (HTTP 429); the manifest of ch16 says PD-Art.
- I did not read every Work part in full: §18.1 (lines 100 to 224), §18.2, §18.4 to §18.7, §18.9. I read them by search for tie wording, labels, working words and OCR marks, and by the scripts.
- I did not check the 52-day count of N13 against a source for the day of the Belfast meeting.
- I did not read `REVIEW-A.md`.

## 9. Report (under 250 words)

Verdict: REVISE. Blocking: 5. Non-blocking: 13. All blocking items are small text edits; no image is removed.

Scripts rerun, none writes: `xref_check.py` PASS; `symbol_scan.py` PASS (0 undeclared); `problems.py` PASS (80 checks); `render_check.py` PASS (41 images, no overflow). `xref_check.py` misses ledger ids in the head block.

Evidence: I opened 14 linked page images. 11 quotes agree with the page. The links are right. The words in notes 188-3 and 188-6 are wrong.

Worst three items:
1. B4. Ledger ids "E16" and "E17" print at line 41, and in the HTML. Delete them.
2. B2 and B3. Note 188-6 says leaf n382 and n720; the right leaves are n389 and n727. Note 188-3 says "minus 37"; the right rule is "minus 40".
3. B1. Fig. 18.4 item (1) says "bearded"; the man has side whiskers and no beard. The same face is item (6), so the identity has a second source.

Also: B5 (line 1817 contradicts note 181-1 on the reading of V-20).

Licences: all images pass. The Collier portrait is of Joule, and its caveat is accurate. The Zurich print passes by age (artist signed 1865, so died before 1955 unless he lived past 105 years); change the caption. The Hirn statue caption can now carry the date 1894.
