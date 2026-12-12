# Assembly of chapter 7 (stage W3)

Output: `ch07/chapter07.md` (74,913 words with end matter and notes; 55,347 words in the head and the nine sections; 34 `\tag` equations, 91 anchored numbers, 153 notes).
Built by `code/ch07/assemble.py` from `ep71.md` to `ep79.md` (`ep71.md` holds the chapter head). Every edit is one (old, new) pair or one regular expression with an asserted match count (77 applications). The end matter between the START/END markers is hand-written and is kept on each run. Never run `assemble.py --force`.
Build order: I built with `--to` until the checker passed, then built once without a flag (stub end matter), then wrote N5, N6, Not found, Problems and Solutions once with a one-time patch, and added `$t$` to the first row of N2 in the same patch. Do not delete `chapter07.md` now: the end matter exists only there.

## Scripts (all print PASS, run from the book root with `python -X utf8`)

| Script | Checks |
|---|---|
| `code/ch07/assemble.py` | all edits match; every `\tag` and every note id of the drafts is kept; no note id twice; with no flag it prints "identical to the file" |
| `code/ch07/xref_check.py` | 91 anchors; 239 citations; (3.51) exists in chapter 3 (the only citation of chapters 1 to 6); section pointers inside 7.1 to 7.9, 6.1 to 6.9 and so on; 153 notes defined and used; no working name in body or notes (text inside double quotation marks and blockquote lines is skipped); every note has "Type D", "Type R", "Type H" or "Not a claim about the past"; N5 lists the 27 numbers that stand out of order, and the check compares that list with the text |
| `code/ch07/symbol_scan.py` | every math letter is declared in N2 or in an N6 row; 0 undeclared |
| `code/ch07/problems.py` | 75 numbers of the Solutions recomputed and found in the text |
| `code/ch07/units.py` (333 checks), `ep71_numbers.py`, `ep71_sympy.py`, `ep72_numbers.py`, `ep72_sympy.py`, `ep73_numbers.py`, `ep74_numbers.py`, `ep75_proofs.py`, `ep76_checks.py`, `ep77_numbers.py`, `ep78_numbers.py`, `ep79_dates.py` | rerun after the assembly; all PASS; none was edited |

The working-name patterns of `xref_check.py` find 45 hits in the bodies and 102 in the notes of the nine drafts as they came (the build of the unedited drafts), and eight citations of numbers that no section anchors (the old ranges of the head table). The assembled chapter has 0, 0 and 0. No draft note lacked a type letter.

Planted-copy test of `xref_check.py` (a copy of `chapter07.md` with one plant, 25 copies): each of the 12 names EVIDENCE.md, REPORT, PART, LEDGER.md, LIVES.md, plan, frame, step, agent, brief, Evidence row and outline, planted alone in a body line and alone in a new note, gave exit 1 and a FAIL line that names the plant (24 copies); a note with no type letter gave exit 1 and "note 99-50 has no type letter D, R or H"; the unplanted copy gave exit 0.

## Resolutions of the conflicts that the section writers listed

