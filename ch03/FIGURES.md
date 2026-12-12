# Figure plan of chapter 3

47 figures: 15 drawn by `code/ch03/figures.py` (files in `ch03/fig/`) and 32 groups of photographs and scans (the 68 files of `ch03/img/`, each used once).
`code/ch03/add_figures.py` reads this file and inserts each figure into `chapter03.md`, after the paragraph that starts with the `after` text.
The `section` field is checked against the nearest heading `## 3.k` above the anchor (`head` = before `## 3.1`). `{n}` becomes the number by order of appearance.
Each caption keeps the caveat of its entry in `ch03/img/MANIFEST.md`. A fact from the chapter, not from the picture, names its section.
Licence statements come from the manifest; the JSTOR notice is repeated in each caption of a JSTOR scan.

### fig-timeline
- section: head
- after: The chapter follows one object in its documents
- lead: Fig. 3.{n} shows the dated events of the chapter in time order.
- files: fig/fig-timeline.svg
- alts: Timeline from 1701 to 1805 with 30 dated events: Newton, Amontons, Fahrenheit, Boerhaave, Bernoulli, Martine, Richmann, Black, the Enquiry, Wilcke, Watt, Cavendish, Irvine, Robison
- caption: **Fig. 3.{n}.** The events of the chapter, 1701 to 1805. A dot is an event with a day; a bar is an event known only by its year or by a span of years. Colours group the people of the sections. Each date is the one that the section named in brackets prints; labels marked NS or OS give the style of the date. The 1757 to 1759 bar is the span of the two winters that Black's letter of 1780 allows (§3.10). Drawn by this book from the dates of those sections.

### fig-scales
- section: head
- after: The chapter keeps each author's degree and unit
- lead: Fig. 3.{n} sets the scales of 1701 to 1776 side by side, and Newton's printed multiples against his own table.
- files: fig/fig-scales.svg
- alts: Left: six vertical scales from the freezing to the boiling of water with the printed fixed points. Right: five points of Newton's multiples of body heat against column 1 divided by 12
- caption: **Fig. 3.{n}.** Left: the fixed points of six scales, each as its author prints it, drawn as the per cent of the way from the author's freezing point to the author's boiling point. Newton 1701: 0, 12 (body heat) and 33 (water begins to boil), by the oil thermometer; Amontons 1703: 51½ pouces of mercury at freezing and 73 pouces at boiling; Fahrenheit 1724: 0, 32, 96 and 212; Réaumur 1730: 0 and 80; Celsius 1742: 100 at freezing and 0 at boiling; Wilcke 1776: 0 and 100. Right: the multiples of the heat of the human body that Newton prints on p. 827 (3, 6, 8, 12, 16) against column 1 of his table on p. 825 divided by 12 (2.83, 6.00, 8.00, 12.17, 16.00); the dashed line is equality (§3.1). Drawn by this book from the printed numbers.

