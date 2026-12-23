# REVIEW-B, chapter 23: The size and the number of molecules, 1865 to 1899

Stage V-B. Reviewer: a sonnet subagent (not the writer of the chapter). Commit under review: **f86ee90** ("ch23 W4: 22 figures (25 images), links, layout, chapter23.html (render_check PASS)"). Axes E (evidence), T (text), L (licences), W (links, joins), O (order, notation, lists). Axis P (proofs) and the numbers belong to `REVIEW-A.md`, which was read first. Its items are written "A-B1", "A-N1" and so on, and are not repeated. The numbers B1 to B9 and N1 to N14 are the numbers of this file.

Files read: `ch23/chapter23.md` (all 941 lines), `ch23/chapter23.html` (as text; not rendered), `ch23/REVIEW-A.md`, `ch23/ASSEMBLY.md`, `ch23/FIGURES.md`, `ch23/img/MANIFEST.md`, `ch22/chapter22.md` (22.490, the join), `ch22/REVIEW-B.md` (form), `BOOK-DESIGN.md` sections 3.7 and 3.8, `PIPELINE.md` (image rules), `LIVES.md` (for the lives of Stefan and Stoney only), `ch16/img/MANIFEST.md` (the row of the Thomson portrait). Changed: this file only. No subagent and no server was started. The 12 link targets got one HEAD request each with the client name "book-research-client/1.0". No process was stopped.

## 1. Verdict

**REVISE. 9 blocking defects, 14 non-blocking items.** All 9 blocking items are text edits of `chapter23.md`. No image must be removed. No link is wrong. The 22 pages and portraits that REVIEW-A did not open agree with the quotations of the text, except for the items of sections 3 and 4.

| Axis | Result | Blocking | Non-blocking |
|---|---|---|---|
| E, evidence | 25 images opened (24 of the folder `img/` and the plate of Hann; see section 2). One quotation ("eine Trillion") is not on the page, in two places. One printed number (collisions of carbonic oxide) is stated as read, and the scan cannot decide its last digit. One page number (Thomson p. 552) is wrong in the table of 23.7. Three dates and posts have no source in the text | B1, B3, B4, B5, B6, B9 | N1, N2 |
| T, text | No drama, flattery or invented scene found in the full read. A few working phrases remain | none | N3, N4, N5, N6, N7, N8, N13 |
| L, licences | 25 of 25 images have a source and a public-domain reading in MANIFEST.md. No CC BY, BY-SA, BY-NC or CC0 file is placed. No Phil. Mag. or British Association page is used as an image. Captions agree with the images, except the count of experiments in Fig. 23.12 | none | N9, N10, N14 |
| W, links and joins | 12 of 12 link targets answer HTTP 200 (18 links in the notes, 18 in the HTML). The join 22.490 to 23.1 works, but note 231-1 quotes it inexactly. The hand-over to chapter 24 names things chapter 24 can carry | B2 | N12 |
| O, order and lists | Blocks of 60, the table of results, N6 (23 rows), Problems and Solutions agree with the text. Two source labels of N2 and N6 are wrong. "Not found" lacks 9 gaps that the text states | B7, B8 | N11 |
| Total | | **9** | **14** |

## 2. Page images opened

REVIEW-A compared Sitzungsber. 52 pp. 404, 405 and 408, Anzeiger p. 163, Nature 1 p. 553, Nature 8 pp. 300, 437 and 441, Sitzungsber. 61 p. 374, Boltzmann pp. 243 and 100, and Life p. 384. This reviewer opened all 25 files of `ch23/img/` once, so the table lists them all. "A also" marks the pages that A compared too.

