# Chapter 37, repair pass 1 (head, sections 37.1 to 37.4)

Line numbers are those of the section file after the change. "fix-3" = passed to the pass that owns that text.

## Review A1 (proof and numbers)

- A1 (blocking): done. ep373.md:145, off-center proof. The center is b, not c (c is the viscosity factor). The derivative form, the two ball integrals, 8 pi/15, the flux at three centers with mixed components, and the heat of an off-center sphere are asserted in ep373_sugar.py. The order of the steps is stated. 37.9 part 5 and (37.496)-(37.497) agree.
- A2 (blocking): done. ep373.md:217. 0,98 with the comma, as 37.9 prints it.
- A3 (blocking): done. ep374.md:64. Volume element of the radial shift, (1+s/r)^2, asserted.
- A4 (blocking): done. ep374.md:96; ep373.md:275; also BRIEF.md:51 and CH37-PLAN.md:150, 379.
- A5 (blocking): done. ep374.md:139. Coefficient -F''' <D^4>/24 asserted.
- A6 (blocking): fix-3 (Solution 37.1).
- B1: done. ep374.md:33 (premise i) and :143 (part 6).
- B2: done. ep372.md:159.
- B3: done. ep373.md:205 and the sentence on the heat.
- B4: done. ep371.md:135.
- B5: fix-3.
- B6: done in ep373_sugar.py (2.11 and 3.34, rounding asserted); text of Problem and Solution 37.3: fix-3. ep373.md keeps 2.12: that sentence computes from the printed X and Y (2.1212), not from the data of the problem.
- B7: done. CH37-FRAME.md:25.
- B8: done. CH37-FRAME.md:15.
- B9: done. ep374.md:257, with "a constant A" added.
- B10: done. ep372.md:185.
- B11: fix-3 (symbol table; new letters of the off-center proof sent too).
- B12: done, with the main session's wording. CH37-FRAME.md:15.
- B13: done. ep374.md:96.
- B14: done. ep373.md:267. Factors asserted.

## Review B1 (history and sources)

- B1 (blocking): done, reworded. ep371.md:237, note 371-10. Checked on Phil. Mag. pp. 783-785 (Zenodo record). "aD from the theory does not fit" not used: the page compares B^(1/3) D and finds that the fall agrees with the theory at the lower limit.
- B2 (blocking): done (see A1 item A4).
- B3 (blocking): done. ep374.md:257.
- N1: done. CH37-FRAME.md:9.
- N2: done, with the main session's wording. CH37-FRAME.md:15.
- N3: done. CH37-FRAME.md:19; ep373.md:41.
- N4: done. ep373.md:94.
- N5: done. ep373.md:292. Bern printing p. 20 checked on the page image.
- N6: done. ep374.md:17. Both clauses checked in the scan text of p. 371.
- N7: done. CH37-FRAME.md:9.
- N8: done. ep371.md:239. Checked on the Dictionary of Biography page.
- N9: done. ep373.md:265.
- N10, N11: fix-3.
- N12: done. ep371.md:237, new note 371-15 (line 265). Cover date checked on the image. No conclusion on priority.
- N13: done. ep374.md:159.

## Reviews B2 and B3

- B2 N6 (Lemberg): done for the head, CH37-FRAME.md:17; 37.5 told to fix-2 (no gloss needed there). ep374.md names Lemberg after the head, so no second gloss.
- B3 item 15: done (see B1 N2).

## Checks

ep371_pressure.py, ep372_steps.py, ep373_sugar.py, ep374_general.py, tag_check.py: PASS. Head and 37.1 to 37.4 built to a scratch page at 390 px: 82 displays, no MathJax error, widest display 305 px. chapter37.md and chapter37.html not touched.
