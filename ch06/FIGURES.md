# Figure plan of chapter 6

Drawn figures (7) are made by `code/ch06/figures.py` (files in `ch06/fig/`). Photographs and scans are the files of `ch06/img/`, each used once.
`code/ch06/add_figures.py` reads this file and inserts each figure into `chapter06.md`, after the paragraph that starts with the `after` text.
The `section` field is checked against the nearest heading `## 6.k` above the anchor (`head` = before `## 6.1`). `{n}` becomes the number by order of appearance.
Each caption keeps the caveat of its entry in `ch06/img/MANIFEST.md`. A fact from the chapter, not from the picture, names its section.
Licence statements come from the manifest. Image links in the captions are the Source lines of the manifest, with `(` and `)` written as `%28` and `%29`.
Where the chapter has no text on the subject of an image (Somerset House, the plate of 1789), the caption says so; the image is placed beside the person or the place that the nearest paragraph names, and the caption does not claim more than the manifest.

### fig-timeline
- section: head
- after: The chapter does not say that Cavendish discovered hydrogen
- lead: Fig. 6.{n} shows the dated events of the chapter in time order.
- files: fig/fig-timeline.svg
- alts: Timeline from 1781 to 1789 with 15 dated events of Cavendish and Blagden, Watt, Lavoisier, Monge and Meusnier, and the Royal Society office, from the letter of Warltire on 18 April 1781 to the sale of the Traité in March 1789
- caption: **Fig. 6.{n}.** The events of the chapter, 1781 to 1789. A dot is an event with a date. Colours group the persons: Cavendish and Blagden, Watt, Lavoisier with Monge and Meusnier, and the office of Blagden at the Royal Society. Each date is the one that the section named in brackets prints; the entry of Blagden at the eudiometer on 28 November 1782 is a diary seen through a biography (§6.1), and the entry for March 1789 uses 1 March as the book's reference day, not a date of a source (§6.9). Fifteen events are drawn from the dates that the chapter prints; the chapter holds more. Drawn by this book from the dates of those sections.

