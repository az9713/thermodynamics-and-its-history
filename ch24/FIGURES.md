# Chapter 24: figures, links, layout (stage W4), 2026-12-19

All 21 images of `ch24/img` are used once (17 collected at stage W1b, 4 portraits copied at this stage), in 20 figure blocks, and 3 figures are drawn by this book: 23 blocks in all (Fig. 24.1 to 24.23). `code/ch24/w4_figures.py` inserts the blocks; it asserts that the text without the blocks is the text before, byte for byte, and it asserts that every file of `ch24/img` appears exactly once. Each caption of a page gives the page, the source (archive.org item and leaf, or the Commons file), the maker and date, the rights reading and the caveat of `ch24/img/MANIFEST.md`. Each caption of a drawn figure says that it is drawn by this book from the numbers of (24.k).

## 1 Figures

| Fig. | Files | Placed | Section |
|---|---|---|---|
| 24.1 | `knott-1911-p213-letter-head.jpg`, `knott-1911-p214-finite-being.jpg` | after the number (24.2) | 24.1 |
| 24.2 | `theory-of-heat-1871-p308-being.jpg` | after (24.4) | 24.1 |
| 24.3 | `thomson-peterhouse-dickinson-1869.jpg` (copy, ch23 and ch16) | after (24.6), the pencilled note | 24.1 |
| 24.4 | `nature-9-1874-p442-demons.jpg` | after (24.7) | 24.1 |
| 24.5 | drawn: `f24-shell-marginal-2474.png` | after (24.74) | 24.2 |
| 24.6 | `maxwell-papers-1890-p713-boltzmann.jpg` | after (24.79) | 24.2 |
| 24.7 | `boltzmann-bude-commons.jpg` | before the heading Work | 24.3 |
| 24.8 | `wienber-63-1871-p397-head-p2.jpg` | after (24.122) | 24.3 |
| 24.9 | `wienber-63-1871-p414-trial-form.jpg` | after (24.126) | 24.3 |
| 24.10 | `wienber-63-1871-p418-specific-heats.jpg` | after (24.129) | 24.3 |
| 24.11 | `wienber-63-1871-p679-head-p3.jpg` | after (24.130) | 24.3 |
| 24.12 | `wienber-63-1871-p707-hypothesis.jpg` | after (24.135) | 24.3 |
| 24.13 | `wienber-63-1871-p711-not-yet.jpg` | after (24.139) | 24.3 |
| 24.14 | `clausius-portrait-eth-c1886.jpg` (copy, ch20) | before the heading Work | 24.4 |
| 24.15 | `annalen-143-1871-p211-priority-head.jpg` | after (24.182) | 24.4 |
| 24.16 | `annalen-144-1871-p265-clausius-head.jpg` | after (24.183) | 24.4 |
| 24.17 | `annalen-144-1871-p271-boltzmann-letter.jpg` | after (24.185) | 24.4 |
| 24.18 | drawn: `f24-threelevels-24305.png` | after (24.305) | 24.6 |
| 24.19 | drawn: `f24-device-error-24367.png` | after (24.367) | 24.7 |
| 24.20 | `stefan-1893-commons.jpg` (copy, ch23) | after (24.368), where the print names Stefan | 24.7 |
| 24.21 | `maxwell-frontispiece-life-1882.jpg` (copy, ch22) | before the heading Work | 24.8 |
| 24.22 | `knott-1911-p114-unable-to-understand.jpg` | after (24.422) | 24.8 |
| 24.23 | `nature-8-1873-p438-claim.jpg` | after (24.423) | 24.8 |

Section 24.5 has no figure. No plate of the OEAW or BSB scans is used (none is in the folder). There is no portrait of Tait: `ch23/img/MANIFEST.md` lists no Tait frontispiece and none was found for this chapter, so Tait has no picture in the chapter.

## 2 The four copied portraits