### img-newton-1701
- section: 3.1
- after: Newton prints a table of heats with the description of each
- lead: Fig. 3.{n} shows the two pages of Newton's paper of 1701 that hold the table.
- files: img/newton-1701-pt270-p824.jpg ;; img/newton-1701-pt270-p825.jpg
- alts: Printed page 824 of the Philosophical Transactions headed Scala Graduum Caloris ;; Printed page 825 with the table of the degrees of heat
- caption: **Fig. 3.{n}.** Pages 824 and 825 of the *Philosophical Transactions*, no. 270 (1701): "Scala Graduum Caloris. Calorum Descriptiones & Figna", in Latin. Page 825 holds the table of §3.1. The archive.org record dates the item 1700; the chapter dates the paper 1701 ([Internet Archive](https://archive.org/details/jstor-102813), no rights field; public domain by age; the scan carries a notice that the JSTOR "Early Journal Content" may be used for non-commercial purposes; [Internet Archive](https://archive.org/details/jstor-102813), no rights field; public domain by age; the scan carries a notice that the JSTOR "Early Journal Content" may be used for non-commercial purposes).

### fig-newton-table
- section: 3.1
- after: Every row lies within 0.5 of the formula.
- lead: Fig. 3.{n} draws the 17 rows of Newton's table against the geometric rule, and the oil volumes against the printed degrees.
- files: fig/fig-newton-table.svg
- alts: Left: bars of the printed column 1 minus 12 times 2 to the power g minus 1, for 17 rows; right: five oil readings, the degree from the volume minus the printed degree
- caption: **Fig. 3.{n}.** Left: for each of the 17 rows of Newton's table (p. 825), the printed degree of column 1 minus $12\cdot 2^{g-1}$, with $g$ the entry of column 2. The five rows at $g$ = 1, 2, 3, 4, 5 are exact (12, 24, 48, 96, 192); the largest difference is 0.452, at the row 161 ($g = 19/4$). Right: for the five oil readings of p. 827 to 828, the degree $12(V-10000)/256$ minus the printed degree; the band is half a part of the oil volume, ±0.0234 (method (d)). The tin reading 11516 gives 71.06 against the printed 72 (§3.1). Drawn by this book.

### fig-newton-cooling
- section: 3.1
- after: **(3.15) How much the choice of form
- lead: Fig. 3.{n} draws the two printed forms of the cooling rule and the difference they make at four rows of the table.
- files: fig/fig-newton-cooling.svg
- alts: Left: three cooling curves, the whole-heat form and the excess form for air at 1 and at 2, with the anchors 72 and 12; right: bars of the difference at the rows 96, 136, 161 and 192
- caption: **Fig. 3.{n}.** Left: the cooling of an iron in Newton's two printed forms, with the anchors 72 (tin sets, time 0) and 12 (body heat, time 1): the whole-heat form $t_1(t_2/t_1)^s$ (p. 827) and the excess form with the air at 1 and at 2 (p. 828). The four squares are the rows 96, 136, 161 and 192, which lie before the anchor 72. Right: the excess form minus the whole form at those rows: +0.78 and +1.67 at 96, +6.06 and +13.10 at 192, for the air at 1 and at 2. The air degree is not printed; the figure shows the effect of the choice (§3.1, (3.15)). Drawn by this book.

### fig-amontons-zero
- section: 3.1
- after: *Uncertainty.* With $\pm\tfrac12$ pouce
- lead: Fig. 3.{n} draws the zero of Amontons's air thermometer with its bounds, and his pressure ratio against the modern one.
- files: fig/fig-amontons-zero.svg
- alts: Left: two horizontal bars for the zero in Fahrenheit degrees below freezing, 408.0 to 456.6 and 414.6 to 448.9, with a point at 431.16 and a line at the modern 491.67; right: two bars, 1.4175 and 1.3661
- caption: **Fig. 3.{n}.** Left: the zero of Amontons's air thermometer, from the straight line through his two printed readings (51½ pouces at freezing, 73 pouces at boiling): 431.16 Fahrenheit degrees below freezing. The long bar moves each reading by half a pouce (408.0 to 456.6); the short bar moves 51½ by ¼ pouce and 73 by ½ pouce (414.6 to 448.9). The line at 491.67 is the modern zero, 273.15 K times 9/5 [assumption]; it lies above both bars. Right: the ratio of the two printed heights, 73/51½ = 1.4175, and the ratio of pressures of a modern gas at fixed volume, 373.15/273.15 = 1.3661 [assumption] (§3.1, (3.8)). Drawn by this book.

### img-taylor
- section: 3.2
- after: Taylor's paper is one page
- lead: Fig. 3.{n} shows Taylor's page and a portrait of Taylor.
- files: img/taylor-1723-pt32-p291.jpg ;; img/taylor-goupy-npg-1720.jpg
- alts: Printed page 291 of the Philosophical Transactions: an account of an experiment on the expansion of the liquor in the thermometer ;; Brook Taylor, half length, in a blue coat
- caption: **Fig. 3.{n}.** Left: p. 291 of the *Philosophical Transactions*, vol. 32, Brook Taylor's "An Account of an Experiment, Made to Ascertain the Proportion of the Expansion of the Liquor in the Thermometer". The archive.org record dates the item 1722; the chapter cites 1723 ([Internet Archive](https://archive.org/details/jstor-103619), no rights field; public domain by age; the scan carries a notice that the JSTOR "Early Journal Content" may be used for non-commercial purposes). Right: Brook Taylor, painted by Louis Goupy in 1720, National Portrait Gallery, London ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Taylor_Brook_Goupy_NPG.jpg), public domain).

### img-fahrenheit
- section: 3.2
- after: Fahrenheit's experiments on water that stays liquid
- lead: Fig. 3.{n} shows a plate and the first page of Fahrenheit's paper in the *Philosophical Transactions* of 1724.
- files: img/fahrenheit-1724-pt33-plate.jpg ;; img/fahrenheit-1724-pt33-p78.jpg
- alts: Engraved plate of the Philosophical Transactions with figures of a glass ball and a tube ;; Printed page 78 headed Experimenta et Observationes de Congelatione Aquae in Vacuo Factae
- caption: **Fig. 3.{n}.** Left: a plate that goes with Fahrenheit's papers in the *Philosophical Transactions*, vol. 33 (1724). Right: p. 78, "Experimenta & Observationes De Congelatione Aquae in Vacuo Factae" ([Internet Archive](https://archive.org/details/jstor-103744), no rights field; public domain by age; the scan carries a notice that the JSTOR "Early Journal Content" may be used for non-commercial purposes; [Internet Archive](https://archive.org/details/jstor-103744), no rights field; public domain by age; the scan carries a notice that the JSTOR "Early Journal Content" may be used for non-commercial purposes).

### img-boerhaave
- section: 3.2
- after: Boerhaave's *Elementa chemiae* was printed at Leiden in 1732.
- lead: Fig. 3.{n} shows the title page of a print of the *Elementa chemiae* of 1732 and two portraits of Boerhaave.
- files: img/boerhaave-1732-elementa-title.jpg ;; img/boerhaave-de-gelder-mauritshuis.jpg ;; img/boerhaave-troost-leuven.jpg
- alts: Title page of Boerhaave's Elementa chemiae, 1732 ;; Herman Boerhaave, half length, painted by Arent de Gelder ;; Herman Boerhaave in a print after Cornelis Troost
- caption: **Fig. 3.{n}.** Left: the title page of Boerhaave's *Elementa chemiae*, 1732. This scan is the Leipzig print (Caspar Fritsch), not the Leiden print that §3.2 cites ([Internet Archive](https://archive.org/details/b3053219x_0001), Public Domain Mark). Centre: Herman Boerhaave, painted about 1722 by Arent de Gelder, Mauritshuis, The Hague, no. 757 ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Arent_de_Gelder_-_Portrait_of_Herman_Boerhaave_(1688-1738)_-_757_-_Mauritshuis.jpg), public domain). Right: Boerhaave in a portrait by Cornelis Troost (1696 to 1750), KU Leuven library PA00471; the date is not known ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:H._Boerhaave,_PA00471.jpg), public domain).

### img-reaumur-celsius
- section: 3.2
- after: **(3.35) Réaumur's scale in the same years
- lead: Fig. 3.{n} shows portraits of Réaumur and Celsius, who made the other scales of these years.
- files: img/reaumur-bernigeroth.jpg ;; img/celsius-arenius.jpg ;; img/celsius-rijksmuseum-1794.jpg
- alts: Engraved portrait of Réaumur in a wig, in an oval frame ;; Portrait of Anders Celsius, half length ;; Print of Anders Celsius, head and shoulders in an oval
- caption: **Fig. 3.{n}.** Left: René-Antoine Ferchault de Réaumur in an engraving by Johann Martin Bernigeroth; Commons gives "18th century", and the credit is a Smithsonian Libraries file ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:R%C3%A9aumur.jpg), public domain). Centre: Anders Celsius, painted by Olof Arenius; a cleaned-up copy of the image of the Uppsala Observatory; Commons gives the painter's life, 1700 to 1766, as the date ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Anders_Celsius.jpg), public domain). Right: Celsius in a print of 1794 to 1825, 50 years or more after his death in 1744, Rijksmuseum RP-P-1909-20 ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Portret_van_Anders_Celsius,_RP-P-1909-20.jpg), CC0). None of the three is a portrait of the chapter's measurements.

