# Figure plan of chapter 13

Drawn figures (5) are made by `code/ch13/figures.py` (files in `ch13/fig/`). Photographs, prints and scans are the 23 files of `ch13/img/`, each used once, in 18 figures (five figures hold two files). That makes 23 figures in all.
`code/ch13/add_figures.py` reads this file and inserts each figure into `chapter13.md`, after the paragraph that starts with the `after` text.
The `section` field is checked against the nearest heading `## 13.k` above the anchor (`head` = before `## 13.1`). `{n}` becomes the number by order of appearance.
Each caption says what the image shows and what the list of images (`ch13/img/MANIFEST.md`) says about it: date, holder or source where the file page gives one, licence, and the caveat of the file. A fact from the chapter, not from the picture, names its section. For the images, the words "seen" and "read" in a caption refer to that list, which records what the images showed when they were collected; in this stage each of the 23 files was looked at again at thumbnail size (a sheet of all 23), and the portraits of Lamé and of Lazare Carnot were looked at once more at full size. No printed text of a page scan was read again at full size, so a quotation of a page in a caption is the reading of the list of images.
Licence statements come from the list of images (Commons API fields and Internet Archive item metadata read at collection; this stage did not read them again). No `jstor-*` item, no Gallica or BnF file, no CC BY, CC BY-SA, CC BY-NC or CC0 file is used. Seven files are reused from earlier chapters and keep the caveat of their own list.
Every number of a drawn figure is a number that the chapter prints; `code/ch13/figures.py` recomputes it where the chapter prints its inputs and asserts that its printed form (a whole phrase or a whole table row) stands in `chapter13.md` (166 assertions at the first full run). The weekdays of the timeline are computed and also asserted. The data of a drawn figure are typed in `figures.py` from the printed tables; no figure draws a number that the chapter does not print, and no conversion is made that the chapter does not print.

Decisions of this stage:
1. Line ends. The working copy of `chapter13.md` may have CRLF line ends (git on this machine converts). The scripts of this stage read CRLF as LF and write LF, as the chapter files of earlier chapters are written.
2. The file `lame-portrait-19c.jpg` has no entry of its own in `ch13/img/MANIFEST.md` (the sections A to D list 15 new files, the summary says 16, and the file is the sixteenth). Its caption says what the image shows and what the list says about its source (the rejected-files line names a Commons portrait of the same sitter, PD-Art, with a Colorado State University course page as source, and says that the file used is `Gabriel-Lamé.jpeg`). Author, date, holder and licence of the file used are not given in the list. The caption says so.
3. Two recomputed values differ from the printed ones by a rounding. In the table (13.113) the print against J/T for air is printed as −10.59 per cent, and 1.395 against 1.5601 is −10.583 per cent; the table prints J/T at 77.5 degrees as 1.2176 and 426.93 over 350.65 is 1.21754. `code/ch13/ep133_numbers.py` §G accepts both within 0.01 and 0.00005 respectively as well. The figure draws the printed values; its assertions use the tolerances 0.01 and 0.0001. The chapter is not changed.
4. Section pointers in the captions are written "§13.k" and "§12.k", as the check of the chapter requires. A caption names no working file, and the words of the working-name check are not used in captions or lead sentences.
5. The Paris to Saint-Germain print is placed at the paragraph that names the joint memoir on railways of June 1832 (§13.6). The text of the chapter does not name the line of 1837. The caption says so.
6. The layout. A figure with one portrait is read at 320 px; a figure with one printed page, one plate of an engine or the page of a memoir (the class "scan") is read at 560 px; the two plates of Farey and the print of the railway (ratio above 1.1) are read at the full column. A figure with two or more pages of print gets rows up to 620 px high. These rules are in `code/ch13/build_html.py`.
7. `break_wide.py` has an empty SPEC until `render_check.py` lists a display equation wider than the column. The first run of `render_check.py` is made with the empty SPEC (result in the report of this stage).

