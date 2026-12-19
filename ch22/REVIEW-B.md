# REVIEW-B, chapter 22: Maxwell, the law of speeds and the friction of gases

Stage V-B. Reviewer: an opus subagent (not the writer of the chapter). Axes E (evidence), T (text), L (licences), W (links, joins), O (order, notation, lists). Axis P and the numbers belong to `REVIEW-A.md`, which was read first. Its items are written "A-B1", "A-N1" and so on, and are not repeated. The numbers B1 to B8 and N1 to N21 are the numbers of this file.

Files read: `ch22/chapter22.md` (in full), `ch22/chapter22.html` (as text), `ch22/REVIEW-A.md`, `ch22/ASSEMBLY.md`, `ch22/FIGURES.md`, `ch22/img/MANIFEST.md`, `ch17/img/MANIFEST.md` and `ch19/img/MANIFEST.md` (the rows of the two reused portraits), the last part of `ch21/chapter21.md`, `CH17-PLAN.md` section 10 (the join test), `PIPELINE.md`, `ch21/REVIEW-B.md` (form). Changed: this file only. No commit, no server, no subagent.

## 1. Verdict

**REVISE. 8 blocking defects, 21 non-blocking items.** All 8 blocking items are text edits. No image must be removed. No link is wrong. Section 2 lists the pages that were compared. The quotations on them agree with the print, except for the items of sections 3 and 4.

| Axis | Result | Blocking | Non-blocking |
|---|---|---|---|
| E, evidence | Pages of 12 prints opened that REVIEW-A did not open. One quotation has a changed word order. One page (Phil. Mag. 20, p. 32) is called "machine text only" in four places and "read on the image" in two, and its content answers a question that the chapter leaves open | B2, B3, B4, B5, B6, B7 | N2, N3, N4, N5, N6, N8, N10, N21 |
| T, text | No drama, flattery or invented scene was found in the full read. Some sentences are incomplete or ambiguous | none | N1, N7, N11, N12, N13, N14 |
| L, licences | 12 images opened; captions and alt texts agree with them. Two notes state a licence limit that the item does not have | B1 | N9 |
| W, links and joins | 73 of 73 page links show the page that the note names. 10 joins tested: 9 work, 1 names the wrong object | B8 | none |
| O, order | N1 and N6 contradict each other in three places; "Not found" lacks 7 gaps that the text states | none | N15, N16, N17, N18, N19, N20 |
| Total | | **8** | **21** |

## 2. Page images opened (REVIEW-A did not open these)

| Source | Pages | Used for | Result |
|---|---|---|---|
| *Report* 1859 (Aberdeen) | p. 9 (n400) | 22.1, the abstract | PASS |
| *Report* 1860 (Oxford) | pp. 15, 16 (n342, n343) | 22.68 | PASS. The eight points are on the image; see N10 |
| *Phil. Mag.* (4) 19, Part I | pp. 19, 20, 23 to 27 | 22.1 | PASS |
| *Phil. Mag.* (4) 20, Parts II and III | pp. 21, 23, 24, 27, 31, 32, 33, 34 | 22.2, 22.3, 22.7 | PASS for the quotations. FAIL for the status of pp. 23, 32, 34 and for what is said of p. 32: B2, B3 |
| *Phil. Trans.* 156, the lecture | pp. 249 to 256, 261, 262 | 22.5, 22.6 | PASS, except N4 (p. 261) and N21 (p. 252) |
| *Proc. R. Soc.* 15, abstract of the lecture | pp. 15, 17 on the image; pp. 14, 16 in machine text | 22.305a | The numbers are right. The account of Annalen 113 is wrong: B7 |
| *Annalen* 115, Clausius | pp. 1, 5, 13, 17, 47, 48, 49, 55, 56 | 22.7 | PASS, except p. 55 (B4) and N5 (p. 17) |
| *Phil. Trans.* 157 | pp. 49, 50, 52, 53, 55, 63, 71, 79, 82 to 85 | 22.8, 22.9 | PASS, except the count of N6 |
| *Memoir* of Stokes, vol. 2 | p. 8 | 22.1, 22.4 | PASS |
| *Life* (1882) | pp. 318, 335, 336, 341, 342 | 22.5, 22.7 | PASS for the words quoted. See N3 for the next sentence of p. 336. "Clausius" is not on p. 342 |
| *Scientific Papers*, vol. 1 | p. 377 (n424) | 22.1 | PASS |

