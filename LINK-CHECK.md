# LINK-CHECK — archive.org page links of chapters 1 to 17 (2026-12-14)

Tool: `code/check_links_all.py` (from `code/ch18/check_links.py`). Run from ROOT: `python -X utf8 -I code/check_links_all.py [NN ...] [--list] [--table]`.
Exit code 1 when a link is wrong. Cache: `~/AppData/Local/Temp/claude/s/links/` (page images as MD5, page-number files). Every archive id is checked against letters, digits, dot, hyphen, underscore before a request; HTTP 429 is retried after a wait.

## What is checked

- `/page/nN` (chapters 1 and 2): N is a viewer index. The note that holds the link says what it meant: a viewer index printed in the note ("leaf n4"), a leaf printed in the note ("leaf 373"), or a printed page that the item's page-number file maps to a leaf. For a leaf, the viewer index is the index whose page image has the same MD5 as the image of the leaf; N must be that index. The check reads the intent from the note text; it does not import `add_links.py` (chapters 1 and 2 `add_links.py` write the chapter file when imported).
- `/page/P` (chapter 17): P is a printed page. The page-number file of the item must have a leaf with the number P.
- Links in HTML figure captions (`<a href=...>`, built by `add_figures.py`) are counted too: ch01 1, ch17 2.
- A page of an item whose page-number file maps nothing (EEBO and ECCO scans, Google scans) was read by eye on the page image (table `EYE` in the script: 32 images, viewer index to printed page seen, all agree with the note).

## Counts

| Chapter | Page links | Checked | Wrong | Corrected | Note |
|---|---|---|---|---|---|
| 01 | 155 | 155 | 0 | 0 | 13 against an index printed in the note; 27 by a page image read by eye; 5 open the second leaf that the note prints (below) |
| 02 | 155 | 155 | 0 | 0 | 3 against an index printed in the note; 19 by a page image read by eye; 11 open a leaf that the note prints but not that of the first page cited (below) |
| 03 to 16 | 0 | 0 | 0 | 0 | item links only (`/details/ID`); no page link exists, so no index can be wrong |
| 17 | 284 | 284 | 1 | 1 | scientificpapers01joul `/page/328` (see below). The rerun of `add_links.py` added 10 links that the stale rules had not yet made (checked: 290 links, 290 checked, 0 wrong) |

## Chapter 01

0 wrong. Viewer index = leaf for the `bim_*` and `boyleeffluviums` scans, leaf - 1 for the Wellcome scans `b30*`, as the header of `code/ch01/add_links.py` says (confirmed by MD5 at every leaf the notes print).
Left as it is (a hand link that opens the second page that the note cites; the page was read, the note names both pages):
- note 15-22 (Birch vol. 2): link n5 opens p. 4; the note cites p. 3 (leaf n4) first.
- note 15-23 (Birch vol. 3): link n102 opens p. 101; the note cites p. 100 (leaf n101) first.
- note 18-12 (Birch, Life of Boyle): link n262 opens p. 251 (leaf 263); the note cites p. 250 (leaf 262, n261) first.
- notes 17-28 and 18-3 (Birch vol. 3): link n488 opens p. 485 (leaf 488); correct.
Figure caption link boyleeffluviums n206: title page of the tract of 1673 (page image seen).
`code/ch01/add_links.py` writes with `write_text`: on Windows it would turn the LF file `ch01/chapter01.md` into CRLF. Not run, not changed.
There is no `code/ch01/xref_check.py`.

## Chapter 02

0 wrong. The hand links repaired on 2026-12-11 (`FIX` in `code/ch02/add_links.py`: notes 27-9, 27-13, 27-26) open the second leaf that the note prints, and that leaf is the one the viewer index shows (MD5). Page images read by eye for the items without a page-number file: Papin 1707 (n12 p. 7, n14 p. 9, n20 p. 15, n29 p. 22, n30 p. 23), Gerland (n94 p. 80, n353 p. 339, n399 p. 385, n411 p. 397), Acta 1690 n435 p. 410, Phil. Trans. 34 n93 p. 82, Switzer n79 p. 325, Savery 1702 (n13 p. 4, n19 p. 10, n31 p. 19, n47 p. 35, n88 p. 76).

## Chapters 03 to 16

The `add_links.py` of chapters 3 to 10 say that no page link is made (no viewer index was proved for those scans); chapters 11 to 16 have no `/page/` link either. A search of every `archive.org` URL in the 14 chapter files finds only `/details/ID`; the `archive.org/download/.../page/n<N>_w1400.jpg` strings in chapters 4 and 6 are text in a note about the method, not links.

## Chapter 17

Before the fix: 284 links, 283 right, 1 wrong.
- Wrong: note 176-39 linked `scientificpapers01joul/page/328`. The page-number file of that item has no page 328 (leaves 360 to 367 are pp. 320 to 327, leaf 373 is p. 331), so the viewer cannot find the page. The image of leaf 368 was opened and read: it is p. 328 ("THE MECHANICAL EQUIVALENT OF HEAT", the conclusion of Joule's paper of 1850). The viewer index of leaf 368 is 363 (same image, MD5). New target `/page/n363`.
- Fix: `code/ch17/add_links.py` has a table `OVERRIDE` (for a new link) and a table `CORRECT` (an old target is replaced by the new one), so the rerun is idempotent (first run: 1 corrected, 10 added; second run: 0 and 0). The script now reads and writes bytes, so the CRLF line ends of `ch17/chapter17.md` stay.
- The 10 added links are citations of Rankine, Clausius and Thomson in notes 171-37, 173-7, 175-12, 175-25, 176-17, 176-31, 178-24 that the stale rule list had not yet linked; they are `/details/ID` or `/page/P` links, all checked (P is in the page-number file).
- Scripts after the fix, all PASS: `code/check_links_all.py 17` (290 links, 0 wrong), `code/ch17/xref_check.py`, `code/ch17/xref_check17b.py`, `code/ch17/build_html.py` (624 436 bytes, 3780 math items), `code/ch17/render_check.py 8800` (0 MathJax errors, 0 bad images, 0 wide blocks, 19 images).

## Left

- Nothing is left open in chapters 1 to 17. The intent of a link in chapters 1 and 2 comes from the note text (printed leaf, printed index, cited page), not from the rule table of `add_links.py`; a note that prints no leaf and cites a page that the file does not map was read by eye (table `EYE`).
- `/page/P` links (chapter 17) assume that the archive.org viewer resolves a page by the item's page-number data, as the main session's task states. The viewer itself was not opened.
