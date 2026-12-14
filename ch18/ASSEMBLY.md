# Assembly of chapter 18 (stage W3), 2026-12-13

Product: `ch18/chapter18.md`. A plain count with the HTML comments removed gives 82,211 words in all: 76,680 in the body (the head 2,006; the ten sections 66,656; the end matter 4,018) and 5,531 in the 64 notes (4 head notes 180-1 to 180-4 and 60 section notes). With the comments the count is 82,873 words. Body words per part (notes excluded): head 2,006; 18.1 6,306; 18.2 3,897; 18.3 5,041; 18.4 6,385; 18.5 6,531; 18.6 6,775; 18.7 11,355; 18.8 7,098; 18.9 8,507; 18.10 7,761; Notation 3,536; Not found 678; Problems 640; Solutions 164. The chapter has 16 figures (Fig. 18.1 to 18.16) with 37 images, and 143 code comments.

## 1. Order of work

1. `code/ch18/assemble.py` reads the head from `ch18/CH18-FRAME.md` (Part 1) and the sections from `ch18/ep181.md` to `ch18/ep1810.md`. It applies 147 edits (nine blocks in section 1 of the file); each edit asserts that its old text occurs the stated number of times.
2. `chapter18.md` was made by one plain run with `--kept FILE` (the file did not exist). `--force` was never used. A plain rerun prints "identical to the file" and PASS.
3. `xref_check.py`, `symbol_scan.py` and `problems.py` were made from the ch16 versions and were run on scratch builds until they printed PASS.
4. The drafts, the frame, `BRIEF.md`, `CH18-PLAN.md`, `img/MANIFEST.md` and the files of other chapters were not changed. `AGENT-REPORTS.md` got a W3 paragraph. Nothing was committed.

## 2. AGENT-REPORTS items (FIX AT ASSEMBLY)

"Changed" means that the assembly changed the text, a note or the head. "Confirmed" means that the section already had the right text. "Open" means that the item stays, with the reason.

ep181 (4 items)
- Item 1 (a sentence on "Part V" in the head): changed. N1 rule 2 names Part V (vol. 20) = V-20 and Part V (vol. 21) = V-21.
- Item 2 (the join from chapter 17 to 18.1): changed. The first paragraph of 18.1 names chapter 17, (17.31), (17.63), (17.140) and (17.160); `xref_check.py` reads the end of `ch17/chapter17.md` and fails if one of them is missing (join 0).
- Item 3 ((18.12) against (17.140)): confirmed. (18.12) is $JE/\mu=1+Et$, and the text of 18.1 says that $\mu=J/(a+t)$ of (17.140) is Mayer's hypothesis with $a=1/E$.
- Item 4 (K = .238 and H = 26 224 not re-read): changed. The numbers are on p. 359 of Part II (not pp. 347 to 348); 18.1, 18.4 and N6 give p. 359 (18.4 states them with pp. 347, 348 and 359). Duplicates of these constants in other sections are pointers to §18.4.