In machine text, for absence tests and for B7: *Phil. Mag.* 19 pp. 19 to 32; *Phil. Trans.* 157 pp. 49 to 88; *Annalen* 113 (items `sim_annalen-der-physik_1861_113_5`, `_6`, `_7`).

## 3. Blocking defects

**B1 (axis L). Two notes give the scan of vol. 20 a licence limit that it does not have.**
Location: `chapter22.md:1152` (note 222-9) and `chapter22.md:1164` (note 223-2).
Fault: the notes say "The scan has a licence that limits reuse to text" and "The scan limits reuse to text, and no image of it is used". The metadata of `bub_gb_UFRGAAAAcAAJ` on archive.org has the Public Domain Mark 1.0. `img/MANIFEST.md` and the caption of Fig. 22.5 (line 267) say the same, and that figure is an image of p. 21 of this scan. The limit (CC BY-NC 3.0) belongs to the scans of *Phil. Mag.* 19 and of the two *Reports*; the same words in notes 221-3, 221-8, 222-2, 222-12, 223-8 and 224-2 are right and stay. Do not use a global replacement.
Fix, line 1152: replace "The scan has a licence that limits reuse to text." by `The item has the Public Domain Mark 1.0; Fig. 22.5 is an image of p. 21 of this scan.`
Fix, line 1164: replace "The scan limits reuse to text, and no image of it is used." by `The item has the Public Domain Mark 1.0.`

**B2 (axis E). Page 32 of Part II is called unread in one section and read in another, and the calculation printed on it is left out.**
Locations: `chapter22.md:261` (22.66), `:276` (22.66e), `:278` (22.66f), `:362` (22.126), `:1152` (note 222-9), against `:713` (22.364a) and `:1222` (note 227-3).
Fault: lines 261, 276 and 1152 say that pp. 23 and 32 are known from machine text only. Lines 713 and 1222 say that both were read on the image. Line 278 and note 222-9 put p. 34 in the machine-text list, and line 261 omits it. I opened pp. 23, 32 and 34 on the image. Line 276 then passes over p. 32, which holds the calculation and the table behind the number 10,000,000. Line 362 says "the first printing has no word 'times'". That is true of p. 37. It is false of p. 32, which prints "about 10,000,000 times greater than". Line 362 also says "no test of the number 10,000,000 is printed" and does not say that its calculation is printed.

Fix, line 261: replace the last sentence by `Of these, the heads of XIV and XVII, and the pages 22, 25 and 28, are known from machine text only; the other pages were read on the image.`

Fix, line 276: replace "The page 32 is known from machine text only. At the top of p. 33:" by

> `Page 32 (IMG) gives the calculation. The energy of a particle is $E = \tfrac12\beta Mv^2$, "where $\beta$ is a coefficient, the experimental value of which is 1.634". With $J$ the mechanical equivalent of heat and $q$ "the transfer of heat in thermal units", the print has (60) $Jgq = -\tfrac34\,\beta plv\,\dfrac1T\dfrac{dT}{dx}$. Its inputs are $J = 772$ foot-pounds, $p = 2116$ pounds to the square foot, $l = 1/400000$ inch, $v = 1505$ feet per second and $T = 522$, "or 62° Fahrenheit". The result is (61) $q = (T' - T)/(40000\,x)$ for a stratum of air "$x$ inches thick". Recomputation from these inputs gives 41,303 in place of 40,000. The print then takes a table of resistances from "Prof. Rankine's work on the Steam-engine, p. 259", "as computed from a Table of conductivities deduced by M. Peclet from experiments by M. Despretz": gold, platinum and silver 0.0036, copper 0.0040, iron 0.0096, lead 0.0198, brick 0.3306, and "Air by our calculation" 40000. The quotient $40000/0.0040$ is $10\,000\,000$. The page ends: "It appears, therefore, that the resistance of a stratum of air to the conduction of heat is about 10,000,000 times greater than", and p. 33 goes on:`

Fix, line 278: replace "its equations are on p. 35, and p. 34 is known from machine text only" by `its equations run from p. 34 to p. 35`. (Equations (62) to (64) are on p. 34.)