### fig-mixture-rules
- section: 3.2
- after: **(3.25) The 20 and the 13.575.**
- lead: Fig. 3.{n} draws what the rules by volume and by mass give for two mixtures of water and mercury, against the capacity ratio 2/3.
- files: fig/fig-mixture-rules.svg
- alts: Two rows of dots on one axis: for water at 100 with mercury at 150 and for water at 150 with mercury at 100, the mixture degree by volume, by mass, and with the capacity 2/3
- caption: **Fig. 3.{n}.** The degree of a mixture of equal measures of water and mercury, by three rules. By volume (equal heat capacity per measure): 125 in both cases. By mass (mercury 13.575 times as heavy per measure, so that its capacity is 13.575 times that of water): 146.57 for water at 100 with mercury at 150, and 103.43 for water at 150 with mercury at 100. With Black's ratio of 2/3 per measure (§3.7): 120 and 130, the values he prints. Boerhaave's sentence is read in §3.2, (3.25); Black's two values are in §3.7. Drawn by this book.

### img-bernoulli-portraits
- section: 3.3
- after: The book is the *Hydrodynamica, sive de viribus
- lead: Fig. 3.{n} shows five likenesses of Daniel Bernoulli.
- files: img/bernoulli-huber-portrait.jpg ;; img/bernoulli-rijksmuseum-1744.jpg ;; img/bernoulli-eth-portrait.jpg ;; img/bernoulli-grooth-1790.jpg ;; img/bernoulli-haid-print.jpg
- alts: Daniel Bernoulli, half length, attributed to Huber ;; Daniel Bernoulli in an engraving of 1744 ;; Daniel Bernoulli, half length, ETH portrait ;; Daniel Bernoulli by Grooth, small ;; Daniel Bernoulli in an engraving by Haid after Huber
- caption: **Fig. 3.{n}.** Daniel Bernoulli (1700 to 1782). From left: attributed to Johann Rudolf Huber, about 1720 to 1725; the holder is not checked ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Portr%C3%A4t_des_Daniel_Bernoulli.jpg), public domain). A print of 1744, Rijksmuseum RP-P-1908-3249 ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Portret_van_Daniel_Bernoulli,_RP-P-1908-3249.jpg), CC0). A portrait of about 1750, maker unknown, ETH-Bibliothek Zurich ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:ETH-BIB-Bernoulli,_Daniel_(1700-1782)-Portrait-Portr_10971.jpg), public domain). A portrait by Johann Nikolaus Grooth, 1790; small file ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Daniel_Bernoulli_by_Grooth.jpg), public domain). An engraving by Johann Jakob Haid after Huber, dated "18th century" ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Daniel_Bernoulli_001.jpg), public domain).

### img-hydrodynamica
- section: 3.3
- after: Sectio X runs from p. 200 to p. 243.
- lead: Fig. 3.{n} shows the title page of the *Hydrodynamica*, the first page of Sectio X, and the plate of Sectio X.
- files: img/bernoulli-hydrodynamica-1738-title-leaf.jpg ;; img/bernoulli-1738-sectio-x-p200.jpg ;; img/bernoulli-1738-tab-fig56.jpg
- alts: Title page of Hydrodynamica, Strasbourg 1738, with a vignette ;; Printed page 200, the start of Sectio X ;; Fold-out plate with Fig. 56, a vessel with a piston and particles
- caption: **Fig. 3.{n}.** Daniel Bernoulli, *Hydrodynamica*, Strasbourg, 1738. Left: the title page; the vignette is signed, but the signature is not legible. Centre: p. 200, the start of Sectio X. Right: the plate with Fig. 56, folded in the original. Both are Google Books scans; a Google mark may stand on a leaf ([Internet Archive](https://archive.org/details/bub_gb_VP5xrx373N4C), Public Domain Mark; [Internet Archive](https://archive.org/details/bub_gb_VP5xrx373N4C), Public Domain Mark; [Internet Archive](https://archive.org/details/bub_gb_VP5xrx373N4C), Public Domain Mark).

### img-hales
- section: 3.3
- after: **(3.57) Hales's coal.**
- lead: Fig. 3.{n} shows the title page of Hales's *Vegetable Staticks* and a portrait of Hales.
- files: img/hales-1727-title.jpg ;; img/hales-mcardell-1759.jpg
- alts: Title page of Stephen Hales, Vegetable Staticks, London 1727 ;; Stephen Hales in a mezzotint of 1759, half length
- caption: **Fig. 3.{n}.** Left: the title page of Stephen Hales's *Vegetable Staticks*, London, 1727; the scan is from microfilm, with dark edges ([Internet Archive](https://archive.org/details/bim_eighteenth-century_vegetable-staticks-or-_hales-stephen_1727), no rights field; public domain by age). Right: Stephen Hales in a mezzotint by James McArdell of 1759; the National Portrait Gallery record is mw36766 ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Stephen_Hales_Mezzotint.jpg), public domain).

### img-martine
- section: 3.4
- after: **(3.70) The data.**
- lead: Fig. 3.{n} shows three pages of Martine's *Essays* of 1740.
- files: img/martine-1740-p227.jpg ;; img/martine-1740-p259-heating-table.jpg ;; img/martine-1740-p260-cooling-table.jpg
- alts: Printed page 227 of Martine's Essays Medical and Philosophical ;; Printed page 259 with the table of the heating of water and mercury ;; Printed page 260 with the table of the cooling of water and mercury
- caption: **Fig. 3.{n}.** George Martine, *Essays Medical and Philosophical*, London, 1740. Left: p. 227, which names Newton (§3.4). Centre: p. 259, the heating tables. Right: p. 260, the cooling tables. The scans are from microfilm, with dark edges ([Internet Archive](https://archive.org/details/bim_eighteenth-century_essays-medical-and-philo_martine-george-md-o_1740), no rights field; public domain by age).

### fig-martine-curves
- section: 3.4
- after: The ratio $K_{\rm Hg}/K_{\rm w}$ is 1.92 for table 1
- lead: Fig. 3.{n} draws the four tables of Martine with a fit of each.
- files: fig/fig-martine-curves.svg
- alts: Four panels: the heating of water and mercury in tables 1 and 3 with fitted curves; the natural log of the excess over the air in the cooling tables 2 and 4 with straight lines
- caption: **Fig. 3.{n}.** Martine's four tables (pp. 259 and 260), typed from the page images (§3.4). Top: the two heating tables, water (circles) and mercury (squares), with a curve of the form $t_{\rm eq} - (t_{\rm eq} - t_0)e^{-K\tau}$ fitted by this book (a model of this book, not of Martine). Bottom: the two cooling tables as $\ln(\text{excess over the air}/\text{first excess})$ against the minutes, with the air at 52 and 51; the lines are Newton's law with the constants of (3.71), 0.0395 and 0.0735 per minute (table 2) and 0.0213 and 0.0403 per minute (table 4). Mercury cools 1.86 and 1.89 times as fast as water, and heats 1.92 and 2.59 times as fast on the fit; the 93- and 93+ of the page are entered as 93. Drawn by this book.

### img-krafft
- section: 3.5
- after: The record of the two men differs in size.
- lead: Fig. 3.{n} shows two portraits of Krafft; no portrait of Richmann was found.
- files: img/krafft-rijksmuseum-1747.jpg ;; img/krafft-majer-1746.jpg
- alts: Georg Wolfgang Krafft, portrait of 1747 ;; Georg Wolfgang Krafft, portrait of 1746 by Majer
- caption: **Fig. 3.{n}.** Georg Wolfgang Krafft (1701 to 1754). Left: a portrait print of 1747, Rijksmuseum RP-P-1918-657 ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Portret_van_Georg_Wolfgang_Krafft,_RP-P-1918-657.jpg), CC0). Right: a portrait by Wolfgang Dietrich Majer of 1746, from an exhibition catalogue of 2011 ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Georg_Wolfgang_Krafft_(1701%E2%80%931754).jpg), public domain).

