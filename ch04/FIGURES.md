# Figure plan of chapter 4

14 figures: 9 drawn by `code/ch04/figures.py` (files in `ch04/fig/`) and 5 groups of photographs and scans (the 15 files of `ch04/img/`, each used once).
`code/ch04/add_figures.py` reads this file and inserts each figure into `chapter04.md`, after the paragraph that starts with the `after` text.
The `section` field is checked against the nearest heading `## 4.k` above the anchor (`head` = before `## 4.1`). `{n}` becomes the number by order of appearance.
Each caption keeps the caveat of its entry in `ch04/img/MANIFEST.md`. A fact from the chapter, not from the picture, names its section.
Licence statements come from the manifest. Image links in the captions are the Source lines of the manifest, with `(` and `)` written as `%28` and `%29`.
The Muirhead 1858 frontispiece (Finden after Chantrey) was added in this stage from the Bavarian State Library copy (`10067833bsb`, leaf 7); the leaf of `india.history.resource.91575` named in an earlier report is the first text page, and that scan lacks the portrait leaf.

### fig-timeline
- section: head
- after: The chapter follows one object in its documents
- lead: Fig. 4.{n} shows the dated events of the chapter in time order.
- files: fig/fig-timeline.svg
- alts: Timeline from 1736 to 1822 with 26 dated events of Watt, Roebuck, Smeaton, Hornblower, Black, Boulton and Southern, from the birth of Watt to the volume of 1822
- caption: **Fig. 4.{n}.** The events of the chapter, 1736 to 1822. A dot is an event with a day; the bar is the volume of 1822, which the chapter dates by its year. Colours group the persons and documents: Watt's own letters and notes, the patents and the Act, Smeaton and Boulton, Hornblower and Southern, Black. Each date is the one that the section named in brackets prints; dates after 14 September 1752 are New Style (units table). Drawn by this book from the dates of those sections.

### img-watt-portraits
- section: head
- after: - Core: James Watt
- lead: Fig. 4.{n} shows five likenesses of James Watt.
- files: img/watt-muirhead-1858-frontispiece.jpg ;; img/watt-von-breda-1792.jpg ;; img/watt-beechey-bmt-1810.jpg ;; img/watt-beechey-heriot-watt.jpg ;; img/watt-after-beechey-commons.jpg
- alts: Profile of James Watt, a pencil-like engraving of a bust, with the signature James Watt below ;; James Watt seated at a table with a plan, his hand at his face, painted by von Breda ;; James Watt, half length, in a dark coat and white neckcloth, painted by Beechey, Birmingham Museums Trust ;; James Watt, half length, painted by Beechey, Heriot-Watt University ;; James Watt, half length, in a dark coat, a copy after Beechey
- caption: **Fig. 4.{n}.** James Watt (1736 to 1819). From left: the frontispiece of Muirhead's *Life of James Watt*, 1858, "drawn and engraved by Edward Finden, from the bust by Sir Francis Chantrey", with Watt's signature. The attribution is that of the book's list of illustrations (p. xv); the plate carries no caption on the scan. It is a print after a bust, not a likeness from life ([Internet Archive](https://archive.org/details/10067833bsb), leaf 7, copy of the Bavarian State Library; no rights field; public domain by age). Carl Frederik von Breda, 1792; the file here is the 1200 px class thumbnail ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Watt_James_von_Breda.jpg), public domain). William Beechey, between 1790 and 1810, Birmingham Museums Trust 1910P6; the identification rests on the museum record ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:William_Beechey_%281753-1839%29_-_James_Watt_%281736%E2%80%931819%29_-_1910P6_-_Birmingham_Museums_Trust.jpg), public domain). William Beechey, Heriot-Watt University WA.214; the date is not stated and the identification rests on the accession record ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:William_Beechey_%281753-1839%29_-_James_Watt_%281736%E2%80%931819%29_-_WA.214_-_Heriot-Watt_University.jpg), public domain). A copy after Beechey; the holder was not checked, and it must be checked before print ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:James_Watt_%281736%E2%80%931819%29.jpg), public domain). A portrait by Beechey at Royal Museums Greenwich (BHC3084) is recorded by its holder as not Watt, and is not used.

