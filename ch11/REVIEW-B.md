# Review B of chapter 11 "Sound and the two specific heats of a gas" (reviewer V-B, independent): axes E, T, L, W, O

Date: 2026-12-12. Reviewer: independent, alone, no sub-agents. Form: `ch12/REVIEW-B.md` and `ch03/REVIEW-B.md`.
File reviewed: `ch11/chapter11.md` as it stands (1588 lines; 535,486 characters; head to line 83; 8 sections 11.1 to 11.8 at lines 85, 180, 323, 490, 622, 741, 953, 1044; notation 1208; Not found 1352; problems 1365; solutions 1385; 91 notes from line 1410). Line numbers below are lines of `chapter11.md`.
Rules used: `HANDOFF.md` lines 1 to 75, `PIPELINE.md` Stage V, `ch11/BRIEF.md` (all), `CH11-PLAN.md` (the parts that the checks needed), `LEDGER.md` rows `L-T11-19` and the marks of the S6c agent, `LIVES.md` lines 3141 to 3210 (Laplace) and 3269 to 3283 (Desormes and Clément), `ch11/img/MANIFEST.md` (licence lines), `ch10/chapter10.md` §10.9 (last section), `ch12/chapter12.md` §12.1 (first section).
I changed no other file. I did not read `ch11/REVIEW-A.md`. Scratch folder: `~/AppData/Local/Temp/claude/s/ch11-reviewB/`.

How I worked. I read the head (lines 1 to 84), all of 11.1 and 11.2, 11.3 to the end of the Layer 2 and the numbers of Biot (lines 323 to 412), the Situation and Consequence of 11.4 to 11.8, the tie items of every section ((11.151), (11.209), (11.267), (11.318)), the Not found list (8 items), the problems and the solutions, and the notes that I name below. I did not read the derivations of 11.5 to 11.8 (axis P) and the tables of Delaroche and Bérard (11.4 Work). I ran word searches over the whole file for voice faults and working-process words, a scan of all LaTeX control sequences, and a count of notes per section.

## 1. Verdicts

| Axis | Score (0 to 4) | Reason | Verdict |
|---|---|---|---|
| E evidence | 3 | 8 passages opened on page images (section 2.2): all agree word for word or digit for digit. 31 weekdays and 14 intervals by Python: 0 errors. About 60 sums, ratios and ages recomputed by hand: 0 errors. Two places carry a label that disagrees with another place of the chapter (B4); working-process phrases stand in the body and notes (B2). | **FAIL** on 3 (B2, B4 needed) |
| T ties | 3 | The tie of 1806 (Gay-Lussac, Laplace, Berthollet), the Bureau's proposal of 1822 (Laplace, Arago, Gay-Lussac), Biot's engagement of 1802 and the joint work of Delaroche and Bérard are acts with a place, a date or an honest "no day", a quote and a label D. Uses of work and judgements in print are called by those names. One tie, Clément and Desormes as father-in-law and son-in-law, is stated with no quote, no note and a broken citation (B1). | **FAIL** on 3 (B1 needed); 4 after B1 |
| L lives | 2 | The two core persons are shown by dates in the Situations and the head. For Laplace the book has rows that carry a setback and a change of regime (ministry of the Interior for 43 days in 1799; the vote of April 1814; the peerage of 4 June 1814; the vacancy in the Académie française in 1816) and uses none of them (B3). Gay-Lussac's life is left to chapter 9, which the head says. Images: 13 files, each used once, all public domain by age or Public Domain Mark (section 3). | **FAIL** by B3; 3 after B3 |
| W weave | 3 | People and science sit in the same sections in 8 of 8. The return links are real: Laplace's request of 1816 for direct experiments (11.5) is followed by the Bureau's decision "sur la proposition de M. de Laplace" (11.7, Arago p. 211, which I opened); Biot's "m'ayant engagé" (1802) leads to a fitted constant; Poisson answers Laplace in 11.8. In 11.2 and 11.6 the chapter states that no contact between the persons was found. | **PASS** on 3; not 4 |
| O order | 4 | The head defines every term before use; the joins read as one story (section 4); `xref_check`, `symbol_scan`, `problems`, `units` and the eight `ep11k_numbers.py` print PASS. The symbol clash $k$ (Boyle constant of 11.2 against the ratio of the specific heats) and $\varepsilon$ is declared at the place of use (lines 232 and 346). Problems with solutions: yes (8 and 8). | **PASS** |
| Reader surface | 2 | No hype, no invented motive or dialogue (section 2.3). About 20 working-process phrases in the body and notes ("not read again", "the record's", "per the record", "the brief lists", "the sheets of chapter 11", "the manifest") (B2). | **FAIL** by B2 |

