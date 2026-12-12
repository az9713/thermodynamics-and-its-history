# Figure plan of chapter 9

Drawn figures (9) are made by `code/ch09/figures.py` (files in `ch09/fig/`). Photographs, prints and scans are the files of `ch09/img/`, each used once.
`code/ch09/add_figures.py` reads this file and inserts each figure into `chapter09.md`, after the paragraph that starts with the `after` text.
The `section` field is checked against the nearest heading `## 9.k` above the anchor (`head` = before `## 9.1`). `{n}` becomes the number by order of appearance.
Each caption says only what the image shows (seen by eye, in this stage) and what the record of the image says. A fact from the chapter, not from the picture, names its section.
Licence statements come from the live records, read again in this stage: the Commons API (`extmetadata`: licence, credit, source line), the Internet Archive metadata of the items, the Library of Congress item record and the Science History Institute record. Image links in the captions are the Source lines of the records, with `(` and `)` written as `%28` and `%29`.
Every number of a drawn figure is a number that the chapter prints; `code/ch09/figures.py` recomputes it and asserts that its printed form (a whole phrase or a whole table row) stands in `chapter09.md` (321 assertions). The data of the vapour table (330 rows) and the single trials of three gases in the memoir of Gay-Lussac are not printed in the chapter and are not drawn. No conversion is made that the chapter does not print, except the split of the 185 degrees of the table that follow a rule into 72 below 32 F and 113 above 212 F, which the caption marks as this book's.
Decisions of this stage:
- Licence re-check. All 10 images are public domain on their live records: seven Commons files (PD-US, PD-Art or PD-old tags; none has a CC BY, CC BY-SA, CC BY-NC or CC0 tag; none names Gallica, the BnF, a `jstor-*` item or a Wellcome Collection licence in its description page); the print of the Library of Congress ("No known restrictions on publication"); the plate of the Science History Institute (Public Domain Mark 1.0); and the page image of the Internet Archive item `b33286206_0001`. That item has the identifier form of the Wellcome Library scans and its record names the Wellcome Library as contributor and sponsor; its rights field reads "This work is available under the Creative Commons, Public Domain Mark", with no non-commercial notice and no CC BY licence, and the work is of 1808. It is kept, on the Public Domain Mark of the record. If that mark is judged too weak, the replacement is a Google scan of the same plate from another item.
- Corrections of the image manifest found by the re-check: the Commons record of the Worthington engraving gives 1895 (the frontispiece of Roscoe) and no date for the engraving, so the year 1823 of the manifest is not used; the Commons record of the "Men of Science" drawing names the National Portrait Gallery, London, NPG 1075 as holder; the Science History Institute record names E. Deschamps as engraver of the balloon plate and the page image shows the signature "Deschamps"; the Internet Archive record of the Glasgow catalogue gives 1868.
- Wording item, "tertiary" and "ternary". The page of Thomson (*History of Chemistry*, vol. 2, p. 290, leaf 300 of `historyofchemist02thomuoft`) prints "certain tertiary compounds", then "A quaternary compound", "A quinquenary compound" and "A sextenary compound". Plate 4 of Dalton (1808) prints the heading "Ternary". So the chapter keeps "tertiary" where it describes Thomson's page (§9.8) and "ternary" where it describes Dalton's pages and plate (§9.9), and §9.8 now says so in one clause. The end matter item that called the reading "not settled" is reworded.
- The plate is called "Plate IV" in the chapter; the plate itself prints "Plate. 4.". The captions give both.
- The portrait of Gay-Lussac and the page of Appleton are not used as evidence of 1802 or of 1804; each caption says that.

