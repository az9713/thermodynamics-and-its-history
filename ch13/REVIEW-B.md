# Review B of chapter 13 "Carnot and Clapeyron: the motive power of fire" (reviewer V-B, independent): axes E, T, L, W, O

Date: 2026-12-12. Reviewer: independent, alone, no sub-agents. Form: `ch12/REVIEW-B.md` and `ch03/REVIEW-B.md`.
File reviewed: `ch13/chapter13.md` as it stands (2037 lines; 607,615 bytes; 9 sections 13.1 to 13.9 at lines 103, 266, 471, 694, 818, 964, 1230, 1389, 1508; notation 1664; Not found 1790; problems 1804; solutions 1826; 94 notes from about line 1850) and `ch13/chapter13.html` (647,057 bytes). Line numbers below are lines of `chapter13.md`.
Rules used: `HANDOFF.md` lines 1 to 75, `PIPELINE.md` (Rules and Stage V, W1b), `BOOK-DESIGN.md` Part 2 (axes E, L, T, W, O), `CH17-PLAN.md` section 10 (continuity), `CH13-PLAN.md` (sections 1, 2, 4 and 10, and the head), `ch13/img/MANIFEST.md`, `ch12/chapter12.md` (last section, line 1764).
I changed no other file. I did not read `ch13/REVIEW-A.md`. Scratch folder: `~/AppData/Local/Temp/claude/s/ch13/review-b/`.

How I worked. The chapter has about 600 KB, so I did not read it all. I read the head (lines 1 to 102), the Situation and Consequence of all 9 sections, the ties passages (13.1 "The men"; 13.4 subsections 1 to 4; 13.5 subsections 1 to 3 and 7; 13.6 subsection 1; 13.8 Consequence; 13.9 Consequence), the notation N1 to N5, the Not found list and the image captions. I did not read the derivations and the problems (axis P, reviewer V-A). I ran word searches over the whole file for voice faults and for working-process words, a weekday and interval check by Python over every date, and I opened page images and prints (section 2.2).

## 1. Verdicts