| Source (file) | Page | Used for | Result |
|---|---|---|---|
| Hann 1896 (`hann-1896-p261-career.jpg`) | 261 | 23.1, the career of Loschmidt | PASS. "October 1891", "8. Juli 1895", the years 1867, 1868, 1870 and 1872 are on the page. Google mark present. Caption and alt text agree |
| Almanach 1896 (`loschmidt-almanach-1896-plate.jpg`) | plate | Fig. 23.1 | PASS. "A. Steininger sc.", "Druck der Gesellschaft f. vervielf. Kunst, Wien", facsimile signature, "Digitized by Google" |
| Anzeiger 2 (`anzeiger-1865-p163-abstract.jpg`) | 163 (head "136") | 23.21 | PASS for "866 Billionen", "1·17 Millionstel-Millimeter", "170 Millionstel-Millimeter" and the head "136" with the hand-written "163". **FAIL for the words "eine Trillion" of 23.22 and 23.366: B1** (A also) |
| Sitzungsber. 52 (`...-p395-head.jpg`) | 395 | 23.1 | PASS. Quotation of note 231-5 agrees. No "Vorgelegt" line on the page |
| Sitzungsber. 52 (`...-p404-diameter.jpg`) | 404 | 23.15, 23.16 | PASS for 140 Millionstel, "siebenhundertste Theil", the cubic millimetre sentence and the footnote "Ann. der Phys. und Ch. v. Pogg. CXXV, 2". The print has "Luftmolecüles": N3 (A also) |
| Sitzungsber. 52 (`...-p405-nobert.jpg`) | 405 | 23.17 | PASS. 4000 Linien, 250mal, 400, 64 and 100 Millionen, footnote 1 (A also) |
| Sitzungsber. 52 (`...-p408-table.jpg` and `fig/...-turned.jpg`) | 408 | 23.18, Fig. 23.3 | PASS. Water 18 / 18.8 / 18 / 18.6; columns "beobachtet", "Kopp", "Loschmidt". The turned file is the same page rotated by 90 degrees: N10 (A also) |
| Sitzungsber. 61 (`...-p367-head.jpg`) | 367 | 23.181, 23.182 | PASS. Title, "(Vorgelegt in der Sitzung am 10. März 1870.)", Graham "Phil. Mag. XXVI, 433", the tube of 0·57 Mtr. Banner of the Academy on the scan |
| Sitzungsber. 61 (`...-p374-table1.jpg`) | 374 | 23.186 | PASS for the values. Table "I. Kohlensäure — Luft": four experiments ("1. Versuch" to "4. Versuch", nine analyses; the caption says seven: N14), the values q, q1+q2 and k (0.059510 and 0.059514 for the first experiment; 0.059433 and 0.059124 for the second) are on the page (A also) |
| Nature 1 (`nature-1-1870-p551-head.jpg`) | 551 | 23.122, 23.123 | PASS. "THE SIZE OF ATOMS", "Thursday March 31, 1870", "two ten-thousand-millionths of a gramme", "990 times as much as that required to warm the mass by 10 cent." |
| Nature 1 (`nature-1-1870-p553-bounds.jpg`) | 553 | 23.127 to 23.130 | PASS for the quotations: "cannot be less than ... of a centimetre; nor the number of molecules ... greater than 6 x 10^21", "from 3 x 10^24 to 10^26", "W. T." and the cricket-balls sentence. **The sentence with 6 x 10^21 stands on p. 553. The table of 23.7 gives p. 552: B9** (A also) |
| Nature 8 (`nature-8-1873-p298-head.jpg`) | 298 | 23.242 | PASS. Title "ON LOSCHMIDT'S EXPERIMENTS ON DIFFUSION IN RELATION TO THE KINETIC THEORY OF GASES", "1,800 metres per second", the two sentences on Loschmidt, the footnote "Sitzb. d. k. Akad. d. Wissensch, 10 März. 1870" |
| Nature 8 (`nature-8-1873-p300-tables.jpg`) | 300 | 23.251 to 23.254 | PASS. Table II (0.000116, 0.000270, 0.000217, 0.000214 for Loschmidt), Table III (965, 500, 482, 430), Table IV (5.8, 7.6, 8.3, 9.3), "N = 19 x 10^18", "37 tenth-metres", the name "Zur Grösse der Luftmoleciile" (Acad. Vienna, Oct. 12, 1865) (A also) |
| Nature 8 (`nature-8-1873-p437-molecules-head.jpg`) | 437 | 23.302 | PASS. Head "MOLECULES*", footnote "Lecture delivered before the British Association at Bradford, by Prof. Clerk-Maxwell, F.R.S." with no day |
| Nature 8 (`nature-8-1873-p441-table-molecular-data.jpg`) | 441 | 23.307 | PASS for 12 of 13 rows. **The last digit of the collisions of carbonic oxide is damaged ("948" and a half-glyph). The text prints 9489; A read 9483: B6** (A also) |
| *Theory of Heat* (`theory-of-heat-1872-titlepage.jpg`) | title | 23.193, Fig. 23.13 | PASS. "THIRD EDITION", "LONGMANS, GREEN, AND CO.", "1872" |
| *Theory of Heat* (`...-p294-never-measured.jpg`) | 294 | 23.193 | PASS. The quotation "two quantities which have never been directly measured" is exact. The page has the symbols M, N, p, rho and v; it has no letter e: B8 |
| *Life* 1882 (`life-1882-p383-campbell-letter.jpg`) | 383 | 23.194 | PASS. "To Professor Lewis Campbell. Glenlair, Dalbeattie, 19th October 1872". The place is "Dalbeattie": B7 |
| *Life* 1882 (`life-1882-p384-loschmidt-sentence.jpg`) | 384 | 23.194 | PASS. The sentence is exact, including "in erglanzender ubereinstimmung mit dp/dt-schen Theorie" (A also) |
| Boltzmann 1905 (`boltzmann-1905-p100-maxwell-letter.jpg`) | 100 | 23.195, 23.426 | PASS. The translated passage, "Sir William Thomson hat in dieser Beziehung noch das meiste getan", "Dieser Brief ist allerdings an Loschmidt gerichtet" and "nur als Gast im Stefanschen Institute arbeitete" are exact. Running head "Josef Stefan." (A also) |
| Boltzmann 1905 (`boltzmann-1905-p243-the-name.jpg`) | 243 | 23.423 to 23.425a | PASS. "welche wir die Loschmidtsche Zahl nennen wollen", "rund gleich 100 Trillionen", "5000 Millionen Zusammenstöße", "etwa gleich dem zehntausendsten Teil eines Millimeters", the quotation of 23.425 and the end "nach deren" (A also) |
| Stefan (`stefan-1893-commons.jpg`) | portrait | Fig. 23.15 | PASS. A bearded man, an engraved portrait copied by photography. The alt text agrees. The caption states the maker as unknown and gives the rights reading |
| Kopp (`kopp-1856-lithograph.jpg`) | portrait | Fig. 23.4 | PASS for "Rud. Hoffmann 1856", "Hermann Kopp", "Nach einer Photographie v. L. Horst in Giessen", "Druck v. J. Haller", the Lenoir imprint. **The alt text says "seated man"; the print shows a half-length bust: N9** |
| Thomson (`thomson-peterhouse-dickinson-1869.jpg`) | portrait | Fig. 23.8 | PASS. Oil painting of a bearded man in a red gown with a book. Name, year and place come from the file title (stated in the caption) |
| Maxwell (`maxwell-frontispiece-life-1882.jpg`) | frontispiece | Fig. 23.16 | PASS. "James Clerk Maxwell." and "Engraved by G. J. Stodart from a Photograph by Fergus of Greenock" are on the print. The caption agrees |

