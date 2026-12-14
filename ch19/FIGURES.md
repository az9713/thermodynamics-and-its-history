# Chapter 19: figures, links, layout (stage W4)

Scripts: `code/ch19/figures.py`, `add_figures.py`, `add_links.py`, `check_links.py`, `break_wide.py`, `build_html.py`, `render_check.py`.
Order of the run: add_links, add_figures, break_wide, build_html, render_check. Each script is idempotent.

## 1 Figures

The chapter has 14 figures after W4: the 9 blocks of W3 (12 images from `ch19/img/`) and 5 plots from `ch19/fig/`.
`add_figures.py` numbers all figures by order of appearance. It asserts that each of the 12 files of `ch19/img/` and each of the 5 files of `ch19/fig/` stands in exactly one `<img src>`.

| New | Old (W3) | Id | File | Section |
|---|---|---|---|---|
| 19.1 | none | fig-timeline | fig/fig-timeline.svg | head of the chapter |
| 19.2 | 19.1 | img-rankine | img/rankine-portrait-1881-frontispiece.jpg | 19.1 |
| 19.3 | 19.2 | img-patent-1416 | img/patent-abridgment-1873-p182-no1416-napier-rankine.jpg | 19.2 |
| 19.4 | 19.3 | img-patent-2547 | img/thomson-patents-list-1910-p1275-no2547.jpg | 19.2 |
| 19.5 | 19.4 | img-manual-pages | img/rankine-manual-1859-p362-fig105-stirling.jpg and p370-fig107 | 19.2 |
| 19.6 | none | fig-cycle | fig/fig-cycle.svg | 19.3, after (19.128) |
| 19.7 | 19.5 | img-hirn | img/hirn-portrait-c1880-rijksmuseum.jpg | 19.4 |
| 19.8 | none | fig-hirn-cases | fig/fig-hirn-cases.svg | 19.4 |
| 19.9 | 19.6 | img-clausius | img/clausius-portrait-schafgans-commons.jpg and clausius-portrait-psm-1888.jpg | 19.5 |
| 19.10 | none | fig-clausius-pambour | fig/fig-clausius-pambour.svg | 19.6 |
| 19.11 | 19.7 | img-hirn-1858-title | img/hirn-recherches-1858-titlepage.jpg (a half-title: the caption says so; the file name is kept) | 19.7 |
| 19.12 | 19.8 | img-hirn-1858-p138 | img/hirn-recherches-1858-p138-commission-report.jpg | 19.7 |
| 19.13 | 19.9 | img-institution-p115 | img/institution-engineers-scotland-1858-p115-discussion.jpg | 19.8 |
| 19.14 | none | fig-admiral-thetis | fig/fig-admiral-thetis.svg | 19.10 |

The text outside the captions cites only the plotted figures (Fig. 19.1, 19.6, 19.8, 19.10, 19.14); those lead sentences are numbered by the script. No text cites an old W3 number.

## 2 The plots

`figures.py` draws them in the dark palette of ch18 (SVG, text as paths). Each number is a number printed in the chapter. The script asserts weekdays, day counts and arithmetic before it draws.

- fig-timeline: 14 dated documents, 4 Feb 1850 to 22 Sep 1859. Asserts the weekdays and the counts 441, 1445, 461, 330, 110 (22 Mar to 10 Jul 1857, and 10 Jul to 28 Oct 1857) and 540. Two points of 1856 have a month and no day; they are open circles at mid-month. The point of 31 March 1858 is dated by the place of the minute in the volume, not by p. 115; the caption of Fig. 19.1 says so (the SVG is not redrawn, and the script `figures.py` is not named in the caption).
- fig-cycle: the four corner points of art. 44 (V and P from (19.127), (19.128)); asserts 32.25, 707,445.36, 171,484.75 and 0.2424. The paper prints no point of BC and DA, so those two are dashed straight lines on log-log axes. The caption says so. The figure does not show the area of the cycle.
- fig-clausius-pambour: the two tables of Clausius 1856 (nine rows, six rows). Asserts every difference and percentage. The crossing at V = 0.84 is a straight line between two rows and is computed by the book.
- fig-hirn-cases: printed delta q against printed q0 - q1 for the seven cases (they differ in 1C and 3A), and the quotients F/delta q (270.8 to 314.0; 193.7 and 319.1 with the other number), against the band 424 to 432.
- fig-admiral-thetis: printed, recomputed and observed mean effective pressures. Asserts the means and the differences of 0.53 and 0.71 per cent.

## 3 Links

`add_links.py` links the archive.org source in each note to the item and page: 111 links in 78 of the 98 notes. A link is `https://archive.org/details/ID/page/nN`.

Rule found: N is the index of the viewer, not the leaf number of the page-number file. N differs from the leaf by 1 to about 7 where the viewer hides leaf 0 or plate leaves (Phil. Trans. 144: N = leaf - 1; Thomson 1910 vol. 1: N = leaf - 7). `check_links.py` finds N for each (item, printed page) by comparing the image of `page/nN` with the image of the leaf, at a width that both forms serve, and asserts that `add_links.TABLE` equals the result. Items without a page-number file (Google scans) take N from the object order of the djvu file and the printed number read on the page image. Montages of pp. vi, xxx, 300 and 405 of the Manual, xxii of the Memoir, vi, vii, 79 of Pambour 1839, i and ii of the obituary, 180, 195, 200 of Trans. RSE 20, and 1 and 115 of the Institution volume were read by eye.

Not linked (no archive.org item known): the index volumes, *Fortschritte der Physik*, and the Helmholtz report of note 196-3.

Problem in ch18 (not changed by this stage): `code/ch18/add_links.py` uses `/page/n{leaf}`. For items where N differs from the leaf (the two above, and probably others), the links of ch18 point to a neighbouring page. This was not checked for every ch18 rule. Run the method of `check_links.py` on ch18 to find the wrong ones.

## 4 Layout

`break_wide.py` wraps 1 display equation in `gathered`: (19.132), 878 pixels against the column of 832. It changes only line breaks. After it, 0 wide blocks.

## 5 Checks run

- `render_check.py`: 0 wide, 0 MathJax errors, 0 bad images, 17 images; PASS.
- `xref_check.py`, `symbol_scan.py` (0 undeclared uses), `problems.py` (80 checks): PASS.
- No BOM and LF endings in all files written.
- Repair after the reviews (2026-12-14, see `FIXES.md`): captions of Fig. 19.1, 19.9 and 19.11 changed in `chapter19.md` and in `add_figures.py` (Fig. 19.1 only); `add_figures.py` inserts nothing a second time.

## 6 Doubts left

- The dashed lines of fig-cycle are not the curves of the paper.
- The 1856 points of fig-timeline are drawn at mid-month by choice.
- 20 notes have no link (see section 3).