### fig-stroke
- section: 4.1
- after: **Earlier statements of the same quantity.**
- lead: Fig. 4.{n} draws the steam of one stroke on Roebuck's engine against one cylinder-full.
- files: fig/fig-stroke.svg
- alts: One horizontal bar of length 4.332 cylinder volumes, split into one cylinder-full (0.231 of the stroke) and the steam beyond it (0.769 of the stroke)
- caption: **Fig. 4.{n}.** The steam of one stroke on Roebuck's engine (2 Oct. 1765): 125.8 cubic feet of steam against a cylinder of 29.0423 cubic feet (32 inches in diameter, a stroke of 5 1/5 feet), that is 4.332 cylinder volumes, (4.2). The first cylinder-full is 0.231 of the steam of the stroke and the steam beyond it is 0.769, (4.8); the 3.332 cylinder volumes beyond the first is the book's subtraction. A ratio of volumes; no heat account is printed (§4.1). Drawn by this book from the printed numbers.

### fig-pressure-tables
- section: 4.2
- after: **Southern's four points.**
- lead: Fig. 4.{n} sets Robison's table and Watt's Tables I and IV against the modern pressure of saturated steam.
- files: fig/fig-pressure-tables.svg
- alts: Three panels of the printed elasticity of steam divided by the NIST pressure against the heat: Robison's 25 rows from 0.403 to 1.112, Watt's Table IV 36 rows from 0.919 to 0.982, Watt's Table I 9 rows from 0.344 to 0.990 and from 0.802 to 1.003 with 0.2 inch added
- caption: **Fig. 4.{n}.** The elasticity of steam in inches of mercury as the tables print it, divided by the NIST pressure of saturated steam at the printed heat [assumption: NIST; 1 psi = 2.036 inHg]. Left: Robison's table, p. 29, 25 rows, 0.403 at 40 °F to 1.112 at 260 °F; 18 of the 25 rows are below NIST, (4.30a). Centre: Watt's Table IV, p. 34, 36 rows, 0.919 to 0.982; every row is below NIST, (4.31). Right: Watt's Table I, p. 32, nine rows, 0.344 to 0.990 as printed and 0.802 to 1.003 with the 0.2 inch of pp. 33 to 34 added to each row, (4.33). The dashed line is equality with NIST. Drawn by this book (§4.2).

### img-boulton
- section: 4.4
- after: **The term, the ages.**
- lead: Fig. 4.{n} shows three portraits of Matthew Boulton.
- files: img/boulton-beechey-bmt.jpg ;; img/boulton-abbott-bmt-1802.jpg ;; img/boulton-von-breda.jpg
- alts: Matthew Boulton seated in a dark coat, painted by Beechey, Birmingham Museums Trust ;; Matthew Boulton, half length, in a dark coat with a yellow waistcoat, painted by Abbott ;; Matthew Boulton seated at a table with a landscape behind, painted by von Breda
- caption: **Fig. 4.{n}.** Matthew Boulton (1728 to 1809). From left: William Beechey, Birmingham Museums Trust 2003.0007.44; the date is not stated and the identification rests on the museum record ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:William_Beechey_%281753-1839%29_-_Matthew_Boulton_%281728%E2%80%931809%29_-_2003.0007.44_-_Birmingham_Museums_Trust.jpg), public domain). Lemuel Francis Abbott, between 1801 and 1803, Birmingham Museums Trust 1908P20; the sitter was then about 73; small file ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Lemuel_Francis_Abbott_%281760-1803%29_-_Matthew_Boulton_%281728%E2%80%931809%29_-_1908P20_-_Birmingham_Museums_Trust.jpg), public domain). Carl Frederik von Breda; the Commons title reads "1772 or 1792 ?", and the record is uncertain, so no single date is given ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Matthew_Boulton_-_Carl_Frederik_von_Breda.jpg), public domain).