### img-lazare
- section: head
- after: - Named, or tied to a person above
- lead: Fig. 13.{n} shows two portraits of Lazare Carnot, who is named in this head and has no section of his own.
- files: img/lazare-carnot-bonneville-engraving.jpg ;; img/lazare-carnot-boilly-1813.jpg
- alts: Hand-coloured oval engraving of a man in profile in a plumed hat and an embroidered high collar, with the lettering CARNOT, Membre du Directoire Exécutif and a line on his birth below ;; Oil portrait, head and shoulders, of an older man with untidy dark curly hair and pale blue eyes, in a dark coat with a white cravat and an orange badge on the lapel, against a grey-brown ground
- caption: **Fig. 13.{n}.** Lazare Carnot (13 May 1753 to 2 August 1823). Left: a hand-coloured oval engraving of a man in profile in a plumed hat and an embroidered high collar, lettered "Membre du Directoire Exécutif" and "Né à Nolay, dept de la Côte d'or, le 13 may 1753", with "I. Bonneville del., J.B. Compagne sculp." under it: a drawing by François Bonneville (1755 to 1844) engraved by J. B. Compagne, dated to the end of the 18th century by the Commons file page, which credits the Réunion des musées nationaux (RMN); the sitter is named on the print; the terms of use of the RMN were not read ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Lazare_Carnot_Directeur.jpg), public domain by the age of the artist; 677 by 1071 pixels). Right: an oil portrait of an older man with untidy dark hair, a dark coat, a white cravat and an orange badge, by Louis-Léopold Boilly (1761 to 1845), dated 1813 by the Commons file page. The identity rests on the title of the Commons file only: the painting carries no name that was read, the age of the sitter fits (Lazare Carnot was born in 1753), the holder is not printed, and the source of the file page is a commercial gallery page. The holder must be checked before print ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Lazare-Carnot-par-Boilly.jpg), public domain; 1280 by 1723 pixels). The chapter names Lazare Carnot in this head and in one note; neither picture shows a document of the chapter.

### fig-timeline
- section: head
- after: - 13.9: the notes of 1878
- lead: Fig. 13.{n} shows the dated events of the chapter in time order, from the birth of Sadi Carnot in 1796 to the sitting of 16 December 1878.
- files: fig/fig-timeline.svg
- alts: Timeline from 1796 to 1878 with 22 events in six colours for Sadi Carnot, the engine men, Clément, Clapeyron, the Académie with the translators and Reech, and Hippolyte Carnot, from the birth of Sadi Carnot on 1 June 1796 to the sitting of 16 December 1878, three of them drawn as bars over the years 1834, 1837 and 1843
- caption: **Fig. 13.{n}.** The dated events of the chapter, 1796 to 1878: 19 events with a day (dots) and 3 with a year only (bars: 1834, 1837 and 1843). Colours group the persons: Sadi Carnot, the engine men (Trevithick, Woolf, Gilbert), Clément, Clapeyron, the Académie with the translators and Reech, and Hippolyte Carnot. Each date is the one that the section named in brackets prints, with the weekday that the chapter prints for it; the weekdays are computed by this book and asserted. Intervals that the sections count: 8206 days from the carriage on Camborne Hill to the listing of the book on 12 June 1824; 2 days from that listing to the minutes of 14 June, 42 days from the minutes to the verbal account of 26 July, and 44 days from the listing to the account; 45 days from the first lesson of the course of Clément to lesson 14; 129 days from the death of Sadi Carnot to the sending of the memoir of Clapeyron; 7558 days from the election of Clapeyron on 22 March 1858 to the letter of 30 November 1878, and 5420 days from his death to the letter; and 16 days from the letter to its sitting. The year 1834 for the print of the memoir rests on the German heading and on Barbin (§13.6); 1837 and 1843 are the years of the English and the German translations (§13.8). The chapter holds more dates than these 22. Drawn by this book from the dates of those sections.

### img-engines-named
- section: 13.1
- after: *What the book names.*
- lead: Fig. 13.{n} shows the Newcomen engine, from a plate of 1744, and a portrait of James Watt, two of the six men that the sentence of p. 6 names.
- files: img/newcomen-engine-desaguliers-1744-reused.jpg ;; img/watt-von-breda-1792-reused.jpg
- alts: Engraved plate headed Plate XXXVII of a large beam engine, with a tall boiler house at the left, a wooden beam at the top and a pump rod at the right ;; Oil portrait, three-quarter length, of a seated man in a dark coat resting his head on one hand, with drawings on the table beside him
- caption: **Fig. 13.{n}.** Left: the Newcomen atmospheric engine, engraved plate 37 of Desaguliers, *A Course of Experimental Philosophy*, 1744; public domain by age (1744); the file is the one of chapter 2, with the caveat of that chapter's list of images (1870 by 1910 pixels). Carnot names Newcomen in the sentence of p. 6. Right: James Watt, a portrait by Carl Friedrich von Breda (1759 to 1818), 1792; public domain by age; the file is the one of chapter 4, with the caveat of that chapter's list of images (1280 by 1606 pixels). Neither picture is a document of 1824, and the print of 1824 names both men without a document of theirs (§13.1).