Verdict: **FAIL**. Blocking defects: **4** (B1 to B4). Each fix is a text replacement of at most one paragraph, except B3, which adds one paragraph. No section needs a rewrite. After B1 to B4 I expect E 4, T 4, L 3, W 3, O 4.

Reruns (all print PASS; none writes a file):
- `python -I code/ch11/xref_check.py`: 91 notes checked for working names and type letters; 332 lines with quotations skipped; joins 0, 1 to 7 and 9 checked; 91 definitions, 91 markers used; "numbers out of order (22)" by the design of the script; PASS.
- `python -I code/ch11/symbol_scan.py`: 0 undeclared uses; PASS.
- `python -I code/ch11/problems.py`: 65 checks; PASS.
- `python -I code/ch11/units.py`: 335 checks; flags {1: 4, 3: 2, 5: 2, 6: 5, 8: 1}; PASS.
- `python -I code/ch11/ep111_numbers.py` to `ep118_numbers.py`: 98, 132, 111, 126, 72, 84, 66 and 103 checks; each PASS.
I did not run `assemble.py`, `add_*.py`, `break_wide.py`, `build_html.py` or `render_check.py` (the last starts a server). I did not open `chapter11.html`.

Note count. The notes are 5, 27, 21, 9, 5, 6, 6, 6 and 6 for the head and sections 11.1 to 11.8. Sections 11.3 to 11.8 carry long notes that cover many sentences each; the script finds a marker in every section and a type letter in every note. I did not test each sentence of 11.3 to 11.8 for an adjacent marker, because the body names the page and the label (IMG or OCR) in the sentence itself.

## 2. Axis E and the checks

### 2.1 Decisions of the brief and the plan, tested against the text

| Decision | What the chapter does | Result |
|---|---|---|
| Gay-Lussac's paper read 15 Sept. 1806, printed 1807; the join from chapter 10 says that the time steps back (brief, "The join from chapter 10") | Line 89: "The time steps back here, by 3697 days"; 3697 days from 15 Sept. 1806 to 29 Oct. 1816 (Python: 3697). The two statements of chapter 10 that do not hold ("(1807)", "measured with Welter") are not repeated. | Pass |
| No "adiabatic", "isothermal", "gamma", "$c_p$", "$c_v$", "1.4", "335.144", "18 per cent", "the prize of 1812", "Clément-Desormes", "Laplace a count in 1806" as facts (brief rule 16) | Line 37 lists each refusal; I searched the file for each and found it only inside a refusal or a list of "Words that the record does not support". | Pass |
| The only "no change" sentence of Gay-Lussac is about a Torricellian vacuum (p. 191) | (11.11), line 158. | Pass (not opened on the image; OCR label stated in the note) |
| No claim of priority (Laplace, Biot, Poisson; Delaroche and Bérard against Gay-Lussac; Clément and Desormes against Laplace) | Lines 37, 422 to 424, (11.148), (11.267). Each print is shown with its date. | Pass |
| "Gay-Lussac and Welter measured/published the ratio" not written | Lines 37, 1190, 1203 and the Consequence of 11.7. Laplace's own words "ont bien voulu me communiquer" are quoted (opened, no. 3 below). | Pass, with N4 |
| The "example day" 1 April 1823 is a choice of the book | Stated at line 1055: "The date '1 April 1823' is a choice of this book for these counts and is not a date of publication." Chapter 12 §12.1 (line 88 of `chapter12.md`) calls it "the example day of chapter 11" and agrees. The last paragraph of chapter 11 (line 1203) uses it with no flag. | Pass, with N4 |
| Clément and Desormes are "father-in-law and son-in-law" | Line 747 states it with no source and a broken parenthesis. | Fail (B1) |
| Reading date of Poisson's memoir, 17 Aug. 1807, is read on the page image | Note 111-9 (line 1434) and ledger row L-T11-19 say IMG, leaf 320; line 422, line 482 and note 113-3 say "the record's, not read again". | Fail (B4) |

### 2.2 Quotations and dates checked on page images

Archive.org page images (leaf rule tested on each page). Scratch folder as above.

