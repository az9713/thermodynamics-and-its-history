# Chapter 4: repair after reviews A and B (2026-12-12)

Reviewed state: commit 12a91e3 (`ch04/chapter04.md`, 1613 lines). "Review line" = the line the review names in that file.
Nothing is committed. `code/ch04/assemble.py` was run without `--force` only (it printed "exists and was not changed ... PASS").
Body lines did not move. One note (43-16) and its blank line were deleted, so the note lines from the old line 1423 on are 2 lines higher.

**Warning.** Every text fix is in `ch04/chapter04.md` only. The episode drafts (`ch04/ep4*.md`) keep the old text, for example the 29.800 of `ep42.md`, the 1.91 of `ep46.md` and the working names of the notes. A later `assemble.py --force` would remove all fixes of this file.

## Blocking defects: 6 of 6 fixed

| Id | Review line | What changed | Verified against |
|---|---|---|---|
| A-B1 | 219 | The sentence now reads "The formula gives $E = 29.700$ at 212 °F, so that the elasticity is $e = E + \tfrac1{10} = 29.800$ inches". The sentence of the symbols adds "the elasticity is $e = E + \tfrac1{10}$ and all comparisons below are made on $e$". Script `ep42_numbers.py` §F: new check `south(212) - 0.1 = 29.700` (52 checks, was 51); the old check says "e = 29.800". | Reviewer's text used as written. 264^5.14 / 94250e6 = 29.7004 (review A). Lines 1123 and 1148 (E = e - 1/10) needed no change. |
| A-B2 | 570 | "1.91" is now "1.89" in both places of the line. Script `ep46_numbers.py`: `tot_d = bw + bd + bQ` (it was `bw + bd + btm`); check 1.8862; the ratio check is 7.44. The message says that $t_m$ (0.05) is not in the sum. | 0.7044 + 1.1513 + 0.0306 = 1.8863; 14.04 / 1.886 = 7.44, which prints as 7.4. The first fix of the reviewer, not the option with four terms. |
| B-B1 | notes 1351 to 1613, body 11, 108, 396, 409, 949, 955, 957, 999 to 1001, 1111, 1206 | Every EVIDENCE.md, REPORT 9.n, LIVES.md, CH04-PLAN, CH04-FRAME, "the frame", "the plan", "step 5/6", "at W2", "this stage", "in this session", "via Exa", "search tool", "search result", "steam agent", "the report" (as a working file) and the word "ledger" was replaced by the source that the note already cites, by "an earlier reading", or deleted (146 edits in notes). Ids of the form `4:L-V4-12` and `4:T4-3` stay, as in chapter 3 (`3:L-M3-1`). Body: "Brief:" to "Persons named briefly:"; "four marks" to "four things" (line 108) and the sentence of line 1111 rewritten; ", and the earlier task file said 1791" deleted; "as read by a search tool" to "as read in a web copy (a secondary source; label SEC)"; "search result only" to "OCR text only; page image not seen"; the sentence "A date of 25 August 1819 in an earlier summary has no source" deleted at 957 and reworded at 1206. The source of the departure of 1755 and of the inventory of 1759, which the note gave as LIVES.md, is now Muirhead 1858 pp. 34 and 44 (from the life sheet's own source column). | New check in `xref_check.py` (131 notes, 0 working names, 0 notes without a type letter); body check of the same script, 0 hits. |
| B-B2 | 110 | "Robison wrote of a steam wheel-carriage suggested in 1759 (p. 60)" replaced by "Muirhead writes, on Watt's own statement, that Robison in 1759 suggested the application of steam 'to the moving of wheel-carriages' (Muirhead 1858, p. 60; page image seen; type R: ...)". Note 41-3 gets the footnote of p. 60 with the editor's argument on the date (type H), which is also non-blocking N9 of review B. | Reviewer's text used as written; the reviewer opened the page image of p. 60. I did not open it again. |
| B-B3 | notes 40-2 ... 411-18 | The 38 notes now carry "Type D", "Type R", "Type H" or "Not a claim about the past". Letters were given from the record: the ledger rows named in the note (4:L-V4-12, 4:L-X4-11/12/13, 4:L-S4-8, 4:T4-2), the life sheet (p. 34 type R, p. 44 type D), and EVIDENCE Part 9 (R6, F2 for the Appendix, 4.1 for Robison's table). Method notes (41-8, 42-8, 43-11, 44-13, 40-5, 411-8, 49-16) say "Not a claim about the past". Where one note holds sources of two kinds it says both ("type D for the letter, type R for the account"). | `xref_check.py` now fails on a note with no type letter; it prints PASS. Differences from the reviewer's table are in the next section. |
| B-B4 | 1120, 1257 | Rule 1 of N1 now says: a letter of N2 has the meaning of N2 in every section where N6 gives it no other meaning; N6 gives another meaning to $N$ and $c$ in §4.4, $\varphi$ in §4.5 and $c$, $f$, $x$ in §4.11; there the row of N6 governs; a letter of N6 has its meaning only in its section. N6 now says "It changes a letter of N2 only in the cases that rule 1 of N1 names", says that the plain $m$ has no meaning in N2, and the row of §4.4 adds "(not the strokes a minute of N2)" to $N$. | I did not use the reviewer's wording "a letter of N2 has one meaning in the whole chapter": N6 gives N2's $c$, $x$, $\varphi$ (and, in §4.4, $N$ and, in §4.11, $f$) another meaning, so that wording would repeat the contradiction. I listed the exceptions. `symbol_scan.py` PASS. |

### Where I did not follow the reviewer's table for B-B3

- 411-12 (the Appendix "BY MR WATT"): the reviewer gave D. The record (EVIDENCE R6, F2) says the text has no date, no signature and is in the third person. A letter D would claim a document of a date. I wrote "Type R: an undated text, printed in 1822 ..., no document dates it".
- 411-4 (Brewster to Watt, 5 Dec. 1813): D for the letter, H for the date of the first print (LEDGER L-S4-8 is type H), label SEC kept.
- 42-6 (Robison's own table and digester series): D, with "written before 1801, read in the print of 1822; the first print was not found" (EVIDENCE 4.1 and the note of 46-3). The reviewer's table put 42-6 under R.
- 46-3, 46-4: 46-3 had "Types: D for the letters; R for the notes", now "Type D ...; type R ...". 46-4 holds a statement that nothing was found: "Type H for the statement that no document was found; type D for the letter of 17 Aug. 1773" (the same rule as note 47-9).
- 41-4: ledger T4-2 says "Type D (1796) about 1765". The note now gives D for the date of the narrative and R for what it tells of 1765, as note 43-9 does for Black.

## Non-blocking applied

- Review A: N1 (one sentence in 4.6: the Btu of the WebBook against 970.4 of chapter 3, from 2256.4 kJ/kg and 4.1855 kJ/(kg K); ratios differ by at most 0.001), N2 (398.9 at 747; the message of `ep44_numbers.py` B12 says 1.7445), N3 ("for an increasing line, and low by the same amount for a decreasing one"), N4 ("two minutes less than the printed 21 hours 48 minutes"), N5 ("21.64 from the rounded rises and 21.65 from the unrounded ones"), N6 ("the mean of the local slopes over the 36 rows"), N7 ("12 entries ... 11 distinct dates"), N9 (the N4 row now reads 1.25, 1.0, 2.0).
- Review B: N2 (NIST spelled out at its first use, line 68; "(described in §4.3)" at the first "condenser" of 4.1), N3 (lines 9 and 10 give the age in New Style: Watt 83 years 6 months 20 days, Boulton 80 years 11 months 3 days; the "Dates" row of the head says that an age to the day of a person born before 14 September 1752 is computed from the printed birth date and is 11 days less in New Style; recomputed with `datetime`), N4 (line 1111: the letter of 20 Oct. 1768 is IMG; note 41-2 names Smiles p. 196 for the letter of 17 Aug. 1773), N5 (the sentence of line 304 and note 43-16 deleted; 131 notes remain), N6 (item 7 of "Not found" names Robison's invitation of 1773, Muirhead 1858 p. 262, OCR, not read on the image), N9 (with B-B2), N10 ("A tie of record of these years").

## Non-blocking not applied

- A-N8 (a problem on Southern's formula, or on 4.2, 4.3 or 4.6): a new text with a solution and a check in `problems.py`; I did not write one (same as ch03 A-N10).
- A-N10 (LEDGER T-W5 says "15 Feb."): `LEDGER.md` is a shared file that this stage does not write. The note 46-2 says that the row carries "15 Feb." and that the book uses 13 Feb.
- A-N11 (a script that greps the chapter for the numbers that the scripts assert): a new tool. The new note check in `xref_check.py` is not that script. B1 and B2 of review A are still cases where a PASS cannot see a text that differs from a script in the meaning of a symbol or in the set of terms.
- B-N1 (W `d` about 0.5): the reviewer calls it a limit of the record; no change.
- B-N3, ages at 1768, 1769 and 1775 (lines 246, 316): covered by the sentence in the "Dates" row, not marked at each place.
- B-N4, the print for each quotation of the letter of 17 Aug. 1773: only note 41-2 names it.
- B-N7 (the "Ties." and "Not found:" paragraphs of the Consequence blocks): a rewrite of four paragraphs; not done.
- B-N8 (the sentence of Watt on Boulton's death at lines 399 and 698): not shortened.
- The claim in review A (N1) that chapter 3 uses the IT Btu: I checked chapter 3 line 1636 (2256.4 kJ/kg; 4.1855 kJ/(kg K); 970.4) and wrote those numbers, not the name of the convention.

## Checks (`python -X utf8`, from ROOT)

PASS: `ep41_numbers.py` (48), `ep42_numbers.py` (52), `ep43_numbers.py` (47), `ep44_numbers.py` (79), `ep45_numbers.py` (68), `ep46_numbers.py` (115), `ep47_numbers.py` (41), `ep48_numbers.py` (44), `ep49_numbers.py` (64), `ep410_numbers.py` (80), `ep411_numbers.py` (94), `ep47_sympy.py`, `ep48_sympy.py`, `ep410_sympy.py` (16), `ep411_sympy.py` (30), `units.py` (208), `problems.py`, `symbol_scan.py`, `xref_check.py` (new: 131 notes, working names and type letters), the 10 scripts of `code/ch04/step6-checks/`. `figures.py` prints "figures.py PASS; asserts 143" and wrote no changed SVG.

## HTML

Order run: `add_links.py` (0 new; 28 item links; 131 notes), `add_figures.py` (0 new; 14 figures: 9 drawn, 15 photographs and scans), `break_wide.py` (0 broken), `build_html.py` (`ch04/chapter04.html`, 495,909 bytes, 1209 math items), `render_check.py` (its own server on port 8804, started and stopped by the script; 0 overflow, 0 MathJax errors, 0 bad images, 0 wide blocks; 24 images, 14 figures): all PASS.