| Axis | Score (0 to 4) | Reason | Verdict |
|---|---|---|---|
| E evidence | 3 | 11 quotations or numbers opened on page images, the memoir PDF or the text layer: all 11 agree. 40 weekdays and 12 intervals by Python: 0 errors. The claims in my sample have source, page, type D, R or H and label IMG, OCR or SEC. One passage says the opposite of what the chapter prints elsewhere (B1). | **FAIL** on B1 |
| T ties | 4 | Each tie is an act with a date and a quote: Giddy and Trevithick (letters on both sides), Trevithick and Woolf (account book), Clément and Carnot (footnote of p. 98, no date, and the Notice p. 77), Lamé and Clapeyron (Barbin's quotations), Hippolyte and Sadi (Notice), Commission of Arago, Poisson and Dulong and Clapeyron (the minute and the letters). Citations are called citations ("uses of work and judgements in print", "no personal contact ... was found"). "Carnot attended Clément's lecture" is refused (line 867, 13.162). | **PASS** |
| L lives | 3 | Carnot and Clapeyron have whole life, setback, change; stakes are weak for both because no document names them. The supporting persons are told by acts, as in chapter 12. One image has no manifest entry (B4). | **PASS** on 3; B4 is a documentation fault |
| W weave | 3 | People and science are in the same sections in 9 of 9. Return links (a named person's act that follows from the result) exist in 13.6 (the commission; Lamé checks the calculations on 5 May 1833; Clapeyron asks Lamé on 22 May 1833 for a note for the commissaires) and 13.8 (Clausius, 1850). In 13.2, 13.3 and 13.4 the chapter says that no document of 1824 shows a reader acting on the result. `d` is about 0.4 on 5 sections. This is the record, not a fault of the writer. | **PASS** on 3; not 4 |
| O order | 3 | Joins 0 to 9 share a named person, a dated document and a quantity (section 3). `xref_check` and `symbol_scan` print PASS. Problems with solutions exist (`problems.py`, 45 checks, PASS). Three letters carry two or three meanings in one chapter, each declared by section (N1 rules 2, 6, 7; N6): $k$, $T$, $F$. Allowed by the rule of N1, but see N3. | **PASS** on 3 |
| Reader surface | 2 | No invented motive, dialogue or intensifier (section 2.3). About 20 body places, 10 note places and 5 captions use the working vocabulary of the project (B2, B3, B4). | **FAIL** by B2, B3, B4 |

Verdict: **FAIL**. Blocking defects: **4** (B1 to B4). Each fix below is a text replacement of at most one paragraph. No section needs a rewrite. After B1 to B4 I expect E 4, T 4, L 3, W 3, O 3.

Reruns (with `python -X utf8 -I`): `code/ch13/xref_check.py` prints PASS (94 notes, 94 distinct markers; 38 numbers out of order, by design and listed in N5); `symbol_scan.py` prints "0 undeclared uses", PASS; `problems.py` prints "45 checks of the solutions", PASS; `units.py` prints "214 checks", PASS (with the FLAG that Clausius's 0,930 differs from 0.9294 in the third decimal, which the chapter reports at 13.7 and 13.8). I did not run `assemble.py`, `add_*.py`, `break_wide.py`, `build_html.py` or `render_check.py`.

## 2. Axis E and the checks

### 2.1 Decisions of the plan (`CH13-PLAN.md` section 4 and section 1), tested against the text

| Decision | What the chapter does | Result |
|---|---|---|
| Carnot dated by the listing of 12 June 1824 (Saturday), presentation 14 June, verbal account 26 July (not Hertz's 28 July) | 13.2 line 270, 13.4, head line 3. The word is "compte verbal", not "rapport" (line 702) | Pass |
| Clapeyron's memoir sent on 31 Dec. 1832, print 1834 with no year on any leaf | 13.6 lines 968, 1008 (13.220). The year rests on the German heading and on Barbin | Pass |
| No "cycle", "réversible", "second law" for 1824 | Stated at lines 46, 283, 481; I searched the text layer of the 1824 scan: no "cycle", "réversible", "second principe", "adiabat", "équivalen" in it | Pass |
| "Attends Clément's lectures" not decided | 13.5 (13.153, 13.162) | Pass |
| Clément's footnote is an act of each man with no date | 13.5 (13.158, 13.159) | Pass |
| No tie between Carnot and Clapeyron | 13.5 (13.155), 13.6, 13.8 Consequence | Pass |
| Woolf at Wheal Abraham is an inference, not made | Line 144 | Pass |
| Clapeyron's 1/C = 1,41 recomputes to 1,3968; two values for water, 1,115 and 1,106 | 13.7, 13.8 | Pass |
| No Regnault tie to Carnot or Clapeyron | Line 1661 says "no document in the record joins Regnault to Carnot or Clapeyron", while line 881 prints Hippolyte's sentence that Regnault's work filled the gaps of Carnot | Fail (B1) |

### 2.2 Quotations and numbers checked on page images or text layers

Carnot 1824 on the Internet Archive page images (`bub_gb_QX9iIWF3yOMC`, leaf = page + 11); the *Procès-verbaux* on `per_academie-des-sciences_academie-des-sciences_1824_8` (leaf = page less 1) and `..._1832_10`; the memoir of Clapeyron in the PDF of the scratch folder (page images and text layer).

| # | Place in chapter | Quote or claim | Record | Result |
|---|---|---|---|---|
| 1 | 111, 144 | "Savery, Newcomen, Smeathon, le célèbre Watt, Woolf, Trevetick et quelques autres ingénieurs anglais, sont les véritables créateurs de la machine à feu", and "leur théorie est fort peu avancée, et les essais d'amélioration ... presque au hasard" | Carnot p. 6 (leaf 17) | agrees word for word; six names |
| 2 | 13.2 (13.25) | The proposition in italics, "est fixée uniquement par les températures des corps entre lesquels se fait en dernier résultat le transport du calorique" | p. 38 (leaf 49) | agrees |
| 3 | 281 | A handwritten mark over "puissance" "in the first line of p. 38" | p. 38 | the mark is on the second text line, not the first (N1) |
| 4 | 13.3 | "0,267 : 0,000372 :: 1000 : x, d'où x = 372/267 = 1,395 unités" | p. 82 (leaf 93) | agrees; 372/267 = 1.3933 by Python |
| 5 | 13.1 | Footnote of p. 116: Wheal Abraham, 45 pouces, 7 pieds, "momentané", "un seul mois", 30 millions, 104000 kilogrammes, "10 X 75", "750 X 3600 = 2700000", 26 kilog. | p. 116 (leaf 127) | agrees |
| 6 | 13.5 (13.158) | Clément footnote, p. 98: "Ce mémoire n'a jamais été imprimé, mais j'en ai dû la connaissance à la complaisance de l'auteur"; "pressions successives très-variables" | p. 98 (leaf 109) | agrees; the note runs on to p. 99 as the chapter says |
| 7 | 13.4 | "M. Girard rend un compte verbal de l'ouvrage de M. S. Carnot, intitulé Réflexions sur la puissance motrice du feu" | *Procès-verbaux* t. VIII p. 118, séance du 26 juillet 1824 | agrees |
| 8 | 1002 | "M. Clapeyron, ingénieur des mines, adresse un Mémoire sur la Puissance mécanique de la chaleur ... MM. Arago, Poisson et Dulong sont chargés de l'examen de ce travail" | t. X p. 173, séance du 31 décembre 1832 | agrees word for word |
| 9 | 13.7 | The two columns of p. 185: left 1,586, 1,292, 1,142, 1,102, 1,072; right 1,410, 1,365, 1,208, 1,106, 1,078; "Ces coïncidences remarquables" | Clapeyron p. 185 (leaf 33) | agrees; products 376.5 to 456.9 and 423.5 to 454.3 recomputed |
| 10 | 13.6 | Carnot named on pp. 154, 155 (twice), 169, 187; "force vive" on pp. 156, 162, 163, 187, 188 | text layer of the PDF | agrees (Dulong is named also on pp. 153, 169, 180, 185; N2) |
| 11 | 13.5 | Hertz, the Notice pp. 75 to 80, the *Extrait* p. 95 (2,70), the letter p. 69 (370), the *Comptes rendus* of 1858 (43 votes of 60), Clausius 1850 pp. 505 to 507, Barbin | not opened by me | not checked (see doubts) |
| 12 | all dates | 40 weekday-and-date phrases (24 Dec. 1801, 21 Feb. 1804, 13 July 1815, 12 June 1824, 14 June 1824, 26 July 1824, 24 Aug. 1832, 31 Dec. 1832, 22 Mar. 1858, 28 Jan. 1864, 30 Nov. 1878, 16 Dec. 1878, 16 Mar. 1888, births and deaths of the head) and the intervals 8206, 7417, 3257, 129, 9212, 7558, 5420, 2138 days, 3394 days to 16 Mar. 1888 (9 years 107 days), 45 days of the course, 84 days after the 36th birthday | Python | 0 errors |

The recomputed figures that I checked by hand: 7 x 560 = 3920 and 195/3920 = 1/20.10; 1000/2,70 = 370.37; 20 x 2,70/7000 = 27/3500 against 8/1000 (3.7 per cent); 3920/2592.59 = 1.512; 56 million x 0.3048/88 = 193 964 kg m; 1,395 against 1.562 to 1.564 is 10.7 to 10.8 per cent below; 370.37 against 426.93 is 13.2 to 13.3 per cent below. All agree with the chapter.

### 2.3 Voice and working words

Word searches over lines 1 to 1660 outside quotations (remarkable, striking, famous, surely, unfortunately, careful, notable, great, clearly, obviously, simply, merely, crucial, tragic, heroic, ignored, neglected, forgotten): 3 hits, none rhetorical ("neglected part" in an error estimate, line 610; "striking a medal", line 897; "the greatest that any process can give", line 1065). No invented motive, thought or dialogue. No "EVIDENCE.md", "LEDGER", "LIVES.md", "CH13-", "main agent", "step 6", "S6c", "the frame", "the plan" in the body (the words "Step 4", "Step 6" are the steps of Carnot's own argument, lines 433 to 547). The working vocabulary that the xref script does not catch is in section 5 (B2 to B4).

### 2.4 Accounts that disagree

Shown on both sides and not chosen: the birth of Clapeyron (26 January or 26 February 1799), Hippolyte (6 April or 6 October 1801), Woolf's death (16 or 26 October 1837), Giddy's birth (1767 or 1769), the Penydarren day (21 or 22 February 1804), Hertz's 28 July against the minutes of 26 July, the 20 or 25 January lesson, 1,115 against 1,106, Barbin against Gouzévitch on the return to Paris, 1844 against 1852 for the chair, the Order of Sainte-Anne (1824 or 1827). "Not found" has 9 items and places each in a section.

## 3. The joins (axis W and O; `CH17-PLAN.md` section 10)

Test: the last paragraph of one section and the first of the next share a named person, a dated document and a quantity or the object.

| Join | Last paragraph and next first paragraph | Result |
|---|---|---|
| 0 (ch12 line 1764 to 13.1, line 107) | Dulong, his funeral of Friday 20 July 1838, 0°,421 and 1/267 (12.302, 12.307), the steam to 224 degrees (12.370 to 12.373), the specific heat 0,267, Petit's 17 kg m against 72.2. "Time steps back" is stated by both chapters: 1838 to 1801, 37 years by the years, 36 years 6 months 26 days by the dates (Python agrees). Chapter 12 says chapter 13 returns to the two numbers at 13.6 and 13.7; it does (13.206, 13.7) | Pass |
| 13.1 to 13.2 (lines 260 to 266) | Carnot's book, the dated listing of 12 June 1824, 8206 days from the carriage; the question of pp. 6 to 7 | Pass |
| 13.2 to 13.3 (lines 465 to 473) | The book, $k = 383/267$, "the two next dated acts" (14 June, 26 July) | Pass |
| 13.3 to 13.4 (lines 688 to 696) | The book; the five numbers; the minutes of Monday 14 June and Monday 26 July | Pass |
| 13.4 to 13.5 (lines 814 to 822) | The book on the table, 2 days after the listing; the verbal account of 26 July, 42 days; Girard | Pass |
| 13.5 to 13.6 (lines 960 to 968) | Carnot's death, 24 Aug. 1832, 129 days before the minute of 31 Dec. 1832 | Pass |
| 13.6 to 13.7 (lines 1226 to 1232) | The memoir of Clapeyron; the numbers of pp. 181 to 187 | Pass |
| 13.7 to 13.8 (lines 1383 to 1391) | The right column of p. 185, 1,106 against 1,115 | Pass |
| 13.8 to 13.9 (lines 1498 to 1510) | Clapeyron's death, 28 Jan. 1864; the letter of 30 Nov. 1878, 7558 and 5420 days; Reech named the two together in 1858 | Pass |
| 9 (13.9 to ch14, line 1661) | Chapter 14 starts in 1840, 38 years before the letter; the pointer is the table of four vapours of p. 183. The same sentence states a fact that the chapter contradicts (B1) | Pass, with B1 |

The nine sections read as one story with the headings removed: each Situation starts from the last dated act of the section before, and the object (the book of 1824, then the memoir) stays on stage. Two faults of reading, not of joining: the same definitions of the labels D, R, H and IMG, OCR, SEC and of the decimal comma are repeated in the "Conventions" paragraph of 13.3, 13.5, 13.6, 13.7 and 13.8 (N4); and the Situation of 13.6 gives 4 to 6 pages of method before the first dated act that is not a recall (N4).

## 4. Images (axis L, documentary images; PIPELINE W1b)

- 23 image files in `ch13/img/` (plus `MANIFEST.md`) and 23 `<figure>` blocks in the text (5 drawn figures in `ch13/fig/`: timeline, duty, five numbers, 1/C, J). Each image file is used exactly once in the body and in the html (Python count: 23 files, 1 use each, 29 `src` in the html all exist, 0 empty alt texts). Figure numbers 13.1 to 13.23 run in order without a gap.
- Licence. I read the live Commons licence field (API) for 9 files: Clapeyron photograph, Davies Gilbert, Trevithick, Woolf plate, Lazare Carnot (Boilly and Bonneville), Sadi Carnot (Boilly), Hippolyte (Nadar), and for the two Lamé files. All answer "Public domain" with no restriction field. The Lamé file in the folder has the same sha1 (`5a98d744...`) as Commons `File:Gabriel-Lamé.jpeg`: author "Unknown author", date "19th century", credit a MacTutor page. No CC BY, CC BY-SA, CC BY-NC or CC0 file; no `jstor-*` scan; no Gallica or BnF file; Google scans of Carnot 1824 are allowed by the decision of 2026-12-10 (ch10). The two Farey plates (1827) and the Rees plate (1819) are public domain by age.
- Captions. Each caption says what the image shows, its date and what the file page gives; identity rests on a file title in 6 captions and the caption says so (Lazare Boilly, Giddy, Dulong, Lamé, Hippolyte Nadar, Clapeyron). The Boilly of Sadi, the Trevithick (Linnell 1816, age of sitter checked against the birth date 13 April 1771) and the plate captions carry their date gaps. Result: pass, except B4.
- Known items. `lame-portrait-19c.jpg` has no section in `MANIFEST.md` (it is the only one of 23: Python) and its caption (line 988) tells the reader that "the list of images" has no entry (B4). The railway print (Fig. 13.17) is introduced by one sentence (line 993) and its caption says that the text does not name the line: the print has no tie to a document of the chapter (N5).
- Page scans. The leaf rule of the captions (leaf = printed page + 11 for Carnot 1824; page + 152 for the Clapeyron PDF) is correct on the pages I opened (pp. 6, 38, 82, 98, 116 of Carnot; leaf 33 = p. 185 of Clapeyron).

## 5. Blocking defects

### B1. Line 1661: the end of the chapter says that no document joins Regnault to Carnot, and 13.5 prints one (E, T)

13.5 (line 881, 13.165) quotes the Notice of 1878, p. 79: "les beaux travaux de Victor Regnault, si remarquables par leur précision, ont comblé sur ce point de la Science les lacunes que Sadi Carnot avait lui-même reconnues". 13.8 (line 1476) prints Laboulaye's use of "la détermination plus exacte de cette chaleur spécifique obtenue récemment par M. Regnault", and names Regnault among the commissaires of the note. Neither is a personal tie, but both are documents in which Regnault's work is set against the work of Carnot or of Clapeyron's circle. The sentence "no document in the record joins Regnault to Carnot or Clapeyron" is false as it stands.

Old (line 1661, end of the sentence): `and no document in the record joins Regnault to Carnot or Clapeyron.`

New: `and the record shows no personal tie between Regnault and Carnot or Clapeyron. It has two printed places that set the work of Regnault against theirs: the Notice of 1878, in which Hippolyte Carnot writes that "les beaux travaux de Victor Regnault … ont comblé sur ce point de la Science les lacunes que Sadi Carnot avait lui-même reconnues" (p. 79, §13.5, type R), and the note of Laboulaye of 19 April 1858, which uses Regnault's specific heat of air (§13.8). Both are judgements and uses of work in print, not ties.`

### B2. Working vocabulary of the project in the body (reader surface)

The reader has never seen "the record of the lives", "the list of images", "the list of the pages of the record", "the working notes of the record", "a check that this section did not repeat", "reserved numbers of the block", "the block of this section", or the corrections of an earlier report. The xref script does not catch these. Chapter 12 has none of them (section 2.3 of `ch12/REVIEW-B.md`). "This book" already names the project as one voice, so each clause below can go without changing a claim. Each replacement keeps the claim and its label.

| Line | Old (exact) | New |
|---|---|---|
| 832 | `*Corrections made at the page images.* (1) The footnote on Clément ... The quotation of the footnote in the record stops at "l'auteur" and omits the last sentence, which is on p. 99 (subsection 1). (2) The date 25 January 1825 has no event in the list of dates of this section; the record of the lives gives it as a second date in circulation for the lesson (Wikipedia and Bertrand), and it is a Tuesday ... (4) The numbers of the block (13.150) to (13.157) follow the dates, so the footnote on Clément takes the reserved numbers (13.158) to (13.161) and comes before (13.150).` | `*Readings of the pages.* (1) The footnote on Clément is at pp. 98 and 99 of the print of 1824 (leaves 109 and 110 of the scan; ...). The reprint of 1878 prints it as "p. 55", a page that this book did not compare. The footnote does not end at "l'auteur": its last sentence is on p. 99 (subsection 1). (2) The date 25 January 1825 has no event in the list of dates of this section. Wikipedia and Bertrand give it as a second date for the lesson; it is a Tuesday, which is not a lesson day under the rule of the table (subsection 2). (3) [unchanged] (4) [delete; N5 says that numbers are used out of order.]` |
| 861 | `(rows CL9 and CL10 of the record of the lives; the table of lessons only, REC;` | `(the table of lessons only, REC;` |
| 863 | `It is in circulation in Wikipedia and Bertrand (the record of the lives); this book did not open either.` | `It is in circulation in Wikipedia and Bertrand; this book did not open either.` |
| 925 | `The date of birth is given in the record of the lives; the date of death is from the Notice (p. 79, IMG)` | `The date of birth is from the Notice (p. 71, IMG); the date of death is from the Notice (p. 79, IMG)` |
| 972 | `read on the page images by this book and in a check that this section did not repeat (note 1)` | `read on the page images by this book (note 1)` |
| 974 | `*Corrections made at the page images.* (1) The circle of § II ...` | `*Readings of the pages.* (1) The circle of § II ...` (the items stay; they are readings of the print) |
| 976 | `the numbers (13.208) to (13.230) are reserved numbers of the block and are used out of order (the notes list them)` | `the numbers (13.208) to (13.230) are used out of order (N5 lists them)` |
| 1004 | `Barbin writes "présente" and the working notes of the record for this section say "date of reading"; none of these words is in the minute.` | `Barbin writes "présente"; that word is not in the minute.` |
| 1006 | `(the count was made in a check that this section did not repeat; this book saw the five pages on the images for this section)` | `(counted on the text layer of the scan; this book saw the five pages on the images)` |
| 1019 | (a) `read from the list of the pages of the record; the end of the sentence is on p. 154, IMG` (b) `(the earlier lists of the pages of the record place the theorem 2° at p. 46 of the book of 1824, and this section does not repeat that comparison)` | (a) `p. 153, OCR; the end of the sentence is on p. 154, IMG` (the repair pass can open leaf 1 of the PDF, which Fig. 13.18 already shows, and label it IMG) (b) `(the theorem 2° corresponds to the proposition of p. 46 of the book of 1824 read in 13.2; this section does not test that correspondence)` |
| 1086 | `A reading of the line from the list of the pages of the record has $t$.` | delete the sentence |
| 1216 | `The record of this section lets each of the following statements be tested on the printed pages.` | `The printed pages let each of the following statements be tested.` |
| 1220 | `The earlier lists of the pages of the record number 22 places, and this book did not count again.` | `The memoir uses the heat as a quantity that is kept in 22 places (note 136-4).` |
| 1238 | `give the same numbers and were not changed` | `give the same numbers` |
| 1240, 1399, 1527 | `which belong to the block of this section; the notes list them` (and the same words with "are added within the block") | `which are the range of this section in the table of results; the notes list them` |
| 1263 | `The record of this section does not show whether the two numbers share inputs` | `The pages of the memoir do not show whether the two numbers share inputs` |
| 1387 | `Two statements of chapter 17 need its attention; chapter 17 is not changed here. (a) The note of chapter 17 cites ...` | `Two statements of chapter 17 cite the memoir at places that differ from the pages read here. (a) The note of chapter 17 cites ...` (rest unchanged) |
| 1397 | `The fourth is a paper that this section found: Suerman's ... The editors of 1843 name this paper, and the record had not found its page until now. Where a page was compared in a check that this section did not repeat, the note says so.` | `The fourth is a paper that the editors of 1843 name: Suerman's ... [delete the two last sentences]` |
| 1407 | `were compared on the page images in a check that this section did not repeat (IMG)` | `were compared on the page images (IMG)` |
| 1452 | `compared on the page images in a check that this section did not repeat)` | `compared on the page images)` |
| 1657 | `(p. 75, IMG, as read for the record of the lives; "we then had` | `(p. 75, IMG; "we then had` |
| 1756 (N5) | `A number of the block outside the fixed range, or a letter after a number (for example 13.45a), was free for the author of that section.` and `Each section has a block of numbers; the fixed range of the block is in the table.` | `Each section has a range of numbers, listed in the table of results. A number outside the range, or a letter after a number (for example 13.45a), is used where a section needs one more.` and `Each number stays out of order where the text cites it by that number.` (the last sentence of the bullet "Numbers out of order" keeps its list) |

### B3. The same vocabulary in the notes (reader surface)

Notes are text of the chapter. The xref script checks them for "EVIDENCE.md", "LEDGER", "PART" and the like; these phrases are outside its list. Delete or replace as follows.

| Line (note) | Old fragment | New |
|---|---|---|
| 1853 (130-2) | `; the record of the lives, rows S1 to S27` | delete |
| 1855 (130-3) | `the record of the lives, rows TR1 to TR13 (Trevithick; ...), WO1 to WO9 (Woolf), CL1 to CL13 (Clément; ...), LA1 to LA11 (Lamé), GI1 to GI7 (Giddy; ...), HI1 to HI6 (Hippolyte; ...)` | `Trevithick (the Life of Richard Trevithick, type R, and the DNB), Woolf, Clément (12 January 1779 in 11:L-V11-19, "fin 1778 ou début 1779" in the DSB), Lamé, Giddy (Nature 1939 prints 1769), Hippolyte (the BnF record gives 6 April 1801, Wikipedia fr 6 October)` |
| 1857 (130-4) | `the record of the lives row LZ1; ` and `(the Notice and the letter of 12 April 1814, S9)` | delete `the record of the lives row LZ1; ` and delete `, S9` |
| 1947 (134-1) | `Sub-equation tags added in this section: none. Reserved number used: (13.140), for the notice of the *Annales*; 13.139 is unused because the minutes have no text of the account.` | delete both sentences |
| 1959 (135-1) | `Sub-equation tags added in this section: none. Reserved numbers used: (13.158) to (13.179).` and `the record of the lives S21 to S27, CL8 to CL13` | delete; delete `the record of the lives S21 to S27, CL8 to CL13` |
| 1971 (136-1) | `Page 153 was read from the list of the pages of the record, an image reading made before this section, and the quotations from it are labelled "list of the pages".` `Sub-equation tags added in this section: (13.189a) and (13.199a). Reserved numbers used: (13.208) to (13.230) except 13.215 ...` | `Page 153 is labelled OCR in the text until it is compared on the image.` Keep `(13.189a)` and `(13.199a)` as "Sub-equations: (13.189a), (13.199a)."; delete the rest of the numbering sentences except the one that says the numbers follow the order of the print |
| 1977 (136-4) | `the list of the pages number 22 uses (the list in (13.229))` | `this book counts 22 uses (13.229)` |
| 1981 (137-1) | `were not changed. ... typed from the same appendix and not checked again for this section. Sub-equation tags added in this section: none. Reserved numbers used from the block 13.271 to 13.319: (13.272) ... Changes against the preliminary list: ...` | delete `were not changed`, `not checked again for this section`, `Sub-equation tags ...`, `Reserved numbers ...` and `Changes against the preliminary list: ...` (the changes are facts of the section; state them without "against the preliminary list") |
| 1995, 1997, 2001, 2021 | `from a check on the page images (IMG) that this section did not repeat`; `(IMG, from the check that this section did not repeat)`; `in that check, which this section did not repeat`; `are those of a check on the text layer that this section did not repeat` | `(IMG)`; `(IMG)`; delete; `are counts on the text layer (OCR)` |
| 2005, 2013 | `the life row of Clapeyron (C19) in the record of the lives of this chapter`; `the life rows C17 and C21 of the record of the lives` | delete |

### B4. Captions use the manifest as if the reader had it; the Lamé file has no manifest entry (reader surface, L)

(a) `lame-portrait-19c.jpg` is the only one of 23 files with no section in `img/MANIFEST.md`, and the caption (line 988) tells the reader so. PIPELINE W1b requires source URL, author, date, licence and caveat for each file. Commons (API, read today) gives for `File:Gabriel-Lamé.jpeg` (483 by 715 pixels, sha1 identical to the file in the folder): licence "Public domain", author "Unknown author", date "19th century", credit `http://www-history.mcs.st-andrews.ac.uk/history/PictDisplay/Lame.html`. Append to the section "C. Places and institutions" or a new "Persons" section of `MANIFEST.md`:

`### lame-portrait-19c.jpg (483 x 715)` / `- Shows: Gabriel Lamé, an older man seated in an armchair, in a dark cap, round spectacles, a dark coat and a bow cravat; portrait print in an oval vignette.` / `- Date: "19th century" (Commons date field); no year.` / `- Artist: unknown (Commons author field).` / `- Source: https://commons.wikimedia.org/wiki/File:Gabriel-Lamé.jpeg (credit: a MacTutor page, history.mcs.st-andrews.ac.uk, PictDisplay/Lame.html).` / `- Licence: Commons "Public domain". With no author and no year, "public domain by age" cannot be shown; the licence rests on the Commons field.` / `- Caveat: identity rests on the file title and the MacTutor credit. Not a likeness of 1820. If the strict rule (age shown) is wanted, delete this file and its half of Fig. 13.16.`

Also correct the summary list of doubts (line 236 of the manifest: "author unknown for `lame-portrait-19c.jpg`" stays true) and the "Rejected" line on `Gabriel Lamé.jpg`.

(b) Line 988, caption of Fig. 13.16, right half. Old: `The list of images of this chapter has no entry of its own for this file: author, date, holder and licence of the file used are not given there. Its list of rejected files names a Commons file of the same portrait, "Gabriel Lamé.jpg" (PD-Art, with a Colorado State University course page as source), and says that the file used is "Gabriel-Lamé.jpeg". The identity rests on those file names. It must be checked, with the author, the date and the holder, before print. Neither picture is of 1820.` New: `Source: <a href="https://commons.wikimedia.org/wiki/File:Gabriel-Lam%C3%A9.jpeg">Wikimedia Commons</a>, file "Gabriel-Lamé.jpeg": author unknown, dated "19th century", credit a page of the MacTutor archive; the Commons licence field reads "Public domain", and no year is known from which age could be shown. The identity rests on the file title and the credit. Neither picture is of 1820.` In the left half, line 988: `by the list of images of chapter 17` becomes `in chapter 17`.

(c) Other captions. Line 117 (Fig. 13.3, twice): `with the caveat of that chapter's list of images` becomes `as in that chapter` (for chapters 2 and 4). Line 852 (Fig. 13.14): `with the caveat of that chapter's list of images (1441 by 1915 pixels). The list of images says that Carnot cites this memoir; this chapter names only the law of p. 66 ...` becomes `as in chapter 11 (1441 by 1915 pixels). Carnot cites an experiment (p. 36) and a law (pp. 65 to 66, used again at p. 88) of Clément and Desormes; this chapter names only the law of p. 66 ...` (the text layer of the 1824 scan names Clément and Desormes in these places and refers to no printed memoir). Line 997 (Fig. 13.17): `The list of images says that Clapeyron and the Flachats worked on this line. The text of this chapter does not name the line, and the print does not show the engineers` becomes `The text of this chapter does not tie Clapeyron to this line, and the print does not show the engineers`. Line 1520 (Fig. 13.22): `it is the best-documented portrait of him in the list of images` becomes `it is the portrait whose sitter a printed label names`.

## 6. Non-blocking items

N1. Line 281: "a handwritten mark over the word "puissance" in the first line of p. 38". On the page image (leaf 49) the mark is on "puissance" in the second text line (the first line is "moins tous ceux qui sont propres à réaliser la"). Write "in the second line of the text of p. 38".

N2. Line 1236: "Dulong, whom the memoir names on pp. 154, 155 and 186". The text layer of the PDF has "Dulong" also on pp. 153, 169, 180 and 185 (p. 180 is the place that gives the compression of 1/267, quoted at line 1205). Write "on pp. 153, 154, 155, 169, 180, 185 and 186".

N3. Notation. $k$ is the ratio $c_p/c_v$ in 13.2, 13.3, 13.9 and the head, and Clapeyron's latent heat per unit volume in 13.6 and 13.7; $T$ and $F$ have two and three meanings. N1 rules 2, 6, 7 and N6 declare them, so `symbol_scan` passes and I do not count it as a fault. A reader of 13.8 meets $k$ = 1,421 (head, line 56) after two sections where $k$ means something else. If the repair pass is cheap, write the latent heat per unit volume with a free letter and keep $k$ for the ratio of the specific heats, as chapters 11, 12 and 17 do. (Chapter 12 B4 was the same kind of fault, undeclared.)

N4. Repeated method text. The labels D, R, H and IMG, OCR, SEC are defined in full in 13.3, 13.5, 13.6, 13.7 and 13.8, and the decimal comma five times. The Situation of 13.6 has a list of the pieces of the record (lines 970 to 972), a numbered list of readings and a "Conventions" paragraph before the first act of the section. Point to N1 and N4 for the definitions and keep one line each. This does not change a claim.

N5. Fig. 13.17 (railway print of 1837). The print is a view of a line of 1837, five years after the joint memoir of June 1832 that the sentence before it names and three years after the memoir of Clapeyron; the caption says that the text does not tie Clapeyron to the line. The figure documents nothing. Either delete the figure and its manifest section, or add one sentence with a source that says that Clapeyron worked on the Paris to Saint-Germain line (I did not find one in the chapter).

N6. Fig. 13.16, left: the Clapeyron photograph has no photographer and no date in Commons (artist and date fields empty); "public domain by age" cannot be shown for it either, as for the Lamé file. It is the file of chapter 17 and has a manifest section. Mention in the caption that the photographer is unknown.

N7. Line 1657 (13.9 Consequence). The tie "a joint stay of the three of them in 1821" quotes the sentence "Nous eûmes alors le bonheur de passer quelques semaines tous trois ensemble" (Notice p. 75). 13.179 (line 873, passage (a)) ends its quotation one sentence before it. Add the sentence to passage (a) at line 873 so that the quotation stands where the text discusses p. 75; the line 1657 then cites 13.179. I did not open the Notice.

N8. Sadi Carnot's early life. The body gives birth (head), the portrait at 17 in the uniform of the École polytechnique (Fig. 13.15 caption, no document cited for the uniform or the school), 1819, 1821, 1828 and the death. If the Notice (pp. 71 to 75) gives the École polytechnique and the years of the father's exile, one sentence with its quotation in 13.5 would add an early mark with a document. Not blocking: the whole-life mark is met.

N9. Chapter 17. Line 1387 (after B2) says that the notes of chapter 17 cite pp. 167 and 173 for (IV.) and (V.) and p. 185 for D13.3. I did not check chapter 17. The main session should compare `ch17/chapter17.md` notes 172-4 and the D13.1 to D13.3 lines (47 to 49 of `ch17/chapter17.md`) with line 1387, and decide which chapter changes. This is outside my files.

N10. W. `d` is about 0.4. Two returns could be added from documents already in the chapter: 13.3 (Carnot's own comparison of 1,112 and 1,395 and his "verification", p. 86: the act that follows from the result is the author's own); 13.7 (Clapeyron's test of his table on p. 185 with the numbers of Arago and Dulong, which is an act of the author). I did not score them as present.

N11. Number format. `xref_check` prints "numbers out of order (38)"; the list is in N5. This is the design of the script, as in chapter 10 and chapter 12 (N10).

## 7. What already works

- The question, the nine sections and one object (the book of 1824, then the memoir) are in the head; each Situation starts from the last dated act of the section before, with the interval in days (2, 42, 44, 129, 9212, 7558, 5420 days; all agree by Python).
- Each refusal that I tested is correct: no act of an engine builder toward Carnot; Girard's act is a "compte verbal", not a report; Clément's footnote is not evidence that Carnot attended the lectures; Wheal Abraham is not tied to Woolf; no "cycle" in the print of 1824; 1,41 recomputes to 1,3968; the story "ignored until 1843" is tested against the English print of 1837.
- Quotations that I opened (section 2.2) agree word for word, including the theorem of p. 38, the number of p. 82, the footnotes of pp. 98 and 116, the two minutes of the Académie and the table of p. 185.
- Ties are acts with a date and a quote. Citations ("uses of work and judgements in print") are not shown as ties.
- Not found is long and each item is placed in a section.
- Voice: no invented motive; no intensifier outside quotations.
- Both ends join: chapter 12 line 1764 announces 13.6 and 13.7 and the chapter keeps the promise; 13.9 ends on the pointer to chapter 14 (table of four vapours, p. 183) and to chapters 15 and 17.

## 8. Doubts

- Not opened by me: the Notice of 1878 (pp. 71 to 80), the *Extrait* (p. 95), the letter (pp. 67 to 70), the *Comptes rendus* of 1858 (43 votes of 60; Reech and Laboulaye), Clausius 1850 pp. 505 to 507, Barbin, Hertz, Hirsch, the *Revue encyclopédique*, the *Life of Trevithick* and the DNB. Their quotations rest on the labels IMG or OCR of the chapter. The 11 quotations that I opened agree, so the rate of faults found in the sample is 0 of 11.
- The licence of the Lamé and Clapeyron files rests on the Commons field. I did not read the MacTutor or annales.org terms.
- I did not run `render_check.py`; I checked the html only by Python (images exist, ids unique, no empty alt, no unknown MathJax macro: the commands `\Lambda`, `\Longrightarrow`, `\rm`, `\varphi` that my scan did not list as standard are valid in MathJax).