| # | Place in chapter | Quote or claim | Record | Result |
|---|---|---|---|---|
| 1 | 11.1, (11.12), line 162; note 111-25 | "j'ai pu observer, avec MM. Laplace et Berthollet, que l'air, en entrant du ballon plein dans le ballon vide, a fait monter le thermomètre, comme plusieurs physiciens l'ont déjà annoncé. On savoit que l'air en se dilatant ... et réciproquement qu'en se condensant il en dégage" | Mémoires de la Société d'Arcueil 1, p. 184 (`bub_gb_EWc7AAAAcAAJ`, leaf 197 = page + 13) | agrees word for word, with the spelling "savoit"; the top of the page also carries the sentences quoted at (11.2) ("Environ douze heures après", "que je notois avec soin"), which agree |
| 2 | 11.1, line 91; note 111-6 | Biot, "Elle fut acquise par lui en 1806, deux ans après que l'empereur l'eut promu aux premières dignités du sénat ... Berthollet y fit percer une trouée, et placer une porte, avant que Laplace arrivât" | Biot, Mélanges 1, p. 9 (`mlangesscientif00biotgoog`, leaf 24 = page + 15) | agrees; the heading "Note relative à l'habitation de M. Laplace à Arcueil" agrees. The page adds that Laplace bought the house "sans l'avoir vue, sur le rapport de Mme Laplace"; the chapter does not use it. |
| 3 | 11.7, line 971 and (11.318), line 1032; the head, line 17 | Arago: the Bureau, "sur la proposition de M. de Laplace, décida ... que les expériences seraient répétées par une Commission ... composée de MM. de Prony, Bouvard, Mathieu et moi"; Humboldt and Gay-Lussac added, "dont les expériences récentes sur la chaleur spécifique de l'air ont servi de base à la nouvelle détermination théorique de la vitesse du son que M. de Laplace a obtenue" | Annales de chimie et de physique 20, p. 211 (`s3id13207880`, leaf 215 = page + 4, as note 117-1 states for pp. 209 to 214) | agrees word for word |
| 4 | 11.7, head, line 17, line 1042; the notation | Laplace: "ces savans physiciens ont bien voulu me communiquer, m'ont donné pour ce rapport 1,3748. Les résultats extrêmes ne diffèrent pas de ce résultat moyen, d'un cent trente-sixième de sa valeur"; 287m,59; 337m,202; 337m,776; 340m,9; "3m,1" | same tome, p. 268 (`s3id13207880`, leaf 270 = page + 2) | agrees digit for digit |
| 5 | 11.5, lines 625 to 627 | Head of the note: "Lu à l'Académie des Sciences le 25 novembre 1816" (p. 162); head of the paper: "Lu à l'Académie des Sciences le 23 décembre 1816" (p. 238); "plus petite d'environ un sixième que celle qui résulte des expériences faites avec un grand soin, en 1738, par les membres de cette Académie" (p. 238) | Annales 3, Wellcome copy `s3id13207680`, leaves 166 and 242 | agrees. The copy is the later issue that the chapter names at (11.210). |
| 6 | 11.2, (11.40), line 203 | "Prop. XLVII. Theor. XXXVI." and "Pulsuum in Fluido Elastico propagatorum velocitates sunt in ratione composita ex dimidiata ratione vis Elasticae directe & dimidiata ratione densitatis inverse; si modo Fluidi vis Elastica ejusdem condensationi proportionalis esse supponatur" | Principia 1687, p. 363 (`philosophiaenat00newt`, leaf 377 = page + 14) | agrees word for word |
| 7 | all dates | 31 weekdays (15 July 1686 Gregorian, 13 to 25 Mar. 1738 and 16 Apr. 1738, 1 vendémiaire an X = 23 Sept. 1801, 19 Aug. and 17 Sept. 1802, 15 Sept. 1806, 9 July and 17 Aug. 1807, 7 Jan. 1811, 20 Jan., 3 Feb. and 31 July 1812, 31 Jan. and 23 Dec. 1813, 29 Oct., 25 Nov. and 23 Dec. 1816, 10 Sept. 1821, 21 and 22 June and 24 July and 6 Nov. 1822, 5 Jan. 1819, 29 Apr. 1822, 5 and 7 Mar. 1827, 1 Apr. 1823) | Python (`wd.py` in the scratch folder) | 0 errors |
| 8 | all intervals | 336, 297, 378, 14, 179, 363, 755, 1394, 28, 12, 22, 33, 3697, 1459, 1488, 1795, 105, 284, 53, 1263, 2617, 1247, 2864 days; the ages of Laplace, Gay-Lussac, Poisson, Delaroche, Bérard, Desormes, Clément and Welter on the dates of the head and of 11.4, 11.5, 11.6 and 11.7 | Python and by hand | 0 errors |

