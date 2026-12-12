# Review B of chapter 10 (reviewer V-B, independent)

Files read: `ch10/chapter10.md` (1423 lines; read in full except the 80 notes, of which about 55 were read), `ch10/BRIEF.md`, `ch10/img/MANIFEST.md`, `ch10/FIGURES.md` (first 60 lines), `CH10-PLAN.md` (section 4), `PIPELINE.md` (rules, stage V, W1b), `HANDOFF.md` (lines 1 to 75), `BOOK-DESIGN.md` Part 2, `CHAPTER-LIST.md` (chapter 11), the end of `ch09/chapter09.md` (lines 1233, 1406, 1460), `ch09/REVIEW-B.md` (form).
Sources used: `EVIDENCE.md` PART 15 (grep; the rows E42 to E56 read), `LEDGER.md` chapter 10 rows (lines 10224 to 10246), `LIVES.md` (grep), archive.org page images (Avogadro 1811 p. 58 and p. 64, `bub_gb_MxgTAAAAQAAJ`; Gay-Lussac 1809 p. 216, `bub_gb_Nl87AAAAcAAJ_2`), the live Commons tags of the 8 Commons files.
Method: I reran the 4 scripts of `code/ch10` that write nothing (`xref_check`, `symbol_scan`, `problems`, `units`): all print PASS (xref_check: 80 notes, 80 markers used; symbol_scan: 0 undeclared uses; problems: 71 checks; units: 624 checks, 0 failures). I checked the weekday and the interval of every dated sentence I met, by Python (`ch10_wd.py` in the scratch folder): 0 errors. I matched about 110 distinctive quoted phrases of the body against the record: 1 miss that is a real defect (B1). I did not run `assemble.py`, `add_figures.py`, `build_html.py` or the `ep10*_numbers.py` scripts. I wrote no other file. `git status` shows no change to the chapter files by me.

## 1. Verdicts

| Axis | Score (0 to 4) | Reason |
|---|---|---|
| E evidence | 3 | Quotes, dates and labels agree with the page images and with PART 15 where I checked. One quoted sentence has the wrong spelling of the key word (B1). One pair of sentences disagrees on fluorium (B3). |
| T ties | 4 | The decisions hold: "met at Arcueil" is type D and "friends" is not used as a tie; Dalton and Gay-Lussac are two prints in two directions (note 101-2); the Humboldt and Gay-Lussac tie is a letter of 28 Oct. 1805 (type D) and the meeting at Arcueil is type R through type H (note 101-6); no citation is shown as a personal tie. |
| L lives | 3 | The 13 images match `MANIFEST.md`, each is used once and each licence tag was read live (public domain; no CC BY, BY-SA, BY-NC or CC0; no jstor, Gallica or BnF file). The two Google scans are allowed by W1b and each caption says so. The bust of Avogadro keeps the PD-old-assumed caveat. |
| W weave | 3 | People and science are in the same sections. The hand-on to chapter 11 names Gay-Lussac with no stated tie to chapter 11 (N2). |
| O order | 3 | The join to chapter 9 is exact (date, person, object). The join of 10.5 to 10.6 describes the end of 10.5 wrongly, and two sentences send the reader to 10.5 for what is in 10.4 (B2). |
| Reader surface | 2 | Working-process words in 6 places (B4). One stray punctuation mark in a body sentence (B5). |

Verdict: FAIL. Blocking defects: 5 (B1 to B5). Each fix is a text replacement. No section needs a rewrite. After B1 to B5, I expect PASS with E 4, O 4.

## 2. Axis E checks

Decisions of the plan, tested against the text.

| Decision | What the chapter does | Result |
|---|---|---|
| Gay-Lussac's memoir read on Saturday 31 Dec. 1808 at the Société philomathique, not the Institut | Head, 10.1 and note 100-1 quote p. 207: "Lu à la Société Philomatique, le 31 décembre 1808" (IMG). Weekday and the 4937-day interval agree with Python. Note 101-14 says no document gives the sitting days of the Société. | Pass |
| No priority claim between Ampère and Avogadro, Dalton and Gay-Lussac, Berzelius and Avogadro | Test (b) (10.377) says both statements rest on Ampère's word and that no second witness exists. Note 101-2 gives Gay-Lussac's footnote and no reply. | Pass |
| "Avogadro's law", "Avogadro's hypothesis" and "ignored for fifty years" not used | The head (line 41) refuses "ignored for fifty years" and writes "not noticed in the sources read". Note 100-5 gives the name of the law as first met in Nernst's title of 1893 (second hand). The essay's own "notre hypothèse" is quoted. Two uses remain in a claim label and in a translated quotation (N1). | Pass with N1 |
| Date "1819" is not Avogadro's paper | The paper of Avogadro is "Lu à la séance du 14 février 1821" (note 100-1, p. 1, IMG). | Pass |
| First printings, period spelling ("atôme", "oxigène") | One failure (B1). | Fail (B1) |
| Equal numbers not credited to Gay-Lussac | Line 180 and note 100-5: no sentence of the memoir or of the abstract states it (search of the pages read). Dalton p. 556 states it as a condition (note 100-4). | Pass |
| Berthollet and Dalton (plan D36) | The motive is not claimed; the memoir p. 209 is quoted as "M. Berthollet l'a déjà fortement combattue" (line 160). | Pass |

