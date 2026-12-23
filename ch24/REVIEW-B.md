# REVIEW-B: chapter 24, axes E, T, L, W, O

Reviewer: B (stage V-B). Date: 2026-12-19. Commit read: 39d72c8 ("ch24 W4: 23 figures (21 images, 3 drawn), links, wide equations, chapter24.html; render_check PASS").
Files read: `ch24/chapter24.md` (1465 lines), `ch24/chapter24.html` (structure), `ch24/BRIEF.md`, `ch24/ASSEMBLY.md`, `ch24/FIGURES.md`, `ch24/img/MANIFEST.md`, `ch24/REVIEW-A.md`, `ch23/REVIEW-B.md` (form), end of `ch23/chapter23.md` (line 660, (23.428)), `CHAPTER-LIST.md` (chapters 24, 25), `BOOK-DESIGN.md` 3.7 and 3.8, `PIPELINE.md` (W1b), the manifests of ch16, ch20, ch22, ch23 (four portraits).
I changed no file except this one. I ran `xref_check.py`, `symbol_scan.py`, `problems.py` (read-only), and `curl -sI` on the 11 links.

## VERDICT: REVISE: 6 blocking defects

All six are small text fixes. None needs a new source. Each has its full replacement text below. After the fixes the chapter can pass on my axes.

| Axis | Checks | Blocking | Non-blocking |
|---|---|---|---|
| E evidence | 21 images, 30+ quotation pages, 83 notes, date and day arithmetic | 3 (B1, B2, B3) | 5 (N1 to N5) |
| T text | rule words, "first", working words, rhetoric scan, tone | 3 (B4, B5, B6) | 3 (N6 to N8) |
| L licences | 21 images, 4 copied portraits, 3 Commons API reads | 0 | 3 (N9 to N11) |
| W links, joins | 11 links, 21 `img` tags, 166 anchors, 8 joins, ch23 and ch25 joins | 0 | 2 (N12, N13) |
| O order, notation | blocks of 60, N1 to N6, 83 notes, Not found, lists | 0 | 2 (N14, N15) |

Axis P belongs to `REVIEW-A.md`. I agree with A-B1 (24.254: I read P4 p. 306, the factor is 1/4), with A-B2 (lines 1016 and 1107: "reading" of the Maxwell-Boltzmann sentence is not supported; the quote in line 1016 matches P1 p. 517 exactly) and with A-N3 (Catechism; I confirm it on the image, see B2). I did not re-derive A's items otherwise.

## 1. Page images opened

### 1a. The 21 images of `ch24/img/` (each opened with Read, compared with its caption and its MANIFEST row)

| Image file | Figure | What I read on it | Result |
|---|---|---|---|
| knott-1911-p213 | 24.1 (1) | Knott p. 213: "probably the first occasion on which he put in writing his conception of those fine intelligences—Maxwell's Demons as Kelvin nicknamed them"; "I do not know in a controversial manner the history of thermodynamics" | matches |
| knott-1911-p214 | 24.1 (2) | "Now conceive a finite being who knows the paths and velocities of all the molecules by simple inspection"; "Only we can't, not being clever enough."; Thomson's pencilled "Very good. Another way is to reverse the motion..."; "Concerning Demons. 1. Who gave them this name? Thomson. 2. What were they by nature? Very small BUT lively beings" | matches; the caption's last sentence is wrong (see B2) |
| theory-of-heat-1871-p308-being | 24.2 | heading "LIMITATION OF THE SECOND LAW OF THERMODYNAMICS"; "But if we conceive a being whose faculties are so sharpened that he can follow every molecule in its course"; right margin clipped | matches; file name says 1871 (see B3, N3) |
| thomson portrait | 24.3 | oil painting, red gown | matches |
| nature-9-1874-p442 | 24.4 | "an army of Maxwell's 'intelligent demons'* stationed at the surface"; footnote "* The definition of a 'demon,' ..."; foot cropped | matches |
| maxwell-papers p713 | 24.x (line 305) | "XCIV. On Boltzmann's Theorem..."; "[Sitzb. d. k. Akad. Wien, Bd. LVIII., 8 Oct. 1868]"; "VOL. II. 90" | matches |
| wienber-63 p397, p414, p418 | P2 figures | quotes of the captions | match; grey banner of the Academy on all |
| wienber-63 p679, p707, p711 | P3 figures | quotes of the captions | match; grey banner |
| annalen-143 p211 | Ann. 143 | head "V. Zur Priorität...", "Hr. Clausius hat in einer am 7. November 1870 ... am 8 Februar 1866 überreichten Abhandlung" | matches |
| annalen-144 p265 | Ann. 144 | head; "Im sechsten Hefte dieser Ann. S. 211"; "in allen Punkten ... unbedingt die Priorität zugestehe" | matches |
| annalen-144 p271 | Ann. 144 | "Das Glied μ(V̄—V₁) fehlt meinen Gleichungen allerdings..." | matches |
| bude (Boltzmann), clausius, maxwell, stefan, thomson portraits | 24.x | studio marks, engraver lines | match captions |
| knott p114 | 24.22 | "By the study of Boltzmann I have been unable to understand him..."; "as early as August 1873" | matches |
| nature-8-1873-p438 | 24.23 | "The proof of this dynamical theorem, in which I claim the priority, has recently been greatly developed and improved by Dr. Ludwig Boltzmann."; head "[Sept. 25, 1873"; foot "© 1873 Nature Publishing Group" | matches; the page has no byline (N5) |

