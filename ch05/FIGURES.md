# Figure plan of chapter 5

22 figures: 9 drawn by `code/ch05/figures.py` (files in `ch05/fig/`) and 13 groups of photographs and scans (the 27 files of `ch05/img/`, each used once).
`code/ch05/add_figures.py` reads this file and inserts each figure into `chapter05.md`, after the paragraph that starts with the `after` text.
The `section` field is checked against the nearest heading `## 5.k` above the anchor (`head` = before `## 5.1`). `{n}` becomes the number by order of appearance.
Each caption keeps the caveat of its entry in `ch05/img/MANIFEST.md`. A fact from the chapter, not from the picture, names its section.
Licence statements come from the manifest. Image links in the captions are the Source lines of the manifest, with `(` and `)` written as `%28` and `%29`.
Where the chapter has no text on the subject of an image (Devonshire House, the group print of 1807 to 1808, the College Mazarin, the respiration drawing, the plate of 1789), the caption says so; the image is placed beside the person or the place that the nearest paragraph names, and the caption does not claim more than the manifest.
The Franklin portrait is used: the chapter names Franklin in the head list, in §5.5 (the paragraph on Priestley's life: Franklin "readily undertook" to supply books, and recommended Priestley to the Royal Society, MEM 50 to 51) and in the end notes; the caption says that he is not a person of the chapter.

### img-cavendish-portraits
- section: head
- after: - Core: Henry Cavendish
- lead: Fig. 5.{n} shows two likenesses of Henry Cavendish and his signature.
- files: img/cavendish-wilson-frontispiece-1851.jpg ;; img/cavendish-portrait-title-only.jpg ;; img/cavendish-signature-wilson-1851.jpg
- alts: Henry Cavendish in a long coat and a round hat, seen in profile from the side, on a plain floor, with his name under the figure ;; Henry Cavendish in a long coat and a round hat, seen in profile from the side, black and white print ;; Henry Cavendish in a long coat and a round hat, seen in profile, with the signature H. Cavendish below
- caption: **Fig. 5.{n}.** Henry Cavendish (1731 to 1810). Left: the frontispiece of Wilson, *Life of the Honourable Henry Cavendish* (1851), an engraving of 1851 after a watercolour of about 1803 by William Alexander, probably by Christian Rosenberg and published by John Weale; the sitter is named by the book's caption and that was not tested, and the print is a likeness after a watercolour, not from life ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:LifeHonHenryCavendishFrntspc.jpg), public domain). Centre: a portrait with no author, date or source stated, known by its title only; the source must be checked before print ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Cavendish_Henry.jpg), public domain). Right: Cavendish's signature, a facsimile taken from Wilson's book of 1851 ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Cavendish_Henry_signature.jpg), public domain).

### fig-timeline
- section: head
- after: The chapter does not say that Cavendish discovered hydrogen
- lead: Fig. 5.{n} shows the dated events of the chapter in time order.
- files: fig/fig-timeline.svg
- alts: Timeline from 1731 to 1778 with 16 dated events of Cavendish, Lavoisier, Priestley, Scheele and Bergman, from the birth of Cavendish at Nice to Lavoisier's second reading of the memoir on the calx of mercury
- caption: **Fig. 5.{n}.** The events of the chapter, 1731 to 1778. A dot is an event with a day. Colours group the persons: Cavendish, Lavoisier, Priestley, Scheele and Bergman. Each date is the one that the section named in brackets prints, in the style that the section states (units table); the date of Cavendish's birth is printed with no style (§5.1). Sixteen events are drawn from the dates that the chapter prints; the chapter holds more. Drawn by this book from the dates of those sections.

### img-cavendish-schools
- section: 5.1
- after: Henry Cavendish was born on 10 October 1731 at Nice
- lead: Fig. 5.{n} shows two prints of the places of Cavendish's schooling named in the paragraph above.
- files: img/hackney-school-reeve-c1820.jpg ;; img/peterhouse-ackermann-1815.jpg
- alts: Engraving of a long brick school building with two large trees and small figures on a lawn, with the title Hackney School ;; Coloured print of the inside of a college hall with panelled walls, a high coffered ceiling, a large window at the far end and a chequered floor
- caption: **Fig. 5.{n}.** Left: Hackney School, an engraving of about 1820 by Richard Gibson Reeve. It is not shown that this is the school of Dr Newcome that Cavendish entered in 1742; the Commons record has the title only ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Hackney_School_Reeve.jpg), public domain). Right: St Peter's College (Peterhouse), Cambridge, a print by Rudolph Ackermann of 1815, an interior view. It is a print of 1815 and not a view of the college in Cavendish's years there, 24 November 1749 to 23 February 1753 (§5.1) ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:St._Peter%27s_College_Cambridge.jpg), public domain).

