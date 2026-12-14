# REVIEW-B, chapter 20: The kind of motion we call heat

Stage V-B. Reviewer: independent of REVIEW-A (read only to avoid repeating it). Date: 2026-12-14.
Files read: `chapter20.md` (head, 20.1 to 20.9 in parts, Notation, Not found, Problems, Solutions, all 206 notes by script, 60 notes by eye), `chapter20.html` (footnote numbering only), `ASSEMBLY.md`, `FIGURES.md`, `BRIEF.md`, `REVIEW-A.md`, `HANDOFF.md` lines 1 to 75, `ch19/chapter19.md` (the sentence on Waterston, p. xxxi).
Changed: this file only. No server started. No commit.

REVIEW-A already holds: B1 (false join to chapter 18), B2 (key of Fortschritte XII), B3 (eight stale captions), B4 (Buijs-Ballot portrait licence), N1 to N8. This file does not repeat them. Numbers B1 to B4 and N1 to N7 below are the numbers of this file.

## 1. Verdict

**REVISE. 4 blocking defects, 7 non-blocking items.** All 4 are text edits. No quote that I compared is wrong against its page image. No image must be removed.

| Axis | Result | Blocking | Non-blocking |
|---|---|---|---|
| E, evidence | 45 page images opened. Every quote that I compared agrees with its image. 2 defects: the reading marks IMG and OCR contradict each other for one page; a negative statement ("no author's name") is wrong on the image | B2, B4 | N2, N3, N4, N5, N6 |
| T, text | 1 open item that the notes already close | B3 | none |
| L, licences | Not re-examined (REVIEW-A B4 stands) | none | none |
| W, links, joins, form | Links and leaf offsets agree in the sample. 1 defect: 16 places point to a note by a number that the reader cannot see | B1 | N1 |
| O, order, notation, problems | The derivations of 20.2 and 20.6 can be followed with school algebra. 1 repeat of quotes between sections | none | N1, N7 |

Mechanical pass over all 206 notes (my script, nothing written):

| Check | Result |
|---|---|
| Notes counted | 206 |
| Notes with a type label D, R or H | 198 (D 176, R 20, H 10, some notes carry two). The 8 without one say "By this book ... Not a claim about the past" (200-3, 206-10, 206-11, 206-19, 206-20, 207-16) or give the label in other words (207-15 "Types:", 209-6 "label D"). Pass |
| Notes with no IMG, OCR or SEC mark | 15. All are notes on computation or on the head ("by this book"). Pass |
| Notes with both IMG and OCR | 42. Each is a note on a page read and a page not read. Two of them hold the conflict of B2 (208-17, and 209-6 against line 1130) |

## 2. Axis E

### 2.1 Page images opened

47 page images were fetched from archive.org with the viewer index of the chapter links (`.../page/n{N}_w700.jpg`). I opened 45. I did not open `sim_annalen-der-physik_1858_105_10` n79 and n85 (fetched last). In every case the viewer index in the chapter link equals the leaf index of the image.

| Archive item | Leaves opened | Compared with | Result |
|---|---|---|---|
| `annalsofphilosop01lond` (Herapath 1821) | n296, 297, 304, 370, 371, 372, 441 | 20.2 quotes; leaf offset +24 (pp. 273 to 294) and +26 (pp. 340 to 416) | PASS, quotes and offsets |
| `philosophicaltra183roya` and `bub_gb_uHoEAAAAYAAJ` (Waterston 1892) | n31, 34, 41, 51, 54, 88, 104; n325, 326 | 20.3 quotes; offset +28 | PASS |
| `memoirsofliterar09lite` (Joule 1848) | n120, 123, 124, 127 | 20.4 quotes; offset +14 (p. 107 = leaf 121) | PASS |
| `scientificpapers01joul` (reprint of 1884) | n322, 323 | abstract, p. 289: "heat is simply a mechanical effect, not a substance", "6225·54 feet per second", "781°·45" | PASS letter by letter; p. 289 prints "6225·54", the chapter's note 204-3 reads the same |
| `sim_annalen-der-physik_1856_99_10` (Krönig) | n141 | p. 318: "das Product $mc^2$ oder die lebendige Kraft"; $p=nt/v$... and the print's "$v_2=v_2$" for $v_1=v_2$ | PASS. Note 205-10 states the misprint and it is on the page |
| `sim_annalen-der-physik_1857_100_3` (Clausius 1857) | n14, 21, 23, 26 | 20.1 and 20.6 quotes | PASS |
| `sim_annalen-der-physik_1858_103_2` (Buijs-Ballot) | n63, 73, 74, 76, 81, 82 | 20.8 quotes, "ungereimtes" p. 243, atmosphere p. 251 | PASS |
| `sim_annalen-der-physik_1858_105_10` (Clausius 1858) | n91, 92, 93, 94, 96, 97 | 20.9 quotes; p. 252: "(11) $W_1=e^{-1}=0{,}3679$", "$e^{-10}=0{,}000045$"; p. 254 (leaf 93) for B2 | PASS |
| `diefortschritte72gesegoog` (XI) | n16, 17, 18 | p. XIII = n18 | PASS |
| `diefortschritte36gesegoog` (XII and XIII) | n432, 433 | offset +80 (XII) and +43 (XIII); "Hm." on p. 352 | PASS. See N5 |
| `diefortschritte66gesegoog` (for 1858) | n378, 379 | 20.9 (20.505), pp. 324 and 325 | PASS for the quotes; 1 defect: B4 |
| `transactionsofro20royal` (Rankine 1853) | n616 | p. 575, art. 57: "Mr HERAPATH and Mr WATERSTON", "$\frac{v^2}{2g}=Q$" | PASS letter by letter (note 202-10) |

