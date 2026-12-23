# Chapter 24: repair after reviews A and B (2026-12-19)

Reviewed state: `ch24/chapter24.md` of commit 39d72c8 (the working file differed from it only by the edits of the Catechism lines already made before this repair: (24.12), note 241-7, "Not found" item 1). Review A (`REVIEW-A.md`: PASS after 3 blocking fixes, A-B1 to A-B3; 8 non-blocking, A-N1 to A-N8) and review B (`REVIEW-B.md`: REVISE, 6 blocking, B-B1 to B-B6; 15 non-blocking, B-N1 to B-N15). No second review follows the repair (PIPELINE.md, stage R).

**Scope limit.** Written: `ch24/chapter24.md`, `ch24/chapter24.html` (rebuilt by `build_html.py`), `ch24/FIXES.md`, `code/ch24/ep245_collision.py` (new section s3b), `code/ch24/ep242_shell.py` (one assertion), `code/ch24/xref_check.py` (one working phrase: "mark 1a" form), `code/ch24/add_links.py` (one item id added to the list). Not written: `ch23/chapter23.md` (the proposal for it is at the end of this file), the drafts `ep24?.md`, the frame, the REVIEW files, `ch24/img/MANIFEST.md`. Two pages of a second copy of the *Theory of Heat* were opened on the image to check a reviewer's claim (item `theoryheat00maxwgoog`, leaves 326 and 327; scratch copy outside the project): see B-B3.

## Blocking defects: 9 of 9 fixed

| Id | Defect | Change | Check |
|---|---|---|---|
| A-B1 | (24.254): coefficient 1/2 for 1/4 | The sentence of the reason now gives the two closures in turn (exchange of the two molecules: half sum with q_a+q_b; reverse event: second half with q_a+q_b-q_a'-q_b'), the factor 1/4 for every q, and 0 for a kept q. The reviewer's text is used, with the last sentence made exact ("random integer q that are not kept") | `ep245_collision.py` new section s3b: for 5 random integer q (not kept), 49 velocities, 5320 events, exact fractions: sum q df/dt = (1/4) sum W (q_a+q_b-q_a'-q_b')(F'-F), and it is not equal to the sum divided by 2. Print p. 306 eq. (24) has the 1/4 (reviewer A and B, page image; this repair did not open it again). PASS |
| A-B2 | Maxwell's "shortness" read as a reading of Boltzmann's printed sentence | Line of (24.428) and the Consequence of 24.8: the reviewer's text. The two phrases are set side by side, no source says that Maxwell read the sentence of 1868 or which sentence the letter means; the letter is evidence of what Maxwell says to Tait. The Consequence says "uses the word Kürze ... the two phrases are set side by side and not joined" | grep: "matches the second half", "reading of that printed", "reads the sentence of the letter" absent from md and html |
| A-B3 | Mean (25) proved only for chi = 0 | (24.134): the two-step proof of the reviewer. Step 1: positions fixed, so chi and K are fixed; the weight of the velocities on the shell is the product of sqrt(x_i) dx_i; symmetric in the lambda shares, which add to K; each share has the mean K/lambda for every chi. Step 2: average over the positions with the weight K^(3 lambda/2-1) | Reasoning checked by hand (Dirichlet(3/2,...,3/2) is symmetric); `ep243_p3.py` §3 PASS (the program checks the mean a/lambda for lambda = 2, 3, 5, 10, as before) |
| B-B1 | Word order of the quote p. 283 | (24.257): "dass man fast sagen möchte, es verstehe sich von selbst" with the translation of this book (the quote needs one: `xref_check.py` asked for it) | Page image of P4 p. 283 (canvas 292): both reviewers read the order; line (24.246) has the same words. The image `c292.jpg` was not opened again in this repair |
| B-B2 | Catechism: caption of Fig. 24.1 and N1 rule 9 | Caption: "section 24.1 reads these lines on this page. The rest of the Catechism stands on p. 215, which this book did not read on an image." Rule 9: "Knott 1911 pp. 213 to 214 and 114 to 115 (p. 215, where the Catechism goes on, was not read on an image)". Note 248-1: Knott p. 115 and pp. 213 to 215 are listed as "not opened for this section", with "p. 213 and p. 214 were read in 24.1; p. 215 was not read on an image". No quotation of p. 215 exists in the chapter | grep for "215": lines 79, 133, 1124, 1249, 1319, 1453 now agree |
| B-B3 | Edition of the scanned *Theory of Heat* | Text of 24.1: "the text of 1871 as reprinted in 1970 (the edition of the scanned copy is not confirmed)". The same wording in the head of (24.4), the table of 24.1 and the heading "2. The *Theory of Heat*" (was "The print of 1871"), notes 241-3, 241-6, 242-1 and rule 9; caption of Fig. 24.2 "text of 1871 as the scan of a reprint of 1970 gives it". Note 241-3 rewritten (see "Where a reviewer was wrong") | `xref_check.py` PASS |
| B-B4 | "first print" without the qualifier | Head (line 3), the list of exclusions (line 26), heading of (24.7) and caption of Fig. 24.4: "the earliest print of the word that this chapter read"; line 26 adds "and the catalogue names Thomson as its author" | grep "first print": the remaining hits are the first of two prints of Boltzmann (P2, P3), the "first print of H was not found" statements and the rule itself |
| B-B5 | Heading of 24.4 "who saw it first" | md heading, list of sections (line 20): "24.4 Tuesday 16 May 1871: Boltzmann and Clausius, a claim of priority". The html id is built from the heading by `build_html.py`: it is now `244-tuesday-16-may-1871-boltzmann-and-clausius-a-claim-of-priority` | `xref_check.py` does not test an anchor of a heading; grep of md and html: 0 hits of "who saw it first" and of the old id; 0 `href` to the old id |
| B-B6 | "mark 1a" | (24.136) note N3: "read on the page image". `xref_check.py` now fails on a working phrase of the form "mark 1a" | grep of md and html: 0 hits; `xref_check.py` PASS |

