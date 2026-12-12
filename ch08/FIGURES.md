# Figure plan of chapter 8

Drawn figures (7) are made by `code/ch08/figures.py` (files in `ch08/fig/`). Photographs, prints and scans are the files of `ch08/img/`, each used once.
`code/ch08/add_figures.py` reads this file and inserts each figure into `chapter08.md`, after the paragraph that starts with the `after` text.
The `section` field is checked against the nearest heading `## 8.k` above the anchor (`head` = before `## 8.1`). `{n}` becomes the number by order of appearance.
Each caption keeps the caveat of its entry in `ch08/img/MANIFEST.md`. A fact from the chapter, not from the picture, names its section.
Licence statements come from the manifest. Image links in the captions are the Source lines of the manifest, with `(` and `)` written as `%28` and `%29`.
Where the chapter has no text on the subject of an image (the house of birth, the lecture of the print of 1802, the portraits), the caption says so; the image is placed beside the person, the place or the institution that the nearest paragraph names, and the caption does not claim more than the manifest.
Every number of a drawn figure is a number that the chapter prints; `code/ch08/figures.py` recomputes it and asserts that its printed form stands in `chapter08.md` (203 assertions). The one conversion of this book that is not printed in the chapter is the unit of the figure on the weights (parts in a million of the weight); the caption says so.
Decisions of this stage: the plate of the paper of 1798 (`rumford-phil-trans-88-tab-iv-1798.jpg`) was taken again from the Internet Archive item `philtrans03748212` (Public Domain Mark 1.0) because the first file came from a `jstor-*` item (see `ch08/img/MANIFEST.md`, section D). The notes of the chapter that cite `jstor-*` items as the copy read stay as they are: they are citations, not images.

### img-rumford-portraits
- section: head
- after: - Core: Benjamin Thompson, Count Rumford (born 26 March 1753
- lead: Fig. 8.{n} shows two likenesses of Rumford, the person of the head of the chapter.
- files: img/rumford-gainsborough-fogg-1783.jpg ;; img/rumford-kellerhoven.jpg
- alts: Oil portrait, head and shoulders, of a man in uniform with a sash ;; Half-length portrait in profile of a man in a red and blue uniform with a sash and a star
- caption: **Fig. 8.{n}.** Benjamin Thompson, Count Rumford. Left: an oil portrait by Thomas Gainsborough, dated 1783 on Commons, Harvard Art Museums (Fogg Museum), accession 1922.1; the identification rests on the Commons title and the accession number, and the date was not checked against the record of the museum. The first experiments of the chapter are of 1785 and 1787 (§8.4), so the portrait is not an image of them ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Thomas_Gainsborough_-_Sir_Benjamin_Thompson,_later_Count_Rumford_%281753-1814%29_-_1922.1_-_Fogg_Museum.jpg), public domain). Right: a half-length profile after Moritz Kellerhoven; the Commons record gives "early 19th century", "based on a work of 1792" and a property date of 1850, which do not agree, so no date is given here for the likeness beyond "after a work of 1792"; the Commons page names the National Portrait Gallery, London (NPG 1332, purchased 1902) as the holder, and carries the usual note that a third party may claim rights in a reproduction in some countries; the face was not compared with the portrait at the left ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Sir_Benjamin_Thompson,_Count_von_Rumford_by_Moritz_Kellerhoven.jpg), public domain, the PD-Art tag).

### fig-timeline
- section: head
- after: The chapter does not say that Rumford
- lead: Fig. 8.{n} shows the dated events of the chapter in time order.
- files: fig/fig-timeline.svg
- alts: Timeline from 1794 to 1849 with 16 dated events of Rumford, the Royal Institution and Davy, Lavoisier and Marie-Anne, and Joule, from the execution of Lavoisier on 8 May 1794 to the paper of Joule read on 21 June 1849
- caption: **Fig. 8.{n}.** The events of the chapter, 1794 to 1849. A dot is an event with a date; colours group the persons: Rumford, the Royal Institution and Davy, Lavoisier and Marie-Anne, and Joule. Each date is the one that the section named in brackets prints, with the weekday that the section prints. Some intervals that the sections count: 796 days from the execution of Lavoisier to the gift of 12 July 1796, 296 days from the gift to the paper of 4 May 1797, 266 days from that paper to the paper of 25 January 1798, 462 days from then to the paper of 2 May 1799, 447 days from the engagement of Davy to the departure of Rumford, and 1345 days from the marriage to the separation. The marriage is on 24 October 1805 by the letter of Rumford (Guizot has 22 October), and the separation of 30 June 1809 has one source (§8.8). Sixteen events are drawn; the chapter holds more. Drawn by this book from the dates of those sections.