Copied by file copy, with a row each in the section "Files" of `ch24/img/MANIFEST.md` (marked "copy of the file of chapter N, see its manifest line", with the rights text of that manifest): the Maxwell frontispiece (`ch22/img`), the Thomson painting (`ch23/img`, itself a copy of `ch16/img`), the Stefan portrait (`ch23/img`) and the Clausius card (`ch20/img/clausius-portrait-eth-c1886.jpg`, found with Glob). The section "Reused from earlier chapters (by reference)" of the manifest is unchanged.

## 3 The three drawn figures

Drawn with matplotlib 3.9, saved as PNG at 150 dpi in `ch24/fig/`. The numbers are computed in `w4_figures.py` from the formulas of the chapter's programs, and the script asserts each number that the text prints.

- Fig. 24.18, after (24.305): `f_1, f_2, f_3` and `E_3` against time. Formulas of `code/ch24/ep246_threelevels.py` (RK4, step 0.01, 4000 steps, start (0.7, 0.05, 0.25)); asserted: `E_3` from -0.74603 to -0.94041, falling at every step, end (0.58469, 0.28062, 0.13469).
- Fig. 24.5, after (24.74): the density `(n-1)(n kappa-k)^(n-2)/(n kappa)^(n-1)` for n = 2, 3, 4, 10 with kappa = 1, against `e^(-k)` and the discrete count for n = 3, p = 600. Formulas of `code/ch24/ep242_shell.py`; asserted: 0.44334 (count) and 4/9 (formula) at k = kappa. The tail `(1-k/(n kappa))^(n-1)` of (24.74) is not drawn; the figure shows its derivative, the density, which is the quantity of (24.73).
- Fig. 24.19, after (24.367): `|E_1(eps) - E_1(0)|` for eps = 0.4, 0.2, 0.1, 0.05, 0.025 on logarithmic axes. Formulas of `code/ch24/ep247_device.py` section 7 (C = 1.7, h = 0.9, limit -1.710490); asserted: 0.0409, 0.0157, 0.0057, 0.0021, 0.0007. The dashed line of slope 3/2 is a reference through the last point, not a fit.

The drawn figures have a white background, like the page scans.

## 4 Caveats that the reviewers must read

1. Fig. 24.7 (Bude card): the Commons page gives a range of dates, "1870 to 1885"; the picture is not tied to the year 1871 of the section.
2. Fig. 24.14 (Clausius): no date and no sitter name on the card; the identity and the date (about 1886) come from the ETH record. The card is about 15 years after the exchange of 1871.
3. Fig. 24.3 (Thomson) is a painting of 1869 and the note it goes with is undated. Fig. 24.20 (Stefan): maker unknown; the plate of the Almanach was not found. Fig. 24.21 (Maxwell): the death years of the engraver and the photographer were not found; the basis is the print date.
4. Figs. 24.8 to 24.13 (Vienna Academy, `sbaww_63_...`): the grey banner of the Academy runs along the top; the origin and terms of the scan are not stated on the item; the banner overprints the running head on p. 414 (Fig. 24.9).
5. Figs. 24.15 to 24.17 (Annalen) are cropped with Pillow (the neighbouring page and the dark edges removed; the printed text is complete). Fig. 24.4 (Nature 9) is cropped at the foot (191 px, the line "(c) 1874 Nature Publishing Group").
6. Fig. 24.2 (Theory of Heat): a Google scan of a reprint (Greenwood Press, 1970 in the item record); the edition of the copy is not confirmed (the title page leaf 7 is blank); the right margin is clipped. The page is not the page of a copy that was shown to be the first printing.
7. Fig. 24.23 (Nature 8) carries the scanner line "(c) 1873 Nature Publishing Group"; the item field is the Public Domain Mark 1.0.
8. Figs. 24.1, 24.6 and 24.22 are prints of letters and of a paper (type R); the originals were not seen. The page number 713 of Fig. 24.6 is read from the next leaf.
9. **A finding for the main session (the text was not changed).** The image of Knott p. 214 (Fig. 24.1) shows, below Thomson's pencilled note, the line "In an undated letter, which must have been written about this time, Maxwell constructed the following Catechism:" and the first two questions of the Catechism ("Concerning Demons", "Who gave them this name? Thomson.", "What were they by nature? Very small BUT lively beings ..."). The text of 24.1 ((24.12) and note 241-7) cites these lines from "Knott p. 215, machine text" and says that the page image was not opened. The page of the image is p. 214, as the manifest says. The caption of Fig. 24.1 says what the image shows and that section 24.1 does not take the Catechism from this page. A reviewer should decide whether (24.12) and the note should say that the beginning of the Catechism stands on p. 214 and that the page image was opened.

