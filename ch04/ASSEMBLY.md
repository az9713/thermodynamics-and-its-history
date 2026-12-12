# Assembly of chapter 4 (stage W3)

Output: `ch04/chapter04.md` (about 76,000 words with notes and code comments; 11 sections; 132 notes).
Scripts: `code/ch04/assemble.py`, `xref_check.py`, `symbol_scan.py`, `problems.py`. Each prints PASS.
The drafts `ch04/ep41.md` to `ch04/ep411.md`, the frame, the plan and chapters 1 to 3 were read only. No file of another chapter was written.

## How the chapter is built

1. `assemble.py` reads the 11 drafts (`ep41.md` holds the chapter head), applies 89 edits (each asserts its match count), moves four head sections to the end matter, and writes the chapter.
2. Order: head (years, places, persons, question, results from outside, results proved, units), sections 4.1 to 4.11, end matter, all note definitions.
3. The end matter sits between the two `HAND-WRITTEN END MATTER` markers. The first build seeded it from the head sections and stubs. It was then written by hand (N5, N6, Not found, Problems, Solutions) and N2 was patched once. `assemble.py` keeps it from the file. Without `--force` the script changes nothing and compares. If `chapter04.md` is deleted, N5 to Solutions are lost.
4. Every `\tag` and every note id of the drafts is in the chapter (asserted by `assemble.py`).

## Resolutions of the items "FIX AT ASSEMBLY" and of the cross-episode conflicts

| # | Item | Where | Resolution |
|---|---|---|---|
| 1 | The first sentence of §4.5 says "steam saved" for Smeaton's 16 1/2 to 9 1/2 bushels | §4.5, first paragraph; the frame join row | Rewritten. 16 1/2 to 9 1/2 is Smeaton's calculation of 14 Feb. 1775 for the Chacewater design, in bushels of coal an hour, against two older engines. It is a saving of coal in a design, not of steam, and not by Watt's condenser (§4.4 says so and was left unchanged). §4.5 then says that a saving of steam is its own subject. The frame join row is wrong and the chapter does not use it. |
| 2 | §4.5 says there is no Watt document on expansive working before 19 Nov. 1781, and Muirhead 1858 p. 190 (steam admitted until "one-fourth of the distance between it and the next valve is filled with steam") contradicts it | §4.5 Situation, Work, ties; note 45-1 | Three changes. "No dated document of Watt on it before 19 Nov. 1781." The undated letter of the run of 1769 (p. 190; page image seen; date not printed on pp. 189 and 190; Muirhead writes 1767 "but he here most clearly sets it forth") is stated in the text. The letter of 19 Nov. 1781 is "the first dated document read". "Not found" now has "a printed date for the letter of Muirhead 1858, p. 190". Note 45-1 points to note 43-13. |
| 3 | The head says that no tie of Giddy was found and that Muirhead and Smiles do not name him; EVIDENCE has him in Muirhead 1854 vol. 2, letters of 1811 | head, persons; note 40-3 | Rewritten to the fact: Muirhead 1858 and Smiles do not name him; the case texts of Muirhead 1854 vol. 3 do not name him; vol. 2 names him only in letters of 1811 and one more letter, which are not case documents. The record does not say what those letters hold. A web summary says that he testified in 1796; the list of witnesses of 16 Dec. 1796 (Muirhead 1858 p. 413, OCR) ends "and others". The claim is unconfirmed and not used (added to note 40-3). |
| 4 | Notes [^40-2] named `[^30-2]` and `[^30-3]`, which are not defined in chapter 4 | note 40-2 | Changed to the text "note 30-2" and "note 30-3" (chapter 3 notes). No dead marker is left (xref_check: 132 definitions, 132 markers used, none missing). |
| 5 | §4.3 says that §4.2 "ended in 1773"; §4.2 ends in 1774 | §4.3, first sentence | §4.2 ended in 1774; its documents of the time are the discharge of 17 May 1773 and the letter to Small of 17 Aug. 1773. |
| 6 | §4.4 was written from the frame join row | §4.4, first sentence | §4.3 ended in 1770, after the offer of Roebuck of 28 Nov. 1769 of one third of the patent to Small and Boulton, and the replies of Small. |
| 7 | §4.7 first sentence | §4.7 | §4.6 ends with the experiments of 1781 and 1783 (the last in a vacuum) and with Black's letter of 13 Feb. 1783, a Thursday. The frame join row (letter 289 of 1 July 1787 to Boulton) is wrong: letter 289 is to Watt's son, and §4.7 already says so. |
| 8 | The date "made in 1797 and 1798" (p. 174) is used in §4.10 for the pressure of steam; §4.2 says that p. 174 dates the ball-and-tube experiments and does not date the four high points | §4.10 | Rewritten: the postscript dates the low-pressure experiments; §4.2 gives the context. "16 to 17 years older ... for the pressure" now reads "for the low-pressure experiments". |
| 9 | §4.10 says "150.7 cubic inches" and a bore "about 9*16 inches" that is not resolved; §4.8 read the page image: "about 3.16 inches", rod 0.86 inch, 130.7 cubic inches | §4.10 | §4.10 now takes the values of the page images (3.16 in; 130.7 cubic inches; 1.7 for the dead space) and says that an OCR text reads 150.7 and "9*16", which are misreadings. Frame 4.1 item 12 (bore 3.26 inches from 150.7) is not used. |
| 10 | §4.4 prints the ratio 16.5/(227/24) as 1.745; the quotient is 1.74449 | §4.4 | Changed to 1.744. The saved code `ep44_numbers.py` test B12 passes with a tolerance of 0.0001 about 1.7445 and its message says 1.745: for the owner of that file. |
| 11 | Head rows: Southern's densities "1.03, 1.00, 1.01 of NIST" use the water at the heat of the steam, and Southern weighed cold water | N4 (uncertainty row) | The row now gives both comparisons: 1.032, 1.004, 1.012 of NIST's $v_g/v_f$ and 0.981, 0.935, 0.931 like for like (62.5 lb per cubic foot [assumption]); §4.8 uses the second at (4.242) and (4.245). |
| 12 | Head hand table: "three engines of 40, 20 and 10 horses" as "Robison's text with Watt's alteration"; §4.11 reads the page image: both paragraphs of p. 145 are italic | N3 (hand table) | Changed to Watt (italic: the whole of both paragraphs). The same table is in §4.11; N3 keeps the summary. |
| 13 | Joins written from the frame by writers who could not see the neighbour | all | All 11 joins were read. Result in the join table below. |