### img-dalton-portraits
- section: head
- after: - Core: John Dalton (born Friday 5 September 1766
- lead: Fig. 9.{n} shows two portraits of John Dalton, the person of the chapter.
- files: img/dalton-worthington-allen-1895.jpg ;; img/dalton-allen-harris-college.jpg
- alts: Black and white engraving of a seated man with round spectacles and a finger at his temple, a glass jar with an apparatus on a stand at the left and a sheet with rows of small circles on a table ;; Oil painting of a seated man in a dark coat with round spectacles and a finger at his temple, a glass vessel on a stand at the left and a sheet with small circles on a green table
- caption: **Fig. 9.{n}.** John Dalton (born 5 September 1766, died 27 July 1844; head of the chapter). Left: an engraving, the frontispiece of Roscoe, *John Dalton and the Rise of Modern Chemistry* (1895), by W. H. Worthington after Joseph Allen (the Commons credit); the Commons record dates the file 1895 and gives no date for the engraving, so no year is given here for it; the Commons licence tag is the US tag (PD-US), so the file may not be public domain in every country ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Dalton_John_desk.jpg), public domain). Right: an oil portrait by Joseph William Allen (1803 to 1852), Harris Manchester College, Oxford (Art UK, "No.47"); the file carries no date, and none is given here ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Joseph_William_Allen_%281803-1852%29_-_John_Dalton_%281766%E2%80%931844%29_-_No.47_-_Harris_Manchester_College.jpg), public domain; 863 by 1200 pixels). Seen by eye: both show a seated man with round spectacles, a finger at the temple, a glass vessel on a stand at the left and a sheet with small circles on a table at the left. The pair is one composition and not two views of the man; the book did not establish which of the two follows the other. The circles on the sheet were not read, and this book does not say that they are the symbols of Plate 4 (§9.9). Neither image shows the years 1800 to 1808 that the chapter reads. The Wellcome Collection copies of the engraving carry a CC BY licence and were not used.

### fig-timeline
- section: head
- after: - 9.10: visits and priority in print
- lead: Fig. 9.{n} shows the dated events of the chapter in time order, with the weekday that each section prints.
- files: fig/fig-timeline.svg
- alts: Timeline from 1800 to 1850 with 19 dated events of Dalton, Gay-Lussac, Henry and Thomson, from the paper of Dalton read on 27 June 1800 to the death of Gay-Lussac on 9 May 1850
- caption: **Fig. 9.{n}.** The events of the chapter, 1800 to 1850. A dot is an event with a date; colours group the persons: Dalton, Gay-Lussac, Henry and Thomson. Each date is the one that the section named in brackets prints, with the weekday that the section prints. Some intervals that the sections count: 462 days from the paper of 27 June 1800 to the first reading of the essays on 2 October 1801, 93 days from 30 October 1801 to the reading of Gay-Lussac, 77 days from 12 November 1802 to 28 January 1803, 266 days from then to 21 October 1803, 747 days from that reading to the Advertisement of 6 November 1805, 1151 days from the Advertisement to 31 December 1808, and 2112 days from the death of Dalton to that of Gay-Lussac. The page of the notebook of 6 September 1803 is dated by its title and is not shown to be the day of its table (§9.7), and 1805 is the date of the Advertisement of the printed volume and not of a reading (head of the chapter). Nineteen events are drawn; the chapter holds more. Drawn by this book from the dates of those sections.

### img-eaglesfield
- section: 9.1
- after: **Four marks (Dalton, this section).**
- lead: Fig. 9.{n} shows a photograph of 1903 of the house at Eaglesfield that a magazine names as the birthplace of Dalton.
- files: img/eaglesfield-birthplace-psm-1903.png
- alts: Grainy black and white photograph of a stone house front with a small sash window at the left and a doorway under a small pitched roof with a board above the door
- caption: **Fig. 9.{n}.** The house at Eaglesfield, near Cockermouth, as photographed for *Popular Science Monthly*, vol. 63 (1903); the Commons file title names it "John dalton birthplace". Seen by eye: a stone front with a small sash window at the left and a doorway under a small pitched roof, with a board above the door whose lettering cannot be read at this size (790 by 824 pixels). The chapter gives the birth as 5 September 1766 at Eaglesfield (head of the chapter; the date is marked type H there and the register of the Friends was not opened). The photograph shows the house in 1903 and not in 1766, and the magazine's caption is the only record here that Dalton was born in this house ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:PSM_V63_D285_John_dalton_birthplace.png), public domain, PD-US). The photographs of the plaque on Geograph carry CC BY-SA and were not used.