### img-cavendish-eudiometer-1783
- section: 6.1
- after: That paper, "An Account of a new Eudiometer"
- lead: Fig. 6.{n} shows the first page of the paper on the eudiometer that the paragraph above names.
- files: img/cavendish-eudiometer-1783-p106.jpg
- alts: Printed page 106 of Philosophical Transactions with the heading VIII, An Account of a new Eudiometer, by Mr. Cavendish, F. R. S., Read January 16, 1783, and the first paragraphs in old type with a large initial letter
- caption: **Fig. 6.{n}.** The first page (p. 106) of "An Account of a new Eudiometer. By Mr. Cavendish, F. R. S.", *Philosophical Transactions* 73, read 16 January 1783, from the scan of the Internet Archive (item `jstor-106483`, page image 1; [archive.org](https://archive.org/details/jstor-106483), public domain by age; the scan is the JSTOR Early Journal Content file, which carries the JSTOR notice that it may be redistributed for non-commercial purposes). The page is shown as printed; the chapter reads the paper in §6.1.

### fig-eudiometer
- section: 6.1
- after: **(6.13) The table of p. 131 and a line through it.**
- lead: Fig. 6.{n} draws the first table of p. 131, the test by the first method against the standard of the air, with the line that the paragraph above fits through it.
- files: fig/fig-eudiometer.svg
- alts: Scatter of ten points of the test against the standard of the air, from 0 to 4.8 on the standard, lying close to a rising line, with the point at 2.39 and 2.45 marked as the largest departure
- caption: **Fig. 6.{n}.** The ten entries of the table of p. 131 (dots), the least-squares line of this book, test = 0.058 + 1.0258 standard (orange), and the line test = standard (dashed). The largest departure from that line is 0.060, at the entry 2.39 and 2.45 (middle bottle); at the standard 1.00 the table has 1.11 and 1.08, and the mean of the 60 days is 1.082. The test is .22 above the standard at 4.8 and .07 above it at .0. The line is a fit by this book through the printed entries; it is not a line of the paper. Drawn by this book.

### img-muirhead-1846
- section: 6.2
- after: The documents are letters, and the book has them only as extracts.
- lead: Fig. 6.{n} shows the title page of the book in which the extracts of the paragraph above were printed.
- files: img/muirhead-1846-title.jpg
- alts: Title page of a book with the title Correspondence of the late James Watt on his discovery of the theory of the composition of water, with a letter from his son, edited by James Patrick Muirhead, London, John Murray, 1846
- caption: **Fig. 6.{n}.** The title page of *Correspondence of the late James Watt on his discovery of the theory of the composition of water. With a letter from his son*, edited by James Patrick Muirhead (London: John Murray; Edinburgh: William Blackwood and Sons, 1846), from the scan of the University of California Libraries at the Internet Archive (item `correspondenceof00wattrich`, page image 10; [archive.org](https://archive.org/details/correspondenceof00wattrich), marked "not in copyright" in the US by the Internet Archive record). The scan carries the stamp of the library on the page.

### img-watt-workroom
- section: 6.2
- after: James Watt, instrument maker and engine builder, was 47 years 3 months 7 days old on 26 April 1783
- lead: Fig. 6.{n} shows a later painting of the workroom of Watt at Heathfield Hall (the Commons description); the chapter has no text on the room.
- files: img/watt-workroom-pratt-1889.jpg
- alts: Painting of a crowded workroom with a window at the left, benches, a large wheel, shelves of jars and a row of busts on the right
- caption: **Fig. 6.{n}.** The workroom of James Watt at Heathfield Hall, a painting of 1889 by Jonathon Pratt (Commons description). It was painted 70 years after Watt died in 1819; it is a reconstruction of the room, not a view of the 1780s ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:James_Watt%27s_Workroom_by_Jonathon_Pratt.jpg), public domain; the holder is not stated on the Commons record).

### img-monge
- section: 6.4
- after: Gaspard Monge, a supporting person, was born on 9 May 1746
- lead: Fig. 6.{n} shows two likenesses of Gaspard Monge, whose run at Mézières is the subject of this section.
- files: img/monge-dutertre-c1798.jpg ;; img/monge-delpech-litho.jpg
- alts: Drawing in a circle of a man seen in profile to the right, with long hair tied at the back and a high collar ;; Lithograph of a man with tousled hair, seen from the front, head and shoulders, in a dark coat with a white cravat, signed Lith. de Delpech
- caption: **Fig. 6.{n}.** Gaspard Monge. Left: drawn and engraved by André Dutertre, circa 1798 to 1799 (Commons description: "durant l'expédition d'Égypte"), about ten years after the period of the chapter, 1781 to 1789; a likeness of Monge in later life ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Gaspard_Monge_par_Andr%C3%A9_Dutertre.jpg), public domain). Right: a lithograph by François-Séraphin Delpech; the Commons date is "19th century" (the date template gives about 1850), so it is a later print and not a likeness of the 1780s ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Gaspard_monge_litho_delpech.jpg), public domain).

### fig-monge
- section: 6.4
- after: The 98.55 grains are 5.234 g at 53.115 mg to the grain
- lead: Fig. 6.{n} draws the weights of Monge's run in grains, poids de marc, with the 98.55 grains that are missing.
- files: fig/fig-monge.svg
- alts: Horizontal bars in grains: the two gases 442.03 and 1786.53 add to 2228.56, the corrected total printed as 2187.56, and the products 1917.1 of liquor and 171.91 of extracted air adding to 2089.01, a gap of 98.55 at the right end
- caption: **Fig. 6.{n}.** The weights of the run of Monge at Mézières, 1783, in grains (poids de marc). Top bar: the inflammable air, 442.03, and the dephlogisticated air, 1786.53, which sum to 2228.56. Second bar: the total corrected for the barometer, printed 2187.56 (this book computes 2187.92). Third bar: the liquor, 1917.1, and the extracted air, 171.91, which sum to 2089.01. The difference of 2187.56 and 2089.01 is 98.55 grains, 4.51 per cent of the corrected total. Drawn by this book from the numbers of this section.