## Non-blocking items

Applied (review A): N1 (the count of the print gives 0.44370; `ep242_shell.py` now asserts it: 2 x 400 / (600 x 601) x 200 = 0.443705); N2 (the "5" of dt_6 is plainly printed, "or a mark of the scan" removed here and in "Not found" item 3 of 24.3; the 16/9 test is announced as a test for dt_5); N3 (same change as B-B2); N5 (the marker `[^245-7]` joined to the end of the sentence before the display); N6 (the minor of (24.315)(b): 0·0-0·1+1·(0-1) = -1); N8 (no action: the weekdays are on record).
Applied (review B): N1 ((24.425): "names section II of the paper of 1872 for a theorem that was proved without definite integrals; section II is the section of the device of sums (24.7). Which theorem the word "Satz" means was not read."); N3 (caption of Fig. 24.2); N5 (caption of Fig. 24.23: "the page has no byline, and the author is given by (23.308)"); N6 ("professor of mathematics" in the places); N7 (the label P1 to P4 is explained in the "Supporting" line of the head); N8 (the clause "and no reader after 1872" removed from (24.369)); N4, N15 (no action needed, as the reviewer says).

Not applied, with the reason:
- A-N4 (the last sentence of chapter 23): ch23 is not edited in this repair; the proposed sentence is below.
- A-N7 (the "2 B" of the print against M B of the book at (24.85)): the reviewer says the text is correct and labelled; the note would be a choice of the user.
- B-N2 (rename `theory-of-heat-1871-p308-being.jpg`): a rename changes the html, the figure block and the manifest; the caption now carries the caveat. A later pass can rename.
- B-N9, B-N10, B-N11 (death date of Schafgans; banner of the Academy on six scans; makers of the engraving of Maxwell): the reviewer says no action; the caveats stand in the captions.
- B-N12 (the hand-over to chapter 25 in 24.8 may be deleted): a choice of length, not a defect.
- B-N13 (no action). B-N14 (state that 24.83 is not used): wrong, see below.

## Where a reviewer was wrong