Figures 24.5, 24.18 and 24.19 are drawn, not files. They have no source image to compare.

### 1b. Pages opened to check quotations (all from the cache of the main session)

| Print | Pages | Quotations checked | Result |
|---|---|---|---|
| P1 (BSB scan) | 517 | the head "Von Dr. Ludwig Boltzmann, Assistenten am k. k. physikalischen Institute."; all quotes of (24.62) and (24.428) incl. "großen Kürze", "Druckfehler" | all match |
| P2 | 397, 406, 414, 415, 418 | "ohne dass natürlich dabei an einen Stoss elastischer Körper zu denken ist"; "Der Beweis dieses Satzes scheint mir vollkommen streng..."; "bis jetzt noch nicht geliefert"; "a priori unwahrscheinlich"; "wie Clausius zuerst nachwies" | all match |
| P3 | 679, 707, 711 | "Vorgelegt in der Sitzung am 13. April 1871"; slip in exponent of dt5 (p. 708 slip named by chapter); "noch nicht geliefert" | match |
| Annalen 143 | 211, 212 | "in seiner allgemeinsten zuerst von Clausius aufgestellten Form"; "6. Februar 1866" on p. 212 against "8 Februar 1866" on p. 211 (the chapter names this as open) | match |
| Annalen 144 | 265, 270, 271 | "Hr. Boltzmann, dem ich meine Ansicht ... brieflich mitgetheilt habe" (p. 270, opened for the claim of 24.188); the formula of p. 271 | match |
| P4 (OEAW) | 276, 278, 279, 283, 284, 306, 307, 324 | slip "Wämetheorie" (p. 276); "Allein der letztere Beweis scheint mir wieder Fehlschlüsse zu enthalten" (p. 278); "Jedes Molekül ist ein einfacher materieller Punkt"; "Dieser Beweis gelingt aber leicht..." (p. 279); "dass man fast sagen möchte, es verstehe sich von selbst" (p. 283); "Es ist somit strenge bewiesen..." and dE/dt with factor 1/4 (p. 306); "mathematischer Kunstgriff" and "bis auf einen constanten Factor genau" (p. 307); "folgt am klarsten, dass Maxwell's Versuche, a priori zu beweisen..." (p. 324) | all match except the word order at line 675 (B1) |
| Absence claims | P4 pp. 283, 284 | no "unabhängig", "Zufall" or "Wahrscheinlichkeit" in the passage of (24.257); the word "Entropie" absent on p. 307 | both absence claims confirmed |
| Knott | 213, 214, 114 | see 1a | match |
| Nature 8 / 9; Max. Papers; Theory of Heat | 438; 442; 713; 308 | see 1a | match |

More than 25 distinct quotations were compared. One does not match (B1).

## 2. Axis E (evidence)

Checked: every quotation above; the marker and type letter of all 83 notes (all 83 have a marker in the text, a definition, and a type D, R or H: checked by script); the status labels; the WEB dates; the claims of absence; the day and weekday arithmetic.