### img-cavendish-houses
- section: 5.1
- after: The four marks of a life are in the record as follows. The whole of the life is filled except
- lead: Fig. 5.{n} shows a map of the London quarter of Devonshire House, a print of Cavendish's house at Clapham and a group print of 1807 to 1808.
- files: img/devonshire-house-rocque-1746.jpg ;; img/cavendish-clapham-house-1912.png ;; img/men-of-science-1807-walker.jpg
- alts: Detail of an engraved street map with Piccadilly, Devonshire House and its garden among rows of houses ;; Printed page with three small pictures: a house by a pond, a man in a round hat in profile and a long house with a lawn, with the caption Hon. Henry Cavendish and Cavendish House, Clapham ;; Engraving of a large room lined with books, with a crowd of men standing and sitting around a table, a globe on the wall behind
- caption: **Fig. 5.{n}.** Left: Devonshire House on John Rocque's map of London of 1746, a detail. The chapter does not name Devonshire House or the street of Lord Charles Cavendish's house; no portrait of Lord Charles Cavendish and no image of Great Marlborough Street of the 18th century was found ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Devonshire_House_on_John_Rocque%27s_1746_map_of_London.jpg), public domain). Centre: Cavendish and Cavendish House at Clapham, a print in a book of 1912; a later print of the house, not a view of his time ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Hon._Henry_Cavendish_and_Cavendish_House,_Clapham.png), public domain). Right: the group print of men of science of 1807 to 1808, an engraving of 1862 by George Zobel and William Walker, with Cavendish among those shown; the key that names each person is in a separate file and was not used here, and the chapter holds no text on this print ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:MenOfScience1807ZobelAndWalker.jpg), public domain).

### img-cavendish-plates
- section: 5.1
- after: The paper has three parts. Part I (pp. 144 to 159)
- lead: Fig. 5.{n} shows the apparatus of the three papers of 1766 in two plates.
- files: img/cavendish-factitious-air-apparatus-1766.jpg ;; img/cavendish-factitious-air-plate-1766.jpg
- alts: Line drawing of a glass bottle joined by a bent tube through a horizontal tube to a tall inverted vessel standing in a trough of water ;; Page of a plate with four numbered figures of bottles, an inverted vessel in a trough, a bladder on a tube and a tall narrow jar, with a banner of the scanning service under it
- caption: **Fig. 5.{n}.** Cavendish's apparatus for factitious air, 1766. Left: a plate of *Philosophical Transactions*, vol. 56, the file of Commons titled "Cavendish hydrogen"; the plate was not compared with the original plate ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Cavendish_hydrogen.jpg), public domain). Right: Plate VII of the same volume, the plate of the paper at p. 141, from the Internet Archive scan on Commons; page 1 of the PDF, which is the plate and not a title page ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Three_Papers,_Containing_Experiments_on_Factitious_Air,_by_the_Hon._Henry_Cavendish,_F._R._S._%28IA_paper-doi-10_1098_rstl_1766_0019%29.pdf), public domain). The plates show the apparatus of the paper read in §5.1 and §5.2; the apparatus of Part I is described by the paper in its own words.

