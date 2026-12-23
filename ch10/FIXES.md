# Chapter 10: repair after reviews A and B (2026-12-12)

Reviewed state: the working copy after commit 767efdb (`ch10/chapter10.md`, 1423 lines). Every edit was found by its text, not by its number; each Old text was checked to occur exactly once before it was replaced. Review A and review B were applied together. Nothing is committed. `code/ch10/assemble.py --force` was never run. Line endings (LF) are kept.

**How `assemble.py` stays PASS.** I applied the same text changes to the drafts `ch10/ep101.md` to `ep109.md` (19 replacements) and changed 4 asserted edits in `code/ch10/assemble.py` whose output had held the old wording (the sentence of 10.9 about the table of 1814, note 106-5, note 107-3 and note 109-4; the draft note 106-5 keeps its old text and its edit now gives "image seen."). I built the chapter into a scratch file with `assemble.py --to`: all 23 repaired texts are in the build. `assemble.py` prints PASS. Its line "differs from the file" is the existing state (links, figures and the hand-written end matter are not in the build; the new rows of N6 and the new wording of N1 are in the hand-written end matter).

## Blocking defects: 8 of 8 fixed

| Id | What changed | Verified against |
|---|---|---|
| A-B1 | 10.3: "the computed 1064.8 is 9.0 per cent below the print 1170 (1064.8/1170 = 0.910)" and "the computed 1250 for ammonia is 6.0 per cent below the print 1330 (1250/1330 = 0.940)". The script already asserted this base (lines 77 and 78); it did not change. | 1064.8/1170 = 0.910; 1250/1330 = 0.940 |
| A-B2 | 10.3 step 8: the bound is taken on the printed inputs 250 and 120: 250/2 - 120 is between 4.25 and 5.75, 3.4 to 4.6 per cent of 125. `ep103_numbers.py` §C: `bound(lambda h, b: h / 2 - b, ["250", "120"])` asserts (4.25, 5.75), and a new assertion gives (3.4, 4.6) per cent (81 checks, was 80). | corners 249.5/250.5 and 119.5/120.5 |
| A-B3 | 10.9 test (a): 23 bodies, with barium, strontium, aluminium and silicium, pp. 134 to 152. `ep109_numbers.py`: `bodies23`, 23, 23 and 23 + 4 = 27 (the 4 + 5 + 10 + 8 of 10.7). | 10.7 and the record of the memoir (4 + 5 + 10 + 8 = 27) |
| B-B1 | 10.1: "un atôme de l'un s'unit à un atôme de l'autre" in the quotation of p. 209. The record has "atôme" twice at p. 209 (word count of the memoir); note 101-18 already spelled it so. Lines that name the searched word "atome" in quotation marks stay. | record, review B page image |
| B-B2 | First sentences of 10.6: "§10.5 ended on the last paragraph of the essay and on the finding that no reply to the essay is found ... whom the essay names in two footnotes (p. 65 and p. 71) and in the text of p. 70". 10.2 and note 102-6: the reading of Davy of 21 Feb. 1811 is met in 10.4, not 10.5. | 10.4 Situation (footnote of p. 65, reading of 21 Feb. 1811); 10.5 names Davy in the footnotes of p. 65 and p. 71 and in the text of p. 70 |
| B-B3 | 10.7: one sentence after the list of the 3 comparisons: the tolerance is set by this book for each comparison and is not the half-unit; by the half-unit method the fluorium line agrees (see the fluorium paragraph below) and only arsenic is a real difference. Head row: "3 comparisons over the code tolerance" (review A, N1; the wrong word "flags" is gone). | 10.7 fluorium paragraph: 10.012 against 10 inside the half-unit |
| B-B4 | Six working-process phrases replaced as in the review ("seen at the first reading of the source", "The first list was", "a second reading ... made for this chapter", notes 106-5, 107-3, 109-4). `xref_check.py` now fails on "first reading", "second reading", "first list", "not opened again", "open the scan again" and "made for this chapter" in the body and in the notes. | Run on the old chapter (`git show HEAD:ch10/chapter10.md` in a scratch file): 10 failures that cover the six places and the stray comma; 0 on the repaired chapter. |
| B-B5 | 10.4: "of the other metals. Those" (stray comma and full stop). `xref_check.py` fails on a stray `,.`, `;.` or `:.` in the body (quotations are masked first). | same run |