### img-woburn
- section: 8.1
- after: Chapter 7 ended with the table of 33 simple substances in the *Traité* of 1789
- lead: Fig. 8.{n} shows two photographs of the house in which Rumford was born, from the Commons titles.
- files: img/rumford-woburn-birthplace-dpla-1930.jpg ;; img/rumford-woburn-habs-1940.jpg
- alts: Sepia photograph of a two-storey clapboard house with a sign under the roof reading Count Rumford Birth-place, a large tree at the left and a small cannon on the lawn ;; Black and white photograph of the same kind of house with a sign on the roof reading Count Rumford Birth-place, trees, a garden and a cannon on a carriage in the foreground
- caption: **Fig. 8.{n}.** The birthplace of Benjamin Thompson, Elm Street, Woburn, Massachusetts (Commons titles). The chapter names the birth, 26 March 1753, and no place of birth (head of the chapter). Both photographs show a house with a sign that reads "Count Rumford Birth-place" and a small cannon on the lawn (seen by eye). Left: a photograph of 4 September 1930 by Leon H. Abdalian, Boston Public Library through the Digital Public Library of America; it is a view of the house in 1930, and not of the house in the 1750s; the Commons page marks the file as public domain in the United States (rights statement "No Copyright - United States") and adds that it might not be public domain outside the United States ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Birthplace_of_Benjamin_Thompson,_Count_Rumford,_Elm_Street,_Woburn,_Mass._-_DPLA_-_077c065f2313d5919f45481dcac9e667.jpg), public domain). Right: "Count Rumford Birthplace (Garden), 90 Elm Street", general view of the house looking north, a photograph of 18 June 1940 by Frank O. Branzetti for the Historic American Buildings Survey, Library of Congress, sheet 1-3; the file here is the JPEG thumbnail of the TIF master (4898 by 3455 pixels) ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Historic_American_Buildings_Survey_Frank_O._Branzetti,_Photographer_June_18,_1940_%28a%29_EXT.-GENERAL_VIEW_OF_HOUSE,_LOOKING_NORTH_-_Count_Rumford_Birthplace_%28Garden%29,_90_Elm_Street,_HABS_MASS,9-WOBN,1-3.tif), public domain, a federal survey photograph).