Not compared with an image (the page is not in `ch23/img/`; the notes say the page was read on the scan): Sitzungsber. 52 pp. 397 to 399 and 403; Sitzungsber. 61 pp. 368 to 373, 378; Sitzungsber. 62 pp. 475 to 478 and 575 to 585; Phil. Mag. 36 pp. 132 to 141; Nature 1 p. 552; Boltzmann pp. 92, 228, 232, 234, 236, 240, 244 to 246; Hann p. 260; Life p. 383 is in the folder. I checked these only for consistency of labels (section 3 and N1).

## 3. Blocking defects

Each item gives the line of `chapter23.md` at commit f86ee90, the text now there, and the text to put there.

**B1 (axis E). The quotation "eine Trillion" is not on the page of the abstract.** (23.22), line 191, and (23.366), line 610. The page (Anzeiger 2, p. 163) prints "so würde diese Anzahl zur Trillion aufsteigen". The two words "eine Trillion" are not in the sentence. (23.21) quotes the sentence correctly.

Line 191, now: `condensed to a liquid the air would hold "eine Trillion", $10^{18}$ per cubic millimetre,`
Replace with: `condensed to a liquid the number would, in the words of the abstract, "aufsteigen" "zur Trillion" (translation by this book: "rise to the trillion"), $10^{18}$ per cubic millimetre,`

Line 610, now: `"eine Trillion" for the air condensed to a liquid (23.21)`
Replace with: `"zur Trillion" for the number in the air condensed to a liquid (23.21)`

**B2 (axis W). Note 231-1 quotes the join of chapter 22 inexactly.** Line 825. The note says that 22.490 ends "with the sentences: 'Chapter 23 begins with a paper of Loschmidt of 12 October 1865, a Thursday, 231 days before the reading of 31 May 1866. The paper of 1866 does not name him.'" Chapter 22 (22.490) prints: "chapter 23 reads the years 1865, 1868, 1870 and 1873, and begins with a paper of Loschmidt of 12 October 1865, a Thursday, 231 days before the reading of 31 May 1866. The paper of 1866 does not name him." It is not the end of 22.490: the sentence on chapter 24 follows.

