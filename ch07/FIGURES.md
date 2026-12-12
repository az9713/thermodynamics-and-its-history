# Figure plan of chapter 7

Drawn figures (5) are made by `code/ch07/figures.py` (files in `ch07/fig/`). Photographs and scans are the files of `ch07/img/`, each used once (7 files). 12 figures in all.
`code/ch07/add_figures.py` reads this file and inserts each figure into `chapter07.md`, after the paragraph that starts with the `after` text.
The `section` field is checked against the nearest heading `## 7.k` above the anchor (`head` = before `## 7.1`). `{n}` becomes the number by order of appearance.
Each caption keeps the caveat of its entry in `ch07/img/MANIFEST.md`. A fact from the chapter, not from the picture, names its section.
Licence statements come from the manifest. Image links in the captions are the Source lines of the manifest, with `(` and `)` written as `%28` and `%29`.
Where the chapter has no text on the subject of an image (Wilcke's lithograph, the Laplace portraits), the caption says so; the image is placed beside the person or the place that the nearest paragraph names, and the caption does not claim more than the manifest.
Every drawn number is asserted against the chapter text by `code/ch07/figures.py` (123 assertions): each printed value stands in `chapter07.md`, and each value that this book computes (the mass averages, the ranges of one fortieth, the grains, the day counts) is recomputed there and compared with the printed one.
Two files of the first image pass (the title pages of the Traité and the Méthode) were replaced in W4: the first copies showed the back of the leaf (see the manifest).

### fig-timeline
- section: head
- after: The chapter does not say that Lavoisier or Laplace
- lead: Fig. 7.{n} shows the dated events of the chapter in time order.
- files: fig/fig-timeline.svg
- alts: Timeline from 1777 to 1794 with 15 events: Crawford's experiments of summer 1777, the margin date of 5 September 1777, the years 1779, 1780 and 1781 of Crawford, Magellan and Wilcke, Cavendish's paper of 1 May 1783, the memoir of 18 June 1783, Crawford's day 28 June 1783, Black's letter of 28 May 1784, the two readings of April and May 1787, Crawford's second edition of 1788, the report of 4 February 1789, the arrest of 24 November 1793 and the execution of 8 May 1794
- caption: **Fig. 7.{n}.** The events of the chapter, 1777 to 1794. A filled dot is a day that a section prints; a hollow dot is a year or a season (summer 1777; the years 1779, 1780, 1781 and 1788), drawn at the middle of it. Colours group the persons: Lavoisier, Laplace and de Morveau; Crawford, Magellan and Wilcke; Cavendish; Black. Each date is the one that the section named in brackets prints; the day that Crawford prints for the reading, 28 June 1783, differs by 10 days from the margin date of the memoir, 18 June 1783 (§7.7). The intervals between the days drawn: 2112 days from 5 Sept. 1777 to 18 June 1783 (§7.1), 48 days from 1 May to 18 June 1783 (§7.4), 345 days from 18 June 1783 to 28 May 1784 (§7.7), 14 days from 18 April to 2 May 1787 and 644 days from 2 May 1787 to 4 February 1789 (§7.8), and 165 days from 24 Nov. 1793 to 8 May 1794 (§7.9). Fifteen events are drawn from the dates that the chapter prints; the chapter holds more. Drawn by this book from the dates of those sections.

### img-wilcke-lithograph
- section: 7.2
- after: No portrait of Crawford or of Magellan was found.
- lead: Fig. 7.{n} shows a lithograph of Wilcke, whose table of 1781 is the subject of this section; the chapter has no text on the picture.
- files: img/wilcke-lithograph-1847.jpg
- alts: Small lithograph of a man seen in profile to the right, with a wig tied at the back with a ribbon, head and shoulders, drawn in grey
- caption: **Fig. 7.{n}.** Johan Carl Wilcke, a lithograph by an unknown artist ("Litho by unknown artist"), dated 1847 on Commons, about 50 years after his death in 1796; the chapter gives the years 1732 and 1796 as years that rest on later notes (§7.2). The Commons caption names the book "427 Porträtter af namnkunniga svenske Män och Fruntimmer"; the source page was not seen. The file is small (200 by 219 px), and the identification rests on the Commons caption; it is not a likeness from life ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Johan_Carl_Wilcke.jpg), public domain).