Numbers recomputed (axis E, not axis P): Newton's chain 11 890, 29 725, 186 768, 979.12, 1088, 1142.4, 968; 1142 × 811/864 = 1071.9; 1072 − 1038 = 34 pieds = 3.28 per cent; the memoir's 11 756/68, 11 756/68¼, 14 636/84½ (172.88, 172.249, 173.207); 337.18/282.42 = 1.1939; 54.76/337.18 = 0.1624; Gay-Lussac's $\Delta$ and the four fractions 4.9, 16.3, 10.7, 3.4 per cent; the ratios 1.508, 0.918, 0.951, 1.328, 0.862, 0.966 and the bounds 1.488 to 1.529 and 1.551 to 1.627; $R = 5.0/0.61 = 8.197$ with the bound 8.049 to 8.347; Biot's $(1038/915)^2 - 1 = 0.2869$, $(1080/915)^2 - 1 = 0.3932$, $240 \times 0.2869 = 68.856$; 0.2498, 0.2813, 0.2697 give a mean of 0.2669 and a spread of 12.6 per cent; 9549.6/54.6 = 174.90; $287.59\sqrt{1.3748} = 337.2046$; 3.174/340.889 = 0.931 per cent; 8.92/3.174 = 2.81. All agree with the text.

### 2.3 Voice and working words

Search of the whole file (case-insensitive) for "remarkable", "striking", "famous", "devoted", "surely", "unfortunately", "careful", "notable", "obviously", "clearly", "it can be shown", "easy to see": 3 hits (lines 653, 783, 971), all inside a quotation or its translation. No invented motive, thought or dialogue in the prose. No "EVIDENCE.md", "LEDGER.md", "LIVES.md", "CH11-", "main agent", "S6c", "step 6", "the frame", "the plan" anywhere. The words "Gap:", "Layer 1", "Layer 2", "the flags H, U, D" and the code tags are the book's own method and stay. The working-process phrases that remain are in B2.

### 2.4 Accounts that disagree

Shown on both sides and not chosen: the birth of Laplace (23 or 28 March) and of Gay-Lussac (6 September or 6 December); 4 to 6 degrees, 6, 7.5 and +6 for the temperature of 1738; 1,3748 against 1,3750, 1,354, 1,37244, 1,3492, 1.5 and 1,4254; 345.35 printed against 345.892 computed; the five printed figures of the heat of space of Clément and Desormes; Biot's 0,3922 against 0,3932 and 94,3 against 94.128; the order of the names on each print. "Not found" has 8 items (about 70 separate absences), each placed in a section.

## 3. Images (axis L, documentary images)

- The chapter holds 13 image files in `ch11/img/` (plus `MANIFEST.md`) and the body uses 13 `img/` paths: each file once. Four SVG figures are drawn (`fig/`): the timeline (Fig. 11.1), the speeds, the pressures and the ratios (Fig. 11.13). 13 `<figure>` elements in the body.
- Licence. The manifest records, for each file: Commons "Public domain" (Gay-Lussac lithograph by Delpech, who died 1825; Laplace by Guérin; Berthollet engraving by Conquy, who died 1843; Biot lithograph; Poisson drawing by Marcellot, 1804; Poisson lithograph in the Ghent collection; Newton title page) or the Public Domain Mark 1.0 (Wellcome copies of the Annales, tomes 3, 20 and 23) or public domain by age (Principia of 1687, `philosophiaenat00newt`; Journal de physique 89 of 1819, BHL scan). The manifest lists as excluded: CC BY-SA photographs of Montlhéry, the CC0 Carnavalet items, Wellcome files under CC BY 4.0, all Gallica and BnF sources, the Kneller copy. No `jstor-*` scan; no Gallica or BnF file; no file public domain only in the US. I did not re-read the live Commons licence fields (the manifest quotes the API of 2026-12-12). Result: pass.
- Captions. Each caption says what the image shows and what the record of the image says. Identity rests on the Commons title or the file for the Laplace painting, the Poisson drawing and the Gay-Lussac lithograph, and the captions say so. Date gaps are stated: the Laplace painting is 11 years after his death, the Berthollet engraving 11 years after his; "None of the three pictures is a likeness of 1806"; the Biot portrait shows "a man of about 81", "not a likeness of 1802". The page scans state that the copy of tome 3 is a later issue and that the imprint of tome 23 cannot be read.
- Caption wording. Fig. 11.2 and Fig. 11.3 refer to "the manifest" (a working file; B2).

