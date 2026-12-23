# Chapter 15: repair after reviews A and B (2026-12-13)

Reviewed state: `ch15/chapter15.md` of commit 03d0bf2 (863 lines). Review A (P4, PASS, 0 blocking, N1 to N10) and review B (FAIL, 6 blocking, B1 to B6, N1 to N13) were applied together. Every edit was found by its text, not by its line number. Each old text was checked to occur the expected number of times (121 replacements, all counts as expected) before any replacement was written. No edit adds or removes a line, so the line numbers of the reviews still point at the same paragraphs. Nothing is committed. `code/ch15/assemble.py` was never run. Line endings (LF) are kept.

**Scope limit.** Written: `ch15/chapter15.md`, `ch15/chapter15.html` (rebuilt by `build_html.py`), `ch15/FIGURES.md` (the caption source of 9 captions, so a rerun of `add_figures.py` does not bring the old words back), `ch15/img/MANIFEST.md` (one new row), `ch15/FIXES.md`. The drafts `ep151.md` to `ep158.md` and `code/ch15/assemble.py` were not changed and hold the pre-repair text, as in chapter 14. If the chapter is built again from the drafts, the repairs below are lost; the main session must carry them into the drafts and `assemble.py` first.

## Blocking defects (review B): 6 of 6 fixed

| Id | Defect | Change |
|---|---|---|
| B1 | "fixed numbers of the chapter" and "are added" (4 sentences) | Lines 119, 227, 361, 456 now read "state the results of this section" and "are the claims of the print, the proofs and the further results". I did not use the review's "the proofs and the further results" alone: review B doubt D6 asked to check the content of each block, and each of the four blocks also holds claims of the print and comparisons (for example (15.9), (15.130), (15.196)). `grep -c "fixed numbers"` gives 0. The one "are added" left (line 575) is "the equations for all points are added" in a proof, a plain sense. |
| B2 | Working words in 8 captions ("the list", "this stage", "decision of 2026-12-12") | Lines 11, 96, 125, 216, 343, 545 (2 places), 554, 1044 changed as the review gives them. The same 9 changes are made in `ch15/FIGURES.md` (the caption lines of Figs. 1 to 22 that hold them). The "list of images" and "this stage" in the notes at the head of `FIGURES.md` (lines 6, 7, 10 to 13, 17 to 19, 23) are working notes, not caption text, and stay. `chapter15.html` has 0 of the phrases. The one "The list" left in `chapter15.md` (line 162, "The list in (ii)") is the list of causes of an argument, a plain sense. |
| B3 | "chapter 17 (line 1889)" in the text and in note 156-4 | Both now say "chapter 17" with no line number (line 650; note 156-4 at line 1383). |
| B4 | "(decision D2)" twice | Deleted at lines 755 and 832. |
| B5 | "an earlier note of the record" (line 1010) | The sentence is now "The year on the page is 1866, and the book writes 1866." Review B N11 also asks to delete the correction note at line 3; done (see below). Line 1207 (the conflict list of the end matter) is kept: it states a discrepancy with its source. |
| B6 | A citation or a printed dispute called a tie, 3 places | 202: one tie with the editor Liebig; "To the editor Poggendorff he wrote three times in 1841 and no document shows an answer, so the book finds no tie with him" (agrees with line 101 and the ledger class "no tie found"). 755: "a dispute in print in two directions ... This is not a personal tie." 856: the paper of Joule and Thomson "is named in these two footnotes, and this is a citation"; the ties of Oxford and Chamonix are in chapter 17. `grep "tie of the kind"` gives 0. |

## Non-blocking items: applied