Now: `Chapter 22 ends, at 22.490, with the sentences: "Chapter 23 begins with a paper of Loschmidt of 12 October 1865, a Thursday, 231 days before the reading of 31 May 1866. The paper of 1866 does not name him."`
Replace with: `Chapter 22 ends with 22.490, which says of this chapter: "chapter 23 reads the years 1865, 1868, 1870 and 1873, and begins with a paper of Loschmidt of 12 October 1865, a Thursday, 231 days before the reading of 31 May 1866. The paper of 1866 does not name him."`

**B3 (axis E). The dates and the post of Stefan have no source in the text.** Line 5 ("which Stefan directs from October 1866") and note 230-2, line 819 ("Stefan: born 24 March 1835, died 7 January 1893; director of the Physical Institute from October 1866"). Birth and death rest on Boltzmann p. 92, footnote 1 (read on the image, type R) in the working file `LIVES.md`. The post "from October 1866" rests there on a secondary source (flag 7), and `LIVES.md` records an open conflict between 1863 and 1866 for the call of Stefan. The chapter names none of this. Chapter 23 cites its own sources in the notes, so the note must carry them.

Line 819, now: `Stefan: born 24 March 1835, died 7 January 1893; director of the Physical Institute from October 1866.`
Replace with: `Stefan: born 24 March 1835, died 7 January 1893 (Boltzmann, *Populäre Schriften*, p. 92, footnote 1, IMG; type R). The post: the prints of 1870 call him "Herr Director Stefan" (Wretschko, 23.192). The year of his appointment as director is given as October 1866 by a secondary source (SEC) and as 1863 by another; this book does not decide it.`

Line 5, now: `where he works as a guest and which Stefan directs from October 1866;`
Replace with: `where he works as a guest and which Stefan directs (note 230-2);`

**B4 (axis E). Line 207 states a fact about Stoney that no source in the chapter gives.** The text says Stoney is "a man who is not a teacher and not a professor of physics". The print gives only "M.A., F.R.S." after the name. `LIVES.md` has Stoney as professor of natural philosophy at Queen's College, Galway, 1852 to 1857 (an encyclopaedia, SEC), so "not a teacher" is wrong for the years before 1857 and unsupported for 1868.

Now: `from a man who is not a teacher and not a professor of physics.`
Replace with: `from a man whose title line gives "M.A., F.R.S." and names no post.`

**B5 (axis E). Note 238-3 gives two dates without a source.** Line 941: "Thomson's knighthood: Saturday 10 November 1866. Maxwell died on Wednesday 5 November 1879 (section 23.5)." The knighthood is in chapter 16 (16.311, from Thompson's *Life*, vol. 1 p. 505, IMG). The death of Maxwell is in chapter 22, note 220-2 (*Nature*, 13 November 1879). Section 23.5 gives no day of death.

Replace with: `Thomson's knighthood: Saturday 10 November 1866 (chapter 16, 16.311). Maxwell died on Wednesday 5 November 1879 (chapter 22, note 220-2).`

**B6 (axis E). The last digit of the collisions of carbonic oxide is stated as read, and the scan cannot decide it.** (23.307), line 558. The text prints "7646, 9489, 9720" and says "Two digits of the carbonic oxide column are damaged on the scan (497 and 644 ...)". On p. 441 the third digit group of that row is "948" followed by a glyph that has only its right arc; it can be a 3 or a 9. REVIEW-A read 9483. The formula gives 9491 to 9496. A third damaged digit is therefore not stated.

Now: `Two digits of the carbonic oxide column are damaged on the scan (497 and 644 are read in the text of the reprint of 1890, and 46 times 14 is 644).`
Replace with: `Three digits of the carbonic oxide column are damaged on the scan: in 497 and in 644 (read in the text of the reprint of 1890; 46 times 14 is 644), and the last digit of the collisions (9489 here; the glyph is a 3 or a 9, and 9483 is the other reading; the formula of this paragraph gives 9491 to 9496 and does not decide it).`
Also in the same line, in the list of numbers, write `9489 (last digit doubtful)`.

**B7 (axes E and O). The list of places names two places that the chapter's sources do not support.** Line 5. (a) "Glenlair, Springholm (Maxwell's letter of 19 October 1872)": the head of the letter on p. 383 prints "Glenlair, Dalbeattie, 19th October 1872", and (23.194) quotes it. (b) "the Arcade Court of the university, where his monument is unveiled on 5 November 1899": the body and the notes give the day of the unveiling (23.421, from Boltzmann p. 240) and no place for it. The Arkadenhof is the place of the unveiling of the monument of Stefan on 8 December 1895 (note 234-9).