### img-richmann-1750
- section: 3.5
- after: **(3.85) Richmann's table, columns C.VI and C.V.**
- lead: Fig. 3.{n} shows the title page of the volume and p. 158 with Richmann's two tables.
- files: img/richmann-1750-title.jpg ;; img/richmann-1750-p158-table.jpg
- alts: Title page of Novi Commentarii Academiae Scientiarum Imperialis Petropolitanae, volume 1 ;; Printed page 158 with two tables of columns of numbers
- caption: **Fig. 3.{n}.** Left: the title page of *Novi Commentarii Academiae Scientiarum Imperialis Petropolitanae*, volume 1, St Petersburg; the archive.org record dates the item 1748, and the chapter cites the volume as 1750. Right: p. 158, Richmann's Tables I and II ([Internet Archive](https://archive.org/details/novicommentariac01impe), no rights field; public domain by age).

### fig-richmann-weights
- section: 3.5
- after: **(3.98) The weight that C.VII implies.**
- lead: Fig. 3.{n} draws the weight that each printed row of column C.VII implies.
- files: fig/fig-richmann-weights.svg
- alts: Two dot plots, one per table, of the implied weight w for each row, with a band of plus or minus 0.25 around 1.5 and around 3
- caption: **Fig. 3.{n}.** For each row of Richmann's Table I (left, 10 rows) and Table II (right, 20 rows), the weight $w$ of the vessel and the thermometer that the printed C.VII implies, at the degree of the previous C.IV (§3.5, (3.98)). The band is ±0.25 about 1½ in Table I and about 3 in Table II. Eight of the ten rows of Table I and 18 of the 20 rows of Table II lie inside it; the rows outside it are 9 and 14 (Table I) and 58 and 60 (Table II). Drawn by this book.

### fig-richmann-mixtures
- section: 3.5
- after: **(3.99) The shortfall against the excess over the air.**
- lead: Fig. 3.{n} draws Richmann's four experiments against his own mean and against Krafft's value.
- files: fig/fig-richmann-mixtures.svg
- alts: Left: for Experiments III to VI, bars of the observed degree minus Richmann's mean and minus Krafft's value; right: the shortfall below the mean divided by the excess over the air at 66
- caption: **Fig. 3.{n}.** Richmann's Experiments III to VI (pp. 170 to 171). Left: the observed degree minus the plain mean of the masses ($-2$, $-4$, $-3\tfrac23$, $-2$), and minus Krafft's value with the weights 11 and 8 (+5.60, +2.63, +2.19, +3.20). Right: the shortfall of the observed degree below the mean, divided by the excess of the observed degree over the air at 66; the values lie between 0.0588 and 0.0714, and the four intervals for a half degree of error in each reading have the common part 0.0583 to 0.0694 (§3.5, (3.99)). Drawn by this book.

### fig-richmann-exp9
- section: 3.5
- after: **(3.100) The cooling constant of Experiment IX.**
- lead: Fig. 3.{n} draws Experiment IX against the law with its two constants, and the printed difference of each row.
- files: fig/fig-richmann-exp9.svg
- alts: Top: the observed degrees, the printed calculation and the law curve against the minutes; bottom: bars of the printed calculation minus the observed degree for 35 rows
- caption: **Fig. 3.{n}.** Richmann's Experiment IX (pp. 183 and 184): a phial of boiling water in air near 20 degrees. Top: the observed degrees (circles), his printed calculation (crosses) and the law of (3.93) with the constants $a = 162$ and $b = 9$ taken from the first reading and the air at 20 (line). Bottom: the printed calculation minus the observed degree, for the 35 rows that have a calculation; the calculation lies above the observation in 13 rows (rows 2 to 13 and 42) and below it in 22 (rows 14 to 38). Drawn by this book.