### img-laplace-heinsius
- section: 7.4
- after: Laplace was 34 years 2 months 26 days old on 18 June 1783
- lead: Fig. 7.{n} shows a portrait that Wikimedia Commons labels as Laplace, from about the years of the memoir; the chapter has no text on the picture.
- files: img/laplace-heinsius.jpg
- alts: Oil portrait of a man in a green velvet coat with a fur collar, a powdered wig and a pen in his right hand, resting on a closed book, with his left hand raised before a board that shows a geometrical diagram
- caption: **Fig. 7.{n}.** A portrait that Wikimedia Commons labels as Pierre-Simon de Laplace, painted by Johann Ernst Heinsius (1731 to 1794). The Commons date is 1784 and the file title says 1775; the chapter gives his age on 18 June 1783 as 34 years 2 months 26 days. The Commons description says that it was "presumably commissioned by Laplace's patron to celebrate his first book"; its credit is a Pinterest pin, and no document read for the chapter confirms the sitter, so it is a portrait said to be Laplace ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Pierre-Simon_de_Laplace_by_Johann_Ernst_Heinsius_%281775%29.jpg), public domain).

### img-ice-machine-1780
- section: 7.4
- after: **(7.102) The machine.**
- lead: Fig. 7.{n} shows the machine of ice that the paragraph above describes, as engraved in the memoir.
- files: img/ice-calorimeter-1780-pl2.jpg
- alts: Engraving of a tall metal vessel on three legs, cut open to show nested compartments and a perforated basket, with a funnel and a tap at the foot above a stoneware jar on a block; at the top right a small hook and a pin, and a domed bell standing in a rectangular trough
- caption: **Fig. 7.{n}.** Figures 1, 6 and 7 of plate 2 of the memoir on heat, *Histoire de l'Académie royale des sciences, année 1780* (Paris, 1784); the plate is signed "Fossier del." and "Y. le Gouaz sculp." and its head line reads "Pag. 408 Pl. III". Figure 1 is the machine of ice; the letters x, y and k mark the tube and the tap (§7.4). The chapter has no text on figures 6 and 7. The file is a crop from Wikimedia Commons, taken from a web article, and not a library scan; its Commons caption cites the volume for 1777, p. 599, which does not fit. This book compared it with plate 2 of the volume for 1780 (leaf 518 of the Internet Archive item [`histoiredelacad80hist`](https://archive.org/details/histoiredelacad80hist), a scan that is not shown here for its licence) and finds the same engraving ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Ice_calorimeter.jpg), public domain by age, an engraving of 1784).

### fig-specific-heats
- section: 7.4
- after: **(7.109) The table of specific heats.**
- lead: Fig. 7.{n} draws the 12 rows of the table of specific heats that the paragraph above lists.
- files: fig/fig-specific-heats.svg
- alts: Horizontal bars for the 12 rows of the table, from water at 1 down to mercury at 0,029, with the four mixtures in orange and a diamond on each at the mass average of its two parts
- caption: **Fig. 7.{n}.** The 12 rows of the table of specific heats of the memoir (p. 374), with the values as printed (decimal comma, water = 1). Teal bars are substances and orange bars are mixtures. The diamonds mark the mass average of the two parts of the four mixtures that (7.109) compares; the value of the mixture divided by that average is 0.8803 (water and quicklime, 9 to 16), 0.9732 and 0.9416 (oil of vitriol with water, 4 to 3 and 4 to 5) and 1.0009 (nitrous acid with quicklime, 9 1/3 to 1). The memoir does not claim additivity. The fifth mixture, one portion of nitre with eight of water, has no table value for nitre alone and is not tested. Every value is proportional to the unit of 60 (7.114). The averages are this book's computation. Drawn by this book from (7.109).