Replace `Glenlair, Springholm` with `Glenlair, Dalbeattie`. Replace `the Arcade Court of the university, where his monument is unveiled on 5 November 1899` with `the university, where his monument is unveiled on 5 November 1899 (the place within the university is not read in the prints of this book)`.

**B8 (axis O). Two source labels in the tables of notation are wrong.** (a) N2, line 697, row "$p$, $p_0$": the column "Print's form (first use)" says "Maxwell 1873 eq. (2) (p. 294)". Page 294 is in the *Theory of Heat*, third edition, 1872 (23.193), not in the paper of 1873. (b) N6, line 748, row "§23.4 $e$": "the print's 'constant factor' in the textbook of Maxwell (p. 294)". The letter e is in the last formula of Loschmidt, "k = e u1 u2 / N" (*Sitzungsber.* 62, p. 478; 23.190). Page 294 of the textbook has no letter e.

(a) Replace with: `Maxwell, *Theory of Heat*, 3rd ed. 1872, eq. (2), p. 294`.
(b) Replace with: `| §23.4 | $e$ | the print's "constant factor" in the last formula of Loschmidt, $k = e\,u_1u_2/N$ (*Sitzungsber.* 62, p. 478; 23.190) |`

**B9 (axis E). The page of Thomson's bound is wrong in the table of 23.7.** Line 596. The row says "Thomson, *Nature* 1 | Thu 31 Mar 1870 | p. 552 | 'not ... greater than' 6 x 10^21". The words "greater than 6 x 10^21" stand at the top of the right column of p. 553 (the sentence begins at the foot of the left column of p. 553). (23.128) gives p. 553 correctly. The same table cell is the only place with p. 552 for this number.

Replace `p. 552` in that row with `p. 553`.

## 4. Non-blocking items

**N1 (E).** Note 238-1 (line 937) lists the pages "tested" on the image of Boltzmann: 228, 229, 232, 236, 237, 240, 243 to 246. Page 234 (the birth day of Loschmidt; used at lines 76, 628 and in note 230-2) and p. 92 (the dates of Stefan, after B3) are not in the list. Add "234" and, after B3, "92".

**N2 (E).** (23.426), line 649, quotes p. 102 of the speech on Stefan ("Weder Stefan noch Loschmidt ...") without a label. Note 238-3 says that p. 102 is read in machine text. Add "(p. 102, machine text only)" in the body.

**N3 (T).** (23.16), line 162, quotes "Luftmoleküles". The print (p. 404) has "Luftmolecüles". Write the print's spelling, or state that the spelling is changed.

**N4 (T).** (23.361), line 585: "The title counts five lines of the table: four prints give a number and one print, the paper of Loschmidt, gives none." The table has 6 rows: the paper (no number), the abstract, Stoney, Thomson, Maxwell of 14 August and Maxwell of 25 September. Five rows give a number and one row gives none. Write: "The title counts the five rows of the table that give a number (the paper of Loschmidt, the sixth row, gives none)."

**N5 (T).** N3, line 711, has a working label "**Lives.**" before "The chair of Loschmidt". Write "**People.**".

**N6 (T).** Working phrases about the program. "which prints PASS on its last line" stands at lines 209, 271, 346, 438 and 521 (and in the HTML); line 796 has "a program that is kept with the book; the program also checks that the number stands in this text". Chapter 22 uses the same phrase 10 times, so this is a book convention, but a reader of the printed book cannot run the program. Write "Every number below is recomputed by a program that is kept with the book." Line 837 begins a sentence with a small letter: "the program of this section checks" should read "The program of this section checks".

**N7 (T).** Note 230-3, line 821, says the same thing twice: "so that the chapter reads Maxwell's use of the data directly after it (the diffusion papers are read after Thomson's note so that Maxwell's use of them follows directly)". Delete the bracket.

**N8 (T).** (23.72), line 253: the best vacuum "holds as many molecules per volume as the air of Loschmidt's abstract". The footnote gives $10^{15}$ per cubic millimetre against $866\times10^{12}$ in the abstract, a ratio of 1.155. Write "holds 1.155 times as many molecules per volume as the air of Loschmidt's abstract".

