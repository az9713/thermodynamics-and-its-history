# Assembly of chapter 12 (stage W3), 2026-12-12

Internal note. It lists each change made to assemble `ch12/chapter12.md`, and the items that stay open. Models: `ch03/ASSEMBLY.md`, `ch10/ASSEMBLY.md`, `code/ch10/assemble.py`, `code/ch10/xref_check.py`, `code/ch10/symbol_scan.py`, `code/ch10/problems.py`, `code/ch04/xref_check.py`.

## 1. Order of work

1. `code/ch12/assemble.py` reads `ch12/ep121.md` to `ch12/ep129.md` (`ep121.md` holds the chapter head). It applies 80 edits; each edit asserts its count of matches, so a changed draft stops the script. The head sections "Notation of the chapter", "Values that conflict", "Uncertainty" and "Numbering of the chapter" move into the end matter as N1 to N5 on the first build. The script asserts that every `\tag` and every note id of the drafts is in the output and that no note id is defined twice.
2. Without `--force` the script never overwrites `chapter12.md`: it builds in memory, compares, and prints PASS. `chapter12.md` was made by one plain run (the file did not exist) and `--force` was never used. The end matter between `<!-- HAND-WRITTEN END MATTER START -->` and `<!-- HAND-WRITTEN END MATTER END -->` was seeded from the head sections and then written by hand in one Python edit (N1 to N6, "Not found", Problems, Solutions). The next plain run of `assemble.py` reads that block from the file and reports "identical to the file".
3. `code/ch12/xref_check.py`, `code/ch12/symbol_scan.py` and `code/ch12/problems.py` were written (from the ch10 versions) and run.
4. The drafts, the frame, the plan and the files of other chapters were not changed. The one file outside the stage files that was changed is `code/ch12/units.py` (section 7 below).

## 2. Joins (CH12-PLAN section 10: the nine episodes read as one story)

Rule: the last paragraph of section k and the first paragraph of section k+1 share a named person, a dated document, or an object; where the join is "two dates only", the text says so. `xref_check.py` asserts a shared word or date for each join (the person, the date or the document in the table); the table gives the full shared item.

| Join | Shared item (asserted) | Change at assembly |
|---|---|---|
| ch. 11 to 12.1 | chapter 11 and Laplace (gap of 3.174 m/s, the ratio 1,3748 of Gay-Lussac and Welter, 1 April 1823), the specific heat of a gas | none; the join to chapter 11 is provisional (section 8) |
| 12.1 to 12.2 | the prize of Monday 16 March 1818; Dulong and Petit; the memoir in the *Annales* 7 | none |
| 12.2 to 12.3 | Petit; the cahier of Monday 27 July 1818 | the first paragraph of 12.3 no longer repeats the quotation of the report of 2 March 1818 (it points to 12.1) |
| 12.3 to 12.4 | Berzelius; Monday 24 August 1818, 28 days after the cahier | none |
| 12.4 to 12.5 | Monday 12 April 1819; Dulong; "two dates only and one person" is stated | none |
| 12.5 to 12.6 | the *Essai* of Berzelius | none |
| 12.6 to 12.7 | Wednesday 21 June 1820; Dulong alone | none |
| 12.7 to 12.8 | Dulong; the *Annales* (tome 41 of 1829, tome 43 of 1830); the ordinance of Thursday 9 October 1823 | none |
| 12.8 to 12.9 | Dulong; the last printed work (the text of 1830) | none |
| 12.9 to ch. 13 | the last paragraph points to chapter 13 and states the step back to 1801 | none; provisional (section 8) |

The words "episode" and "Episode" became "section" and "Section" in 72 places (`gsub` of three patterns), so each hand-over now reads "the next section".

## 3. Internal citations removed