## Joins

| Join | Result |
|---|---|
| chapter 3 (§3.10) to the head and §4.1 | "Chapter 3 ended with two numbers" became "Chapter 3 gave ... (§3.8). In its last section it wrote ..." because chapter 3 does not end with the two numbers. The pointer to chapter 2 now names the last paragraphs of §2.10 and not a line number. |
| §4.1 to §4.2 | Fine. |
| §4.2 to §4.3 | Fixed (item 5). |
| §4.3 to §4.4 | Reworded (item 6). |
| §4.4 to §4.5 | Fixed (item 1). |
| §4.5 to §4.6 | Fine. |
| §4.6 to §4.7 | Reworded (item 7). Two dates only. |
| §4.7 to §4.8, §4.8 to §4.9 | Fine. Two dates only. |
| §4.9 to §4.10, §4.10 to §4.11 | Fine. |
| §4.11 to chapter 5 | Fine. Chapter 5 starts in 1766 with the weighing of airs; §4.11 says that the link is the book's design. |

## Internal citations removed from the body

The body cites no plan, frame, report, ledger, tie id, script, step or agent. The scan found about 110 hits in the drafts. Each is changed in one of these ways.

1. Tie ids `(4:T4-n)` and ledger ids `(4:L-X4-n)` are removed from the body (the notes keep ids and file names).
2. "Episode 4.k" is now "§4.k". `[units.py §n]` is now `<!-- code: code/ch04/units.py §n -->`. Two backticked script names in §4.11 are now code comments.
3. "The plan", "the frame", "the report" and "the step 5 note" are replaced by "an earlier reading", "an earlier note", "the record" or the fact itself (in §4.1, §4.2, §4.4, §4.5, §4.6, §4.9, §4.10, §4.11 and the head).
4. The head sentences on the symbols $Q$ and $m(c)$ now say what the letter is not used for, without naming the plan.
5. The rule "Design 3.6 rule 6" of the head now states the four items of a measured finding.
6. Line numbers of chapters 2 and 3 are removed (head, note 40-5).
7. Two claims that rested on the plan are changed. In §4.1 the absence claim that no document before 1814 relates to latent heat ("the plan of this chapter records no document before 1814 that relates to latent heat") is dropped; "Not found" item 11 states the limit of the search instead. In §4.2 the statement "5 to 10 per cent below NIST at 60 to 130 °F" for Table I is now marked as an earlier reading that is not used (the page and the nine rows give the numbers).
8. Parenthetical citations of sections written as equation numbers, such as "(4.7)", "(4.8)" and "(4.11)", are now "§4.7", "§4.8" and "§4.11" where they name a section. Values that look like numbers, such as the ratio "(1.737)", are now written with the word "ratio".
9. A word "report" in "39 Geo. III, in the report" is now "in the law report". The word "frame" in two quoted sentences about the indicator is the part of an instrument and stays (xref_check skips these two).

