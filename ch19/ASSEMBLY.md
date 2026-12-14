# Assembly of chapter 19 (stage W3), 2026-12-14

Product: `ch19/chapter19.md`. A plain count with the HTML comments removed gives 90,456 words in all: 81,255 in the body (the head 2,076; the ten sections 73,968; the end matter 5,211) and 9,187 in the 98 notes. With the comments the count is 91,249 words (the script prints this figure). Body words per part (notes excluded): head 2,076; 19.1 6,345; 19.2 3,849; 19.3 8,803; 19.4 7,913; 19.5 8,966; 19.6 11,141; 19.7 9,704; 19.8 3,797; 19.9 7,468; 19.10 5,982; Notation 3,869; Not found 621; Problems 573; Solutions 148. The chapter has 9 figure blocks (Fig. 19.1 to 19.9) with 12 images, 151 code comments, 98 notes (head notes 190-1 to 190-4 and 94 section notes).

## 1. Order of work

1. `code/ch19/assemble.py` reads the head from `ch19/CH19-FRAME.md` (Part 1) and the sections from `ch19/ep191.md` to `ch19/ep1910.md`. It applies 114 edits; each edit asserts that its old text occurs the stated number of times. The last blocks are: F (the 12 images, 9 figure blocks), H (head: names, two engines of Old Ford, the numbers), I (hand-forward to chapter 20), G (one form for patent No. 2547), and the repairs of notes 194-6 and of 19.1.
2. `chapter19.md` was made by one plain run with `--kept FILE` (the file did not exist at the first run; it was then removed and made again by a plain run after each later change to `assemble.py`; the files in `ch19` other than `chapter19.md` were not changed). `--force` was never used. A plain rerun, with or without `--kept`, prints "identical to the file" and PASS.
3. `xref_check.py`, `symbol_scan.py` and `problems.py` were made from the ch18 versions. `xref_check.py` has extra checks for chapter 19: a working id of a decision in the text, the form "Thomson (J.)", Thomas Wicksteed, Hirn's coefficient, each file of `ch19/img` placed once with a caption, and the hand-on to the paper of Clausius of 1857.
4. The drafts, the frame, `BRIEF.md`, `CH19-PLAN.md`, `img/MANIFEST.md` and the files of other chapters were not changed. `AGENT-REPORTS.md` got a W3 paragraph. Nothing was committed.

## 2. AGENT-REPORTS items (FIX AT ASSEMBLY)

"Changed" means that the assembly changed the text, a note or the head. "Confirmed" means that the section already had the right text (checked by search in `chapter19.md`). "Open" means that the item stays, with the reason.

ep191 and ep192 (4 items)
- Item 1 (frame (19.14), (19.9), (19.10): reading dates and two engines): changed. The head names the two engines of Old Ford (a single-acting engine of Watt in Pambour 1848 pp. 321 to 324, and the Cornish engine of Rankine's table of p. 200). 19.1 section 5 states that the two prints describe two engines and that the prints do not say how many engines the waterworks had in all. The reading dates are 4 February 1850 (p. 147) and 21 April 1851 (p. 195), 441 days apart.
- Item 2 ("Admiral": engines by Randolph, Elder and Company, steamer by Napier): confirmed in 19.9 and 19.10 and in N1 rule 11; the head lists Napier with "the steamer Admiral" and 19.2 says that the print does not join the engine of the patent to the engines of the steamer.
- Item 3 (`ch17/ep177.md` [^177-28] "same Cornish engine"): open, by the rule that other chapters' files are not changed. Chapter 19 states the two engines in 19.1 section 7 and says that it does not change what chapter 17 prints.
- Item 4 (patent No. 2547 as "Thomson (J.)"): changed. Nine places that wrote "J. Thomson" in quotation marks, and the list of persons in the head, now write "Thomson (J.)". The note 192-8 says that chapter 18 writes the print form and lists the identity with James Thomson as not found.
- Doubts of the report (112,004 against 111,996.2; +0.085 against +0.080; 390,430 against 390,422): kept as flags in 19.1 (the first two are in its Consequence; the number 390,43x appears 3 times in the chapter and was not checked again in W3).
- Frame errors of the report: the table of Pambour's p. 198 is a Cornish double-acting engine (19.1 section 4 and the consequence); the notation of p. 182 prints $c/(l'+c)$ (consequence of 19.1); p. 1275 lists three patentees and p. 349 names two (19.2); Napier's year of leaving the firm is not decided (head, 19.2).

ep193 and ep194 (6 items)
- Item 1 (kappa is 2.1 in the p. 165 table; "this conclusion" of p. 166): confirmed (19.3).
- Item 2 (area ALH 2,818 against 2,825.5; total 119,669 against about 119,680): confirmed (19.3, flags).
- Item 3 (Hirn: the coefficient 0.5 reproduces the printed $q_0$ of 2B, 3A and 3B; flags that rest on 0.44 are revised): confirmed in 19.4 and recorded in N3. 19.4 recomputes with 0.5, and the flags 2B and 3B are flags on the written expression that has 0.44.
- Item 4 (Hirn 1A prints $\Pi$ = 5,84004; 0,24554 confirmed; the 1865 definition of $\delta q$ has the opposite sign): confirmed (19.4).
- Item 5 (the footnote of Bulletin p. 139 has no date on the page): confirmed (19.4, "not dated on the page that the claim cites").
- Item 6 (1/0.00262 = 381.7; 201.6/371.6 = 0.5425): confirmed (19.3).
- Rankine's 0.288 against 0.2776: kept as a flag in 19.3 and in the head table of results.