### img-trevithick
- section: 13.1
- after: *The men.* Richard Trevithick was born
- lead: Fig. 13.{n} shows the portrait of Richard Trevithick painted by John Linnell in 1816.
- files: img/trevithick-linnell-1816.jpg
- alts: Oil portrait, half length, of a broad-faced man in a dark coat and white cravat, one hand raised, with a hill landscape behind him
- caption: **Fig. 13.{n}.** Richard Trevithick, half length, with a landscape behind him: an oil painting by John Linnell (1792 to 1882), dated 1816 by the Commons file page. A National Trust copy of the portrait is titled "in His 45th Year"; with the date of birth that this chapter prints (13 April 1771), the 45th year runs from 13 April 1815 to 12 April 1816, which fits the date 1816 (this book's reading). The immediate source of the file is Art UK; the holder is not named on the file page ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Richard_Trevithick_portrait.jpg), public domain by the age of the artist; 974 by 1200 pixels).

### img-giddy
- section: 13.1
- after: Davies Giddy, who took the name Gilbert in 1817
- lead: Fig. 13.{n} shows an engraved portrait of Davies Gilbert, who was Davies Giddy until 1817.
- files: img/giddy-howard-engraving.jpg
- alts: Steel engraving, head and shoulders, of a bald man with high forehead, in a dark coat with a high white collar, against a dark ground, with no name printed on it
- caption: **Fig. 13.{n}.** Davies Gilbert (born Giddy), head and shoulders, in a steel engraving. No name is printed on the image. The Commons file page gives the artist as Howard Howard (1769 to 1847) and links a Smithsonian collection record; it carries no date. The date about 1817 rests on the title of a second copy of the file, "from 1817 Davies Gilbert". The identity rests on the file title and the Smithsonian record ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Davies-gilbert.jpg), public domain by the age of the artist; 813 by 1044 pixels).

### img-woolf
- section: 13.1
- after: The *Bulletin des sciences* of the Société philomathique for 1822
- lead: Fig. 13.{n} shows a plate of Woolf's engine of 1819, three years before the extract of 1822 that this subsection reads.
- files: img/woolf-engine-rees-1819.jpg
- alts: Engraved plate headed Woolf's showing vertical sections of a large cylinder lettered A and a smaller cylinder lettered B, with steam pipes and valves marked by letters, in black on white
- caption: **Fig. 13.{n}.** A plate headed "Woolf's", from Rees's *Cyclopaedia* (A. Rees, 1819, as the Commons credit gives it): a section of a Woolf boiler and engine arrangement, with letters on its parts. The letters are not explained on the image, and this chapter does not explain them. No document of the chapter ties the plate to the engine at Redruth. No portrait of Woolf was found ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Moteur_de_Woolf.jpg), public domain by age; 1280 by 1888 pixels).

### fig-duty
- section: 13.1
- after: **(13.7) The two figures of Carnot against these rows.**
- lead: Fig. 13.{n} draws the duty of the engines of the table as work per kg of coal, with the two figures of Carnot and the engine of Redruth.
- files: fig/fig-duty.svg
- alts: Horizontal bars in units of 1000 kg m per kg of coal: Poldice 1778, 25.54; 17 Watt engines 1793, 71.01; 23 engines 1798, 64.12; all Cornwall 1823, 97.61; Woolf's engines 1823, 130.63; Watt's best engine 1823, 147.32; best engine December 1829, 274.42; the Redruth engine of 1822, 139.06 with a dashed outline to the printed 159.70; two vertical lines at Carnot's 103.91 and 193.96
- caption: **Fig. 13.{n}.** The duty converted to work per kg of coal by (13.2), in units of 1000 kg m. Teal bars: the seven rows of the table of §13.1, converted with the bushel of 84 lb of their sources (Gilbert 1830 and Henwood 1830; the figures are OCR readings and second-hand). Violet bar: the engine of Redruth of 1822, 139.06 from the data of the extract by (13.5); the dashed outline reaches the printed 159 696, which is 14.84 per cent above it. Vertical lines: the two figures of Carnot, converted with the bushel of 88 lb that he gives: 56 million pounds-feet per bushel is 193.96 (the print says 195) and 30 million is 103.91 (the print says 104 000 kg m). Carnot's 56 million is 7.96, 2.86, 3.17, 2.08, 1.56 and 1.38 times the first six rows and 0.74 of the best engine of December 1829 ((13.7)). The chapter has no source for either figure of Carnot (§13.1). Drawn by this book from the numbers of §13.1.