### img-cavendish-1784-somerset
- section: 6.5
- after: On Thursday 15 January 1784 Henry Cavendish
- lead: Fig. 6.{n} shows the first page of the paper of 15 January 1784 and a later view of Somerset House.
- files: img/cavendish-experiments-on-air-1784-p119.jpg ;; img/somerset-house-rms-19c.jpg
- alts: Printed page 119 of Philosophical Transactions with the heading XIII, Experiments on Air, by Henry Cavendish, Esq., F. R. S. and S. A., Read Jan. 15, 1784, and the first two paragraphs in old type ;; Pencil drawing of the front of a large classical building with rows of windows, a balustrade and chimneys
- caption: **Fig. 6.{n}.** Left: the first page (p. 119) of "Experiments on Air. By Henry Cavendish, Esq. F. R. S. & S. A.", *Philosophical Transactions* 74, read 15 January 1784, from the Internet Archive (item `jstor-106582`, page image 1; [archive.org](https://archive.org/details/jstor-106582), public domain by age; JSTOR Early Journal Content file, with the JSTOR notice for non-commercial redistribution). Right: Somerset House, a pencil drawing (the Commons title says "as seen from Waterloo Bridge") by William Lionel Wyllie (1851 to 1931), Royal Museums Greenwich PV2023; the Commons date is "19th century" and the artist's dates put the view at 1870 or later, so it is a later view of the building. The Royal Society met at Somerset House from 1780 (a statement of the image report that this book did not check), and the chapter has no text on the building ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Somerset_House_RMG_PV2023.jpg), public domain).

### fig-ratios
- section: 6.5
- after: **(6.138) The sensitivity.**
- lead: Fig. 6.{n} draws the twelve ratios of the table that the paragraph above computes.
- files: fig/fig-ratios.svg
- alts: Grouped bars for four pairs of premises and three readings A, B and C, the ratio of 135 grains of water to the weight of the two airs, from 0.329 to 1.336, with a dashed line at the ratio 1
- caption: **Fig. 6.{n}.** The ratio of the 135 grains of water to the weight of the two airs, $\Gamma/(M_i + M_d)$ with $\Gamma$ = 135 grains and $N$ = 8410, for the twelve cases of (6.137) and (6.138): three readings of the volumes (A, B, C) and four pairs of premises $d_a$, $d_v$ (800 and 1; 800 and 1.1247; 850 and 1; 850 and 1.1247). The twelve values run from 0.329 to 1.336 (printed 0.363, 0.329, 0.382, 0.346, 0.610, 0.552, 0.641, 0.581, 1.270, 1.150, 1.336 and 1.211); the dashed line is the ratio 1, water equal to the two airs. Drawn by this book from the recomputed cases.

### img-letters-persons
- section: 6.6
- after: The documents are of one kind.
- lead: Fig. 6.{n} shows portraits of two writers of the letters that this section lists, Joseph Banks and Jean-André De Luc.
- files: img/banks-reynolds-c1773.jpg ;; img/de-luc-rcp-1816.jpg
- alts: Painted portrait of a young man in a red coat with fur trim, seated at a table with papers, a quill, an ink stand and a globe, with a stormy sky in a window behind ;; Painted portrait of an old man with white hair in a dark coat, half length, holding a pair of spectacles in his hand
- caption: **Fig. 6.{n}.** Left: Joseph Banks (1743 to 1820), by Joshua Reynolds; the Commons date template gives circa 1771 to 1773 and the file title 1773; attribution and date are as given on Commons and were not checked against a holder record ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Joseph_Banks_1773_Reynolds.jpg), public domain). Right: Jean-André De Luc (1727 to 1817), an anonymous portrait of 1816 at the Royal College of Physicians (accession X260, from the file title); the identification rests on the Commons title and the holder record, and the portrait is a late likeness, since De Luc died in 1817 ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Unknown_artist_-_Jean_Andre_De_Luc_%281727%E2%80%931817%29_-_X260_-_Royal_College_of_Physicians.jpg), public domain).