Quotations and numbers checked on page images.

| Item | Place | Result |
|---|---|---|
| "L'hypothèse qui se présente la première à cet égard, et qui paroît même la seule admissible, est de supposer que le nombre des molécules intégrantes dans les gaz quelconques, est toujours le même à volume égal, ou est toujours proportionnel aux volumes" | Avogadro 1811 p. 58 (leaf 63) | Agrees with the quotation of note 100-4. The opening sentence cites "Mémoires de la Société d'Arcueil, tome II", as the chapter says. |
| "13 + 5 / 2 = 8, ou, plus exactement, 8,119" | Avogadro 1811 p. 64 | The misprint is on the page. My reading of the glyph does not decide between 13 and 15, as note 105-3 says. Agrees. |
| "d'où il suivroit, d'après notre hypothèse, que sa molécule ... seroit composée de 3 molécules d'azote et 5 d'oxigène" and the figures 57,542 and 4,21267 | Avogadro 1811 p. 64 | Agrees |
| "La première et la dernière de ces proportions diffèrent peu de celles de 100 à 50 et de 100 à 200 ... je me suis assuré qu'elle est entièrement nulle", 50 of azote left, "M. Bérard à Arcueil", table 100 and 50, 100 and 100, 100 and 200 | Gay-Lussac 1809 p. 216 | Agrees with line 229 and note 101-19 |
| The "atôme" of Gay-Lussac | Gay-Lussac 1809 p. 209, as shown in the figure caption of FIGURES.md | The page prints "atôme", the body prints "atome" (B1) |
| Weekdays and intervals of the dated sentences | Python (`ch10_wd.py`) | 0 errors |

Image licence check (W1b). The Commons tags were read live. Each of the 8 Commons files answers "Public domain" with no CC BY, BY-SA, BY-NC or CC0 tag. The 3 Internet Archive items carry a Public Domain Mark, a rights line "Creative Commons, Public Domain Mark" (Wellcome) or `NOT_IN_COPYRIGHT`. No `jstor-*` item, no Gallica or BnF file and no Wellcome CC BY file is used. Result: pass.

## 3. Blocking defects

### B1. Line 160: "atome" for "atôme" in a quoted sentence (E, quote of the first printing)

The sentence is quoted as Gay-Lussac's own French. The page (p. 209, Google scan leaf 218) prints "atôme" twice in it. Note 101-18 (line 1309) already spells "atôme" for the same two places. The decision of the plan is to quote the first printing with its period spelling.

Old (line 160):
`qui "a émis l'idée que les combinaisons entre deux corps se font, de manière qu'un atome de l'un s'unit à un atome de l'autre, ou à deux, ou à trois"`

New:
`qui "a émis l'idée que les combinaisons entre deux corps se font, de manière qu'un atôme de l'un s'unit à un atôme de l'autre, ou à deux, ou à trois"`

Lines 147 and 180 write "atome" in quotation marks as the name of a searched word (a word count); leave them. Line 1309 already carries both spellings with their places and needs no change.

### B2. Joins and cross-references to 10.5 (O)

(a) Line 687, the first sentences of 10.6 ("Situation"), say that 10.5 "ended on a footnote that follows the memoir of Davy read on Thursday 21 Feb. 1811". 10.5 ends with the section "Consequence" (the last paragraph of the essay, section VIII, p. 76) and the finding that no reply of Dalton, Gay-Lussac or Berthollet to the essay is found (line 681). The reading of Davy's memoir of 21 Feb. 1811 is in 10.4 (line 478), not in 10.5.

Old (line 687):
`§10.5 ended on a footnote that follows the memoir of Davy read on Thursday 21 Feb. 1811. The person who is carried over is Humphry Davy, who was in Paris in the winter of 1813 to 1814.`

New:
`§10.5 ended on the last paragraph of the essay and on the finding that no reply to the essay is found. The person who is carried over is Humphry Davy, whom the essay names in two footnotes (p. 65 and p. 71) and in the text of p. 70, and who was in Paris in the winter of 1813 to 1814.`

(b) Line 315 (in 10.2) says "the reading by Davy that 10.5 meets, on Thursday 21 February 1811". Note [^102-6] (line 1331) says "is the subject of 10.5". Both name the wrong section.

Old (line 315): `the reading by Davy that 10.5 meets`
New: `the reading by Davy that 10.4 meets`

Old (line 1331, note 102-6): `is the subject of 10.5.`
New: `is the subject of 10.4.`

### B3. Lines 846 and 850: the chapter says two things about fluorium (E)

Line 846 says that of the 63 comparisons "the 3 that are not [within the tolerance] are arsenic from the sulphide, the oxygen per 100 of arsenic with 89, and the fluorium radical in oxygen units". Line 850, 4 lines on, says "By the half-unit method of all printed inputs, the fluorium line agrees, and only arsenic is a real difference". Note 107-4 (line 1395) says both. The two sentences are consistent only if the reader sees that two methods are in use. The reader of line 846 does not.