### img-farey21
- section: 13.1
- after: Two passages of the print speak of steam that expands in the cylinder.
- lead: Fig. 13.{n} shows an engraved plate of a steam engine of 1827, three years after the book of Carnot.
- files: img/farey-1827-steam-engine-plate21.jpg
- alts: Engraved plate in black line on pale yellow showing the elevation, the plan and the rolls of a beam engine driving a mill for rolling sheet lead, headed Steam engine and mill for rolling sheet lead
- caption: **Fig. 13.{n}.** A steam engine driving a mill for rolling sheet lead: elevation, plan and rolls, an engraved plate headed "Steam engine and mill for rolling sheet lead", from John Farey, *A Treatise on the Steam Engine* (1827); drawing by John Farey Jr., engraving by Wilson Lowry. The Commons date field reads 1927, a typing error. This is a general engine of 1827 driving a mill. It is not a Watt, Woolf or Newcomen engine of the list of Carnot, and is shown only as a plate of the time ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:A_Treatise_on_the_Steam_Engine,_1827,_Plate_21.jpg), public domain by age; 1280 by 945 pixels).

### img-farey22
- section: 13.1
- after: **(13.12) Numbers for a ratio of volumes of 4.**
- lead: Fig. 13.{n} shows a second engraved plate of 1827, a perspective view of a steam engine and a sugar mill.
- files: img/farey-1827-sugar-mill-engine-plate22.jpg
- alts: Engraved perspective view in black line on pale yellow of a beam engine with a large flywheel driving a horizontal sugar mill, with letters on the parts
- caption: **Fig. 13.{n}.** A steam engine and horizontal sugar mill "as constructed by Jukes, Coulson &amp; Co., London", an engraved plate with letters on its parts, from the same *Treatise* of Farey (1827; drawing by Farey, engraving by Lowry). It shows a sugar mill and not one of the engines that Carnot names; it is used only for the look of an engine of 1827 ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:A_Treatise_on_the_Steam_Engine,_1827,_Plate_22.jpg), public domain by age; 1280 by 945 pixels).

### img-carnot-p1
- section: 13.2
- after: The print has no dedication, no preface
- lead: Fig. 13.{n} shows the first page of the text of the book of 1824.
- files: img/carnot-1824-p1-first-page.jpg
- alts: Printed page headed RÉFLEXIONS SUR LA PUISSANCE MOTRICE DU FEU, with a decorated first letter and the opening paragraphs of the text, Personne n'ignore que la chaleur peut être la cause du mouvement
- caption: **Fig. 13.{n}.** The first page of the text of Carnot's *Réflexions sur la puissance motrice du feu* (Paris, Bachelier, 1824), printed p. 1, leaf 12 of the Internet Archive item [`bub_gb_QX9iIWF3yOMC`](https://archive.org/details/bub_gb_QX9iIWF3yOMC): the heading "RÉFLEXIONS SUR LA PUISSANCE MOTRICE DU FEU" and the opening paragraph, "Personne n'ignore que la chaleur peut être la cause du mouvement...". The item is a Google scan whose metadata carries the Public Domain Mark 1.0; the Google note of use is a request, not a licence (1250 by 1799 pixels). In this scan the leaf is the printed page plus 11. A title page with an imprint of its own was not used, and the scan has no plate of the figures of the book (§13.2).

