# Assembly of chapter 11 (stage W3), 2026-12-12

Internal note. It lists each change made to assemble `ch11/chapter11.md`, and the items that stay open. Models: `ch12/ASSEMBLY.md`, `code/ch12/assemble.py`, `code/ch12/xref_check.py`, `code/ch12/symbol_scan.py`, `code/ch12/problems.py`, `code/ch04/xref_check.py`.

## 1. Order of work

1. `code/ch11/assemble.py` reads `ch11/ep111.md` to `ch11/ep118.md` and the chapter head (taken from `ch11/CH11-FRAME.md`, Part 1). It applies 158 edits; each edit asserts its count of matches, so a changed draft stops the script. The head sections "Notation of the chapter", "Values that conflict", "Uncertainty" and "Numbering of the chapter" move into the end matter as N1 to N5 on the first build. The script asserts that every `\tag` and every note id of the drafts is in the output and that no note id is defined twice.
2. Without `--force` the script never overwrites `chapter11.md`: it builds in memory, compares, and prints PASS. `chapter11.md` was made by one plain run (the file did not exist) and `--force` was never used. The end matter between `<!-- HAND-WRITTEN END MATTER START -->` and `<!-- HAND-WRITTEN END MATTER END -->` was seeded from the head sections and then written in one Python edit (N5 list, N6, "Not found", Problems, Solutions). The next plain run reads that block from the file and prints "identical to the file".
3. Edits found necessary after the first build (section 4 of the table of edits below, the flags, the section pointers, the letters) were made in two ways at once: by a Python replacement with an asserted count on `chapter11.md`, and by the same replacement in `assemble.py`. Both agree, so the plain run still prints "identical to the file".
4. `code/ch11/xref_check.py`, `code/ch11/symbol_scan.py` and `code/ch11/problems.py` were written (from the ch12 versions) and run.
5. The drafts, the frame, the plan and the files of other chapters were not changed. The one file outside the stage files that was changed is `code/ch11/units.py` (section 7).

## 2. Joins (CH11-PLAN section 10: the eight sections read as one story)

Rule: the closing text of section k (its last two paragraphs, because the last paragraph of a section is the list of words that the record does not support) and the first paragraph of section k+1 share a person, a dated document, a number or an object. `xref_check.py` asserts the shared words in the table.

| Join | Shared item (asserted) | Change at assembly |
|---|---|---|
| chapter 10 to 11.1 | chapter 10, Gay-Lussac, Monday 15 September 1806 (the first paragraph of 11.1 names all three and says that the time steps back by 3697 days) | none. Last paragraph of 10.9 (line 1084): the title of Avogadro, the letter of Plana of Tuesday 29 October 1816, Gay-Lussac, his paper read on 15 September 1806, the four experiments of Gay-Lussac and Welter in Laplace's print of 1822. All agree with 11.1. |
| 11.1 to 11.2 | "en se condensant il en dégage", 1806 and 1687 | none |
| 11.2 to 11.3 | fructidor of the year X, 1802, 64 years after the memoir of the Académie | none |
| 11.3 to 11.4 | Monday 7 January 1811 and the print of 1816 | none |
| 11.4 to 11.5 | the quotient 1.4954 and the ratio 1.2396 of Delaroche and Bérard | none |
| 11.5 to 11.6 | Monday 23 December 1816, September 1812, November 1819 | none |
| 11.6 to 11.7 | the number 1,354, the Bureau des longitudes, 1822 | none |
| 11.7 to 11.8 | the ratio 1,3748 and the speed 340.889 | none |
| 11.8 to chapter 12 | chapter 12 and Monday 29 May 1815 (last paragraph of 11.8) | none. First paragraph of 12.1: agrees with 11.8 (337.715 against 340.889, gap 3.174, the ratio 1,3748 on the word of Gay-Lussac and Welter, no print gives it, Monday 29 May 1815 is 2864 days before Tuesday 1 April 1823). One difference in the second paragraph of 12.1; see section 10 (item 2). |

Where a join is a step back in time (11.1, 11.2, 11.4 and 11.6; 11.3 also goes back behind 11.1 for one date), the first paragraph of the later section says so with the number of days or years.

## 3. Internal citations removed