ep183 and ep184 (4 items)
- Item 1 (numbers (18.128) to (18.131), (18.201), (18.202) beyond the frame): kept. The true ranges are in the table of the head and in N5 (18.3: (18.121) to (18.131); 18.4: (18.181) to (18.202)).
- Item 2 ("episode 18.7" for Thomson's paper of May 1854): changed. The word "episode" is gone from the body and the notes (`xref_check.py`), and the paper is §18.6.
- Item 3 (frame errors): K, J and H on p. 359: changed in the head. Part I p. 363 has no column P - P': the text of 18.4 says "The print has no column of excess pressure". "Section II." of p. 358 against Section III: in N3 and in 18.4 (read as a misprint). The footnote of p. 321 that calls Part I "Part III": in N3. 1416, 1390 and 1.019 as steam-density ratios: N3 and 18.4. C = 274 of the letter of 9 May 1854 against 274.6: N3 and N6. 17°.125 of Part IV p. 579 against the mean bath 17.006 of Table I: N3.
- Item 4 (quotes of p. 357, p. 321, p. 365, Part IV pp. 579 and 587 not read again on the image): open. Listed in "Not found" (item 4) and for the reviewer (section 12).

ep185 and ep186 (6 items)
- Item 1 (print "(18)" for (19); "n - 2 engines" for n - 1): changed. The text of 18.6 says that the print has (18) for (19) and that the book uses $n-1$; note 186-2 has the marker that it lacked (item 5); N3 lists the misprint.
- Item 2 (frame errors listed in "the agent's analysis section 4", which is not in a file): open. The head was compared with the sections for every item that the head states (results table, N2, N5); no other list exists, and the main session should say whether one is wanted.
- Item 3 (numbers (18.251) to (18.257); (18.313) after (18.312); (18.308) a bold label): kept, no renumbering. They are in the results table and in N5; the 20 numbers out of order are listed in N5 and agree with `xref_check.py`.
- Item 4 (leaf rules of notes 185-1 and 186-1; leaf = page + 24 for the Edinburgh volume): open. The notes state the rule; it was not tested on a second page. Listed in "Not found" and for the reviewer.
- Item 5 (note 186-2 without a marker in the body): changed (marker after "the book uses $n-1$.").
- Item 6 (code comments in the format of ep184): confirmed. All code references stand in `<!-- code: code/ch18/... -->` comments; the "[units.py §n]" words of the head were turned into comments.

ep187 and ep188 (7 items and one note of the main session)
- Item 1 (the frame "pp. 462 to 463" for the reply of Clausius, and note 180-1): changed. The reply is p. 463; Joule's note is pp. 385 to 386 (note 180-1: "vol. 12 pp. 385 to 386 and p. 463").
- Item 2 (Joule's note is pp. 385 to 386): changed with item 1.
- Item 3 (frame "first tie" must read "exchange"): confirmed. The phrase does not occur in the chapter.
- Item 4 (*Phil. Mag.* 11 is CC BY-NC, text only): confirmed in 18.8 (the volume has the licence CC BY-NC; no page image of it is reproduced).
- Item 5 (the prints spell sharp s as "fs"): confirmed. The quotations keep "dafs", "Gröfse" and the like.
- Item 6 (24 April 1865 and 27 January 1862): confirmed. 18.9 and 18.10 carry the day counts 1183 days (27 January 1862 to 24 April 1865) and 608 days (25 August 1863 to 24 April 1865) from the dates read on the images, and `problems.py` recomputes them.
- Item 7 (extra numbers (18.426) to (18.429); (18.373) to (18.392)): kept, in the results table and N5.
- Main-session note (patent No. 2547): changed. Appendix C p. 1275 of Thompson vol. 2 (IMG, image n720) prints "Thomson (W.), Rankine (W. J. M'Q.), and Thomson (J.)"; the text of 18.8 writes "J. Thomson" and says that the print gives the initial only. Whether J. is James Thomson is not decided (section 11, item 2).

ep189 and ep1810 (4 items)
- Item 1 ("xcvi" against "cxvi", p. 73): changed. Annalen 116 p. 73 is the head of the paper of 27 January 1862 (read on the image), so "xcvi" is a misprint unless vol. 96 p. 73 also holds a paper of Clausius on the subject; vol. 96 was not opened (N3, §18.10, Not found item 10).
- Item 2 (order of the Zurich print and the Annalen print): open. The text says that the book found no date of issue of either print.
- Item 3 (Mayer letters in 18.9 only): confirmed. The letters of June 1862 stand in §18.9 and no other section repeats them (checked by search).
- Item 4 (frame equation numbers differ in 18.9 and 18.10): changed in the head. The results table gives (18.481) to (18.496) and (18.541) to (18.550).
- Frame errors named in the report: p. 244 and pp. 407 to 410 are two papers (the text is right; the head now says so); "entropie" is in the body of paragraph 13 of the paper of 4 September 1865 and not in a footnote (head changed); $G=1/22.6$ and not 1/17.7 (18.9 text); frame rows 548 and 549 carry no display equation (no change needed).

## 3. Other repairs of the text, the notes and the head

- 149 failures of `xref_check.py` on the first scratch build were removed by the blocks of section 1 of `assemble.py`: the word "episode" became "section", "script" became "program", "writer" became "author", "step" became "item" where it named a part of a proof; 28 quotations in German and French got "(translation by this book: ...)" (the title of Clausius 1854 is "On a changed form of the second principal theorem of the mechanical theory of heat"); the lines with an odd number of straight quotes (a quotation that a displayed equation or a line break cut) were closed and reopened.
- Working words in the text were rewritten as statements of what the book read ("re-read" to "checked", "records" to "notes" or "reports"). A sentence that said that a number was "fixed by the plan" now says that the number is fixed by that proposal to a stated precision.
- Notes without a type got a type letter (D, R or H) or the phrase "Not a claim about the past": among them notes 180-2 to 180-4, 181-2, 181-4, 183-3, 184-2 to 184-6, 185-1, 186-1, 186-2, 187-3, 187-4 and 188-2 to 188-5. `xref_check.py` now fails a note without one.
- The patent paragraph of 18.8 and note 188-6 were rewritten after a reading of both pages on the image (vol. 1 p. 349, image n382 of the viewer; vol. 2 p. 1275, image n720).
- Euler's number is the upright $\mathrm{e}$ in all sections (the letter $e$ is the energy of a pound of air in §18.1). The print's "&c." in the proof of §18.6 is set as text so that it is not a letter.
- The head was changed in four places: one sentence on the ten sections; "entropie" in paragraph 13; a priority paragraph that gives the translation of "umkehrbar"; the results table with the true ranges of the numbers.
- N1 rule 8 (programs of the book), N2 (the page of K, J and H; E on pp. 347 and 348), N3 (nine more pairs that conflict) and N5 (the numbering) were rewritten from the head. N2 is now in math form so that `symbol_scan.py` can read it.

## 4. Decisions

- Nothing was renumbered. The 20 numbers out of order are listed in N5, and the list is a check of `xref_check.py`.
- "A citation is not a tie; a use of work is not a tie." Note 180-2 says so, and 18.9 and 18.10 apply it to a printed objection and a printed exchange. `xref_check.py` fails a sentence that calls a citation or a printed dispute a tie (2 sentences have both words, and each says that it is no tie).
- The head keeps its order of the ten sections by the dates of the documents.
- Figures stand at the head of the part of the section that reads the document (section 6 lists them). Captions follow `img/MANIFEST.md`; where the manifest gives a caveat, the caption gives it.
- 18.7 is the longest section (11,355 words) and was not cut.

## 5. Joins

- Join 0, chapter 17 to 18.1: the end of chapter 17 (from "Forward links." to the notes of 17.8) holds (17.31), (17.140), (17.160) and "Chapter 18 takes up this question". 18.1 opens with "Chapter 17", (17.160), (17.31), (17.63) and (17.140).
- Joins 1 to 9: each pair is checked by `xref_check.py` (the last three paragraphs of section k and the first paragraph of section k+1 carry the same dates and day counts). The tokens are in the JOINS table of the script.
- Join 10, 18.10 to chapter 19: the closing paragraphs of 18.10 hold "Chapter 19", "p. 385", "Manual", "Hirn" and "p. 400". The sentence is: "Chapter 19 does not repeat the two statements of p. 400, which §18.10 gives; it goes back from these prints to the engine".

## 6. Figures (37 images in 16 figures)

| Fig. | Section | Images |
|---|---|---|
| 18.1 | 18.1 | 4 portraits of Thomson |
| 18.2 | 18.1 | Thomson 1851 p. 261 |
| 18.3 | 18.3 | 6 portraits of Joule |
| 18.4 | 18.4 | Part I head (1853 p. 357) |
| 18.5 | 18.4 | Part II head, Plate III, Plate IV |
| 18.6 | 18.4 | Part III head, Part IV head |
| 18.7 | 18.5 | Rankine (Annan photograph, frontispiece of 1881, Plate I of 1849) |
| 18.8 | 18.5 | Glasgow (2 images) |
| 18.9 | 18.7 | Clausius 1854 p. 481 and 1850 p. 368 |
| 18.10 | 18.8 | Helmholtz (5 images) |
| 18.11 | 18.8 | *Phil. Mag.* 1856 pp. 385 and 463 |
| 18.12 | 18.9 | Zurich Polytechnikum, 1865 |
| 18.13 | 18.9 | Hirn, statue at Colmar |
| 18.14 | 18.10 | Clausius 1865 portrait and p. 353 |
| 18.15 | 18.10 | Clausius 1865 p. 400 (the two statements) |
| 18.16 | 18.10 | Tait, c. 1870 |

Each figure is `<figure class="fig gallery">` with one `<img style="flex:ASPECT">` for each image, and the aspect is the width over the height of the file. All 37 files exist in `ch18/img/`. Fig. 18.13 says that the image is a statue and not a likeness from life. Fig. 18.12 gives the licence tag of the uploader and says that the death date of the artist was not read. Fig. 18.3 says that the portrait of 1882 is not public domain under a term of 100 years after the death of the artist until 2035. The photograph of Helmholtz that the Commons title dates to 1848 is not dated by a source that was read, and the caption says so. The images of *Phil. Mag.* vol. 11 (CC BY-NC) are not used.

## 7. Duplicates

A scan of 9-word shingles across the ten sections finds 114 runs of shared text, 1,626 words in all (2 per cent of the body); the longest run is 43 words. They are quotations that two sections read (for example Thomson's sentence on the agreement of the scale with the air thermometer, in 18.5, 18.6 and 18.8), the sentence of Clausius on the heat that passes from a colder body (18.7 and 18.9), and the sentences of the joins (dates and day counts). They were not cut, because each section quotes the print for its own claim. Collapsed during assembly: the constants of the joint papers (K = .238, J = 1390, H = 26 224, E = .003665) are stated in 18.4 and carry pointers in 18.1, 18.2, 18.3, 18.7 and 18.8; the letters of Clausius and Mayer are only in 18.9.

## 8. Working names removed; relaxations of the checks

- `xref_check.py` fails a working name or a working phrase in the body and in the notes, skips the text inside straight quotes, and fails a line with an odd number of straight quotes. After the edits it finds none (387 lines with quoted text skipped; 1,933 lines checked for phrases; 64 notes).
- No relaxation was made to the checks of ch16. Changed in the ch18 copy: `mathfrak` was added to the known macros; the join table is the one of ch18; join 0 reads chapter 17 and join 10 checks the hand-on to chapter 19; the check of the list in N5 reads the numbers of ch18.

## 9. Planted-copy tests of `xref_check.py` (copies in a scratch folder)

Five copies of `chapter18.md` each had one fault planted; each copy made `xref_check.py` fail, and the clean copy passed:
1. a working name in the body ("This episode reads the draft of the plan.");
2. a sentence "The citation of Rankine by Clausius is a tie.";
3. a line with one straight quote;
4. a German quotation of more than 25 characters without "translation by this book";
5. note 181-2 with its type letter removed.

## 10. Checks run (`python -X utf8 -I`, from ROOT)

- `code/ch18/assemble.py` (plain rerun): identical to the file; PASS.
- `code/ch18/xref_check.py --wide --all`: PASS (157 numbers, 64 notes, 137 non-English quotations with translations, 20 numbers out of order as in N5, joins 0 to 10).
- `code/ch18/symbol_scan.py`: 0 undeclared uses; PASS.
- `code/ch18/problems.py`: 80 checks; PASS.
- `code/ch18/units.py`: PASS (705 checks). The programs `ep181_partV.py` (55), `ep182_dissipation.py` (38), `ep183_supplement.py` (81), `ep184_plug.py` (165), `ep185_rankine.py`, `ep186_thomson.py`, `ep187_clausius.py`, `ep188_letters.py`, `ep189_clausius.py` (57) and `ep1810_entropy.py` (27): all PASS.

## 11. End matter

N1 rules (8), N2 table of symbols (7 rows of letters that hold in every section), N3 values that conflict, N4 uncertainty (5 findings), N5 numbering (blocks, the 20 numbers out of order, a table of the numbers used), N6 symbols that the sections add (31 rows by section). Not found: 10 items. Problems 18.1 to 18.10 (4 parts each) and Solutions, recomputed by `problems.py`; the data are printed numbers and dates of the chapter, and a stated value is a case for computation.

## 12. For the main session (files that this stage did not change)

1. Chapter 17 and the word "tie". `ch17/chapter17.md` says that Clausius and Rankine had no tie, and it lists their mutual naming in print (1850 and 1851) under "no tie"; it also counts E11, a dispute in print, as a tie. These two uses disagree. The evidence of chapter 18: the paper of Clausius of 1854 names neither Thomson nor Rankine (§18.7); in 1865 Rankine names Clausius in print twice (p. 244 and pp. 407 to 408) and Clausius names Rankine at Geneva (p. 33 of the English print), and the prints of 1865 and 1866 are a printed exchange of views in both directions (§18.10). No letter, meeting or act between them was found. Finding: the statement "no tie" holds for the documents of chapter 17 and for 1854; it does not hold for 1865 to 1866 if a printed exchange is a tie. Under the rule of this chapter (a citation, a use of work and a printed dispute are not a tie) chapter 17 should count E11 as no tie, or both chapters should name the 1865 to 1866 exchange as a printed exchange and not as a tie. Chapter 18 states "no tie beyond these printed acts".
2. Patent No. 2547 of 1854. The print gives "Thomson (J.)" and not a first name. Chapter 19 (the lives search) reads the name as John Thomson the engineer, probably, by inference only. Chapter 18 does not decide.
3. `CH18-FRAME.md` still has the errors that the section authors found (pp. 462 to 463; "first tie"; K, J and H on pp. 347 to 348; the joined papers of Rankine; "entropie" as a footnote; equation numbers of 18.9 and 18.10). The chapter has the corrections. The frame is read only.
4. The join with chapter 19 follows the row of `CH19-PLAN.md` (p. 385, Rankine's Manual, Hirn, the two statements of p. 400).
5. The html version of chapter 18 and its render check were not made (not part of W3).

## 13. Doubts and open items (for the reviewer)

- Fig. 18.12 (the Zurich print of 1865 by C. Huber): the licence "Public domain" is the tag of the uploader on Wikimedia Commons; the death date of the artist was not read, so public domain by age is not confirmed.
- Fig. 18.13 (the statue of Hirn at Colmar by Bartholdi): a statue and not a likeness of Hirn from life; the date of the statue and the licence tag of the uploader were not checked further.
- Fig. 18.3: the portraits of Joule rest on the captions of the sources only (ETH, the National Library of Wales, the Metropolitan Museum); the portrait of 1882 by Collier is under copyright until 2035 in a term of life plus 100 years.
- Quotes of p. 357, p. 321, p. 365 and Part IV pp. 579 and 587 were not read again on the image (Not found, item 4).
- The rule for the leaf of a page in notes 185-1 and 186-1 was not tested on a second page.
- The Zurich print and the Annalen print of 1865: no date of issue found, so the order is not stated.
- Numbers added beyond the frame: (18.128) to (18.131), (18.201), (18.202), (18.251) to (18.257), (18.313), (18.373) to (18.392), (18.426) to (18.429); out of order in 20 places (N5).
- Pages read in machine text only are marked OCR in the text (for example the Abhandlung IV of 1864, the reprint of 1882 of the dissipation paper, Reynolds).
- Annalen vol. 96 p. 73 ("xcvi" of Rankine's print) was not opened.
- The identity of "Thomson (J.)" in the patent print (section 12, item 2).
- The N6 rows give the meaning of each letter from the section text in one reading; a reviewer should compare the rows of §18.5, §18.6 and §18.7 with the proofs.
