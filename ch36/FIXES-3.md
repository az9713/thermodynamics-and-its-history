# Chapter 36, repair pass 3: sections 36.7 to 36.9 and end matter

Line numbers are those of the named file. chapter36.md and chapter36.html are not changed: the rebuild must run assemble.py, add_figures.py (captions changed) and build_html.py.

## Review A2

- A2 (example of part 9): done. The example shows what can be kept, not what fails. ep368.md:247.
- A4 (same fault as B3 B2): done, one text. ep369.md:121. 36.8 part 8 (ep368.md:229) and the Consequence of 36.9 already agree; no change there.
- N4: done. Row "U, E" in the table of 36.5. END-MATTER.md:76.
- N7 (with B3 N10): done. Text names both constants; assertion for today's constants in ep367_lorentz.py. ep367.md:145; caption FIGURES.md:15.
- N8: done. ep368.md:185.
- N9: done. Premise (v); the added condition is marked as this book's; assertion in ep368_energy.py. ep368.md:36.
- N10: done. END-MATTER.md:113.
- N11: done. Premise (i). ep369.md:32.
- N13: not in my files. The link is right in ep365.md; the rebuild of chapter36.md carries it over.
- A1, A3, N1-N3, N5, N6, N12: sections 36.5 and 36.6 (ch36-fix-2).

## Review B3

- B1: done, checked against pp. 186-187. ep368.md:9.
- B2: done, with A2 A4. ep369.md:121. The wording says "has the form that ... alone gives", not "is what ... would give": the values of u are Planck's.
- B3: done, order checked on the page images of pp. 817 and 818. ep369.md:7, 13.
- N1: done, checked against Kox pp. 157-158. ep367.md:149, 210.
- N2: done, pages 158, 159, 160 checked. ep367.md:181, 214, 215.
- N3: done. Program checked in vol. 1 of the Atti (pp. 24 and 31); the Rome printing of 1908 rests on Kox's list of works and the note says so. ep367.md:5, 196.
- N4: done for 36.7 (ep367.md:185); 36.6 done by ch36-fix-2.
- N5: done, checked on the page image of p. 191. ep368.md:265.
- N6: done, checked on p. 826. ep369.md:172.
- N7: done, checked on p. 824. ep369.md:184.
- N8: done. ep369.md:188.
- N9: done by ch36-fix-1 (CH36-FRAME.md:15).
- N10: done, see A2 N7. The caption ends on words, not on a formula.
- N11: done. MANIFEST.md:70.
- N12: done. END-MATTER.md:40, 53; also "micrometers" in the exercise comment of ep368.md.
- N13: done; the plate stays unplaced, the manifest says why. MANIFEST.md:54.
- N14: done. Address of the ETH page; it gives 7 May and 15 October 1909. ep369.md:193.
- Image rights, Jeans: done. Credit line and address recorded; "check before print" removed. MANIFEST.md:34, FIGURES.md:30.
- Page remarks without a number (lines that begin with a comma in symbol tables, length of the first table, blank area in Fig. 36.40): not done; no change asked.

## Captions, tables, problems (A1, B1, B2)

- A1 B3: done. Caption of Fig. 36.8 (FIGURES.md:10); also the legend inside eight-octants.svg, which had the same words. The sentence in ep362.md:118 was done by ch36-fix-1.
- A1 N12: done. END-MATTER.md:12, 14, 58.
- A1 N13: done, with B3 N12.
- B1 N12: done. MANIFEST.md:26.
- B2 N1: done. MANIFEST.md:46.
- Problems and solutions 36.7 to 36.9: no item in the reviews.

## Decisions of the main session

- Lorentz's calculation for metals: done. One sentence in 36.7 that agrees with ep362.md:193, note 367-22 (Atti p. 161). ep367.md:60.
- Fig. 36.37, lone period at 390 px: caption reworded so that it ends on words (FIGURES.md:16). Not yet viewed in the page: needs the rebuild.
- FIGURES.md: count corrected to 34 of 35 source images placed.

## Items from the other two repair agents

- ch36-fix-1: row of 36.3 now names M(sigma'); the two works that 36.2 and 36.3 cite as not opened are added to "Not found"; caption of Fig. 36.9 checked against the image (the space below the letter is blank); note 367-2 and note 362-13 both give the Atti as Rome, 1909.
- ch36-fix-2: items (1) to (3) were done already. Decimal points in the two "Not found" numbers and in Problem 36.1; no decimal comma left in captions or figure text. Problem 36.5 has no list of premises (it names (36.251)), so none is added.

## Checks

ep367, ep368, ep369, solutions.py, figures.py, tag_check.py (104 tags): PASS. Only eight-octants.svg changed; viewed at 390 px. The "Not found" list of END-MATTER.md now names the Rome printing of 1908.