### fig-thermometer
- section: 9.1
- after: The printed $3\tfrac12$ seconds is therefore not the duration
- lead: Fig. 9.{n} draws the reading of a bulb after a jump of the air of 50 degrees, by the reconstruction of this section.
- files: fig/fig-thermometer.svg
- alts: Line rising from 0 at 0 seconds to about 3.2 degrees at 12 seconds, with marked points 0.990 degree at 3.5 seconds, 1.41 at 5 seconds and 2.1 at 7.51 seconds, a dashed horizontal line at 2.1 and a shaded band from 6.50 to 8.61 seconds
- caption: **Fig. 9.{n}.** The reading of a bulb in degrees above its start after a sudden jump of the air of 50 degrees that is then held, by Newton's rule of cooling with the time constant of (9.5b): 50 degrees times 3 1/2 seconds, 175 seconds, 2 minutes 55 seconds. A jump that lasts 3 1/2 seconds gives 0.990 degree and one that lasts the 5 seconds of the filling gives 1.41 degrees. The reading of Experiment 1, 2.1 degrees (36.8 to 34.7 and 38.9), needs a jump of 50 degrees that lasts 7.51 seconds, 2.15 times the 3 1/2 seconds that Dalton prints. The shaded band, 6.50 to 8.61 seconds, is the bound from the half-units of the five printed inputs. The rule of cooling and the constant are premises of this book; Dalton states neither (§9.1). Drawn by this book from the numbers of this section.

### fig-atmosphere
- section: 9.2
- after: The four differences add to zero.
- lead: Fig. 9.{n} draws the four pressures of the atmosphere of 1801 and of the table printed in 1805, and the share of oxygen that each gives.
- files: fig/fig-atmosphere.svg
- alts: Two stacked horizontal bars of 30 inches of mercury: 1801 with azotic 21.2, oxygenous 7.8, vapour 0.5 and carbonic acid 0.5, and 1805 with 23.36, 6.18, 0.44 and 0.02; at the right the share of oxygen, 0.269 for 1801 and 0.209 for 1805, with two narrow bounds that do not overlap and a dashed line at 0.21
- caption: **Fig. 9.{n}.** Left: the four pressures of the atmosphere in inches of mercury, from the essay of 1801 (21.2, 7.8, 0.5 and 0.5; pp. 546 to 547) and from Table I of the paper read on 12 November 1802 and printed in 1805 (23.36, 6.18, 0.44 and 0.02; p. 256); each set sums to 30. The page of 1801 prints no sum, and its 0.5 for the vapour is the summer value of the page. Right: the share of oxygen in the dry air, 7.8/29.0 = 0.269 in 1801 and 6.18/29.54 = 0.209 in 1805, a ratio of 1.286, each with the bound from the half-units of its two printed inputs (bars: 0.2672 to 0.2707 and 0.2090 to 0.2094). The two bounds do not overlap, the gap between them is 0.058, and the 21 per cent by volume that the paper of 1805 prints (dashed line) is 0.0006 above the 1805 bound and below the 1801 bound. The page of 1801 gives no source for its numbers, and the book does not say which share is the nearer the facts. Drawn by this book from the numbers of this section.

### fig-vapour
- section: 9.3
- after: The bound of this difference, from the half units of the temperature 182
- lead: Fig. 9.{n} draws the rows of the table of the force of vapour that this section prints, with the part that was measured.
- files: fig/fig-vapour.svg
- alts: Logarithmic plot of the force of vapour of water in inches of mercury against temperature from minus 40 to 325 degrees Fahrenheit: 23 points rising from 0.200 at 32 degrees through 30 at 212 degrees to 140.70 at 325 degrees, with the range 32 to 212 shaded as measured and the two outer ranges marked as by a rule, and three pink marks for the values of the head of the paper
- caption: **Fig. 9.{n}.** The rows of the table of the force of vapour of water that §9.3 prints, in inches of mercury against degrees of Fahrenheit (logarithmic scale), 23 points. The table has 330 rows from −40 to 325 F, 365 degrees; Dalton measured 180 of them, 32 to 212 F (shaded), and the other 185 degrees follow a rule of diminishing ratio (orange points). The split of the 185 into 72 degrees below 32 F and 113 above 212 F is this book's; no row below 32 F is printed in the section. The force is 0.200 inch at 32 F, 30 at 212 F (a ratio of 150) and 140.70 at 325 F. Pink: the three checks of the head of the paper (x: the value stated, "nearly equal to ½ inch" at 60 F, half of 30 inches at 182 F and double the force at 252 F, which is 60) against the table (diamond: 0.524, 15.86 and 60.05). At 182 F the table is above half of 30 inches by 0.86, which the digits of the table do not remove, and at 252 F by 0.05, which they do. The other points are the rows that the section prints in its comparisons; the 330 rows themselves are not in the chapter and are not drawn. Drawn by this book from the numbers of this section.