### fig-bladder
- section: 5.1
- after: with $N_c = 8411.53/842.75 = 9.98$
- lead: Fig. 5.{n} draws the density of the inflammable air by the bladder against the premise on common air, and the six values that the loss of weight gave.
- files: fig/fig-bladder.svg
- alts: Left: a rising curve of the number of times lighter than water against the weight of water over common air from 780 to 880, with points 5485.71 at 800, 9194.37 at 850, and a dashed line at 8411.53 reached at 842.75; right: six printed values from 8300 to 9030 with the four recomputed values, the mean 8756.83 and a band of one standard error
- caption: **Fig. 5.{n}.** Left: the bladder result $N = V/(V/d_a - \Delta_b)$ with $V$ = 38 400 grain measures and $\Delta_b$ = 41 grains, (5.3), as a function of the premise $d_a$: 5485.71 at 800 (printed 5490) and 9194.37 at 850 (printed 9200). The dashed line is the loss-of-weight result of the zinc trial, 8411.53 (printed 8410); the two methods agree at $d_a^{*}$ = 842.75, (5.20). Right: the six printed densities of the loss method, 8410, 8300, 8910, 9030, 8973 and 8918 (crosses mark the four that the printed inputs allow to recompute, (5.11)); the dashed line is the mean 8756.83 (printed 8760) and the band is its standard error 129.07, with standard deviation 316.16, (5.13). The iron value is printed 8973 and the printed inputs give 9073.05, (5.14). Method (b) of the chapter, not a bound of the paper. Drawn by this book.

### fig-ratios
- section: 5.2
- after: The ratio $x_a/x_w$ falls from 1.16
- lead: Fig. 5.{n} draws the ratio of air to water in the four portions of the two tables.
- files: fig/fig-ratios.svg
- alts: Two falling lines over four portions: Table 1 for water from 1.16 to 0.54, Table 2 for spirit of wine from 2.19 to 0.65
- caption: **Fig. 5.{n}.** The ratio $x_a/x_w$ of the air taken to the water of each portion in Cavendish's Table 1 (water): 1.16, 1.01, 0.59 and 0.54; and Table 2 (spirit of wine): 2.19, 1.88, 1.39 and 0.65, (5.40), (5.41). The first ratio is 2.13 times the last in Table 1 and 3.36 times in Table 2. The bound of 0.0035 on each entry that the chapter states (§5.2) gives 11.6 % and 6.8 % on the third and fourth ratios of Table 1, smaller than the fall. Drawn by this book from the printed entries.

### img-lavoisier-portraits
- section: 5.3
- after: Lavoisier was born at Paris on 26 August 1743.
- lead: Fig. 5.{n} shows the double portrait of Antoine-Laurent and Marie-Anne Lavoisier and its two crops.
- files: img/lavoisier-and-marie-anne-david-1788.jpg ;; img/lavoisier-david-1788-cropped.jpg ;; img/marie-anne-lavoisier-david-1788-cropped.jpg
- alts: A man in dark clothes seated at a table with a red cloth and glass apparatus, and a woman in a white dress leaning on his shoulder ;; Close view of the face of a man with grey hair looking upward ;; Close view of a woman with powdered hair in a white dress with a blue sash, a man's face behind her
- caption: **Fig. 5.{n}.** Antoine-Laurent Lavoisier (1743 to 1794) and Marie-Anne Paulze Lavoisier, whom he married on 16 December 1771 (§5.3). Left: the double portrait by Jacques-Louis David, 1788, Metropolitan Museum of Art, New York; the Commons file is the museum master, and the museum's own files are CC0 and were not used ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:David_-_Portrait_of_Monsieur_Lavoisier_and_His_Wife.jpg), public domain). Centre: a crop of the same painting showing Lavoisier ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Antoine_Lavoisier_by_Jacques-Louis_David_%28cropped%29.jpg), public domain). Right: a crop of the same painting showing Marie-Anne ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:David_-_Portrait_of_Monsieur_Lavoisier_and_His_Wife_%28cropped%29.jpg), public domain). The portrait is of 1788, 14 years after the memoir of §5.4.

