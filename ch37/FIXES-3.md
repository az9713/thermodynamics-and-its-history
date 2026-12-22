# Fixes 3 (37.8 to 37.10, end matter)

| item | status | line |
|---|---|---|
| A2-A4 | done; 'shares' checked in parts 6, 8 and Consequence | ep3710.md:126 |
| A2-B6 / B3-10 | done, one sentence; part 6 of 37.10 also names the ground for the factor 2 | ep378.md:258 |
| A2-B7a | done; assertion (planes of a flat cylinder) in ep379_factor.py | ep379.md:183 |
| A2-B7b | done | END-MATTER.md:140 |
| A2-B5 solution | done (the section part is in FIXES-2) | END-MATTER.md:218 |
| B3-1 | done; p. 1383 opened; 1.16 and 1.05 asserted | ep379.md:207 |
| B3-2 | done (forename as in Skvarla's article) | ep379.md:7 |
| B3-3 | done; p. 376 opened | ep3710.md:73 |
| B3-4 | done; pp. 382, 384 opened; the paper's clause 'not appreciably affected' quoted; eight values, mean 4.926 asserted; 'possible errors' written as 'largest error of observation' | ep3710.md:73 |
| B3-5 | done; pp. 392-396 opened; note 3710-22 | ep3710.md:92 |
| B3-6 | done; p. 377 opened; 'by kinetic theory' not attributed to Cunningham (the footnote does not say it); note 3710-21 | ep3710.md:56 |
| B3-7 | done; written as 'about 6 percent' (asserted); footnote and decimal points read on the page image of p. 965 | ep378.md:266 |
| B3-8 | done | ep378.md:262 |
| B3-9 | done; p. 160 opened | ep378.md:150 |
| B3-11 | done; p. vi opened | ep3710.md:166 |
| B3-12 | done; p. 1168 opened | ep3710.md:146 |
| B3-13 | done in 37.8, 37.9 and 37.10 (note 3710-17 now cites 37.7) | ep378.md:268 |
| B3-14 | done | ep3710.md:172 |
| B3-16 | done for the four listed and for Solution 37.6; the built test page of the end matter and 37.8 to 37.10 has no formula wider than its box at 390 px | END-MATTER.md:198 |
| B3-18 / B2-N9 (37.28) | done | code/ch37/add_figures.py:27 |
| B3-19 | done | code/ch37/add_figures.py:31 |
| B3-20 | done | code/ch37/add_figures.py:41 |
| B3-21 | done | code/ch37/add_figures.py:170 |
| A1-A6 | done | END-MATTER.md:188 |
| A1-B5 | done; assertion in solutions.py | END-MATTER.md:196 |
| A1-B6 | done in solutions.py (unrounded X, Y) and Solution 37.3 (prints Y = 2.0757e16, so the printed numbers give 2.11 and 3.34; asserted); ep373_sugar.py already changed by fix-1 | END-MATTER.md:204 |
| A1-B11 | done | END-MATTER.md:20 |
| B1-N10 | done; page image checked | img/MANIFEST.md:40 |
| B1-N11 | done | img/MANIFEST.md:15 |
| B2-N9 (37.31, 37.33) | done in the manifest | img/MANIFEST.md:59 |
| FIXES-2 note | done: the 4,7 against 6,7 µm removed from 'Not found' (37.7 now explains it) | - |
| A1-B11 new letters | done: off-center proof row in 37.3; theta, epsilon_i in the Problems row | - |
| B2 N8 caption links | checked: add_figures.py holds no page links; links come from the manifest | - |
| B3-15 | not mine: ch37-fix-1 (head) | - |
| B3-17 | not done: the main session decided; scrolling tables have one style in all chapters | - |

For the main session:
- Two different quantities both round to 4.926: the simple mean of all 33 drops (37.10 part 4) and the two-drop fit with a raised e1 (Solution 37.10(b)). They are not one value; neither was changed.
- tag_check.py, ep378_alpha.py, ep379_factor.py, ep3710_drops.py, solutions.py and figures.py end in PASS. figures.py changed only clip-path ids in sphere-streamlines.svg; that file was restored.
- chapter37.md and chapter37.html were not touched: rebuild them.