1. **Article III starts at p. 380; the assumptions H1 (y = 0) and H2.** Checked: §7.5 and §7.6 agree (the experiments of pp. 378 to 380 stand before the title of Article III on p. 380; note 76-2, leaf 486; §7.6 keeps H1 as "y = 0" and H2 as one number x for all substances). No edit.
2. **The nitre at pp. 399 to 400.** Checked: §7.4, §7.5 and §7.6 agree. No edit.
3. **The sheet-iron trial.** The memoir's 0,109985 follows the ice in words (10156 grains, 1,1019965 livre); the Traité's 0,110770 follows the printed decimal 1,109795, which is 71.87 grains (about one gros) higher. §7.4 and §7.8 agree on every number (0.71 per cent, 7.85 × 10⁻⁴). §7.7 has no text on the trial. Fixed: §7.4 said that the Traité page "was not opened for this episode" and note 74-10 said "as recorded in this book's notes from an earlier chapter"; §7.8 reads tome 2 pp. 78 to 79 on the image (note 78-11). Both places now point to §7.8.
4. **The Black passage.** Traité tome 2, p. 299 (the page image puts the line on Black at p. 299 and the line on Wilcke at p. 313, where the contents list says p. 313). §7.7 and §7.8 agree. No edit.
5. **Tome 1 p. 21.** It prints "calorique spécifique" and "chaleur latente"; §7.8 and §7.9 agree. No edit.
6. **Laplace's death (FIX).** Fourier prints "dans la 78.me année de son âge, le 5 mai 1827". §7.9, (7.293), has both readings: 5 May fits if the 78th year means 78 completed years, 5 March if it means 77. The head (Persons, N3, note 70-3) and §7.4 said that the age "fits 5 March and not 5 May". They now give both readings and point to (7.293). The day stays open; the year 1827 is the only value printed without a condition.
7. **Laplace's birthplace (FIX).** §7.4 said "born in Normandy ... It does not print the place" and the head said "the place of birth is not in a document read". Fourier's page names the old province Normandy and no town (§7.9). §7.4 now says "the town of his birth".
8. **The N4 row of $H_0$ (FIX).** It said that a fortieth "suffices to bring all five values together". §7.6 computes otherwise: with water fixed at 1 the lime case (1238 to 2029) and Kirwan's case (490 to 774) meet only between 1/25 and 1/20, and Kirwan's case at −1/40 gives 489.8, below the memoir's "au moins 600". The row now gives the memoir's words and these ranges.
9. **Rounding in §7.6 (FIX).** "14 102 grains ... 1.53017" is 1.53016 (14102/9216 = 1.5301649), as the head and `units.py` have it.
10. **Join 0 (FIX).** The text said that the memoir is "read 18 June 1783" in this book's outline. §6.9 (last paragraph) and note 69-14 say that the margin date is 18 June 1783 and that the print has no verb. §7.1 now says "dated 18 June 1783 in the margin of its print". The three loose ends (the unit, the word "calorique", the date) are the three of §6.9.
11. **"Reading" of the memoir (FIX).** The print has no verb "lu"; Crawford's print says 28 June 1783. The head Places ("where the memoir was read") is now "which printed the memoir"; the head N3 line "The reading of the memoir" is "The date of the memoir"; §7.7 said "after the reading of 18 June 1783" and now gives both days; §7.8 said "6 years after the reading of the memoir" and now says "6 years after the memoir on heat of 1783".
12. **Chapter 4 and chapter 6 pointers in the head (FIX).** The head said that Black's letter to Watt of 28 May 1784 is a result "from chapter 4". Chapter 4 does not hold it (no 1846 or May 1784 text there); chapter 6 names it in its own list, and §7.7 reads it. The "From chapter 4" bullet now has Watt to Black of 1 March 1780 (Magellan "about your latent heat"; Muirhead 1854, vol. 2, p. 116, as chapter 4 reads it). The "From chapter 6" bullet no longer cites "this book's outline", and the place of 24 June 1783 cites §6.3 and note 63-8 (p. 472 has no place; "at the Arsenal" has no source).
13. **Joins written from the working text alone (FIX).** See the table below. Two were changed: §7.1 to §7.2 said "the two other authors of §7.2" (§7.2 has four men) and now says "two of the other authors"; §7.9 to chapter 8 said "printed in 1798, 4 years after the execution and 9 years after the Traité" and now says that the year 1798 is 4 years after the year of the execution and 9 years after the year of the Traité (the figures are differences of years in `ep79_dates.py`, not intervals between days).
14. **Number forms that the checker reads as citations (FIX).** "(1.2524)" (the ratio 13 to 10.38 in §7.6) is now "a ratio of 1.2524"; "(4.55 to 4.65)" (the interval of the print in §7.7) is now "4.55 to 4.65". The checker is not loosened.
15. **Section pointers (FIX).** "§7.293" and "§7.294" in §7.9 name equations; they are now "(7.293)" and "(7.294)". "Episode 7.1" is "§7.1". "Episode", "episodes" and "this episode" are "section", "sections" and "this section" (all occurrences).
16. **Pages that another section reads (FIX).** §7.4 said "p. 378, a page that was not read for this episode" (twice, and in note 74-12); §7.6 reads pp. 378 to 380 on the image (leaves 484 to 486). Now: "which §7.6 reads on the image". §7.5 said that p. 368 was not read "as an image"; it now says "read as OCR text only", as note 75-9 has it. Nine "not re-read / not re-opened for this episode" are now "not opened again for this section".
17. **Working names removed from the body and the notes.** "Where the record" (§7.7); "helper" and "life sheet" (notes 79-4, 79-11, 79-13); "chapter list" (note 79-15); "earlier reading" (note 72-19); "step" (the five bottles in §7.1, "in step" in note 79-8); "frame" and "outline" in the head. Every path of `code/ch07/` in a note is now a comment of the form `<!-- code: path §n -->`, as in the sections.
18. **A verbatim quotation with a banned word (REVERSED in stage W4).** Crawford's second edition (1788) has "a brief account of these Experiments was laid before the public in the first edition". The assembly cut the start of the quotation so that the word "brief" would not trip the check. PIPELINE.md now says that ordinary words of the period inside a quotation are not working names. `xref_check.py` now skips text inside double quotation marks (straight or curly, within one line) and blockquote lines (starting with ">") when it looks for working names in the body and in the notes. The full quotation is restored in §7.7 (`and that "a brief account of these Experiments ... which appeared in the year 1779"`), and the edit that cut it is removed from `assemble.py` (77 edits). The type-letter test of the notes is unchanged. Planted test after the change: a working name outside quotes in the body ("The brief shows ...", "The agent wrote ...") gives exit 1 and a FAIL line; a note with "the PLAN and the agent" gives exit 1; a note with no type letter gives exit 1; the same word inside quotation marks, or in a blockquote line, gives exit 0.
19. **Symbols.** N1 rule 1 says that the memoir's letters are kept only where a table says so; N6 now has that table (21 rows). The first row of N2 now has `$t$` (the base letter of every reading, with a subscript for the scale, the body or the experiment). In §7.2 the letters $C$ and $c$ of Wilcke's rules are temperatures (N6, §7.2); in §7.7 $t_{18}$, $t_{28}$ and $t_{\rm Black}$ are dates (N6, §7.7).
20. **Equation numbers.** Not renumbered. The head table had ranges that no section uses ((7.30) to (7.57), (7.70) to (7.84), (7.100) to (7.139) and so on); it now has the real blocks (7.1 to 7.14, 7.30 to 7.41, 7.70 to 7.77, 7.100 to 7.116, 7.150 to 7.156, 7.180 to 7.190, 7.240 to 7.244, 7.260 to 7.264, 7.290 to 7.297), and the column "Episode" is "Section". N5 lists the 27 numbers that stand out of order.
21. **Type letters.** No draft note lacked one. The checker accepts "Type D", "Type R", "Type H" or "Not a claim about the past".