### fig-unit
- section: 7.4
- after: **(7.115) The unit set against Cavendish, Black and Wilke.**
- lead: Fig. 7.{n} draws the unit of 60 against its three printed trials, and against the figures of Cavendish, Black and Wilke.
- files: fig/fig-unit.svg
- alts: Left, a row of three dots at 58,716, 60 and 60,856 on a scale of 80 parts with lines at the mean 59.857, the unit 60 and the modern reference 63.75; right, five horizontal bars of the heat of fusion as a fraction of the heat from ice to boiling water, 0.750 for the memoir, 0.833 for Cavendish, 0.778 for Black, 0.722 for Wilke and 0.797 for the modern reference
- caption: **Fig. 7.{n}.** Left: the three printed trials of the unit, 58,716, 60 and 60,856 (decimal comma as printed), their mean 59.857, the unit that the memoir fixes at 60, and the modern reference 63.75 on the scale of 80 parts; the 60 is 0.941 of the reference, 5.9 per cent below it, and all three trials lie below it (7.115). Right: the heat of fusion as a fraction of the heat from ice to boiling water, 0.75 for the memoir (135 on a scale of 180 parts), 0.833 for Cavendish (150), 0.778 for Black (140), 0.722 for Wilke (130) and 0.797 for the modern reference, which is this book's [assumption] (§7.3). The memoir's figure lies between Wilke's and Black's. The book gives the figure and does not explain it. Drawn by this book from (7.103) and (7.115).

### fig-five-values
- section: 7.6
- after: Layer 2: the computation, with $x$ of (7.180)
- lead: Fig. 7.{n} draws the five values of x of the memoir and the ranges that a change of one fortieth gives.
- files: fig/fig-five-values.svg
- alts: Dots on an axis from 0 to 3600 for the printed values 1537.8, 3241.9, 1169.1 and 600 with a band of 1238 to 2029 behind the first and of 490 to 774 behind the last, a dashed vertical line at 600, and a note for the fourth case that the memoir calls physically impossible
- caption: **Fig. 7.{n}.** The five values of x, the heat of a livre of water at zero (7.181): 1537.8 (lime and water, 9 to 16), 3241.9 (oil of vitriol and water, 4 to 3), 1169.1 (the same oil and water, 4 to 5), the fourth case, 1889 / (−0.01783), which the memoir calls "valeur physiquement impossible" and which is not on the axis, and 600 (freezing of water at zero, with 0.9 for ice). The values range from 600 to 3241.9, a ratio of 5.40. The bands are this book's computation (7.182): a change of one fortieth in the specific heats moves the lime value over 1238 to 2029 and Kirwan's case over 490 to 774, and the two bands do not meet. In Kirwan's case a change of one fortieth down gives 489.8, below the memoir's "au moins 600" (dashed line). Drawn by this book from (7.181) and (7.182).

### fig-ice-melted
- section: 7.6
- after: In grains these are 6912
- lead: Fig. 7.{n} draws the ice melted by the six events of the table of p. 378.
- files: fig/fig-ice-melted.svg
- alts: Horizontal bars for six events: nitre with charcoal 6912 grains, nitre with sulphur 18 432, phosphorus 57 648, vitriolic ether 42 804, charcoal 56 448 and a guinea pig in ten hours 7573.5, each with its value in livres, onces, gros and grains
- caption: **Fig. 7.{n}.** The ice melted by the six events of the table of p. 378 (7.183), in grains of the poids de marc (1 livre = 9216 grains): 6912, 18 432, 57 648, 42 804, 56 448 and 7573.5, each beside the livres, onces, gros and grains of the print. The first five rows are for one once of the substance, burned or detonated; the sixth is the heat of a guinea pig in ten hours (pink). The grain digits of the rows are finer than the data. The conversion into grains is this book's. Drawn by this book from (7.183).