### img-carnot-p38
- section: 13.2
- after: ("The motive power of heat is independent of the agents
- lead: Fig. 13.{n} shows printed p. 38 of the book, the page of the theorem of this section.
- files: img/carnot-1824-p38-proposition.jpg
- alts: Printed page with a number in brackets at the top, a paragraph of text and, in italics, the general proposition beginning La puissance motrice de la chaleur est indépendante des agens mis en oeuvre pour la réaliser
- caption: **Fig. 13.{n}.** Printed p. 38 of the book of 1824, leaf 49 of the same item [`bub_gb_QX9iIWF3yOMC`](https://archive.org/details/bub_gb_QX9iIWF3yOMC): the general proposition in italics, "La puissance motrice de la chaleur est indépendante des agens mis en oeuvre pour la réaliser...". It is the page of the sentence that (13.25) sets out as the theorem of p. 38 and that this section proves in two layers. The item metadata carries the Public Domain Mark 1.0; the Google note of use is a request, not a licence (1250 by 1799 pixels).

### img-petit-machines
- section: 13.3
- after: *What the print concludes, and what it does not.*
- lead: Fig. 13.{n} shows the first page of the paper of Petit of 1818 that the footnote of p. 86 names.
- files: img/petit-machines-1818-p287-reused.jpg
- alts: Printed page headed 287 with the title Sur l'Emploi du principe des forces vives dans le calcul de l'effet des machines, the line Par M. Petit, and the first paragraphs of the paper
- caption: **Fig. 13.{n}.** The first page of Petit, "Sur l'Emploi du principe des forces vives dans le calcul de l'effet des machines", *Annales de chimie et de physique*, tome 8 (1818), printed p. 287, leaf 291 of the Internet Archive item [`s3id13207760`](https://archive.org/details/s3id13207760) (Wellcome Library copy, Public Domain Mark 1.0; 1086 by 1915 pixels); the file is the one of chapter 12. The footnote of p. 86 of Carnot cites "juillet 1818, pag. 294" of this tome. P. 294, which holds the evaluation that Carnot names, is not on this image. Chapter 12 finds that the cahier was issued after Monday 27 July 1818 and does not find the day (§12.3).

### fig-five
- section: 13.3
- after: *Reading of the table.*
- lead: Fig. 13.{n} draws the five numbers of Carnot against the modern value J/T, as table (13.113) gives them.
- files: fig/fig-five.svg
- alts: Five orange dots for the printed numbers 1.395 for air at p. 82, 1.112 for steam at 100 to 99 degrees at p. 84, 1.290 for steam at 1 to 0 degrees at p. 86, 1.230 for alcohol at p. 88 and 1.212 for steam at 78 to 77 degrees at p. 88, each with a diamond for J/T at 1.5601, 1.1457, 1.5601, 1.2151 and 1.2176 and teal bars for the range that the inputs give where the page gives them
- caption: **Fig. 13.{n}.** The five numbers of the print for the power of 1000 units of heat that fall by one degree, in units of 1000 kg m: orange dots, as printed (1,395 for air, p. 82; 1,112 for steam from 100° to 99°, p. 84; 1,290 for steam from 1° to 0°, p. 86; 1,230 for alcohol, p. 88; 1,212 for steam from 78° to 77°, p. 88). Teal bars: the range that the inputs on the page give where the page gives them (1.3891 to 1.3933; 1.0929 to 1.1127; 1.2126 to 1.2271); two numbers have no inputs on the page. Diamonds: J/T at the mean temperature of the fall, 426.93 over 273.15 plus that temperature, as (13.113) prints it (1.5601, 1.1457, 1.5601, 1.2151 and 1.2176); the percentages above are the table's (the print against J/T: −10.59, −2.94, −17.32, +1.22 and −0.46 per cent). The 426.93 is the kilocalorie IT in kg m, a later value, and the law J/T is later knowledge that is not in the print. Drawn by this book from (13.113).

### img-desormes
- section: 13.5
- after: **(13.160) The law of p. 66.**
- lead: Fig. 13.{n} shows the first page of the memoir of Desormes and Clément of 1819, which chapter 11 reads.
- files: img/desormes-clement-1819-p1-reused.jpg
- alts: Printed first page of a journal issue headed JOURNAL DE PHYSIQUE, DE CHIMIE ET D'HISTOIRE NATURELLE, November 1819, with the title Détermination expérimentale du zéro absolu de la chaleur et du calorique spécifique des gaz, par MM. Desormes et Clément, and an Avertissement below
- caption: **Fig. 13.{n}.** The first page of the memoir of Desormes and Clément on the absolute zero of heat and the specific heat of gases, *Journal de physique*, tome 89, November 1819 (the memoir was submitted in September 1812). Internet Archive item [`journaldephysiqt89`](https://archive.org/details/journaldephysiqt89), leaf 331; public domain by age, no rights field; the file is the one of chapter 11, with the caveat of that chapter's list of images (1441 by 1915 pixels). The list of images says that Carnot cites this memoir; this chapter names only the law of p. 66, equal heat in equal weights of steam, and does not say that the law stands in this memoir. The flask plate of the memoir was not found, and no portrait of Clément or of Desormes was found.

### img-sadi
- section: 13.5
- after: **(13.154) The age.**
- lead: Fig. 13.{n} shows Sadi Carnot at 17, from the painting of 1813 by Boilly.
- files: img/sadi-carnot-boilly-1813.jpg
- alts: Engraved portrait, head and shoulders, of a young man with short wavy hair in a high-collared dark uniform with a row of buttons, on a plain ground
- caption: **Fig. 13.{n}.** Sadi Carnot at 17, in the uniform of the École polytechnique: a lithograph or engraving after the painting of 1813 by Louis-Léopold Boilly (1761 to 1845), reproduced in the 1878 edition of his book (the date field of the page is 1878, the date of the reproduction). The reproducer is not named and the holder of the original painting is not printed. The file is the same as the one of chapter 17. Google Books copy, id YcY9AAAAMAAJ ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Sadi_Carnot_Boilly_1813.jpg), public domain by the age of the painter; 1280 by 1726 pixels). Sadi Carnot was born on Wednesday 1 June 1796 (§13.5).

### img-clapeyron-lame
- section: 13.6
- after: **(13.222) The life of Clapeyron to 1832.**
- lead: Fig. 13.{n} shows Émile Clapeyron and Gabriel Lamé, the two engineers who left for Russia in 1820.
- files: img/clapeyron-photo-ch17-reused.jpg ;; img/lame-portrait-19c.jpg
- alts: Small black-and-white photograph of an older man with white hair, seated, reading a printed sheet held in both hands ;; Black-and-white portrait print of an older man in a dark cap and round spectacles, a dark coat and a bow cravat, seated in an armchair, in an oval vignette
- caption: **Fig. 13.{n}.** Left: Émile Clapeyron, seated and reading a printed sheet, a photograph (268 by 326 pixels) dated between 1839 and 1864 by the list of images of chapter 17; the Commons date "about 1834" is wrong for a photograph. Source: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Clapeyron-reading.jpg), photograph of the École des mines (ENSMP) through a page of annales.org; public domain (PD-old); the file is the one of chapter 17. It is small. Right: Gabriel Lamé, an older man seated in an armchair, in a dark cap, round spectacles, a dark coat and a bow cravat, a portrait print (483 by 715 pixels). The list of images of this chapter has no entry of its own for this file: author, date, holder and licence of the file used are not given there. Its list of rejected files names a Commons file of the same portrait, "Gabriel Lamé.jpg" (PD-Art, with a Colorado State University course page as source), and says that the file used is "Gabriel-Lamé.jpeg". The identity rests on those file names. It must be checked, with the author, the date and the holder, before print. Neither picture is of 1820.

### img-railway
- section: 13.6
- after: Four facts of this paragraph fix the position of the memoir.
- lead: Fig. 13.{n} shows the Paris to Saint-Germain railway in a print of 1837, to set beside the joint memoir on railways that the two engineers wrote in June 1832.
- files: img/paris-saint-germain-railway-1837.jpg
- alts: Wide lithograph of a railway line on a series of arched bridges and embankments with the buildings of the Paris terminus at the left and a small locomotive with a train of carriages on the line
- caption: **Fig. 13.{n}.** The Paris to Saint-Germain line: the Paris terminus, the bridges, and a locomotive with a train of carriages; a lithograph by Victor Hubert (born 1786), dated 1837 by the Commons file page. The uploader photographed the print, so the photograph is the uploader's and the print is public domain by age ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Victor_Hubert_-_Paris-Saint_Germain_Railway_1837.jpg), 1280 by 651 pixels). The list of images says that Clapeyron and the Flachats worked on this line. The text of this chapter does not name the line, and the print does not show the engineers; it is a view of a railway of the years of the memoir (§13.6).

### img-clapeyron-p153
- section: 13.6
- after: **(13.220) The print.**
- lead: Fig. 13.{n} shows the first page of the memoir of Clapeyron in the copy that this section reads.
- files: img/clapeyron-1834-p153-first-page.jpg
- alts: Printed page with the title MÉMOIRE SUR LA PUISSANCE MOTRICE DE LA CHALEUR, PAR E. CLAPEYRON, INGÉNIEUR DES MINES, the sign § I. and the first paragraph, Il est peu de questions plus dignes de fixer l'attention, with the signature XXIIIe Cahier and the number 20 at the foot
- caption: **Fig. 13.{n}.** The first page of the *Mémoire sur la puissance motrice de la chaleur* by E. Clapeyron, "ingénieur des mines", in the XXIIIe cahier of the *Journal de l'École polytechnique*, printed p. 153 (leaf 1 of the 39 leaves of the copy): "§ I.", and the opening paragraph, "Il est peu de questions plus dignes de fixer l'attention...". The foot carries the mark "XXIIIe Cahier." with the number 20 (§13.6). The copy is a PDF of 39 leaves cut from the cahier, kept on a personal university page ([address of the copy](https://academicweb.nd.edu/~powers/ame.20231/clapeyron1834.pdf)), rendered at 130 dpi; it is not the scan of the holder of the original. It prints no licence and no year; the year 1834 is read from the German heading and Barbin. The author died in 1864 and the cahier is of 1834: public domain by age. The printed page is the leaf plus 152 (1849 by 2774 pixels).

### img-clapeyron-plate
- section: 13.6
- after: The work of the four steps is read from the picture as follows
- lead: Fig. 13.{n} shows the plate of the memoir, whose figure 1 is the circle of four operations of this subsection.
- files: img/clapeyron-1834-plate-p190.jpg
- alts: Printed plate headed Journal de l'École Polytechnique XXIIIme Cahier, page 190, with five numbered figures of curves and rectangles drawn on axes, the first at the upper left showing two crossing pairs of curves bounding a four-sided figure
- caption: **Fig. 13.{n}.** The plate of the memoir, leaf 39 of the same copy, headed "Journal de l'École Polytechnique XXIIIme Cahier, page 190", with five figures and no legend (§13.6). Fig. 1 is the circle of four operations drawn in the plane of the volume (horizontal axis, X) and the pressure (vertical axis, Y), with two curves at constant temperature (C to E, F to K) and two curves of expansion and compression without heat (E to F, K to C); figs. 2 to 5 are the parallelogram and the figures at constant volume. The plate has no engine. Some specks of the scan show at the top. The English translation of 1837 and the German translation of 1843 redraw the figures (German figs. 13 to 17 on Taf. II); those are not shown. Source and licence as for the first page: a university copy, public domain by age (1849 by 2774 pixels).

### img-dulong
- section: 13.6
- after: **(13.206) The join with chapter 12.**
- lead: Fig. 13.{n} shows Dulong, whose two printed documents this paragraph takes from chapter 12, and the first page of his memoir with Petit of 1819.
- files: img/dulong-engraving-ostwald-reused.jpg ;; img/petit-dulong-1819-p395-reused.jpg
- alts: Oval line engraving, head and shoulders, of a man with wavy hair, a dark high-collared coat and a white cravat, in a dotted oval border, with no name printed on it ;; Printed page headed 395 with the title Recherches sur quelques points importans de la théorie de la chaleur, the line Par MM. Petit et Dulong, the line Présentées à l'Académie des Sciences le 12 avril 1819, and a footnote
- caption: **Fig. 13.{n}.** Left: Pierre Louis Dulong, an oval line engraving, head and shoulders. No name is printed on the image: the identity rests on the title of the Commons file, "Pierre Louis Dulong". It is a reproduction in Wilhelm Ostwald's *Elektrochemie* (1895, the Commons date; the edition year is not checked), not the print itself; the engraver and the date of the print are not named. Public domain by age; the file is the one of chapter 12 (1280 by 1688 pixels). Right: printed p. 395 of the memoir of Petit and Dulong, "Recherches sur quelques points importans de la théorie de la chaleur", "Présentées à l'Académie des Sciences le 12 avril 1819", *Annales de chimie et de physique*, tome 10, leaf 399 of the Internet Archive item [`s3id13207780`](https://archive.org/details/s3id13207780) (Wellcome Library copy, Public Domain Mark 1.0; 1091 by 1909 pixels); the file is the one of chapter 12, and the names stand there in the order Petit, Dulong. Chapter 12 reads that memoir (§12.5). This chapter takes from Dulong the documents of 1829 and 1830 (§13.6) and does not quote this page.

### fig-invC
- section: 13.7
- after: **(13.262) The result of the test.**
- lead: Fig. 13.{n} draws the three series of 1/C of the memoir against the modern J/T, and the products of 1/C and 267 plus t.
- files: fig/fig-invC.svg
- alts: Left, 1/C in kg m per unit of heat per degree against t from 0 to 156.8: the series A, B and C as printed (at 0 degrees 1.410, 1.410 and 1.586; at 156.8 degrees 1.076, 1.078 and 1.072) lie close to a falling curve for the modern J/T from 1.5630 to 0.9930, except series C at 0 and at 35.5 degrees; right, the products (1/C)(267+t) of the three series, between 376.5 and 456.9, with none of them constant and a dashed line at 426.93
- caption: **Fig. 13.{n}.** Left: the values of 1/C, in kg m per unit of heat per degree, at the five temperatures of the memoir (0, 35.5, 78.8, 100 and 156.8 degrees). Series A: p. 181 and p. 183 (1,410; 1,365; 1,208; 1,115; 1,076), orange dots. Series B: the right column of p. 185 (1,410; 1,365; 1,208; 1,106; 1,078), teal squares. Series C: the left column of p. 185 (1,586; 1,292; 1,142; 1,102; 1,072), violet triangles. The line is the modern J/T, 426.93 over 273.15 plus t (1.5630, 1.3832, 1.2131, 1.1441 and 0.9930 at the five temperatures); the memoir has no value of the absolute temperature. Right: the product (1/C)(267 + t) of each series, as (13.259) to (13.261) print it: A 376.5 to 456.0 (spread 21.1 per cent, mean 414.5), B 376.5 to 456.9 (21.4 per cent, mean 414.0), C 390.8 to 454.3 (16.2 per cent, mean 413.6). None of the three is constant, and the dashed line is the modern 426.93 kg m per unit of heat. Drawn by this book from the tables of §13.7.

### img-hippolyte
- section: 13.9
- after: The letter introduces a new edition
- lead: Fig. 13.{n} shows two portraits of Hippolyte Carnot, who signs the letter of 30 November 1878.
- files: img/hippolyte-carnot-deveria-1848.jpg ;; img/hippolyte-carnot-nadar.jpg
- alts: Lithograph portrait, three-quarter length, of a man with dark hair and side whiskers in a dark coat, on a sheet with a printed label and a signature below ;; Sepia photograph of a seated man in his fifties with a white beard in a dark coat, an ink note at the top right
- caption: **Fig. 13.{n}.** Hippolyte Carnot. Left: the deputy of 1848 in the "Galerie des représentants du peuple", a lithograph by Achille Devéria (1800 to 1857); the label reads "LAZARE, HIPPOLITE, CARNOT. Né à St Omer le 6 Avril 1801. Ancien Ministre de l'Instruction Publique", with his signature; the holder is the Musée Carnavalet (Paris Musées); the terms of image use of the Carnavalet were not read ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Dev%C3%A9ria_-_portrait_de_Lazare-Hippolyte_Carnot_02.jpg), public domain by the age of the artist; 1280 by 1718 pixels). The label names the sitter; it is the best-documented portrait of him in the list of images. Right: a seated man with a white beard, an albumen photograph by Nadar (Félix Tournachon, 1820 to 1910), dated 1854 to 1860 by the Commons file page, with an ink inscription at the upper right that reads "Carnot père" ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Nadar_-_Lazare_Hippolyte_Carnot.jpg), public domain by the age of the artist; 515 by 650 pixels). The identity rests on the Joconde record of the Ministry of Culture and on the file title; the inscription does not name him. Neither portrait is of 1878, when he was 77 (§13.9).