### 2.2 Blocking defects

**B1. Sixteen references "note N" cannot be followed in the HTML.**
Location: lines 90, 123, 292, 1467, 1473 (twice), 1501 (twice), 1511, 1603, 1641, 1651, 1737, 1765, 1791, 1797, 1853 and 1861 (five numbers) of `chapter20.md`.
Fault: the text says "note 9", "note 2" and so on. These are numbers inside a section: note 9 of section 20.1 is `[^201-9]` (line 1357 explains this rule in the Not found list). The HTML prints one running number from 1 to 206 and prints no label. Note `201-9` prints as 13. A reader who looks for "note 9" finds an unrelated footnote. The 4 notes of the head are 1 to 4 in print. Footnote `201-1` is printed 5.
Fix: replace each local number by the printed number. Mapping, from `chapter20.html` (`<sup id="fnref:...">`):

| Line | Old text | New text |
|---|---|---|
| 90 | `named in note 1` | `named in note 5` |
| 123 | `marked IMG in note 9` | `marked IMG in note 13` |
| 292 | `was not repeated (note 2)` | `was not repeated (note 24)` |
| 1467 | `are named in note 9` | `are named in note 13` |
| 1473 | `p. 354 (section 2): note 1` and `is in note 11` | `...: note 5` and `is in note 15` |
| 1501 | `(note 11)` and `(note 1)` | `(note 15)` and `(note 5)` |
| 1511 | `on p. 273 (note 3)` | `on p. 273 (note 25)` |
| 1603 | `in note 3` | `in note 74` |
| 1641 | `label H, note 3` | `label H, note 74` |
| 1651 | `(note 18)` | `(note 89)` |
| 1737 | `is in note 15` | `is in note 141` |
| 1765 | `(note 2; OCR)` | `(note 151; OCR)` |
| 1791 | `as in note 4` | `as in note 153` |
| 1797 | `as in note 20` | `as in note 169` |
| 1853 | `(note 2)` | `(note 172)` |
| 1861 | `notes 18, 20, 29, 30 and 31` | `notes 188, 190, 199, 200 and 201` |

The printed numbers hold only if no note is added or removed before the build. Add the same edit to the build step: a check that every "note N" has a matching printed number. A shorter fix that keeps the text: print the label before each footnote text (`201-9`). Then every old reference holds. This is one edit in the build script and none in the text. Choose one.

