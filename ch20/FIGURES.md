# Chapter 20: figures, links, layout (stage W4)

Scripts: `code/ch20/add_links.py`, `check_links.py`, `build_html.py`, `render_check.py`. No `add_figures.py` or `figures.py` was needed (see section 1). `break_wide.py` was needed (section 4).
Order of the run: add_links, check_links, build_html, render_check. `code/ch20/assemble.py` is not run again: stage W4 edits `chapter20.md` in place.

## 1 Figures

The chapter has 10 figure blocks, Fig. 20.1 to 20.10, with 12 images from `ch20/img/`; a 13th file is kept in the folder and is not placed (see the row of Fig. 20.9 (2)). They were placed at assembly (stage W3) and carry the caveat of `img/MANIFEST.md` in the caption. There are no plots in this chapter: no `ch20/fig/` folder exists, and no figure was added in W4. `xref_check.py` asserts that each of the 12 placed files stands in exactly one `<img src>` and that the file marked not used stands in none.

All 13 files were opened and looked at in W4 (2026-12-14); 8 of them had not been viewed after the download. Each shows what its caption said. The captions now say that the file was viewed.

| Fig. | File | Section | What the image shows (seen in W4) | Maker | Date | Source | Rights statement |
|---|---|---|---|---|---|---|---|
| 20.1 | clausius-annalen-100-1857-p353-head.jpg | 20.1 | First page of the paper "Ueber die Art der Bewegung, welche wir Wärme nennen; von R. Clausius", heading "1857. Annalen der Physik und Chemie. Band C. No. 3.", the first paragraph, and the footnote on Krönig's print at Berlin "bei A. W. Hayn" | R. Clausius (d. 1888); printed in Poggendorff's Annalen | 1857 | archive.org `sim_annalen-der-physik_1857_100_3`, leaf 0 | Public domain by age; the item has no licence field and no rights field |
| 20.2 | clausius-portrait-eth-c1886.jpg | 20.1 | Carte de visite of an elderly bearded man in a dark double-breasted coat, studio mark "J. SCHAFGANS, BONN a/RH., MALER u. PHOTOGRAPH" | Johannes Schafgans (Commons credit); ETH-Bibliothek | about 1886 (ETH record) | Wikimedia Commons `File:ETH-BIB-Clausius,_Rudolf_Immanuel_(1822-1888)-Portrait-Portr_16191-017-AL-FL.tif` | Commons tag "Public domain" (the uploader's claim); the photographer's death date was not read |
| 20.3 | herapath-annals-philosophy-1821-p273-head.jpg | 20.2 | First page of "Article VIII. A Mathematical Inquiry into the Causes, Laws, and principal Phaenomena of Heat, Gases, Gravitation, &c. By John Herapath, Esq.", with the letter "Cranford, near Hounslow, March 21, 1821" to Richard Phillips | J. Herapath (d. 1868); Annals of Philosophy | 1821 | archive.org `annalsofphilosop01lond`, leaf 297 | Public domain by age; no licence field |
| 20.4 (1) | herapath-mathematical-physics-1847-vol2-titlepage.jpg | 20.2 | Title page "Mathematical Physics; or the Mathematical Principles of Natural Philosophy ... By John Herapath, Esq. Vol. II. London: Whittaker and Co. ... 1847", with the stamp "Howard Higbee" and a handwritten pencil line | J. Herapath (d. 1868) | 1847 | archive.org `mathematicalphys02herauoft` (University of Toronto copy), leaf 7 | Public domain by age; catalogue status NOT_IN_COPYRIGHT |
| 20.4 (2) | herapath-portrait-1815.jpg | 20.2 | Small black and white head-and-shoulders portrait of a young man with dark hair and a high white collar and neckcloth (294 x 357 pixels) | artist unknown | 1815 (Commons date) | Wikimedia Commons `File:John_herapath.jpg` | Commons tag "Public domain" (PD-old-70), the uploader's claim; weak provenance (caveat 1) |
| 20.5 | waterston-phil-trans-183-1892-p1-head.jpg | 20.3 | First page of the volume's paper "I. On the Physics of Media that are Composed of Free and Perfectly Elastic Molecules in a State of Motion. By J. J. Waterston. Communicated by Captain Beaufort ... Received December 11, 1845,--Read March 5, 1846", with the start of the introduction by Lord Rayleigh | J. J. Waterston (d. 1883); Royal Society | 1892 (print) | archive.org `philosophicaltra183roya`, leaf 29 | Public domain by age (author d. 1883); no licence field |
| 20.6 (1) | waterston-phil-trans-183-1892-plate1-chart-vapours.jpg | 20.3 | Foldout "Chart of Vapours" with sloping lines for vapours of several substances against temperature; printed "Phil. Trans. 1892. A. Plate 1" and "West, Newman lith." | J. J. Waterston; printer West, Newman | 1892 (print) | archive.org `philosophicaltra183roya`, leaf 109 | as Fig. 20.5; a chart, not a picture of molecules |
| 20.6 (2) | waterston-phil-trans-183-1892-plate2-foldout.jpg | 20.3 | Foldout chart of air and vapour tensions against temperature, labels "Air of 15 in. tension", "Sulphuret of Carbon", "Southerns Steam"; printed "Phil. Trans. 1892. A. Plate 2" and "West, Newman lith." | J. J. Waterston; printer West, Newman | 1892 (print) | archive.org `philosophicaltra183roya`, leaf 111 | as Fig. 20.5; a chart |
| 20.7 | joule-memoirs-manchester-9-1851-p107-head.jpg | 20.4 | First page of "VII.--Some Remarks on Heat, and the Constitution of Elastic Fluids. By J. P. Joule, F.R.S., &c. Read October 3, 1848." | J. P. Joule (d. 1889); Literary and Philosophical Society of Manchester | volume of 1851; paper read 1848 | archive.org `memoirsofliterar09lite`, leaf 121 | Public domain by age; no licence field |
| 20.8 | kroenig-annalen-99-1856-p315-head.jpg | 20.5 | Page 315 with the end of another article and the head "VII. Grundzüge einer Theorie der Gase; von Dr. A. Krönig. (Mitgetheilt vom Hrn. Verfasser.)" | A. K. Krönig; Annalen | 1856 | archive.org `sim_annalen-der-physik_1856_99_10`, leaf 138 | Public domain by age (published 1856); no licence field |
| 20.9 (1) | buijs-ballot-annalen-103-1858-p240-head.jpg | 20.8 | Page 240 with the head "IV. Ueber die Art von Bewegung, welche wir Wärme und Elektricität nennen; von Buijs-Ballot" and section 1, which names Krönig and Clausius and a letter to Clausius | C. H. D. Buijs-Ballot (d. 1890); Annalen | 1858 | archive.org `sim_annalen-der-physik_1858_103_2`, leaf 63 | Public domain by age; no licence field |
| not used (was 20.9 (2)) | buijs-ballot-portrait-pre1923.jpg | 20.8 | Oval vignette portrait of an elderly man with white hair and side whiskers, a dark coat and a small badge; a printed signature at lower right, not legible | maker not named (source named by Commons: Museum Boerhaave press-photo page, archived 2003) | "prior to 1 January 1923" (Commons) | Wikimedia Commons `File:Christophorus_Henricus_Diedericus_Buys-Ballot.jpg` | Commons tag "Public domain" (PD-old-100-1923), the uploader's claim; maker unknown (caveat 3) **Not used: licence** (decision of the main session after review A, B4). |
| 20.10 | clausius-annalen-105-1858-p239-head.jpg | 20.9 | Page 239 with the head "IV. Ueber die mittlere Länge der Wege, welche bei der Molecularbewegung gasförmiger Körper von den einzelnen Molecülen zurückgelegt werden; nebst einigen anderen Bemerkungen über die mechanische Wärmetheorie; von R. Clausius", and section 1 on the paper of Buijs-Ballot | R. Clausius (d. 1888); Annalen | 1858 | archive.org `sim_annalen-der-physik_1858_105_10`, leaf 78 | Public domain by age; no licence field |

The full source URLs, the licence reading of each page and the rejected candidates are in `ch20/img/MANIFEST.md`. No file is CC BY, CC BY-SA, CC BY-NC or CC0; no `jstor-*` scan; no file from Gallica or the BnF.

Stale caption sentence: the captions of Fig. 20.1, 20.3, 20.5, 20.6 (Plate 1), 20.7, 20.8, 20.9 and 20.10 said that the file "was not looked at again after it was downloaded". That was true at assembly. All 13 files were looked at in W4. The repair after the reviews (see `FIXES.md`) changed the eight captions to "the file was viewed after it was downloaded and shows what this caption says".

## 2 Caveats that the reviewer must read

1. Herapath portrait (`herapath-portrait-1815.jpg`, Fig. 20.4 (2)). The sitter, the date 1815 and the medium rest on the Commons file title and its description ("Portrait of John Herapath. Destroyed in 1951."). The only source that Commons names is a Substack page. The file is 294 x 357 pixels. The image gives no sign of its own about who the sitter is. Check it before print, or take the picture out.
2. ETH-Bibliothek card of Clausius (`clausius-portrait-eth-c1886.jpg`, Fig. 20.2). The card has no printed date and no printed name of the sitter. The date (about 1886) and the identity come from the ETH record. The studio mark is Schafgans, Bonn. The photographer's death date was not read, so the public-domain tag is the uploader's claim. It was not compared pixel by pixel with the print of chapter 19 (`ch19/img/clausius-portrait-schafgans-commons.jpg`, credited there to Theo Schafgans).
3. Buys Ballot portrait (`buijs-ballot-portrait-pre1923.jpg`, was Fig. 20.9 (2)). **Not used: licence.** The maker is unknown (the handwritten signature at the lower right is not legible at four times its size). The public-domain status rests on the date tag "prior to 1 January 1923" alone, a test of the United States. The figure, its caption sentence and its place in the chapter are removed; the file stays in `ch20/img/`. Fig. 20.9 keeps one image (the head of p. 240), so no figure is renumbered.

## 3 Links

`add_links.py` links the archive.org source in the notes: one link for each rule of its list (197 links in 158 notes; see section 5). A link is `https://archive.org/details/ID/page/nN`, or `https://archive.org/details/ID` where only the item is known.

N is the index of the viewer, not the leaf of the page-number file or of the image service. It is found from the start, for each (item, leaf), by comparing the page image `.../page/leafL_wW.jpg` with `.../page/nN_wW.jpg` by MD5, at the first width that both serve (`check_links.py`, the method of `code/ch18/check_links.py`, where 50 of 76 links had been wrong when N was taken as the leaf). `add_links.TABLE` is the output of `check_links.py --table`; the plain run asserts that the table, every rule, and every link in the chapter agree. Every archive identifier is validated (letters, digits, dot, hyphen, underscore) before a request and before a link is built. The script changes only link targets: it wraps text that already stands in the note in `[...](...)`.

The leaf of a printed page follows the offset that the notes of the chapter name for the item. Each offset was checked in W4 on the page header of 2 to 5 leaves (Herapath 297, 305, 371, 372, 442; Joule 121, 125, 128; Waterston 34, 63, 69, 106; Scientific Papers 326 to 328; Trans. RSE 617; Fortschritte XII 432 to 434; Fortschritte XIII 324 to 328; Fortschritte for 1858 379 and 380). For the four Annalen items the file of page numbers of the item agrees (`check_links.py` compares the printed page of the leaf with the first page that the text of the rule names, where the file numbers the leaf).

Item identifiers found in W4: `diefortschritte36gesegoog` is the *Fortschritte der Physik* for 1856 (XII. Jahrgang, Berlin 1859; p. 352 holds Krönig's "Grundzüge einer Theorie der Gase"); `bub_gb_uHoEAAAAYAAJ` is the volume for 1857 (XIII. Jahrgang, 1859; pp. 282 to 284 hold the Clausius and Joule notices); `scientificpapers01joul` is Joule's *Scientific Papers* vol. 1 (named in `CH20-PLAN.md`). Their page offsets (+80, +43, +38) are in `add_links.py`.

Note on the file of page numbers of `bub_gb_uHoEAAAAYAAJ`: it gives p. 281 at leaf 325 and p. 283 at leaf 326. The page images show p. 281 on leaf 324, p. 282 on leaf 325, p. 283 on leaf 326, p. 284 on leaf 327 and p. 285 on leaf 328. The images are followed and the file is skipped for that item.

Not linked (no scan with a known page, or no scan): the *Jahresbericht* (item only), the Bonn and Karlsruhe reports (item only), the English print of Clausius in the *Philosophical Magazine* (item only), the Göttingen address of Riecke (item only), the *Abhandlungen* of Clausius (book of 1889 to 1891, item only); the pages of the *Philosophical Magazine* vol. 14, *Il Nuovo Cimento* 7 and the web pages (no item).

## 4 Layout

`build_html.py` builds `ch20/chapter20.html` (dark theme, MathJax from `vendor/`; 3,718 math items). `render_check.py` loads it in Chrome on the server at port 8800 and counts display equations wider than the column, MathJax errors, broken images and wide blocks.

The first run found 14 display equations wider than the column of 832 pixels (849 to 1,140 pixels): tags 20.126, 20.127, 20.128, 20.133, 20.135, 20.136, 20.148, 20.190, 20.197, 20.209, 20.314, 20.315, 20.369, 20.494. `break_wide.py` puts each of them in a `gathered` block with one line break (`\\`) in place of a spacing command (`\qquad`, `\quad`). No symbol and no number changes. The script is idempotent. After it: 0 wide display equations, 0 MathJax errors, 0 broken images, 0 wide blocks, 13 images, PASS.

## 5 Checks run (W4, 2026-12-14)

- `add_links.py`: 197 links added in 158 of the 206 notes; a second run adds 0.
- `check_links.py`: 83 (item, leaf) page links and 94 distinct link targets checked against archive.org: PASS.
- `render_check.py 8800`: PASS (after the repair: 12 images, 0 wide blocks, 0 MathJax errors, 0 bad images).
- `xref_check.py`: PASS. `symbol_scan.py`: 0 undeclared uses, PASS. `problems.py`: 68 checks, PASS.
- `chapter20.md`: no BOM, no CR. With the 197 link wrappers removed, it equals the version of the last commit except the notes 205-18 and 205-19.

## 6 Doubts left

- The stale caption sentences and the key of the *Fortschritte* XII are closed in the repair (see `FIXES.md`): the key (p. 826, leaf 908) lists "Professor Dr. Helmholtz in Heidelberg. (Hm.)", and the text now says so.