### img-gay-lussac
- section: 9.4
- after: Four marks of Gay-Lussac, who enters the book here.
- lead: Fig. 9.{n} shows a lithograph of Gay-Lussac, who enters the chapter with the memoir of 1802.
- files: img/gay-lussac-delpech-lithograph.jpg
- alts: Black and white lithograph, head and shoulders, of a man with oval spectacles in a dark coat and a light cravat tied in a bow, with a signature in an oval flourish at the lower right
- caption: **Fig. 9.{n}.** Joseph Louis Gay-Lussac, a lithograph, head and shoulders, with oval spectacles. The Commons record names François-Séraphin Delpech as the lithographer, takes the file from the web site chemistryland.com, gives no date, and carries the PD-Art tag for a work whose author died more than 100 years ago. Seen by eye: a facsimile signature "Gay-Lussac" in an oval at the lower right, and a signature at the lower left that was read as "Belliard", so the drawing is by another hand than the lithographer's; that reading is uncertain. The date of the print is not given, and the print is not an image of the memoir of 31 January 1802 or of the year 1802 (§9.4) ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Gaylussac.jpg), public domain; 1280 by 1593 pixels as saved here).

### fig-zero
- section: 9.4
- after: The two zeros differ by a factor
- lead: Fig. 9.{n} draws the four readings of the zero of heat that this section prints or computes.
- files: fig/fig-zero.svg
- alts: Four dots on a scale of Fahrenheit degrees below freezing from 400 to 1700: 1547 and 1573.43 for the cube law, 1532 for Crawford as Dalton cites it, and 460.08 for the linear law, with narrow bars for the bounds
- caption: **Fig. 9.{n}.** The zero of heat below the freezing point (32 F) in four readings of §9.4, in Fahrenheit degrees. Cube law from the volumes 1000 and 1325 (p. 601): with the ratio of the cube roots taken as 10 : 11, 1547 (bound from the half-units, 1536.5 to 1557.5); with the exact ratio, 1573.43 (1555.38 to 1591.63), which is 26.4 degrees, 1.7 per cent, above 1547. The printed 1547 is outside the bound of the exact ratio, and the two bounds meet only between 1555.4 and 1557.5. Pink: 1532, the value of Crawford as Dalton cites it, 15 degrees below 1547; the pages of Crawford were not opened. Violet: the linear alternative of (9.124), 460.08 (bound 454.06 to 466.15), a factor 3.42 below 1573.4. The cube law needs a balance of a fixed force on each particle, and a fixed pressure with the same force gives the linear law (9.123a); the paper does not say which, and this book does not decide. Drawn by this book from the numbers of this section.

### fig-trials
- section: 9.4
- after: The six trials of air span
- lead: Fig. 9.{n} draws the six trials of air and the four printed means of Gay-Lussac.
- files: fig/fig-trials.svg
- alts: Left, six dots for the volumes 137,40 to 137,61 with their mean 137.5083 and a span of 0.21; right, four dots for the printed means of air 137,50, hydrogen 137,52, oxygen 137,48 and nitrogen 137,49, each with a short bar for its bound
- caption: **Fig. 9.{n}.** Left: the six trials of air in the memoir of Gay-Lussac read on 31 January 1802 (p. 165), each the volume that 100 volumes at melting ice become at boiling water: 137,40; 137,61; 137,44; 137,55; 137,48 and 137,57. The mean computed from them is 137.5083 (16501/120), and the print says "about 137,50"; the six trials span 0.21. Right: the printed means of four gases, air 137,50 (6 trials), hydrogen 137,52 (2), oxygen 137,48 (3) and nitrogen 137,49 (5), each with the bound from the half-unit of the digits of its trials (bar: 0.005 either side of the mean computed from the trials). The four printed means span 0.04, the largest difference from air is 0.02, which is the "two ten-thousandths" of p. 168, and the scatter of the single trials of air, 0.21, is 10.5 times 0.02: the statement of the page is about means and not about single trials. The single trials of hydrogen, oxygen and nitrogen are not printed in the chapter and are not drawn. Drawn by this book from the table of this section.