Fix, line 362: replace "the first printing has no word "times". Gaps: **no test of the number 10,000,000 is printed**;" by `the first printing has no word "times" on p. 37, and p. 32 has "about 10,000,000 times greater than that of a stratum of copper of equal thickness". Gaps: **the calculation of the number is printed on p. 32 (22.66e), and no experiment on the conduction of air is printed beside it**;`

Fix, line 1152: replace "Pages read on the image: 21, 24, ... are from machine text." by `Pages read on the image: 21, 23, 24, 26, 27 and 29 to 37. Pages known from machine text only: 22, 25 and 28; the heads of XIV and XVII are from machine text.`

**B3 (axis E). The chapter says that it cannot decide whether Maxwell made the two oversights; p. 32 decides most of it.**
Location: `chapter22.md:719` (22.365): "Clausius gives no number for copper; ... a ratio of $5.0$ ... that this book does not check. Whether the two oversights that Clausius names are in Maxwell's calculation is not decided here; the page of Rankine was not opened."
Fault: p. 32 cites Rankine p. 259 and prints his numbers, so the source that Clausius names is confirmed by Maxwell's own page. Maxwell's $q$ is per second, because $v$ is in feet per second, and it is divided directly by the table value 0.0040. The ratio of copper and lead is in the same table: $0.0198/0.0040 = 4.95$. Only two points still need Rankine's page: that his unit of time is the hour, and the factor 0.4536.
Fix: replace from "Clausius gives no number for copper;" to "the page of Rankine was not opened." by

> `Clausius gives no number for copper. The table that Maxwell prints on p. 32 of Part II (22.66e) has 0.0198 for lead and 0.0040 for copper, a ratio of 4.95, and $1400\times4.95 = 6930$, which agrees with the "about 7000" of the note. The same page supports the two statements of Clausius in part. It cites "Prof. Rankine's work on the Steam-engine, p. 259", so the source is the one that Clausius names. Its number for air, 40000, comes from a speed in feet per second, so it refers to a second, and it is divided by the table's 0.0040 with no factor of time. If the table refers to an hour, as Clausius says, the quotient must be divided by 3600, and also by 0.4536 for the second oversight: $10\,000\,000/(3600\times0.4536) = 6124$ for copper, and $40000/(0.0198\times3600\times0.4536) = 1237$ for lead, against the 1400 of Clausius, who uses his own number for air [comparison by this book]. Open: the page of Rankine was not opened, so the hour as his unit of time and the factor 0.4536 rest on Clausius.`

Add the two quotients to `code/ch22/ep227_clausius.py`. In note 227-3 (line 1222) no change is needed for the page list.

**B4 (axis E). A quotation of Clausius has words in an order that the print does not have.**
Location: `chapter22.md:719`, near the end: He adds that the phenomenon "kann man sogar ... als einen neuen Bestätigungsgrund für die Hypothese anführen".
Fault: p. 55 (image) prints: "Ja man kann hiernach sogar dieselbe Erscheinung, welche mit besonderem Nachdrucke gegen die Hypothese geltend gemacht wurde, als einen neuen Bestätigungsgrund für die Hypothese anführen." The words "kann man sogar" are not in the print.
Fix: replace the sentence "He adds that the phenomenon ... of the hypothesis)." by

> `He adds: "Ja man kann hiernach sogar dieselbe Erscheinung, welche mit besonderem Nachdrucke gegen die Hypothese geltend gemacht wurde, als einen neuen Bestätigungsgrund für die Hypothese anführen." (translation by this book: "Indeed one can, after this, even cite the same phenomenon, which was urged with special emphasis against the hypothesis, as a new ground of confirmation for the hypothesis.")`

**B5 (axis E). The list "Named only" puts Peclet in the wrong paper.**
Location: `chapter22.md:13`.
Fault: the line gives Peclet as one of the "inputs of the paper of 1867". Line 813 says that a search of that paper for "Peclet" has no hit; I repeated the search and found 0 hits. He is named on p. 32 of Part II (1860) and on p. 54 of Clausius. Despretz, named on the same p. 32, is missing. Rankine is named in both papers of Maxwell.
Fix: replace the line, up to the note marker, by

> `- Named only: Bernoulli, Herapath, Joule, Krönig (named on p. 19 of Part I); Rankine, Peclet and Despretz (the sources of the table of resistances on p. 32 of Part II; Clausius names the first two again in 1862); Jochmann (named by Clausius as the author of objections); Poisson, Forbes, Everett, Rankine, Regnault, and Brande's Journal as the place of a print of Graham (the paper of 1867).`