## Joins

| Join | What carries it | Day counts checked |
|---|---|---|
| ch06 §6.9 to the head and §7.1 | the three loose ends: the unit of the table, the word "calorique", the date 18 June 1783 | 6 days (Wednesday 18 June to the experiment of 24 June 1783); 2112 days back to 5 Sept. 1777 |
| §7.1 to §7.2 | two dates, 1777 and 1779, and one object, the heat of pure air | |
| §7.2 to §7.3 | the name of Wilcke (Wilke, Vilke) | |
| §7.3 to §7.4 | two dates and one name | 48 days (1 May to 18 June 1783) |
| §7.4 to §7.5 | the pages 357 to 360 and 365 that §7.4 uses without stating | |
| §7.5 to §7.6 | the promise of p. 359 (the nitre) and the footnote of p. 373; the nitre is at pp. 399 to 400 | |
| §7.6 to §7.7 | the name of Crawford on p. 394 of the memoir | 10 days (18 to 28 June 1783) |
| §7.7 to §7.8 | the pair Black and Wilcke in the reports of February 1789 | 14 days (18 April to 2 May 1787); 644 days to 4 Feb. 1789 |
| §7.8 to §7.9 | the Traité and the letter of Black; no act links them | |
| §7.9 to chapter 8 | the question that the model leaves open; Rumford in 1798; Marie-Anne Paulze Lavoisier | 165 days (24 Nov. 1793 to 8 May 1794); the year 1798 against 1794 and 1789 |

`ch06/chapter06.md` and `ch08/ep81.md` were read and not edited. If the last paragraph of §6.9 changes, compare the join 0 text (head, "From chapter 6"; §7.1, Situation; note 71-1) and rerun `xref_check.py`.

## Not found

The chapter has the list (section "Not found", 14 items).

## Doubts left for the owner

- The sheet-iron trial stays open: the words give 0,109985 and the decimal gives 0,110770, and the book does not decide which is the printing error. The same holds for 60 against 62 grains in the lime row.
- The day of Laplace's death stays open, 5 March or 5 May 1827; the choice depends on a convention that Fourier's page does not state.
- The word "brief" and the checker: see Resolution 18 (the checker now skips quoted text; the quotation is whole).
- `xref_check.py` allows "date to re-read" (the flag that the brief of the chapter requires in the head and in §7.9) and bans every other "re-read". It bans a bare "step", so "step" cannot stand in any text of the chapter, also not as the plain English word.
- N6 meanings were written from the section texts. Confirm $V_0$, $V_{\rm red}$ and $V_{\rm after}$ (§7.6; the order of the readings 248.01, 240.25 and 200.56), $h$ and $f$ (§7.6), and $W$, $k$ and $v_i$ (§7.5).
- The Problems and Solutions (7.1 to 7.9) are new text. Their data are printed values or stated assumptions of the sections; check that the choice suits the chapter. Problem 7.2(a) is exact: 1363 × 3/47 = 87.
- The head of `ch06/chapter06.md` (Places) writes "the Arsenal, where Lavoisier worked", and §6.3 of the same chapter writes "Paris" for the experiment of 24 June 1783. This chapter follows §6.3. The chapter is read only.
- In §7.6 the claim that a fortieth does not bring the lime case and Kirwan's case together holds with water's specific heat fixed at 1; it holds in the arithmetic of this book, not in a statement of the memoir.
- The titles and the order of chapters 8 and 9 in the last paragraph of §7.9 come from `CHAPTER-LIST.md` and `ch08/ep81.md`. Check them if the list changes.
