# Assembly of chapter 5 (stage W3)

Output: `ch05/chapter05.md` (about 67,000 words, 37 `\tag` equations, 115 anchored numbers, 89 notes).
Built by `code/ch05/assemble.py` from `ep51.md` to `ep57.md`. Every edit is one (old, new) pair with an asserted match count. The end matter between the START/END markers is hand-written and is kept on each run. Never run `assemble.py --force`.

## Scripts (all print PASS, run from the book root)

| Script | Checks |
|---|---|
| `code/ch05/assemble.py` | all edits match; every `\tag` and note id of the drafts is kept; no note id twice |
| `code/ch05/xref_check.py` | 115 anchors; 264 citations; (1.k) to (4.k) exist in their chapter files; 89 notes defined and used; no internal word in the body |
| `code/ch05/symbol_scan.py` | every math letter is declared in N2 or in an N6 row; 0 undeclared |
| `code/ch05/problems.py` | 60 numbers of the Solutions recomputed and found in the text |
| `code/ch05/units.py`, `ep5{1..7}_numbers.py`, `ep51/52/54/55/56_sympy.py` | rerun from the book root; all PASS |

## Resolutions

1. **Chapter 4 cited by episode number (FIX).** `ch04/chapter04.md` is final (committed, render check PASS), so the text cites its equations: (4.236), (4.237), (4.238), (4.244), and its sections §4.6, §4.8, §4.11. The head and note 51-1 no longer name ch04 episodes, `CH04-PLAN.md` or `CH04-FRAME.md`. Chapter 4 does not use 1801.5 as a reading; chapter 5 now says that.
2. **Le Régent witness claim (FIX).** §5.6 note: "Le Régent" is listed in the record and not shown on a page image. The text states it as the record's listing, and the OCR error is called an OCR error.
3. **Joins written without the neighbour.** Each join now names what the neighbour section holds: 5.1 to 5.2, 5.3 to 5.4, 5.5 to 5.6, 5.6 to 5.7 (two dates only: 1778 and 1774), 5.7 to chapter 6 (a design of this book, not a text). Every bare "5.k" section pointer is "§5.k"; a bare "(5.k)" with k from 1 to 7 is an equation of §5.1.
4. **Method (d) against method (b).** The spread of Cavendish's trials is method (b) in both the head and §5.1.
5. **Table 3 count.** The frame said "four entries" and listed five numbers (673, 755, 154, 811, 891). The text says five and lists them.
6. **Symbol clashes with N2.** In §5.5, Cavendish's T (thermometer) becomes $\nu$ (17 uses); Priestley's readings b and a become $z_0$ (18) and $z_1$ (13); in §5.4 the pair (x, y) becomes $(x_1, x_2)$. N6 lists every added letter by section.
7. **$\phi$ in §5.5.** Rule 9 of N1 reads $\phi$ as the fall of the volume of the mixture. The page does not say what the 4 1/2 counts; the text says so and states that this is a convention of the book.
8. **Internal words.** Removed from body and notes: "agent", "stage", "step 6", "frame", "plan", "report" (as an internal file), tie ids (T-n), `[units.py §n]` (now code comments), "Episode 5.k" (now "§5.k"). Notes keep source and ledger ids, as ch04 does.
9. **Duplicates.** Head notation (N1 to N4) is moved to the end matter once. A scan of the body found no repeated paragraph.
10. **Equation numbers** are not renumbered. N5 lists the 40 numbers that stand out of order.

## Not found (also in the chapter, section "Not found")

The record does not hold: a tie of Cavendish with Black, Hales, Lavoisier or Priestley before 1766; the second fixed-air trial inputs on p. 150; the cause of the five Table 3 entries; the *Opuscules* chapter V, month of print and Béraud, Lomonosov, Beccaria texts; the smallest weight of Lavoisier's balance; the days of Priestley in Paris in October 1774; Lavoisier's answer to Scheele's letter of 30 September 1774; any text of chapter 6.

## Doubts left for the owner

- Reading of $\phi$ (item 7) is a convention. Change N1 rule 9 if you want another reading.
- The Problems and Solutions (5.1 to 5.8) are new text. Their data are printed values; check that the choice of problems suits the chapter.
- N6 meanings were written from the section texts, not from the author's pages; a reader should confirm $c$, $k$, $s$, $r$ in §5.2 and §5.5.
- `ch05/chapter05.md` now holds hand-written end matter. Do not delete it to rebuild.