**B6 (axis E). The head dates the measurements to 1866.**
Locations: `chapter22.md:17` "Maxwell measures the friction of air in 1865 and 1866"; `chapter22.md:29` "the experiment of 1866".
Fault: the paper was received on 23 November 1865. The dated experiment that the chapter gives is of 9 May 1865 (22.245). The print shows no measurement of 1866. The "Note, added February 6, 1866" is a correction. The day in 1866 is the reading, 8 February.
Fix, line 17: `Maxwell measures the friction of air in 1865, reads the result on 8 February 1866, compares it with Meyer's value,`
Fix, line 29: `**It does not write that the experiments of 1865 tested the law of speeds**: they tested the consequence that the friction does not depend on the density.`

**B7 (axis E). Two correct citations are treated as a conflict of which one must be a printer's slip.**
Location: `chapter22.md:609` (22.305a).
Faults: (a) The line sets "p. 383" of the abstract against "p. 55" of the lecture and says "This book does not decide which print has the printer's slip in each case". Meyer's paper "Ueber die Reibung der Flüssigkeiten" is printed in three parts of vol. 113: from p. 55, from p. 193 ("Fortsetzung von S. 86") and from p. 383 ("Schlufs von S. 238") (machine text). Both page numbers are places of one paper. The abstract also cites p. 76 for the edge. (b) "It differs from the lecture in four numbers": the 0.8 per cent is an additional statement and the page is not a conflict, so two numbers differ. (c) The quotation drops the degree signs. Page 15 (image) has "from 50° to 185° F.".
Fix, first part: replace "It differs from the lecture in four numbers." by `Two of its numbers differ from those of the lecture.`
Fix, quotation: `"Experiments, in which the temperature ranged from 50° to 185° F., agreed with the theory to within 0.8 per cent."`
Fix, page of Meyer: replace "The abstract gives the page of Meyer's paper in Poggendorff's *Annalen* 113 as "p. 383" and the lecture's note gives "p. 55"." by

> `The abstract cites Meyer's paper in Poggendorff's *Annalen* 113 at "p. 383", and the lecture's note cites it at "p. 55". The two do not conflict: the paper "Ueber die Reibung der Flüssigkeiten" is printed in three parts, which begin on pp. 55, 193 and 383 (machine text of the volume).`

Fix, last sentence: `This book does not decide which print is wrong on the probable error and on the temperature coefficient, and it uses the lecture's numbers.`
Change the marker "IMG for pp. 16 and 17" to the pages that the writer opened. I read pp. 15 and 17 on the image. The chapter names no item for this abstract. The item is `paper-doi-10_1098_rspl_1866_0009` (Public Domain Mark); add it to note 226-1.

**B8 (axis W). The join of 22.6 and 22.7 names the wrong object.**
Locations: `chapter22.md:663` and `:669`.
Fault: the two paragraphs speak of "One more critic of the law of 1860" and "two critics of the law of 1860". In this chapter "the law" is the law of speeds. Line 695 says that Clausius states no judgement on it, and Meyer's objection concerns the friction and the pressure. Line 669 also says that the letter of 1860 "corrected the mean relative speed of Part I". Line 292 says that the two results are both exact, each for its own assumption.
Fix, line 663: `One more critic of the paper of 1860 has not yet been read: Clausius, who in January 1862 printed a paper on the conduction of heat and judged the calculation of Maxwell in it. The next section reads him.`
Fix, line 669: `Section 22.6 ended with two critics of the paper of 1860.` and `His letter of Wednesday 25 April 1860 gave another mean relative speed, $\tfrac43$ in place of $\sqrt2$, for molecules of one speed (section 22.2), and no printed answer to it was found.`
With this change the join has a named person (Clausius), a dated document (25 April 1860, January 1862) and a numbered result ($4/3$ and $\sqrt2$).

## 4. Non-blocking items

**N1. Line 69, an incomplete sentence that shows in the HTML.** "Weekdays and day counts are those of" ends at a hidden comment. Write `New Style. Weekdays and day counts are computed by this book.`

**N2. Line 17, "calls his first assumption 'precarious'".** The print of 1867 says that the assumption "may appear precarious" (p. 62). Write `that says that his first assumption "may appear precarious"`. Make the same change in lines 132 and 951.