### img-methode-1787-title
- section: 7.8
- after: §7.7 ended on the pair Black and Wilcke.
- lead: Fig. 7.{n} shows the title page of the book that prints the word "calorique" first, in the sources of this book.
- files: img/methode-nomenclature-1787-title.jpg
- alts: Title page in black type on yellowed paper: Méthode de nomenclature chimique, proposée par MM. de Morveau, Lavoisier, Bertholet and de Fourcroy, with a vignette, Paris, Cuchet, 1787, and a library label and stamp of the Royal College of Physicians of London
- caption: **Fig. 7.{n}.** The title page of the *Méthode de nomenclature chimique, proposée par MM. de Morveau, Lavoisier, Bertholet, & de Fourcroy* (Paris: Cuchet, 1787), "M. DCC. LXXXVII", from the copy of the Royal College of Physicians of London at the Internet Archive (item [`b2803806x`](https://archive.org/details/b2803806x), page image 8, Public Domain Mark 1.0, public domain by age). The page carries the library label and the stamp of that college. The word "calorique" is at p. 31 of this book (§7.8); the memoir of Lavoisier that opens it is the one "read on 18 April 1787".

### img-traite-1789-title
- section: 7.8
- after: The Traité names the four and gives its own account.
- lead: Fig. 7.{n} shows the title page of the Traité that the paragraphs of this section quote.
- files: img/traite-1789-tome1-title.jpg
- alts: Title page in black type: Traité élémentaire de chimie, présenté dans un ordre nouveau et d'après les découvertes modernes, par M. Lavoisier, with a note on the added nomenclature, Tome premier, A Paris, Chez Cuchet, M. DCC. LXXXIX
- caption: **Fig. 7.{n}.** The title page of tome 1 of the *Traité élémentaire de chimie, présenté dans un ordre nouveau et d'après les découvertes modernes, par M. Lavoisier* (Paris: Cuchet, 1789), "M. DCC. LXXXIX", from the copy of the Wellcome Library at the Internet Archive (item [`b28777050_0001`](https://archive.org/details/b28777050_0001), page image 8, Public Domain Mark 1.0, public domain by age). This title reads "Nouvelle édition, à laquelle on a joint la Nomenclature Ancienne & Moderne", so it is the issue with the nomenclature joined; the year is 1789. The Traité defines "calorique" at tome 1 p. 5 and names the apparatus "calorimètre" at tome 2 p. 68 (§7.8).

### img-traite-planche-vi
- section: 7.8
- after: Planche VI of the plates is signed at the lower right
- lead: Fig. 7.{n} shows Planche VI of the Traité, the plate that the paragraph above reads.
- files: img/traite-1789-planche-vi-calorimetre.jpg
- alts: Engraved plate headed Planche VI with ten figures: on the right the calorimeter in perspective on three legs above a jar, on the left its section with a basket below, in the middle a plan of the rings and smaller parts, and a scale of pieds at the foot, signed Paulze Lavoisier, Sculp.
- caption: **Fig. 7.{n}.** Planche VI of the *Traité élémentaire de chimie* (1789), in the volume of plates: the calorimeter. The text reads "la figure première de la planche VI représente le calorimètre vu en perspective" (tome 2 p. 68); Fig. 1re is that view, Fig. 3 the section, Fig. 2 the plan, and Figs. 4 to 10 the parts, with a scale of "Pieds". The plate is signed at the lower right "Paulze Lavoisier, Sculp." (§7.8); the date of the engraving is not printed. From the copy of the Wellcome Library at the Internet Archive (item [`b28777050_0003`](https://archive.org/details/b28777050_0003), page image 286, which the notes of the chapter count as leaf 287; Public Domain Mark 1.0, public domain by age). One fold line runs down the page.

### img-laplace-guerin
- section: 7.9
- after: **(7.292) The judgement.**
- lead: Fig. 7.{n} shows a painting of Laplace made after his death, beside the Éloge of Fourier that the paragraph above reads.
- files: img/laplace-guerin-1838.jpg
- alts: Painting of an older man with white hair, standing, in a dark green velvet coat embroidered in gold with an orange cloak, a white sash and a sword, his hat with white feathers at the left, a marble bust of a woman behind him and a globe and books at the right
- caption: **Fig. 7.{n}.** Pierre-Simon Laplace in the robes of chancellor of the Senate, a painting by Jean-Baptiste Paulin Guérin (1783 to 1855). The Commons date is 1838, 11 years after Laplace died in 1827 (the chapter keeps the day open, 5 March or 5 May, §7.9), so this is a portrait made after his death, of an older man, and not a likeness of the years of the chapter. The Commons credit is a museum photograph agency, and the place of the painting is not stated there; the chapter has no text on the picture ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Pierre-Simon,_marquis_de_Laplace_%281745-1827%29_-_Gu%C3%A9rin.jpg), public domain; the painter died in 1855).