### img-charles
- section: 9.4
- after: **(9.134) Charles.**
- lead: Fig. 9.{n} shows a print of the flight of the balloon of Charles and Robert in 1783, the one event of 1783 that the head of the chapter names.
- files: img/charles-robert-tuileries-1783.jpg
- alts: Hand-coloured print of a large balloon in yellow, pink and green stripes rising above the front of a palace and a garden with small crowds, two men in an ornate basket, and lines of printed text below the picture
- caption: **Fig. 9.{n}.** "Experience du globe aerostatique du MM. Charles et Robert au Jardin des Thuileries le 1er decembre 1783" (the title of the record), an unsigned hand-coloured print, published at Paris by Esnauts et Rapilly ([1783], the Library of Congress record); Library of Congress, LCCN 2002721982, call number LOT 13403, no. 4; rights advisory "No known restrictions on publication" ([loc.gov](https://www.loc.gov/item/2002721982/)). Seen by eye: a striped balloon over a palace front and a garden with small figures, two men in the basket, and printed lines of text below, of which only the title was read. The only text about Charles that the chapter reads is the sentence of Gay-Lussac of 1802 (p. 157, below) that Charles noticed the equal expansion 15 years before and did not publish it; this print shows the flight of 1 December 1783 and not that observation, and no text of Charles was found. The Library of Congress record names the second man "Marie-Noel Robert", and another text used for the chapter names Nicolas-Louis Robert; the two names compete, and the print does not give the first name. The file is the 660 by 1024 pixel image of the record.

### fig-henry
- section: 9.6
- after: **(9.250) The rule against the appendix.**
- lead: Fig. 9.{n} draws how far the cube rule is from the figures of Henry at 60 degrees for six gases and nitrous oxide.
- files: fig/fig-henry.svg
- alts: Horizontal bars of the distance of Henry's figure from the cube rule in per cent: nitrous gas plus 35.0, oxygenous gas minus 0.1, carburetted hydrogen minus 62.2, azotic gas minus 2.1, hydrogenous gas plus 3.0, carbonic oxide plus 28.6 and nitrous oxide minus 14.0, with a shaded band of plus or minus 3.1 per cent
- caption: **Fig. 9.{n}.** The cube rule of Dalton (a volume of gas for each volume of water of 1/n³, with n = 1, 2, 3, 4, 5; p. 271) against the figures of Henry for six gases at 60 degrees (p. 276), as the distance of Henry's figure from 100/n³ in per cent; n is the integer of the table of p. 272. The rule is within 3.1 per cent of Henry's figure for oxygenous gas (−0.1), azotic gas (−2.1) and hydrogenous gas (+3.0), and it misses nitrous gas (+35.0), carburetted hydrogen (−62.2) and carbonic oxide (+28.6) by 28.6 to 62.2 per cent. For nitrous oxide the rule gives 100 and Henry's inferred figure is 86, 14 per cent below it. The shaded band is plus or minus 3.1 per cent. This is a comparison by this book and not a test that Dalton made. Drawn by this book from the numbers of this section.

### fig-oxygen
- section: 9.7
- after: The order of the dates is not the order of the values
- lead: Fig. 9.{n} draws the five printed weights of oxygen in the order that this section gives them.
- files: fig/fig-oxygen.svg
- alts: Line through five points for the weight of oxygen with hydrogen as 1: 5.66 for the notebook of September 1803, 6.5 for Thomson's account of 1804, 5.5 for the print of 1805, 6 for Thomson in 1808 and 1810, and 7 for the plate of 1808
- caption: **Fig. 9.{n}.** The five printed weights of oxygen, hydrogen being 1, in the order of the chapter: 5.66 in the notebook of 6 September 1803; 6.5 in Thomson's account of his visit of 26 August 1804; 5.5 in the print of 1805; 6 in Thomson's paper read on 14 January 1808 and in his sketch of 1810; 7 in the plate of 1808 (§9.7, §9.8 and §9.9). The order of the dates is not the order of the values. The highest over the lowest is 7/5.5 = 14/11 = 1.2727, with the bound 1.171 to 1.376 from the half-units 1/2 and 0.05. No document found says which number Dalton held on a given day. The points stand in the order of the chapter and not at the scale of time. Drawn by this book from the numbers of the chapter.

### img-thomson
- section: 9.8
- after: **(9.341) Thomson's account.**
- lead: Fig. 9.{n} shows two portraits that the Commons records name as Thomas Thomson, the chemist of the visit of 26 August 1804.
- files: img/thomson-anonymous.jpg ;; img/thomson-gilbert-crop.jpg
- alts: Oil portrait, head and shoulders, of a man with thinning grey hair in a dark coat and a white stock against a dark background ;; Photograph of a painted portrait, head and shoulders, of a dark-haired man in a dark coat and bow tie, in grey tones
- caption: **Fig. 9.{n}.** Thomas Thomson (1773 to 1852), as the two Commons records name the sitter. Left: an anonymous oil portrait, dated "after 1820" in the National Galleries of Scotland record that the Commons file credits; the name of the sitter rests on the Commons title and that record, and the face was not compared with another likeness ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Thomas_Thomson_by_anonymous.jpg), public domain; 764 by 800 pixels). Right: a crop of a photograph by Thomas Annan of a painting by John Graham Gilbert, from p. 260 of the *Illustrated catalogue of the exhibition of portraits on loan in the new galleries of art* (Glasgow; the Internet Archive record `illustratedcatal00anna` gives 1868); the Commons title is the only record of the sitter, so this book does not give the name as fact for this picture, and the painting is not dated ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Thomas_Thomson_-_John_Graham_Gilbert_%28page_260_crop%29.jpg), public domain; 439 by 678 pixels). Neither is an image of 1804, the year of the visit that this section reads.

