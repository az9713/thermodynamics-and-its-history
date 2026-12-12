# Assembly of chapter 6 (stage W3)

Output: `ch06/chapter06.md` (75,385 words with end matter and notes; 56,179 words in the nine sections; 39 `\tag` equations, 142 anchored numbers, 170 notes).
Built by `code/ch06/assemble.py` from `ep61.md` to `ep69.md` (`ep61.md` holds the chapter head). Every edit is one (old, new) pair with an asserted match count (294 applications). The end matter between the START/END markers is hand-written and is kept on each run. Never run `assemble.py --force`.
Build order: the first build wrote the file with a stub end matter. I deleted that file (my own output, not a draft), built again, then wrote N5, N6, Not found, Problems and Solutions once with a one-time Python patch. Do not delete `chapter06.md` now: the end matter exists only there.

## Scripts (all print PASS, run from the book root with `python -X utf8`)

| Script | Checks |
|---|---|
| `code/ch06/assemble.py` | all 294 edits match; every `\tag` and every note id of the drafts is kept; no note id twice |
| `code/ch06/xref_check.py` | 142 anchors; 339 citations; (1.k) to (5.k) exist in their chapter files (8, 0, 0, 2, 4 citations); 170 notes defined and used; no working name in body or notes; every note has "Type D", "Type R", "Type H" or "Not a claim about the past". Tested with a copy that has "EVIDENCE.md" in a note and a note without a type letter: it fails on both |
| `code/ch06/symbol_scan.py` | every math letter is declared in N2 or in an N6 row; 0 undeclared |
| `code/ch06/problems.py` | 78 numbers of the Solutions recomputed and found in the text |
| `code/ch06/units.py` (398 checks), `ep61_numbers.py` (69), `ep61_sympy.py` (21), `ep62_numbers.py` (98), `ep62_sympy.py` (18), `ep63_numbers.py` (111), `ep64_numbers.py` (75), `ep65_table.py`, `ep66_letters.py`, `ep67_numbers.py` (132), `ep68_cavendish1785.py` (122), `ep69_numbers.py` (121), `ep69_sympy.py` (9) | rerun after the assembly; all PASS |

The working-name patterns of `xref_check.py` find 221 hits in the bodies and 256 in the notes of the nine drafts, and 31 of 170 notes without a type letter. The assembled chapter has 0, 0 and 0.

## Resolutions

1. **Warltire's first name (FIX).** The page (Priestley 1781, Appendix, p. \*395, IMG) has "John". Note 61-2 now says only that the page gives "John"; the working text had "Thomas Warltire", and "Thomas" stands nowhere in the chapter.
2. **The letter of 12 April 1784 (FIX).** The page heading of Muirhead 1846 p. 52 is "MR. WATT TO SIR JOSEPH BANKS". Note 62-4 is rewritten: the letter with Watt's reasons for the withdrawal is to Banks; the letter of the same day to De Luc (p. 51) is a different letter and stands in §6.6. §6.2 and §6.6 now agree.
3. **The bound of §6.9 (FIX).** The working text had a bound of ±0.005 grain per line, with "3.99 and 4.01 million times" and "168 and 200 times". Pages 147 and 148 print whole grains. The N4 row for §6.9 now has the bound of (6.258), 4.01 grains, and the multiples 4978 and 5006 of §6.9. The wrong numbers stand nowhere.
4. **Joins written without the neighbour (FIX).** Each join was read against the next section. See the table below. The join of §6.4 to §6.5 was rewritten: the old text said that "the end of §6.5 follows §6.4 in the text, but §6.4 begins before 15 Jan. 1784"; it now gives the order by time (205 days from 24 June 1783 to the reading of 15 Jan. 1784) and the order by matter.
5. **Chapter 5 cited by working file (FIX).** The head and note 61-1 no longer name `CH04-PLAN.md` or `ch05/ep57.md`. They cite §5.7, last paragraph, and §4.6, §4.8, (4.237), (4.238). The four limits of §6.1 are the four statements of the last paragraph of §5.7 (no "oxygène"; no contact of Cavendish and Lavoisier in 1766 to 1780; no document joins Cavendish's apparatus to Lavoisier's prediction; the link is a design of this book). "Four names for one air" is now "a set of printed names", as in §5.7.
6. **Pages against the working text (kept as the drafts have them).** The draft writers read the page images and corrected the working text in these places, and the assembly keeps the page: .035 and 2.388 by Cavendish's own rule (the exact model has .0358; N3 shows both); the 60 days are on pp. 126 to 128; Watt's "61,5" and "3988" are on p. 350 and are truncations; p. 382 has 1/120 of the phlogisticated air let up, not of the original air; "5 3/5" and "14 grains" are this book's reductions; Muirhead's "renounced any lucrative views" is Muirhead's sentence; p. 399 shows no year; p. 474 has Lavoisier's "ne laisse rien à désirer" about Monge; p. 86 shows "un quart".
7. **Symbols.** N1 rule 1 said that $W$, $p$, $h$, $s$, $x$, $y$, $m$, $w$ are "not used"; the sections use them. The rule now says that they have no meaning for the whole chapter, and N6 gives each use for its section. $\ell$ is added to the chapter 5 row of N2 (it is the loss of weight of chapter 5). N6 lists every added letter by section (0 undeclared).
8. **Equation numbers.** Not renumbered. N5 lists the 31 numbers that stand out of order. The label "(6.269 to 6.271)" is now three bold labels, so each number is anchored once. The head table of results has the real blocks (6.250 to 6.271 for §6.9, and so on).
9. **Section pointers.** "Episode 6.k", "section 6.k" and the bare "6.k" in lists are now "§6.k". "This episode" is "this section". A bare "(6.k)" with k from 1 to 9 is an equation of §6.1 (19 citations; all are equations of §6.1).
10. **Internal words removed from body and notes.** "frame", "plan", "agent" (also "Watt agent", "Cavendish agent", "lives agent"), "this writer", "writer of this episode", "report of the Lavoisier sources", "lives sheet", "ledger row", "EVIDENCE.md REPORT 11.3", "decision n of the plan", "Part n", "step 5", "step 6", `CH04-PLAN.md`, `ch05-lavoisier.md`, `ch05/ep57.md`, "check script of the report", "chapter list".11. **Evidence ids and tie ids.** Evidence ids such as `6:L-S6-7` stay in notes, as in chapter 4. The working sheet numbers "lives 8.n" and "tie 8.n" are written `6:T-8.n` (chapter 6, tie event 8.n), in notes only. `[units.py §n]` markers are now `<!-- code: code/ch06/units.py §n -->` comments, as in chapters 1 to 5.
12. **Type letters.** 31 notes had none; each now has "Type D", "Type R" or "Type H", or "Not a claim about the past" (61-1, 67-23, 67-24, 60-5). The type was taken from the kind of source the note names, not from a new reading of the page.
13. **Duplicates.** The head notation (N1 to N4) is moved once to the end matter. Two verbatim quotations stood twice: Cavendish's "foregoing experiments" sentence (§6.1 and (6.142) of §6.5) and Blagden's "principal instrument" sentence ((6.82) of §6.3 and (6.172) of §6.6). The second place of each now points to the first. A scan found no other repeated sentence of more than 90 characters.
14. **Cavendish's loss and the globe.** The head N4 row gives 1/5 grain against 24705 grains of water (8.10 × 10⁻⁶), the note-book reading; Problem 6.1 uses the printed 24,000 grains. Both numbers stand in the text with their sources.

