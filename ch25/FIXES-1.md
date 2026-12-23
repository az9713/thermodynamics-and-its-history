# Chapter 25, repair pass 1: head and sections 25.1 to 25.4

A1, B1 and B2 name the review file. "Checked" means against the page image or the section's script.

## REVIEW-A1

- A1 A1: applied with change. ep252, subsection 5: zinc and yttrium change number; 48 to 54 and 52 to 58; "By number" measures the numbering of 1866. Checked: both print images, Y 64 and Zn 65 on p. 7 of the 1884 reprint; new asserts in ep252_orders.py. The sentence on the weights now says "the order of the weights except where Newlands changed it".
- A1 A2: applied. ep252, after (25.66).
- A1 B1: applied. ep252, table of subsection 10.
- A1 B2: applied. ep252, "The conclusion is limited".
- A1 B3: applied. ep254, subsection 3.
- A1 B4: applied. ep253, P1.
- A1 B5.1: declined. Odling's three difference tables are the printed evidence, the script checks each row, and the book has no word limit per chapter.
- A1 B5.2: applied with change. ep252, check on the table of 1865.
- A1 B5.3: declined. Subsection 10 is the one side-by-side view, and A1 B1 repairs its table.
- A1 B6: applied with change. Head: §24.8 added to the list; §38.1 in a sentence below it, because the list heading says "earlier chapters".
- A1 B7: applied. END-MATTER, Solution 25.3.
- A1 B8: applied. add_figures.py and FIGURES.md, caption of the histogram.
- A1 B9: applied. Head, status table.
- A1 B10: applied (same edit as B1 N1). ep251.
- A1 B11: applied. ep252, subsection 3.

## REVIEW-B1

- B1 B1: applied. ep253, part 9: the date is read as 1 March 1869, labeled as this book's reading. Open: whether the "1 March" of the list of 1899 rests on the same New Style date.
- B1 B2: applied. img/MANIFEST.md, caption of the sheet (the figure engine makes the alt text from this cell; chapter25.md follows at the next figure run). Checked on the sheet image.
- B1 B3: applied. ep253, part 1. Checked: Chronicle p. 21.
- B1 N1: applied. ep251. Checked: CR 54, p. 969.
- B1 N2: applied. ep252, notes 252-3 and 252-11.
- B1 N3: applied with change. ep252, subsection 9: the condition "when the small deviations are disregarded" is kept. Checked: Meyer p. 139.
- B1 N4: applied. ep252, subsection 9.
- B1 N5: applied. ep252, subsection 8. Checked: Odling p. 648.
- B1 N6: applied. ep252, subsection 8.
- B1 N7: applied. ep253, part 2 and note 253-7. Checked: Chronicle p. 50.
- B1 N8: applied. ep253, part 5.
- B1 N9: applied. ep253, part 6. Checked: p. 68.
- B1 N10: applied. ep253, table of conclusions. Checked: p. 77.
- B1 N11: applied. Note 253-29.
- B1 N12: applied. ep253, part 3. Checked: K68 p. 72.

## REVIEW-B2, section 25.4

- B2 11: applied. ep254, part 8. Checked: Berichte 13, p. 1800.
- B2 12: applied with change. ep254, last paragraph of part 8 ("In the pages read he claims no drawn curve"). Checked: p. 1801.
- B2 13: applied with change. ep254, part 8: four points added, and Mendeleev's answer on the even and odd rows. Checked: pp. 259, 263, 265, 1798.
- B2 14: applied. ep254, part 8. Checked: pp. 1801-1802.
- B2 15: applied. img/MANIFEST.md, two captions.
- B2 16: applied. ep254, part 8.
- B2 17: applied (same paragraph as B2 12).

## Open

- REVIEW-A2 and REVIEW-B3: a search found no item on the chapter head.
- The yttrium weight that Newlands used in 1866 was not found.
- The date of the list of 1899 (see B1 B1).
- chapter25.md keeps the old captions of the sheet, two Meyer images and the histogram until the next figure run.
- The birthplace Southwark rests on the reviewer's reading of the two biography entries.

## Checks

tag_check, ep251 to ep254 scripts, solutions.py, assemble.py --preview and chapter_checks.py: PASS. No drawing changed, so figures.py was not run. chapter25.md and chapter25.html were not written.