## Duplicates removed

1. Ten bold labels `**(4.k)**` that occurred twice are plain text at their second place.
2. The quotation of De Luc in the head (U2) is now a pointer to §4.2, where the words stand.
3. One chaldron of 36 bushels is now also in Smeaton's own text (Reports vol. 2 pp. 77 to 78) in the head units, as the report of §4.3 and §4.4 requires.
4. The table of the three hands is in §4.11 and, as a summary, in N3.
5. The duplicates of quotations over 40 characters that remain are short and in different roles: "terminated with the exclusive privilege in the year 1800" (§4.5, §4.9), "by the accounts kept at the Cornish mines" (§4.4, §4.7), "In the contrivance of this experiment I was assisted by Dr Black" (§4.8, §4.9, §4.11), "making its Bulk 14000 lesse" (head, §4.8).

## Notation

1. N1 and N2 are the head's rules and table. N3 holds the values that conflict and the table "Which hand wrote each number". N4 holds the uncertainty methods.
2. N6 declares, for each section, every letter that N2 does not declare, and the cases where a section uses an N2 letter in another meaning ($c$ and $x$ in §4.11, $c$ in §4.4, $\varphi$ in §4.5, $f$ in §4.11). `symbol_scan.py` reports 0 undeclared uses.
3. Chapter 3 symbols in use: $L$ (without the subscript $s$, N1 rule 3), $Q$ (heat, §4.1 and §4.3). The plan's $Q$ for the weight of cold water and $m(c)$ for the mean pressure are not used.

## Checks run

| Script | Result |
|---|---|
| `assemble.py` | PASS: 132 note definitions; 89 edits; every tag and note of the drafts is in the chapter; the file equals the assembly in memory |
| `xref_check.py` | PASS: 165 anchored numbers; 315 citations of a number, all anchored; the cited numbers of chapters 1, 2 and 3 (1, 8 and 16 citations) exist there; 132 notes used once or more; no internal citation in the body. 110 numbers stand out of order (listed in N5) |
| `symbol_scan.py` | PASS: 0 undeclared uses (213 before N6) |
| `problems.py` | PASS: 10 problems; each number of the Solutions is asserted with exact fractions or SymPy |

## Open items and doubts

1. No page image was opened in this stage. Every resolution rests on the episode texts, the reports of the episode writers and the record. Items 2, 3 and 9 depend on readings of page images by those writers (p. 190 and the p. 145 italic of Muirhead and Robison; the pages 161 and 162 of Southern's letter).
2. `ep44_numbers.py` test B12 (item 10) and the frame rows of items 1, 7 and 12 of the table above are for the owners of those files. They were not changed.
3. LEDGER.md and LIVES.md were not edited. The date of the ledger tie T-W5 ("15 Feb.") is a misreading; the page image gives 13 Feb. 1783.
4. The end matter is hand-written and was not checked by a second reader. "Not found" has 21 items taken from the reports of the episode writers, the frame and the text.
5. The 10 problems are new. Their data are the chapter's values or stated cases. A reviewer should read them at the end of the chapter.
6. The head's list of years, places and persons was not re-derived from the sections.