### img-richmann-death
- section: 3.5
- after: **(3.96) Dates.**
- lead: Fig. 3.{n} shows an engraving of Richmann's death, drawn long after, and two pages of the account of it in the *Philosophical Transactions*.
- files: img/richmann-death-scene-1863.png ;; img/richmann-death-1755-pt49-p61.jpg ;; img/richmann-death-1755-pt49-p69.jpg
- alts: Engraving of a man struck by lightning in a room, with onlookers ;; Printed page 61 headed An Account of the Death of Mr. George William Richman ;; Printed page 69 of the same account
- caption: **Fig. 3.{n}.** Left: the death of Richmann, struck by lightning in 1753; an imagined engraving of the 19th century (the Commons credit names a book of 1863), not a record of the event ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Mort_du_Richmann.png), public domain). Centre and right: pp. 61 and 69 of the *Philosophical Transactions*, vol. 49, "An Account of the Death of Mr. George William Richman" ([Internet Archive](https://archive.org/details/jstor-104909), no rights field; public domain by age; the scan carries a notice that the JSTOR "Early Journal Content" may be used for non-commercial purposes; [Internet Archive](https://archive.org/details/jstor-104909), no rights field; public domain by age; the scan carries a notice that the JSTOR "Early Journal Content" may be used for non-commercial purposes).

### img-bordeaux
- section: 3.6
- after: Black was 25 or 26 years old when his thesis
- lead: Fig. 3.{n} shows a map of Bordeaux, where Black was born.
- files: img/bordeaux-sduk-map-1832.jpg
- alts: Engraved map of Bordeaux, France, with the river and the city in grey and colour
- caption: **Fig. 3.{n}.** A map of Bordeaux, published by the Society for the Diffusion of Useful Knowledge in 1832, more than 100 years after Black's birth ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:1832_S.D.U.K._Map_of_Bordeaux,_France_-_Geographicus_-_Bordeaux-SDUK-1832.jpg), public domain).

### img-black-portraits
- section: 3.6
- after: Black's later life, as far as the chapter needs it
- lead: Fig. 3.{n} shows four likenesses of Joseph Black.
- files: img/black-engraving-heath-1800.jpg ;; img/black-rijksmuseum-portrait.jpg ;; img/black-posselwhite-pa05525.jpg ;; img/black-rogers-nlm-b02979.jpg
- alts: Joseph Black in a stipple engraving after Raeburn ;; Joseph Black, portrait print, Rijksmuseum ;; Joseph Black, stipple print by Posselwhite ;; Joseph Black, portrait from the National Library of Medicine
- caption: **Fig. 3.{n}.** Joseph Black. From left: a stipple engraving of 1800 by James Heath after Henry Raeburn; the oil was not found ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Black_Joseph.jpg), public domain). A portrait print, Rijksmuseum RP-P-1910-1162, dated between 1779 and 1832 ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Portret_van_Joseph_Black,_RP-P-1910-1162.jpg), CC0). A stipple print by James Posselwhite, KU Leuven library PA05525; the date is not known ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Black,_PA05525.jpg), public domain). A portrait by J. Rogers, National Library of Medicine B02979; Commons gives "before 1800", and the publisher (Blackie and Son) is the Commons statement only ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Joseph_Black_b1728.jpg), public domain).

### img-black-thesis
- section: 3.6
- after: **(3.126) The thesis of 1754 holds the same weighings.**
- lead: Fig. 3.{n} shows the title page of Black's thesis.
- files: img/black-1754-thesis-title.jpg
- alts: Title page of Black's Dissertatio medica inauguralis de humore acido a cibis orto et magnesia alba, Edinburgh 1754
- caption: **Fig. 3.{n}.** The title page of Black's *Dissertatio medica inauguralis, de humore acido a cibis orto, et magnesia alba*, Edinburgh, 1754 ([Internet Archive](https://archive.org/details/b30353816), Public Domain Mark).

### img-black-essays
- section: 3.6
- after: **(3.110) to (3.113) The weighings in the fire.**
- lead: Fig. 3.{n} shows the title page of the book of 1756 and p. 157, with Black's weighings.
- files: img/black-essays-1756-title-leaf.jpg ;; img/black-1756-p157.jpg
- alts: Title page of Essays and Observations, Physical and Literary, volume 2, 1756 ;; Printed page 157 of the same book, with Black's paper
- caption: **Fig. 3.{n}.** Left: the title page of *Essays and Observations, Physical and Literary*, volume 2, 1756, in which Black's paper stands; the volume number is the image report's, and the archive.org record does not state it ([Internet Archive](https://archive.org/details/essaysobservatio02roya), no rights field; public domain by age). Right: p. 157 of the 1756 Edinburgh edition, with the footnote dated June 5, 1755 ([Internet Archive](https://archive.org/details/essaysobservatio00phil), no rights field; public domain by age).

### img-cullen-portraits
- section: 3.6
- after: William Cullen is the other man of the episode.
- lead: Fig. 3.{n} shows five likenesses of William Cullen.
- files: img/cullen-cochran-pg1479.jpg ;; img/cullen-hunterian-style-of-cochran.jpg ;; img/cullen-david-martin-1776.jpg ;; img/cullen-glasgow-university.jpg ;; img/cullen-pettigrew-1834.jpg
- alts: William Cullen painted by Cochran, 1768 ;; William Cullen in the style of Cochran ;; William Cullen painted by David Martin, 1776 ;; William Cullen, University of Glasgow portrait ;; William Cullen in a small engraved portrait of 1834
- caption: **Fig. 3.{n}.** William Cullen (1710 to 1790). From left: by William Cochran, 1768, National Galleries of Scotland PG 1479 ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:William_Cochran_-_William_Cullen,_1710_-_1790._Chemist_and_physician_-_PG_1479_-_National_Galleries_of_Scotland.jpg), public domain). In the style of Cochran, 1760s, Hunterian Museum, Glasgow, GLAHA-44194; the record says the hand is not Cochran's own ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:William_Cochran_(1738-1785)_(style_of)_-_William_Cullen_(1710%E2%80%931790)_-_GLAHA-44194_-_Hunterian_Museum_and_Art_Gallery.jpg), public domain). By David Martin, 1776 ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:WilliamCullenportrait.jpg), public domain). A portrait of the 18th century, University of Glasgow Story UGSP00091; maker and date not known ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:William_Cullen.jpg), public domain). A small engraved portrait in Pettigrew's *Medical Portrait Gallery*, 1834 ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Cullen_William.jpg), public domain).