No page of the manifest differed from the image on the leaf: each of the 17 files was viewed at reduced size (the page number and the head text of the manifest were found on each page; the Annalen pages and the Knott p. 214 page were compared line by line with the manifest).

## 5 Links

`code/ch24/add_links.py` links, in the notes, each archive.org identifier and each BSB record (in backticks, or bare as the notes of this chapter write them), first occurrence in each note: 2 links (`paper-doi-10_1038_009441c0` and `bsb10535947`), 11 targets in the list. Each of the 11 targets answered with HTTP 200 on 2026-12-19 (`--check`). The captions of the figures link their archive.org items in the same way (written by `w4_figures.py`). As in chapter 23, no link goes to a page (leaf) of an item (the notes and captions give page and leaf in words) and no link joins a citation of an earlier chapter to that chapter (the chapters are separate files; chapter 23 makes none). The program asserts that it changes no word.

## 6 Layout

`code/ch24/break_wide.py` wrapped 50 display equations that were wider than the text column (width of the equation 834 to 1240 px against a column of 832 px). Each wrap only inserts a line break (`\\`) in place of a spacing command (`\qquad`, `\quad`), at a space inside a `\text{...}`, after an equals sign, before a relation arrow or a plus sign, in a `gathered` block, with the tag kept. The list of the 50 equations is in the program (`SPEC`). `code/ch24/build_html.py` writes `ch24/chapter24.html` (the styling of `code/ch23/build_html.py`, MathJax from `vendor/`). The styling of chapter 23 is dark (background #0f172a); chapters 1 to 23 all use it, and chapter 24 follows it. A switch to a light page is a change of the style block in `build_html.py` only.

## 7 Notes on the programs

- `assemble.py` no longer reproduces `chapter24.md` (it prints "differs from the file"): the file now has the figure blocks, 2 links and the wrapped equations. This is expected, as in chapter 23. Never run `assemble.py --force`.
- The drawn figures use `<img alt="..." src="fig/...png">` (the attribute `alt` first) so that the pattern `<img src="..."` of `xref_check.py` counts only the files of `ch24/img`; `xref_check.py` was not changed.
- Order of the programs: `add_links.py`, `w4_figures.py`, `break_wide.py`, `build_html.py`, `render_check.py` (needs `python -m http.server 8824` from the book root, Playwright and Chrome). A rerun of the first three inserts 0.

## 8 Checks run (W4, 2026-12-19)

- `add_links.py --check`: 11 targets, all 200: PASS. `w4_figures.py`: 21 files of 21 once, 23 blocks: PASS.
- `render_check.py`: col 832, overflow [], merror 0, badimg [], wideblocks 0, nimg 24: PASS. (The first run listed 50 wide equations.)
- `xref_check.py`: figures: 21 placed of 21 in ch24/img; PASS. `symbol_scan.py`: 0 undeclared uses, PASS. `problems.py`: 82 checks, PASS.
- Screenshots of the rendered page (Fig. 24.1, Fig. 24.5, a wrapped equation) were viewed; the three drawn PNG files were viewed.