### img-watt-thoughts-1784
- section: 6.6
- after: James Watt was 48 years 3 months 10 days old on 29 April 1784
- lead: Fig. 6.{n} shows the first page of the letter of Watt to De Luc as it was printed in 1784.
- files: img/watt-thoughts-1784-p329.jpg
- alts: Printed page 329 of Philosophical Transactions with the heading XXV, Thoughts on the constituent parts of water and of dephlogisticated air, in a letter from Mr. James Watt, Engineer, to Mr. De Luc, F. R. S., Read April 29, 1784, and the beginning of the letter, Dear Sir, Birmingham, November 26, 1784
- caption: **Fig. 6.{n}.** The first page (p. 329) of "Thoughts on the Constituent Parts of Water and of Dephlogisticated Air; With an Account of Some Experiments on That Subject. In a Letter from Mr. James Watt, Engineer, to Mr. De Luc, F. R. S.", *Philosophical Transactions* 74, read 29 April 1784, from the Internet Archive (item `jstor-106594`, page image 1; [archive.org](https://archive.org/details/jstor-106594), public domain by age; JSTOR Early Journal Content file, with the JSTOR notice for non-commercial redistribution). The page heads the letter "Read April 29, 1784" and "Birmingham, November 26, 1784"; the two dates cannot both hold, and §6.6 lists the letter under 26 November 1783 (the Sequel says "my letter to you of the 26th of November last"; Watt calls both papers misdated in his letter of 27 June 1786, (6.174)). The chapter also records Watt's own revision of the letter (6.177).

### fig-letters
- section: 6.6
- after: **(6.176) Ages, and the words of Watt.**
- lead: Fig. 6.{n} draws the dated letters and readings of this section in time order.
- files: fig/fig-letters.svg
- alts: Timeline from April 1783 to November 1784 with 23 dated letters and readings, coloured by who writes: Watt, another person, or the reading at the Royal Society
- caption: **Fig. 6.{n}.** The 23 dated letters and readings of §6.6, 26 April 1783 to 11 Nov. 1784. Orange: Watt writes; teal: another person writes (Kirwan, De Luc, Banks and Blagden); pink: a letter is read at the Royal Society. The interval from the letter of Watt to Priestley of 26 April 1783 to its reading on 22 April 1784 is 362 days, and the interval from the reading of the paper of Cavendish on 15 January 1784 to the reading of the letter to De Luc on 29 April 1784 is 105 days. Each date, with its weekday, is a line of the list of §6.6. Drawn by this book.

### img-berthollet-1785
- section: 6.8
- after: Claude-Louis Berthollet enters this section as a person of the French side.
- lead: Fig. 6.{n} shows a portrait of Berthollet.
- files: img/berthollet-dpla-c1888.jpg
- alts: Engraved portrait in an oval of an older man in a dark coat with a decoration on the lapel, on a sheet with the signature Berthollet below
- caption: **Fig. 6.{n}.** Claude-Louis Berthollet, a portrait of circa 1888 by Heinrich Riffarth (Commons), made about 66 years after his death in 1822. The Commons description gives 1748 to 1822 as his life dates (the sources of this chapter conflict on 1748 and 1749); the identification rests on the record of the Digital Public Library of America, and the portrait is not a likeness from life ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Portrait_of_Claude_Louis_Berthollet_-_DPLA_-_e989af230e09f3170b725006ccf6c87a.jpg), public domain).