### img-cullen-p145
- section: 3.6
- after: **(3.118) Cullen's cold from evaporation.**
- lead: Fig. 3.{n} shows the first page of Cullen's paper in the same volume.
- files: img/cullen-1756-p145.jpg
- alts: Printed page 145 of Essays and Observations, with Cullen's paper
- caption: **Fig. 3.{n}.** P. 145 of the *Essays and Observations, Physical and Literary* of 1756 (the Edinburgh edition), the start of Cullen's account of the cold produced by evaporating fluids; the volume number is not shown on the leaf ([Internet Archive](https://archive.org/details/essaysobservatio00phil), no rights field; public domain by age).

### img-glasgow
- section: 3.7
- after: Black printed nothing on heat in 1756.
- lead: Fig. 3.{n} shows a view of Glasgow in the style of the Slezer prints.
- files: img/glasgow-prospect-slezer-type.jpg
- alts: Long engraved view of the town of Glasgow from the south, with a river in front
- caption: **Fig. 3.{n}.** "The Prospect of ye Town of Glasgow from ye South", National Library of Scotland. The date of the print was not read; the 2004 that Commons shows is the date of the photograph's upload. Check the NLS record before dating the view ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Glasgow_-_%27The_Prospect_of_ye_Town_of_Glasgow_from_ye_South%27_(5372742532).jpg), public domain).

### img-black-lectures
- section: 3.7
- after: The persons are two.
- lead: Fig. 3.{n} shows the title pages of two editions of Black's *Lectures*.
- files: img/black-lectures-1803-title-leaf.jpg ;; img/black-lectures-1807-elements.jpg
- alts: Title page of Lectures on the Elements of Chemistry, Edinburgh 1803 ;; Title page of the Philadelphia edition of Black's Lectures on the Elements of Chemistry, 1807
- caption: **Fig. 3.{n}.** Left: the title page of the *Lectures on the Elements of Chemistry* of 1803, edited by Robison; Wellcome Library scan, item b22014366_0003; the volume number is not named in the record ([Internet Archive](https://archive.org/details/b22014366_0003), Public Domain Mark). Right: the title page of the Philadelphia edition of 1807, from the American Institute of Physics library ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Elements-1.jpg), public domain).

### img-figuier-black
- section: 3.7
- after: **The first experiment: the plan and the data.**
- lead: Fig. 3.{n} shows how a book of the 19th century pictured Black's experiment.
- files: img/black-figuier-calorique-scene.png
- alts: Engraving of a man in a wig at a table with glass vessels, a scene from Figuier's book
- caption: **Fig. 3.{n}.** "Joseph Black fait l'expérience du calorique latent" (the Commons title), a plate of Louis Figuier's *Les Merveilles de la science*, 1867 to 1891. The scene was imagined about 100 years after Black's experiments; it is not a record of what Black did ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:T1-_d083_-_Joseph_Black_fait_l%27exp%C3%A9rience_du_calorique_latent.png), public domain).

### img-black-ice-pages
- section: 3.7
- after: **The second experiment: ice in hot water.**
- lead: Fig. 3.{n} shows the two pages of the *Lectures* that hold the experiments on ice.
- files: img/black-1803-p122.jpg ;; img/black-1803-p124.jpg
- alts: Printed page 122 of Black's Lectures, with the first experiment on the melting of ice ;; Printed page 124 of Black's Lectures, with the second experiment
- caption: **Fig. 3.{n}.** Pp. 122 and 124 of Black's *Lectures on the Elements of Chemistry*, Edinburgh, 1803 (the pages of the first and second experiments of §3.7) ([Internet Archive](https://archive.org/details/b22014366_0003), Public Domain Mark; [Internet Archive](https://archive.org/details/b22014366_0003), Public Domain Mark).

### fig-black-ice
- section: 3.7
- after: **The uncertainty of the second experiment.**
- lead: Fig. 3.{n} draws the water glass of the first experiment and the totals of heat of both experiments.
- files: fig/fig-black-ice.svg
- alts: Left: the warming of a glass of water from 33 toward the air at 47 by Newton's rule, with the printed points 33 and 40; right: three horizontal bars for the heat that melts ice from three calculations, with the modern value
- caption: **Fig. 3.{n}.** Left: the glass of water of the first experiment (p. 121): 33 at the start and 40 after half an hour, with the air at 47. The curve is Newton's rule with the constant that the two printed points fix, 1.386 per hour (a model of this book, (3.137)); at 40 the heat flows at half the rate at 33. Right: the heat that melts ice. First experiment: $7\times 21 - 8$ with each printed number moved by ½ (124.75 to 153.75), the printed 139. Second experiment: the balance with five printed quantities moved by ½ (140.11 to 147.20), the printed 143. Third: the first experiment under Newton's rule with the surface of the ice held between 40 and 32, 93.9 to 210.3 (point: a surface that rises evenly, 152.1; dotted line: the surface held at 32, 206.9). Orange line: 143.44, the modern value [assumption: 333.55 kJ/kg]. Drawn by this book.