Dates and weekdays, recomputed with Python `datetime`: Wed 11 Dec 1867; Thu 8 Oct 1868; Tue 20 Feb 1844; Thu 17 Jun 1869; Thu 13 Apr 1871; Tue 16 May 1871; Mon 7 Nov 1870; Wed 1 Nov 1871; Thu 10 Oct 1872; Mon 22 Sep 1873; Thu 25 Sep 1873; Sat 30 Aug 1873; Thu 9 Apr 1874; Thu 8 Feb 1866; Tue 6 Feb 1866; Thu 19 Mar 1868; Mon 1 Dec 1873. All printed weekdays are right. Day counts: 302, 917, 665, 33, 546, 196, 2311, 2112, 344, 3, 671, 1923, 1463, 347, 190, 169, 23, 2182 and "24 years 231 days" (20 Feb 1844 to 8 Oct 1868) are right. The sum 2112 in the note near line 1282 (1827 + 285) is right. 

Defects (blocking): B1, B2, B3. Non-blocking: N1 to N5.

## 3. Axis T (text)

Checked against the BRIEF: words that are not words of the prints (H-theorem, Stosszahlansatz, molecular chaos, ergodic, Boltzmann factor, demon before 9 Apr 1874); use of "first"; invented thought; tone words. I scanned the prose (outside quotes, tables, equations) for about 80 drama and rhetoric words (remarkable, famous, decisive, probably, must have, felt, wanted, hoped, far above, never a, and so on). Result: 2 hits, both "never a" in "a citation is never a tie", which is the rule of BOOK-DESIGN 3.8 and is correct. The chapter has no invented scene and no thought attributed to a person without a quote. Ties: Maxwell and Boltzmann are written as "no tie" and the three ties (Clausius-Boltzmann, Maxwell-Tait, the printed exchange) each have a source and a quote. WEB dates are labelled WEB and listed in "Not found".

Defects (blocking): B4, B5, B6. Non-blocking: N6 to N8.

## 4. Axis L (licences)

All 21 images are Rule A (maker died before 1956, named) or Rule B (print before 1900), or Commons public domain with a stated basis. No CC BY, CC BY-SA, CC BY-NC, CC0. No `jstor-*` item. No Gallica or BnF. No OEAW or BSB plate (the OEAW and BSB pages were read only, not placed). The four portraits copied from earlier chapters agree with the source manifests (ch16 Thomson; ch20 Clausius; ch22 Maxwell; ch23 Stefan and Maxwell). I read the Commons records through the API for Bude, Clausius and Stefan: each reads "Public domain", Copyrighted False (Bude: Leopold Bude 1840 to 1907, 1870 to 1885, Staatliche Museen zu Berlin; Clausius: Johannes Schafgans, circa 1886, ETH-Bibliothek; Stefan: unknown author, 1893). No blocking defect. Non-blocking: N9 to N11.

## 5. Axis W (links and joins)

Links: 11 distinct `http` links in the md and html, one HEAD each with client name "book-research-client/1.0". All 11 return 200: `cu31924064123148`, `lifeofjamesclerk00campuoft`, `paper-doi-10_1038_008437a0`, `paper-doi-10_1038_009441c0`, `sbaww_63_2_0397-0418`, `sbaww_63_2_0679-0711`, `scientificpapers02maxwuoft`, `sim_annalen-der-physik_1871_143_6`, `sim_annalen-der-physik_1871_144_10`, `theoryheat02maxwgoog`, and the BSB page `bsb10535947`.

HTML: 21 `img` tags, every file exists, no empty `alt`; 274 ids, 166 `#` links, none broken, no duplicate id; MathJax present; viewport meta present. The html has the same "mark 1a" text as the md (B6).

