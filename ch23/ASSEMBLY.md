# Assembly of chapter 23 (stage W3), 2026-12-19

Product: `ch23/chapter23.md`. A plain count with the HTML comments removed gives 46,358 words in all: the head 2,132; the eight sections 5,458, 3,471, 3,648, 4,311, 5,580, 4,428, 2,150 and 4,470 words; the end matter 4,075; the 63 notes 6,635. The text has 63 notes, 122 numbered results (23.1 to 23.428 in blocks of 60 per section; 17 carry a `\tag`), 25 images in `ch23/img` that stage W4 places.

## 1. Order of work

1. `code/ch23/assemble.py` reads the head from `ch23/CH23-FRAME.md` (from "## Chapter 23." to "# Part 2.") and the sections from `ch23/ep231.md` to `ch23/ep238.md`. It applies 13 generic edits (each asserts its count) and no other change. The generic rewrite changes "episode" to "section" and "script" to "program" outside quotations, moves the program names (`code/ch23/...`) and the ledger ids (`23:L23-n`, `23:M23-n`, `23:V23-n`) into HTML comments, and writes Euler's number as `\mathrm{e}`.
2. `chapter23.md` was made by one plain run with `--kept FILE`; the file did not exist before it. `--force` was never used. The hand-written end matter (N1 to N6, Not found, Problems, Solutions) stands between the two END MATTER markers and is kept from the file. Never rerun `assemble.py --force`: the repairs of stages W4, V and R are made in `chapter23.md`.
3. `xref_check.py`, `symbol_scan.py` and `problems.py` were made from the chapter 22 versions. `xref_check.py` checks anchors and citations (no number of chapter 24 or later is cited), the type letter of each note, working words in the body and in the notes, the translations of 63 non-English quotations, the sentences that deny a tie, the joins 0 to 8, three claims about chapter 22, the spelling of the birthplace and the figures. `symbol_scan.py` finds 0 undeclared symbols (N2 for the chapter, N6 for the letters that a section changes). `problems.py` recomputes 52 values and the weekdays of the Problems.
4. The frame, `BRIEF.md`, `img/MANIFEST.md` and the files of other chapters were not changed. No report of an earlier agent exists for this chapter, so there is no `AGENT-REPORTS.md`.

## 2. Corrections made at assembly

Made in the section drafts and in the frame before the assembly (each is a change of text, not of a number unless named):

- 23.1: "(23.7)" is "(23.6)" in three places (the ratio $3\sqrt2/4$ stands in (23.6)). The chair of Loschmidt is stated by the two pages of Boltzmann (p. 228 "Professor der Physik", p. 237 "physikalischen Chemie") and neither is chosen. The drafts' words "record", "frame of", "brief of step 6" and "the loschmidt report" are removed or reworded. The German quotations of the notes that had no translation have one.
- 23.5: $N^{-1/3}$ for $N = 19\times10^{18}$ is 37.48 tenth-metres, not 37.47 (the check in `ep235_maxwell.py` is 37.48 now). 23.6: the speed of ammonia is 637.6 m/s, not 637.8 (`ep236_bradford.py` checks 637.6). 23.6: the cited number (23.313) is (23.301).
- 23.7 and 23.8: the words "records", "search result" and "earlier reading" are reworded; two German quotations have a translation; two notes have a type letter (type H and SEC; type R and SEC).
- 23.8: Loschmidt's birth day is read from the image of p. 234 of Boltzmann ("am 15. März 1821 zu Putschirn bei Karlsbad"). The day of Hann p. 258 (machine text only; the village is spelled "Puschirn" there) is not used. 15 March 1821 to 8 July 1895 is 74 years and 115 days.
- The head: the table of results gives the true ranges of the eight blocks; the sentence on the discourse of September 1873 and the name of 1899 is added to the question of the chapter; "decision D1" and "decision D6", the lives report, the ledger words and "this task" are removed; the age at death comes from the footnote of p. 228 ("im 74. Lebensjahre") and the birth day of p. 234.
- N3 (values that conflict) was rewritten from the sections: the reprint of 1890 prints oxygen 560 and carbonic acid 430, the discourse 560 and 379, the paper of 14 August 500 and 430; the factors 1.050, 1.263 and 1.041 of eq. (6) replace the draft's "5, 26 and 4 per cent"; the draft's row "arrival in Vienna 1841 against 1842" is removed (no section states it); the draft's "earlier reading 29 October 1895" is written as what it is: the name is in the speech of 5 November 1899 and not in the speech of 29 October 1895.
- The frame's join table says that 23.8 comes "26 years after the abstract"; the sections say 34 years after the abstract of 12 October 1865 (12442 days) and 26 years after the discourse of 25 September 1873 (9537 days).
- N1 rule 9 states that the chapter writes "first" only as "the first print that this book found" and in quotations. N2 has the rows $n_0$, $p$, $p_0$, $T$, $T_0$, $k_B$, $m_1$, $m_2$ that the sections use. N5 lists the three numbers out of order: 23.246, 23.303 and 23.304. N6 has 23 rows, for 23.1, 23.2, 23.3, 23.4, 23.5 and 23.6.
- Problems 23.1 to 23.8, four parts each, with solutions that `problems.py` recomputes. The problems use only numbers and dates that the sections print.

## 3. Figures

Not placed. Stage W4 places the 25 images of `ch23/img` and writes `ch23/FIGURES.md`.

## 4. Left open, and points for the reviewers

The gaps of stage W2 stay in the text and in "Not found" (8 groups). The main ones: the method of the abstract's 866 Billionen and the author of the abstract (23.1); the text of the notice of correction of *Nature* 8 p. 336 and the input that gives Table IV (23.5); how the mass $4.6\times10^{-24}$ g and the number $19\times10^{18}$ were found (23.5); the pressure of the 1,859 m/s and the computation of the diameters of the Table of Molecular Data (23.6); the original of Maxwell's undated letter to Loschmidt (23.8). Read as machine text only, and said so in the text: the day of the discourse at Bradford (the Report of the Association, licence CC BY-NC); the birth day of Loschmidt and the spelling "Puschirn" (Hann p. 258); the text of the *Handbuch der Physik* (1896); the pages of the reprint of 1890.

Decisions for the user (each can be reversed): the chair of Loschmidt is not stated as fact; the portrait of Stefan is the file of the *Almanach* of 1893 from Commons; Stoney has no portrait; the table of the 115 specific volumes is not printed (only the rows used); the two numbers of one page of 1873 ($19\times10^{18}$ in the text, $6.9\times10^{18}$ in the table) are stated and not corrected.

Checks (2026-12-19): `xref_check.py` PASS, `symbol_scan.py` PASS (0 undeclared), `problems.py` PASS (52 checks), the eight `ep23k_*.py` programs and `units.py` PASS. A plain rerun of `assemble.py --kept` prints "identical to the file" and PASS until stage W4 changes the file.
