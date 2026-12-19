# Chapter 23: figures, links, layout (stage W4), 2026-12-19

All 25 images of `ch23/img` are used once, in 22 figure blocks (Fig. 23.1 to 23.22). `code/ch23/w4_figures.py` inserts the blocks; it changes no word of the text. Each caption gives the page, the source (archive.org item and leaf, BSB canvas, or Commons file), the maker and date, the rights reading and the caveat of `ch23/img/MANIFEST.md`. The Commons, BSB and Google items are named as such.

## 1 Figures

| Fig. | Files | Placed | Section |
|---|---|---|---|
| 23.1 | `loschmidt-almanach-1896-plate.jpg`, `hann-1896-p261-career.jpg` | before the heading Work of section 23.1 | 23.1 |
| 23.2 | `sitzungsber-52-1865-p395-head.jpg` | after the number (23.1) | 23.1 |
| 23.3 | `sitzungsber-52-1865-p408-table-turned.jpg` | after the number (23.13) | 23.1 |
| 23.4 | `kopp-1856-lithograph.jpg` | after the number (23.14) | 23.1 |
| 23.5 | `sitzungsber-52-1865-p404-diameter.jpg` | after the number (23.16) | 23.1 |
| 23.6 | `sitzungsber-52-1865-p405-nobert.jpg` | after the number (23.19) | 23.1 |
| 23.7 | `anzeiger-1865-p163-abstract.jpg` | after the number (23.21) | 23.1 |
| 23.8 | `thomson-peterhouse-dickinson-1869.jpg` | before the heading Work of section 23.3 | 23.3 |
| 23.9 | `nature-1-1870-p551-head.jpg` | after the number (23.121) | 23.3 |
| 23.10 | `nature-1-1870-p553-bounds.jpg` | after the number (23.128) | 23.3 |
| 23.11 | `sitzungsber-61-1870-p367-head.jpg` | after the number (23.182) | 23.4 |
| 23.12 | `sitzungsber-61-1870-p374-table1.jpg` | after the number (23.186) | 23.4 |
| 23.13 | `theory-of-heat-1872-titlepage.jpg`, `theory-of-heat-1872-p294-never-measured.jpg` | after the number (23.193) | 23.4 |
| 23.14 | `life-1882-p383-campbell-letter.jpg`, `life-1882-p384-loschmidt-sentence.jpg` | after the number (23.194) | 23.4 |
| 23.15 | `stefan-1893-commons.jpg` | after the number (23.195) | 23.4 |
| 23.16 | `maxwell-frontispiece-life-1882.jpg` | before the heading Work of section 23.5 | 23.5 |
| 23.17 | `nature-8-1873-p298-head.jpg` | after the number (23.241) | 23.5 |
| 23.18 | `nature-8-1873-p300-tables.jpg` | after the number (23.247) | 23.5 |
| 23.19 | `nature-8-1873-p437-molecules-head.jpg` | after the number (23.302) | 23.6 |
| 23.20 | `nature-8-1873-p441-table-molecular-data.jpg` | after the number (23.307) | 23.6 |
| 23.21 | `boltzmann-1905-p243-the-name.jpg` | after the number (23.423) | 23.8 |
| 23.22 | `boltzmann-1905-p100-maxwell-letter.jpg` | after the number (23.426) | 23.8 |

`sitzungsber-52-1865-p408-table.jpg` is printed sideways on the page. Fig. 23.3 shows `ch23/fig/sitzungsber-52-1865-p408-table-turned.jpg`, the same page turned 90 degrees to the right (made with PIL by `w4_figures.py`; `xref_check.py` counts it for the file in `img/`). The first turn went the wrong way (the table stood on its head); the render was viewed and the turn changed to the right.

## 2 Caveats that the reviewers must read

1. Fig. 23.1 (Loschmidt plate and necrology), Figs. 23.2, 23.3, 23.5, 23.6 (BSB), Figs. 23.13, 23.21, 23.22 (Google scans of books) carry the Google mark. The statement on the BSB pages ("No Known Copyright - Non-Commercial Use Only") is a request and not a licence. The rights reading rests on the maker's death before 1956 and on the print before 1900.
2. The author of the necrology (Fig. 23.1 (2)) is named by a catalogue record, not on the page. The engraver's death year was not found.
3. Fig. 23.7: the running head of the abstract is printed "136" and "163" is written by hand; the day of issue is not printed.
4. Figs. 23.9, 23.10, 23.17, 23.18, 23.19, 23.20 (*Nature*) carry a scanner line "(c) 18xx Nature Publishing Group"; the item field is the Public Domain Mark 1.0. Table III of Fig. 23.18 prints oxygen 500 and carbonic acid 430, not the 560 and 379 of the discourse.
5. Figs. 23.11 and 23.12 carry a grey banner of the Academy (origin and terms of the scan not stated on the item).
6. Fig. 23.13: the catalogue record says reprint of 1970; the printed title page is of 1872.
7. Fig. 23.15 (Stefan) is a Commons file of a copy of the engraving; the maker is unknown. Fig. 23.4 (Kopp) has its identity from the facsimile signature only. Fig. 23.8 (Thomson 1869) and Fig. 23.16 (Maxwell) are reused files (chapter 16 and chapter 22). Fig. 23.8 is the picture nearest to 1870 that was found, not a picture of 1870.
8. Figs. 23.14, 23.21 and 23.22 are prints (type R) of a letter and of two speeches; Fig. 23.22 is a translation and the page gives no date for the letter.
9. No portrait of Stoney (no file passes the rules) and no page of Phil. Mag. (4) 36 or of the Report of the British Association for 1873 (CC BY-NC): text only.

## 3 Links

`code/ch23/add_links.py` links each archive.org identifier and each BSB record in backticks, first occurrence in each note: 18 links, 13 targets. Each target answered with HTTP 200 on 2026-12-19 (`--check`). No link goes to a page (leaf) of an item: the viewer index of a leaf is not always the leaf (ch22 needed a table of 60 indexes), and the notes give page and leaf in words.

## 4 Layout

`code/ch23/break_wide.py` wrapped one display equation that was wider than the text column (23.185, by a break after the first comma). `code/ch23/build_html.py` writes `ch23/chapter23.html` (dark, MathJax from `vendor/`).

## 5 Checks run (W4, 2026-12-19)

- `render_check.py`: col 832, overflow [], merror 0, badimg [], wideblocks 0, nimg 25: PASS.
- `xref_check.py`: figures: 25 placed of 25 in ch23/img; PASS.
- `symbol_scan.py`: 0 undeclared uses, PASS. `problems.py`: 52 checks, PASS.
- Two screenshots of the rendered page (Figs. 23.1 and 23.3) were viewed.