Joins (last paragraph of a section against the first sentence of the next): 24.1 to 24.2 to ... to 24.8: all 8 hold; each "Consequence" names the date that the next section opens on. The check of dates (546 days after P3, 344 days after 1 Nov 1871) agrees with 24.5. Join with ch23: the last sentence of `ch23/chapter23.md` line 664 reads "Chapter 24 begins at the sentence of Maxwell that claims the priority for a theorem and names Boltzmann."; ch24 line 15 begins at the same sentence, with 2112 days back to 11 Dec 1867. The join holds (A-N4 is about wording only; I do not repeat it). The citations "(23.308, 23.428)" exist in ch23 (lines 573 and 660) and the quote matches word for word. Join with ch25: `CHAPTER-LIST.md` lines 393 to 405 give for chapter 25 the table of 17 February 1869 and "depends on: 12, 21", as ch24 line 1109 says. The join holds. The chapter list for ch24 says "the H-theorem, to chapters 28 and 31"; ch24 line 1107 says "chapter 28 takes it up". Consistent.

Non-blocking: N12, N13.

## 6. Axis O (order, notation, lists)

Blocks of 60: every result number lies in the block of its section (script check: 0 outside); no duplicate number; the only gap is 24.83, which is placed out of order at the end of the section (24.84 and 24.80 are the late ones: see N14). The head table "Numbers in use" agrees with the anchors (24.1 to 24.12; 24.61 to 24.86; 24.121 to 24.143; 24.181 to 24.189; 24.241 to 24.264; 24.301 to 24.321; 24.361 to 24.383; 24.421 to 24.429). N5's list of 30 numbers out of order agrees with `xref_check.py` (30). `symbol_scan.py`: 0 undeclared uses, PASS. `problems.py`: 82 checks PASS. `xref_check.py`: PASS (147 anchors, 331 citations, 83 notes). The "Not found" list has 8 items, each in the section order, and each names a gap that the text states.

Non-blocking: N14, N15.

## 7. BLOCKING defects

### B1. Line 675 (24.257): quotation in the wrong word order (axis E)

Defect. The text puts "man möchte fast sagen, es verstehe sich von selbst" in quotation marks as a word-for-word quote. P4 p. 283 reads "... dass man fast sagen möchte, es verstehe sich von selbst". Line 672 quotes it correctly and line 1097 quotes the fragment "man fast sagen möchte, es verstehe sich von selbst" correctly. Only line 675 is wrong. The brief says a quote is word for word.

Evidence. P4 p. 283 (OEAW canvas c292), image read: "so einfach ist, dass man fast sagen möchte, es verstehe sich von selbst".

Replacement. In line 675, replace

`The print has the sentence "man möchte fast sagen, es verstehe sich von selbst" for the result and no sentence`

with

`The print has the words "dass man fast sagen möchte, es verstehe sich von selbst" for the result and no sentence`

(the rest of the line stays as it is).

### B2. Line 79 (caption Fig. 24.1) and line 1124 (N1, rule 9): the chapter says the Catechism was not read on p. 214; it was (axis E)

Defect. The caption says section 24.1 "cites the Catechism from p. 215, as machine text, and does not take it from this page". Rule 9 of N1 says "Knott 1911 pp. 213 to 215 (p. 215 as machine text only)". But (24.12) at line 133, note [^241-7] at line 1319, "Not found" item 1 at line 1249 and note at line 1453 say that the heading "Concerning Demons" and answers 1 and 2 were read on the page image of p. 214. I opened the p. 214 image: it shows "Concerning Demons. 1. Who gave them this name? Thomson. 2. What were they by nature? Very small BUT lively beings". So the caption and rule 9 contradict the body and the image. The evidence label of a claim must be the same everywhere. (This is A-N3; I confirm it on the image and I rate it blocking because the false statement is in a caption and in the rules of the chapter.)

Evidence. `knott-1911-p214.jpg`, read; lines 133, 1249, 1319, 1453 of `chapter24.md`.

Replacement, caption of Fig. 24.1 (line 79). Replace

`Below the note the same page shows Knott's line on an undated letter and the first lines of the Catechism ("Concerning Demons", questions 1 and 2); section 24.1 cites the Catechism from p. 215, as machine text, and does not take it from this page.`

with

`Below the note the same page shows Knott's line on an undated letter and the first lines of the Catechism ("Concerning Demons", questions 1 and 2); section 24.1 reads these lines on this page. The rest of the Catechism stands on p. 215, which this book did not read on an image.`

Replacement, rule 9 of N1 (line 1124). Replace