## Joins

| Join | What carries it | Day counts checked |
|---|---|---|
| ch05 §5.7 to the head and §6.1 | the question of the chapter; four limits; the intervals 2377, 2172, 1781 and 6457 days; age 52 y 3 m 5 d | as in §5.7 |
| §6.1 to §6.2 | a date, not a document: Watt's letter of 26 April 1783 | 100 and 42 days |
| §6.2 to §6.3 | two dates: 23 June (withdrawal) and 24 June 1783 | 1 day |
| §6.3 to §6.4 | Blagden's "at least two months" and the Histoire's "peu de temps après" | |
| §6.4 to §6.5 | by time the paper of 15 Jan. 1784; by matter §6.7 | 205 days |
| §6.5 to §6.6 | 1 December 1783, before the reading | 45 days |
| §6.6 to §6.7 | the footnote of p. 468 | |
| §6.7 to §6.8 | Blagden, Secretary since 5 May 1784; the paper of 2 June 1785 | 407 days |
| §6.8 to §6.9 | Berthollet; Essonnes, 26 to 27 Oct. 1788 | 1177, 1101, 1067 days |
| §6.9 to chapter 7 | the memoir of 18 June 1783; the hand-over is a design of this book | 6 days |

`ch05/chapter05.md` was read and not edited. It is under repair: if its last paragraph changes, compare the join 0 text (head, "From chapter 5"; §6.1, Situation; note 61-1) and rerun `xref_check.py`.

## Not found

The chapter has the list (section "Not found", 10 items).

## Doubts left for the owner

- `code/ch06/units.py` line 702: the label says 0.1498 and the check passes only by a tolerance of 0.0005 around 0.1500. The text uses 0.1500. I did not edit `units.py` (it is not a file of this stage).
- The Essonnes date (26 or 27 Oct. 1788) is open; N3 shows both, with the weekdays.
- The three readings A, B and C of the 135 grains stay open; none is chosen.
- The leaf offsets of Muirhead (+141 at pp. 20 to 52, +142 at p. 73) and of Wilson (+21 and +24) vary by page. N3 says: test each page.
- De Luc's "Jeudi dernier" of 12 May gives 6 May; Banks and the print give 29 April. Both are kept.
- Rozier pp. 452 to 453 and Muirhead pp. 71 to 72 carry the label IMG from an earlier reading; the draft writers did not open them again.
- N6 meanings were written from the section texts. Confirm $W$ and $M$ in §6.1, $D$ and $P$ (§6.1 against §6.8), and $g$, $h$, $s$, $w$, $x$ in §6.7.
- The Problems and Solutions (6.1 to 6.9) are new text. Their data are printed values or stated assumptions of the sections; check that the choice suits the chapter. In Problem 6.3 the computed $\theta_o$ is 0.86866223, the printed 0.86866273: the difference is in the text and in N3.
- The titles and the date of chapter 7 and chapter 9 in the last paragraph of §6.9 are from `CHAPTER-LIST.md`. Check them if that list changes.
