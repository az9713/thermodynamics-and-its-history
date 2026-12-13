# Review B of chapter 12 "Dulong and Petit: the heat of atoms" (reviewer V-B, independent): axes E, T, L, W, O

Date: 2026-12-12. Reviewer: independent, alone, no sub-agents. Form: `ch10/REVIEW-B.md` and `ch03/REVIEW-B.md`.
File reviewed: `ch12/chapter12.md` as it stands (2339 lines; 602,098 characters; 9 episodes 12.1 to 12.9 at lines 88, 307, 592, 714, 842, 999, 1199, 1349, 1580; notation 1769; Not found 1932; problems 1946; solutions 1968; 174 notes from about line 2000). Line numbers below are lines of `chapter12.md`.
Rules used: `HANDOFF.md` lines 1 to 75, `PIPELINE.md` Stage V, `BOOK-DESIGN.md` Part 2 (axes E, L, T, W, O) and 3.8 and 3.12, `CH12-PLAN.md` (all of it, including section 10 and the timeline), `ch12/CH12-FRAME.md` (lines 1 to 60), `ch12/img/MANIFEST.md`, `ch12/FIGURES.md` (lines 1 to 40), `ch13/CH13-FRAME.md` and `CH13-PLAN.md` (join 0 of chapter 13), `CH11-PLAN.md` (the end of chapter 11).
I changed no other file. I did not read `ch12/REVIEW-A.md`. (One directory grep for a typo string listed its path and a line number; I read no text of it.)

How I worked. I read the head (lines 1 to 120), 12.1 (Situation, section 1, section 5, Consequence), the Situation and Consequence of 12.2, 12.3, 12.4, 12.5, 12.6, 12.7, 12.8 and 12.9, 12.3 "Marks of Petit" and "Ties", 12.4 sections 1 and 2 (the stay, the letters), 12.6 sections 4 and 5 (judgements; Petit), 12.9 sections 1 to 4 and 7, the "Not found" list (all 9 items), the notation entries for the symbol $\gamma$, the problems and solutions headings, and the notes I name below. I did not read the derivations of 12.2, 12.5, 12.7 and 12.8 (axis P). I ran word searches for voice faults and for working-process words over the whole file.

## 1. Verdicts