- The words "episode", "writer", "script", "step 6", "this stage", "re-read" and the phrases "(item (11.n))", "ledger marks", "(record of the step-6 stage)" became "section", "author", "saved code", "the record", "this book" or were deleted (edit blocks A and B of `assemble.py`; `xref_check.py` fails on each of them in the body and the notes). Ledger ids in the body (`11:L-...`, `11:T-...`) moved to the first note of the line as "Also id, id." (block C).
- "later writers" and "earlier writers" became "authors"; "Part 1" to "Part 4" in 11.2 became "First", "Second", "Third", "Fourth"; "step 5" and "step 1" in 11.6 became "stage 5" and "stage 1"; "step n" elsewhere became "Step n" (a step of a proof of an author).
- The sentences on the earlier source check of step 6, on the frame of the book, on `ch11/img/MANIFEST.md`, on what "the brief asks", on "another agent", on "the frame writes Villejuif" and on a "sentence of the plan" were deleted or reworded. The "G: this sentence of the plan was wrong" sentence of (11.316) was removed; the correction stays (section 7).
- The notes 111-1, 111-4, 111-6, 111-7, 112-2, 114-1, 115-1, 116-6, 117-1, 117-5, 118-5 and 118-6 lost the names `ch10/chapter10.md`, `CH11-FRAME.md`, `LIVES.md`, "the ledger note", "this writer", "the brief" and the frame statements; paths of saved code in backquotes became code tags. Twenty notes had no type; each now ends with "Type D", "Type R" or "Not a claim about the past".
- "theory report 6.7, item 2" (11.3) and "second-hand, from the record, source 3" (11.6, twice) were removed or shortened.
- `xref_check.py` fails on a working name in the body or in a note (EVIDENCE, REPORT, PART, LEDGER, LIVES, PLAN, frame, step n, brief, agent, W2 and the others of its list; the negative tests were run on copies and all fail), on a note without "Type D", "Type R", "Type H" or "Not a claim about the past", and on a glued or unknown LaTeX macro. Quoted text is skipped, and no quotation was moved or changed.

## 4. Numbering

- Equations (11.1) to (11.8) are equations of 11.1, so a section is cited as "section 11.k" or "(§11.k)". The citations of a section in the form "(11.2)" were changed to "(§11.2)": every one in the head and the notation, and 5 in sections 11.3, 11.4 and 11.8. `xref_check.py` lists the 21 citations of (11.1) to (11.8) that remain, and all 21 are equations of 11.1 or the block ranges "(11.1) to (11.13)".
- 164 numbers are anchored (67 with a tag, 130 with a bold label, 33 with both, 97 by a bold label only). The sub-equation tags that the task names are all anchored: (11.41a), (11.91a) to (11.91f), (11.153a) to (11.153c), (11.215a) to (11.215e), (11.265a) to (11.265c), (11.272a), (11.361a) to (11.361g), (11.368a) to (11.368d), (11.370a) to (11.370d), (11.376a) and (11.376b). (11.153a), (11.153b) and (11.153c) had no anchor in the draft; they are bold labels now (`**(11.153a)**`). A bold label that repeated an earlier number became plain text on assembly (0 were needed).
- 22 numbers stand out of order (N5 lists them; `xref_check.py` fails if N5 and the text differ): 11.143, 11.144, 11.145, 11.147, 11.148, 11.150, 11.149, 11.200, 11.202, 11.201, 11.203, 11.209, 11.260, 11.263, 11.266, 11.310, 11.311, 11.312, 11.314, 11.317, 11.370, 11.374. None was renumbered, because the text and the notes cite the numbers.
- The block endpoints in the table of N5 are written without parentheses ("11.1 to 11.39"), because 11.39, 11.89, 11.139, 11.199, 11.259, 11.309, 11.359 and 11.419 are reserved numbers with no anchor. The "Reserved: (11.160) to (11.199)" sentences of 11.4 to 11.7 were deleted for the same reason.
- "(8.197)" and "(8.92)" in the head read as citations of chapter 8, which has no such numbers. The first was a stale pointer to result (11.10) of 11.1 (R = 5.0/0.61 = 8.197) and was deleted; the second is a gap in m/s and is written "(a gap of 8.92 m s$^{-1}$)".
- The flag lines "(11.n) to ..." in the head table of "Results" keep their parentheses; those numbers are anchored.

## 5. Duplicates (9-word shingles; the first full statement stays in the earlier section)

