# Chapter 7 images: manifest (partial, 2026-12-12)

Stage W1b, chapter 7. Status: PARTIAL. Three files are in this folder. Four Wikimedia Commons files were found and their licence fields checked, but the download was refused (HTTP 429) on every try. They are listed under "Found, not downloaded". The Mémoire 1780 plates are still open (see "Not found").

Licence rule: public domain only (PD by age, or "Public domain"). No CC BY, CC BY-SA, CC BY-NC or Wellcome file. CC0 files were not used, following the chapter 6 rule (`ch06/img/MANIFEST.md`, licence line).

Downloads went to `~/AppData/Local/Temp/claude/s/ch07/img/` first, then were copied here.

## Kept

### traite-1789-tome1-title.jpg (1000 px wide page image)
- Subject: Title page of the *Traité élémentaire de chimie*, Tome premier, "Paris, 1789". The page reads "M. DCC. LXXXIX" and shows the printer's mark.
- Date: 1789 (on the title page).
- Artist: Antoine-Laurent Lavoisier (author).
- Holder: Internet Archive item `traitlmentairede01lavo`, leaf 9 (page image `page/n9_w1000.jpg`).
- Source: https://archive.org/details/traitlmentairede01lavo (page image `page/n9`).
- Licence: Public domain by age (1789); no rights line on the page image.
- Caveat: Title page of tome 1 only. Tome 2 title page is not in this folder. Checked by eye.

### methode-nomenclature-1787-title.jpg (1000 px wide page image)
- Subject: Title page of the *Méthode de nomenclature chimique* (Paris: Cuchet, 1787), "Proposée par MM. de Morveau, Lavoisier, Berthollet et de Fourcroy". The page reads "M. DCC. LXXXVII".
- Date: 1787 (on the title page).
- Artist: Louis-Bernard Guyton de Morveau, Antoine-Laurent Lavoisier, Claude-Louis Berthollet, Antoine-François de Fourcroy (authors, named on the page).
- Holder: Internet Archive item `b2803806x`, leaf 9. The page carries a Royal College of Physicians of London library stamp (class 54, accn 12192).
- Source: https://archive.org/details/b2803806x (page image `page/n9`).
- Licence: Public domain by age (1787). The lives report records a "Public Domain Mark" on this item.
- Caveat: The page shows the stamp of the Royal College of Physicians copy. The Méthode is the source of "calorique" and "Hidrogène" (pp. 31 and 33). This page is the title only.

### wilcke-lithograph-1847.jpg (200 x 219 px)
- Subject: Johan Carl Wilcke (1732 to 1796), lithograph.
- Date: 1847 (Commons).
- Artist: Unknown lithographer (Commons: "Litho by unknown artist").
- Holder: from the book "427 Porträtter af namnkunniga svenske Män och Fruntimmer" (Commons caption). The source page was not seen.
- Source: https://commons.wikimedia.org/wiki/File:Johan_Carl_Wilcke.jpg
- Licence: Public domain (Commons licence field).
- Caveat: Small file (200 x 219 px), made about 50 years after Wilcke's death in 1796. Identification rests on the Commons caption. Not a likeness from life.

## Found, not downloaded (Wikimedia refused the downloads, HTTP 429, on every try)

These were checked by Commons API. The licence field is shown. Download again later, one file at a time, with a long pause.

- `File:Ice calorimeter.jpg` (800 x 760 px). Public domain. Uploader "AntoineLavoisier". Commons caption: "Deux instruments utilisés par Lavoisier et Laplace dans les expériences du Mémoire sur la chaleur. Figure tirée de : Antoine-Laurent de LAVOISIER, « Mémoire sur ... »". This is the wanted ice-calorimeter figure. The caption names the memoir. Its scan source is not stated; check it before use. URL: https://commons.wikimedia.org/wiki/File:Ice_calorimeter.jpg
- `File:Pierre-Simon, marquis de Laplace (1745-1827) - Guérin.jpg` (920 x 1190 px). Public domain. Artist Jean-Baptiste Paulin Guérin. Commons date 1838 (not 1803). Caption: Laplace in the robes of chancellor of the Senate. URL: https://commons.wikimedia.org/wiki/File:Pierre-Simon,_marquis_de_Laplace_(1745-1827)_-_Gu%C3%A9rin.jpg
- `File:Pierre-Simon de Laplace by Johann Ernst Heinsius (1775).jpg` (661 x 844 px). Public domain (Commons). Artist Johann Ernst Heinsius. Commons date 1784; the file title says 1775. Commons caption says it was "presumably commissioned by Laplace's patron to celebrate his first book". Provenance is weak. URL: https://commons.wikimedia.org/wiki/File:Pierre-Simon_de_Laplace_by_Johann_Ernst_Heinsius_(1775).jpg
- `File:Lavoisier 1877.png` (875 x 1300 px). Public domain. Unknown author. Commons caption: "Antoine-Laurent de Lavoisier". Date 1877 on the file. Its origin (an engraving or a painting) and its original date are not stated. URL: https://commons.wikimedia.org/wiki/File:Lavoisier_1877.png

## Not found

- Kirwan: the chapter 6 file `kirwan-portrait-1915.jpg` (Commons `File:Kirwan_Richard_portrait.jpg`, Public domain, 413 x 504 px) is the same portrait. It was not downloaded again in this pass.
- Lavoisier, a second portrait: the Commons Lavoisier engravings found are Wellcome (excluded).
- Ice calorimeter from the 1780 memoir (plates 2 and 3, Mém. Acad. 1780 leaves 516 and 518): the BHL scan is CC BY-NC 3.0, so it is excluded. A public-domain scan from Gallica or another holder was not found in this pass.
- Traité 1789 plate VI (`traitlmentairede02lavo` leaf 359, page n359): downloaded, but the scan is too faint to confirm the plate. The page image shows apparatus outlines only. Not kept. Needs a higher-resolution copy or another leaf check.
- Arsenal (Lavoisier's laboratory): Commons search gave no match.
- Black: the Commons portraits found are CC BY-SA 4.0 (`Professor-joseph-black-1728-1799-chemist.jpg`, artist David Martin, 1787). Excluded.
- Crawford: no portrait found. Commons has two apparatus images (`Crawford's calorimeter 1788.png`, `Crawford Adair equipment.jpg`), both Public domain; not downloaded.
- Magellan: no portrait found.
- Kirwan (new): not searched again.
- Meusnier, Blagden, Soho House: not searched (not on this list).