### img-mazarin
- section: 5.3
- after: A story says that Lavoisier paid for his laboratory
- lead: Fig. 5.{n} shows a drawing of the church of the College Mazarin.
- files: img/college-mazarin-1670-elevation.jpg
- alts: Drawing of the front of a domed church with a pediment, columns and a statue on each end of the wall
- caption: **Fig. 5.{n}.** The College Mazarin (College des Quatre-Nations) at Paris: the elevation of the portal of the church, a drawing of 1670 from Gallica, by an artist not stated ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Paris,_coll%C3%A8ge_des_Quatre-Nations_-_%C3%A9l%C3%A9vation_du_portail_de_l%27%C3%A9glise_-_dessin_-_btv1b69367533.jpg), public domain). It is a drawing of the building, not of the years of Lavoisier; "Vue du college Mazarin" by Janinet (Musee Carnavalet) is CC0 and was not used. The chapter does not name this college; the book's record of his life holds, from Grimaux (1888, p. 3; type R; OCR; the page image was not seen), that he was a day pupil there, and §5.3 does not print it.

### fig-fractions
- section: 5.2
- after: The two printed fractions of a pair differ by 0.010
- lead: Fig. 5.{n} draws the weight fraction of fixed air in four substances, as printed and as recomputed.
- files: fig/fig-fractions.svg
- alts: Four rows: marble printed 0.407 and 0.408 with recomputed 0.4085, sal ammoniac printed 0.528 and 0.538 with 0.5276, pearl ashes printed 0.284 and 0.287 with 0.2848, and crystals printed 0.423
- caption: **Fig. 5.{n}.** The weight of fixed air over the weight of the substance for marble, sal ammoniac, pearl ashes and crystals. Diamonds are the printed fractions: marble 0.407 and 0.408; sal ammoniac 0.528 and 0.538; pearl ashes 0.284 and 0.287; crystals 0.423 (one value). Rings are the fractions recomputed from the printed weights: 0.4085, 0.5276 and 0.2848, (5.45) to (5.51). The two printed fractions of a pair differ by 0.010 for the salt and 0.003 for the pearl ashes (§5.2). Drawn by this book.

### fig-retort
- section: 5.4
- after: The sealed retort of 43 pouces cubes weighed $0.27$ grain less
- lead: Fig. 5.{n} draws the change of the sealed weight against the two predictions, and the gain of the tin against Boyle's.
- files: fig/fig-retort.svg
- alts: Left: for two retorts, the observed change of the sealed weight in grains with a bar of one standard error, between the prediction 0 for the fixation of air and the prediction 3.12 or 10.00 for fire matter; right: Lavoisier's gains of 0.0677 and 0.2170 per cent of the tin against a band from 0.469 to 1.25 per cent for Boyle
- caption: **Fig. 5.{n}.** Left: the change $u$ of the weight of the sealed retort after the fire against before it. First retort (about 43 pouces cubes): $-0.27$ grain, with a bar of one standard error 0.357 from the scatter of three repeated weighings; second retort (about 250 pouces cubes): $-1.00$ grain hot and $+1.62$ grains the next day, with 0.412. The diamond is the value 0 for the fixation of air and the square the value for fire matter, 3.12 and 10.00 grains, (5.100) to (5.102), (5.104) to (5.110). Right: the gain of the tin as a part of its 8 onces: Lavoisier's 0.0677 % and 0.2170 % against Boyle's seven sealed trials, 0.469 % to 1.25 %, (5.111) to (5.118) and chapter 1, (1.100), (1.101). The standard errors are an estimate of this book (method (b)); the memoir prints none. Drawn by this book.