**N9 (L).** The alt text of Fig. 23.4, line 156, says "Lithograph of a seated man in a coat with a facsimile signature". The print shows a half-length figure. Write "Lithograph of a man with spectacles in a coat and bow tie, half length, with a facsimile signature".

**N10 (L, O).** Of the 25 files of `ch23/img/`, 24 are placed in the figures once. The 25th (`sitzungsber-52-1865-p408-table.jpg`) is placed through its derivative `fig/sitzungsber-52-1865-p408-table-turned.jpg` (Fig. 23.3). The derivative has no row in `img/MANIFEST.md`. Add a row: "derived from the file of row 19, rotated 90 degrees to the right, no other change; same source and rights".

**N11 (O).** The list "Not found" lacks 9 gaps that the text states. Add: to item 1 (23.1), "Fick's law, cited and not read for this book (line 35)"; to item 4 (23.4), "whether the first value of the list of p. 477 belongs to carbonic acid and air (23.193); the source of the German words 'in erglanzender ubereinstimmung' of the letter to Campbell (23.194); whether Thomson knew the paper of 1865 in 1870 (23.131, line 330)"; to item 5 (23.5), "the table of the six $D_{12}$ in the paper of 14 August itself (line 466); the rows of the three other gases of Table I, which were not recomputed (line 482); any later use of equation (6) (line 482)"; to item 6 (23.6), "the image of the last page of the reprint of 1890 (line 558), which was read in machine text only"; to item 8 (23.8), "the book of the letters of Maxwell (Harman), opened only as a snippet of the contents (note 238-3); a document that says Boltzmann took the number of the drop of water from the abstract (23.425b); the date and the use of the sketch on the banknote (23.427)".

**N12 (W).** Chapter 22 (22.490) lists the years of chapter 23 as 1865, 1868, 1870 and 1873 and the years of chapter 24 as 1867, 1868, 1871 and 1872. Chapter 23 also reads 1872 (the textbook, 23.193; the letter to Campbell, 23.194), 1895 and 1899 (23.8), and it hands on to chapter 24 a sentence of 22 September 1873 (23.428, "the sentence of Maxwell that claims the priority for a theorem and names Boltzmann"). The year 1873 is not in the list of chapter 24. This is not a broken join, because the hand-over names the date and the sentence. Chapter 24 must add "1873" to its years, or the hand-over sentence in line 16 and line 664 must say "by dates only, and by the sentence of 22 September 1873".

**N14 (L).** The caption of Fig. 23.12 (line 384) and the row of `img/MANIFEST.md` (line 21) say that p. 374 shows "seven experiments". The page shows four ("1. Versuch" to "4. Versuch", with 2, 2, 2 and 3 analyses, nine in all). Write "four experiments (nine analyses)", or say that the table runs on beyond p. 374 if the seven are the total.

**N13 (T).** Note 232-2, line 869, names a path of the working tree: "no image of the volume is in `ch23/img/`". Write "no image of the volume is printed in this chapter".

## 5. Relations between people

Class of tie as in BOOK-DESIGN 3.8: tie (the two persons exchange something), judgement in print, use of work. A citation is not a tie.

