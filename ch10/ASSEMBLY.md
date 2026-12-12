# Assembly of chapter 10 (stage W3), 2026-12-12

Internal note. It lists each change made to assemble `ch10/chapter10.md`, and the items that stay open. Models: `ch09/ASSEMBLY.md`, `code/ch09/assemble.py`, `code/ch09/xref_check.py`, `code/ch09/symbol_scan.py`, `code/ch09/problems.py`.

## 1. Order of work

1. `code/ch10/assemble.py` reads `ch10/ep101.md` to `ch10/ep109.md` (ep101 holds the chapter head). It applies its edits (60 in the last run); each edit asserts its count of matches, so a changed draft stops the script. The head sections "Notation of the chapter", "Values that conflict", "Uncertainty" and "Numbering of the chapter" move into the end matter as N1 to N5. The script asserts that every `\tag` and every note id of the drafts is in the output and that no note id is defined twice.
2. Without `--force` the script never overwrites `chapter10.md`; it builds in memory, compares and prints PASS. With `--force` it keeps the text between `<!-- HAND-WRITTEN END MATTER START -->` and `<!-- HAND-WRITTEN END MATTER END -->`. The block was seeded from the head sections on the first build and then edited by hand: N2 (rows for $X$, $A$, $B$), N5 (rewritten), N6 (written), "Not found", Problems, Solutions.
3. `code/ch10/xref_check.py`, `code/ch10/symbol_scan.py` and `code/ch10/problems.py` were written and run. A second W3 run edited `assemble.py` (60 edits in all, among them the order of 10.6 and 10.7, the hand-over to chapter 11, "13 + 5" claimed in 10.5 only) and `xref_check.py` (a check on "13 + 5"); this run kept those edits and added one (the head's "(join 0)" became "(the link with this chapter)").
4. The drafts, the frame, the plan and the files of other chapters were not changed.

## 2. Joins

Rule: the last paragraph of section k and the first paragraph of section k+1 share a named person, a dated document, or an object.

| Join | Shared item | Change at assembly |
|---|---|---|
| ch. 9 to 10.1 | one date (Sat. 31 Dec. 1808), one person (Gay-Lussac), one object (p. 213 of Dalton's Part I) | none; the draft states it |
| 10.1 to 10.2 | the printed second volume of the Arcueil society | none |
| 10.2 to 10.3 | Dalton with the volume, about 11 Oct. 1809 | none |
| 10.3 to 10.4 | Dalton and Gay-Lussac; the sentence of Avogadro of 1821 (p. 6) | a first sentence added to 10.4: it names the print of 1810 and the sentence of 1821 and says that the essay stands between the two dates |
| 10.4 to 10.5 | the objection of p. 60 and the division | none |
| 10.5 to 10.6 | Davy | the first sentence of 10.6 said that 10.5 ended on a footnote of Davy's memoir; 10.5 ends on the last paragraph of the essay (p. 76). The sentence was rewritten: it names that paragraph (Dalton and Gay-Lussac) and the three places of the essay that name Davy (pp. 65, 70, 71) |
| 10.6 to 10.7 | the footnote that names "Avogrado"; the order of the two sections by dates | the order is stated once in the head (fix of the second run) and again at the start of 10.7 |
| 10.7 to 10.8 | Berzelius to Gilbert, Sat. 8 Oct. 1814 | none |
| 10.8 to 10.9 | the decree of Wed. 24 July 1822 | none |
| 10.9 to ch. 11 | the memoir of 1816 on specific heat | hand-over sentence added by the second run |

## 3. Internal citations removed

`xref_check.py` fails on a working name in the body and in the notes (REPORT, PART, LEDGER, LIVES, EVIDENCE, plan, frame, step, brief, agent, W1 to W4, episode, script, `.py`, `.md`, "ledger", "earlier reader", "earlier reading" and others). Quoted text is skipped, and no quotation was moved. Edits:

- "episode", "episodes", "Episode" became "section", "sections", "Section" outside quotations (36 places).
- "saved script" became "saved code"; "script" became "code of the chapter" or "computation"; backticked code names in notes became code comments `<!-- code: ... -->`.
- The word "ledger" before an id was dropped in 11 notes (the ids `10:L-...` stay).
- First person: 15 uses of "I" became "this book" ("I did not find" and others); "known to me" and "not by me" likewise. Quotations of sources ("I believe") were not touched.
- "earlier reader" and "earlier reading" were reworded in six places.
- Note 102-6 had no type letter ("not a claim about the past"); the capital form is the one the check accepts.
- The list "What the record did not have" at the end of 10.9 became a pointer to "Not found".

## 4. Numbering

Not renumbered. Each section keeps its block. Anchors: 73 numbers (22 with a `\tag`, 61 with a bold label, 10 with both, 51 with a bold label only). The ranges of the head table and of N5 were cut to the numbers that exist ((10.1) to (10.11), (10.60) to (10.63), (10.90) to (10.95), (10.140) to (10.148), (10.190) to (10.197), (10.240) to (10.245), (10.270) to (10.280), (10.330) to (10.336), (10.370) to (10.380)). Four numbers stand out of order: 10.91 to 10.94 (§10.3: Table 2, number 10.95, stands before the passage). N5 lists them and `xref_check.py` asserts the list.

A parenthesized "(10.k)" with k from 1 to 9 outside §10.1 pointed to a section in the drafts (18 places and the rows of the uncertainty table); each became "(§10.k)" ("(10.1)" to "(10.9)" are equations of §10.1). Bare "10.k" before "of", "in", "that", "and", "by", "reads" became "§10.k" (27 places). Parenthesized ranges of bounds such as "(1.00020 to 1.00042)" read as citations of chapter 1; they became "(bound 1.00020 to 1.00042)".

## 5. Duplicates turned into pointers

| Quote | Kept in | Pointer in |
|---|---|---|
| Berzelius to Berthollet, "les déterminations de plusieurs combinaisons de substances gazeuses ..." | §10.2 | §10.7 (paraphrase with a short quotation) |
| Avogadro 1821 on Ampère, "a aussi adopté la même hypothèse, et même ainsi qu'il le dit ..." | §10.8 | §10.6 (short quotation and a pointer) |
| "gases do not unite in equal or exact measures in any one instance" | §10.3, stage 9 | the second use in §10.3 is in the discussion of the rejection (left; it is Dalton's central sentence) |

A search of quoted strings (9-word shingles) found no other repetition between sections. The caveat that the modern proof of equal numbers is for a later chapter appears in the head and in 10.4 to 10.9; it was left because each place uses the statement as a premise.

## 6. Symbols

`symbol_scan.py` reads every letter of the math of the sections, problems and solutions (quotations and comments excluded). A letter must be in N2 (whole chapter) or in a row of N6 for the section where it is used. A subscript of a declared letter names a case of it (the scan adds the base letter of each subscripted N2 entry). First run: 86 undeclared uses. Added: rows for $X$, $A$, $B$ in N2; N6 rows for §10.1 ($a$, $b$, $w$), §10.4 ($E_{\rm tr}$), §10.5 ($A_{\rm r}$, $\delta$) and §10.6 ($a$, $b$). Result: 0 undeclared uses. N1 rule 3 no longer says "the whole of the closed list".

## 7. Checks run (`python -X utf8`, from ROOT)

| Script | Result |
|---|---|
| `assemble.py` | identical to the file; 80 note definitions; 60 edits; PASS |
| `xref_check.py` | PASS: 73 anchors, 80 notes defined and used, no working name in the body or the notes, every note has a type letter, N5 lists the 4 numbers out of order |
| `symbol_scan.py` | PASS (0 undeclared uses) |
| `problems.py` | PASS (71 checks) |
| `units.py` | PASS (624 checks) |
| `ep101_numbers.py` to `ep109_numbers.py` (9), `ch10_modern_masses.py` | PASS each |

(The episode scripts import `ep10_lib.py` from their own folder: run them without `-I`.)

## 8. End matter

- N1 to N6. N3 (values that conflict) and N4 (uncertainty) are the head sections as written by the section writers.
- "Not found": 12 items, merged from the Consequence paragraphs of the sections, the "Gap:" lines, the not-found lists of the plan and of the frame, with duplicates removed; each item names its section.
- Problems 10.1 to 10.9 with full Solutions (71 checks in `problems.py`, among them the three bounds added to N4 for 15.074, 13.238 and 8.537): the mean of the twelve residues; the intervals of the Arcueil documents; Dalton's 62.5 and its range; the masses 15.0743 and 13.2377; 8.537, 8.119 and the seven-mass comparison; the vertices of Ampère's forms; the factor 6.6339; 16.026 and 14.0734; the nine sets against 15.872.

## 9. Open items

1. No `<figure>`, link or HTML page was made in this stage; the images are for stage W4.
2. Notes keep ledger ids (`10:L-...`) and tie ids (`10:E...`) next to original sources; the body keeps none.
3. 51 numbers are anchored only by a bold label; 4 numbers stand out of order (N5).
4. The first-person "I" was replaced by "this book" outside quotations; the voice of 10.4 to 10.9 is otherwise as the writers left it.
5. The 12 items of "Not found" stay open.
6. No `AGENT-REPORTS.md` exists for chapter 10 and none was given to this stage; none was written.

## 10. Size

`chapter10.md`: 51 999 words with notes and comments; 44 731 words of text without notes and comments (head, nine sections, end matter); 6 522 words of notes; 80 notes.