### img-men-of-science
- section: 9.8
- after: **(9.343) The papers of January 1808.**
- lead: Fig. 9.{n} shows a later drawing titled with the years 1807 and 1808, the years of the papers of this section.
- files: img/men-of-science-1807-8-gilbert.jpg
- alts: Sepia wash drawing in an arched gold frame of many men standing and sitting in a library with a large globe at the left and a round roundel on the wall behind, with rows of handwritten names along the lower edge
- caption: **Fig. 9.{n}.** "Men of Science Living in 1807-8", a sepia drawing by Sir John Gilbert (died 1897); National Portrait Gallery, London, NPG 1075 (the Commons record) ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Men_of_Science_Living_in_1807-8_by_Sir_John_Gilbert.jpg), public domain, PD-Art; the credit field carries the usual note that a third party may claim rights in a reproduction in some countries). Seen by eye: many men standing and seated in a library, with a large globe at the left, a round roundel on the wall behind them, and handwritten names along the lower edge; a count of the men was not made. The names are small and were not matched to the figures, so this book names no sitter from this file. The drawing is by an artist who died in 1897, so it is later than the years of its title by decades; its own date is not given. It is a drawing of a gathering and not a record of one, and it does not show that any person of this section met another. The papers that §9.8 reads, of Thomson on 14 January 1808 and of Wollaston on 28 January 1808, fall in the years of the title. The Wellcome Collection files that Commons lists as other versions of this drawing were not used.