### fig-J
- section: 13.9
- after: **(13.367) What the reconstruction shows.**
- lead: Fig. 13.{n} draws the values of the work of one unit of heat that this section meets, in kg m per unit of heat.
- files: fig/fig-J.svg
- alts: Dot plot on a horizontal axis from 360 to 466 kg m: Mayer's 365, the letter's 370, 370.37, a shaded interval 369.69 to 371.06, four reconstructed values 370.89, 372.00, 372.465 and 374.44, the 425 of the letter at 425 and the modern 426.93
- caption: **Fig. 13.{n}.** The values of the work of one unit of heat, in kg m per unit of heat, that §13.9 sets side by side. Grey: Mayer's "365 kilogrammètres" of 1842, as the letter of 1878 prints it. Orange: the "370" that the letter prints, and 1000/2,70 = 370.37; the shaded band is the rounding interval of the note, 369.69 to 371.06. Teal: the four values that the inputs of pp. 60, 80 and 81 of the book of 1824 give, 370.89 (the unrounded product of p. 80, which rounds to 2,70), 372.00, 372.465 and 374.44 (which round to 2,69, 2,68 and 2,67) in the table of (13.367). Blue: the 425 that the letter calls "généralement adopté" since the experiments of Joule. White: the modern 426.93, the kilocalorie IT converted with the kilogram-force; 370.37 is 13.2 per cent below it, Mayer's 365 is 14.5 per cent below, and the 425 is 0.45 per cent below. Drawn by this book from the numbers of §13.9.