`Knott 1911 pp. 213 to 215 (p. 215 as machine text only) and 114 to 115`

with

`Knott 1911 pp. 213 to 214 and 114 to 115 (p. 215, where the Catechism goes on, was not read on an image)`

Check line 1249 and line 1453 after the change: line 1453 says "p. 215 was read as machine text". Keep it only if the chapter quotes a word of p. 215. I found no quotation of p. 215; if none exists, delete that clause from line 1453 and from line 133 ("p. 215 was not read" stays).

### B3. Line 59 and note [^241-3] (line 1311): the chapter names the edition of the scanned Theory of Heat as "of 1871"; the edition is not confirmed (axis E)

Defect. Line 59 reads "on pp. 308 to 309 of the edition of 1871". Fig. 24.2 (line 110) and MANIFEST say the opposite: the item `theoryheat02maxwgoog` is a Google scan of a reprint (item record: Greenwood Press, Westport, 1970), and "the edition of this copy is not confirmed, because leaf 7 ... is blank". The MANIFEST adds that the writer of 24.1 names the edition as "the text of 1871 as reprinted in 1970". Note [^241-3] goes further than both: it speaks of "the scan of 1871", of "the 1872 edition, read in a reprint of 1970" and says "the lines that this section quotes from p. 308 are read in the 1872 edition". The MANIFEST has one scanned item for this page and no item that is a scan of 1871. So the note names two copies and two editions that the evidence does not give, and the text claims the edition of the page.

Evidence. `img/MANIFEST.md` line 24 (Theory of Heat row), line 55, line 61; `chapter24.md` lines 59, 110, 1311.

Replacement, line 59. Replace

`on pp. 308 to 309 of the edition of 1871, with the words "a being".`

with

`on pp. 308 to 309 of the text of 1871 as the scan of a reprint of 1970 gives it (the edition of the scanned copy is not confirmed), with the words "a being".`

Replacement, note [^241-3] (line 1311), full text:

`[^241-3]: J. C. Maxwell, *Theory of Heat* (London: Longmans, Green, 1871), pp. 308 and 309. The pages were read on the image of the Google scan `theoryheat02maxwgoog` (leaf 325 is printed p. 308). The item record reads "Westport, Conn., Greenwood Press", 1970; the title page (leaf 7) is blank in the scan, so the edition of this copy is not confirmed. In this scan the right margin of p. 308 is cut and some letters at the line ends are missing; the heading and the phrase quoted in Fig. 24.2 are complete. The text of the scan has the words "a being" and no other name. The contents list gives the heading as p. 307 and the page that carries it is p. 308. Type D. If the writer read a second copy (an edition of 1872), the note must name its item and leaf; this review found none.`

(The last sentence is a check for the writer; delete it if no second copy exists, and delete the words "the heading ... is p. 307" if that contents list was not read.)

### B4. Lines 144 (heading of (24.7)), 149 (caption Fig. 24.4), 3 and 26: "first print" without the qualifier (axis T)

Defect. The BRIEF and rule 8 of N1 (line 1123) allow "first" for a print only as "the first print that this chapter read" or in a quotation. The heading of (24.7) reads "The first print of the word"; the caption of Fig. 24.4 reads "The first print of the word."; line 3 says "(the first print of "demons"; chapter 28)"; line 26 says "(the first print of the word is Thomson's, 9 April 1874)". The body sentence of (24.7) and line 59 are qualified. The unqualified forms claim a fact about all prints; the chapter did not search them.

Evidence. Lines 3, 26, 144, 149, 1123.

Replacements.
- Line 144, heading: `**(24.7) The earliest print of the word that this chapter read.**`
- Line 149, start of the caption: `<strong>Fig. 24.4.</strong> The earliest print of the word that this chapter read.`
- Line 3: replace `(the first print of "demons"; chapter 28)` with `(the earliest print of "demons" that this chapter read; chapter 28)`.
- Line 26: replace `(the first print of the word is Thomson's, 9 April 1874)` with `(the earliest print of the word that this chapter read is of 9 April 1874, and the catalogue names Thomson as its author)`.

### B5. Line 499 (heading of 24.4), line 20 (list of sections), line 33 and the html (id and list): heading says "who saw it first", the section says it does not decide who was first (axis T)