**B2. The chapter says that p. 254 of Annalen 105 was not read on the image, and also that it was.**
Location: lines 1130, 1132, 1144, 1407 (Not found, item 3) and note `208-17` (line 1789), against notes `209-3`, `209-6`, `209-21` and `209-25`.
Fault: the notes `209-3` ("pp. 239 to 258 ... leaves 78 to 97"), `209-6` ("each of the four pages was read on the image", pp. 239, 240, 253, 254), `209-21` ("p. 254, IMG") and `209-25` ("pp. 253 to 255, IMG") say IMG. Lines 1130, 1132, 1144, 1407 and note `208-17` say "machine text only; not read on the image". I read p. 254 on the image (leaf 93, `sim_annalen-der-physik_1858_105_10`, page = leaf + 161). It has the sentence that the chapter quotes: "Es wird nämlich auf S. 243 der absolute Nullpunkt der Temperatur als etwas Ungereimtes bezeichnet". The rule "a number is called printed only when it was read on the image" (note 209-3) is met. The two marks are a defect of form and of evidence. A reader cannot tell which one holds.
Fix, in order:
1. Line 1130. Old: `on p. 254 of the answer (machine text only; not read on the image), reads:` New: `on p. 254 of the answer (read on the page image, leaf 93), reads:`
2. Line 1132. Old: `these pages of the answer are in machine text only.` New: `these pages of the answer (pp. 253 and 254, leaves 92 and 93) were read on the page image.`
3. Line 1144. Old: `The pages of the answer of Clausius that cite "S. 251", "S. 243" and "S. 253" and the page 254 of the answer were not read on the image.` New: `The pages of Buijs-Ballot that the answer cites as "S. 243", "S. 251" and "S. 253" were read on the image (note 153); pp. 242, 246 to 249 and 256 to 257 of his paper were not.`
4. Note `208-17`. Old: `stand on pp. 253 and 254 of the answer, read in machine text only (OCR); the statements were tested on the page images of Buijs-Ballot.` New: `stand on pp. 253 and 254 of the answer, read on the page image (leaves 92 and 93); the statements were tested on the page images of Buijs-Ballot.` Change the closing mark to `Type D, IMG.` (it has that mark already).
5. Line 1407, item 3. Old: `p. 254 of the answer of Clausius and the pages of Buijs-Ballot that the answer cites as S. 243, S. 251 and S. 253;` New: delete the clause.

**B3. Not found item 5 lists as open a fact that notes 205-18 and 205-19 give.**
Location: line 1409, item 5.
Fault: item 5 says "the archive identifiers of the volumes XII and XIII of the *Fortschritte*" are not found. Notes `205-18` and `205-19` name them (`diefortschritte36gesegoog`, leaves n432 and n433 for p. 352 and the offset +80 and +43). ASSEMBLY.md section 7 says that this was done. I opened n432 and n433: the page with "Hm." is there.
Fix: Old: `the paper of Hoppe; the archive identifiers of the volumes XII and XIII of the *Fortschritte*; the year of printing` New: `the paper of Hoppe; the year of printing`. In the same item 4 (line 1408), the clause "so that 'Hm.' as Helmholtz is an inference" belongs to REVIEW-A B2 and is not changed here. The open item "the page of *veranlassen*" can be closed: the word is on p. 282 (leaf 325 of the item that note 205-? names). Do this only after the owner of the note confirms the leaf.

**B4. The chapter says that the notice of the Fortschritte for 1858 "has no author's name". The page image has a signature.**
Location: line 1280 ((20.505), first sentence) and note `209-31` (line 1859, "The notice has no author's name on the pages read"). The text of the chapter does not mention the signature anywhere (0 hits for "Im.").
Fault: p. 325 (leaf 380 of `diefortschritte66gesegoog`) ends the last paragraph with a right-aligned signature "Im." and then the footnote "Vergl. Pogg. Ann. CIV. 653-654." The signature is an abbreviation, not a name. The statement "no author's name" is the same kind of statement as "Hm." in the Fortschritte XII, which the chapter reports. The notice also starts before p. 324: p. 324 begins in the middle of a sentence ("seine Hypothese über die Bewegung der Gasmolecüle. Er weist nach ..."). The chapter's list of unread pages names p. 323; the notice is then read in part.
Fix, in (20.505) line 1280. Old: `and it has no author's name.` New: `and it ends on p. 325 with the signature "Im." (an abbreviation; the key of the signatures of this volume was not looked up here). The notice begins on p. 323, which was not read; the pages read are 324 and 325.` In note `209-31` Old: `The notice has no author's name on the pages read.` New: `The notice ends with the signature "Im." (p. 325, leaf 380, read on the image). No full name is printed on the pages read.` Add the signature "Im." to Not found item 4 (sources of numbers and names) as: `the key of the signatures of the *Fortschritte* for 1858, so that "Im." is not read as a name`.

### 2.3 Notes sample (page-level, by eye)

The sample has 60 notes across 20.1 to 20.9. Method for each: I read the note and the body sentence, opened the page image when the note says IMG, compared the quote letter by letter, tested the link and the leaf, and compared the label D, R or H with the source. "OK" means all four agree. Notes marked "text only" were checked for the mark only (the note says that no image was read).