### fig-duty
- section: 4.4
- after: The values are 7.0587 hp
- lead: Fig. 4.{n} draws the duties of the section, each with its source.
- files: fig/fig-duty.svg
- alts: Dot plot of six duties in millions of pound-feet per bushel: Long Benton 10.48, Smeaton at Birmingham 18.06, Hull 18.48, Hawkesbury 19.03, the 40-horse engine 19.8, Watt's proposal 23.44, with a band from 24 to 32
- caption: **Fig. 4.{n}.** The duty $D_u$ of §4.4, in millions of pounds of water raised one foot high by one bushel of coal of 84 lb [definition by this book, (4.104) to (4.106)]: Watt's proposal of 1778 as Farey prints it, 23.44; Smeaton's Birmingham canal engine of 1778, 18.06; Smeaton at Hull in 1779, 18.48; Hawkesbury in 1778, 19.03; Long Benton, a Newcomen engine of 40 hp, 10.48; and the 40-horse engine of p. 145 of the volume of 1822, 19.8, which is the arithmetic of this book on "about 4 bushels" an hour at 33,000 pound-feet a minute for each horse. The band is Watt's own range, "from 24 to 32 millions of pounds of water one foot high", with no year and no mine named. The engines differ in date, in coal and in the way the work was found; the figure is not a measure of Watt's condenser. Drawn by this book; $\rho_w$ = 62.5 lb per cubic foot and the 84 lb bushel are [assumption] values.

### img-smeaton
- section: 4.4
- after: The anecdote of Smeaton at Soho reached print
- lead: Fig. 4.{n} shows two images of the portrait of John Smeaton.
- files: img/smeaton-mather-brown-rs9720.jpg ;; img/smeaton-commons.jpg
- alts: John Smeaton, half length, in a grey coat, seated, with a lighthouse in the background, by Mather Brown ;; John Smeaton in a grey coat with a lighthouse in the background, from a second Commons file
- caption: **Fig. 4.{n}.** John Smeaton (1724 to 1792). Left: Mather Brown, Royal Society RS.9720; the holder dates it 1788, and the earlier task file said 1791 ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Mather_Brown_%281761-1831%29_-_John_Smeaton_%281724%E2%80%931792%29_-_RS.9720_-_Royal_Society.jpg), public domain). Right: a second Commons file with no artist and no date shown; by eye it is the same composition as the left image, and the book has not checked that ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:John_Smeaton.jpg), public domain). Use it only with that doubt.

