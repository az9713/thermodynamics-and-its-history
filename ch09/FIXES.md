# Chapter 9: repair after reviews A and B (2026-12-12)

Reviewed state: commit 4da0c01 (`ch09/chapter09.md`, about 1930 lines). Every edit was found by its text, not by its number; each Old text was checked to occur exactly once before it was replaced. Review A and review B were applied together.
Nothing is committed. `code/ch09/assemble.py --force` was never run; `chapter09.md` was edited in place and not deleted. The line endings (LF) are kept.

**Warning.** Every text fix is in `ch09/chapter09.md` and, for the captions and alt text, in `ch09/FIGURES.md` (the source that `add_figures.py` reads). The episode drafts (`ch09/ep9*.md`) keep the old text. A later `assemble.py --force` would remove all fixes of this file.

## Blocking defects: 9 of 9 fixed

| Id | What changed | Verified against |
|---|---|---|
| A-B1 | The letter e. Euler's number is the upright `\mathrm{e}` in (9.1) (3 displays and the text of 9.1), in `1/\mathrm{e}` (9.5 and the N6 row of 9.5) and in Solution 9.1(d): 7 places. N1 has a new rule 8 that declares it. The italic `e` stays the force of vapour (N2). `symbol_scan.py`: `e` is no longer an operator letter, and a new test fails on an italic `e^` or `1/e` in the math of the sections, problems and solutions. | I put an italic `e^{-1/50}` back into a scratch copy: the scan printed the failure and exit 1. On the repaired chapter: 0 undeclared uses, PASS. `figures.py` asserts the printed form `\mathrm{e}^{-1/50}`. |
| A-B2 | 9.2: the printed 21 per cent is a whole number with the box 0.205 to 0.215; the box contains the 1805 range and lies below the 1801 range by 0.0522. The gap sentence now says that 0.209 lies inside the box, as 9.5 shows. Caption of the atmosphere figure, N4 row and the alt text follow. The figure now draws the box as a pale band round the dashed line (`figures.py`). | `ep92_numbers.py` §E asserts: 0.215 < 0.2672 (lower end of the 1801 range); the box contains 0.2090 to 0.2094; 0.2672 - 0.215 = 0.0522 (71 checks, was 70). `figures.py` asserts the same and the printed sentence (322 assertions). |
| A-B3 | 9.7: the second set has 13 entries because it leaves out alcohol (no sulphur; -1.2 in both sets). With alcohol put back the count is 11 of 14 and three entries differ. Zero is outside the interval for nitrous gas alone among the 13. The head row and the note say "alcohol left out". | `ep97_numbers.py` §E (210 checks, was 192): 13 entries without alcohol; 14 entries with it; 11 equal; the three that differ are nitrous gas +0.4, nitrous oxide +0.2, alcohol -1.2; alcohol is -1.2 in the 12-set and in the 14-set. |
| B-B1 | Fig. 9.1: the Worthington engraving (Commons tag `{{PD-US}}` only) is removed. The Allen painting stays. Lead sentence, caption (the sentences about the pair and about the Wellcome copies are gone), `FIGURES.md` and `img/MANIFEST.md` follow. The file is moved to `~/AppData/Local/Temp/claude/s/ch09/removed/`. | `add_figures.py`: 8 of 8 photographs and scans used (the script fails if a file of `img/` is unused). |
| B-B2 | Fig. 9.3 (Eaglesfield, Popular Science Monthly 1903, `{{PD-US}}` only) is removed with its lead sentence, from the chapter, `FIGURES.md` and the manifest; the file is moved to the same folder. The figures after it are renumbered by `add_figures.py`: 16 figures now (was 17), numbers 1 to 16. The body text names figures only in the lead sentences and captions; no other reference changed. | `add_figures.py` PASS; I checked that a chapter rebuilt from `FIGURES.md` (two blocks cut out and re-inserted in a scratch copy) equals the repaired chapter except for the figure numbers, which `add_figures.py` sets. |
| B-B3 | 9.9: Davy's words of 1811 name Davy, with Henry's introduction "In the year 1811 Davy thus expressed his matured objections to the doctrines of Dalton" and the reference "Phil. Trans. 1811, p. 17, note" (not opened; Henry's page read on the image). Note 99-11 now says "the words of Davy of 1811", Type D at second hand, a judgement in print and not a tie event. | The page image of W. C. Henry p. 96 was read by review B; I did not open it again. The wording is review B's. |
| B-B4 | Head: 9.3 has 90 flags (103 in the chapter); the results table says "the 90 flags of this section". | `ep93_numbers.py` and `units.py`: 90 in §9.3, 103 in all; PASS. |
| B-B5 | Last sentence of 9.10: the question that chapter 8 handed on, heat or motion, is not answered in this chapter; the one document that touches it is Reynolds's report that Dalton's lessons to Joule ended on 18 Apr. 1837 (type H). I dropped the review's closing clause "Chapter 15 takes up Joule's own work", because the sentence before it says that. | `ep910_numbers.py` PASS (65). |
| B-B6 | 20 working-process phrases replaced as in the review ("not opened again for this section", "the record of this section", "the first list of symbols", "fixed before the sections were written", "the lesson of chapters 6 to 8", "a search of the texts of chapters 1 to 8 found", and the rest). The N1 paragraph is now "Letters not used for these quantities". | `xref_check.py` PASS. A search for the 20 old phrases of the review finds 0. One plain statement of the same kind stays in note 94-3 ("the usual date, not opened again (Type H)"); it says what was consulted. |

## Non-blocking: applied

- A-N1 (scale height K): the three values 5.0, 5.2, 5.5 miles are named trial values of this book, not from a table; they are the height RT/(Mg) of dry air (M = 0.02897 kg per mole, g = 9.807, R = 8.314) at 275, 286 and 302 K, and the computation holds for any K. Note 95-7 says so. `ep95_mixing.py` §E asserts the three heights (5.0, 5.2, 5.5 miles with 1 mile = 1609.344 m). Written in words, not in math, so that `symbol_scan.py` stays at 0 undeclared.
- A-N2: 9.5 states once that the share 20.92 per cent is the fraction 0.209 of 9.2.
- A-N3: the row of the zero of heat with all five inputs says that the printed 1000 is a whole number and so has a half unit (`figures.py` asserts the new row).
- B-N1: one sentence at the end of 9.7 names the two later accounts (Thomson 1830 to 1831; Roscoe and Harden 1896) and says that this book decides by no document which gives the path.
- B-N2: the 13 flags of the later sections (8 + 4 + 1) cannot be recomputed from the text; 9.3 now says so instead of saying that they are "in later sections". They stay in `units.py`.
- B-N3: a paragraph at the end of 9.10 (Consequence) lists what the chapter found about its question, in numbers already in the chapter: 1.67 and 1.66 within 1.2 per cent of their mean after 900 minutes (9.200); the cube rule within 3.1 per cent for 3 of 6 gases (9.250); 17 of 17 sums on the plate (9.376).
- B-N4: caption of the right Thomson portrait now states the basis by age: PD-scan tag; a photograph in a catalogue of 1868 of a painting by Gilbert, who died in 1866 (lives report).
- `symbol_scan.py`: the docstring is now a raw string (it printed a SyntaxWarning for `\m`).

## Non-blocking: not applied

- A-N4, A-N5, B-N5: the review says no change.
- A-N6 (20 equation numbers out of order) and B-N9 (renumbering): the numbers follow the blocks of the frame; a renumbering is larger than a repair pass. `xref_check.py` prints them as information.
- B-N6 (about 35 plain statements "was not opened", "OCR; page image not seen"): they state what was consulted; not changed.
- B-N7 (move item 7 of "Not found" to 9.8): not done; the item and 9.8 both say what the page image shows.
- Other "the record" phrases (captions of Figs. 9.10, 9.15, 9.16; "The record found does not support ..." in 9.10) quote an archive record or state a search result; not changed.

## Image licence: N8 (chapter 8, not changed)

Chapter 8 Fig. 8.3 now holds only the HABS photograph of 18 June 1940 (`ch08/img/rumford-woburn-habs-1940.jpg`, Frank O. Branzetti, Historic American Buildings Survey, sheet HABS MASS,9-WOBN,1-3, Library of Congress item ma0803.photos.081352p). I read the live Commons wikitext of the file. Its permission field is **`{{PD-USGov-NPS}}`** (a work of the US federal government, the National Park Service). It carries no `{{PD-US}}`-only warning in the wikitext, but the tag is a United States federal-work tag and not a tag by age. Whether it meets the book's rule (public domain by age or by mark) is the decision of the main session. I did not open the Library of Congress page and I did not change chapter 8.

## Checks (`python -X utf8 -I`, from ROOT)

PASS: `units.py` (583), `ep91_numbers.py` (130), `ep92_numbers.py` (71), `ep93_numbers.py` (119), `ep94_numbers.py` (165), `ep95_mixing.py`, `ep96_absorption.py`, `ep97_numbers.py` (210), `ep98_numbers.py` (113), `ep99_numbers.py` (128), `ep910_numbers.py` (65), `problems.py` (88), `symbol_scan.py` (0 undeclared), `xref_check.py` (130 notes; 20 numbers out of order, information), `figures.py` (322 assertions; `fig-atmosphere.svg` redrawn, the other 8 drawings are byte-identical).

## HTML

Order run: `add_links.py` (0 new), `add_figures.py` (0 new; 16 figures; 8 of 8 photographs and scans used; numbers 1 to 16), `break_wide.py` (0 broken), `build_html.py` (`ch09/chapter09.html`, 413,545 bytes, 870 math items), `render_check.py` (its own server on port 8809, started and stopped by the script; 0 MathJax errors, 0 bad images, 0 wide blocks; 17 images, 16 figures): all PASS.
`assemble.py` was not run.