### img-plate-1798
- section: 8.2
- after: against the $385\tfrac34$ that the paper prints
- lead: Fig. 8.{n} shows the plate that goes with the paper of 25 January 1798, whose cylinder this section computes.
- files: img/rumford-phil-trans-88-tab-iv-1798.jpg
- alts: Engraved fold-out plate with eight numbered figures of apparatus: a long cylinder, the same cylinder held in a frame beside a bar, a rectangular box round a rounded body, an open box with a slot in one side, and four views of the end of a bar with a blunt piece and a ring
- caption: **Fig. 8.{n}.** Plate Tab. IV of *Philosophical Transactions* 88 (1798), to the paper "An Inquiry concerning the Source of the Heat which is excited by Friction" (the title of the record; pp. 80 to 102), Figs. 1 to 8, from the Internet Archive (item `philtrans03748212`, page images 23 and 24; [archive.org](https://archive.org/details/philtrans03748212), public domain by age, a work of 1798; the record carries the Public Domain Mark 1.0, and the page images carry no use notice and no JSTOR footer). Seen by eye: Figs. 1 and 2, a long cylinder with a rounded end, in Fig. 2 held in a frame beside a bar m; Fig. 3, a rectangular box round a rounded body, with the bar m entering at the left; Fig. 4, an open box with a slot in one side; Figs. 5 to 8, ends of the bar m with a blunt piece n and a ring p. The running head reads "Philos. Trans. MDCCXCVIII. Tab. IV." and the engraver's signature at the lower right was read as "Basire sc." The plate is a fold-out scanned in two halves; the halves were joined by a computer match (offset 3496 pixels across, 1 down) and the join was checked by eye, so a faint seam may show. The lettering of the plate was not compared with the paper; the dimensions of the cylinder are those that §8.2 reads in the text.

### fig-water
- section: 8.2
- after: **(8.36) The water.**
- lead: Fig. 8.{n} draws the readings of the water in the box in Experiment 3 that the paragraph above lists.
- files: fig/fig-water.svg
- alts: Line of temperature against time from 60 degrees at the start to 210 degrees at 150 minutes, through 107 at 60 minutes, 142 at 90, 178 at 120 and 200 at 140, with the rate of rise in each interval and a dashed straight line of 1.0 degree a minute
- caption: **Fig. 8.{n}.** The water of the box in Experiment 3, p. 92: 60 degrees at the start, 107 after 1 hour, 142 after 1 hour 30 minutes, 178 after 2 hours, 200 after 2 hours 20 minutes, and 210, the boiling point that the paper gives for Munich, at 2 hours 30 minutes, when the water "ACTUALLY BOILED" (Fahrenheit's scale). The rates of rise in the five intervals are 0.7833, 1.1667, 1.2, 1.1 and 1.0 degrees a minute; the dashed line is the mean, 150 degrees in 150 minutes, 1.0 a minute. §8.3 (8.104) reads the fall of the rate after 90 minutes and says that the readings do not separate a loss that grows with the temperature from a falling generation. Drawn by this book from the readings of this section.

### fig-heatcount
- section: 8.2
- after: The three rows are recomputed from the printed data by equation (8.30).
- lead: Fig. 8.{n} sets the three rows of the heat count of p. 93 as printed beside the rows computed from the printed data.
- files: fig/fig-heatcount.svg
- alts: Two stacked horizontal bars in pounds of ice-cold water: the printed rows 15.2, 10.37 and 1.01 adding to 26.58, and the computed rows 15.625, 10.37025 and 1.00833 adding to 27.0036; at the right an enlarged scale from 26.3 to 27.6 with the printed total 26.58 below a shaded range of 26.711 to 27.298 and the computed totals 27.0036 and 27.005 inside it
- caption: **Fig. 8.{n}.** The heat count of Experiment 3 on p. 93, in pounds of ice-cold water heated through 180 degrees. Left: the printed rows (water 15.2, cylinder 10.37, iron 1.01, total 26.58) and the rows computed from the printed data by (8.30) (15.625, 10.37025 and 1.00833, total 27.0036). Right, enlarged: the shaded band is the range of the count from the half-unit of each printed datum, 26.711 to 27.298; the printed total 26.58 lies 0.131 below it, and the totals 27.005 (the rows 15.625, 10.37 and 1.01) and 27.0036 (the rows in full) lie inside it. The data range of the water row alone is 15.417 to 15.834, and the printed 15.2 is below it; the book does not know why that row has 15.2. The count is a lower bound of the heat generated, since the table leaves out the box and the heat dispersed. Drawn by this book from the table of this section.

### img-davy
- section: 8.5
- after: Humphry Davy was born on Thursday 17 December 1778 at Penzance.
- lead: Fig. 8.{n} shows two portraits of Humphry Davy, the person of this section.
- files: img/davy-lawrence-royal-society-1821.jpg ;; img/davy-pickersgill-ri-copy-1831.jpg
- alts: Oil portrait of a standing man in a dark coat beside a column with a table of apparatus at the left, three-quarter length ;; Oil portrait of a standing man in a dark coat and grey trousers beside a column with an apparatus at the left
- caption: **Fig. 8.{n}.** Sir Humphry Davy (17 December 1778 to 29 May 1829). Left: an oil portrait by Thomas Lawrence, dated 1821 on Commons, Royal Society, number RS.9343 (the file title and Art UK credit); it shows Davy about 20 years after his engagement of 1801 (§8.6), not the student of 1798 to 1799 of this section; the file is small, 635 by 800 pixels ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Thomas_Lawrence_%281769-1830%29_-_Humphry_Davy_%281778%E2%80%931829%29_-_RS.9343_-_Royal_Society.jpg), public domain). Right: a copy after the portrait of Lawrence by Henry William Pickersgill, dated 1831 on Commons (the date of the copy, 2 years after the death of Davy), Royal Institution, number RIIC 0061; the two files show one likeness, so the pair is not two views of the man ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Henry_William_Pickersgill_%281782-1875%29_-_Humphry_Davy_%281778%E2%80%931829%29_%28copy_after_Thomas_Lawrence%29_-_RIIC_0061_-_Royal_Institution.jpg), public domain).