## 4. Axis W and O: the joins

I applied the check of the brief (rule 11): the last paragraph of one section and the first of the next share a named person, a dated document, a named quantity or the object.

| Join | Last paragraph and next first paragraph | Result |
|---|---|---|
| 0 (chapter 10 §10.9 to 11.1, line 89) | Chapter 10's last paragraph (line 1084 of `chapter10.md`): Avogadro's title of 1816, Plana's letter of Tuesday 29 Oct. 1816, Gay-Lussac's paper "read on Monday 15 Sept. 1806, printed in 1807", the ratio of 1822 that Laplace prints as the mean of four experiments. Chapter 11 starts on the same four items, says "The time steps back here, by 3697 days" (agrees with Python) and does not take over the two statements that chapter 10 makes and the record does not support. | Pass |
| 11.1 to 11.2 (lines 178, 182) | The sentence "en se condensant il en dégage" (p. 184, opened) returns in 11.2 as the question; the time steps back by 119 years (1806 to 1687). | Pass |
| 11.2 to 11.3 (lines 321, 327) | The memoir of 1738 ("64 years after") and Newton's factor; Biot fructidor an X. | Pass |
| 11.3 to 11.4 (lines 327, 492) | 11.3's last paragraph hands the question to 11.4; 11.4 says "The time steps back" and names the print of Biot in 1816 as the link. | Pass |
| 11.4 to 11.5 (lines 614, 626) | The data 1.0058 m, 0.7405 m, 1.2396, 1.4954 (secant) and the name "La Roche et Bérard"; 11.5 begins from "The data of 11.4 are the first link." | Pass |
| 11.5 to 11.6 (lines 737, 745) | Laplace's request on p. 241 for direct experiments; 11.6 steps back from 23 Dec. 1816 to Sept. 1812 and says that "No print read connects" the request with the memoir. | Pass |
| 11.6 to 11.7 (lines 953, 957) | "Two items stay open": the request of 1816 and the number 1,354; 11.7 reads the first direct experiment. | Pass |
| 11.7 to 11.8 (lines 1040, 1048) | The numbers 340.889, 1,3748 and the gap 3.1; 11.8 begins from them. | Pass |
| 9 (11.8 to chapter 12, lines 1203, `chapter12.md` 90) | Chapter 11 ends on "Laplace's 337.715 metres a second against the observed 340.889, a gap of 3.174" and the ratio 1,3748 "as Laplace communicates it"; "Chapter 12 §12.1 goes back to Monday 29 May 1815, which is 2864 days before Tuesday 1 April 1823". Chapter 12 §12.1 opens on the same numbers, the same 2864 days (Python: 2864; 29 May 1815 is a Monday, 1 April 1823 a Tuesday), the same refusal of "measured" for Gay-Lussac and Welter, and the "example day". The prize question of Monday 7 Jan. 1811 stands in both (755 days to 31 Jan. 1813: Python 755). | Pass; the last paragraph should carry the flag of line 1055 (N4) |

Order within a section. Each Situation names its date, persons and object; each Work gives the layers (Layer 1 with the "Gap:" lines, Layer 2 where Layer 1 has a gap); each Consequence lists what the section settles, what it leaves, and "Words that the record does not support". The first uses of $b$, $\delta_\downarrow$, $\delta_\uparrow$, $v_N$, $h$, $\kappa$, $s$, $\alpha$, $\beta_{\rm B}$, $\varepsilon_{\rm B}$, $\Phi$ are declared at the head of the Work or in N6 (the script checks: 0 undeclared). The letter $k$ has two meanings in two sections (the local Boyle constant of (11.42), the ratio of the specific heats from 11.5); line 346 declares it.

## 5. Blocking defects

### B1. Line 747 (and line 945, item 7): the tie of Clément and Desormes is stated with no source, no quote and a broken citation (T, E)

The Persons paragraph of 11.6 opens "two men, father-in-law and son-in-law (, later sources; one doubt is stated below)". The parenthesis has lost its citation (it begins with a comma), the sentence has no note marker, and no quote or label stands anywhere in the chapter for this tie. The rule (HANDOFF rule 4; brief rule 2) is one source, one short quote, one label D, R or H. The ledger has it: row `11:L-V11-19` (tie `11:T-10`): Thépot, "dont il devait épouser la fille" (type H, extract, SEC); Clément's own list, "son ami et beau-père" (type D, undated, as the row gives it); the death record read on a municipal page, "il était célibataire", is a doubt of a page, not of a document of the time; the date of the marriage is not found (`LIVES.md` line 3281). The age gap that the paragraph draws (1 year 7 months 9 days; Python agrees) is a comparison by this book and is fair as it stands.