- **B-B3, "this review found none" (a second copy of the *Theory of Heat*).** A second copy exists: the item `theoryheat00maxwgoog`, the same item as in chapter 23 (`ch23/img/MANIFEST.md` row of the title page: "THIRD EDITION. London: Longmans, Green, and Co. 1872"). This repair opened its leaves 326 and 327 on the image: leaf 326 is printed p. 308 (the rule is page + 18; leaf 324 is printed p. 306), complete at the right margin, with the heading "LIMITATION OF THE SECOND LAW OF THERMODYNAMICS" and "a being whose faculties are so sharpened that he can follow every molecule in its course"; leaf 327 is printed p. 309 with the running head "Statistical Knowledge of Bodies." and the words "one who can perceive and handle the individual molecules". So the claim of note 241-3 that a second copy of 1872 was read is correct, and the reviewer's suggested text (which would delete it) was not used as written. Note 241-3 now says: the page of Fig. 24.2 is in the scan `theoryheat02maxwgoog` (edition not confirmed; "the text of 1871 as reprinted in 1970"); the second copy has the title page of 1872; the contents list gives p. 307 (the copy in which it was read is not recorded). The sentence of the reviewer about the edition of the scanned copy is kept in every place.
- **B-N14 (24.83 has no anchor, "not used").** (24.83) is used: `\tag{24.83}` at the line of the Jacobian (24.82 to 24.85, `chapter24.md` line 221). Nothing was added.
- **A-N4 (the sentence of ch23 and the section of chapter 24).** The reviewer writes "in its seventh section". The sentence of 22 and 25 September 1873 is read in section 24.8 (the eighth section; 24.7 is the device of discrete energies). The proposal below uses "eighth".
- **A-B1, A-B2, A-B3, B-B1, B-B2, B-B4, B-B5, B-B6** were right as to the defect. The text of A-B1 ("the factor is 1/2 from each of the two closures") was kept; the reviewer's text for the sentence of A-B1 about "a q that is not kept" was made exact with "random integer q".

## Defects not fixed

None of the 9 blocking defects. Gaps already named in "Not found" stay open. Pages of Knott (p. 215), Nature 8 p. 437, and the 47 pages of the paper of 1872 are not opened in this repair either.

## Checks after the repair (as the scripts printed them)

- `ep245_collision.py`: s1, s2, s3, s3b ("for random integer q (not kept): sum q df/dt = (1/4) sum W (q_a+q_b-q_a'-q_b')(F'-F) exactly (5 trials); the factor 1/2 fails"), s4; PASS.
- `ep241_being.py`, `ep243_p3.py`, `ep242_shell.py` (with the new assertion), `ep246_fourforms.py`, `units.py`: PASS. `ep243_p2.py` was not rerun (the repair changes no number of that section).
- `xref_check.py`: 83 notes; figures: 21 placed of 21; joins 0 and 8; numbers out of order (30); PASS. `symbol_scan.py`: 0 undeclared uses, PASS. `problems.py`: 82 checks, PASS.
- `add_links.py`: 2 links added (12 targets; the new item `theoryheat00maxwgoog`), PASS. `w4_figures.py`: 0 blocks inserted; 23 in all, PASS. `break_wide.py`: 0 equations wrapped; 50 already wrapped, PASS. `build_html.py`: wrote `ch24/chapter24.html` (2821 math items), PASS.
- `render_check.py` (with `python -m http.server 8824`, PID 8636, started and stopped by this repair): col 832, overflow [], merror 0, badimg [], wideblocks 0, nimg 24: PASS.

## Proposed sentence for chapter 23 (for the main session; not applied)

`ch23/chapter23.md`, line 664, last sentence. Now: "Chapter 24 begins at the sentence of Maxwell that claims the priority for a theorem and names Boltzmann." Chapter 24 starts 2112 days before that sentence (Wednesday 11 December 1867; the sentence of Monday 22 September 1873) and reaches it in its eighth section. Proposed:

"Chapter 24 comes to the sentence of Maxwell that claims the priority for a theorem and names Boltzmann in its eighth section, and it starts 2112 days before that sentence."

Chapter 24 line 15 already says the same in its own words, so the join holds with either sentence. Chapter 22 lists 1873 for neither chapter 24 nor itself (see `ch23/FIXES.md`, N12): chapter 24 now has 1873 in its years.

## Open items after the repair

The gaps of the section "Not found" stay open and are visible in the chapter. No second review.