| Section | Notes | Result |
|---|---|---|
| 20.1 | 201-1, 201-3, 201-7, 201-9, 201-11, 201-13 | OK. 201-3 (Riecke, p. 4, machine text only, said so) and 201-9 (pp. 354 to 380) say what they did not read. See N6 for 201-9 |
| 20.2 | 202-2, 202-3, 202-9, 202-10, 202-11 | OK. 202-9 and 202-10 are read on the image (Joule p. 111; Rankine p. 575). 202-11: label R, SEC for the life dates, see N4. 202-10 and chapter 19: the *Manual* p. xxxi sentence "Messrs. Helmholtz and Waterston may be referred to as having aided that progress" is in chapter 19 and chapter 19 does not name Herapath. As the note says |
| 20.3 | 203-9, 203-10, 203-17 | OK. 203-9: Rayleigh's footnote on p. 21 agrees with the page. 203-17: R for the lives and D for the sentence, as written; see N4 |
| 20.4 | 204-3, 204-6, 204-9, 204-12 | OK. 204-3: abstract read in the reprint of 1884 (leaves n322, n323). 204-9: see N3. 204-12: see N4 |
| 20.5 | 205-3, 205-10, 205-11, 205-12, 205-18, 205-19, 205-23 | OK. 205-10, 205-11 and 205-12 agree with p. 318. 205-18 and 205-19: marked OCR, and I read the pages on the image (N3). 205-23 is correctly marked: the age of $33$ years and $253$ days is RECOMPUTED |
| 20.6 | 206-10, 206-11, 206-19, 206-20 (by this book), 206-23 to 206-26 | OK. The 4 notes by this book carry no type, as they say "Not a claim about the past" |
| 20.7 | 207-14, 207-15, 207-16, 207-19 to 207-23 | OK. 207-15 says "REC" and "page image not seen" for Dulong's 1,421 and says that Clausius 1857 has 0 hits for "Dulong". As the text says |
| 20.8 | 208-1, 208-2, 208-4, 208-7, 208-17, 208-19, 208-20 | 208-17: defect B2. The others OK. 208-19 (KNAW and KNMI pages, text only, said so) |
| 20.9 | 209-3, 209-6, 209-17, 209-20, 209-21, 209-23, 209-25, 209-28 to 209-34 | 209-6 and 209-3 against line 1130: B2. 209-31: B4. 209-33 and 209-34 agree with the images (0 hits for "Maxwell" and "Mayer" in the machine text of the number; the Mayer sentence is on p. 325 of the Fortschritte as quoted) |

Link test: every archive link in the sample opens the page that the note names. Leaf offsets stated in the notes (Herapath +24 and +26; Waterston +28; Joule +14; Annalen 103 −177; Annalen 105 −161; Fortschritte XII +80; XIII +43; for 1858 +55) are correct on the pages I opened.

### 2.4 Relations between people

No relation rests on a citation alone. Joule's sentence on Herapath (p. 111) is called a printed act of one author. Rankine's art. 57 names "Mr HERAPATH and Mr WATERSTON" together and the chapter calls it a printed judgement. The notice of the Fortschritte that names "Mayer" is called "a statement of the reporter, not of Clausius". All three agree with the images. The chapter's range for the days between the paper and the join, 3031 days, was not recomputed (REVIEW-A B1 concerns the join itself).

## 3. Axis T: the reader's path

A reader with school algebra: can follow each derivation?

| Derivation | Premises named | Hand steps given | General claim proved or marked | Result |
|---|---|---|---|---|
| 20.2 Herapath, heat as momentum | P1 to P3 | yes, (i) to (v) | Not proved: marked, with the sentence "Not proved in this chapter" | PASS |
| 20.3 Waterston, $3gn$ and $6gn$ | P1 to P4 (and P1 to P3 for the change) | yes: (20.124) to (20.149) (i) to (v); (20.125) (i) to (v) | The premise of cohesion at impact is "Not proved in this chapter", with a FLAG | PASS. Hand calculus appears as "$\int 2mu\cdot\Delta^3\phi(u)\,u\,du$": a reader with school algebra needs the integral as a sum; the chapter gives the step "the integral runs over the approaching half". See N7 |
| 20.5 Krönig, factor $1/6$ and $1/3$ | named | yes | stated | PASS (read in part) |
| 20.6 Clausius, $p=nmu^2/(3v)$ | named | yes | the equal distribution of directions is a premise, named | PASS |
| 20.9 $l=\tfrac34 l'$ and $\bar r=\tfrac43 u$ | P1 to P4 at the step that uses them (note 209-17) | yes, by two substitutions | proved here for equal speeds, stated | PASS in the part read |