### img-black-steam-page
- section: 3.8
- after: **The three trials.**
- lead: Fig. 3.{n} shows the page of the *Lectures* with the first trial on steam.
- files: img/black-1803-p158.jpg
- alts: Printed page 158 of Black's Lectures, with the first trial of the heat of steam
- caption: **Fig. 3.{n}.** P. 158 of Black's *Lectures on the Elements of Chemistry*, Edinburgh, 1803: the trial of 4 October 1762 in which the water received 162 degrees of heat ([Internet Archive](https://archive.org/details/b22014366_0003), Public Domain Mark).

### img-cavendish-ms-steam
- section: 3.8
- after: **Cavendish's steam.**
- lead: Fig. 3.{n} shows the page of Cavendish's notes on steam, as printed in 1921.
- files: img/cavendish-ms-1921-p346.jpg
- alts: Printed page 346 of The Scientific Papers of Henry Cavendish with notes on steam
- caption: **Fig. 3.{n}.** P. 346 of *The Scientific Papers of the Honourable Henry Cavendish*, Cambridge University Press, 1921: his manuscript notes on steam. This is the print of 1921, not the manuscript ([Internet Archive](https://archive.org/details/scientificpaper00cavegoog), no rights field; public domain by age).

### fig-steam-sources
- section: 3.8
- after: **Cavendish and Black.**
- lead: Fig. 3.{n} draws the values of the heat of steam in the record against the modern value.
- files: fig/fig-steam-sources.svg
- alts: Dot plot of ten values of the heat of steam from 726 to 982 with three method (d) bars for Black's trials and a line at the modern 970.4
- caption: **Fig. 3.{n}.** The heat that turns water at 212 into steam, in Fahrenheit degrees of one unit mass of water, as the record gives it: Black's three trials (810, 833.1 and 738.7, the mean of the two vessels of the third), the bars being the bounds of method (d) (702.0 to 948.9; 708.75 to 999.0; 660.0 to 803.0); Black's distillation of 9 October 1764 (739.3 and 774.3); Watt's trials as Black reports them (825); the *Enquiry* (790); Robison's "not less than" 850; Cavendish's notes (960 and 982). The line is 970.4 [assumption: 2256.4 kJ/kg]; the figures in brackets in the plot are the ratios to it (§3.8). Drawn by this book.

### img-cavendish-1783-p303
- section: 3.9
- after: Henry Cavendish, in London, left a manuscript on heat
- lead: Fig. 3.{n} shows the first page of Cavendish's paper of 1783.
- files: img/cavendish-1783-pt73-p303.jpg
- alts: Printed page 303 of the Philosophical Transactions headed Observations on Mr. Hutchins's Experiments
- caption: **Fig. 3.{n}.** P. 303 of the *Philosophical Transactions*, vol. 73 (1783): Cavendish, "Observations on Mr. Hutchins's Experiments for Determining the Degree of Cold at which Quicksilver Freezes" ([Internet Archive](https://archive.org/details/jstor-106496), no rights field; public domain by age; the scan carries a notice that the JSTOR "Early Journal Content" may be used for non-commercial purposes).

### img-enquiry
- section: 3.9
- after: **(3.200) The Enquiry's ice.**
- lead: Fig. 3.{n} shows the title page of the *Enquiry* and two pages of it.
- files: img/enquiry-1770-title.jpg ;; img/enquiry-1770-p42.jpg ;; img/enquiry-1770-p49.jpg
- alts: Title page of An Enquiry into the General Effects of Heat, London 1770 ;; Printed page 42 of the Enquiry ;; Printed page 49 of the Enquiry
- caption: **Fig. 3.{n}.** *An Enquiry into the General Effects of Heat, with Observations on the Theories of Mixture*, London, 1770: the title page, p. 42 (the passage "upwards of 140") and p. 49. The scans are from microfilm, with dark edges ([Internet Archive](https://archive.org/details/bim_eighteenth-century_an-enquiry-into-the-gene_1770), no rights field; public domain by age).

### img-wilcke
- section: 3.9
- after: Wilcke's thermometer has the ice point at 0
- lead: Fig. 3.{n} shows Wilcke in a lithograph of 1847, and two pages of the German edition of his paper.
- files: img/wilcke-lithograph-1847.jpg ;; img/wilcke-1776-p93.jpg ;; img/wilcke-1776-p96-table.jpg
- alts: Johan Carl Wilcke in a small lithograph ;; Printed page 93 of the German edition of the Swedish Academy papers ;; Printed page 96 with Wilcke's table of the mixing of snow and water at 1 to 1
- caption: **Fig. 3.{n}.** Left: Johan Carl Wilcke in a lithograph of 1847, 71 years after the paper; a later likeness, and a small file (200 x 219) ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Johan_Carl_Wilcke.jpg), public domain). Centre and right: pp. 93 and 96 of the German edition of the papers of the Royal Swedish Academy, 1776; p. 96 holds the table of 1 : 1 ([Internet Archive](https://archive.org/details/dlibra.bibliotekaelblaska.pl.010547-34_300.211284067), no rights field; public domain by age; [Internet Archive](https://archive.org/details/dlibra.bibliotekaelblaska.pl.010547-34_300.211284067), no rights field; public domain by age).

### fig-wilcke-rule
- section: 3.9
- after: **(3.204) The printed means.**
- lead: Fig. 3.{n} draws the fall of the water degree in each of Wilcke's 57 rows against his rule.
- files: fig/fig-wilcke-rule.svg
- alts: Left: dots for the 57 rows at k from 1 to 6, the curve 72 over k plus 1, and the printed means; right: bars of found minus rule for the seven rows of the table 1 to 1
- caption: **Fig. 3.{n}.** Wilcke 1772. Left: the fall $D$ of the degree of the water in each of the 57 rows of the six tables ($k$ parts of snow to 1 part of water at 72), the curve $72/(k+1)$ of (3.215), and the printed mean of each table (diamonds); one row, 13 1/14 at 6 : 1, is 2.79 from the curve. Right: for the seven rows of the table 1 : 1 with a positive rule value, the degree found minus the rule value $(A-72)/2$: ½, −1, ¾, 0, 0, −½, −½. Drawn by this book from the printed tables.

### img-cavendish-ms-snow
- section: 3.9
- after: **(3.213) Cavendish's snow.**
- lead: Fig. 3.{n} shows the page of Cavendish's notes with the heat of ice.
- files: img/cavendish-ms-1921-p348.jpg
- alts: Printed page 348 of The Scientific Papers of Henry Cavendish with notes on the heat of ice
- caption: **Fig. 3.{n}.** P. 348 of *The Scientific Papers of the Honourable Henry Cavendish*, 1921: his manuscript note on the heat of ice, "about 170". This is the print of 1921, not the manuscript ([Internet Archive](https://archive.org/details/scientificpaper00cavegoog), no rights field; public domain by age).

### fig-ice-sources
- section: 3.9
- after: **(3.218) The values of the heat that melts ice, in one table.**
- lead: Fig. 3.{n} draws the ten values of the heat that melts ice that the record prints, against the modern value.
- files: fig/fig-ice-sources.svg
- alts: Dot plot of ten values from 129.6 to 170 with a line at the modern 143.44 and a band of 5 percent
- caption: **Fig. 3.{n}.** The ten values of the heat that melts ice that the documents of §3.7 to §3.10 print, in Fahrenheit degrees of one unit mass of water: Cavendish 1783 (130, citing "Mr. WILKE"), Robison's preface (140 and 145), Black's *Lectures* (139.5, 143 and 144), the *Enquiry* (140), Cavendish's manuscript (170), Cavendish 1783 p. 312 (150) and Wilcke 1776, in Kästner's conversion (129.6). The line is 143.44 [assumption: 333.55 kJ/kg], the band 5 per cent either side; the figures in brackets are the ratios to the modern value. Drawn by this book.

### img-cavendish-1783-p312
- section: 3.9
- after: The footnote that the paper of 1783 attaches
- lead: Fig. 3.{n} shows the page of Cavendish's paper with the footnote on Black and Wilke.
- files: img/cavendish-1783-pt73-p312.jpg
- alts: Printed page 312 of the Philosophical Transactions with the footnote on the heat of ice
- caption: **Fig. 3.{n}.** P. 312 of the *Philosophical Transactions*, vol. 73 (1783): the passage on the heat of ice with its footnote (pp. 312 to 313) ([Internet Archive](https://archive.org/details/jstor-106496), no rights field; public domain by age; the scan carries a notice that the JSTOR "Early Journal Content" may be used for non-commercial purposes).

### img-black-watt-letters
- section: 3.10
- after: **Watt's letter, read in full on pp. 117 to 118.**
- lead: Fig. 3.{n} shows two pages of the letters of March 1780 as Muirhead printed them in 1854.
- files: img/black-watt-1780-p118.jpg ;; img/black-watt-1780-p119.jpg
- alts: Printed page 118 of Muirhead's book with the end of Watt's letter ;; Printed page 119 of Muirhead's book with the start of Black's answer
- caption: **Fig. 3.{n}.** Pp. 118 and 119 of J. P. Muirhead, *The Origin and Progress of the Mechanical Inventions of James Watt*, London, Murray, 1854, which prints the letters of March 1780 (§3.10). The leaves are a reprint of 1854, not the letters ([Internet Archive](https://archive.org/details/india.history.resource.111621), no rights field; public domain by age; [Internet Archive](https://archive.org/details/india.history.resource.111621), no rights field; public domain by age).

### img-irvine-pages
- section: 3.10
- after: **(3.230) Irvine's zero.**
- lead: Fig. 3.{n} shows two pages of Irvine's *Essays* of 1805.
- files: img/irvine-1805-p47.jpg ;; img/irvine-1805-p107.jpg
- alts: Printed page 47 of Irvine's Essays, Chiefly on Chemical Subjects ;; Printed page 107 with the numbers 1400 and 1260 degrees
- caption: **Fig. 3.{n}.** Pp. 47 and 107 of William Irvine the younger, *Essays, Chiefly on Chemical Subjects*, London, Mawman, 1805. P. 107 holds the passage with 1400 degrees and 1260 degrees of §3.10. Both are Google Books scans ([Internet Archive](https://archive.org/details/essayschieflyon00irvigoog), no rights field; public domain by age; [Internet Archive](https://archive.org/details/essayschieflyon00irvigoog), no rights field; public domain by age).

### fig-irvine-zero
- section: 3.10
- after: **(3.246) Sensitivity of $Z$ to the ratio.**
- lead: Fig. 3.{n} draws Irvine's zero as a function of the ratio of the capacity of ice to that of water.
- files: fig/fig-irvine-zero.svg
- alts: Curve of the zero Z against the ratio r from 0.4 to 0.93 with four points at 1400, 1260, 1120 and 980, a band for r between 0.89 and 0.91, and a line at the modern zero 491.67
- caption: **Fig. 3.{n}.** Irvine's zero $Z = L/(1 - r)$ with $L = 140$ (the heat that melts ice) and $r$ the capacity of ice divided by the capacity of water, (3.230). At $r = 9/10$, $8/9$, $7/8$ and $6/7$ the zero is 1400, 1260, 1120 and 980 degrees below 32. The band is $r$ from 0.89 to 0.91, which gives $Z$ from 1272.7 to 1555.6; the horizontal line is the modern zero, 491.67 [assumption: 273.15 K times 9/5]. With the modern ratio, $r = 0.4994$ [assumption: 2.09 and 4.1855 kJ/(kg K)], the formula gives 279.63 (§3.10). Drawn by this book.

### img-robison
- section: 3.10
- after: **The dedication.**
- lead: Fig. 3.{n} shows a portrait of Robison, who edited the *Lectures*.
- files: img/robison-raeburn-c1798.png
- alts: John Robison, half length, in a dark coat, a portrait after Raeburn
- caption: **Fig. 3.{n}.** John Robison, after Henry Raeburn, about 1798. The Commons credit is a reproduction dealer (1st-art-gallery.com); the holder of the oil is not named. Small file (457 x 600) ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:John_Robison.png), public domain).