## Non-blocking: applied

- A-N1: see B-B3 (head row and 10.7).
- A-N3: 10.7, after the table of Davy against Avogadro: "For potassium the bound of the ratio of 75 to 74 is 1.0000 to 1.0272, so the value 1 touches the bound at one corner (both numbers at 74.5)." Computed: 74.5/74.5 and 75.5/73.5.
- A-N4: 10.5: "If all the molecules of oxygen are identical, each molecule of oxygen therefore has to give two parts".
- A-N6: N6 has two new rows: n_X (§10.3, as in (10.90)) and p (§10.4, as in (10.144)); N1 rule 2 now says that p also occurs in (10.144). `symbol_scan.py`: 0 undeclared uses.
- Found while applying A-N6, not in a review: the sentence before (10.144) said "the pressure is two thirds of the number of molecules per unit volume times the mean energy", but (10.144) is p V = (2/3) n E_tr and N2 gives n as the number in V. The sentence now reads "the product of the pressure and the volume V is two thirds of the number n of molecules in V times the mean energy of translation of one molecule". The algebra check of `ep104_numbers.py` is unchanged (PASS).
- B-N1: the label of test (e) now says "(the usual name; the essay says "notre hypothèse")".
- B-N2: the hand-on to chapter 11 states what chapter 11 does with Gay-Lussac: it does not treat Avogadro or Plana; Gay-Lussac is one of its two core persons, with his expansion of a gas into an empty vessel (1807) and the ratio of the two specific heats that he measured with Welter (from the entry of chapter 11 in the list of chapters, subject to change).

## Non-blocking: not applied

- A-N2 (the chapter numbers 20 and 22 for the later proof): the list of chapters is "accepted subject to future changes", and the rule of the plan allows "proved in chapter n" only when the chapter text fixes it. The three places stay as they are. Main session: decide when the list is final.
- A-N5: the review says no change.
- A-N8 and B-N4 (4 equation numbers out of order; `ep10*` scripts need `python -X utf8` without `-I`): information; `HANDOFF.md` is for the main session. The scripts `ep101` to `ep105` import `ep10_lib`, so they must run without `-I`.
- B-N3 (chapter 9 line 1233 says "at the Institut" for the reading of 31 Dec. 1808; chapter 10 says the Société philomathique): another chapter's file, not edited. The main session should change one word in chapter 9.
- B-N5 (page images of notes 101-4, 101-5, 101-6, 102-4, 109-1, 109-2): needs the download of 6 sources; not cheap. The notes are labelled correctly.
- B-N6 (recount of the 31 and 19 dated events in note 100-3): not recounted.
- B-N2, second part (Plana "read the manuscript" against the letter of 29 Oct. 1816): not checked; no page image of the letter was opened.

## Checks (`python -X utf8`, from ROOT, without `-I`)

PASS: `units.py`, `ep101_numbers.py` (169), `ep102_numbers.py` (49), `ep103_numbers.py` (81), `ep104_numbers.py` (73), `ep105_numbers.py` (95), `ep106_numbers.py` (108), `ep107_numbers.py` (145), `ep108_numbers.py` (87), `ep109_numbers.py` (73), `ch10_modern_masses.py`, `problems.py` (71), `symbol_scan.py` (0 undeclared), `xref_check.py` (80 notes; 4 numbers out of order, information), `figures.py` (267), `assemble.py` (without `--force`). `ch10_copy_step6.py` was not run.

## HTML

Order run: `add_links.py` (0 new), `add_figures.py` (0 new; 19 figures; 13 of 13 photographs and scans used), `break_wide.py` (0 broken), `build_html.py` (`ch10/chapter10.html`, 354,236 bytes, 391 math items), `render_check.py` on a server started by me on port 8810 (`RENDER_PORT=8810`; I stopped only the process that listened on that port; 0 MathJax errors, 0 bad images, 0 wide blocks; 21 images, 19 figures): all PASS.
