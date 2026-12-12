# Assembly of chapter 8 (stage W3)

Output: `ch08/chapter08.md` (52,319 words with end matter, notes and comments; 24 `\tag` equations, 68 anchored numbers, 150 notes).
Built by `code/ch08/assemble.py` from `ep81.md` to `ep89.md` (`ep81.md` holds the chapter head). Every edit is one (old, new) pair with an asserted match count (46 edit calls). The end matter between the START/END markers is hand-written and is kept on each run. Never run `assemble.py --force`.
Build order: the first build wrote the file with a stub end matter; N1 to N5 came from the head of `ep81.md`. N6, Not found, Problems and Solutions were then written once with a one-time Python patch, and three later edits were made in place and in `assemble.py` together (tie ids, the Crawford sentence of the head, the `x` of N6). `assemble.py` now reports "identical to the file". Do not delete `chapter08.md`: the end matter exists only there. The drafts `ep81.md` to `ep89.md`, `CH08-FRAME.md`, `BRIEF.md` and chapters 1 to 7 were not changed.

## Scripts (all print PASS, run from the book root with `python -X utf8`)

| Script | Checks |
|---|---|
| `code/ch08/assemble.py` | all edits match; every `\tag` (24) and every note id (150) of the drafts is kept (`\tag{8.203c}` is kept as `\tag{8.203b}`); no note id twice; the file is identical to the assembly |
| `code/ch08/xref_check.py` | 68 anchors; 171 citations; 150 notes defined and used; no working name in the body (quotations are skipped: 225 lines hold quoted text) or in the notes; every note has "Type D", "Type R", "Type H" or "Not a claim about the past"; a line with an odd number of straight quotes fails; no number out of order. Tested on six planted copies: a working name in a note, a note without a type letter, "agent" and "frame" in the body, "(8.7)" as a section pointer and an unused note each fail; "the agent of the step" inside a quotation passes |
| `code/ch08/symbol_scan.py` | every math letter is declared in N2 or in an N6 row; 0 undeclared |
| `code/ch08/problems.py` | 60 numbers of the Solutions recomputed and found in the text |
| `code/ch08/units.py` (434 checks), `ep81_numbers.py` (33), `ep82_numbers.py` (131), `ep82_sympy.py` (22), `ep83_numbers.py` (86), `ep84_numbers.py` (85), `ep85_davy.py`, `ep86_engagement.py`, `ep87_numbers.py` (185), `ep88_numbers.py` (52), `ep89_numbers.py` (158), `ep89_sympy.py` (31) | all PASS again after the assembly |

The working-name patterns of `xref_check.py` found 155 failing lines in the first raw join of the nine drafts (before any edit) (the words "episode", "re-opened", "re-read", "the chapter list", `code/ch08/...py` in notes, "Design 3.6", "SymPy script", "earlier reading"). The assembled chapter has 0.

## Resolutions