Defect. The heading is "Tuesday 16 May 1871: Boltzmann and Clausius, who saw it first". The same section says in bold, line 505: "The section does not say who was first." and ends (line 598): "whom the relation belongs to is not decided here." The heading asserts a verdict that the body refuses to give, and it uses "first" without the qualifier.

Evidence. Lines 20, 499, 505, 598; `chapter24.html` lines 33 and 412 (heading id `244-tuesday-16-may-1871-boltzmann-and-clausius-who-saw-it-first`).

Replacement (heading, line 499 and line 20 in the list; and the same words in the html heading and list item). New text:

`24.4 Tuesday 16 May 1871: Boltzmann and Clausius, a claim of priority`

In the html, change the `<h2>` text and the list item the same way, and rename the id to `244-tuesday-16-may-1871-boltzmann-and-clausius-a-claim-of-priority`. Search the md and html for the old id (`#244-tuesday...who-saw-it-first`): the run of `add_links` may have used it; I found no `href` to it in the html (0 broken links), so only the heading line changes.

### B6. Line 1147 (N3): working phrase "mark 1a" in the text of the reader (axis T)

Defect. The sentence reads "it must be 2 (image compared, mark 1a)". "mark 1a" is a name of the working process (a mark in the evidence plan), not a word for the reader. ASSEMBLY.md says such phrases were removed; this one remained, in the md and once in `chapter24.html` (offset 332883). `xref_check.py` did not catch it (its list of working phrases has no "mark").

Evidence. `chapter24.md` line 1147; `chapter24.html` one hit of "mark 1a".

Replacement. Replace `(image compared, mark 1a)` with `(read on the page image)`. Make the same change in `chapter24.html`.

## 8. Non-blocking points

N1. Lines 1049 and 1107 ((24.425) and the Consequence): "So in 1896 Boltzmann points to the device of sums as the proof without definite integrals". Note [^248-6] says the sentence to which the footnote belongs was not read and that "Satz" is not tied. The line goes one step beyond the note. Better: "So in 1896 Boltzmann names section II of the paper of 1872 for a theorem that was proved without definite integrals; section II is the section of the device of sums (24.7). Which theorem the word "Satz" means was not read." Line 1107 already says only "names section II of the paper of 1872", which is exact.

N2. File name `theory-of-heat-1871-p308-being.jpg` says 1871 although the edition is not confirmed (B3). Rename on the next pass, or keep and state the caveat (it is in the caption).

N3. Fig. 24.2 caption: "text of 1871" is acceptable with its caveat. Make it "text of 1871 (as the scan of a reprint of 1970 gives it)" to agree with B3.

N4. Annalen 143: p. 211 reads "8 Februar 1866" and p. 212 reads "6. Februar 1866" (I read both). The chapter reports this as open; it is. No change.

N5. Fig. 24.23 caption: "Maxwell (died 1879)" for the sentence. The page of `nature-8-1873-p438` has no byline. The attribution to Maxwell comes from ch23 (23.308) and from the head of the discourse on p. 437, which this book did not show. Add to the caption: "the page has no byline; the author is named on p. 437 (see (23.308))" if the writer read p. 437; if not, say "the author is given by (23.308)".

N6. Line 5 ("Places"): "again professor from 30 August 1873" rests on a WEB date. The date is labelled and listed in "Not found". Add "of mathematics" to match lines 998 and 1003.

N7. Line 10: "P2 p. 418" and line 30: "P1 p. 523" use the labels P1 to P4 before N1 rule 9 (line 1124). Note [^240-1] (line 3) defines them, so the flag exists, but the reader does not see it. Add at line 10 after "P2 p. 418": "(P1 to P4 are the four papers of Boltzmann named in N1, rule 9)".

N8. Line 972 ((24.369)): "What is not said" has a sentence that is true but empty ("do not name ... any reader after 1872"). Delete the clause or give the number of prints checked.

N9. Fig. 24.14 (Clausius): the rights basis is the Commons "Public domain" tag from ETH-Bibliothek; the date of death of Schafgans was not read. The caveat is in the caption and the same as ch20. I confirmed the tag through the Commons API (Copyrighted False). Keep, and add the death date at the next pass.