**N3. Lines 723 and 732, the letter of 21 April 1862.** The *Life* p. 336 (image) goes on: "Several experimental results have turned up lately, rather confirmatory than otherwise of that theory." The chapter says "one sentence" and does not give it. Add it after the quotation, with `The letter does not name the experiments.` The mention in the letter of 30 May 1859 is read in section 22.1; correct the pointer "section 22.4". I opened p. 342: the name of Clausius is not on it. With A-N18, both index pages are now checked on the image.

**N4. Line 482, a silent correction.** Page 261 prints "more familar" [sic]. Write `"more familar [sic]"`, or state the correction in the note.

**N5. Line 695, the words "soll darstellen" in quotation marks.** The print has "darstellen soll". Write `The words "darstellen soll"`.

**N6. Line 753, "Five sentences of p. 51 name a living author".** On p. 51 four sentences print a name (Joule, Clausius twice, Meyer). Herapath is named on p. 50 and is "This author" on p. 51. Write `Five sentences of pp. 50 to 51 concern a living author; Herapath is named on p. 50.`

**N7. Line 446, the heading "Thomson's problem of January 1865".** It reads as if Thomson set the problem. Line 29 says that he did not. Write `Maxwell's problem for Thomson, January 1865, and the apparatus`. If the plan or other chapters cite the heading, change them together.

**N8. Section 22.5, fig. 9 of the plate is not mentioned.** Fig. 9 of Plate IX (Plate XXI of the first printing) shows a net of curves of the same kind as the drawing in the letter of 5 January 1865 (*Life* p. 341). The chapter prints both images and does not point from one to the other. Add after the description of the drawing: `Fig. 9 of the plate of the lecture shows a net of the same kind; neither print says that the two drawings are of one problem.`

**N9. Line 496, the portrait of Thomson.** The image carries the line "Emery Walker Ph. sc.". The caption gives the deaths of Thomson and Thompson, who did not make the picture. Add: `The photographer is not named in the book; the plate is by Emery Walker (died 1933).` Add the same words to the manifest row.

**N10. Line 284, p. 16 of the Report of 1860.** It is marked "known from machine text only". I read it on the image (n343), and the eight points agree. Delete the bracket and write `pp. 15 to 16, IMG` in the label. Change note 223-8 (line 1176), "p. 16 is machine text only" and "OCR for p. 16", in the same way.

**N11. Line 450, two documents in one sentence.** "Part I ... ended ... with a question to Stokes in a letter of the year before" puts the letter into Part I. Write `Part I of January 1860 ended its result on the friction of a gas with a sentence about the one experiment that its author knew. A letter to Stokes of the year before had asked him a question on the same point (22.187 and 22.191a of section 22.4).`

**N12. Line 492, a sentence without a verb.** "Thursday 5 January 1865, and the railway day "Jan 3" is ..." Write `The letter is of a Thursday. The railway day "Jan 3" is Tuesday 3 January 1865 if ...`

**N13. Line 520, "The three days of the print" is followed by four days.** Write `The four days of the print`.

**N14. Lines 891 and 895.** Line 891 gives the years of chapter 24 as "1868, 1867, 1871 and 1872"; write them in order. In line 895 "a value that no distribution of speeds without direction has" is not clear. Write `a value that no distribution of velocities that is the same in all directions has`.

**N15. N1 (lines 902 to 908) against the text.** Rule 5 says that $k$ stands only inside a quotation. N6 gives $k$ a meaning in 22.5, 22.6, 22.7, 22.8 and 22.9. Add to rule 1 `except where N6 gives a letter another meaning in one section` and to rule 5 `except in the sections that N6 names`. In rule 7, "temperature; In sections" has a capital after a semicolon.

**N16. N2 (lines 935 and 940) states letters that the text does not use.** The table says that the chapter writes $\beta_s$ for the slip and $K_C$ for the constant of Clausius. Section 22.6 writes $\beta$ (22.302) and section 22.7 writes $K$. Delete the two statements and put $\beta$ and $K$ in N6. The sign $t_F$ stands only in rule 7 of N1; delete it or use it.

**N17. N3 (line 945).** (a) In "the sign of eq. (7)" the letter $\ell$ (mean path) stands for the decrement $l$, twice. Write $l$. (b) The last part ("the thread between Maxwell and Clausius is read in one account as one direction and in another as judgement in print") reports a difference between two working files, not between two prints. Delete it.