| Axis | Score (0 to 4) | Reason | Verdict |
|---|---|---|---|
| E evidence | 3 | 15 quotations and dates opened on page images or the printed letter: all 15 agree word for word. 27 weekdays and 8 intervals by Python: 0 errors. Every claim in my sample has source, page, type D, R or H and label IMG or OCR. Seven places state something the document does not say, or say two things that disagree (B1, B2, B3, B5, B6, B7a). | **FAIL** on 4 (B1 to B3, B5 to B7 are needed) |
| T ties | 4 | Ties are shown as acts with a date and a quote (Berzelius and Dulong: three dated letters, 12.4; Dulong and Petit: Biot p. 335; Petit and Arago: Biot p. 334; Hess and Dulong: Hess's letter; Arago and Dulong: the speech and the sorting). Citations are stated as citations ("use of Berzelius's work", "no answer was found"). One tie act is stated as having happened when the letter only announces it (B5). | **PASS** (after B5 the count does not change) |
| L lives | 4 | Dulong: whole life (1785 Rouen, orphan at four, École at sixteen, medicine, Alfort 1818, Académie 1823, funeral 1838), setbacks (illness, loss of eye and two fingers, estate), change (medicine to science; Alfort to the direction of studies), stakes ("une carrière moins ruineuse", the promise to Hess). Petit: all four, from Biot's notice, each line read on the page image. Berzelius and Arago are supporting and are told by acts. Images: 20 files, each used once, all public domain (section 3). | **PASS**; 1 reader-surface fault in the words (B7) |
| W weave | 3 | People and science are in the same sections in 9 of 9 episodes (`c` about 1.0). A return link (a named person's act that follows from the result) is in 12.4 (Avogadro 1821, de Saussure 1820), 12.5 (Berzelius 2 May 1819, Biot 1821) and 12.9 (Arago on 19 Nov. 1838); in 12.1, 12.2, 12.3, 12.6 and 12.7 the chapter says that no document gives the cause or the act that follows. `d` is about 0.6 on 5 sections. | **PASS** on 3; not 4 |
| O order | 3 | Joins 0 and 1 to 9 read as one story (section 4). The head defines every term it uses. `xref_check` and `symbol_scan` print PASS. One symbol is used for two things in one chapter (B4). Problems with solutions: yes (9 and 9; `problems.py` 82 checks PASS). | **PASS** on 3; 4 needs B4 |
| Reader surface | 2 | No working-process words in the body or the notes (section 2.4). One internal term of the rubric in two body sentences (B7). One mistyped macro (B8). | **FAIL** by B7 and B8 |

Verdict: **FAIL**. Blocking defects: **8** (B1 to B8). Each fix is a text replacement of at most one paragraph. No section needs a rewrite. After B1 to B8 I expect E 4, T 4, L 4, W 3, O 4.
Reruns: `python -I code/ch12/xref_check.py` prints PASS (174 notes, 174 markers used; 28 numbers out of order, by design of the script, as in chapter 10); `python -I code/ch12/symbol_scan.py` prints "0 undeclared uses", PASS. I did not run `assemble.py`, `add_*.py`, `break_wide.py` or `build_html.py`.

## 2. Axis E and the checks

### 2.1 Decisions of the plan, tested against the text

| Decision (`CH12-PLAN.md` section 4) | What the chapter does | Result |
|---|---|---|
| Prize memoir dated by the award (16 Mar. 1818) and the cahiers, not by the title page (1817); reading date "not found" | Head (line 3), 12.1 (lines 105, 288), 12.2 (line 313). The title page of tome 7 is shown with the imprint 1817 and the caption says so. | Pass |
| "The weights: chose among multiples of the weights of the Essai", never "corrected" | Head (line 38), 12.5, 12.6 (line 1197). | Pass |
| "Exactement" and the spread of 4.13 per cent both shown | Line 17 and line 38. | Pass |
| Report of 1830 head prints no author; "Arago and Dulong" is a convention | Line 1355 states it. | Pass |
| No priority claim (Dulong and Petit; Berzelius and Dulong; the law) | Lines 38, 299, 757, 836, 1181, 1193. | Pass |
| Dulong's 1,410 is Rankine's | Line 38, line 1347. | Pass |
| Eye and fingers: no substance, no year | Line 1605. | Pass |
| Division of the work not found; names shown in the order each document prints | Lines 299 and 1193 (the four heads agree with the page images I opened: p. 323 Petit, Dulong; p. 324 Dulong, Petit). | Pass |
| Visitor tie of Berzelius and Dulong: a tie, with the place and the addressee marked as inference | 12.4 lines 745 to 757, 836. The letter is quoted in the original and translated; place (Arcueil) and addressee (Palmstedt) are called inferences. | Pass, with B5 |
| Dates in two forms or flagged, none chosen (18 May 1828; 12 June 1819; 21 or 29 June 1820; Hess) | Handled in 12.7, 12.4, 12.6, 12.9. The Hess date is wrong in three body places (B3). | Fail (B3) |
| "Lycée" and "tuberculosis" for Petit not written | The head refuses "taught at a lycée", but Biot p. 328 says that Petit was professor of physics at the Lycée Buonaparte at 19 (B2). | Fail (B2) |

### 2.2 Quotations and dates checked on page images

Archive.org page images (leaf rule: URL `n` = printed page + 3 for these Annales items; the plan's "leaf = page + 4" counts from 1) and the Runeberg text of the Berzelius letter. Scratch folder: `~/AppData/Local/Temp/claude/s/ch12-reviewB/`.

| # | Place in chapter | Quote or claim | Record | Result |
|---|---|---|---|---|
| 1 | 17, 977 | "Les atomes de tous les corps simples ont exactement la même capacité pour la chaleur" and "on est autorisé à en conclure la loi suivante :" | Petit and Dulong 1819 p. 405 (`s3id13207780`, n408) | agrees word for word |
| 2 | 977, plan | "nous avons dû nous décider en faveur de celle qui établissait la relation la plus simple entre les élémens que nous comparions" | p. 405 | agrees |
| 3 | 953 to 977 | "quelque chose d'arbitraire" is on p. 404; "réciproquement proportionnels aux densités des atomes" (the wording slip); "rapprochement trop remarquable par sa simplicité" | p. 404 (n407) | agrees; "quelque chose d'arbitraire" is on p. 404, as the plan corrects |
| 4 | 985 | Laroche and Bérard: oxygen and nitrogen differ from the law "d'une quantité inférieure aux erreurs probables"; hydrogen "un peu trop faible"; "dans certains cas même, elle offrira le moyen le plus exact" | p. 406 (n409) | agrees |
| 5 | 288, 299 | Sitting "Séance du lundi 2 mars 1818"; "Ce rapport, rédigé par M. Fourier, est trop étendu pour que nous puissions cette fois le transcrire"; "unanime"; "billet cacheté ... M. Petit, professeur à l'École polytechnique, et M. Dulong, professeur à l'École royale d'Alfort" | Annales 7 pp. 322 to 323 (n325, n326) | agrees; the report of Fourier is indeed not printed |
| 6 | 288, 299 | "Séance publique du lundi 16 mars. On a décerné, dans cette séance, le prix de physique à MM. Dulong et Petit; le prix sur la dorure à M. Darcet, et celui d'astronomie à M. Pond" | p. 324 (n327) | agrees; the page also holds the letter of Berzelius to Berthollet of 23 March |
| 7 | 605 | "Les premiers essais de ce travail ont été publiés par Petit, en 1818, dans les Annales de Chimie et de Physique, sous le titre d'Emploi du principe des forces vives dans le calcul des machines" | Biot, Annales 16 p. 329 (n332) | agrees (the title is not the printed title, as the chapter says) |
| 8 | 609 | Petit: "admis le premier de toute la promotion"; répétiteur d'analyse, then "L'année suivante" répétiteur de physique and professor at the Lycée Buonaparte at 19; "en 1815" titular; "Le 21 février 1818 ... membre de la Société Philomatique ... la première et ... la seule des distinctions académiques" | Biot p. 328 (n331) | agrees |
| 9 | 609, 1185, 1189 | "Dans le mois de novembre 1814, je cite cette date précise"; "beau-frère de M. Arago, dont il était déjà l'ami"; "la communauté de travail qui s'était établie entre lui et M. Dulong"; "le dernier auquel Petit ait pris part" | Biot p. 334 (n337) | agrees |
| 10 | 1185, 1189 | "Seize mois après son mariage, sa femme tomba malade, et elle mourut le 5 avril 1817. Petit n'en avait pas eu d'enfans"; "maladie de poitrine ... deux ans"; Magendie; "le 21 juin 1820, à l'âge de vingt-neuf ans"; the pupils' monument | p. 335 (n338) | agrees word for word; but line 609 reads the sentence wrongly (B1) |
| 11 | 17, 651, 659 | "résultat plus que quadruple de celui que donne la vapeur"; 17 kilogrammes; 666 grammes; 2500 grammes d'air; 0,267; 72^kil,2; "Quoique je ne prétende déduire ... aucune conséquence" | Petit 1818, Annales 8 p. 294 (n297) | agrees |
| 12 | 611, 2087 | Ampère "m'a dit être parvenu, de son côté, à plusieurs des résultats rapportés dans ce Mémoire" (the foot of the note) | Annales 8 p. 298 (n301) | agrees (the first half of the note is on p. 297, not opened) |
| 13 | 3, 1584, 1595 | "(Académie des Sciences; séance du 18 mai 1828.)", "PREMIÈRE PARTIE", "Par M. Dulong" | Annales 41 p. 113 (n116) | agrees; 18 May 1828 is a Sunday (Python) |
| 14 | 720, 1601, 1605 | "Dulong naquit à Rouen au commencement de 1785"; "Dulong devint orphelin à l'âge de quatre ans"; "à seize ans, le titre d'élève de l'École polytechnique"; "Une grave indisposition l'obligea de quitter, avant la fin de la seconde année" | Arago, Notices biographiques 3, p. 582 (`bub_gb_HUWJqZfgSrAC`, n595) | agrees. The page also holds a sentence on priorities ("Dulong respecta toujours, jusqu'au scrupule, les droits des premiers occupants") that the chapter does not use. |
| 15 | 749 | The letter of Berzelius of 1 March 1819: "i sällskap med Dulong", "Detta gaf oss anledning", 88,94 : 11,06, 0,0695, 6,25 | Reseanteckningar p. 185 (Runeberg `jbreseant` page 0207, the OCR text) | agrees word for word (the OCR has "I/a procent" for "1/2 procent") |
| 16 | all dates | 27 weekdays (29 May 1815, 2 and 16 Mar. 1818, 24 Aug. 1818, 1 Mar. 1819, 12 Apr. 1819, 2 May 1819, 13 May 1819, 12 June 1819, 21 June 1820, 15 Feb. 1821, 27 Jan. 1823, 9 Oct. 1823, 18 May 1828, 20 July 1838, 17 Sept. 1838, 3 Dec. 1838 and the birth and marriage dates), and the intervals 1022, 392, 436, 675, 231, 3715, 133 and 2864 days | Python (`wd.py` in the scratch folder) | 0 errors. 12 Oct. 1838 is a Friday and 24 Oct. 1838 is a Wednesday: see B3. |

The platinum row, the half-unit arithmetic and the other numbers are axis P and are not scored here.

### 2.3 Voice and working words

Word searches over the whole file (case-insensitive): "remarkable", "striking", "famous", "devoted", "surely", "unfortunately", "careful" and "notable" occur 18 times; 17 are inside a quotation or a translation of a quotation, or are reports of what a source calls something (lines 264, 454 (the memoir's "remarkable"), 789, 977, 1179, 1189, 1500, 1509, 1530, 1570, 1605, 1636, 1667). The one prose use is "careful" at line 327 (N2). No invented motive, thought or dialogue in the prose. No "EVIDENCE.md", "LEDGER", "LIVES.md", "CH12-", "ledger", "main agent", "step 5 to 8", "the frame", "the plan", "writer of this", "S6c", "first reading", "second reading", "not opened again" anywhere. The xref script also checks the notes for working names (174 notes) and prints PASS. The words "H, U, D flags", "[reconstruction by this book]" and the code tags are the book's own method and stay.

### 2.4 Accounts that disagree

Shown on both sides and not chosen: the width of the "seize mois" (12.6, line 1187), the date of Petit's death (21 or 29 June 1820), Dulong's birth day, the date of the water paper, the marriage day, the dates of Hess, 12.488 against 12.4843, 0,0695 against 0.0687 or 0.0688, the platinum product, the order of the names in each print. The Hess date is the one place where body text and head disagree (B3). "Not found" is long (9 items, about 80 separate absences) and places each item in a section.

## 3. Images (axis L, documentary images)

- The chapter holds 20 image files in `ch12/img/` (plus `MANIFEST.md`), and the body uses 20 `img/` paths: each file once (lines 101, 110, 293, 601, 731, 853, 910, 1008, 1017, 1208, 1380, 1391, 1591). Figure numbers 12.1 to 12.20 run in order with no gap (7 drawn figures, 13 figures of the 20 images).
- Licence. I read the live Commons licence field of the 8 Commons files by the API: Dulong, Fourier (engraving), Fourier (Auxerre painting), Biot, Berthollet, Berzelius, Arago (medallion), Arago (Ary Scheffer) all answer "Public domain" with no restriction field. The 12 Internet Archive files are from 6 Wellcome Library items (`s3id13207740`, `s3id13207760`, `s3id13207780`, `s3id13208100`, `s3id13208120`, `b29298660`) with the Public Domain Mark 1.0 (manifest; re-read in W4 per `FIGURES.md`). No CC BY, CC BY-SA, CC BY-NC or CC0 file; no `jstor-*` scan; no Gallica or BnF file. Result: pass.
- Captions. Each caption says what the image shows and what the record of the image says. Identity rests on the Commons title for five portraits and the caption says so; the three with a name on the image (Arago's medallion, Berthollet, Biot) say so. The Fourier painting (Gautherot, about 1802 to 1803; paint damaged) and the engraving (Geille after Boilly, about 1823) each say "Neither picture is a likeness of 1818". The Biot lithograph ("about 35 years later than the notice of 1821") and the Arago medallion and painting ("neither shows the funeral") carry their date gaps. The Dulong engraving states that it is a reproduction in a book of 1895 and that the print is "not dated to the years of this section". The Berzelius file is shared with chapter 10 and the caption says so. Petit has no portrait; the chapter does not claim one. Result: pass.
- Page scans of the Annales: leaf numbers in the captions follow the manifest rule (leaf = printed page + 4, counted from 1). I opened pages 322, 323, 324, 328, 329, 334, 335 of tome 16 or 7 and pages 113, 294, 298, 404, 405 and 406 of tomes 41, 8 and 10 on that route; each scan is the page the caption names.

## 4. Axis W and O: the joins

I applied the check of `CH12-PLAN.md` section 10: the last paragraph of one episode and the first of the next share a named person, a dated document, a named quantity or the object.

| Join | Last paragraph and next first paragraph | Result |
|---|---|---|
| 0 (chapter 11 to 12.1, lines 92 to 94) | Object: the specific heat of a gas, 0.2669 for air (Delaroche and Bérard, Annales 85, cahier of Sunday 31 Jan. 1813). Person: Gay-Lussac. Document: the prize question of Monday 7 Jan. 1811. The sentence on the step back in time is there. The statement that chapter 11 ended in April 1823 on Laplace's gap of 3.174 m/s and the ratio 1,3748 agrees with `CH11-PLAN.md` line 99 (337.715 and 337.144 against 340.889; 1,3748). Chapter 11 is not yet assembled; `ch11/` holds ep111 to ep114. | Pass; recheck against the final last paragraph of chapter 11 (N3) |
| 12.1 to 12.2 (lines 305, 311) | Same memoir, the prize of 16 Mar. 1818, the two men; "(La suite au prochain Cahier.)" | Pass |
| 12.2 to 12.3 (lines 590, 596) | The apparatus is the one 12.5 finds again; the next paper of one of the two authors; the first name of the report of 2 Mar. 1818 (Petit); 133 days after the prize. | Pass |
| 12.3 to 12.4 (lines 710 to 712, 718) | Dated document: the cahier of 27 July 1818; 28 days to Berzelius's arrival. Person: Dulong, "Petit's colleague". The line "Dulong meets him there" is a recollection (N1). | Pass, with N1 |
| 12.4 to 12.5 (lines 840, 846) | The chapter says that the two sections are "joined by two dates only and by one person, Dulong", that the time steps back, and that no document says the water work and the memoir were one piece of work. This is the case that the check allows ("where the join is two dates only, the text says so"). | Pass |
| 12.5 to 12.6 (lines 997, 1003) | Object: the 13 weights and their unnamed source; the Essai of Berzelius; the letter of 2 May 1819 and Biot (15 Feb. 1821). | Pass |
| 12.6 to 12.7 (lines 1197, 1201) | Person: Dulong alone after the death of Petit; date: 950 days from 21 June 1820 to 27 Jan. 1823. | Pass |
| 12.7 to 12.8 (lines 1347, 1353) | Person: Dulong; the text says that the next work is "not a memoir of his own name" and that the time steps back to 1823. | Pass |
| 12.8 to 12.9 (lines 1572 to 1584) | "Section 12.8 ended with the text of tome 43 ... Eight years later, on Friday 20 July 1838". Person: Arago named in the commission of 1830 and at the grave. | Pass |
| 9 (12.9 to chapter 13, line 1766) | Two documents of Dulong that Clapeyron cites (1829: 0°,421; 1830: 224 degrees), one object (the specific heat of air, 0,267), the step back from 1838 to 1801 (37 years). Chapter 13 begins at 13.1 in 1801 with the engines Carnot names and comes back to 0°,421 and the pressures at 13.6 and 13.7 (`CH13-FRAME.md` lines 29 to 37; `CH13-PLAN.md` line 563). The symbol $\gamma$ is wrong here (B4). | Pass, with B4 |

Order within a section. The Situation names its date, person and object; the Work gives the layers; the Consequence lists what the section settles and what it leaves. The first uses of $\mathcal V$, $\mu$, $a$, $b$, $\chi$, $k$, $c$, $m_X$ are declared at the head of the section or in N2 and N6 (the script checks this: 0 undeclared). Local letters are declared at the head of each Work. The one symbol with two meanings in one chapter is $\gamma$ (B4).

## 5. Blocking defects

### B1. Lines 609, 1831: the sentence of Biot on "seize mois" is read in one way in 12.3 and in two ways in 12.6 (E)

Biot's page (p. 335, which I opened) reads: "Seize mois après son mariage, sa femme tomba malade, et elle mourut le 5 avril 1817." Line 1185 and line 1187 quote it correctly and give both readings (the sixteen months date the illness, or the death), and the book "chooses neither". Line 609 says that Biot writes that the wife "died" "Seize mois après son mariage", and that "the two figures of the printed page do not agree". That is the one reading that the page does not need, and it makes a conflict that the other reading removes (illness from about 1 March 1816, 1 year 1 month before the death). Line 1831 (the list of values that conflict) repeats it.

Old (line 609):
`Biot writes that the wife died "Seize mois après son mariage", and he dates the marriage to November 1814, which is about 29 months before 5 April 1817; the two figures of the printed page do not agree, and the book gives both (p. 335, IMG).[^123-7]`

New:
`Biot writes "Seize mois après son mariage, sa femme tomba malade, et elle mourut le 5 avril 1817" (p. 335, IMG). The sixteen months can date the illness or the death; with the marriage of November 1814 the death is about 29 months after it. §12.6, (12.247), gives both readings and chooses neither.[^123-7]`

Old (line 1831, end of the item):
`Biot's "seize mois après son mariage" against 29 months from 4 November 1814 to 5 April 1817 and 1 day`

New:
`Biot's "Seize mois après son mariage, sa femme tomba malade, et elle mourut le 5 avril 1817": the sixteen months date the illness (then about 1 year after it to the death) or the death (then 29 months from 4 November 1814 to 5 April 1817 and 1 day); both readings are in 12.6`

### B2. Line 38: the head refuses a fact that Biot states (E)

The head says that the chapter "does not write that Petit died of tuberculosis or taught at a lycée". Biot p. 328 (opened): "il fut nommé répétiteur de physique, et en même temps professeur de physique au Lycée Buonaparte ... Petit avait alors dix-neuf ans." Line 609 reports it. Note [^123-7] (line 2067) says the refusal is about "a school of Petit's childhood". The head must say that.

Old (line 38): `It does not write that Petit died of tuberculosis or taught at a lycée,`
New: `It does not write that Petit died of tuberculosis or that he went to a lycée as a boy (Biot names the Lycée Buonaparte only as the school where Petit, at 19, was professor of physics, p. 328),`

### B3. Lines 5, 35 (and `FIGURES.md` fig-timeline caption), 85: the calendar of Hess's letter is stated as a fact in three places and as an assumption in 12.9 (E)

Line 1663 (12.437) is correct: the letter is headed "le 12 octobre 1838", "a Friday as the date stands"; "The letter names no calendar"; the Julian reading is "[assumption]". By Python 12 Oct. 1838 (Gregorian) is a Friday, and 24 Oct. 1838 is a Wednesday. The head (line 5) writes "the letter of Hess of Friday 12 October 1838, Julian calendar, which is Wednesday 24 October 1838 New Style": a Julian 12 October is the Wednesday, so the phrase gives the weekday of the other calendar and states the calendar as fact. The caption of Fig. 12.1 (line 35) writes "dated 12 October 1838 in the Julian calendar" and the units table (line 85) writes "The letter of Hess is dated Julian".

Old (line 5): `St Petersburg (the letter of Hess of Friday 12 October 1838, Julian calendar, which is Wednesday 24 October 1838 New Style)`
New: `St Petersburg (the letter of Hess dated 12 October 1838, a Friday as the date stands; the letter names no calendar, and if its date is Julian, which is an assumption of this book (§12.9), the day is Wednesday 24 October 1838 New Style)`

Old (line 35, and the same words in `ch12/FIGURES.md` under `### fig-timeline`, because `add_figures.py` re-inserts that caption): `The letter of Hess is dated 12 October 1838 in the Julian calendar; the figure draws the New Style date, Wednesday 24 October 1838 (§12.9).`
New: `The letter of Hess is dated 12 October 1838, a Friday as the date stands; it names no calendar, and the figure draws the day that follows if the date is Julian (an assumption, §12.9), Wednesday 24 October 1838.`

Old (line 85): `The letter of Hess is dated Julian: 12 October 1838 (Julian) is 24 October 1838 (New Style)`
New: `The letter of Hess names no calendar; if its date is read as Julian (an assumption, §12.9), 12 October 1838 is 24 October 1838 (New Style)`

The label of the Hess event in `fig/fig-timeline.svg` (made by `figures.py`) must carry "assumed Julian"; check it when the caption is changed.

### B4. Line 1766: $\gamma$ is written for the ratio of the specific heats (O)

N6 (line 1904) says that $\gamma$ in 12.2 is "not the ratio of the specific heats $k$ of N2", and 12.9 (lines 1698 to 1704, N6 line 1930) uses $\gamma = \ln a$. The Consequence of 12.9 writes "It gives $\gamma$ = 1,421 for air". A reader of the Consequence meets the symbol that the notation has excluded.

Old (line 1766): `It gives $\gamma$ = 1,421 for air (12.302;`
New: `It gives $k$ = 1,421 for air (12.302;`

Also check line 1904 against line 1930: N6 gives $\gamma = \kappa\ln a$ for the time law of 12.2 and $\gamma = \ln a$ for 12.9 "as in §12.2". Replace "as in §12.2" by "that is, $\kappa = 1$ in the form of §12.2" if that is what is meant (axis P decides).

### B5. Lines 130, 836, 11 and Not found item 4: an outing that the letter only announces is told as an act (E, T)

The letter of Wednesday 12 May 1819 reads: "I morgon bittida skall jag med Dulong, Clement och Gahn fara ut till Jouy" ("tomorrow early I shall go out with Dulong, Clément and Gahn to Jouy"). This is an announcement of a plan. The chapter writes "the outing to Jouy" as one of "three acts of the two men together in 1819" (line 130) and "a tie in three acts" with "the outing to Jouy on 13 May 1819" (line 836). The record has no page that says it took place.

Old (line 130, the last two sentences): `The pages read show three acts of the two men together in 1819: the gift of the tables, the joint work of the letter, and the outing to Jouy.`
New: `The letter of 12 May announces the outing; no page read says that it took place. The pages read show two acts of the two men together in 1819 (the gift of the tables, the joint work of the letter) and one announced outing.`

Old (line 836): `The result of record is a tie in three acts, all from the letters of Berzelius: the gift of a half copy of the tables to Dulong on a day shortly before 15 January 1819, the joint work on water named on 1 March 1819, and the outing to Jouy on 13 May 1819 (12.130, 12.131).`
New: `The result of record is a tie in two acts and one announced outing, all from the letters of Berzelius: the gift of a half copy of the tables to Dulong on a day shortly before 15 January 1819, the joint work on water named on 1 March 1819, and the outing to Jouy that the letter of 12 May 1819 announces for 13 May (12.130, 12.131).`

Line 11 (head): `Clément and Gahn (the outing of Thursday 13 May 1819)` becomes `Clément and Gahn (the outing announced for Thursday 13 May 1819)`. Not found item 4 (line 1939): `the outing of 13 May 1819` becomes `the announced outing of 13 May 1819`.

### B6. Line 1941: Not found item 6 says that no judgement of Berzelius on the law is found, and 12.6 prints one (E)

Item 6 begins "Berzelius's own judgement on the law in 1819 to 1822". Line 1175 quotes his judgement of 2 May 1819 ("en ofantligt viktig nyhet", "Hans resultat stämma väl ej öfverens med mina") and then says "No printed judgement of the law by Berzelius in 1819 to 1822 was found". The Not found item is the printed one.

Old: `6. Berzelius's own judgement on the law in 1819 to 1822;`
New: `6. A printed judgement of the law by Berzelius in 1819 to 1822 (his private letter of 2 May 1819 is read in §12.6);`

### B7. Lines 96 and 609: a term of the rubric in the body, and a false "none found" (reader surface, E)

(a) Line 96 says "A setback in a document of the time, for either man, in these years: none found." The years are 1815 to 1818. Petit's wife died on Saturday 5 April 1817 (Biot p. 335, told in 12.3 and 12.6) and he fell ill after it. The sentence is false for Petit.

Old (line 96): `Marks of the two men. Alexis Petit` and `A setback in a document of the time, for either man, in these years: none found. The lives are in the head of the chapter; this section uses only the dates that its documents need.`
New: `The two men. Alexis Petit` and `A setback of either man in these years: for Petit, the death of his wife on Saturday 5 April 1817 (Biot, told in 12.3 and 12.6); for Dulong, none found in a document of these years. This section uses only the dates that its documents need.`

(b) Line 609 uses the vocabulary of the rubric ("Marks of Petit", "The setbacks of these marks are ...; the change is ...; the stakes are ..."). Chapter 3 review B6 ("four marks") treats that as a reader-surface fault. "The stakes are the chair of 1815 and the Société of 1818" also names posts already held, not what the work could win or lose.

Old (line 609): `Marks of Petit.` and `The setbacks of these marks are the wife and the illness; the change is from analysis to physics (répétiteur d'analyse, then répétiteur de physique "L'année suivante"); the stakes are the chair of 1815 and the Société of 1818. The record names no motive for the paper of 1818.`
New: `Petit's life, as Biot's notice gives it.` and `Biot names two losses, the wife (1817) and the health ("une maladie de poitrine qui le consuma pendant deux ans", ending on 21 June 1820); a change of work from analysis to physics (répétiteur d'analyse, then répétiteur de physique "L'année suivante"); and two posts that the work could keep or lose, the chair of 1815 and the Société of 1818. The record names no motive for the paper of 1818.`

### B8. Lines 1698 and 1702: the macro `\gammax` does not exist (surface)

`\gammax` stands in three places: line 1698 `$f(x) = c\,(\mathrm{e}^{\gammax} - 1)$` and line 1702 `$c\,(\cosh \gammax - 1)$` and `$c\,\sinh \gammax$`. MathJax reads `\gammax` as an unknown control sequence, and the HTML (`chapter12.html` lines 3170 and 3172) carries it. Replace each `\gammax` with `\gamma x`. (The same finding belongs to axis P; I list it so that the repair pass fixes it once.)

## 6. Non-blocking items

N1. Line 712 ("Petit's colleague Dulong meets him there") and line 718. The only document of the first meeting of Berzelius and Dulong is Berzelius's own account of about 1840 (type R, OCR). Write "Dulong, whom Berzelius's later account names among those to whom Berthollet introduced him (§12.4)". Line 718 already says that it is a recollection; the join sentence does not.

N2. Line 327. "Erxleben showed with careful observations that the departure grows with the difference" is prose with an evaluative word. Replace with "Erxleben showed by observation" or quote the memoir's own words for him.

N3. Join 0 (lines 92 to 94) rests on `CH11-PLAN.md`, not on the text of chapter 11 (only ep111 to ep114 exist). When chapter 11 is assembled, compare these items with its last paragraph: "Tuesday 1 April 1823, the example day of chapter 11", 337.715 against 340.889, 3.174, 1,3748 on the word of Gay-Lussac and Welter, and the prize question of 7 Jan. 1811 as chapter 11 states it. I could not check the example day.

N4. An unused tie event. Biot p. 329 (opened) says: "L'année 1814 du même Recueil renferme un travail d'un autre genre, auquel Petit a pris part, et qui lui est commun avec M. Arago", on the refractive power of one substance in its states of aggregation. That is a dated joint work of Petit and Arago (type D). The chapter lists "the first paper of Arago and Petit that Biot dates 1814" under Not found (item 6) and does not quote Biot's sentence. Add it to the "Ties" paragraph of 12.3 (line 611) with the note that the paper itself is not found. It adds a second event for Arago before the speech of 1838.

N5. Equation tags "(12.1)" to "(12.15)" and section numbers "12.1" to "12.9" share a form. The text separates them by "§" and by "section", and `xref_check` counts 21 citations of "(12.1) to (12.9)" that must all be equations of 12.1. A reader of line 21 or 55 may read "12.1" in two ways. No change needed in this pass; the book-level rule is for the main agent.

N6. Duplicated life facts. Dulong "orphan at four" and "pupil at sixteen" are quoted twice (line 720 in 12.4 and line 1601 in 12.9). The second is the full speech; the first could cite "§12.9" and keep only the date. Optional.

N7. Many quotations are marked "OCR; page image not seen" (for example the notes of the Comptes rendus 1838 at pp. 285, 443, 746; Annales 43 pp. 76 to 77; Berzelius's autobiography; the Annals of Philosophy notices). They are labelled correctly and each carries type D. Opening them would move E from the labelled level to the image level for those lines. Not blocking.

N8. Line 1622. "Two places are treated differently" (a candidate in 38 days, an adjournment of 136 days) is a contrast built by this book from two printed facts, and the text adds that no reason is printed. It is accurate; to keep with the rule on precise phrasing, replace "treated differently" by "the printed record gives 38 days to a candidate for the one and an adjournment of six months, 136 days after the funeral, for the other".

N9. W: `d` is about 0.6. This is the record, not a fault of the writer: 12.1, 12.2, 12.6 and 12.7 say "the cause is not printed" or "no answer was found". Two returns could be added from documents already in the chapter: 12.2 (Dulong and Petit's own announcement that the work at 500 to 600 degrees "n'est point comprise dans le programme", p. 261, as the next act of the authors) and 12.6 (the test of the factors and Berzelius's "väl ej öfverens med mina"). I did not score them as present.

N10. `xref_check` prints "numbers out of order (28)" and PASS. This is the design of the script (equations of the notation block are cited before they appear), as in chapter 10 N4.

## 7. What already works

- The head (lines 1 to 86) gives the question, the plan of nine episodes, about a dozen explicit refusals ("does not write ...") and a table of units that says "No modern value is used". Each refusal that I tested is correct, except the one in B2.
- Every tie is an act with a date and a quote: the three dated letters of Berzelius (15 Jan., 1 Mar. and 12 May 1819), Biot's notice (read 15 Feb. 1821), Hess's letter and the sorting of Dulong's papers by Arago. Uses of work and judgements in print are called by those names ("no answer of Berzelius to it was found", "none is a tie", line 1173).
- Accounts that disagree are given on both sides (the order of the names on each head; "seize mois"; the date of Petit's death; the platinum product).
- The 15 quotations that I opened agree with the page images or the printed letter, including the sentence of the law (p. 405), the sealed note (p. 323), the award (p. 324), Biot's notice (pp. 328 to 335), Petit's 17 and 72 (p. 294), the head of the memoir of 1829 (p. 113) and Arago's speech (p. 582).
- Dates: 27 weekdays and 8 intervals agree by Python.
- Images: all 20 are public domain, each used once, each with a caveat caption.
- The end hands on to chapter 13 by two documents and one object, and the dates (1801, 13.6, 13.7) agree with `CH13-FRAME.md`.
