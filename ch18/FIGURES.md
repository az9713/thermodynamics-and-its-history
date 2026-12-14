# Figures, links and HTML of chapter 18 (stage W4), 2026-12-13

Files: `code/ch18/figures.py`, `add_figures.py`, `add_links.py`, `break_wide.py`, `build_html.py`, `render_check.py`; output `ch18/fig/*.svg` (4 files) and `ch18/chapter18.html`. Run order: `add_links`, `add_figures`, `break_wide`, `build_html`, `render_check` (port 8800). Each script is idempotent. The only changes to `chapter18.md` are: 76 links inserted in 32 notes, 4 plotted figures with their lead sentences, the renumbering of the figure captions, and line breaks in 8 display equations (below).

## 1. Figures: 20 in all (37 images and 4 plots)

The 16 figures with the 37 images of `ch18/img/` were placed by `code/ch18/assemble.py` (W3) and are not inserted again. `add_figures.py` adds only the 4 plotted figures, numbers all figures by order of appearance, and fails unless every file of `ch18/img/` (37 files) and of `ch18/fig/` (4 files) is used exactly once in an `<img src>`. The caption of the statue of Hirn ("It is a statue and not a likeness of Hirn from life") and the caveat of the Zurich print of 1865 ("public domain by age is not confirmed") are asserted by the script and were not changed.

| Fig. | Section | File or images | Old number (W3) |
|---|---|---|---|
| 18.1 | head | `fig/fig-timeline.svg` (plot) | new |
| 18.2 | 18.1 | 4 portraits of Thomson | 18.1 |
| 18.3 | 18.1 | Thomson 1851 p. 261 | 18.2 |
| 18.4 | 18.3 | 6 portraits of Joule | 18.3 |
| 18.5 | 18.4 | Part I head | 18.4 |
| 18.6 | 18.4 | Part II head, Plates III and IV | 18.5 |
| 18.7 | 18.4 | Part III head, Part IV head | 18.6 |
| 18.8 | 18.4 | `fig/fig-part4-law.svg` (plot) | new |
| 18.9 | 18.4 | `fig/fig-zeros.svg` (plot) | new |
| 18.10 | 18.4 | `fig/fig-table349.svg` (plot) | new |
| 18.11 | 18.5 | Rankine (3 images) | 18.7 |
| 18.12 | 18.5 | Glasgow (2 images) | 18.8 |
| 18.13 | 18.7 | Clausius 1854 p. 481 and 1850 p. 368 | 18.9 |
| 18.14 | 18.8 | Helmholtz (5 images) | 18.10 |
| 18.15 | 18.8 | *Phil. Mag.* 1856 pp. 385 and 463 | 18.11 |
| 18.16 | 18.9 | Zurich Polytechnikum, 1865 | 18.12 |
| 18.17 | 18.9 | Hirn, statue at Colmar | 18.13 |
| 18.18 | 18.10 | Clausius 1865 portrait and p. 353 | 18.14 |
| 18.19 | 18.10 | Clausius 1865 p. 400 | 18.15 |
| 18.20 | 18.10 | Tait, c. 1870 | 18.16 |

The text of the chapter has no reference to a figure number outside the captions (searched), so the renumbering changes no sentence. `ASSEMBLY.md` section 6 (W3) still lists the old numbers; it was not changed.

## 2. The four plots (`code/ch18/figures.py`)

Every number drawn is a number printed in `chapter18.md`; the script asserts the arithmetic (weekdays, the day counts 102, 53 and 27, the means 289.68, 289.33 and 288.82, the differences of (18.187) and (18.201), the theoretical column of p. 587 to within .015, 1/.003665 = 272.851, 1/.00367 = 272.48, 1/.00365343 = 273.72).

- `fig-timeline.svg` (Fig. 18.1): 22 dated documents, 15 Dec 1851 to 4 Sep 1865. Dates are from the head and the section heads. The number 12 of volume 93 of the *Annalen* has no date of issue in the notes and is left off.
- `fig-part4-law.svg` (Fig. 18.8, after (18.195)): the tables of p. 587 of Part IV (air at 4 temperatures, carbonic acid at 6) with the two curves. The unit of the vertical axis is "the quantity of the table"; the pages read do not state it, so the caption does not name it.
- `fig-zeros.svg` (Fig. 18.9, after (18.198)): nine values of the zero, 272.48 to 274.6. The band 273.7 +/- 0.3 uses the width .3 that (18.201) takes for "two- or three-tenths of a degree"; this is the book's reading and the caption says so. The caption says that the nine numbers are not one quantity (18.198).
- `fig-table349.svg` (Fig. 18.10, after (18.201)): the eight rows of the last column of p. 349, the sum rule of (18.187) and the second calculation of p. 350 (18.189).

