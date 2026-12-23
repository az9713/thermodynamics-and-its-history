# Chapter 25, repair pass for sections 25.5 to 25.8

Sources were checked against page images. "A2", "B3", "B2" are the review files.

## REVIEW-A2

- B1 (Winkler 1887 tests two more predictions): applied with change. ep258 parts 6 and 7, table row "GeEt4 boiling point", note 258-44, script, drawing found-predicted (15 rows; two "open" lines removed, one "density, not measured" line added), caption, END-MATTER "Not found", CH25-FRAME Germanium results row.
- B2 (line 263, miss of 8.2): applied. ep255 part 8.
- B3 (rounding bound): applied. ep255 part 8.
- N0 (hindsight sentence): applied. ep255 part 10.
- N1 (parenthesized repeats): applied. ep255 part 8; captions in add_figures.py and FIGURES.md.
- N2 (standard error 0.02): applied. ep257 and ep257_scandium.py (computed from the two values).
- N3 (limit 180, difficulty with 160): applied. ep257; script checks the 11 percent.
- N4 (losses): applied. ep256.
- N5 (cuts): applied. ep255: Taylor bound and family g_c, size-of-error table, second forms of the proportions; script assertions removed; tags 25.249-25.252 renumbered to 25.247-25.250; END-MATTER symbols and the trailing comment updated.
- N6 (divisor 28.88, difference 0.061): applied. ep257 and script.
- N7 (run I, 5.67 against 5.68): applied. ep257 and script.
- N8 (symbol row): applied. END-MATTER 25.7.

## REVIEW-B3

- 1 (tests that were in print before November): applied. ep256.
- 2 (formula columns; HNa²SO⁴ misprint): applied. ep257, note 257-10.
- 3 (Lecoq on the merit of the theory): applied. ep256.
- 4 (first precipitate holds gallium): applied. ep256, note 256-10 (p. 1102).
- 5 ("at least by several of its properties"): applied. ep256.
- 6 (Cleve letter, full sentence): applied. ep257.
- 7 (Quesneville and the name): applied. ep258, note 258-45.
- 8 (commentary puts numbers on the doubt): applied. ep258.
- 9 (Brauner, June 1889): applied. ep258, note 258-33.
- 10 ("The paper adds"): applied. ep258.
- 11 (death dates): applied. END-MATTER "Not found" 25.8.

## REVIEW-B2, items on 25.5 and ep257.md

- 1 (rule of four neighbors is for properties): applied. ep255 part 6 heading and text, note 255-20; parts 8 and 10 and the summary table row; ep256 part 8; ep258 part 6; CH25-FRAME results row; drawing title, captions; Problem 25.5.
- 2 (one example, no count of errors): applied. ep255.
- 3 (proportions; p. 96 proportion): applied. ep255.
- 4 (second typical row, p. 92): applied. ep255.
- 5 (EbCl³ and yttrium): applied. ep255.
- 6 (further Eb properties): applied. ep255.
- 7 (further Es properties; "dark gray metal"): applied with change. ep255; more of pp. 95-96 kept than the proposed text.
- 8 (arsenic and tin footnote, p. 98): applied. ep255, note 255-30.
- 9 (dashes in Table II): applied. ep255 table and sentence; ep255_prediction.py skips bare dashes.
- 10 (page numbers in notes 255-5 and 255-29): applied.
- Outside note on ep257: applied (same place as B3 item 2).
- Items 11-17 concern section 25.4 and are not part of this pass.