### img-priestley-portraits
- section: 5.5
- after: Joseph Priestley was born on 13 March 1733, Old Style
- lead: Fig. 5.{n} shows four likenesses of Joseph Priestley.
- files: img/priestley-sharples-c1794.jpg ;; img/priestley-peale-c1801.jpg ;; img/priestley-fuseli-turner-1836.jpg ;; img/priestley-holloway-1795.jpg
- alts: Joseph Priestley, a pastel head and shoulders in a dark coat against a blue background, by Ellen Sharples ;; Joseph Priestley, head and shoulders in a dark coat and white neckcloth against a dark brown ground, by Rembrandt Peale ;; Joseph Priestley seated at a desk with a book, a black and white engraving after Fuseli ;; Joseph Priestley seated with a pen and a sheet of paper, a black and white engraving by Holloway with a colour test strip at the foot
- caption: **Fig. 5.{n}.** Joseph Priestley (1733 to 1804). From left: Ellen Sharples, about 1794 to 1797; the holder is not stated in the search record and must be checked before print ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Priestley.jpg), public domain). Rembrandt Peale, about 1801; artist and date as printed on Commons ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:PriestleyPeale.jpg), public domain). An engraving of 1836 by Charles Turner after a painting by Henry Fuseli of about 1783; the date is from the Commons line ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:PriestleyFuseli.jpg), public domain). An engraving of 1795 by Thomas Holloway; title and date as printed on Commons ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Portrait_of_Joseph_Priestley_L.L.D._F.R.S_%284671835%29.jpg), public domain). All four are later than the air of §5.5 (1774); the earliest, the painting after which Turner engraved, is of about 1783.

### img-priestley-places
- section: 5.5
- after: The four marks of a life are in the record as follows. The whole life is filled, from his own
- lead: Fig. 5.{n} shows a drawing of Warrington Academy and a print of Bowood House.
- files: img/warrington-academy-kendrick-1757.jpg ;; img/bowood-house-morris-1880.jpg
- alts: Brown pen and wash drawing of a two-storey house with a chimney at each end, a low wall and an iron gate, with the title Warrington Academy ;; Coloured print of a long low classical house on a rise across a lake, with trees and a cloudy sky
- caption: **Fig. 5.{n}.** Left: Warrington Academy, a drawing of 1757 by James Kendrick; a small file (342 by 231 pixels). The chapter says that Priestley moved to Warrington in September 1761 (MEM 45) and does not name the Academy ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Warrington_Academy.jpg), public domain). Right: Bowood House, Lord Shelburne's seat near Calne, a print of 1880 from Morris's *County Seats*, by Benjamin Fawcett; a later view of the house, and it does not show Shelburne's time there ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Bowood_from_Morris%27s_County_Seats_1880.JPG), public domain).

### fig-nitrous
- section: 5.5
- after: with $q = 1/4$
- lead: Fig. 5.{n} draws the bounds of the nitrous-air diminution and the weighings of red lead.
- files: fig/fig-nitrous.svg
- alts: Left: a bar from 0.1176 to 0.3158 with marks at 1/5, 2/9 and 1/4; right: bars of 8.7 and 0.8636 grains per ounce-measure for the red lead and 0.6 for common air
- caption: **Fig. 5.{n}.** Left: the diminution $\phi = (z_0 - z_1)/z_0$ of the air from the red calx by nitrous air, from the readings 4 1/2 and 3 1/2 of 9 March 1775: 2/9 = 0.2222 as printed; with each reading moved by a quarter, the bounds are 0.1176 and 0.3158, (5.141). The marks 1/5 and 1/4 lie inside. Right: the weighings of red lead (§5.5): the loss of 174 grains over 20 ounce-measures is 8.7 grains per ounce-measure, 14.5 times the 0.6 grain of common air (33 grains over 55 ounce-measures); with spirit of nitre the loss is 0.8636 grain per ounce-measure, 1.439 times. The ounce-measure is not defined in the record (units table); the comparison is by this book. Drawn by this book.