| Pair | What the text says | Source and short quotation | Label | Result |
|---|---|---|---|---|
| Maxwell and Loschmidt | A tie in one direction, a letter of Maxwell to Loschmidt, undated, original not seen (23.426). Maxwell's paper of 1873 names Loschmidt's data (use of work, 23.242) | Boltzmann p. 100, "Dieser Brief ist allerdings an Loschmidt gerichtet" | R | PASS. The text says the letter does not show that Maxwell read the paper of 1865. The page confirms |
| Maxwell and Loschmidt (second statement) | Maxwell tells Campbell of experiments of "Profs. Loschmidt and Stefan of Vienna" (23.194) | *Life* p. 384, "the theory of gases is being experimented on by Profs. Loschmidt and Stefan of Vienna" | R | PASS. A judgement in a letter to a third person, stated as such |
| Maxwell and Stefan | Maxwell names Stefan in the table of diffusion (23.307 area) | Nature 8 p. 441, "Diffusion of temperature observed by Stefan" | D | PASS. Use of work only |
| Loschmidt and Stefan | Friendship; work as a guest in the institute of Stefan (23.195) | Boltzmann p. 100, "nur als Gast im Stefanschen Institute arbeitete"; p. 236 "besonders erwarb er sich die Freundschaft Stefans" | R | PASS for p. 100 (image). p. 236 is not in the folder and was not compared |
| Loschmidt and Boltzmann | Thanks of 10 March 1870; the sketch on the banknote (23.183, 23.427) | Sitzungsber. 61 p. 373, "Dr. L. Boltzmann ... meinen wärmsten Dank"; Boltzmann p. 232 | D and R | Not compared: the pages are not in the folder; the notes say they were read on the scan |
| Loschmidt and Wretschko | The experiment was made "auf Veranlassung des Herrn Professor Loschmidt" (23.192) | Sitzungsber. 62 p. 575 | D | Not compared (page not in the folder) |
| Thomson and Loschmidt | No tie. The article of 1870 does not name Loschmidt. The knowledge of the paper of 1865 rests on a statement of Boltzmann of 1899 (type R) (23.131) | Nature 1 pp. 551 to 553 (the words "Loschmidt", "Stoney" and "Kopp" are not on the pages) | D, R | PASS. The text says no document was found |
| Stoney and Maxwell, Clausius, Loschmidt | Stoney cites Maxwell's path and a ratio of Clausius, and names neither Loschmidt nor his abstract (23.64, 23.75). A citation, not a tie | Phil. Mag. 36 p. 140 | D | PASS, with B4 for the description of Stoney |
| Maxwell and Boltzmann | A claim of priority that names Boltzmann (23.308, 23.428) | Nature 8 p. 438, "recently been greatly developed and improved by Dr. Ludwig Boltzmann" (A compared p. 438) | D | PASS. A judgement in print, handed to chapter 24 |
| Maxwell and Thomson | "Sir William Thomson has done most ..." in the letter to Loschmidt (23.426) | Boltzmann p. 100 | R | PASS |
| Maxwell and Campbell | Addressee of the letter (23.194) | *Life* p. 383, "To Professor Lewis Campbell" | R | PASS |

## 6. Joins

| Join | Test | Result |
|---|---|---|
| Chapter 22, 22.490, to 23.1 | The text of 22.490 names 12 October 1865 (Thursday) and 231 days before 31 May 1866. 23.1 begins at that date | Works. 231 days and 431 days recompute. Note 231-1 quotes 22.490 inexactly: B2 |
| 22.490 and the start of chapter 23 (line 16) | "Chapter 22 ends on 17 December 1866 ... This chapter steps back 431 days" | Works |
| 22.490, years named | 1865, 1868, 1870, 1873 for chapter 23; the chapter also reads 1872, 1895, 1899 | Not broken; N12 |
| 23.8 to chapter 24 | Chapter 24 does not exist. The hand-over (23.428 and the last sentence of the Consequence) names: the discourse of 22 September 1873; the theorem of equal mean energy; the words "in which I claim the priority"; Dr. Ludwig Boltzmann; the page (Nature 8 p. 438) | Works. A chapter 24 can start from these. The sentence is exact against p. 438 as A read it. See N12 for the year list |
| Section to section, 23.1 to 23.8 | The Situation of each section starts from the Consequence of the one before (23.2 from 23.1 through the 1006 days, 23.5 from 23.4 through the three-year gap) | Works. Cross references (23.n) in the text: 122 numbered results are defined; every printed reference resolves to a defined result or to an equation tag ((23.3a), (23.3b), (23.4a), (23.184a)) |

## 7. Links

| Test | Result |
|---|---|
| Distinct link targets in `chapter23.md` | 12 (10 on archive.org, 2 on digitale-sammlungen.de). The task named 13 targets; the 13th does not occur as a link in the .md |
| HEAD requests with the client name "book-research-client/1.0", one at a time, redirects followed | 12 of 12 answered HTTP 200 at the same address: `anzeigerderkaise21865kais`, `lifeofjamesclerk00campuoft`, `londonedinburg4361868lond`, `paper-doi-10_1038_001551a0`, `paper-doi-10_1038_008298a0`, `paper-doi-10_1038_008437a0`, `populreschrifte00boltgoog`, `sbaww_61_2_0367-0380`, `scientificpapers02maxwuoft`, `theoryheat00maxwgoog`, BSB `bsb10535933`, BSB `bsb10535955` |
| Links in `chapter23.html` | 18 external links (3 Life, 2 and 2 BSB, 2 Anzeiger and Boltzmann, 1 for each of 6 others). All 12 targets of the .md occur; none is new. 25 `<img>` tags; 22 figure identifiers; 0 HTML comments; 0 occurrences of "ledger" or "code/ch23" in the HTML. 63 footnote links and 63 back links point to anchors of the notes |
| Notes and footnotes | Every `[^23k-n]` that is used is defined, and every definition is used |

## 8. Licences