### img-cavendish-1785
- section: 6.8
- after: The first paragraph of the paper names its own earlier paper.
- lead: Fig. 6.{n} shows the first page of the paper of 2 June 1785.
- files: img/cavendish-experiments-on-air-1785-p372.jpg
- alts: Printed page 372 of Philosophical Transactions with the heading XXIII, Experiments on Air, by Henry Cavendish, Esq., F. R. S. and A. S., Read June 2, 1785, and the first paragraphs in old type
- caption: **Fig. 6.{n}.** The first page (p. 372) of "Experiments on Air. By Henry Cavendish, Esq. F.R.S. and A.S.", *Philosophical Transactions* 75, read 2 June 1785, from the Internet Archive (item `jstor-106766`, page image 1; [archive.org](https://archive.org/details/jstor-106766), public domain by age; JSTOR Early Journal Content file, with the JSTOR notice for non-commercial redistribution). The page names the paper of the previous volume that §6.8 reads.

### img-kirwan
- section: 6.9
- after: **A use of work, not a tie.**
- lead: Fig. 6.{n} shows a portrait of Richard Kirwan and the title page of the edition of his Essay on Phlogiston with the notes named in the paragraph above.
- files: img/kirwan-portrait-1915.jpg ;; img/kirwan-essay-phlogiston-title-1789.jpg
- alts: Black and white portrait of a man in a dark coat seated at a desk with a quill, an ink stand and an open book, small file ;; Title page of An Essay on Phlogiston and the Constitution of Acids by R. Kirwan, a new edition with notes by de Morveau, Lavoisier, de la Place, Monge, Berthollet and de Fourcroy, London, 1789
- caption: **Fig. 6.{n}.** Left: Richard Kirwan (1733 to 1812), a portrait with the Commons date 1915 (the date of the file; the date of the original portrait is not given, so no date is given for the likeness) by Henry Fitz-Patrick Berry (Commons attribution); a small file, 413 by 504 pixels ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Kirwan_Richard_portrait.jpg), public domain). Right: the title page of *An Essay on Phlogiston, and the Constitution of Acids* by R. Kirwan, "a new edition", with notes by de Morveau, Lavoisier, de la Place, Monge, Berthollet and de Fourcroy, translated into English "with additional remarks and replies, by the author" (London: J. Johnson, 1789). The copy has handwritten notes on the title page that were not read ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Essay_on_Phlogiston_Richard_Kirwan_RGNb10340439.01.tp_1789.tif), public domain).