Old (line 846, end of the paragraph):
`the 3 that are not are arsenic from the sulphide, the oxygen per 100 of arsenic with 89, and the fluorium radical in oxygen units.[^107-4]`

New:
`the 3 that are not are arsenic from the sulphide, the oxygen per 100 of arsenic with 89, and the fluorium radical in oxygen units. The tolerance is set by this book for each comparison and is not the half-unit; by the half-unit method of all printed inputs the fluorium line agrees (see the fluorium paragraph below) and only arsenic is a real difference.[^107-4]`

### B4. Working-process words in the body and notes (reader surface; the rule of ch08 B3 and ch09 B6)

Six places. Each says what the author did in the work, not what the record shows.

| Line | Old | New |
|---|---|---|
| 1072 | `The images of the table of 1814 were seen at the first reading of the source and were not opened again for this section.` | `The table of 1814 was read on page images (note 107-3).` |
| 1104 | `The first list was $V$, $d$ (density), $m$ (the mass of a molecule) and $n$.` | `The symbols considered were $V$, $d$ (density), $m$ (the mass of a molecule) and $n$.` |
| 1132 | `a second reading of the same journal, made for this chapter from a secondary text, has Gay-Lussac on 7, 8 and 14 July.` | `a reading of the same journal in a secondary text has Gay-Lussac on 7, 8 and 14 July.` |
| 1389 (note 106-5) | `image seen at the first reading of the scan; this book did not open the scan again.` | `image seen.` |
| 1397 (note 107-3) | `images seen at the first reading of the scan` | `images seen` |
| 1421 (note 109-4) | `(images seen at the first reading; Type D)` | `(images seen; Type D)` |

Note 109-3, 102-7 and 103-1 say "page images not opened" or "not read" for a named source. That states what the record was read on, and it may stay.

### B5. Line 545: stray punctuation in a body sentence (reader surface)

Old: `the masses of the radicals of sulphur and phosphorus, of iron and of the other metals,. Those are read in 10.5.`
New: `the masses of the radicals of sulphur and phosphorus, of iron and of the other metals. Those are read in 10.5.`

## 4. Non-blocking items

N1. Line 1076, the label of test (e) is `"Avogadro's hypothesis was not noticed."`. It is a claim under test, in quotation marks, and the section refuses it ("Not supported as a general statement"). Add one clause to the label for a reader who meets the name only here: `(the usual name; the essay says "notre hypothèse")`. Line 1025 quotes Guareschi's "Avogadro's law" in translation, as his words; that is fine.

N2. Line 1084 (hand-on to chapter 11). `CHAPTER-LIST.md` gives chapter 11 the persons Laplace, Gay-Lussac, Poisson, Biot, Delaroche, Bérard, Clément, Desormes and Welter. It does not name Avogadro or Plana. The hand-on gives chapter 11 one title (Avogadro 1816) and the name of Gay-Lussac, but it does not say what Gay-Lussac has to do with the specific heat of gases in chapter 11. Add one sentence: "Chapter 11 does not treat Avogadro or Plana; it takes up the subject, the specific heat of gases, with Gay-Lussac among its persons." The sentence of line 1084 on Plana ("read the manuscript and made an objection") rests on note 109-5 (Plana to Avogadro, 29 Oct. 1816; Bidone showed him a letter of 26 Oct.). I did not check "read the manuscript" against the letter.

N3. `ch09/chapter09.md` line 1233 says that Gay-Lussac read his memoir "at the Institut" on Saturday 31 Dec. 1808. Chapter 10 states that it was the Société philomathique (head, 10.1, note 100-1). I did not edit chapter 9. The main agent should decide whether to change one word in chapter 9 (`at the Société philomathique`) or to keep the explanation in chapter 10. Chapter 9 lines 1406 and 1460 are correct.

N4. `xref_check` reports "numbers out of order (4): 10.91, 10.92, 10.93, 10.94" and still prints PASS. This is by design of the script (equations of the notation block cited earlier); I did not test it further.

N5. Several notes name a source as "OCR; page image not seen" (for example 101-4, 101-5, 101-6, 102-4, 109-1, 109-2). They are labelled correctly and carry type D, R or H. The claims that rest on them (Humboldt's letter of 28 Oct. 1805, Cuvier's report, Davy's discourse of 1826) are worded as "names", not as exact quotation of a page. Opening the page images would raise E to 4 for those lines. Not blocking.

N6. The note 100-3 counts "31 dated events" for Avogadro and "19" for Ampère. I did not recount.

## 5. What already works

- The head (lines 1 to 83) states the question, the decisions and the refusals of the chapter before the first section.
- Each section opens with a "Situation" that names its date, person and object, and 10.1 joins chapter 9 by one date, one person and one object.
- Printed and computed numbers stand side by side with flags H, U and D, and the sources of conflict ("13 + 5", 108.9 against 111.54, 6.5375 against 7.5372) are shown, not corrected silently.
- Every claim about the past carries a type label D, R or H, and each model or comparison by this book carries a status label in square brackets.
- Notation N1 to N6, the Not found list, 71 checked problems and their solutions agree with the text.