### fig-weights
- section: 8.4
- after: The ratio of the two limits is $10^{6}/700000 = 1.4286$.
- lead: Fig. 8.{n} draws the gains of Fordyce and Rumford and the two limits of Rumford on one scale, as parts in a million of the weight.
- files: fig/fig-weights.svg
- alts: Horizontal bars on a logarithmic scale in parts in a million of the weight: three gains near 28 to 29 (Fordyce 1/34763 and 1/34415.5, Rumford 1/35904) and two limits, 1.4286 for 1/700000 and 1 for one millionth
- caption: **Fig. 8.{n}.** Changes of weight on freezing, as parts in a million of the weight (logarithmic scale). Orange: the retained gain of Fordyce of 1785, 1/34763 of 2150 31/32 grains (0.061875 grain, 99 divisions); his nominal 1/16 grain, 1/34415.5; and the first run of Rumford in the winter of 1787, 1/35904 of 4811,23 grains (0.134003 grain). Teal: the limits that Rumford states in 1799, 1/700000 ("I should have been able to have measured it") and one millionth ("I should certainly have discovered it"). The conversion to parts in a million (10^6 divided by the denominator) is this book's and is not printed in the chapter; the ratio of the two limits, 1.4286, is printed. The first-run gain is 19.50 and 27.85 times the two limits on its own base, and 19.5 to 33.4 times the limits on the three bases of (8.143), if the balance has the resolution that Rumford states. Drawn by this book from the numbers of this section.

### img-gillray
- section: 8.6
- after: The proprietors of the Royal Institution met on Thursday 7 March 1799
- lead: Fig. 8.{n} shows a satirical print of 1802 of a lecture at the Royal Institution.
- files: img/gillray-royal-institution-lecture-1802.jpg
- alts: Satirical print of a lecture room under a pediment lettered Royal Institution: at a table of glass apparatus one man holds the nose of another who bends forward with smoke behind him, a young man beside them works a machine, and rows of men and women watch, some taking notes
- caption: **Fig. 8.{n}.** "Scientific Researches! - New Discoveries in Pneumaticks! - or - An Experimental Lecture on the Powers of Air", a print by James Gillray; the imprint at the lower right gives the day of publication as 23 May 1802 (the Library of Congress record reads "1802 May 23d."; the figure on the image is small and was not read with certainty), 14 days after Rumford left England on 9 May 1802 (§8.6). The Library of Congress record (LCCN 94509819) names the lecturer as "Thomas Young(?)", with a question mark, and says that the print shows Sir J. C. Hippisley held by the nose; the persons were not checked against another source, and this book does not name them as fact. The print has the words "Royal Institution" on a pediment over the lecture table (seen by eye) and is read here as satire of the lectures at the Royal Institution ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Scientific_researches%21_-_New_discoveries_in_pneumaticks%21_-_or_-_An_experimental_lecture_on_the_powers_of_air_LCCN94509819.jpg), public domain).