Review B:
- N1 translations. The review says these blocks have the translation without the tag. They have no translation at all (lines 775 to 822 and 844 to 856 give French and German without English). I wrote the English for every quotation of lines 335, 337, 442, 775 to 804, 810, 818 to 832 (also the three table cells 828 to 830) and 844 to 856, with "translation by this book" at the first translation of each paragraph. I also did lines 779, 785, 787, 804, 810 and 832, which the review did not list but which stand in the same section. The English is mine; no reviewer has checked it.
- N2: line 110 and note 151-1 now add Mayer's own "im Maiheft" (Weyrauch p. 134, IMG, type D); the printer's line "3. Heft" stands as the competing reading, and the sentence "not decided" is kept.
- N3: line 802 now begins the quotation "[...] et je ferai observer qu'avant ...". I did not open the page image of p. 134; I follow the review.
- N4: line 1144 limit (1) and the caption of the Fig. at line 1150 (and `FIGURES.md`) give the 1878 definition (60° to 61°, weighed in air) for 1878 and the 1850 definition (weighed in vacuo, between 55° and 60°) for 1850.
- N5: "obligations" is "results" (line 348); the notation text "block of 60 numbers" is "60 numbers" and "its block" is "its section" (line 1223); the column header "Block" is "Equation numbers" (line 1227).
- N6: line 1224 says that the identifiers of ties and documents in the notes are the book's own reference numbers. I wrote it without a literal identifier, because `xref_check.py` fails on an identifier in the body.
- N7 (and A-N5): line 1114, "63 years, 3 months and 23 days old, 23 126 days".
- N8: `img/MANIFEST.md` has the row for `helmholtz-photo-1848.jpg` (licence "Public domain", Commons fields read in the stage of figures, source Koenigsberger 1906, the caveat of the caption). The text of "Not finished" line 61 of the manifest is left as it is (it is a working note).
- N9: the caption of the Rade photograph says that Rade died in 1931 and that the tag rests on the date of the print (before 1877). I read the Commons fields now: artist "Emil Rade (1832 - 1931)", date "before 1877", licence "Public domain".
- N10: line 450 now gives the three accounts of Joule's marriage (Reynolds p. 110, June 1847; modern catalogues, 18 August 1847; Thomson in 1882, a week or two after Oxford) and says the record does not decide. The Joule life after 1850 and the Helmholtz posts stay as the review says: the brief limits each life to what the argument needs.
- N11: line 3, "(Tyndall's letter, 1866 and not 1865)" is "(Tyndall's letter)".
- N12: line 1034, "no letter between the members is read".
- N13: the caption of the Helmholtz title page says "The page shows no printed text beyond that of the print of 1847". I looked at the image: only the print and one handwritten word.
- Also found by grep, not in the reviews: line 1385 said "in the record of Step 5", a working name; it is now "read on the image".

Review A:
- N1 (line 304): "Joule's 838, as 459.76 in that unit, is 25.96 per cent above it".
- N2 (line 571, (15.242)): "Q_a and R_ab belong to the first state, and q_a and r_ab to the second".
- N3 (line 810): the counter-model U = aT - b/V keeps the first law only; with the second law pV = nRT forces (dU/dV)_T = 0, so the model is not a possible gas. Line 1250 (the symbol table) is unchanged.
- N4 (line 846): the letter of 11 November 1851 is 264 days before 1 August 1852; the delirium of October 1851 is 275 to 305 days before (checked by hand: 31 October to 1 August 1852 is 275 days, 1 October is 305).
- N5: see B-N7.
- N6 (line 1219): "the recomputed number is 8.5 per cent above the print, and the print is 7.8 per cent below it".
- N7 (line 622): 464.8 in place of 464.7 (795 x 0.584602 = 464.76).
- N8 (line 670): Layer 2 says that the fit of gap (a) has an intercept, and the intercept makes 0.04637 and not 0.04536 the coefficient.
- N9 (line 472): "The print's 820 is 820.56 cut at the unit and not rounded, which would give 821."
- N10 (line 327): "The paper names two persons in two lines of the print ... These are names in a text and not documented ties of this book. No tie with Mayer is found."

## Non-blocking items: not applied

- Translations outside the lines named above (other quotations of sections 15.1 to 15.6 and 15.8, and of the notes) were not audited for a missing English. Only the lines of review B N1 and the quotations of section 15.7 beside them were done. A reviewer should check the rest.
- B-N10 (Joule after 1850, Helmholtz after 1847): only the marriage of Joule is added; the other life events stay out, by the limit of the brief.
- B-N3 as an image check, B-D2 (Schadow licence, HTTP 429 in review B), B-D3, B-D4: not read again here.
- A: the page images were not read in review A. No change follows.

## Scripts

All run with `python -X utf8 -I` from ROOT.

PASS: `units.py` (190 checks), `ch15_modern_values.py`, `ep151_numbers.py` (65), `ep152_numbers.py` (116), `ep153_numbers.py` (80), `ep154_numbers.py` (98), `ep155_numbers.py` (78), `ep156_numbers.py` (112), `ep157_numbers.py` (80), `ep158_numbers.py` (127), `xref_check.py` (26 numbers out of order, information), `symbol_scan.py` (0 undeclared), `problems.py` (53 checks), `figures.py` (317 assertions). The first run of `xref_check.py` failed on the identifiers that I had put in the body (N6); after the rewording it passes. No script changed: no sentence that a script tests changed. Then in order: `add_links.py` (0 new links), `add_figures.py` (0 inserted, 22 figures, 9 drawn, 30 of 30 photographs and scans), `break_wide.py` (0 broken), `build_html.py` (`ch15/chapter15.html`, 484 786 bytes, 1567 math items), `render_check.py` with `RENDER_PORT=8815` and a server started by this agent: PASS, 0 wide blocks, 0 MathML errors, 0 bad images, 39 images, 22 figures. The server PID was 38964; it was stopped by that PID and no process of it remained.

## Doubts

- The English of the new translations is my own and was not checked by a second reader.
- N3 (the "et" of Joule's sentence) rests on review B, which read the page image; I did not open p. 134.
- N10: the dates of the marriage come from `LIVES.md` row JL10 (Reynolds p. 110, the catalogues, Thomson 1882); I did not open Reynolds again.
- B1: the new second sentence differs from the review's text (see the table).
- The join with chapter 16 stays provisional.