### img-shelburne-franklin
- section: 5.5
- after: *Priestley and Shelburne*: employment and money
- lead: Fig. 5.{n} shows portraits of Lord Shelburne and of Benjamin Franklin.
- files: img/shelburne-mosnier-1791-crop.jpg ;; img/franklin-duplessis-c1785.jpg
- alts: William Petty, Earl of Shelburne, head and shoulders in a red coat with gold epaulettes and white hair, by Mosnier ;; Benjamin Franklin, half length, in a grey coat with long grey hair, by Duplessis
- caption: **Fig. 5.{n}.** Left: William Petty, 2nd Earl of Shelburne, by Jean-Laurent Mosnier, 1791, a crop of the portrait; Priestley was with him from 1773 to about 1780 (§5.5) ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:William_Petty,_2nd_Earl_of_Shelburne_by_JL_Mosnier_crop.jpg), public domain). Right: Benjamin Franklin, by Joseph-Siffred Duplessis, about 1785 (Google Art Project, via Commons); artist and date as printed on Commons. Franklin is not a person of this chapter; §5.5 names him as the man to whom Priestley proposed a history of electricity in 1765 to 1767 and who recommended him to the Royal Society, with Watson, Canton and Price (MEM 50 to 51; type R; no letter was seen) ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Joseph_Siffrein_Duplessis_-_Benjamin_Franklin_-_Google_Art_Project.jpg), public domain).

### img-bayen
- section: 5.6
- after: There is a second person in this episode. Pierre Bayen was born
- lead: Fig. 5.{n} shows a portrait of Pierre Bayen.
- files: img/bayen-portrait-18th-century.jpg
- alts: Black and white print of the head and shoulders of a man with long hair, a plain coat and a neckcloth, with the name P. Bayen and the years 1725 to 1798 below
- caption: **Fig. 5.{n}.** Pierre Bayen (1725 to 1798), a print marked "18th century" in the Commons line; the author and the source are unknown, the identification rests on the Commons title, and the Commons date of 2013 is the date of the file and not of the portrait ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Pierre_Bayen2.jpg), public domain).

### fig-calx
- section: 5.6
- after: The print says "un peu moins de deux tiers de grain"; two thirds
- lead: Fig. 5.{n} draws the weight per pouce cube of the gas from the calx of mercury against two thirds of a grain.
- files: fig/fig-calx.svg
- alts: A horizontal scale of grains from 0.63 to 0.80 with a band at 0.65 to 0.66, a dashed line at 2/3, the value 0.6923 with a bar from 0.6815 to 0.7032, and the values 0.7013 and 0.7105
- caption: **Fig. 5.{n}.** The weight of one pouce cube of the gas that came from the calx of mercury, from the loss of 54 grains (1 once less 7 gros 18 grains) over 78 pouces cubes: 54/78 = 9/13 = 0.6923, with bounds of 0.6815 to 0.7032 when each number moves by 1/2, (5.170) to (5.172). The print says "un peu moins de deux tiers de grain" (pink band, 0.65 to 0.66, which needs a loss of 50.7 to 51.48 grains; the dashed line is 2/3). Orange squares: 54/77 = 0.7013 and 54/76 = 0.7105, when 1 pouce or 2 pouces of the common air of the retort are taken off the 78. Every value computed from the printed weights lies above two thirds; the cause is not found (§5.6). Drawn by this book; the poids de marc is taken as 72 grains to the gros [assumption], units table.

### img-scheele-bergman
- section: 5.7
- after: The person is Carl Wilhelm Scheele
- lead: Fig. 5.{n} shows portraits of Carl Wilhelm Scheele and Torbern Bergman.
- files: img/scheele-portrait-unidentified-c1775.jpg ;; img/bergman-portrait.jpg
- alts: Carl Wilhelm Scheele, half length, in a red patterned coat with a lace frill and powdered hair, holding a small drawing ;; Torbern Bergman, head and shoulders, in a green coat with a red cape and powdered hair
- caption: **Fig. 5.{n}.** Left: Carl Wilhelm Scheele (1742 to 1786), a portrait of about 1775 by an unidentified painter; the identification of the sitter rests on the Commons description only ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Carl_Wilhelm_Scheele.jpg), public domain). Right: Torbern Bergman, the professor at Uppsala who signed the Vorbericht of 13 July 1777 (§5.7), a portrait by Ulrika Pasch; the date is not stated and the artist is the Commons line; other portraits of Bergman were not fetched ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Torbern_Olof_Bergman.jpg), public domain).