**N18. N5 (line 961), "Part I numbers its equations (1) to (60) or so".** Part I ends with (25). The numbers go on through Parts II and III: p. 32 has (59) to (61) and p. 34 has (62) to (64). Write `The three Parts of 1860 number their equations in one series; Part I ends with (25), and p. 34 of Part III has (64).`

**N19. N6 (lines 969 to 1009).** (a) The rows for 22.2 ($M$) and 22.6 ($u$) stand at the end, out of order. (b) Three entries say "not used" ($I$ in 22.4; $\theta$ and $v$ in 22.7); delete them. (c) The row for $\vartheta$ calls it "the angle of an encounter" as in rule 7 of N1, but rule 7 speaks of the half-angle of deflection, and here it is the angle between two directions; delete the bracket. (d) Letters with a local meaning and no row: in 22.6 $\alpha$ (expansion per degree), $\beta$ (slip), $c = 4b^2\rho/\mu$, $n$ (frequency), $N$ (number of surfaces), $A$, $s$, $p$, $q$ and $T$ (time of five vibrations); $\omega$ in 22.5 and 22.6; in 22.7 $\gamma$ (specific heat of unit volume), $N_0$ and $E$; in 22.8 $\beta$ as a modulus. The scan `symbol_scan.py` passes because N2 declares these letters with other meanings.

**N20. "Not found" (lines 1010 to 1022).** The text states 7 gaps that the list lacks: the manuscript of the letter of 30 May 1859 and the answer of Stokes (22.1, line 105); the day of the reading at Oxford (22.2, line 284); the sense of the $\mu'$ of Stokes (22.4, line 412); the person to whom the letter of 28 January 1862 is addressed (22.4, line 440); the page of Rankine (22.7, line 719); the edition of the letters by Harman, which was not read (22.9, line 885); and Plate XXI of the first printing, which was not opened (22.5, line 469).