Old (line 747, first clause): `two men, father-in-law and son-in-law (, later sources; one doubt is stated below).`
New: `two men who are named as father-in-law and son-in-law in later sources. Thépot writes that Clément met Desormes, "dont il devait épouser la fille" (type H, a dictionary article, read as an extract: SEC), and a list of his works that Clément wrote himself, undated, calls Desormes "son ami et beau-père" (type D, as the ledger row gives it); no date of the marriage was found, and one doubt is stated below.[^116-7]`
And add the note: `[^116-7]: Thépot, "Clément, Nicolas, dit Clément Desormes (1778-1841)", in *Les professeurs du Conservatoire national des arts et métiers*, tome 1: "dont il devait épouser la fille" (type H, SEC); Clément's own list of works: "son ami et beau-père" (type D, undated, SEC). 11:L-V11-19, 11:T-10. The doubt: a municipal page cites the death record of Desormes, "il était célibataire". The relation is a tie of family, not an act with a day.`

### B2. Working-process phrases in the body and the notes (reader surface)

The reader does not know what "the record" in the sense of an earlier reading, "the brief", "the sheets of chapter 11" or "the manifest" are. Chapter 12 has none of "not read again", "the record's" or "per the record"; chapter 11 has them in the places below. (The plain use "the record has no document" stays; chapters 3, 10 and 12 use it.) `xref_check` does not catch these phrases; add "not read again", "the record's", "per the record", "by the record", "the brief" and "manifest" to its list of working names, with the skip of quoted text.

| Line | Phrase | Replace by |
|---|---|---|
| 102, 195, 340 | "the other pages are read as the record gives them, and each note says which" | "the other pages are cited from an earlier reading of the scan, and each note gives its label, IMG or OCR" |
| 422 | "(as the record gives it, not read again)" and "the reading date is the record's and is not read again" | "(OCR; page image not seen)" and "the reading date is the one printed at the head of the memoir (p. 319, IMG; §11.1)" (see B4) |
| 482 | "The reading date 17 August 1807 of Poisson's memoir: the record's, not read again." | delete the sentence (see B4) |
| 496, 747 | "are from later sources and are not read again" / "were not read again" | "are from later sources and are not documents of the time" |
| 594 | "(the Avertissement of 1819; the record's reading, not read again)" | "(the Avertissement of 1819; OCR; page image not seen)" |
| 616 | "which the record gives and this section did not read again: 11.5 reads it" | "which p. 240 prints: 11.5 reads it" |
| 895 | "(second-hand, from the record)" and "The formula is the record's:" | "(second-hand; OCR)" and "The formula is Poisson's, as read second-hand:" |
| 915 | "(the record's words; p. 126)" | "(Laplace's words; p. 126, second-hand)" |
| 1412 (note 110-3) | "(the sheets of chapter 11)" | delete |
| 1442, 1458 | "(IMG, per the record; this book did not open leaf 200)" and "(IMG per the record; ...)" | "(IMG, read by an earlier reader of the scan; this book did not open leaf 200)" |
| 1470 | "by the record" (twice) | "(OCR)" and delete "the record gives no count for \"Laplace\" over the whole text, and the section relies on the two passages that the record cites" or write "the count for \"Laplace\" was not made; the two passages are pp. 182 and 184" |
| 1534 | "(the date as the record gives it from the title leaf; this book did not read again the title leaf)" | "(the date of the title leaf; the title leaf was not opened by this book)" |
| 1544 (note 115-2) | "The brief lists the cahier months of Laplace's note as a point to resolve before print; it is not resolved here." | "The cahier month of the note and of the paper was not found." |
| 1546 (note 115-3) | "from later sources in the record (type R or H, not read again)" | "from later sources (type H; not documents of the time)" |
| 1554 (note 116-1) | "The record's rule \"idx = page + 9\" holds for the first part; for p. 428 the record lists idx 439, which is ..." | delete both sentences; the tested leaf rule that precedes them stays |
| 1562 (note 116-5) | "The record's own reading of the second part stops at p. 429." | delete |
| 97, 192, 213, 763, 977, 1146 (captions and the note of Fig. 11.5) | "the manifest" (Fig. 11.2: "the manifest of chapter 9 reads as \"Belliard\""; Fig. 11.3: "the manifest gives its Commons names ... the manifest does not name the library"; Fig. 11.4: "the manifest and the chapter number the proposition differently"; line 763: "per the manifest"; line 1146: "the manifest says that the name is not printed") | "the file list of chapter 9 reads it as"; "the file list gives ..."; "the file list does not name the library"; and so on. Name the Commons file title where a name is needed. |