1. **Candle-black (FIX in N3).** The page image of p. 95 shows 55 7/8 minutes for the naked instrument and 36 1/8 for the blackened one; 36 1/8 stands on pp. 95, 99 and 100. The computation of pp. 99 and 100 uses 55 1/2 as the naked time. §8.7 (note 87-12) already said that a reading of the OCR text gave 36 1/4 against 55 1/2 and that the image shows 36 1/8 against 55 7/8. N3 now has one bullet with both naked times and the number that is used. §8.1 and §8.2 hold no candle-black figure (§8.2 has Crawford's wax candles only), so no other place changes.
2. **The 1797 sentence (FIX).** The quotation with "an agent whose existence is not yet clearly demonstrated" is back in the body of (8.1). The text paraphrase that stood there is gone. Note 81-8 says that the sentence is quoted in §8.1 and keeps the print details (the colon after "powder", the comma after "gunpowder, depends", the small capitals). `xref_check.py` skips quoted text, so "agent" inside a quotation is not a working name.
3. **Grimaux p. 334 and Cuvier (checked, no edit).** No section says that Cuvier signed the letter of thanks. (8.334) says that the signer is on the page before, which was not opened; (8.336) and the Not found list say so. "Cuvier" stands once, in Grimaux's list of nine men of the salon (§8.8), with the remark that the word "alors" ties that list to 1805.
4. **Joule's reading of Davy (FIX).** It is not in the Not found list. Joule p. 62 prints a description of Davy's experiment ("two pieces of ice rubbed in the vacuum of an air-pump"); it joins Experiments II and III of the essay, which are two separate experiments (essay pp. 18 to 20). N3 (Text) says so. The Not found list of §8.9 has the real gaps: Joule's source, the first earlier print, the *Elements* pp. 95 and 78 to 79 on an image, and others.
5. **Tags and labels of §8.5 and §8.6 (FIX).** One scheme for the chapter, written in N5: a bold label opens a numbered claim; a display of the same number carries the same `\tag`; a letter after a number is a variant display. §8.5 had (8.203a) and (8.203c) with no (8.203b); (8.203c) is now (8.203b) (the number was cited nowhere else in the drafts). §8.6 and §8.5 labels without a display ((8.200), (8.202), (8.204), (8.205), (8.230), (8.232), (8.234)) stay bold labels.
6. **The "doubts" of 1799 (FIX).** "I cannot help entertaining doubts" concerns heat as a fluid that passes from body to body; "as I do not conceive it to be sufficiently proved" concerns the supposition that heat is a substance (p. 192). §8.3, §8.4 and note 84-1 had this. The head (the paragraph on what the chapter does not say) and note 80-7 now say it too, and N3 (Text) has it. No sentence says that the doubts are about heat as motion.
7. **37 lb 7 oz and 181920 grains (checked, no edit).** The head table of units, N3, §8.2 (8.38) and Solution 8.2 read the same: 181920 grains is 31 lb 7 oz, and 37 lb 7 oz is 216480 grains; the chain uses 181920.
8. **Join 0 (FIX).** `ch07/chapter07.md` exists and was read (§7.8 and §7.9 and the last paragraph). The head ("From chapter 7") and the Situation of §8.1 now give: the decree of arrest of 24 Nov. 1793, a Sunday under the calendar rule that §7.9 states as an [assumption], with the print of Grimaux at "14 novembre"; the execution of 8 May 1794 (a Thursday), 165 days later; the arrest of Marie-Anne on 14 June 1794 and her release on 17 Aug. 1794; the statement that chapter 7 did not read the pages of Grimaux after p. 322. Three statements of the working text were wrong against chapter 7 and are corrected: the sentence of the *Traité* is "nous ne sommes pas même obligés de supposer que le calorique soit une matière réelle" (tome 1 pp. 5 to 6), not "n'est pas ... une matière réelle"; Crawford's 4.7490 is the table of the second edition (1788) and chapter 7 reports "87 to 1" and 4.7490 without calling one a correction; the caveat on "simple" is the statement of p. 194, not a quotation of the word "provisional". Note 81-1 cites §7.9, not a draft file. The head also cites §4.7 (the note of p. 145, type R) for 33,000, §5.3 for the marriage of 1771, and chapter 6 for the plates and the translation of Kirwan (Grimaux, type H); "Not used" no longer lists chapter 6.
9. **Section pointers (FIX).** "Episode" is "section" (also "this episode", "the next episode"); "episode 8.k" is "§8.k"; the list of the head reads "- §8.k:". "(8.8)", "(8.9)" and "in 8.9" in §8.7 and §8.8 are "§8.8" and "§8.9". The results table of the head has the real blocks: (8.1) to (8.4), (8.30) to (8.41), (8.100) to (8.104), (8.140) to (8.146), (8.200) to (8.205), (8.230) to (8.234), (8.260) to (8.269), (8.330) to (8.336), (8.360) to (8.368). The reserved blocks of the frame are not in the chapter. N5 lists the blocks as used. "(5.31)" in §8.2 read as an equation of chapter 5; it is now "the printed 5.31".
10. **Code in the notes (FIX).** The backticked names `code/ch08/...py` in notes became "the saved code" with an HTML code comment that holds the file and the part. "SymPy script" is "SymPy check"; "saved script" is "saved code".
11. **Internal words (FIX).** "re-opened", "re-read" and "not re-read" are "opened again", "read again", "not read again"; "read in the earlier work on the chapter" is "read earlier"; "the chapter list of this book" (note 89-19) is "the outline of this book"; "an earlier reading of the text gave 24 Oct. 1807" (§8.8) is "a reading of the OCR text gave 24 Oct. 1807"; "Design 3.6 rule 6" (N4) is "The four methods for a bound"; N1 lost "if a writer needs them" and "the first list of symbols"; N3 lost "an earlier summary" and "50.45 in an earlier computation". The notes of §8.5 to §8.6 write the tie events as 8:T-7.n (15 places; chapter 6 writes 6:T-8.n). The part number 7 comes from my working record of the lives report; if it is wrong, change one line of `assemble.py` (the `gsub` for `8:T`).
12. **Type letters.** All 150 notes carry one; no note needed a new one.
13. **Duplicates.** The head notation (N1 to N4) moved once to the end matter. No bold label is repeated (0 made plain). The 1797 sentence stood once in the body and once in note 81-8; it now stands once in each, with a pointer.
14. **Notation.** N2 is the head table. N6 is new (ten rows for §8.2 to §8.7): the letters that the sections add, with the section of each. N1 says that $m$, $T$, $W$, $J$, $t$, $\delta$, $N$, $\mu$ have no meaning of their own in N2 and that N6 lists a local use.
15. **Problems.** Nine problems, one for each section, with Solutions; 60 numbers are recomputed by `problems.py`.

## Joins (the Consequence of one section read against the Situation of the next)

| Join | What carries it | Day counts |
|---|---|---|
| ch07 §7.9 to the head and §8.1 | the question of the chapter; table of 33; decree of arrest 24 Nov. 1793; execution 8 May 1794 | 796 days to the gift (computed in §8.1) |
| §8.1 to §8.2 | one author, one question: the sentence of 1797 and the paper of 25 Jan. 1798 | 266 days |
| §8.2 to §8.3 | the heat count of Experiment 3 and the question of p. 98 | none |
| §8.3 to §8.4 | two dates and one author: 25 Jan. 1798 and 2 May 1799; §8.4 begins in 1785 and the winter of 1787 (an order of the text that differs from the order of the dates) | 462 days |
| §8.4 to §8.5 | a letter of April 1798 (known from Beddoes, 1799): a chronology exception that §8.5 states | 66 and 95 days after 25 Jan. 1798 |
| §8.5 to §8.6 | Davy and the Royal Institution; no contact of Rumford and Davy before 1801 | as in §8.6 |
| §8.6 to §8.7 | Rumford leaves England on 9 May 1802; the next document is the register of 11 March 1803; Davy's letter of 1804 | as in §8.7 |
| §8.7 to §8.8 | the weeks of 1804 and Rumford's letter to his daughter of marriage (§8.8) | as in §8.7 (the letter of 22 Jan. 1804) |
| §8.8 to §8.9 | two dates only (the deaths of 1814 and 1836); §8.9 begins with Davy in 1800, before §8.8 ends | as in §8.9 |
| §8.9 to chapter 9 | the design of this book (Davy among the persons; Joule and Dalton, type H) | none |

The day counts are computed in the section scripts, which all print PASS.

## Not found

The list is in the end matter of `chapter08.md` (ten items, with the sections in brackets). It is built from the "not found" statements of the nine sections and of their notes. "Joule's reading of Davy" is not in it (resolution 4).

## Doubts that I leave to the owner

- **Texts read as OCR only.** The dates of birth and death of Rumford, Davy and Marie-Anne; Davy's marriage (p. 434); Ellis pp. 541 to 544 and p. 621; Guizot p. 423; the *Elements* p. 95 and pp. 78 to 79; John Davy pp. 44 to 66 and 81 to 83; the income and minutes of Bence Jones. No page image was opened at assembly.
- **John Davy's two dates for the essays** ("early in 1799" and "twenty months later" than December 1797) cannot both be exact. The chapter shows both and chooses neither.
- **The 55 1/2 of p. 100.** The report of §8.1 and §8.2 says that p. 100 was not checked for 55 1/2; the text of §8.7 cites pp. 99 and 100 on the image. N3 gives both naked times and does not choose.
- **The sums of 26.58 pounds and the printed 948 and 188060** lie outside their data bounds (N4). The chapter shows them as printed and does not correct them.
- **The calendar rule of §7.9.** 24 Nov. 1793 as a Sunday depends on a rule that chapter 7 marks [assumption]; the head and §8.1 repeat the mark.
- **The tie-event ids** 8:T-7.n (resolution 11).
- **Chapter 9.** The hand-over (§8.9, Not found item 10) rests on the outline of the book; no plan of chapter 9 was read.
- **Chapter 7 in the working tree.** `ch07/chapter07.md` and `code/ch07/*` show as modified in `git status`; this stage did not change them. Join 0 follows the text of `chapter07.md` as it stood at assembly.