ep195 and ep196 (none; frame errors)
- Frame errors of the report: Pambour's B and b are printed on p. 515 and eq. (29) is on p. 515: confirmed (19.6). The frame's "5 to 7 per cent lower than Pambour's own": the phrase is not in the chapter; 19.6 says that 16000 and 15200 are Clausius's calculation with the volume of Pambour's law and that the two columns cross at about $V=0.84$; the head line of 19.6 was rewritten to say so. The "p. 547 133,33" is a digit error for 134,33: confirmed (19.6). Frame (19.316) hand-forward: changed, moved to the end of 19.6 and limited to 19.7.
- Not read on the image (list of the report): kept in "Not found".

ep197 and ep198 (none; doubts and frame errors)
- "President" of p. 115: confirmed. 19.8 says that the page does not name him and that the reading is by inference.
- D2 (the year in which Napier left the firm): changed. The working id is gone; the text says "not decided".
- Frame errors: the memoir of 19.7 is on the equivalent of heat (confirmed); "reward and indemnity" and "prize" are both stated (confirmed, 19.7); Hirn's claim of 1865 covers the experiment only (confirmed, 19.7); the year of "23rd of December" is read on p. iii (confirmed, 19.8).

ep199 and ep1910 (2 items)
- Item 1 (note 198-6 "decision D20"; "(D20)" and "(D9)" in the text): changed. The working ids are removed in 19.8; `xref_check.py` fails any "D" id.
- Item 2 (note 194-6: type H for the place of 424 and 432, Hirn 1865 p. 56 read on the image): changed. The note and the sentence of 19.4 now say type D and point to 19.10.
- Frame errors: "DU TREMBLEY" is the print's spelling: changed in the head ("du Trembley"); 0.1151 and 0.1150: confirmed in 19.9; art. 287 does not use the approximation: confirmed; $dH=\tau\,d\phi$ is on p. 310, not p. 309: changed (N2 row and 19.9 text: pp. 309 to 310, with $dH=\tau\,d\phi$ on p. 310); the page of the general law, p. 309, is kept as the print gives it; several inputs marked TEST are printed (confirmed in the labels of 19.10).
- Doubts: the Thetis top-end pressure (21.46 against 21.6), the printed $p_2-p_3$, the author of Hirn 1862 pp. 50 and 226 and "144 to 100" read as Centigrade: kept as flags and as items of "Not found" in 19.10.

## 3. Other repairs

- Join 0: 19.1 now begins from p. 385 of chapter 18 and "in der Abhandlung über die Dampfmaschinen" (translation by this book). `xref_check.py` checks joins 0 to 10.
- The hand-forward to chapter 20 was rewritten. The head says that the laws of the gas stand in these prints as stated premises and that chapter 20 reads the paper of Clausius of 1857 on the kind of motion that heat is. 19.10 says that this chapter reads no derivation of the gas laws from a motion of particles. The hand-forward (19.554) lists what chapter 20 receives and what 19.10 did not read (art. 272; Pambour's law of volume for steam).
- The attribution of 16000 and 15200 kgm: the head and the N4 row say that the first pair is computed with the volume from Clausius's own equations and the second with the volume of Pambour's law (29b), both by Clausius; the numbers of Pambour's side are not printed in Pambour's book.
- Quotations in French and German that had no "translation by this book" got one by `label_translations()` in `assemble.py` (a quotation of 25 characters or more with 3 or more distinct foreign function words and no label within 900 characters) and by direct edits. `xref_check.py` finds 145 non-English quotations, each with its translation.
- Notes without a type got a type letter (D, R or H) or "Not a claim about the past".
- Euler's number is the upright $\mathrm{e}$ in all sections.
- Collapsed repetitions: the sentences on the Pambour pages in the later sections are scoped to their own section, with a cross-reference to (19.11) where the book of 1848 is read. "Re-read" and "read again" phrases became "read" or a cross-reference. The one place where the full list of the two Old Ford engines stands is 19.1 section 1.

## 4. Open items for the reviewers

- The Layer 2 proofs were audited for named premises at each step in these places: 19.3 sections 2 and 5, 19.5 sections 3 to 7, 19.6 sections 2 and 4, 19.9 sections 3 to 5, and 19.10 section 1 (spot reads of the opening of each proof). The audit is not a line-by-line audit of all 10 sections. Each proof carries a computed check in the code file named in its comment, and `problems.py` recomputes 80 values.
- Hirn's coefficient (0.5 or 0.44): the cause of the print's use of 0.44 in the expressions of 2B, 3A and 3B is not decided.
- The identity of "Thomson (J.)" is type H.
- The images of 19.2, 19.7 and 19.8 have manifest caveats (dates uncertain, p. 138 faint, Google-scan usage note) that stand in the captions.
- The numbers out of order (59) are listed in N5 and agree with `xref_check.py`.
- `ch17/ep177.md` still has "same Cornish engine" in a note ([^177-28]): the working file of another chapter.