- Ledger ids and sheet names in the head (`9:L-T9-9`, `9:L-T9-11`, `10:L-R10-14`, `10:L-R10-34`, `10:L-R10-35`, `BZ10`) were removed from the body; they stay in the notes (ledger ids are allowed there).
- "join 0" became "the link with this chapter"; "the list of chapters puts..." became "the later history is told in chapters 28 and 38"; "the plan of the authors" (a working name in a sentence on Biot) became "the intention of the authors".
- "the first reading", "the second reading", "a first reading from the machine text" became "the first of the two readings" or "the machine text".
- "computed by script", "asserted by script", "the head of the script" became "computed by saved code", "checked by saved code" or were reworded; seven file paths in backquotes (`code/ch12/...py`) became code tags (`<!-- code: ... -->`).
- "Part 1 of the book" and "(Part 1)" in the text of N5 were removed; the markers `[^120-n]` and `[^12k-n]` of N5 were replaced by a sentence (they were read as notes used and not defined).
- Decimals in parentheses that the check read as citations of chapters 1, 2 and 5 (`(1.165)`, `(1.301)`, `(5.83)`, `(2.14)`, `(12.4843)` and others) were reworded: "(the factor 1.165)", "(ratio 1.301)", "(value 5.83)" and so on.
- `xref_check.py` relaxes one pattern of the ch10 check. "of the report" is no longer a working name in the body and the notes, because in this chapter "the report of Monday 2 March 1818" and "Biot's report" are historical documents. The pattern "the report of this" stays forbidden.

## 4. Numbering

- Equations (12.1) to (12.9) are equations of 12.1, so a section is cited as "section 12.k" or "(§12.k)". The citations of a section in the form "(12.5)" were changed to "(§12.5)": 19 in the head and the sections, 1 in N1 and 14 in N4; `xref_check.py` lists the 21 citations of (12.1) to (12.9) that remain, and all 21 are equations of 12.1. Note 127-3 cited "2 and 16 March 1818 (12.3)"; the equation that holds those two dates is (12.12), and the note now says so.
- 136 numbers are anchored (39 tags, 129 bold labels, 31 with both, 98 by a bold label only). A bold label that repeated an earlier number became plain text on assembly (0 were needed).
- 28 numbers stand out of order (N5 lists them; `xref_check.py` fails if N5 and the text differ): 12.3, 12.7, 12.11, 12.41, 12.42, 12.54, 12.51, 12.55, 12.101, 12.108, 12.109, 12.137, 12.188, 12.189, 12.190, 12.242, 12.249, 12.246, 12.303, 12.305, 12.306, 12.374, 12.376, 12.377, 12.430, 12.431, 12.433, 12.443. Among them are 12.430 (the sittings) after 12.436 and 12.431 and 12.433 after 12.434 to 12.436 in 12.9; none was renumbered, because the text and the notes cite the numbers.
- The block endpoints in the table of N5 are written without parentheses ("12.1 to 12.39"), because 12.39, 12.99 and the other block ends are reserved numbers with no anchor. The head table "Results that the chapter proves" keeps the parentheses; its endpoints are anchored.

## 5. Duplicates turned into pointers (9-word shingles; the first full statement stays in the earlier section)

| Duplicate | Kept in | Pointer in |
|---|---|---|
| definition of the flags H, U and D | 12.1 | 12.2, 12.4, 12.5, 12.6 (each says "the meaning given in 12.1") |
| the report of 2 March 1818 (the order of the two names) | 12.1 | 12.3 |
| Dulong's eye and two fingers ("au service de la science") | 12.9 | 12.4 ("12.436 reads the sentence") |
| Berzelius's letter of 15 January 1819 ("ett halft exemplar af tabellerna") | 12.4 | 12.6 ("quoted in 12.4") |
| Thomson's *Annals of Philosophy*, first print by another person | 12.5 | 12.6 ("named in 12.5") |
| the two sentences of pp. 404 and 405 on the simplest ratios | 12.5 | 12.6 (paraphrase with the pointer) |
| Petit's studies, chair, membership of the Société philomathique, marriage | 12.3 | 12.6 (one sentence with the pointer; the doctorate of 1811 stays in 12.6) |
| Biot's sentence on the community of work | 12.1 | 12.6 |