## 3. Links (`code/ch18/add_links.py`)

76 links in 32 of the 64 notes. A rule is (note, exact text, archive.org identifier, leaf). The leaf is read from `ID_page_numbers.json` of the item (fetched 13 Dec 2026) and the link is `/page/nLEAF`. The leaf rules of the notes agree with the files for: Edinburgh 20 (p. 565 = leaf 607), Edinburgh 21 (p. 123 = leaf 147), Edinburgh 23 (p. 157 = leaf 197), *Phil. Mag.* vol. 5, 30 and 31 (+14), *Phil. Trans.* 143, 144, 150 and 152 (leaves 375, 351, 371, 655 as in `img/MANIFEST.md`), Annalen 93 and 125 (leaf 0 is the first page), 116 and 120. Identifiers found by the archive search of 13 Dec 2026 and checked by title and volume: `transactionsofro21royal` (p. 123 = leaf 147, so it is the volume of the note), `londonedinburghd05lond` (ser. 4 vol. 5), `londonedinburg4251863lond` (vol. 25), the issue `..._1851-1852_3_42` of *Proc. RSE* 3 (pp. 90 to 141), `abhandlungenber00claugoog` (Abhandlung IV, p. 127 = leaf 152, opened on the image).

Not linked, or linked to the item and not to a page: Thompson vol. 1 pp. 232 and 308 (no number in the file; item link); Reynolds, Knott and Clausius 1867 (items without a page file); *Phil. Mag.* vol. 25 (item). Not linked: *Trans. RSE* 20 part II (p. 297, 1851), *Phil. Mag.* ser. 4 vol. 7 and 9, *Annalen* 79 and 121, the *Journal de l'Ecole polytechnique*, *Mathematical and Physical Papers* vol. 3, Weyrauch's source of 1887, the *Cosmos* (the notes say that the book did not open them).

Two disagreements found while checking, in notes that this stage may not change:
1. Note 188-6 gives "image n382" (vol. 1 p. 349) and "image n720" (vol. 2 p. 1275) of the viewer. On the page images, p. 349 of vol. 1 (the patent footnote) is leaf 389 and p. 1275 of vol. 2 (Appendix C, list of patents) is leaf 727. The links use 389 and 727. The text of the note about the patent is right; only the image indexes differ.
2. Note 188-3 says that for pp. 309 and 310 of vol. 1 the page is the leaf number minus 37. The page-number file gives leaf 349 for p. 309 (minus 40), and the offset of leaf 389 = p. 349 was confirmed on the image as 40. The link for p. 309 uses leaf 349.

## 4. Layout (`code/ch18/break_wide.py`)

The first render found 8 display equations wider than the 832-pixel column: (18.241), (18.246), (18.301), (18.302), (18.304), (18.312), (18.374), (18.392). Each was put into `gathered` with `\\` at an existing separator; no symbol or number was changed (the diff against the W3 file shows only these 8 equations, the captions and the notes). `render_check.py`: 0 wide equations, 0 MathJax errors, 0 bad images, 0 wide blocks, 41 images (37 + 4), PASS.

## 5. Checks run after W4

`xref_check.py --wide --all` PASS; `symbol_scan.py` PASS (0 undeclared); `problems.py` PASS (80 checks). `assemble.py` was not rerun: its plain rerun now differs from the file by the W4 changes, as for chapters 16 and 17, and it must never be run with `--force`.

## 6. Doubts left

- Fig. 18.16 (Zurich print): licence tag is the uploader's; the artist's death date was not found, and a print dated 1865 makes a death after 1955 require an age above 105 years, so the caption says public domain by age (repair of review B).
- Fig. 18.17 (Hirn): a statue; the date 1894 is from visit.alsace ("inaugurated just four years after Hirn's death, in 1894"), read in the repair of review B; the caption keeps "a statue and not a likeness of Hirn from life".
- Fig. 18.4: the portrait of Joule by Collier (1882) is under copyright until 2035 in a term of life plus 100 years (caption kept).
- The links were not opened one by one in a browser: each identifier was checked by the metadata API and each leaf by the page-number file, and 4 pages were opened on the image (Thompson vol. 1 leaves 389 and 382, vol. 2 leaf 727, Abhandlung IV leaf 152).
- The *Phil. Mag.* vol. 4 and vol. 11 items carry the licence CC BY-NC. The links point to them; the book reproduces no image of them.