### img-traite
- section: 6.9
- after: Antoine-Laurent Lavoisier was 45 years 2 months 0 days old on 26 Oct. 1788
- lead: Fig. 6.{n} shows the title page of the Traité, a photograph of an open copy at Planche IV, the whole plate, and the title page of the Méthode of 1787 that the paragraph above names.
- files: img/lavoisier-traite-1789-3895821.jpg ;; img/lavoisier-traite-1789-title.jpg ;; img/lavoisier-traite-1789-tome2-pl4.jpg ;; img/methode-nomenclature-1787-title.jpg
- alts: Title page of the Traité élémentaire de chimie, tome premier, Paris, Cuchet, 1789, new edition ;; Photograph of an open old book in a display case, with a folded plate of chemical apparatus across the right-hand pages and a blank left page ;; Engraved plate IV of the Traité with seventeen numbered figures of glass apparatus: a retort and receivers joined by tubes, bell jars over a trough, a large round balloon on a tripod, bottles and a bladder ;; Title page of the Méthode de nomenclature chimique, proposed by MM. de Morveau, Lavoisier, Berthollet and de Fourcroy, with a new system of characters by Hassenfratz and Adet, Paris, Cuchet, 1787
- caption: **Fig. 6.{n}.** The Traité and the Méthode. First: the title page of the *Traité élémentaire de chimie* (Paris: Cuchet, 1789), tome premier, "Nouvelle édition", the first page of a TIF scan; the holder is not stated on the Commons record, file title 3895821 ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Lavoisier_-_Trait%C3%A9_%C3%A9l%C3%A9mentaire_de_chimie,_1789_-_3895821_F.tif), public domain). Second: a photograph of an open copy in a display case, showing Planche IV, not the title page; the photographer is not named and the rights of the photographer were not checked beyond the Commons licence field ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Antoine_Lavoisier_Trait%C3%A9_%C3%89l%C3%A9mentaire_de_Chimie_1789.jpg), public domain). Third: Planche IV, whole, from the copy of the Francis A. Countway Library of Medicine at the Internet Archive (item `traitlmentairede02lavo`, page image 354; [archive.org](https://archive.org/details/traitlmentairede02lavo), 1789, public domain by age; the record gives no rights statement). The OCR of tome 1 (item `traitlmentairede01lavo`) cites "planche IV, fig. 5" for the balloon "de cristal" of "30 pintes environ" in the experiment titled "Recomposition de l'eau"; the plate was seen by eye for this figure and carries the line "Paulze Lavoisier Sculp." at the lower right (the signature that Grimaux reports, §6.9), and the chapter's own notes say that the plates were not read and has no text on this plate. Fourth: the title page of *Méthode de nomenclature chimique* (Paris: Cuchet, 1787), from the copy of the Royal College of Physicians, London, at the Internet Archive (item `b2803806x`, page image 8; [archive.org](https://archive.org/details/b2803806x), public domain mark of the record); the chapter says that the Méthode was not opened.

### fig-fermentation
- section: 6.9
- after: The oxygen has $\Delta_e$
- lead: Fig. 6.{n} draws the four differences, out minus in, that the paragraph above computes for the table of the Traité.
- files: fig/fig-fermentation.svg
- alts: Four bars of out minus in, in grains: oxygen minus 19963.36, hydrogen plus 20073.30, carbone plus 72, azote minus 181.94, with a note that the four differences sum to 0 and that 510 livres stand on each side
- caption: **Fig. 6.{n}.** Out minus in, by element, for the table of the fermentation in the Traité (tome 1, pp. 143 to 148; the lines of p. 144 against p. 148), in grains, poids de marc: "oxygène" −19963.36, "hydrogène" +20073.30, "carbone" +72 and "azote" −181.94. The four differences sum to 0, since both sides of the table total 510 livres; the table closes in its totals and does not close by element ((6.257), (6.257a)). Drawn by this book from the rows of the table that §6.9 prints.

### fig-shares
- section: 6.9
- after: The values run from 11.19 to 19.8 per cent
- lead: Fig. 6.{n} draws the six values of the share of hydrogen in water that the table above lists.
- files: fig/fig-shares.svg
- alts: Six horizontal bars of the share of hydrogen in the weight of water, per cent: Lavoisier 13.13, Meusnier one sixth 16.7 and one seventh 14.3, Monge 19.8, the Traité 15, and a modern reference 11.19
- caption: **Fig. 6.{n}.** The share of hydrogen in the weight of water, in per cent, as the chapter lists it (N3 and (6.193)): Lavoisier, *Mémoires* 1781 p. 474, 13.13 (§6.3); Meusnier, *Mémoires* 1781, one sixth, 16.7, and one seventh, 14.3 (§6.7); Monge, 19.8, computed by this book from his weights (§6.4); the Traité, tome 1 p. 100, 15 (§6.9); and a modern reference of 11.19, computed by this book from the atomic weights H 1.008 and O 15.999, an [assumption] used for end checks only. The largest of the values is 1.77 times the smallest. Drawn by this book.
### img-meusnier
- section: 6.7
- after: Jean-Baptiste Meusnier de la Place was born at Tours
- lead: Fig. 6.{n} shows two drawings that carry the name of Meusnier, whose life the paragraph above gives.
- files: img/meusnier-airship-1784.jpg ;; img/meusnier-balloon-plate7-1783.jpg
- alts: Black and white drawing of a long elliptical balloon with a net and a row of ropes hanging from it to a small car ;; Page of a printed plate with geometric diagrams of circles, triangles and an ellipse with letters, for the figures 2 to 6 of the observations of a balloon
- caption: **Fig. 6.{n}.** Left: an airship designed by Jean-Baptiste Marie Meusnier de La Place (1754 to 1793), a drawing of 1784 (Commons date; author given as Meusnier); the chapter names his elliptical balloon of 1784 and does not use it (§6.7); the file is small, 450 by 301 pixels, and the original source of the drawing was not checked ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Airship_designed_by_Jean-Baptiste_Marie_Meusnier_de_La_Place.jpg), public domain). Right: Plate 7, "Meusnier's observations of the hydrogen balloon, August 27, 1783 (figs. 2-6)", a plate in the work of Faujas de Saint-Fond on the balloon of 1783, from the Science History Institute through the Digital Public Library of America; the chapter has no text on the balloon of 27 August 1783 ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Plate_7-_Meusnier%E2%80%99s_observations_of_the_hydrogen_balloon,_August_27,_1783_%28figs._2-6%29_-_DPLA_-_8bd1c99caca559cc353c7f315fb93a30.jpg), public domain). No portrait of Meusnier was found.