Passages repeated between sections: see N1.

## 4. Non-blocking items

**N1. Three passages repeat a quote between sections.** (20.5) and (20.194) both give the footnote of Clausius on Siemens and Joule in full German (lines 109 and 593). (20.18) and line 686 both give the sentence "Krönig nimmt an, dass die Gasmolecüle nicht um bestimmte Gleichgewichtslagen oscilliren ...". Line 706 and (20.310) at line 870 both give "Zu derselben Formel gelangt man, wenn man, wie es Krönig gethan hat". Each repeat names the place of the first use, so the reader is not misled. Keep one full quote and give the second as a reference, if the length matters.

**N2. Rayleigh's second footnote (p. 26) stands after the Joule sentence.** The chapter says (line 402, "Not proved") that the footnote is "in the footnote to Section IV on p. 26". The page image shows the footnote at the foot of the page and not at a marker in the sentence quoted. Reword: `in the footnote at the foot of p. 26`. (Page read on the image.)

**N3. Notes 205-18 and 205-19 can be upgraded from OCR to IMG** for the pages I read (p. 352 on leaf n432 and the pages on n433). Note 204-9 gives p. 110 where the sentence stands on p. 111 in my reading of leaf n124. Check the note against the page.

**N4. The label H for life dates.** Notes 202-11, 203-17 and 204-12 give the life dates from an encyclopedia or an extract and label them R, SEC. A date taken from a secondary source is a historian's statement. Change `Type R, SEC` to `Type H, SEC` or keep R if the book defines R as "any later recollection or compilation" (BRIEF.md). The book's own rule decides.

**N5. The "Hm." of p. 352 closes the notice before it.** The chapter says "the notice ends with 'Hm.'". On leaf n432 the "Hm." stands at the end of the preceding review. The notice that the chapter uses ends on p. 354. Replace `p. 352` by `p. 354` in the sentence, or say "the preceding notice".

**N6. Note 201-9 is long and has a mixed mark.** It lists the pages as `354, 355, 357, ...` and gives the mark in two groups (IMG for some, OCR for others). Split it by page: one line "IMG: ..." and one line "OCR: ...".

**N7. Waterston derivation, step (i).** "$\int 2mu\cdot\Delta^3\phi(u)\,u\,du$" is a school-level sum written as an integral. Add one sentence: `(read the integral as the sum, over all approach speeds, of impacts times momentum)`. The chapter already gives the meaning in P3.

## 5. What I did not do

- I did not open Clausius 1857 p. 379 or Waterston pp. 6 and 9 on the image again after the first pass. They were in the first pass.
- I did not read the whole text of the chapter (about 103,500 words). I read the head, 20.1 in part, 20.2, 20.3 (20.124 to 20.126), 20.5, 20.6, 20.8 and 20.9 in part, the Not found list, the problems and solutions, and all notes by script.
- I did not recompute the numbers of the programs (`code/ch20/`). I did not run `check_links.py` (it takes more than 3 minutes and ASSEMBLY.md reports PASS for 197 links).
- I did not judge the licences of the figures again (REVIEW-A B4 stands).
- I did not open the two last-fetched images, `sim_annalen-der-physik_1858_105_10` n79 and n85.
- I did not edit `chapter20.md`. Every fix above is text for the owner.

## 6. Report

REVISE. 4 blocking, 7 non-blocking. 45 page images opened; 60 notes checked by eye; all 206 notes checked by script for type and mark.

Blocking:
1. B1: 16 references "note N" use section-local numbers. The HTML prints 1 to 206 with no label. Replace by the printed numbers (table in 2.2) or print the labels.
2. B2: p. 254 of Annalen 105 is "machine text only" in lines 1130, 1132, 1144, 1407 and note 208-17, and "IMG" in notes 209-3, 209-6, 209-21 and 209-25. It was read on the image (leaf 93). Fix the five places.
3. B3: Not found item 5 lists the archive identifiers of Fortschritte XII and XIII as open. Notes 205-18 and 205-19 give them. Delete the clause.
4. B4: (20.505) and note 209-31 say that the notice has no author's name. Leaf 380 (p. 325) ends with the signature "Im.". The notice begins on p. 323, which was not read.

Non-blocking: N1 (3 repeated quotes), N2 (Rayleigh footnote place), N3 (OCR to IMG; note 204-9 page), N4 (label H for life dates), N5 ("Hm." closes the preceding notice), N6 (note 201-9 split), N7 (one sentence on the integral in 20.3).