The headline quotation of the law ("Les atomes de tous les corps simples...") stays in the head and in 12.5 on purpose. Biot's quotations on Petit stay in 12.3, and the "half a copy of the tables" quotation in 12.4. Section 12.5 and section 12.6 keep the quotations that they read on the page.

## 6. Symbols

`symbol_scan.py` reads every letter of the math of the sections, the problems and the solutions (quotations, figures and comments excluded). A letter must be in N2 (whole chapter) or in a row of N6 for the section where it is used. First run: 724 undeclared uses. Changes made in the text so that one letter has one meaning in a section, and each recorded in the edit block of `assemble.py`:

- the rate of a geometric decrease, written $k$ in 12.2 (law of Newton, time law) and in 12.9, became $\gamma$ (22 uses): $k$ is the ratio of the specific heats (N2); $p/2^{k}$ in 12.2 is an integer exponent and became $p/2^{j}$;
- the number of vibrations, written $n$ and $n'$ in the proof of 12.7 (15 uses outside the quotation of note (1), p. 149), became $\nu$ and $\nu'$ (N1 rule 6 and N4 already used $\nu$);
- the reduced mass $\mu = MP/(M+P)$ of the paddle wheel in 12.3 became $M_{\rm red}$ ($\mu$ is the coefficient of the law in vacuum, N2);
- Euler's number $e$ in 12.2 (6 uses) and in 12.9 (2 uses) became the upright $\mathrm{e}$; the italic $e$ is the force of a vapour (N1 rule 14, new). The scan fails on an italic $e$ used as Euler's number, except in 12.8, where $e^{1/5}$ is the force of a vapour raised to a power.
- N2 gained two rows ($\mathrm{e}$ and $X$). N6 has 36 rows, one or more for each section 12.1 to 12.9; its first paragraph says that a letter of N6 replaces the N2 meaning of the same letter in that section only. N1 rule 2 no longer says "chapters 1 to 10 and 17" (chapter 17 does not exist); rule 6 no longer says that the chapter does not use $n$; rule 15 (new) states the section citation.

## 7. Corrections where the frame level text or `units.py` disagreed with a section (the section follows the page image)

Changed in `code/ch12/units.py` so that it still prints PASS (346 checks). The old file is not in the folder (a copy stays in the scratchpad of the session).

| Place | Old `units.py` or frame | Section (page image) |
|---|---|---|
| p. 255, series cells (`SER`) | 160: 7.72; 80: 2.78 and none; 140: 7.15 | 160: 7.71; 80: 2.73 and 2.71; 140: 7.18 |
| old flag count of `tables_1b2.py` (12.53) | 4 | 3 (4 on the machine text) |
| means of the four enclosure ratios (12.2) | 1.1674, 1.1601, 1.1679, 1.1598 | 1.1674, 1.1601, 1.1652, 1.1624 |
| largest single ratio (12.2) | 1.2087 | 1.1913 |
| max/min of the products with the *Essai* weights (12.6) | 3.9812 (tolerance 0.0003) | 3.9813 from the unrounded products (tolerance 0.00005); 3.9812 from the four-decimal products 1.5057 and 0.3782; the head, N3 and Problem 12.6 say so |
| funeral line of the *Comptes rendus* (note 127-3) | "p. 128 or 129 (OCR)" | p. 129 (IMG); changed by an edit of `assemble.py` |

The task of this stage also named five corrections that the sections already carry; no change was needed: 478 days (not 479) from the death of Petit's wife on 5 April 1817 to the cahier (12.4); the memoir ends on p. 367 (12.2); the ordinance is of 9 October 1823, and "7 octobre 1828" is the OCR reading (12.8, N3); 3 December 1838 is a Monday (12.9); three exceptions to the formula of the report of 1830 (12.8). The frame text and `BRIEF.md` do not hold a 479 or a p. 366 for the end of the memoir; the text of the task is the only place found with those numbers.

