# Chapter 23: repair after reviews A and B (2026-12-19)

Reviewed state: `ch23/chapter23.md` of commit 9caac65. Review A (`REVIEW-A.md`, sonnet helper: PASS after 6 blocking fixes, A-B1 to A-B6; 11 non-blocking, A-N1 to A-N11) and review B (`REVIEW-B.md`, sonnet helper: REVISE, 9 blocking, B-B1 to B-B9; 14 non-blocking, B-N1 to B-N14). No second review follows the repair (PIPELINE.md, stage R).

**Scope limit.** Written: `ch23/chapter23.md`, `ch23/chapter23.html` (rebuilt), `ch23/img/MANIFEST.md` (one row for the turned copy; the row of Fig. 23.12 now says four experiments), `code/ch23/w4_figures.py` (three alt texts and captions), `code/ch23/ep231_vienna.py`, `units.py`, `ep232_stoney.py`, `ep233_thomson.py`, `ep236_bradford.py` (asserted values and one comment). Two pages opened on the image or the machine text to check a reviewer's claim before the change: Nature 1 p. 552 (leaf 1 of `paper-doi-10_1038_001551a0`: the 1,130 is on the image, so the label IMG of 23.124 to 23.127 stands) and Nature 8 p. 439 (machine text of `paper-doi-10_1038_008437a0`: "It has been standing here since Friday" stands between the page heads 439 and 440).

## Blocking defects: 15 of 15 fixed

| Id | Defect | Change | Check |
|---|---|---|---|
| A-B1 | (23.16): the product 8 x 0.000866 x 0.000140 is 9.699e-7 mm, not 9.696e-7 | 9.699, with "rounded to three digits, 0.000000970" | `ep231_vienna.py`, `units.py` (assertion now 9.699e-7, tolerance 1e-4) PASS |
| A-B2 | (23.185): L^2/pi^2 = 0.096318 | corrected | `ep234_tube.py` PASS |
| A-B3 | (23.70): s/d = 0.0612; 1/eps = 1/7610 (twice) | corrected in (23.70) and in the summary of 23.2 | `ep232_stoney.py` (7610 within 0.2 per cent) PASS |
| A-B4 | (23.71): 1/60 is 0.33 (0.325) of the modern ratio | corrected | `ep232_stoney.py` PASS |
| A-B5 | Consequence of 23.8: a spacing of Stoney listed with diameters | The two prints that give a diameter (Loschmidt 9.69, Maxwell 5.8 to 9.3, factors 1.6 and 1.7); Stoney prints a spacing, whose inputs imply 0.77 tenth-metres (23.70); Thomson's lower bound 0.2 tenth-metres | grep; 0.2 = (1/5000) x 10^-5 cm / 10^-10 m |
| A-B6 | (23.301): "standing here since Friday" cited its own number | Quoted in full with page and label: "It has been standing here since Friday" (*Nature* 8, p. 439; OCR) | machine text read; item 6 of "Not found" names the page image as not opened |
| B-B1 | "eine Trillion" is not on the page of the abstract | (23.22) and (23.366): "aufsteigen" "zur Trillion" with a translation by this book | grep |
| B-B2 | Note 231-1 quoted the end of 22.490 inexactly | The full sentence of 22.490 that names chapter 23 | `xref_check.py` PASS (JOINS) |
| B-B3 | Dates and post of Stefan without a source | Note 230-2: dates from Boltzmann p. 92 footnote 1 (IMG, type R); the post from Wretschko 23.192; the year of the appointment as director stated as open (October 1866 by a secondary source, 1863 by another); the places list points to the note | grep |
| B-B4 | "not a teacher" (Stoney) unsupported | "a man whose title line gives 'M.A., F.R.S.' and names no post" | grep |
| B-B5 | Note 238-3: two dates without a source | Chapter 16 (16.311) and chapter 22 (note 220-2) | grep in ch16 and ch22 |
| B-B6 | (23.307): last digit of the carbonic oxide collisions doubtful | Three damaged digits named; 9489 marked "last digit doubtful"; 9483 and the formula range 9491 to 9496 stated | text only |
| B-B7 | Places list: Springholm; Arcade Court | "Glenlair, Dalbeattie" (the print of the letter); "the university" with the place within it not read | grep |
| B-B8 | Two source labels in N2 and N6 | N2: Maxwell, *Theory of Heat*, 3rd ed. 1872, eq. (2), p. 294; N6: the letter e of the last formula of Loschmidt (*Sitzungsber.* 62, p. 478; 23.190) | `symbol_scan.py` PASS |
| B-B9 | Table of 23.7: Thomson's bound on p. 552 | p. 553 | grep |

## Non-blocking items

Applied (review A): N1 (0.4373), N2 (1.262 in two places), N3 (0.972 and 1.006; `ep233_thomson.py` assertion changed to match), N4 (double period), N5 (the sentence "The decision not to print it ..." and the word "Decision:" removed; alt text "the initials W. T."), N7 (row for mu in N6: reduced mass in (23.243c), viscosity elsewhere), N8 (the age of 74 years and 115 days is the 75th year of life, so "im 74. Lebensjahre" counts completed years, and the book does not decide how Boltzmann counts; "the same birth day").
Not applied (review A): N6 (a) (the sum of 1/n^2 over odd n is already derived at (23.184): the even terms are one fourth of the sum pi^2/6); N6 (b), (c), (d) (the reviewer says none changes a number; the completeness of the cosine series, the vanishing of the cross terms and the model of the tube stay as stated assumptions of the sources). N9 (the label IMG for p. 552: the page was opened on the image today and the numbers 990 and 1,130 are on it). N10, N11 (the reviewer says no change).
Applied (review B): N1 (pages 234 and 92 in note 238-1), N2 (p. 102, machine text only), N3 (the print's spelling "Luftmolecüles"), N4 (five rows give a number, the paper gives none), N5 ("People."), N7 (the doubled bracket deleted), N8 (1.155 times), N9 (alt text of Fig. 23.4), N10 (row for the turned file in `img/MANIFEST.md`), N11 (nine gaps added to "Not found", items 1, 4, 5, 6 and 8; two more for p. 439 and the last page of the reprint), N13 (no path in note 232-2), N14 (four experiments, nine analyses, in the caption of Fig. 23.12 and in the manifest); N6 in part (the capital letter in note 231-7).
Not applied (review B): N6 ("prints PASS" and "a program that is kept with the book": the convention of chapters 22 and 23; a reader of the printed book cannot run the program, and the sentence says it is kept with the book). N12 (chapter 22 lists 1873 for neither chapter 24 nor itself): not a broken join, because the hand-over names the date and the sentence; **chapter 24 must add 1873 to its years** (the sentence of 22 September 1873, 23.308; HANDOFF.md says so).

## Checks after the repair (as the scripts printed them)

- `ep231_vienna.py` to `ep238_boltzmann.py` and `units.py`: PASS (nine lines).
- `xref_check.py`: numbers out of order (3): 23.246, 23.303, 23.304; figures: 25 placed of 25; PASS.
- `symbol_scan.py`: PASS. `problems.py`: 52 checks, PASS.
- `add_links.py`: 0 links added (13 targets). `w4_figures.py`: 0 blocks inserted (22 in all). `break_wide.py`: 1 already wrapped. `build_html.py`: PASS (1351 math items).
- `render_check.py`: col 832, overflow [], merror 0, badimg [], wideblocks 0, nimg 25: PASS.

## Open items after the repair

The gaps of the section "Not found" stay open and are visible in the chapter. No second review.
