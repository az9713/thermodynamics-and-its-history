# Assembly of chapter 9 (stage W3)

Output: `ch09/chapter09.md` (about 60,000 words with end matter, notes and comments; 53 `\tag` equations, 103 anchored numbers, 130 notes).
Built by `code/ch09/assemble.py` from `ep91.md` to `ep99.md` and `ep910.md` (`ep91.md` holds the chapter head). Every edit is one (old, new) pair with an asserted match count (38 edit calls). The end matter between the START/END markers is hand-written and is kept on each run. Never run `assemble.py --force`. The drafts, `CH09-FRAME.md`, `BRIEF.md`, `AGENT-REPORTS.md` and the other chapters were not changed.
Build order: the first build wrote the file with a stub end matter; N1 to N4 came from the head of `ep91.md`. N5 (rewritten), N6, Not found, Problems and Solutions were written once with a one-time Python patch. `assemble.py` now reports "identical to the file". Do not delete `chapter09.md`: the end matter exists only there. (To test the whole chain, the file was deleted and rebuilt twice by this stage from the one-time patch; the final file is the second rebuild.)

## Scripts (all print PASS, run from the book root with `python -X utf8`)

| Script | Checks |
|---|---|
| `code/ch09/assemble.py` | all edits match; every `\tag` and every note id of the drafts is kept; no note id twice; the file is identical to the assembly |
| `code/ch09/xref_check.py` | 103 anchors (53 with a `\tag`); 227 citations; 130 notes defined and used; no working name in the body (quoted text and blockquotes are skipped: 235 lines hold quoted text) or in the notes; every note has "Type D", "Type R", "Type H" or "Not a claim about the past"; a line with an odd number of straight quotes fails; the 20 numbers out of order must equal the list of N5. Tested on 14 planted copies: "episode", "step 3 of the plan", "frame" after a quotation, an odd quote, "ep94_numbers.py" in the body; a note without a type letter, a note with `code/ch09/units.py` and a note with "episode"; a cited number that does not exist; an unused note; a changed N5 list each fail. "the agent of the change is heat" in quotation marks, a blockquote line and "the agent" in a quotation inside a note pass |
| `code/ch09/symbol_scan.py` | every math letter is declared in N2 or in an N6 row; 0 undeclared. `\mathcal X` is the letter `calX`. Tested on three planted copies: a plain A in §9.7, a new `\mathcal Z`, and `\mathcal A_i` in §9.3 each fail |
| `code/ch09/problems.py` | 88 checks: every number of the Solutions is recomputed and found in the text; the N4 bounds that this stage changed (zero of heat, jump of the air) are recomputed by corner enumeration and found in N4. Tested on two planted copies: 68.6 for 68.5 in the Solutions, and the old zero bound in N4 each fail |
| `units.py`, `ep91_numbers.py`, `ep92_numbers.py`, `ep93_numbers.py`, `ep94_numbers.py`, `ep95_mixing.py`, `ep96_absorption.py`, `ep97_numbers.py`, `ep98_numbers.py`, `ep99_numbers.py` (128 checks), `ep910_numbers.py` | all PASS again after the assembly (`ep95_numbers.py` and `ep96_numbers.py` do not exist; the scripts of §9.5 and §9.6 are the mixing and absorption files) |

The working-name patterns of `xref_check.py` found failing lines in the first raw join of the ten drafts (the words "episode", "re-opened", "the sheet of chapter 6", the working script and file names in notes, "earlier reading"). The assembled chapter has 0.

## Resolutions of the "FIX AT ASSEMBLY" list