N4 had two rows that the sections did not carry, and they were corrected to the sections: the scale of uniform dilatation (12.1) reads 204.571 to 204.646 and 314.093 to 314.209 (both 5550 and N at the half-unit), not 204.589 to 204.627 and 314.121 to 314.181; the two bounds for hydrogen (12.7) read 1.4028 to 1.4165 and 1.3983 to 1.4133, not 1.4029 to 1.4165 and 1.3990 to 1.4126. Every other decimal of N3 and N4 was found in the sections (the other differences are roundings: 12.4354 for 12.43535, 197.0004 and 197.0796 for the bound 197.000 to 197.080 printed to three decimals, 5.7067 for 5.707).

## 8. Checks run (`python -X utf8`, from ROOT)

| Script | Result |
|---|---|
| `assemble.py` | identical to the file; 174 note definitions; 80 edits; PASS |
| `xref_check.py` | PASS: 136 anchors, 174 notes defined and used, no working name in the body or the notes, every note has a type letter, N5 lists the 28 numbers out of order, the joins 0 to 9 share the asserted words |
| `symbol_scan.py` | PASS (0 undeclared uses) |
| `problems.py` | PASS (82 checks) |
| `units.py` | PASS (346 checks) |
| `ep121_numbers.py` to `ep129_numbers.py` (9), `ep122_sympy.py` | PASS each |

`ch12_copy_step6.py` (a one-time copy of the step 6 reports into `EVIDENCE.md`, `LEDGER.md` and `LIVES.md`) and the 50 scripts of `code/ch12/step6-checks/` (they fetch pages and read images) are earlier work and were not run.

## 9. End matter

- N1 to N6. N3 and N4 are the head sections as the section writers wrote them, with the corrections of section 7.
- "Not found": 9 items, one for each section, merged from the "Not found" and "Open points" paragraphs of the sections, the plan and the frame. Each item says that it is an absence in the pages read.
- Problems 12.1 to 12.9 with full Solutions (82 checks in `problems.py`): the air reading and the 1022 days; $a$, $2^{1.233}$, $\chi$ and $\psi$; 17, 72.1875 and the paddle wheel; the three weighings, 12.4843 and 12.43535; the product 0.350424 and the factors $f_1$, $f_2$; 0.9183, 3.9812 and $6^{13}$; $k$ = 1.4216, 266.67 and 0.4205; 23.9334, 18.8266 and 265.91; the days after the funeral, 24 October 1838, 1.0076 and $2k\delta/3$.

## 10. Open items

1. The join to chapter 11 is provisional: chapter 11 has only its sections 11.1 and 11.2 written, and the first paragraph of 12.1 rests on the plan of chapter 11 (Laplace's gap of 3.174 m/s and the ratio 1,3748). Re-read that paragraph when chapter 11 is complete.
2. The join to chapter 13 is provisional: the last paragraph of 12.9 states the step back to 1801 and the two numbers that chapter 13 takes (0,421 and the pressures to 224 degrees).
3. No `<figure>`, link or HTML page was made in this stage; the images (`ch12/img/MANIFEST.md`) are for stage W4. The caption "Table 12.6. Intervals between the dated documents of 12.1." in 12.1 uses the form "Table 12.k" for a table of a section; the number is the number of the table in that section, and it is not a citation of section 12.6.
4. Notes keep ledger ids (`12:L-...`, `12:V12-...`, `12:G12-...`) next to original sources; the body keeps none.
5. 98 numbers are anchored only by a bold label; 28 numbers stand out of order (N5).
6. The first-person "I" was replaced by "this book" outside quotations in the drafts; the voice of the sections is otherwise as the writers left it.
7. The nine items of "Not found" stay open.
8. No `AGENT-REPORTS.md` exists for chapter 12 and none was given to this stage; none was written.

## 11. Size

`chapter12.md`: 100 434 words with notes and comments; 76 444 words of text without notes and comments in the head and the nine sections; 7 518 words of end matter; 14 741 words of notes; 174 notes.