N10. Wien. Ber. images (6 files): the Academy banner "©Akademie d. Wissenschaften Wien; download unter www.biologiezentrum.at" is on the page images. The print is of 1871 and is in the public domain by age; the banner is a claim on the reproduction. The captions and the MANIFEST state it. Terms of the scan are not stated by the item. Keep the caveat; no action unless the book is sold.

N11. Fig. 24.21 (Maxwell engraving): the makers' death years (engraver Stodart, photographer Fergus) were not found. Rule B holds by the date of the print (1882). Same as ch22. No action.

N12. Section 24.8: ch25 hand-over names "chapters 12 and 21" as the chapters that ch25 rests on. That agrees with `CHAPTER-LIST.md`. It adds nothing for the reader of ch24; delete if the section is to be shorter.

N13. Line 15: "This chapter goes back 2112 days to Wednesday 11 December 1867". Correct. Line 57 adds "(24.1)". Fine.

N14. Order: (24.83) has no anchor. The block 61 to 86 has 25 results and 24.83 is unused. State in N5 that 24.83 is not used (one clause), so that a reader does not look for it.

N15. N5 says "numbers in the text are not always in increasing order" and lists 30 out-of-order numbers. All 30 are real (my script and `xref_check.py` agree). No change.

## 9. What I did not check

- Axis P (proofs, numbers of derivations, the exact fractions, the 1.63 and 0.81 recomputations): reviewer A.
- Pages that the chapter itself says it did not open (for example 15 pages of P1, 12 pages of P3, 17 pages of Annalen 143, P4 pp. 309 to 370 beyond those named above). A claim about them would be outside the chapter's own limit; the chapter makes none.
- The 164 non-English quotations that I did not compare one by one: I compared about 25 on the page images (section 1b). The other quotations rest on `xref_check.py` (which only checks form) and on the notes of the writers.
- The Wissenschaftliche Abhandlungen I (1909) and Brush's translation (1966): the chapter did not reach them either.
- Chapters 18, 20 and 22 beyond the manifest rows and the "From chapter n" list: the claims "by date only" and "by page and by row only" are plain; I did not open the rows.
- The page `p. 437` of Nature 8 (author's name): I did not open it.
- Browser rendering of the html (equations, gallery layout): `render_check` passed in W4; I checked structure only.

## 10. Relations table

| Item | Source of the claim | My result |
|---|---|---|
| Maxwell to Tait, 11 Dec 1867 | Knott p. 214 (R) | matches image; "a finite being" present; the word "demon" absent in the letter |
| Boltzmann on Maxwell's "Kürze", 1868 | P1 p. 517 | quote exact |
| Maxwell on Boltzmann, 1873 | Nature 8 p. 438 | quote exact |
| Maxwell on "Boltzmann's Theorem", 1879 | Max. Papers II p. 713 | head and bracket exact |
| Clausius and Boltzmann | Annalen 143 p. 211; 144 pp. 265, 270, 271 | tie by two letters and a printed exchange; quotes exact |
| Maxwell and Boltzmann | none | "no tie in the sources read" is a fair statement |
| Thomson and the word | Knott p. 214 (Catechism); Nature 9 p. 442 | date 9 Apr 1874 only; catalogue names Thomson (type R, stated) |
| A-B2 (reading of the Maxwell-Boltzmann sentence) | `REVIEW-A.md` | I agree |
| A-N3 (Catechism p. 214/215) | `REVIEW-A.md` | I agree; blocking here (B2) |
| A-N4 (ch23 line 664) | `REVIEW-A.md` | the join holds; only wording |

## 11. Final list of what to change

1. Line 675: quote of p. 283 (B1).
2. Lines 79, 1124 (and 1453): Catechism p. 214 read, p. 215 not read (B2).
3. Lines 59, 1311: edition of the Theory of Heat (B3).
4. Lines 3, 26, 144, 149: "first print" with the qualifier (B4).
5. Lines 20, 499 and the html heading, list and id: heading of 24.4 (B5).
6. Line 1147 and the html: "mark 1a" (B6).

After the changes rerun `assemble`, `xref_check.py`, `symbol_scan.py`, `problems.py` and `render_check` (the html is rebuilt from the md).