### img-balloon
- section: 9.8
- after: **(9.344) The balloon.**
- lead: Fig. 9.{n} shows a page of a textbook of 1884 with a picture of the ascent of Gay-Lussac and Biot in 1804.
- files: img/gay-lussac-biot-balloon-appleton-1884.jpg
- alts: Photograph of a printed book page headed Balloons with a wood engraving of two men in fur-trimmed coats seated in the basket of a netted balloon, one holding a round flask and one raising an instrument, a birdcage hanging from the ring above them, and the caption Fig. 12 below
- caption: **Fig. 9.{n}.** "Gay-Lussac and Biot making their balloon ascension for scientific observations in 1804", Fig. 12 on p. 79, chapter head "Balloons", of J. H. Appleton, *Chemistry, Developed by Facts and Principles Drawn Chiefly from the Non-Metals* (1884); the record of the Science History Institute names E. Deschamps as engraver, and the signature "Deschamps" stands at the lower right of the picture ([Science History Institute Digital Collections](https://digital.sciencehistory.org/works/ldg0a5b), Public Domain Mark 1.0). Seen by eye: two men in a basket under a netted balloon, one with a round flask in his hands and one raising an instrument, a birdcage hanging from the ring, a page of a bound book with its edge at the right. This is a view made 80 years after the ascent of Friday 24 August 1804 (§9.8); the book did not compare its details with any record of 1804, and the picture does not say which man is which beyond its printed caption. The file is 1050 by 1233 pixels.

### img-plate
- section: 9.9
- after: The compounds are drawn as touching circles under five headings
- lead: Fig. 9.{n} shows Plate 4 of Part I of *A New System of Chemical Philosophy*, the plate that this section reads.
- files: img/dalton-new-system-plate-iv-1808.jpg
- alts: Engraved plate headed Elements, Plate 4: three rows of 20 numbered simple symbols, then groups of touching circles numbered 21 to 37 under the headings Binary, Ternary, Quaternary, Quinquenary and Sextenary, and Septenary
- caption: **Fig. 9.{n}.** Plate 4 of John Dalton, *A New System of Chemical Philosophy*, Part I (Manchester, 1808), the chapter's "Plate IV": leaf 243 of the Internet Archive item `b33286206_0001` ([archive.org](https://archive.org/details/b33286206_0001)). Seen by eye: the head "ELEMENTS." and "Plate. 4."; the heading "Simple" over 20 numbered symbols in three rows; the headings "Binary" (figures 21 to 25), "Ternary" (26 to 29), "Quaternary" (30 to 33), "Quinquenary & Sextenary" (34 and 35) and "Septenary" (36 and 37) over groups of touching circles; the engraver's mark at the lower right was read as "Slack Sc.". The plate prints no weight: the weights are on p. 219 (Table 9.9a below), and the printed page number of the plate is not in the image. Public domain by age (a work of 1808); the record of the item names the Wellcome Library as the scanning library and carries the Public Domain Mark 1.0 in its rights field, with no non-commercial notice and no CC BY licence. The word of the heading, "Ternary", is Dalton's; Thomson's page of 1830 to 1831 prints "tertiary" for the same kind of compound (§9.8).

### fig-change
- section: 9.9
- after: Of the 18 entries, 17 rise or stay and 1 falls
- lead: Fig. 9.{n} draws the weight of 1808 over the weight of 1805 for the 18 entries of Table 9.9b.
- files: fig/fig-change.svg
- alts: Dots with bars for 18 entries ranked by the ratio of the weight of 1808 to that of 1805, from sulphur 0.903 below 1 through hydrogen 1.000 to sulphuric acid 1.339, with a dashed line at 1
- caption: **Fig. 9.{n}.** The 18 entries common to the table of 1805 and Plate 4 of 1808 (the table of (9.372)), as the weight of 1808 divided by the weight of 1805. A dot is the ratio; the bar is the bound from the half-units 0.05 (1805) and 1/2 (1808). Hydrogen, the unit, is 1 in both and has no bound. Seventeen of the 18 entries rise or stay; sulphur falls, from 14.4 to 13 (0.903); the largest ratio is sulphuric acid, 25.4 to 34, a ratio of 1.339. By the half-units, 16 entries rise by more than the bound allows and sulphur falls by more than it allows. No sentence of Part I says that a weight was changed, or why. Drawn by this book from the table of this section.