**N21. Line 506, "The unit of the scale is not printed on that page".** True, but p. 252 gives it, and line 465 quotes it: the divisions of the scale correspond to 1'.7, and "the readings are usually taken to tenths of a division". Add: `Page 252 gives the unit: one division is 1'.7 of arc, read to tenths. If the last figure is a tenth, the first arc, 8309 - 1740 = 6569, is 656.9 divisions, or about 18 degrees 37', which is within the 19 degrees 36' of the scale [comparison by this book].`

## 5. Relations between people

One document for each tie was read on the image, unless the table says otherwise. No relation in the chapter is stronger than its document.

| Persons | What the document shows | Result |
|---|---|---|
| Maxwell and Stokes | Letters of 30 May 1859 and 18 December 1866 (*Memoir* 2; the second read by REVIEW-A); the pointer to Meyer's memoir, *Phil. Trans.* 156 p. 267. Maxwell's side only | PASS |
| Maxwell and Thomson | "I set Prof. W. Thomson a prop." (*Life* p. 341); "I am indebted to Professor W. THOMSON" (156, p. 261); "I wrote to Professor Sir W. THOMSON" (157, p. 86) | PASS. See N7 for the heading |
| Maxwell and Clausius | The letter in print of April 1860, the paper of 1862, "After reading his investigation" (157, p. 51), the private letter to Campbell. No letter between the two | PASS for the class "judgement in print". See B8 for the object of the judgement |
| Maxwell and Campbell; Maxwell and Cay | Letters in the *Life*, pp. 335 to 336 and 341 to 342 | PASS |
| Maxwell and Katherine Maxwell | "Mrs. Maxwell acted as stoker" (*Life* p. 318, type R); no hit in the machine text of the lecture | PASS, and the chapter states the absence |
| Maxwell and Becker of Elliott Brothers | *Phil. Trans.* 156, p. 250 | PASS |
| Maxwell and Meyer, Graham, Herapath | Use of work and judgements in print | PASS. The chapter states no personal tie |

## 6. Joins

| Join | Person, document, object | Result |
|---|---|---|
| Chapter 21 to 22 | Meyer; the book of 1864; the spread of the speeds | PASS |
| 22.1 to 22.2 | Clausius; letter of 25 April 1860; $4/3$ and $\sqrt2$ | PASS |
| 22.2 to 22.3 | Maxwell; Part III, July 1860; the two specific heats | PASS |
| 22.3 to 22.4 | Maxwell; Part I; friction and density | PASS |
| 22.4 to 22.5 | Stokes; letter of 1859; the test by an apparatus | PASS. Wording: N11 |
| 22.5 to 22.6 | Thomson; the lecture of 8 February 1866; the three disks | PASS. Wording: N13 |
| 22.6 to 22.7 | Clausius; the paper of 1862; "the law of 1860" | FAIL: B8 |
| 22.7 to 22.8 | Clausius; letter of 21 April 1862; the paper that names him | PASS |
| 22.8 to 22.9 | Maxwell; Addition of 17 December 1866; pp. 85 to 87 | PASS |
| 22.9 to 23 and 24 | Loschmidt; 12 October 1865; mean path, law of speeds | PASS. Order of years: N14 |

## 7. Links

`check_links.py`: PASS (73 page links, 91 targets). I fetched all 73 page links by their index and compared the page heads with the notes. 0 links show a wrong page. The errata leaf of *Scientific Papers* 2 (n9) and p. 377 of vol. 1 (n424) have no printed number in the head; their text identifies them.

HTML as text: 22 images in 17 figures; every image has an alt text. 0 duplicate ids, 0 broken internal anchors, 0 comments, 0 remains of Markdown. One visible fault: N1.

`xref_check.py`: PASS (180 anchors, 90 notes, 22 of 22 images; 22.39 and 22.362 out of order, as N5 of the chapter says). `symbol_scan.py`: PASS. `problems.py`: PASS (60 checks).

## 8. Licences

Images opened (12): the frontispiece and the title page of the *Life*, *Life* p. 341, the portraits of Clausius and Thomson, Plate IX, *Scientific Papers* 1 pp. 377 and 380, the errata of vol. 2, *Memoir* 2 p. 10, the head of Stokes 1850, *Phil. Trans.* 156 p. 263. Each agrees with its caption and alt text.

| Source item | Field on archive.org | Use in the chapter | Result |
|---|---|---|---|
| `bub_gb_UFRGAAAAcAAJ` (*Phil. Mag.* 20) | Public Domain Mark 1.0 | Fig. 22.5 | Image allowed. Two notes wrong: B1 |
| *Phil. Mag.* 19; the two *Reports* | CC BY-NC 3.0 | text only | PASS, no image used |
| *Life*, *Memoir* 2, *Scientific Papers* 1 and 2 | NOT_IN_COPYRIGHT | images | PASS |
| *Phil. Trans.* 156; Stokes 1850 (`transactionsofca09camb`) | no licence field | images | PASS, public domain by date |
| Portrait of Clausius (chapter 17 manifest) | Commons, public domain, J. Keller, about 1865 | image | PASS |
| Portrait of Thomson (chapter 19 manifest) | NOT_IN_COPYRIGHT, print of 1910 | image | PASS. Name the maker of the plate: N9 |

## 9. What was found correct

- The quotations of Clausius on pp. 1, 5, 13, 47 to 49 and 56, and those of Maxwell on the pages of section 2, agree letter by letter outside the items above. The German long-s forms are kept.
- A comparison by program of 674 quoted fragments with the machine text matched 477 exactly. I read the rest one by one: they are faults of the machine text, formulas, or text between two quotations. B4 and N2 to N5 came from the page images.
- The absences hold in the machine text: "Clausi" 0 times in Parts II and III; "Clausius" 0 times in the Report of 1860; "viscosity", Avogadro, Ampère and Gay-Lussac 0 times in Part I; "copper", "Peclet" and "ten million" 0 times in the paper of 1867; Boltzmann, Loschmidt and Krönig 0 times in the same paper.
- The chapter keeps apart the received, read and printed dates of each paper, except in B6.
- The text keeps the words of the prints. It does not give "entropy", "mean free path" or "Maxwellian" to a document.

## 10. What I did not do

- I did not repeat axis P or the recomputations of REVIEW-A. I computed only the numbers of B2, B3 and N21.
- I did not open Rankine's *Manual of the Steam Engine*, p. 259, or Péclet's *Traité*. The hour as the unit of time rests on Clausius.
- I did not open pp. 22, 25 and 28 of *Phil. Mag.* 20. I read pp. 14 and 16 of *Proc. R. Soc.* 15 and the three parts of *Annalen* 113 in machine text only.
- I opened no new page of Meyer's memoir of 1865 (*Annalen* 125).
- I did not look at the rendered page in a browser. I read the HTML as text.