### B3. Laplace's life in this chapter is a list of dates (L)

For Laplace the Situations give birth, death, the house at Arcueil (Biot), the Académie française (11 April 1816), the Chamber of Peers (4 June 1814), the presidency of the Bureau (5 January 1819) and the funeral. They give no setback, no change and no stake. Line 630 says that the election of 1816 and the seat of 1814 "are used for the life only", and uses them for nothing. `LIVES.md` lines 3148 to 3210 hold rows that carry a setback and a change, each with a type and a label (H, SEC; one is a document of the Bureau). The rubric of axis L asks for them for a core person. No stake of Laplace in the sound work is found (the lives sheet says so), and none is invented.

Add one paragraph after line 630 (Situation of 11.5). Dates and weekdays are from the lives sheet; I checked them by Python (12 Nov. 1799 a Tuesday; 25 Dec. 1799 a Wednesday; 43 days; 4 June 1814 a Saturday; 11 Apr. 1816 a Thursday). Add the 43 days to `ep115_numbers.py` §A so that every printed number has a script.

New: `Laplace's career in these years is known from later sources only (type H, dictionary extracts, SEC). He filled the functions of minister of the Interior from Tuesday 12 November to Wednesday 25 December 1799, 43 days, and was replaced by Lucien Bonaparte ("remplit pendant quelques jours les fonctions de ministre de l'Intérieur", "vite remplacé par Lucien"; Robert and Cougny). In April 1814 he "vota la déchéance de l'empereur", and on Saturday 4 June 1814 Louis XVIII named him to the Chamber of Peers; the dictionary gives a reason for the second, which this book does not repeat because no document of the time carries it. On Thursday 11 April 1816 he was elected to the Académie française, to a place that a royal ordinance of 21 March 1816 had made free by the exclusion of eleven members. These are three regimes, Republic, Empire and Restoration, in 17 years, and the sound work of this chapter was done within them.[^115-3b]` (Check the wording of the quotations against `LIVES.md` lines 3160 to 3175 before use; the dictionary quotations in my text are those of the sheet.) Note `[^115-3b]`: the sources, the types H and SEC, the rows `11:L-V11-…` of the sheet, and "no statement of Laplace about a stake in the sound work was found".

### B4. Lines 422, 482 and note 113-3 (line 1518): the reading date of Poisson's memoir has two labels (E)

Note 111-9 (line 1434) and the ledger row `L-T11-19` read "Lu à l'Institut le 17 août 1807; Par M. Poisson." on the page image (type D, IMG, leaf 320). Line 422, line 482 and note 113-3 call the date "the record's, not read again" and "those of the record". The date is one fact with one label. Use the label of 11.1: type D, IMG, p. 319, leaf 320; replace the three phrases as in the table of B2 and, in note 113-3, `The reading date Monday 17 August 1807 and the age are those of the record, 11:L-T11-19, 11:L-T11-20, computed by this book` by `The reading date, Monday 17 August 1807, is printed at the head of the memoir (p. 319, IMG, leaf 320; 11:L-T11-19); the age is computed by this book`.

## 6. Non-blocking items

N1. Line 1203 (last paragraph): "It rests on the word of two chemists whose paper is not in print." is an impression, and "whose paper" takes for granted that a paper exists. Replace by "No print by Gay-Lussac or by Welter gives that ratio; it rests on Laplace's sentence of 1822 (p. 268)." The same paragraph can carry the flag "(the example day of §11.8)" after "Tuesday 1 April 1823", because a reader who reaches chapter 12 meets "example day" there.

N2. Line 1032 (11.318): "The tie between Laplace and the measurement is therefore of three kinds". A tie is between persons. Write "Laplace's acts toward the commission are of three kinds: ...". The proposal is an act of Laplace toward the Bureau (Arago p. 211, opened); the use of the result is a use of work.