### fig-letter-days
- section: 5.7
- after: which is 2 years and 9 months and 13 days
- lead: Fig. 5.{n} draws the days from Scheele's letter to the later dates of the chapter.
- files: fig/fig-letter-days.svg
- alts: Horizontal bars of days counted from the letter of 30 September 1774: minus 60 for Priestley's extraction, 43 for Lavoisier's reading of 12 November 1774, 287 for 14 July 1775, 1017 for Bergman's Vorbericht and 1408 for 8 August 1778
- caption: **Fig. 5.{n}.** The days from Scheele's letter of 30 September 1774, a Friday, to five dates: 60 days before it, Priestley's extraction of 1 August 1774; 43 days after it, Lavoisier's reading of 12 November 1774; 287 days, 14 July 1775, which is 730 days before the Vorbericht ("schon bey nahe zwey Jahre"); 1017 days, Bergman's Vorbericht of 13 July 1777, (5.211), (5.212); 1408 days, 8 August 1778, Lavoisier's second reading of the memoir on the calx. All dates New Style [assumption]. No document joins the letter to any later date; the intervals say how far apart they are. Drawn by this book.

### img-respiration
- section: 5.7
- after: **(5.214) Lavoisier's two memoirs of 1777.**
- lead: Fig. 5.{n} shows a drawing of a respiration experiment on a human subject.
- files: img/lavoisier-respiration-drawing.png
- alts: Drawing of a room with a row of jars on a rack overhead, and several men and a seated woman gathered round a table with a subject and apparatus, a man in a long coat standing at the left
- caption: **Fig. 5.{n}.** A drawing of a respiration experiment on a human subject, dated only "18th century" on Commons (next to 1780), with the author line "Madame Lavoisier"; the holder of the original drawing was not found ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Lavoisier-humanexp2.PNG), public domain). It is not a drawing of the memoir of 8 May 1777 and is placed here only beside the memoir on the respiration of animals; no text of the chapter reads it.

### fig-names
- section: 5.7
- after: **(5.216) What the table shows.**
- lead: Fig. 5.{n} draws the nine names of the table by the year of the print.
- files: fig/fig-names.svg
- alts: Nine dots by year of print from 1775 to 1780, each labelled with a name of the air and its author, from "dephlogisticated air" in 1775 to "air vital" in 1780
- caption: **Fig. 5.{n}.** The nine names of the table of §5.7, each at the year of its print: 1775, Priestley "dephlogisticated air" and Lavoisier "plus respirable"; 1777, Scheele "Feuerluft" and Bergman "phlogisticirte Luft" (for Priestley's air); 1778, the Histoire of 1775 "air éminemment pur" (for Lavoisier's air) and "air déflogistiqué" (for Priestley's), and Lavoisier "air éminemment respirable" (8 August 1778); 1780, Lavoisier's memoir of 16 April 1777 "air déphlogistiqué ou air éminemment respirable", and the Histoire of 1777 "air vital". Colours: Priestley pink, Lavoisier orange, Scheele violet, Bergman blue, the Académie's Histoire green. No name contains "oxyg"; the word "oxygène" is not in any source of the chapter. Drawn by this book from the table.

### img-traite
- section: 5.7
- after: Chapter 6 takes up the next question
- lead: Fig. 5.{n} shows a plate of Lavoisier's *Traité élémentaire de chimie* of 1789.
- files: img/lavoisier-traite-1789-plate-vii-fig1.png
- alts: White line drawing on a black ground of a row of vessels joined by tubes, a tall bent tube at the left and a trough at the right
- caption: **Fig. 5.{n}.** Plate VII, figure 1, of Lavoisier's *Traité élémentaire de chimie* (1789): an apparatus, in a book printed 9 years after the last date of this chapter (1780), and it belongs to chapter 6. Only figure 1 of the plate is used ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Trait%C3%A9_%C3%A9l%C3%A9mentaire_de_chimie_-_Lavoisier_-_Pl._VII_Fig._1.png), public domain). No text of this chapter reads the *Traité*.
