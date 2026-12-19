# Chapter 22: figures, links, layout (stage W4), 2026-12-19

Scripts: `code/ch22/w4_figures.py`, `add_links.py`, `check_links.py`, `break_wide.py`, `build_html.py`, `render_check.py`. Order of the run: w4_figures, add_links, check_links, break_wide, build_html, render_check. All of them change `chapter22.md` only by inserting figures, links and line breaks of display equations; a second run of each changes nothing.

## 1 Figures

The chapter has 17 figure blocks, Fig. 22.1 to 22.17, with the 22 images of `ch22/img/`, each once; the caption of each carries the caveat of `img/MANIFEST.md` (source item and leaf, maker, date, rights reading). `xref_check.py` prints "figures: 22 placed of 22". There are no drawn plots, so there is no `ch22/fig/` folder. All images were opened at W1b (contact sheet and heads read letter by letter); at W4 one gallery was looked at in the rendered page (Fig. 22.10) and every image loads (render_check: 0 bad images).

| Fig. | Files | Placed after | Section |
|---|---|---|---|
| 22.1 | maxwell-frontispiece-life-1882, life-1882-titlepage | the Situation, before "Work" | 22.1 |
| 22.2 | sci-papers-1-1890-p377-part1-head | (22.2) | 22.1 |
| 22.3 | stokes-memoir-1907-p8-maxwell-letter-head | (22.5) | 22.1 |
| 22.4 | sci-papers-1-1890-p380-prop4 | (22.14) | 22.1 |
| 22.5 | phil-mag-20-1860-p21-part2-head | (22.66a) | 22.2 |
| 22.6 | stokes-1850-pendulums-head | (22.187a) | 22.4 |
| 22.7 | stokes-memoir-1907-p10-friction-independent-of-pressure | (22.191a) | 22.4 |
| 22.8 | phil-trans-156-1866-p249-bakerian-head, p251-apparatus | (22.241) | 22.5 |
| 22.9 | sci-papers-2-1890-plate-ix-apparatus | (22.241a) | 22.5 |
| 22.10 | life-1882-p341-cay-letter-thomson-problem, thomson-portrait-1852 | (22.243) | 22.5 |
| 22.11 | life-1882-p318-stoker | (22.244) | 22.5 |
| 22.12 | phil-trans-156-1866-p263-values, sci-papers-2-1890-errata-leahy | (22.303) | 22.6 |
| 22.13 | phil-trans-156-1866-p266-tables | (22.306) | 22.6 |
| 22.14 | annalen-115-1862-p1-clausius-head | (22.361) | 22.7 |
| 22.15 | clausius-1865 | (22.361a) | 22.7 |
| 22.16 | life-1882-p335-campbell-letter-head, p336-clausius-sentence | (22.367) | 22.7 |
| 22.17 | phil-trans-157-1867-p49-head | (22.421) | 22.8 |

## 2 Caveats that the reviewers must read

1. The reprint of 1890 stands for the first printing of Part I (Figs. 22.2 and 22.4) and of the plate (Fig. 22.9): the images of the first printing are CC BY-NC. The captions say so.
2. Figs. 22.3 and 22.7 are a print of 1907 of a letter of 1859 whose manuscript was not seen (type R); the print is after 1900, so the rights reading rests on the death years of the writer, the editor and Stokes (all before 1956).
3. Fig. 22.5 is a Google scan ("Digitized by Google" mark; the note of Google is a request and not a licence; the item carries the Public Domain Mark 1.0).
4. Fig. 22.10 (2) and Fig. 22.15 are reused files (chapter 19 and chapters 17 and 18). The date of the Thomson photograph, "[1852]", is in brackets in the print. The identity and the date of the Clausius photograph are those of the library entry.
5. Fig. 22.11 is an account of 1882 (type R); the page gives no month and no year.
6. Fig. 22.12 (1): the printed 1112.8 is 0.9115 of the 1220.83 that the printed diameter gives; Fig. 22.12 (2) is the erratum of the editor of 1890, which the first printing of 1866 does not have.
7. Figs. 22.1 and 22.14 and the scans of the Philosophical Transactions have black margins, a library stamp or show-through; the captions name them.
8. The item of Poggendorff's *Annalen* 125 (1865), the Report of the Aberdeen meeting and the Phil. Mag. of 1860 (vol. 19) have no image in the chapter.

## 3 Links

`add_links.py` links (a) the identifier of an archive.org item that a note names in backticks to `https://archive.org/details/ID` (18 items; the first occurrence in each note), and (b) each leaf number that a note gives (59 rules; 73 distinct (item, leaf) pairs) to `https://archive.org/details/ID/page/nN`. N is the viewer index, not the leaf: the differences leaf minus N found by MD5 comparison of the two page images are 0 for the Phil. Trans. 156 and 157, Phil. Mag. 20 and Annalen 1862; 1 for the two volumes of the *Scientific Papers*; 3 for the Memoir of Stokes and Phil. Mag. 19; 5 for the Life; 7 and 9 for the two Reports of the British Association. `check_links.py` asserts all of it against archive.org: the 18 items exist with a title; the TABLE is right; every archive.org link in the notes is built by a rule and every rule has its link. It prints "73 (item, leaf) page links and 91 distinct link targets checked PASS".

Not linked: the notes that cite a source without an archive.org identifier (Phil. Mag. vol. 19 pages are linked; the Report of the Oxford meeting is linked by leaf; Poggendorff's *Annalen* 125 leaves 66 and 86 and the Boston copy of the *Scientific Papers* (leaf 457) are not, because the note does not give an item that was read on its page image). The check of the printed page number of each leaf is the offset that the note names ("leaf = page + k"); the pairs of printed page and leaf that the notes give all fit their offset (checked by a one-time script on 2026-12-19, not kept).

## 4 Layout

`build_html.py` builds `ch22/chapter22.html` (dark theme, MathJax from `vendor/`; 2,946 math items). MathJax of `vendor/` has no `boldsymbol` extension (it autoloads and fails): the 10 uses of `\boldsymbol\Omega` in `chapter22.md` are written `\mathbf\Omega`; `ep223.md` and `assemble.py` hold the old form (never rerun `assemble.py --force`). `render_check.py` found 4 display equations wider than the column of 832 pixels (870 to 1,071 pixels): tags 22.122, 22.122a, 22.301c and 22.481. `break_wide.py` puts each in a `gathered` block with one line break in place of a spacing command or at a sign; no symbol or number changes. After it: 0 wide equations, 0 MathJax errors, 0 bad images, 0 wide blocks, 22 images; render_check prints PASS.

## 5 Checks run (W4, 2026-12-19)

`xref_check.py` PASS (22 of 22 images placed, 17 captions), `symbol_scan.py` PASS (0 undeclared), `problems.py` PASS (60 checks), `check_links.py` PASS, `render_check.py` PASS. The local server on port 8800 was started by this session (PID 40288) and is stopped by that PID.