N3. Line 499 (11.4): "Three attempts are in the record, by three methods: ... The third, by Clément and Desormes, is not in this record beyond the date and the verdict of 1819, and is not discussed." Section 11.6 reads their memoir. Replace the last sentence by "The third, by Clément and Desormes, is read in 11.6; this section has its date (September 1812) and the verdict of 1819 only."

N4. Line 5 (head, Places): "the house that Laplace bought in 1806" is stated as a fact; the only source is Biot's note of 1850, printed 1858 (type R, opened: p. 9). Add "(Biot, type R; §11.1)".

N5. Note 115-2 and line 625. A note "read on 25 November" that Laplace himself cites as in the "Cahier d'octobre" (p. 241) is a conflict that the body leaves to a note. The note says the cahier "was issued after the day of reading"; it is an inference. Put one sentence in the Situation of 11.5: "The head of the note gives 25 November 1816 and p. 241 calls its cahier 'd'octobre'; this book does not decide how the two agree." (I opened p. 162 and p. 238: both heads agree with the chapter; I did not open p. 241.)

N6. The tie of 1806 (11.12). The place (Arcueil, "cabinet de physique de M. Berthollet") is from p. 182 (OCR; I opened p. 184 only), the presence "avec MM. Laplace et Berthollet" from p. 184 (opened). The chapter correctly says that no day is printed. No change; the label of p. 182 is IMG per the earlier reading and is not opened here.

N7. 11.1 line 102 says that this book compared pages 180, 182 to 184, 188 to 191, 195, 196, 199, 201 and 202; the body carries "IMG" for pp. 185, 187 and 200 to 201, which are not in that list. The label is that of the earlier reading, which the brief allows (rule 3). One sentence in the note would remove the doubt: "pp. 185, 187 and 200: IMG in an earlier reading, not opened again by this book."

N8. The numbers (11.1) to (11.8) are also section numbers 11.1 to 11.8; the text separates them by "section" and "§", and `xref_check` counts 21 citations of "(11.1) to (11.8)" that must be equations of 11.1. As in chapter 12 N5: no change in this pass; a book-level rule for the main session.

N9. "The saved code" occurs 13 times (notes, "Not a claim about the past"). Chapters 3, 10 and 12 use it 6, 2 and 6 times. It names the script of the code tags, so it is the book's own method; keep, or write "the script named in the code tag".

N10. Fig. 11.1 caption is about 330 words. It states what the figure draws, each interval and the break of the axis. It could lose the sentence that lists the chapter's other dates (licence of the *Principia*; death of Laplace), which the head carries. Optional.

N11. The W score is 3, not 4. The reason is the record: 11.2 and 11.6 state "no contact" for Newton and the Académie, and for Laplace and Clément and Desormes. A return link that exists and is not used: Arago p. 211 (opened) says that Gay-Lussac's "expériences récentes sur la chaleur spécifique de l'air ont servi de base" to Laplace's new determination. Line 1032 and line 971 use it; the end of 11.5 could point forward to it in one sentence ("§11.7 reads what the Bureau did about this request").

## 7. What already works

- The head (lines 1 to 83) gives the question, the plan of eight sections, the dated events, about 20 explicit refusals ("does not write ...") and a table of units that says "No modern value is used". Each refusal that I tested is correct.
- Every opened quotation agrees with the page image, to the spelling ("savoit", "Berthollet y fit percer une trouée", "Prop. XLVII. Theor. XXXVI.", "d'un cent trente-sixième"). The two reading dates of Laplace (25 November and 23 December 1816) and the commission of the Bureau (Arago p. 211) agree with the print.
- Every date is computed: 31 weekdays and 23 intervals by script and by Python. The chapter says that the Gregorian date of the licence of the *Principia* is 15 July 1686 and that Gay-Lussac's and Laplace's birth dates differ by source, and it carries both ages.
- Ties are acts with a quote and a label (1806; the Bureau of 1822; Biot's "m'ayant engagé"; the joint title of Delaroche and Bérard), and the negative ties are said in so many words ("No personal contact between Laplace and \"La Roche et Bérard\" was found", (11.209)).
- Nothing is corrected silently: Biot's 0,3922 against 0,3932 and 94,3 against 94.128; Laplace's 345.35 against 345.892; Poisson 1808 p. 362; the five figures of the heat of space are shown print against computed.
- The joins read as one story, including the two outside joins (chapter 10 to 11.1; 11.8 to chapter 12), which agree with the texts of chapters 10 and 12 on all items I checked.
- Images: 13 public-domain files, each used once, each with a caveat caption; the licence rules of the book are met on the manifest.