### img-arcueil
- section: 6.8
- after: The four marks of Berthollet's life, from the sources opened
- lead: Fig. 6.{n} shows the title page of the first volume of the Mémoires of the Société d'Arcueil and a postcard of a house at Arcueil, named by the paragraph above only as the place Arcueil.
- files: img/arcueil-memoires-vol1-1807-title.png ;; img/arcueil-chateau-laplace-1905.jpg
- alts: Title page of Mémoires de Physique et de Chimie, de la Société d'Arcueil, tome premier, Paris, J. J. Bernard, quai des Augustins, 1807 ;; Sepia postcard of a large house with a steep roof and tall windows among trees, with a handwritten message in ink along the left side and a stamp at the top right
- caption: **Fig. 6.{n}.** Left: the title page of *Mémoires de Physique et de Chimie, de la Société d'Arcueil*, tome premier (Paris: J. J. Bernard, 1807), 1807 being the year of the volume; the page is a later scan and the Commons record names no holder ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:M%C3%A9moires_de_Physique_et_de_Chimie,_de_la_Soci%C3%A9t%C3%A9_d%E2%80%99Arcueil_Titlepage_Volume_1.png), public domain). Right: a postcard postmarked 1905, "Arcueil-Cachan. Collège Albert-le-Grand. Ancien Château Colbert de Laplace", by an anonymous maker, from a private postcard collection (Commons credit); it is a view of 1905 and not of the 1780s, and the record does not say where the house of Berthollet stood ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Arcueil.Coll%C3%A8ge_Albert-le-Grand.Ancien_ch%C3%A2teau_Colbert_de_Laplace.1905.jpg), public domain). The chapter names Arcueil in its list of persons and in the marks of the life of Berthollet, and has no text on the Société d'Arcueil or on this house.

### img-soho
- section: 6.8
- after: **(6.226) The journey and the visit.**
- lead: Fig. 6.{n} shows two views of the manufactory of Boulton at Soho, near Birmingham.
- files: img/soho-eginton-1773.jpg ;; img/soho-manufactory-1787.jpg
- alts: Aquatint of a long building with a clock tower seen from a lawn with carts, horses and small figures, with a French title line below ;; Watercolour of a large house with a central block among trees and a lawn, seen along a curved road
- caption: **Fig. 6.{n}.** Left: "Vue des Magazins & appartenants a la Manufacture de Boulton & Fothergill Située a Soho prés de Birmingham en Angleterre", an aquatint over etching of 1773 by Francis Eginton, British Museum ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:View_of_the_manufactory_of_Boulton_%26_Fothergill_in_Birmingham_by_Francis_Eginton_1773.jpg), public domain). Right: "View of the Soho Manufactory near Birmingham", a watercolour of 1787 (Commons date) by an unknown artist, British Library, showing the exterior of the manufactory that Matthew Boulton established in Handsworth parish ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:View_of_the_Soho_Manufactory_near_Birmingham.jpg), public domain). The paragraph above is on the visit of Cavendish and Blagden to Watt at Birmingham in August 1785; no document read for this chapter says that the visit was made at Soho, and the chapter has no text on the manufactory. No image of Soho House, and no image of the Lunar Society that is certainly public domain and certainly of that society, was found.

### img-blagden-papers
- section: 6.1
- after: A secondary source puts the conclusion earlier, in a diary.
- lead: Fig. 6.{n} shows manuscript pages of the Blagden collection at the Royal Society, the collection that holds the diary named in the paragraph above.
- files: img/blagden-royal-society-collection-4.jpg
- alts: Photograph of two open sheets of an album, pale yellow, written over in brown ink in an old hand in close lines
- caption: **Fig. 6.{n}.** Pages of the Blagden collection at the Royal Society, photographed on 19 June 2014 by Mike Peel for WikiProject Royal Society with the permission of the Royal Society Library (Commons). The Commons description says that the Royal Society holds the correspondence, papers and diary of Charles Blagden (Secretary of the Royal Society from 1784 to 1797; the diary has 8 volumes and covers 1771 to 1820); it does not say which pages are shown, and this book did not read them, so the page is not shown to be the entry of 28 November 1782 ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Royal_Society_-_Charles_Blagden_collection_4.jpg), the Commons licence field says public domain; the rights of the photographer for a commercial book were not checked). No portrait of Blagden was found in the public domain.