- The definition of the flags H, U and D (four sections gave it in 50 to 55 words each time, and 11.3 in a shorter form) is now in N4 only. Sections 11.3 to 11.7 say "The flags H, U and D (and the word sensitivity) are those of N4." The master text was added to N4 in the end matter.
- The "Not found" and "Not read" sentences of 11.1 to 11.8 (9 sentences) moved to the end matter, one item per section (section 9).
- The runs of shared words that remain are of 9 to 19 words: the template sentences ("The section asks six questions of the prints", "What this book could not settle from the prints", "Words that the record does not support"), quotations of the same print in two sections (Laplace 1822 and 1823, Delaroche and Bérard), and facts told at two places by design (the reading of 17 August 1807 in 11.1 and 11.3). They were left.

## 6. Symbols

`symbol_scan.py` reads every letter of the math of the sections, the problems and the solutions (quotations, figures and comments excluded). A letter must be in N2 (whole chapter) or in a row of N6 for the section where it is used. First run on the raw join: 602 undeclared uses. N6 has 40 rows. Changes made in the text so that one letter has one meaning in a section, each in the edit block of `assemble.py`:

- 11.3: the exponent of the pressure law of the book's relation, $q$, became $\nu$ (the letter $q$ is a component of the velocity in Biot's equations).
- 11.6: the units of amount of gas, $n_1$ and $n_f$, became $\nu_1$ and $\nu_f$ (the letter $n$ is the volume of the vacuum in the letters of the print); `(RT_f)` became `(R\,T_f)` (the scan read `RT` as an abbreviation).
- 11.8: $C_p/C_v$ became $c_{(p)}/c_{(V)}$; $c_V$ and $c_p$ of the ideal gas became $c_{(V)}$ and $c_{(p)}$; the gas constant of item (11.373) became $\mathcal R$ (the letter $R$ is the "rayonnement" in (11.376)); the two waves $f(X-at)+g(X+at)$ became $f_1$ and $f_2$ ($g$ is the gravity); `\text{(print: 1{,}37244)}` became `\text{(print: 1,37244)}` (the braces broke the reading of the line).
- `symbol_scan.py` reads `\mathrm e` and `\rm e` as the upright e (Euler's number), as N1 requires.
- Not changed, and said in N6: $b$, $h$, $c$, $p$ have a second meaning in 11.3, 11.4 and 11.6 (N6 names it); $\alpha$ in 11.3 is the chapter's $\beta$; $H$ has two uses in the print of Laplace (p. 119 and p. 128) and N6 says that the print does not tell whether they are the same.

## 7. Corrections where the frame level text or `units.py` disagreed with a section (the section follows the page image)

1. **Baseline of Delaroche and Bérard (0.7405 m or 0.7580 m).** The page images of *Annales de chimie* 85 give: Table 1 (fold-out facing p. 114) has 0m.7405 for the first air experiment; the text of p. 136 has "sous la pression de 0m.7405" and "1m.0058", with the ratio 1.0058/0.7405 = 1.3583; Table 2 (p. 126) has 0m.7580 for the air rows. The table of p. 429 of the *Journal de physique* 89 (read in 11.6) also has 0.7580. Section 11.4 (result (11.145)) is therefore right with 0.7405; a sentence in 11.4 and the note 114-5 now say that Table 2 and the table of p. 429 have 0.7580. The notes 115-6 (5) and 116-6 (6) already say both values. `units.py` uses 0.7405 and needed no change.
2. **The pressure of Clément and Desormes falls** from 766.5 to 762.889 mm (a depression of 3.611 mm below the barometer after the cooling; it does not rise by 3.611 mm). 11.6 had this. Changed for agreement: N1 rule 6 and the N2 row ("later rise" became "the depression below $P_0$ after the cooling"), the heading of the paragraph in 11.6 ("The direction of the second pressure reading"), and the note 116-6 items (7) to (9).
3. **188 4/7.** The print of Newton 1687 (p. 370) has "188 4/7" seconds, not 188.6. 11.2 had "188 4/7" (188.571 s); the check in `units.py` used 188.6. `units.py` now divides by the exact fraction 1320/7 (the check "N1687 speed 182476 / 188 4/7 = 968") and the status key was renamed.
4. **"d'un cent trente-sixième"** is the spread of the extreme results of the four experiments (1.3647 to 1.3849) and not the gap between theory and observation. 11.7 (result (11.316)) and the note 117-5 (6) say so; the sentence of the plan that took it for the gap was removed.
5. **The 1.3666 and the "1 + 0.4254" of the frame do not reproduce.** With the compression pair of Gay-Lussac and Welter ($P=757$, $P'=757+16.3644$, $P''=757+4.4409$ mm), Poisson's finite form gives 1.37828 (the short form 1.37245); 1.3667 comes only if the factor $P'/P''$ is turned over. Result (11.375) of 11.8 was retitled and no longer names the frame; the sentences on "1 + 0.4254" and in the list of things not settled were deleted. `units.py` had a check "GLW the finite form ... = 1.3666"; it now checks 1.37828 with the roles of the pressures as in Poisson's experiment, and the comment says why.
6. **Relation (7) of Poisson 1823 is on p. 15** (relation (6) is on p. 14). The text of 11.8 had p. 15; the note 118-5 now says it without the frame.
7. **The logarithmic form of (11.265) is exact in Model A only**, and Laplace's form is exact in Model B (note 116-6, item (8)).
8. Where the frame text and an episode disagree, the episode stands (the "mean" of the four experiments excepted; see section 10).

`units.py` after the changes: 335 checks, PASS.

## 8. Checks run (`python -X utf8`, from ROOT)

| Script | Result |
|---|---|
| `code/ch11/units.py` | 335 checks, PASS |
| `code/ch11/ep111_numbers.py` to `ep118_numbers.py` | 98, 132, 111, 126, 72, 84, 66 and 103 checks, each PASS |
| `code/ch11/assemble.py` (plain) | 91 note definitions, 158 edits, identical to the file, PASS |
| `code/ch11/xref_check.py --all` | PASS |
| `code/ch11/symbol_scan.py` | 0 undeclared uses, PASS |
| `code/ch11/problems.py` | 65 checks, PASS |

The scan for glued LaTeX macros lists 55 distinct macros in the math of the chapter and none is glued. Negative tests on copies of the chapter (a working name in the body, in a note, a note without a type, `\gammax`, a citation of a sub-equation with no tag) fail as they must.

## 9. End matter

- N1 to N5 come from the head. N4 now holds the definition of the flags. N5 holds the list of the 22 numbers out of order.
- N6 has 40 rows, one meaning per letter per section.
- "Not found": 8 items, one per section, each with the section in brackets. They merge the "Not found" and "Not read" sentences that left the sections.
- Problems 11.1 to 11.8, four parts each, on the printed numbers of the chapter; Solutions 11.1 to 11.8. `problems.py` recomputes the 65 values and the weekdays and checks that each stands in the text.

## 10. Open items

1. The word "record" (85 uses) stays. In most places it means the documents (as in chapter 12); in about 25 places (for example "as the record gives it", "the record's, not read again", "the record searched 22 volumes") it means the earlier reading of the sources. A reader cannot tell the two. The next editing pass should say "the earlier reading" or name the source in those places.
2. Chapter 12, section 12.1, second paragraph: "The person is Gay-Lussac, who gave Laplace the mean of four experiments". The print of Laplace (1822, p. 268) says that Gay-Lussac and Welter "ont bien voulu me communiquer" four experiments that "m'ont donné pour ce rapport 1,3748". Suggested text: "The person is Gay-Lussac, who with Welter gave Laplace four experiments". The first paragraph of 12.1 already says "Gay-Lussac and Welter".
3. The word "mean" for the four experiments (chapter 10, section 10.9; the head, 11.7 and 11.8 of this chapter; chapter 12): the print says that four experiments gave the ratio 1,3748 and does not use the word "mean". This chapter keeps the word as the earlier chapters have it. If the word is changed, it must change in the four places together.
4. 11.6 points forward to "chapter 15" and "chapter 17" (the gas constant and the first law). Those chapters have no text; the pointers stay as provisional.
5. `xref_check.py` asserts the joins by shared words (section 2). A change of the first or last paragraph of a section needs a change of those words.
6. No agent reports were supplied, so `ch11/AGENT-REPORTS.md` was not written.

## 11. Size

`chapter11.md`: 84 534 words with comments and notes (82 738 without comments). Head and eight sections: 69 780 words (5819, 7328, 8819, 10 838, 7641, 9928, 6800 and 9577 words for 11.1 to 11.8). End matter: 5624 words. Notes: 91 definitions, 7334 words.