1. **Zero of heat and jump bound (FIX).** The bound of the zero of the exact ratio is 1555.4 to 1591.6 (1563 to 1584 if only 1321, 4 and 55 are varied); 1547 lies outside, 8.4 below the lower end. The jump of the air that gives the fall 2.1 is 7.51 s with the bound 6.50 to 8.61 s. They stand in three places each: the head table of results, the N4 table and the N3 bullet (the zero). `problems.py` recomputes both bounds from the half units of all printed inputs (five inputs for the zero, five for the jump).
2. **Nitrous oxide sums of §9.7 and §9.9 (FIX).** The head row now says "12 of 13 equal as drawn, 13 of 13 with nitrous oxide as 2 azote + oxygen" (the result of `ep98_numbers.py` §B). §9.9 has one new sentence about the 13 sums of Thomson that agrees with it. This is the one sentence that this stage added to the body.
3. **Script letters (FIX).** N6 declares $\mathcal A, \mathcal K, \mathcal Q, \mathcal R, \mathcal U$ (and $\mathcal N$ of §9.2) as letters of their own; $\mathcal P$ is the letter of N2. §9.8 reuses the letters of §9.7.
4. **Ledger cite for p. 215 (checked, no edit).** `9:L-T9-8` is in §9.9; `L-E9-9` elsewhere is the right id for the other claim (checked in `LEDGER.md`).
5. **Join comment of `ep91.md` (FIX).** Step 0 of `assemble.py` drops the leading comment of each draft. The draft is not edited.
6. **Other edits.** "episode" is "section" (45 places, with "an episode" as "a section" and "episodes 9.k"); the code names in notes (`code/ch09/X.py`) became "the code of the chapter", "computed by the code of the chapter" or "Computed by the code of the chapter", each with an HTML code comment that holds the file and the part (33 places); "re-opened" is "opened again"; "the sheet of chapter 6 section 10" and "join 0" of the head were rewritten; four decimals that the scanner read as section numbers got a word before them ("the values 1.67 and 1.66"); one `$` typo of §9.8 was fixed; the first column of the N4 table is "(§9.k)", not "(9.k)".
7. **N4 rows added.** Three rows for bounds that the sections already compute and that N4 did not have: the residual of a sum of Thomson (§9.8: 16.5 with the bound 1.1 for 2 azote + oxygen; 18.0, which is 1.5 above 16.5, with the bound 0.65 as drawn; code `ep98_numbers.py` §B), the ratio of the weights of 1808 to 1805 (§9.9: 1.171 to 1.376 for oxygen; 16 entries above 1 and sulphur below 1; `ep99_numbers.py` §4), and the share of oxygen in soda and potash (§9.9: 22.81 to 27.27 and 15.29 to 18.07 per cent; §6 of the same file). `problems.py` recomputes the last two ratios and the sums of Problems 9.8 and 9.9.
8. **N5 (rewritten).** The seeded table (with the Block column) became "Numbers used". N5 says that a number keeps the place that the block of its section gave it and lists the 20 numbers that stand out of order (9.32, 9.33, 9.33a, 9.34, 9.31, 9.31a, 9.31b, 9.35 to 9.39, 9.370, 9.375, 9.372, 9.374, 9.373, 9.421, 9.422, 9.423). No number was renumbered. `xref_check.py` fails if its computed list differs from the N5 line.
9. **Notation.** N2 is the head table. N6 is new (nine rows for §9.1 to §9.9); N1 says that $\ell$ is used in chapters 1 to 6 and only in §9.6 here.
10. **Problems.** Nine problems (one for each of §9.1 to §9.9) with Solutions. There is no Problem 9.10: the task asked for 9.1 to 9.9. Every problem names its data.

## Joins (the Consequence of one section read against the Situation of the next)

| Join | What carries it | Day counts |
|---|---|---|
| ch08 §8.9 to the head and §9.1 | Davy, Joule and Dalton as persons (the design of this book); the head of §9.1 begins in 1800 | none |
| §9.1 to §9.2 | one author, one place (Manchester): the paper of 27 June 1800 and the first essay of Oct. 1801 | as in §9.2 |
| §9.2 to §9.3 | the Essays I, II and III read in Oct. 1801; the force of vapour | as in §9.3 |
| §9.3 to §9.4 | Oct. 1801; the expansion of gases and the memoir of Gay-Lussac (read 31 Jan. 1802 by this book's date) | as in §9.4 |
| §9.4 to §9.5 | the two readings of 1801 to 1802 and the atmosphere paper of 12 Nov. 1802 | as in §9.5 |
| §9.5 to §9.6 | the same year, the paper of 1803; Henry | as in §9.6 |
| §9.6 to §9.7 | the paper read on 21 Oct. 1803 and the table of 6 Sept. 1803 (the table comes first by the date) | as in §9.7 |
| §9.7 to §9.8 | the table of 1805 and the lectures of 22 Dec. 1803 and the visit of 26 Aug. 1804 (an order of the text that differs from the order of the dates) | 19 days and 41 days; 23 days (computed in §9.8) |
| §9.8 to §9.9 | the sketch of 1807 and Part I of 1808; the plates | 1151 days from 6 Nov. 1805 to 31 Dec. 1808 |
| §9.9 to §9.10 | the print of 1808 and the visits of 1813 to 1850 | as in §9.10 |

## Not found

The list is in the end matter of `chapter09.md` (nine items, with the sections in brackets). It is built from the "not found" statements of the ten sections and of their notes.

## Doubts that I leave to the owner

- **Gay-Lussac's day of birth.** Arago prints 6 Sept. 1778; later texts print 6 Dec. 1778. The chapter shows both with the two ages (23 y 4 m 25 d or 23 y 1 m 25 d on 31 Jan. 1802) and chooses neither.
- **"tertiary" or "ternary".** §9.8 writes "tertiary" for the 5 compounds of three kinds on p. 290; the other sections write "ternary". The Not found list has it. A one-word change in `ep98.md` would settle it after a look at the image.
- **Texts read as OCR only.** The pages named in Not found items 5 and 6 (pp. 260, 264, 270, 286), the "85 or 65" of p. 255, the "1/15" of p. 277 and the ".597 inch". No page image was opened at assembly.
- **The 20 or 26 of p. 220.** The image reads 26 for soda; the OCR text reads 20. The chapter uses 26 and shows the effect of 20 as a sensitivity.
- **The sentence added to §9.9** (resolution 2) and **the three N4 rows** (resolution 7) are text of this stage and not of the section writers.
- **The part and tie ids.** Ledger ids such as `9:L-T9-8` stay in the notes as the frame wrote them.
- **Working tree.** `EVIDENCE.md`, `LEDGER.md` and `LIVES.md` show as modified in `git status`; this stage did not change them. Nothing was committed.