### fig-cutoff
- section: 4.5
- after: **The three values.**
- lead: Fig. 4.{n} draws the mean pressure and the work per unit of steam as functions of the cut-off.
- files: fig/fig-cutoff.svg
- alts: Left: the mean pressure f of c rising from 0 to 1 with points 0.5966 at c one fourth, 0.6995 at one third and 0.8466 at one half, and a line at Watt's 0.5786; right: the work per unit of steam g of c falling from above 4 to 1 with points 2.386, 2.099 and 1.693
- caption: **Fig. 4.{n}.** The model of §4.5, which takes $pV$ constant for the steam [assumption; Boyle's law is not proved for steam]. Left: the mean pressure over the stroke, $f(c) = c(1+\ln(1/c))$, in units of the pressure of admission, with $f = 0.5966, 0.6995, 0.8466$ at $c = 1/4, 1/3, 1/2$; the dotted line is one half, and the dashed line is the 0.5786 that Watt's sum of twenty ordinates gives, (4.126). Right: the work per unit of steam, $g(c) = f(c)/c = 1 + \ln(1/c)$, with $g = 2.386, 2.099, 1.693$ at the same cut-offs and $g = 1$ at $c = 1$ (§4.5, (4.120) to (4.135)). Drawn by this book; the model is the book's reading of the patent, with the back pressure taken as zero.

### fig-heat-rows
- section: 4.6
- after: **The comparison with the modern value.**
- lead: Fig. 4.{n} draws the eleven values of 1781 and the comparison with the modern latent heat.
- files: fig/fig-heat-rows.svg
- alts: Left: eleven values of the latent heat of steam from 922 to 965.3 by experiment, with lines at the means 945.10 and 949.907 and at NIST 970.7; right: latent heat against the heat of steam from 70 to 295 degrees with the NIST curve, Watt's eleven experiments, the vacuum experiment at 146, and Watt's rule
- caption: **Fig. 4.{n}.** Left: the eleven values of column VIII of the table of p. 7 of Watt's note (experiments of 1781, written about 1814), from 922 to 965.3; the means are 945.10 for the eleven and 949.907 for the nine without experiments 2 and 11 (pink), (4.165); the black line is the NIST latent heat at 212 °F, 970.7, taking one Btu per pound as one degree [assumption]. Right: latent heat $L$ against the heat of the steam $T$: the NIST values at 70, 146, 212, 229, 270 and 295 °F; the eleven experiments at 212 °F; the vacuum experiment of 1783 at 146 °F, 1006.79, against NIST 1010.77; Watt's "about 1000" at 70 °F; and Watt's rule $L + T = 1157.10$, (4.176). Drawn by this book (§4.6).

### fig-horse
- section: 4.7
- after: **The values.**
- lead: Fig. 4.{n} draws the ratings of the horse and the horse powers of the three engines.
- files: fig/fig-horse.svg
- alts: Left: four bars of the horse's rating, 31,250, 33,000 and 33,125 pound-feet a minute for three lengths of the mile and 26,400 for the letter of 1784; right: for three engines, the printed horse power 40, 20 and 10 against the computed 20.25, 10.10, 5.10 and 40.50, 20.20, 10.20
- caption: **Fig. 4.{n}.** Left: the rating $\dot W = F\,s\,m/60$ of the note of p. 145 (150 lb at 2 1/2 miles an hour) for a mile of 5000, 5280 and 5300 feet: 31,250, 33,000 and 33,125 pound-feet a minute, (4.201); and the 26,400 of the letter of 27 August 1784 (200 lb at 1 1/2 miles an hour), (4.202). Right: the horse power of the three engines of the same page, computed from the printed cylinders, strokes and strokes a minute at 7 lb on the square inch: with single strokes 20.25, 10.10 and 5.10, with double strokes 40.50, 20.20 and 10.20, against the printed 40, 20 and 10, (4.204). The double-stroke reading is the book's (§4.7). Drawn by this book.

### fig-volume
- section: 4.8
- after: **The claim of 1800 and the three measurements.**
- lead: Fig. 4.{n} sets the printed ratios of the volume of steam to that of water against the modern value.
- files: fig/fig-volume.svg
- alts: Left: on a log scale, six values of the ratio of the volume of steam to the volume of water from 1701.4 to 14,000 against a band from 1601.6 to 1673.1; right: Southern's three ratios against NIST on two conventions
- caption: **Fig. 4.{n}.** Left: the ratio $R$ of the volume of steam to the volume of the water, on a log scale, as the record prints it: Desaguliers 1744, 14,000; Beighton, as printed, 13,338, and on his own data 2669.4 (4.232); Watt 1789, 1800; Watt's flask, 1801.5 for 17 1/2 oz of water and 4 1/4 grains of steam, and 1701.4 to 1859 for the same fraction after 17 and after 4 oz, (4.237), (4.238). The band is NIST at 212 °F, 1601.6 with the water at the heat of the steam and 1673.1 with the same mass of cold water at 62.5 lb per cubic foot [assumption], (4.244). Right: Southern's printed $R$, 1208, 588 and 404 at 229, 270 and 295 °F, divided by NIST: 1.032, 1.004 and 1.012 on the first convention and 0.981, 0.935 and 0.931 like for like, (4.242), (4.245). Drawn by this book (§4.8).

### fig-two-rules
- section: 4.10
- after: **The modern comparison.**
- lead: Fig. 4.{n} draws Southern's values against Watt's rule, Southern's constant and the modern values.
- files: fig/fig-two-rules.svg
- alts: Latent heat against the heat of steam from 212 to 295 degrees: a falling dashed line for Watt's rule, a horizontal line at 945.3, the NIST curve, the three points of Southern's first set, the three of his second set and Watt's eleven experiments
- caption: **Fig. 4.{n}.** The latent heat $L$ against the heat of the steam $T$, in degrees. Southern's first set (crosses): 928, 974 and 961 at 229, 270 and 295 °F; his second set, corrected for the loss of heat (circles): 942, 942 and 950. Watt's rule $L = 1157.10 - T$ (dashed): 928.1, 887.1 and 862.1 at those heats, (4.299). Southern's constant, taken here as 945.3, Watt's printed mean of the eleven experiments (dash-dot). NIST (grey, from 212 °F): 959.9, 932.4 and 914.5 at 229, 270 and 295 °F [assumption: one Btu per pound is one degree]. Violet square: Watt's eleven experiments at 212 °F, 945.10. Southern's values rise by 8 degrees over the range where the modern values fall by 45.35 (§4.10). Drawn by this book.

### img-heathfield
- section: 4.11
- after: James Watt died on 19 August 1819 at Heathfield
- lead: Fig. 4.{n} shows three views of Heathfield and a print of Watt's workshop there.
- files: img/heathfield-hall-everitt-1853.jpg ;; img/heathfield-skelton-1865.jpg ;; img/heathfield-house-braddon.jpg ;; img/watt-workshop-heathfield-psm-1877.jpg
- alts: Pencil and wash drawing of a two-storey house with a veranda, Heathfield Hall, Handsworth ;; Engraving of a low house under a large tree, with the caption Watt's House, Heathfield ;; Watercolour of a large house with towers and a garden, Heathfield House, Handsworth, Birmingham ;; Engraving of a long garret workshop with machines and a window, Watt's workshop at Heathfield
- caption: **Fig. 4.{n}.** Heathfield, Handsworth, the house that Watt bought in 1789 (Muirhead, p. 514). All four are views made after his death in 1819. From left: Heathfield Hall by Allen Edward Everitt, 23 June 1853, 34 years after ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Heathfield_Hall,_Handsworth_by_Allen_Edward_Everitt.jpg), public domain). "Watt's House, Heathfield" by Percival Skelton, 1865 ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:James_Watt_-_Heathfield.jpg), public domain). Heathfield House by Paul Braddon, before 1939; the identification of the house rests on the Commons title ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Heathfield_House,_Handsworth,_Birmingham_-_undated_-_Paul_Braddon.jpg), public domain). Watt's garret workshop, a print of 1877 to 1878 in *Popular Science Monthly*; the artist is not named; the workshop is that of Watt's later life (Muirhead, pp. 473 to 480) and the print does not show the room as he used it in 1815 to 1819 ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:PSM_V12_D153_Watt_workshop_at_home.jpg), public domain).

### img-statue
- section: 4.11
- after: **(4.330) The deaths.**
- lead: Fig. 4.{n} shows an engraving of a statue of Watt.
- files: img/watt-statue-penny-magazine-1832.jpg
- alts: Line engraving of a seated statue of James Watt in a long gown holding a roll, on a plinth
- caption: **Fig. 4.{n}.** The statue of James Watt, an engraving in the *Penny Magazine* of 31 August 1832; the artist is not named. A statue, not a likeness from life ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Penny_Magazine_1832_209_Statue_of_James_Watt.jpg), public domain).