| Test | Result |
|---|---|
| 25 files of `ch23/img/` against `MANIFEST.md` | 25 rows. Each row has a source, a maker or "unknown" with the reading of Rule A (maker died before 1956 and named) or Rule B (print before 1900), and caveats. The Thomson row copies `ch16/img/MANIFEST.md` line 26 (PD-Art). Kopp: Commons, public domain, maker d. 1882. Stefan: Commons, public domain by the date of the print; the maker is unknown, which the caption states |
| CC BY, BY-SA, BY-NC, CC0 | None among the 25 files. Fig. 23.15 states that a cleaner copy of the Stefan engraving (a library that asks for personal and study use) was not used. 23.75 states that the portraits of Stoney found are CC BY 4.0 or public domain in the United States only, so the section has none |
| Text-only sources | No page of the Phil. Mag. (BHL scan, CC BY-NC) and no page of the British Association Report is among the images. Notes 232-1 and 232-2 state the limit |
| Google scans | Hann 1896, Loschmidt plate, Boltzmann 1905, *Theory of Heat* are flagged "Google scan" in the captions. The BSB pages (Sitzungsber. 52) are flagged as Google scans with "No Known Copyright" as a request, not as a licence |
| Nature pages | The pages of 1870 and 1873 carry the banner "© 1870 Nature Publishing Group" and "© 1873 Nature Publishing Group". The MANIFEST rows give the print before 1900 and the Rule B reading; the banner is the publisher's mark on a digitisation. This was not asked to be changed, but it is a visible mark on the images. The captions should say it. (Non-blocking; the rule of this book is the date of the print.) |
| Placement | Every one of the 25 files occurs once in an `<img>` tag (24 from `img/` and the derivative of the 25th from `fig/`: N10) |
| Captions and alt texts against the images | PASS for 23 images. N9 for the alt text of Kopp; N14 for the caption of Fig. 23.12. The alt text of Fig. 23.10 (Nature 1 p. 553) says "the initials of the writer"; the image shows "W. T." (A-N5 names this word) |

## 9. What was found correct

- The quotations of Loschmidt (pp. 395, 404, 405, 408 and the abstract, except B1), Thomson (pp. 551 and 553), Maxwell (Nature 8 pp. 298, 300, 437, 441 except B6), Maxwell's textbook (title page and p. 294), the letter to Campbell, and Boltzmann (pp. 100 and 243) agree with the page images, with page, date and printed number.
- The dates of the head of Nature 1 (31 March 1870), Nature 8 (14 August 1873 and 25 September 1873), the letter to Campbell (19 October 1872) and the head of Sitzungsber. 61 (10 March 1870) are on the pages.
- The distinction of dates (session, signature, issue) is kept: 12 October 1865, 14 July 1868, 31 March 1870, 22 and 25 September 1873.
- The text states, at the point of the claim, that there is no tie between Stoney and Loschmidt, Thomson and Loschmidt, Stoney and Maxwell, and that the tie between Maxwell and Loschmidt is known from one direction only.
- Every non-English quotation that was checked carries a translation "by this book". No drama, flattery or invented scene was found in the full read. The Maxwell 1873 page number 19e18 against 6.9e18, the order of 23.246, 23.303 and 23.304, the chair of Loschmidt and the missing portrait of Stoney are stated by the text and are not listed again.
- The notation tables: N6 has 23 rows (counted). The blocks of 60 and the table of results at the head agree with the numbers used in each section. The Problems 23.1 to 23.8 and the Solutions agree with the numbers of the text (REVIEW-A recomputed them).
- The Fig. 23.3 turned image is the p. 408 page rotated; its caption says so.

## 10. What I did not do

- I did not recompute any proof or number: that is axis P and REVIEW-A.
- I did not compare the pages that are not in `ch23/img/` (list at the end of section 2). For these, only the labels were checked, and the notes say "read on the scan". Page 552 of Nature 1 is labelled IMG for (23.123) to (23.126); REVIEW-A already names it (A-N9).
- I did not render `chapter23.html`. I read it as text.
- I sent no request other than the 12 HEAD requests. I did not open the downloaded scans; the page images in the folder were the only page sources.
- I did not decide the year of the call of Stefan (B3) or the 9483 / 9489 reading (B6). The text must state the doubt.
- I did not check `ch22` beyond 22.490, `ch16` beyond the Thomson row, and `LIVES.md` beyond the lives of Stefan and Stoney.
- The book does not exist for chapter 24, so the join to it was tested for what it names only.