### fig-engagement
- section: 8.6
- after: The change from 1799 to 1800 is +4,668 pounds, 73.2 per cent
- lead: Fig. 8.{n} draws the dated acts of the engagement of Davy from the table of (8.230) and the income of the Royal Institution from (8.233).
- files: fig/fig-engagement.svg
- alts: Left, seven dated acts from 5 January to 25 April 1801 with the days since the row above: 26, 16, 20, 3, 5 and 40; right, bars of the income of the Royal Institution in pounds for 1799 to 1802: 6,379, 11,047, 3,474 and 2,999
- caption: **Fig. 8.{n}.** Left: the dated acts of the table of (8.230), 5 January to 25 April 1801, with the weekday that the section computes and the days since the row above (26, 16, 20, 3, 5 and 40); 42 days separate the first row from the minute of the managers of 16 February, and 45 days separate the arrival of Davy on 11 March from his first lecture on 25 April, a Saturday that Bence Jones prints as a Tuesday (§8.6). Orange marks the minute and letter of 16 February, the arrival and the first lecture. Right: the income of the Royal Institution as Bence Jones prints it, 6,379, 11,047, 3,474 and 2,999 pounds for 1799 to 1802, sum 23,899; the changes are +73.2, −68.6 and −13.7 per cent, and the income of 1802 is 27.1 per cent of that of 1800. What the sums count is not stated in the rows; the figures are Bence Jones's as the text of an OCR gives them. Drawn by this book from the table and the sums of this section.

### fig-coverings
- section: 8.7
- after: The table of p. 93 has an error in its column heads
- lead: Fig. 8.{n} draws the times of cooling of the series of 1803 that the paragraph above reads.
- files: fig/fig-coverings.svg
- alts: Horizontal bars of the minutes to cool through the standard interval: 36.5 with a layer of Irish linen, 42, 35.75, 30.25 and 34.25 with one, two, four and eight coatings of varnish, and 36.125 blackened over a wax candle, each with a diamond at the naked time of about 55 minutes
- caption: **Fig. 8.{n}.** Minutes to cool through the standard interval of 10 degrees, covered sides against the naked instrument of the same series (diamond). The register of 11 March 1803: 36 1/2 minutes for No. 2 with a layer of Irish linen, 55 for No. 1 naked, a ratio of 1.5068. Spirit varnish (p. 93): one coating 42 minutes against 55 1/2, two coatings 35 3/4 against 55 1/4, four coatings 30 1/4 against 55 1/2, eight coatings 34 1/4 against 55; the quotients are 0.757, 0.647, 0.545 and 0.623. Candle-black, No. 11 (p. 95): 36 1/8 minutes against 55 7/8, a quotient of 0.646. The naked time differs from row to row. The time is shortest at four coatings, and Rumford writes that after eight coatings he "had passed the limit of thickness which produced the greatest effect". The heads of the printed table of p. 93 are swapped against its text; this book follows the text and the numbers. Drawn by this book from the numbers of §8.7.

### fig-joule
- section: 8.9
- after: Joule's own value in the same paragraph is 772.
- lead: Fig. 8.{n} draws the lines of the table above, the bound of (8.365) and the two values of Joule.
- files: fig/fig-joule.svg
- alts: Horizontal bars of the quotient in foot-pounds for one pound-degree: 1034.61 for the inputs of Joule, 1018.52 and 1018.33 for the totals 27.00 and 27.005, 2069.22 for two horses and 827.69 for a horse at 26,400, with dashed lines at 772 and 838 and a narrow shaded band from 1025.98 to 1043.32
- caption: **Fig. 8.{n}.** The quotient $K_J$ of (8.361), 33,000 times 150 divided by 180 times the count, in foot-pounds for each pound-degree of heat: 1034.61 with the inputs of Joule (33,000 foot-pounds a minute, 150 minutes, the count 26.58); 1018.52 with the total 27.00; 1018.33 with 27.005; 2069.22 with two horses at 33,000 each; 827.69 with a horse at 26,400 (Watt to Boulton, 1784). Each of the last four lines changes one premise and keeps the others: it is a sensitivity and not a bound. The shaded band, 1025.98 to 1043.32, is the bound from the half-unit of the last printed digit of each input (half-width 8.67). The dashed lines are the two values of Joule, 772 and 838, which are outside the bound; the quotient is 1.3402 times the first and 1.2346 times the second. Under three premises that the paper does not show, 1034.61 is the largest value that the ratio of the run can take (8.366). Drawn by this book from the numbers of §8.9.
