<!-- CH02-FRAME.md. Step 8, frame of chapter 2. Written 2026-12-11 by the frame agent. -->
<!-- Part 1 is book text (the chapter head, its notation and its notes). Parts 2 to 4 are the frame for the episode writers (internal). -->
<!-- Sources: CH02-PLAN.md; EVIDENCE.md REPORT 7.1 (Papin, Huygens), 7.2 (engines), 7.3 (tests), 7.4 (lives, ties); LEDGER.md lines 1393 to 2827; LIVES.md lines 292 to 596; CHAPTER-LIST.md, chapter 2. -->
<!-- code: code/ch02/units.py (prints PASS; 185 checks). Every number of this file that is not a printed number of a source comes from that script; the section of the script is named in brackets, e.g. [units.py §6]. -->

# Part 1. Chapter head (book text)

## Chapter 2. Fire and the weight of the atmosphere

**Years.** 1690; also 1673, 1681, 1688, 1695, 1698, 1699, 1702, 1705, 1707, 1712, 1717, 1719, 1729, 1734, 1739, 1744, 1751, 1757, 1759.

**Places.** Paris (the royal library, the Académie); London (the Royal Society, Gresham College, York Buildings); Venice; Marburg; Kassel and Münden; Dartmouth, Wolverhampton and Dudley Castle; Griff near Coventry and Washington; Fresnes near Condé.[^20-1]

**Persons.**

- Core: Denis Papin (baptised at Blois, 22 August 1647; a burial of "Denys Papin" at St Bride's, London, 26 August 1713).[^20-2]
- Supporting: Christiaan Huygens (his life dates are not in the record of this chapter; the record covers 1671 to 1694); Thomas Savery (about 1650 – May 1715); Thomas Newcomen (baptised 28 February 1663, Old Style year, that is 1664 in the modern count – August 1729); John Theophilus Desaguliers (13 March 1683 – 29 February 1744); Henry Beighton (1687 – October 1743); Bernard Forest de Bélidor (1697 or 1698 – 8 September 1761); John Smeaton (28 May 1724 Old Style – 28 October 1792); Guillaume Amontons (about 31 August 1663 – 11 October 1705).[^20-3]
- Brief: Gottfried Wilhelm Leibniz; John Calley (died December 1717); Mårten Triewald; Stephen Switzer; Francis Blake; Keane Fitz-Gerald. The record of this chapter gives no other life dates for them.[^20-3]
- Visitor, who comes from chapter 1: Papin, introduced to the Royal Society by Hooke on 22 May 1679 (§1.8).

### The question of the chapter

How can a fire make the atmosphere lift a load? How much fuel does each lift cost?

In 1673 Huygens compared the pressure of air on a piston with the pressure of a column of mercury. He described it as "la pression d'un cylindre de vif argent de mesme g[rosseur] et de 27½ pouces de haut". He added that his powder "y laisse tousjours e[nviron] ⅙ de l'air" (modern edition; letters in brackets supplied by the editors or the reader. Translation by this book: "the pressure of a cylinder of quicksilver of the same thickness and 27½ pouces high"; "always leaves about ⅙ of the air in it").[^20-4] In 1688 Papin calculated that a fifth of the air left gives only "subduplum", half the effect.[^20-5] In 1690 he put water in place of the powder and gave his paper the title "Nova methodus ad vires motrices validissimas levi pretio comparandas" (translation by this book: "A new method to obtain very great moving forces at a low price"); its load was "bis mille libras" on a tube of one foot, "Notum enim est" ("for it is known").[^20-6] Savery wrote in 1702 that the coal of his engine "cannot easily be ascertained".[^20-7] Desaguliers printed in 1744 that Newcomen and Calley were "not being either Philosophers to understand the Reasons, or Mathematicians enough, to calculate the Powers".[^20-8] In 1759 Smeaton defined power as "the weight raised ... multiplied by the height to which it can be raised in a given time".[^20-9]

The chapter follows one object in all these documents: a vessel with the weight of the atmosphere on one side and a gas or vapour made by fire on the other. It settles what load each author printed and how far each printed number lies from his own data. It does not settle the cost. No document of the chapter gives water raised to a stated height per measure of coal in English units: Switzer (1729) gives 1248 hogsheads in 24 hours for "a Bushel at most" of coal, but no height. The one complete ratio in print (Bélidor, 1739) is in French units, for which the sources give no conversion.[^20-10] The chapter ends with the question in the form "how much water raised how high per bushel of coal?", which chapter 4 takes up.

### Results that the chapter takes from outside

- **From chapter 1.** The hypothesis (H) $pV = p_0V_0$ (chapter 1, Notation N1, item 7) and Mariotte's rule (1.115). Papin 1688 needs (H) for "subduplum"; Papin 1707 uses it for the air vessel ("64", "16", "48" pieds); Amontons 1699 cites "la regle de M. Mariotte pour la pression de l'air" (p. 124). The balance of a fluid column at rest, (M+) and (M−), with the lemma (1.33) of §1.3.
- **U1.** Torricelli's tube, as in chapter 1. The authors of this chapter print the height of the air as 27½ pouces (Huygens 1673), 28 pouces (Amontons 1699, Histoire p. 101), 30 inches "when the Barometer stood at 30" (Newcomen's rule in Desaguliers p. 482) and "a Medium in the Barometer" (Beighton, p. 535). [measured finding: use of work][^20-11]
- **U2.** Newton, *Principia*, Book I, Prop. 39, which Blake cites (1751, p. 199). [historical claim: use of work, the *Principia* was not opened][^20-12]
- **U3.** Hales's way to blow air through water, which Fitz-Gerald cites (1757, p. 53). [historical claim: use of work, Hales's account was not opened][^20-12]

### Results that the chapter proves

| No. | Result | Status | Episode |
|---|---|---|---|
| (2.3) | The load of the atmosphere on a piston, $\Lambda = \tfrac\pi4 d^2\,\sigma\,\varpi_w H$ | [exact theorem with its conditions] | 2.1 |
| (2.4) | Huygens's 1800 livres from his own 27½ pouces and 72 livres a cubic pied: 1814.3 livres | [reconstruction by this book] | 2.1 |
| (2.22) | The lever valve of 1681 as a balance of moments: $8\tfrac13$ airs above the outside air, $9\tfrac13$ in all, against Papin's "eight times" | [comparison by this book] | 2.2 |
| (2.45), (2.46) | The work of a piston on air that keeps a fraction $r$ of its quantity; for $r = \tfrac15$ the best stroke is $\tfrac45$ and the work is $\tfrac45 - \tfrac15\ln 5 = 0.4781$ of the work on a void | [exact theorem with its conditions]; [reconstruction by this book] | 2.3 |
| (2.63) | The load grows with the square of the diameter, not the cube ("triplicata", 1690) | [exact theorem with its conditions] | 2.4 |
| (2.69) | The pressure left under the piston is the pressure of the vapour at the wall temperature plus the dissolved air: the load is $\Lambda(1 - (p_v + p_a)/p_0)$ | [exact theorem with its conditions] | 2.4 |
| (2.119) | Amontons's 11/14 is $\pi/4$ at $\pi = 22/7$ | [reconstruction by this book] | 2.6 |
| (2.144) | Papin's mean head of the air vessel: $96\ln 2 - 32 = 34.54$ pieds, against the printed 40 | [exact theorem with its conditions] | 2.7 |
| (2.181) | Newcomen's rule as a function of the diameter; 11.19 lb on a round inch at 22 inches | [reconstruction by this book] | 2.9 |
| (2.184), (2.185) | Beighton's steam ratio: 13,338 printed, 2,669 on his own data | [measured finding]; [comparison by this book] | 2.9 |
| (2.222) | Blake: at equal content, the strokes in a given time grow as the diameter | [derivation inside the model] | 2.10 |
| (2.233) | Smeaton's Table I: 13 of 27 rows differ from their own products by more than 0.5 % | [comparison by this book] | 2.10 |

### Units of the time

The chapter keeps each author's unit. It prints the author's number first and the chapter's working after it. The sources define a unit only where the table says so. Where the chapter converts, the value is the book's own, labelled [assumption], with a modern reference. Conversions are used only to compare numbers of two unit systems; a comparison inside one system needs none.

| Unit | Author, place | What the source prints | Conversion used by the book |
|---|---|---|---|
| pes, libra, digitus, uncia | Papin 1688, 1690 (Latin) | "unius pedis", "bis mille libras", "2½ digitos", "quinque uncias"; not defined | conversion not found in the sources; none used. Papin's own numbers bound the digiti in a pes: 12.91 (1688), at most 14.43 (1690) [units.py §3, §4] |
| granum, semuncia | Papin 1688 | "15 granis"; "semuncia pulveris" | conversion not found in the sources; the book's 240 grana to the semuncia (the apothecaries' half ounce) is an [assumption], used only to test "decuplum" (2.49) |
| pied, pouce, ligne | Huygens, Amontons, Papin 1707, Bélidor | 12 lignes a pouce and 12 pouces a pied: Amontons's sums (p. 125); 1 toise = 6 pieds: Bélidor ("46 toises ou 276 pieds") | 1 pied du roi = 4500/13853 m = 0.32484 m [assumption: loi du 19 frimaire an VIII, 10 December 1799, 1 m = 443.296 lignes] |
| livre | Huygens, Amontons, Papin 1707, Bélidor | "Un pied cube d'eau pese 72 livres" (Huygens, OC XXII, April 1673, modern edition); "70. l. poids d'un pied cube d'eau" (Amontons p. 125) | 1 livre poids de marc = 0.489506 kg [assumption: Lefèvre-Gineau's weighing of the pile of Charlemagne]; then 1 cubic pied of water = 70.02 livres [units.py §0] |
| water and mercury | Amontons 1699 | "le poids de l'eau est à celui du mercure comme 1. à 14." (margin p. 114) | mercury 13 595.1 kg/m³ at 0 °C and water 999.972 kg/m³ at 4 °C [assumption: modern values]; ratio 13.596 |
| lieue | Amontons 1699 | not defined | conversion not found in the sources; none used. The lieue implied by each of Amontons's statements is computed in (2.116); the lieue de Paris of 1674 to 1737 was 2000 toises = 12 000 pieds [assumption: cited only for comparison] |
| sol, denier, livre (money) | Amontons 1699 | "40. s.", "25 s 6 d"; 78 livres for 39 × 40 s | 20 sols a livre and 12 deniers a sol: the book's [assumption]; Amontons's 78 = 39 × 40 / 20 uses it |
| muid, pinte, corde | Bélidor 1739 | muid of coal "environ 14 pieds cubes"; corde "8 pieds de longueur sur 4 de largeur & autant de hauteur"; muid of water and pinte not defined on the pages read | muid of water = 8 cubic pieds = 288 pintes [assumption: Paris liquid muid; Huygens, OC XXII, April 1673, also prints "Un muids contient 8 pieds cubes"] |
| inch, foot, yard | English authors | "round Inch" = a circle of 1 inch diameter (Desaguliers p. 482); "superficial Inch" and "square Inch" (Beighton p. 535) | 1 inch = 0.0254 m [assumption: international inch, 1959]. A round inch is $\pi/4$ of a square inch |
| pound, ounce, dram | English authors | "Averdupoids" (Beighton p. 533, p. 535) | 1 lb = 0.45359237 kg [assumption: 1959]; 16 ounces a pound, 16 drams an ounce |
| long hundred | Desaguliers p. 482 | not defined | 112 lb is the book's reading [reconstruction by this book]: only it gives "between 11 and 12 Pounds" (2.181) |
| ale gallon, wine gallon, pint | Desaguliers pp. 535 to 536 | "Ale Gallon (containing 282 Cubic Inches)"; "Wine Gallon 231"; "the Ale Pint 38,2 Inches, and the Wine Pint 28,87 Inches" | as printed; note that 282/8 = 35.25, not 38,2 (2.185) |
| hogshead | Beighton p. 535; Switzer p. 328; Smeaton p. 166 | "63 Gallons to a Hogshead"; "at 60 Gallons to the Hogshead"; "an hogshead consisting of 63 ale gallons" | as printed; two definitions |
| peck, bushel | Switzer p. 328; Fitz-Gerald 1757 | not defined | Winchester bushel 2150.42 cubic inches [assumption], used only in (2.201) |
| famn, Oxhufwud | Triewald 1734 p. 4 | "51. Yard eller 25½ Famn": 2 yards a famn; Oxhufwud not defined | famn as printed; Oxhufwud: conversion not found |
| the air | all | Papin's "pressures" (1681), "fois la pression de l'air" (1707); Desaguliers's "times stronger than common Air" | 1 atmosphere = 101 325 Pa = 33.90 English feet of water [assumption: the modern standard atmosphere], used only in (2.91) |
| dates | | English dates before 14 September 1752 are Old Style (Julian; 10 days behind the Paris calendar in the 17th century, 11 in the 18th; year from 25 March). Paris, Leipzig and Marburg dates are New Style; Hesse-Kassel and Hanover changed in 1700. English dates from 1752 on (Fitz-Gerald 1757, Smeaton 1759) are New Style | |

### Notation of the chapter

**Rules.**

1. One symbol has one meaning in the chapter. An author's letter (Papin's AA, BB; Blake's MN, AQ; Huygens's AA, B) is shown once in the author's figure or quote, then in the chapter form. The chapter uses no capital letter A to Z of an author's figure as a symbol.
2. Pressure $p$ is stated in **airs**: multiples of the pressure of the outside air at that place and time. Papin's "pressures" (1681), his "fois la pression ordinaire de l'air" (1707), and Desaguliers's "times stronger than common Air" (p. 466) are airs. Where an author gives a height of mercury or of water, the chapter writes $H$ (mercury) or $H_w$ (water), in his unit.
3. Work is weight times height, $W = Q\,z$, in the author's units (livre·pied, lb·ft, lb·in). Work per time is $\dot W = W/t$. Status: [definition], in the form Smeaton gives it in 1759 (2.230). Earlier authors state loads (Huygens, Papin 1690), "effect" (Papin 1688: "effectum"), horses and men (Savery, Amontons), and Amontons's "puissance continuelle de soixante livres faisant une lieuë par heure" (a force times a speed). The chapter writes each in its author's words first, then as $W$ or $\dot W$ where the author's numbers allow it, and says where they do not.
4. Fractions are printed as the author prints them ($4\tfrac{51}{56}$, $9428\tfrac47$, 38,2 with the comma), then reduced in the chapter's working.
5. Temperature has no symbol in Layer 1. No author of the chapter prints a thermometer reading for an engine. Papin 1681 reads heat by the time a drop of water takes to dry ("I wish I had been able to make a Thermometer divided as it should be", p. 4). Amontons 1699 reads the spring of air in boiling water. Layer 2 uses the temperature $T$ of a wall in °C, with modern data, only in (2.69).
6. **The load of the atmosphere.** For a piston of diameter $d$ and area $A = \tfrac\pi4 d^2$, under a barometer height $H$ of mercury,

$$\Lambda = p_0 A = \tfrac\pi4\, d^2\, \sigma\, \varpi_w\, H \qquad (\Lambda)$$

where $\varpi_w$ is the weight of a unit volume of water and $\sigma$ the weight of mercury to the weight of the same volume of water. Status: [exact theorem with its conditions]: the proof is (2.3) of §2.1; conditions: mercury and water at rest and incompressible, a uniform barometer column, the same $g$ for column and piston. The display is not numbered; episodes cite it as $(\Lambda)$ and number their author's form.

7. **The work on a gas left behind.** A piston of stroke $h$ moves into a vessel that holds a fraction $r$ ($0 < r < 1$) of the quantity of air that fills it at $p_0$. The work of the atmosphere over the fraction $s$ of the stroke is $W(s) = \Lambda h\,[\,s + r\ln(1-s)\,]$. Status: [exact theorem with its conditions]; the proof is (2.44), (2.45) of §2.3; conditions: (H) of chapter 1, the gas at the outside temperature during the stroke, no leak, slow motion. Episodes cite the form as (2.45).

**Table of symbols.** Columns: chapter symbol | meaning | unit | author's form, with page. "—" = the author has no symbol for it.

| Symbol | Meaning | Unit | Author's form |
|---|---|---|---|
| $p$, $p_0$ | pressure; pressure of the outside air | airs (rule 2) | Papin 1681 "pressures"; Papin 1707 "pression ordinaire de l'air"; Desaguliers p. 466 "common Air" |
| $H$, $H_w$ | barometer height of mercury; of water | pouce, inch; pied, foot | Huygens "27½ pouces"; Amontons "28. pouces de mercure, ou de 32. pieds d'eau" (Histoire p. 101); Papin 1707 "la hauteur ordinaire qui est de 32. pieds" |
| $\sigma$ | weight of mercury / weight of water, same volume | — | Amontons "comme 1. à 14." (p. 114) |
| $\varpi_w$ | weight of a unit volume of water | livre per cubic pied; lb per cubic inch; oz per cubic inch | Huygens 72; Amontons 70; Smeaton ",579 of the ounce avoirdupoise" (p. 111); Beighton "10 ℔. 3 ʒ." for 282 cubic inches |
| $d$, $A$ | diameter, area of a piston or pump | pouce, inch, digitus | Papin 1690 "diameter"; Huygens "piston ... d'un pied"; Bélidor "30 pouces" |
| $\Lambda$ | load of the atmosphere on the piston, $p_0A$ | livre, lb, libra | Papin 1690 "columnam aeris incumbentem ... aequiponderare ferme bis mille libras"; Huygens 1693 "1800 livres"; Bélidor "2205 livres, pesanteur d'une colonne d'air d'un pied quarré de base"; Desaguliers "the Weight of the Atmosphere 48 hundred" |
| $r$ | fraction of the air left in the vessel | — | Huygens "e[nviron] ⅙ de l'air"; Papin 1688 "quintam circiter partem aeris" |
| $h$, $s$ | stroke; fraction of the stroke run | pes, pied, foot; — | Papin 1688 "ad altitudinem unius pedis"; Blake "a depth of five feet, or thereabout" |
| $Q$, $z$ | weight lifted; height | livre, lb; pied, foot | Papin 1688 "150 librarum, ad altitudinem unius pedis" |
| $W$, $\dot W$ | work $Qz$; work per time | livre·pied, lb·ft, lb·in; per s, per min | Papin 1688 "effectum"; Smeaton "Power", "Effect" (rule 3) |
| $\Pi_S$, $E_S$ | Smeaton's "Power" (water weight a minute × virtual head) and "Effect" (load × height raised a minute) | lb·in per minute | Smeaton pp. 105 to 107, 111 to 112 |
| $n$, $t$ | strokes (or turns) a minute; time | min⁻¹; s | "16 Strokes in a Minute" (Beighton); "15 impulsions par minute" (Bélidor) |
| $a$ | area of a valve | square inch | Papin 1681 "this pipe is about 2/5 of an inch over" |
| $p_v$, $p_a$ | pressure of water vapour at a wall; of air dissolved in the water and set free | airs | — (Layer 2 only) |
| $\beta$ | volume of steam per volume of water | — | Beighton "13 thousand 338 Cubic Inches of Steam" per cubic inch (p. 534) |
| $N(d)$ | Newcomen's load on a round inch at diameter $d$ | lb | Desaguliers p. 482 "between 11 and 12 Pounds upon every superficial round Inch" |
| $\delta$ | work per measure of fuel | lb·ft per bushel | — (no author of the chapter prints it; the closing question of the chapter) |

### Values of $p_0$, by author

No value is a reading of a barometer on the day of a trial, except where the table says so.

| Author, document | Printed | Kind |
|---|---|---|
| Huygens, MS of 10 Feb. 1673 (OC XXII, modern edition) | "un cylindre de vif argent ... de 27½ pouces de haut" | value used in a calculation; source not named |
| Huygens 1693, p. 321 | "environ 1800 livres" on a piston of 1 pied, "supposé que le cylindre fust tout à fait vuide d'air" | load computed from an unstated height; (2.4) gives 1814.3 livres from 27½ pouces and 72 livres a cubic pied |
| Papin 1681, p. 3 | "the ordinary pressure of the Air against a hole 1 inch over is about 12 pounds", from Boyle's *Continuation* | value of another person (a round inch) |
| Papin 1690, p. 412 | "bis mille libras" on a tube of 1 pes diameter, "Notum enim est" | value with no source, no height, no unit |
| Amontons 1699, p. 115; Histoire p. 101 | "ce poids n'équivalant gueres qu'à 28. pouces de mercure"; "28. pouces de mercure, ou de 32. pieds d'eau" | round value |
| Papin 1707, p. 18 | "la hauteur ordinaire qui est de 32. pieds" of water | round value, no source |
| Desaguliers 1744, p. 482 | Newcomen's rule "pretty exact at a Mean, or rather when the Barometer stood at 30"; 11.19 lb a round inch at 22 inches (2.181) | rule; reading condition stated, no reading |
| Desaguliers 1744, p. 468 | "a Column weighing about 5800 Pounds" on 22 inches | 11.98 lb a round inch [units.py §9] |
| Beighton 1717 (in Desaguliers p. 535) | "about 14 ℔. 13 ʒ. of the Atmosphere" on a superficial inch, "when the Mercury stands at a Medium" | value for the table; 14.8125 lb if ʒ is the ounce (2.186) |
| Bélidor 1739, art. 1318 | "2205 livres, pesanteur d'une colonne d'air d'un pied quarré de base" | value; with 70 livres a cubic pied and 28 pouces it implies $\sigma = 13.5$ (2.196) |

### Uncertainty: the method for each measured finding

Design 3.6 rule 6: the first method in the list (a) the author's uncertainty, (b) the scatter of repeated values, (c) a bound from the smallest division of the instrument that the paper describes, (d) a bound from the last printed digit, that the paper permits. As in chapter 1, a bound is half of the smallest division (c) or half of the last printed unit (d).

| Finding | Method | Bound |
|---|---|---|
| Papin 1681, drop time and pressures (2.24) | (d): pressures printed as whole numbers with "about"; times to the second | ±½ air; ±½ s. The weight of the valve rests on "about 2 pounds" (1.92 computed): a separate line, (2.22) |
| Amontons 1699, Exp. I (2.110) | (c): the tube is read in pouces and lignes; Amontons adds "deux lignes" for the dilatation of the bulb | ±½ ligne on each reading; the 2 lignes are his correction, not an uncertainty |
| Amontons 1699, Exp. III, V, VI (2.113) to (2.115) | (a) where he gives a range ("18. ou 20. secondes"; "trois à quatre fois"); (d) otherwise | his ranges as printed; ±½ of the last unit |
| Beighton, steam (2.184) | (a) is words only ("about five Pints"); (d) on the pints | five pints ±½ pint gives $\beta$ = 2426.7 to 2966.0 on his own data [units.py §9]. The 113 gallons a stroke is a design figure, not a reading |
| Bélidor, Fresnes (2.197) | (d) | 15 strokes ±½; 2 muids ±½ muid a day. Bélidor states that he described the engine "comme elles auroient dû l'être" (art. 1322): a separate line |
| Fitz-Gerald 1757 (2.224) | (a): his two statements, "between two and three bushels" in 6 hours and "half a bushel in the hour" | 2 to 3 bushels per 6 h. The cause was withdrawn by its author (2.225): a separate line |
| Smeaton 1759, Table I (2.233) | (a): "the greatest being about 1-8th of the quantity in question" (p. 123, OCR; page image not seen) | 1/8 of each quantity, as Smeaton states it |

<!-- Notes of Part 1 -->

[^20-1]: Paris: Papin 1688, p. 501 (IMG; 2:L-P8): "in regia Bibliotheca apud Illustrissimum Dominum Hugenium"; Amontons 1699, Mém. p. 112, margin "20. Juin 1699." (1732 reprint, IMG; 2:L-T1). London: Phil. Trans. 21, Numb. 253, p. 228 (IMG; 2:E1); Savery, *The Miners Friend* (1702), "To the Royal Society" (IMG; 2:E7), "Gresham-Colledge"; Desaguliers, *A Course of Experimental Philosophy*, vol. II (London, 1744), p. 466 (IMG; 2:E22), "York-Buildings". Venice: Gerland 1881, biography ch. 1 (type H, OCR; LIVES.md, Papin sheet). Marburg: title of Papin 1688 (IMG). Kassel and Münden: Papin 1707, preface p. 7 (IMG; 2:L-P16); Zeuner to Leibniz, 27 Sep. 1707, in Gerland 1881 p. 385 (IMG; tie T7). Dartmouth, Wolverhampton: Desaguliers 1744, pp. 532 to 533 (IMG; 2:E25, 2:E26). Dudley Castle: Barney's print, 1719 (IMG of the Science Museum Group copy; 2:E60). Griff and Washington: Desaguliers 1744, pp. 482, 533 (IMG; 2:E38, 2:E34). Fresnes: Bélidor, *Architecture hydraulique*, tome II (Paris, 1739), art. 1281, p. 311 (IMG; 2:E50). Type D.

[^20-2]: Baptism: Gerland, *Leibnizens und Huygens' Briefwechsel mit Papin* (Berlin, 1881), biography ch. 1, first paragraph: "Denis Papin (Dionysius Papinus) war am 22. August 1647 in Blois von reformirten Eltern geboren" (type H, OCR; 2:L-V2-1); the Royal Society catalogue NA5721 gives the baptism of 22 August 1647 at Blois and the birth at Chitenay (type H, REC). Burial: London Metropolitan Archives, St Bride's burial register, through the Royal Society catalogue NA5721 (type D read at second hand, REC/SEC; the register was not seen). Last letter: 23 Jan. 1712, Gerland 1881 pp. 397 to 399 (type D, OCR; p. 398 IMG).

[^20-3]: Huygens: LIVES.md, sheet 3.1 (OC7, OC8, OC10; types D and H, OCR); his birth and death are not in the record of this chapter. Savery: DNB 1897 (type H, SEC) for "about 1650"; Royal Society catalogue NA2704 for death in May 1715 and burial at St Giles, Camberwell, 22 May 1715 (type H, REC). Newcomen: DNB 1894 (Prosser), baptism at St Saviour's, Dartmouth, 28 Feb. 1663 (type H, SEC; the year from 25 March makes it 1664 in the modern count, an inference); death 5 Aug. 1729 (Russell 1954, type H, SEC) or "[7 Aug.]" (*Monthly Chronicle* Aug. 1729 p. 169, through the DNB, SEC). Desaguliers: DNB (Harrison), type H, SEC. Beighton: DNB and Royal Society record, type H, SEC/REC. Bélidor: Fouchy, éloge, *Histoire de l'Académie royale des sciences* 1761, p. 167 ("naquit en Catalogne en 1697 ou 1698") and p. 181 ("mourut le 8 Septembre 1761") (type D, IMG). Smeaton: *Reports of the late John Smeaton* (1812), p. xxv, "born the 28th of May, 1724" (type R, IMG); the Royal Society record NA6321 gives 8 June 1724 (New Style) and death 28 Oct. 1792 (REC). Amontons: Fontenelle, éloge, *Histoire* 1705, p. 153: died 11 Oct. 1705 at "42 ans & près de deux mois" (type D, IMG); 31 Aug. 1663 is Wikidata's date (SEC), which agrees with the age (LIVES.md, Annex B, section 1). Calley: DNB (type H, SEC). The others: no life dates in the record (LIVES.md, "Brief persons").

[^20-4]: Huygens, manuscript of 10 Feb. 1673 (Manuscrit D pp. 327 to 329), printed in *Œuvres complètes* XXII (1950), pp. 240 to 243 (modern edition; transcription read through DBNL, not IMG). Type D in a modern edition; the dating is the editors' (type R). 2:L-P15.

[^20-5]: Papin, "Excerpta ex ... litteris ... de Novo Pulveris Pyrii usu", *Acta Eruditorum*, September 1688, p. 499 (archive.org `s1id13206540`, leaf 526; IMG). Type D. 2:L-P7.

[^20-6]: Papin, "Nova methodus ad vires motrices validissimas levi pretio comparandas", *Acta Eruditorum*, August 1690, p. 410 (title) and p. 412 (archive.org `s1id13206560`, leaves 436 and 440; IMG; p. 412 also checked on the image). Type D. 2:L-P1, 2:L-P4. The title is quoted as printed in capitals and small capitals: "NOVA METHODUS AD Vires Motrices validissimas levi pretio comparandas".

[^20-7]: T. Savery, *The Miners Friend; or, an Engine to Raise Water by Fire* (London: S. Crouch, 1702), pp. 35 to 36 (archive.org `bim_eighteenth-century_the-miners-friend-or-a_savery-thomas_1702`; IMG). Type D. 2:E13.

[^20-8]: Desaguliers 1744, vol. II, p. 533 (archive.org `courseofexperime00john_0`, leaf 676; IMG). Type R (written about 1744 of events of 1712 to 1713). 2:E27.

[^20-9]: J. Smeaton, "An experimental Enquiry concerning the natural Powers of Water and Wind to turn Mills", *Phil. Trans.* 51 (1759), p. 105 (archive.org `jstor-105363`, PDF p. 9; IMG). Type D. 2:L-T18.

[^20-10]: REPORT 7.2, Rule B, "Inference across sources": "none of the sources gives water raised per unit of coal in English units" (E-line 12708); the frame narrows it to "to a stated height", because Switzer, *An Introduction to a General System of Hydrostaticks and Hydraulicks*, vol. 2 (London, 1729), p. 328 (IMG; 2:E-row of REPORT 7.2 §5f) gives 1248 hogsheads in 24 hours for "a Bushel at most", with no height on that page (E-line 12685, 12699). Bélidor 1739, art. 1320 and 1322 (IMG; 2:E53, 2:E55). Type H for the absence (the result of a search of the documents opened); D for Bélidor. Triewald 1734 pp. 6 to 31, which may hold a coal figure, were not read (REPORT 7.2, section 9).

[^20-11]: Huygens: note 4. Amontons, *Histoire* 1699, p. 101 (IMG); Mém. p. 115 (IMG). Desaguliers 1744, p. 482 (IMG; 2:E38). Beighton's foundation, Desaguliers 1744, p. 535 (IMG; 2:E35). Type D. Torricelli's own letter was not opened.

[^20-12]: F. Blake, "The best Proportions for Steam-Engine Cylinders", *Phil. Trans.* 47 (1751), p. 199 (archive.org `jstor-105042`; IMG; 2:L-T12). K. Fitz-Gerald, "Experiments on applying the Rev. Dr. Hales's Method of distilling Salt-water to the Steam-Engine", *Phil. Trans.* 50 (1757), p. 53 (archive.org `jstor-105235`; IMG; 2:L-T13). Type D.


### Numbering of the chapter

- Equations: `\tag{2.k}`. Each episode has a fixed block. A number in this frame is fixed and is not moved. A writer who needs more numbers uses a reserved number of his own block, or a letter after a fixed number, for example (2.45a).
- Notes: [^2k-n] in episode 2.k (k = 1 to 9); [^210-n] in episode 2.10; [^20-n] in the chapter head (Part 1).

| Episode | Place, years | Block | Fixed in this frame |
|---|---|---|---|
| 2.1 | Paris, 1673 to 1675 (Huygens's powder engine) | (2.1) to (2.19) | (2.1) to (2.6) |
| 2.2 | London, 1679 to 1687 (the Digester and its valve) | (2.20) to (2.39) | (2.20) to (2.25) |
| 2.3 | Marburg, 1688 (the fifth of air) | (2.40) to (2.59) | (2.40) to (2.50) |
| 2.4 | Marburg, 1690 to 1695 (water in place of powder) | (2.60) to (2.89) | (2.60) to (2.70) |
| 2.5 | London, 1698 to 1702 (Savery) | (2.90) to (2.109) | (2.90) to (2.96) |
| 2.6 | Paris, 20 June 1699 (Amontons) | (2.110) to (2.139) | (2.110) to (2.125) |
| 2.7 | Kassel, Münden, London, 1698 to 1713 (Papin 1707) | (2.140) to (2.169) | (2.140) to (2.146) |
| 2.8 | Dartmouth to Dudley Castle, about 1710 to 1712 | (2.170) to (2.179) | (2.170) to (2.172) |
| 2.9 | Griff, Washington, Fresnes, London, 1717 to 1744 | (2.180) to (2.219) | (2.180) to (2.201) |
| 2.10 | London, 1751 to 1759 (Blake, Fitz-Gerald, Smeaton) | (2.220) to (2.259) | (2.220) to (2.239) |

# Part 2. The equation blocks of each episode (frame, internal)

Each item has up to five parts: **S** the statement with its status label; **O** the original form with page; **C** the form in chapter symbols; **D** the data the proof needs; **G** the gaps to name. "E-line n" is the line of EVIDENCE.md where the page map holds the item. "units.py §n" is the section of `code/ch02/units.py` that fixes the number. A writer copies the numbers from here and puts `<!-- code: code/ch02/units.py -->` next to each. "Reserved" numbers are free for the writer of that episode.

## 2.1 Huygens, Paris 1673 (block (2.1) to (2.19))

**(2.1) The air that stays.**
- S: [measured finding: words only]. About ⅙ of the air stays after the powder burns, so the force at the start is ⅚ of the full load [units.py §1].
- O: OC XXII, 10 Feb. 1673: "Mais elle y laisse tousjours e[nviron] ⅙ de l'air. ce qui fait que la force d'abord [n'est] que de ⅚"; 26 Aug. 1673: "2 ½ pouces … ⅚ parties" (modern edition; E-line 12101, 12104). Huygens 1693 p. 321 prints trial fractions that are not legible on the image (E-line 12095).
- C: $r = \tfrac16$; net force at the start $(1-r)\Lambda = \tfrac56\Lambda$.
- D: no reading of the air left is printed. Uncertainty: method (a), the word "environ" only; no bound is computed.
- G: the residual air is estimated, not measured; the method of the estimate is not given.

**(2.2) Huygens's load statement.**
- S: [design figure], quoted as a [historical claim].
- O: Huygens 1693 (*Divers ouvrages*), p. 321: "qui estant d'un pied sera pressé autant que s'il portoit le poids d'environ 1800 livres, supposé que le cylindre fust tout à fait vuide d'air. Mais c'est ce que jusqu'icy je n'ay sçû effectuer" (IMG; E-line 12095). OC XXII, 10 Feb. 1673: 27½ pouces of mercury; April 1673: "Un pied cube d'eau pese 72 livres" (E-line 12101, 12103).
- C: $\Lambda(d = 1\ \text{pied}) \approx 1800$ livres.
- G: no height of mercury is printed in 1693; the 27½ pouces is in the manuscript of 1673 only.

**(2.3) The load of the atmosphere on a piston (lemma $(\Lambda)$).**
- S: [exact theorem with its conditions]. $\Lambda = \tfrac\pi4 d^2\,\sigma\,\varpi_w\,H$.
- Layer 1: Huygens states the rule in words, p. 321: "La quantité de cette pression est connuë & determinée par la pesanteur de l'air & par la grandeur du diamétre du piston". He prints no calculation.
- Layer 2: the barometer column of height $H$ balances the air on its base, so the load on a unit area is $\sigma\varpi_w H$ (chapter 1, (M+) and (1.33)); multiply by the area $\tfrac\pi4 d^2$. Conditions: fluids at rest; the same $g$; the cylinder wholly empty (Huygens's "supposé").

**(2.4) Huygens's 1800 livres from his own data.**
- S: [reconstruction by this book]. With $H$ = 27½ pouces, $\varpi_w$ = 72 livres a cubic pied (both Huygens, OC XXII) and $\sigma = 14$ (Amontons 1699, margin p. 114: data of another person): $\Lambda$ = 1814.3 livres. With $\sigma$ = 13.596 (modern): 1761.9 livres [units.py §1].
- G: Huygens names no $\sigma$. The value 14 is Amontons's, of 1699, used as an example only.

**(2.5) The same load in modern units.**
- S: [comparison by this book]. With 1 pied = 4500/13853 m, 1 livre = 0.489506 kg and mercury 13 595.1 kg/m³: 27½ pouces gives 1713.5 livres; 28 pouces (Amontons's value) gives 1744.6 livres [units.py §1].
- G: the difference 1814.3 against 1713.5 comes from Huygens's 72 livres a cubic pied (modern 70.02, units.py §0) and from $\sigma$.

**(2.6) Papin's 2000 against Huygens's 1800.**
- S: [comparison by this book]. 2000/1800 = 10/9 [units.py §1].
- G: Papin's libra and pes are not defined (E-line 11867, 11874). Conversion not found. The ratio compares two numbers, not two loads.

**(2.7) to (2.19)**: reserved.

## 2.2 Papin, London 1679 to 1687 (block (2.20) to (2.39))

**(2.20) The area of the valve.**
- S: [derivation inside the model]. $(2/5)^2 = 4/25$; $25/4 = 6\tfrac14$, Papin's "more than six times less" [units.py §2].
- O: Papin, *A New Digester* (1681), p. 3: "this pipe is about 2/5 of an inch over, so that its aperture to an aperture 1 inch over is as 4 to 25: therefore being more than six times less, it may be kept shut with a weight more than six times lighter too" (IMG; E-line 12046).
- C: $a/a_1 = (d/d_1)^2$.

**(2.21) The air on the valve.**
- S: [derivation with data of other persons]. $12 \times 4/25 = 48/25$ = 1.92 lb; Papin: "about 2" [units.py §2].
- O: p. 3: "Now according to the Experiments of Mr. *Boyle* in his continuation of Physico-mechanical Experiments, the ordinary pressure of the Air against a hole 1 inch over is about 12 p[ounds]" (E-line 12046). The 12 lb is on a round inch, not a square inch.
- G: Papin names Boyle's *Continuation* but gives no page and no barometer reading. Chapter 1 has no fixed number for the 12 lb.

**(2.22) The valve as a balance of moments.**
- S: [comparison by this book]. The weight N of 1 lb at 12 inches on the "Roman balance" acts as 12 lb at P: $12/1.92 = 25/4$ airs. The rod, "equal to 4 pounds or two pressures against the valve", adds $4/1.92 = 25/12$. Sum: $25/3 = 8\tfrac13$ airs **above the outside air**. The outside air also presses on the outer face of P, so the inside pressure is $1 + 25/3 = 28/3 = 9\tfrac13$ airs [units.py §2].
- O: p. 3 (lever 12:1); p. 4: "because it lifts up not only the weight N, which is equal to 6, but also the rod LM, which I have found by tryal equal to 4 pounds or two pressures against the valve" (IMG; E-line 12051). Papin's count: 12/2 = 6, 4/2 = 2, 6 + 2 = 8.
- C: $(p - p_0)\,a = 12 + 4$ lb at P; with $p_0 a = 1.92$ lb: $p - p_0 = 8\tfrac13$, $p = 9\tfrac13$.
- G (two): (1) Papin rounds 1.92 to 2, so his 8 is 8⅓ on his own data. (2) Papin does not say if his 8 is above the outside air or in all; on p. 5 he writes "the inward pressure will be about ten times as great as the ordinary pressure of the Air". The writer states both readings. The rod's "4 pounds" is its effect at P, found by trial; a uniform rod with this moment weighs ⅔ lb (an inference; units.py §2).

**(2.23) Coal for mutton and beef.**
- S: [derivation inside the model]. 7 oz × 5/7 = 5 oz [units.py §2].
- O: p. 6: "the quantity of coals necessary to boil Mutton is by 2/7 lesser than the quantity necessary to boil Beef" (IMG; E-line 12057). Exp. III: mutton 5 oz; Exp. I and IV: 7 oz.

**(2.24) Pressure against heat (Chap. 2 trials).**
- S: [measured finding].
- Measurement equation: pressure in airs by (2.22); heat by the time for a drop of water to dry on the cover, read with a pendulum "about three foot long, so that every swing makes about a second" (p. 4; E-line 12052).
- Data: E-lines 12065 to 12075, Exp. I to IX. For example Exp. V, June 12: 3 oz of coal, drop 90 s, 3 pressures; June 13: 4 oz, 40 s, 5 pressures; Exp. I and IV: 3 s, about 9 pressures.
- Author's inference: p. 5: "if you will make ten pressures in your Engine with a degree of heat that may dry up the drop of water in 5 seconds, you are to put in your Engine but 7/8 of the water it can hold"; Exp. VIII: a rule "as 10 to 3", "this Rule is not demonstrated".
- Uncertainty: method (d): ±½ air; ±½ s (one beat). The 1.92 against 2 is a separate line, (2.22).
- G: the dates have no year and no style (E-line 12061). Pages 9 to 18 are OCR only.

**(2.25) Seven-eighths of water.** [model of the time, later rejected]. Exp. XVI: "about ten times"; the ⅞ rule; 8 oz − ⅛ of 8 oz = 7 oz [units.py §2].

**(2.26) to (2.39)**: reserved.

## 2.3 Papin, Marburg 1688 (block (2.40) to (2.59))

**(2.40) Papin's statement.**
- S: [derivation inside the model], calculation not printed; quoted as a [historical claim].
- O: *Acta Eruditorum*, Sept. 1688, p. 499: "in eo remanere quintam circiter partem aeris ... subductoque calculo comperi, quintam illam aeris partem sat esse ad efficiendum, ut machina effectum producat solummodo subduplum ejus, quem produceret, si tubus AA esset perfecte evacuatus" (IMG; E-line 12014, 12015). Translation by this book: "about a fifth part of the air stays in it ... having made the calculation I found that this fifth part of air is enough to make the machine give only half the effect it would give if tube AA were perfectly emptied".
- G: "subductoque calculo": the calculation is not printed. The law of the air is not named.

**(2.41) The force at the start.**
- S: [derivation inside the model]. $(1 - \tfrac15) \times 300 = 240$ lb; Papin, p. 500: "ducentarum & amplius librarum" (E-line 12020) [units.py §3].
- G: the full load of 300 lb is not printed; it is the book's inference from "150" and "subduplum" (2 × 150).

**(2.42), (2.43)**: reserved.

**(2.44) The force on the piston.**
- S: [exact theorem with its conditions]. After a fraction $u$ of the stroke, the air left is at $p_0\,r/(1-u)$ by (H); the net force is $\Lambda\,(1 - r/(1-u))$.
- Conditions: (H) of chapter 1; the gas at the outside temperature; no leak; slow motion; a piston of uniform section.

**(2.45) The work and the best stroke (lemma).**
- S: [exact theorem with its conditions]. $W(s) = \Lambda h\,[\,s + r\ln(1-s)\,]$ for $0 \le s < 1$. $W'(s) = 1 - r/(1-s)$ is zero at $s^* = 1 - r$; $W''(s) = -r/(1-s)^2 < 0$, so $s^*$ gives the maximum $W_{\max} = \Lambda h\,(1 - r + r\ln r)$ [units.py §3, SymPy].
- Layer 1: Papin's "compensatione facta" (p. 500) averages a force that falls "gradatim". He gives no method.
- Layer 2: integrate (2.44) from 0 to $s$.

**(2.46) Papin's fifth.**
- S: [reconstruction by this book]. $r = \tfrac15$: $s^* = \tfrac45$; $W_{\max}/\Lambda h = \tfrac45 - \tfrac15\ln 5 = 0.4781$ [units.py §3].
- Table [units.py §3]: $s$ = 0.5, 0.6, 0.7, 0.75, 0.8 gives $W/\Lambda h$ = 0.3614, 0.4167, 0.4592, 0.4727, 0.4781.
- G: 0.4781 is near ½ ("subduplum"), but Papin's method is not printed. With a full load of 300 lb: work over a full foot 0.4781 × 300 = 143.4 lb·ft against Papin's 150; mean force over the best stroke 179.3 lb [units.py §3].

**(2.47) Huygens's sixth.**
- S: [reconstruction by this book]. $r = \tfrac16$: $s^* = \tfrac56$; $W_{\max}/\Lambda h = 0.5347$ [units.py §3]. This applies (2.45) back to (2.1); no forward reference is needed.

**(2.48) Papin's effect.** [derivation inside the model]. p. 500: "totus effectus possit aestimari circiter 150 librarum, ad altitudinem unius pedis ascendentium" (E-line 12020); 150/300 = ½ [units.py §3].

**(2.49) "Decuplum".**
- S: [comparison by this book]. Papin: 150 lb × 1 pes for 15 grana; the *Novellae*: 15 lb × 16 pedes for a semuncia. The ratio is 10 if and only if 1 semuncia = 240 grana [units.py §3, SymPy].
- O: p. 500: "decuplum est ejus, quod ascribitur machinae in supra citatis Novellis memoratae, in qua semuncia pulveris quindecim tantum libras ad altitudinem sedecim pedum" (E-line 12020).
- G: the semuncia in grana: conversion not found in the sources. 240 grana (the apothecaries' half ounce of 4 drachms of 60 grains) is an [assumption]. The *Novellae Batavae* of May 1687 were not opened (E-line 12007).

**(2.50) Papin's units.**
- S: [comparison by this book]. AA has "diameter 5 digitorum" (p. 498; E-line 12011); 300 lb on 5 digiti and 2000 lb on 1 pes (1690) agree only if 1 pes = $5\sqrt{2000/300}$ = 12.91 digiti [units.py §3].
- G: the 300 lb is an inference (2.41); the two papers may use different atmospheres. The book adopts no pes and no digitus.

**(2.51) to (2.59)**: reserved.

## 2.4 Papin, Marburg 1690 to 1695 (block (2.60) to (2.89))

**(2.60) The load of 1690.**
- S: [historical claim]; the number has no source.
- O: *Acta Eruditorum*, Aug. 1690, p. 412: "columnam aeris incumbentem ... aequiponderare ferme bis mille libras", "Notum enim est" (IMG; E-line 11867, 11981).
- C: $\Lambda(d = 1\ \text{pes}) \approx 2000$ libras.
- G: no height, no unit, no source.

**(2.61) The trial tube.**
- S: [measured finding: one trial].
- O: p. 412: "meus autem tubus cujus diameter 2½ digitos non excedit, sexaginta tamen libras in altum evehit ... & tubus ipse vix quinque uncias aequiponderat" (E-line 11981).
- Measurement equation: none printed; 60 libras lifted.
- Uncertainty: method (d): ±½ libra. The residual pressure is not measured (E-line 11975).

**(2.62)**: reserved.

**(2.63) The square law.**
- S: [exact theorem with its conditions]. $\Lambda \propto d^2$ by $(\Lambda)$. From 2000 libras on 1 pes, a tube of 2 pedes carries 8000 libras; a cube law would give 16 000 [units.py §4].
- O: "triplicata" (E-line 11861, 11981).
- G: Papin's word "triplicata" disagrees with his own numbers. Read it as a fault of the word, not of the numbers (REPORT 7.1, flag 1).

**(2.64)** [derivation inside the model]. 2000/40 = 50: the load to the weight of the tube. O: p. 412: "confici possint tubi, quorum singulorum pondus vix 40 libras aequaret, & tamen bis mille libras singulis operationibus ad altitudinem 4 ped[um]" (E-line 11981) [units.py §4].

**(2.65)** [derivation inside the model]. 1 minute to 15 s: a factor of 4 [units.py §4]. O: p. 412 (E-line 11982; the map's translation is cut after "one minute is"; read the page before use).

**(2.66)** [comparison by this book]. If 60 libras were the full load on 2½ digiti, 1 pes would be at most 14.43 digiti [units.py §4]. G: 60 libras is the load lifted, not the full load; 14.43 is an upper bound only.

**(2.67), (2.68)**: reserved.

**(2.69) What stays under the piston (Layer 2).**
- S: [exact theorem with its conditions]. When the vapour condenses on a wall at temperature $T$, the pressure under the piston is $p_v(T) + p_a$: $p_v$ is the pressure of saturated water vapour at $T$, $p_a$ the pressure of air set free from the water. The load is $\Lambda\,[1 - (p_v + p_a)/p_0]$.
- Conditions: vapour in equilibrium with water at the coldest wall; $p_a$ by Henry's law (proved in chapter 9); $p_v(T)$ from IAPWS-IF97 [assumption: modern data].

**(2.70) The table of (2.69) with $p_a = 0$.**
- S: [comparison by this book]. $1 - p_v/p_0$: 20 °C 0.9769; 40 °C 0.9271; 60 °C 0.8031; 80 °C 0.5321; 100 °C −0.0009 (no load) [units.py §4].
- G: Papin measures no temperature. Dalton's steam-force table (proved in chapter 9) has the same trend.

**(2.71) to (2.89)**: reserved.

## 2.5 Savery, London 1698 to 1702 (block (2.90) to (2.109))

**(2.90) Horses kept and horses working.**
- S: [derivation inside the model]. 10 to 12 horses kept for 2 working: 5 to 6 [units.py §5].
- O: *The Miners Friend* (1702), OCR only, page not identified (E-line 13389): "an Engine which will Raise as much Water as two Horses, working together at one time in such a work, can do, and for which there must be constantly kept ten or twelve Horses".
- G: OCR only; the writer must find the page and read it on the image before the quote is used.

**(2.91) Heads in airs.**
- S: [comparison by this book]. With 1 atm = 33.90 ft of water [assumption]: 60 ft = 1.77 atm above the air (2.77 absolute); 70 ft = 2.06 (3.06); 500 ft = 14.75 (15.75); 1000 ft = 29.50 (30.50). Steam "eight or ten times stronger than common Air" lifts 237 to 305 ft above the receiver [units.py §5].
- O: Desaguliers 1744 p. 466: "I have known Captain *Savery*, at *York*-Buildings, make Steam eight or ten times stronger than common Air" (IMG; E-line 12719). Savery's head of 60 ft: E-line 12698.
- G: Savery prints no pressure. The "eight or ten" is Desaguliers's report of about 1744 of an event with no date (type R).

**(2.92) Eight pence against a shilling.**
- S: [design figure]. 8/12 = 2/3; a third saved; ⅓ of £100 = £33 6s 8d [units.py §5].
- O: MF pp. 76 to 77: "I dare undertake the *Engine* shall Raise you as much *Water* for *Eight* pence, as will cost you a *shilling* to Raise the like with your *Old* Engines in Coal Pits" (IMG; E-line 12681).

**(2.93) Cornwall labour.**
- S: [second-hand figure] (Savery reports it). 3 lifts × 4 men × 3 shifts × 14 d = 504 d = 42 s [units.py §5].
- O: MF p. 64: "a Work with three *Lifts*, of about *eighteen* foot each Lift, and carrying a 3¼ Inch-bore, that cost *forty two shillings per diem*, reckoning *twenty four* hours" (IMG; E-line 12680, 12773).
- G: the split 4 × 3 × 14 d is the map's reading of p. 64 (E-line 12773, "recompute 504"); check it on the page.

**(2.94) Switzer's small engine.**
- S: [second-hand figure] (Switzer 1729 reports Bradley's count). 4 receivers × 13 gallons = 52 gallons a minute; 52 × 60 = 3120 gallons an hour (printed "3110"); 3120/60 = 52 hogsheads of 60 gallons (printed 52) [units.py §5].
- O: Switzer, *An Introduction to a General System of Hydrostaticks and Hydraulicks*, vol. 2 (London, 1729), p. 328: "you may raise four of the Receivers full in one Minute, which is 52 Gallons; and at that Rate, in an Hour's Time, may be flung up 3110 Gallons, which at 60 Gallons to the Hogshead, is 52 Hogsheads" (IMG; E-line 12685); p. 327 (OCR): "THE Receiver holds 13 Gallons".
- G: the printed 52 hogsheads follows from 3120, not from 3110.

**(2.95)** [comparison by this book]. Switzer: 52 × 24 = 1248; 6240/60 = 104; 104 × 24 = 2496 (all printed, correct); 1715 × 24 = 41 160 (printed 45 160); 14 400 hogsheads / 3600 tuns = 4 [units.py §5]. E-line 12584.

**(2.96) No coal figure.**
- S: [open or not found]. MF pp. 35 to 36: the quantity of coal "cannot easily be ascertained"; a grate not more than 20 × 14 to 15 inches (IMG; E-line 12588, 12698). Switzer p. 328: about half a peck, renewed 6 or 8 times in 24 hours, "a Bushel at most", "not above 12 *d*. in *London*" (second-hand; E-line 12685).

**(2.97) to (2.109)**: reserved.

## 2.6 Amontons, Paris 20 June 1699 (block (2.110) to (2.139))

Source: G. Amontons, "Moyen de substituer commodement l'action du feu, a la force des hommes et des chevaux pour mouvoir les machines", *Mém. Acad. R. Sci.* 1699 (third edition, 1732), pp. 112 to 126, margin "20. Juin 1699." (IMG; title E-line 12912; page map E-lines 12983 to 13050).

**(2.110) Exp. I: the spring of air in boiling water.**
- S: [measured finding].
- Measurement equation: rise of the mercury above B, in pouces and lignes, plus the correction for the dilatation of the bulb.
- Data: p. 114: "neuf pouces plus haut que B" when the water begins "à fremir"; "neuf pouces dix lignes lorsqu'elle a été entierement boüillante"; correction "deux lignes qui manquent aux dix pouces" (E-line 12985, 12987).
- Author's inference: "3°. Que la chaleur de l'eau boüillante n'augmente la force du ressort de l'air que jusqu'à lui faire soûtenir environ le poids de dix pouces en hauteur de mercure, ou de onze pieds huit pouces d'eau plus que le poids de l'atmosphere." 10 × 14 = 140 pouces = 11 pieds 8 pouces [units.py §6].
- Uncertainty: method (c): ±½ ligne on each reading; the 2 lignes are his correction.
- G: the start is "presque le temperé" (E-line 12997); no thermometer value. In 1702 (p. 155) Amontons says this 1699 figure was wrong in general (E-line 12895, 13060).

**(2.111) Mariotte's rule in Amontons's examples.**
- S: [derivation inside the model], with chapter 1's (1.115).
- O: p. 115 (E-lines 12993 to 12996).
- Numbers [units.py §6]: 3 × 41/31 = 3 30/31; 3 × 38/28 = 4 1/14; 41 × 7/8 = 35 7/8; 41/8 = 5 1/8 pouces of mercury = 5 pieds 11¾ pouces of water; at 38 pouces: 5 pieds 6 pouces 6 lignes.
- G: the 31 pouces is a supposition, "ce qui n'est pas en effet, ce poids n'équivalant gueres qu'à 28. pouces de mercure" (p. 115).

**(2.112) The net head of the wheel.**
- S: [comparison by this book]. 10½ pouces + 5 pieds 6½ pouces = 6 pieds 5 pouces (924 lignes); printed "six pieds, 4. pouces 10. lignes" (922 lignes). 11 pieds 8 pouces − printed = 5 pieds 3 pouces 2 lignes (printed; correct from the printed sum). From the computed sum: 5 pieds 3 pouces [units.py §6].
- O: p. 125 (E-line 13043).
- G: a slip of 2 lignes in the sum.

**(2.113) Exp. III: heating and cooling.** [measured finding]. p. 117 to 118: 6 s in boiling water; back "en 18. ou 20. secondes" in cold water; thin bodies take "environ trois à quatre fois autant de tems" to lose heat as to gain it; "J'appelle eau froide, celle qui est à peu près d'égale température que l'air" (E-line 13005). Uncertainty: method (a), his ranges.

**(2.114) Exp. V: the horses.** [measured finding]. p. 119 to 120: four horses at a time, relays every 3 hours and then every 1½ hours, each about 6 hours in 24; "il auroit fallu seize chevaux": 4 × 24/6 = 16 [units.py §6]. Rating: "une puissance continuelle de soixante livres faisant une lieuë par heure" (E-line 13014). Uncertainty: method (d); the rating is a judgement, not a reading.

**(2.115) Exp. VI: the men.** [measured finding]. p. 121: stroke "d'un pied & demi" in "une demie seconde": 3 pieds a second; mean force "environ 25. l."; 10 hours of 12; 24/10 = 2.4 men (printed "deux hommes") [units.py §6]. Rating: "12 l. 1/2 faisant 1/4 de lieuë par heures; c'est à dire, environ la sixieme partie du travail d'un cheval" (E-lines 13017 to 13021). Uncertainty: method (a) for "environ 25. l."; (d) otherwise.

**(2.116) The lieue implied by each statement.**
- S: [comparison by this book]. Amontons defines no lieue. (a) 400 turns an hour at a cell-middle diameter of 10 pieds: (22/7) × 10 × 400 = 12 571 3/7 pieds (at the outer diameter of 12 pieds: 15 085.7). (b) The man's "¼ lieue" an hour at 3 pieds a second: 4 × 10 800 = 43 200 pieds. (c) "the sixth part of a horse": 6 × 12½ × 10 800 / 60 = 13 500 pieds [units.py §6].
- Reference: the lieue de Paris of 1674 to 1737 was 2000 toises = 12 000 pieds [assumption: for comparison only]. With it the horse is 5.33 men [units.py §6].
- G: (b) is 3.4 times (a). The two printed ratings give a man to horse ratio of 60 × 1 : 12½ × ¼ = 19.2 (2.124), not 6. The writer names p. 121 as the place where they do not agree.

**(2.117)** [derivation inside the model]. Resisting force 11/14 of the water: 12 000 × 11/14 = 9428 4/7 livres (p. 125; E-line 13045) [units.py §6].

**(2.118) The drum.** [derivation inside the model]. Annulus $\pi(6^2 - 4^2) \times 12 = 240\pi$; with π = 22/7: 754 2/7 cubic pieds; ¼ = 188 4/7; × 70 livres = 13 200 livres; 1200 livres kept for friction leaves 12 000 [units.py §6]. O: p. 125: "754. pieds cubes 2/7 dont le 1/4 est 188. 4/7, qui multipliez par 70. l. poids d'un pied cube d'eau, donnent 13200. l." (E-line 13046). G: π = 22/7 is implied, not stated.

**(2.119) 11/14 is π/4.**
- S: [reconstruction by this book]. At π = 22/7, π/4 = 11/14 exactly. π/4 is the mean of the sine for equal weights equally spaced in height on a half wheel: $\tfrac12\int_{-1}^{1}\sqrt{1-y^2}\,dy = \pi/4$ [units.py §6, SymPy].
- O: p. 122 to 123, "Problème": resisting force : sum of weights = sum of the sines : (sinus total × number of weights) (E-line 13031); p. 125: about 11 : 14.
- G: Amontons does not say how the cells are spaced. Cells equally spaced on the arc give $2/\pi$, which is 7/11 at π = 22/7 (2.120).

**(2.120)** [comparison by this book]. With 7/11: 12 000 × 7/11 = 7636 4/11 livres; 31.82 horses in place of 39 2/7 [units.py §6].

**(2.121) Horses and men.** [derivation inside the model]. 9428 4/7 / 60 = 157 1/7 horses at 400 turns an hour (9 s a turn); Exp. III allows not less than 36 s a turn: × 9/36 = 39 2/7, printed "39. chevaux, ou de 234. hommes" (39 × 6 = 234) [units.py §6]. O: p. 125 (E-line 13047). G: the link of 1 lieue an hour to 400 turns an hour is not explained (2.116).

**(2.122) The cost.** [derivation inside the model]. 39 × 40 s = 1560 s = 78 livres a day at 20 sols a livre [units.py §6]. O: pp. 125 to 126.

**(2.123) The cost of a horse.** [comparison by this book]. 25 s 6 d × 5/4 = 31 s 10½ d; + 5 s = 36 s 10½ d against "près de 40. s." (maréchal and bourlier not priced). Rest days: 365/279 = 1.308 against "le quart" (1.25) [units.py §6]. O: p. 120 (E-line 13013, 13014).

**(2.124)** [comparison by this book]. Man to horse from the two printed ratings: 19.2 [units.py §6].

**(2.125) 1702.** [comparison by this book]. Amontons, "Discours sur quelques propriétés de l'Air", *Mém.* 1702, p. 155 (margin "1702. 28. Juin."; E-line 12915): the rise of the spring in boiling water is not fixed at 10 pouces of mercury; it is "toujours environ le tiers de ces poids" (the load on the air) when the air starts "temperé" (IMG; E-line 13060). *Histoire* 1702 p. 3 (OCR): "d'un peu plus que le tiers de 28 pouces de Mercu[re]" (E-line 13063). ⅓ of 28 pouces = 9.33 pouces, against 10 in 1699; ⅓ of 30 = 10 [units.py §6]. G: the 1702 memoir does not name the fire-mill on the pages read; the *Histoire* does (OCR).

**(2.126) to (2.139)**: reserved.

## 2.7 Papin, Kassel 1707 (block (2.140) to (2.169))

Source: D. Papin, *Nouvelle maniere pour lever l'eau par la force du feu* (Cassell: Jacob Estienne, 1707), first printing (title page IMG, E-line 11920; page map IMG unless marked, E-lines 12150 to 12175). The Latin *Ars nova* of the same year was not searched (E-line 12553).

**(2.140) The pump DD.** [derivation inside the model]. p. 15: "LE vaisseau DD qui tient lieu de pompe à 20. pouces de diametre & son piston FF y parcourt un espace de 16. pouces de hauteur: Ainsi il est aisé de calculer (1.Dem.) qu'à chaque Operation ce piston peut chasser 200. Livres d'eau" (E-line 12158). $\pi \times 10^2 \times 16$ = 5026.5 cubic pouces [units.py §7].

**(2.141) Papin's water.** [reconstruction by this book]. p. 17: "ce vaisseau doit avoir 3. pieds de haut & 23. pouces de diametre afin que dans la hauteur d'un pied il contienne 200. Livres d'eau" (E-line 12162). $\pi \times 11.5^2 \times 12$ = 4985.7 cubic pouces for 200 livres: 69.32 livres a cubic pied; DD = 201.6 livres (209.4 at Huygens's 72; 203.7 at the modern 70.02) [units.py §7]. G: 12 pouces a pied is the book's [assumption] for Papin.

**(2.142) The air vessel.** [derivation inside the model], with (H). Air at ⅓ of its volume: 3 airs, 2 × 32 = 64 pieds above the ordinary; at ⅔: 3/2 airs, 16 pieds; 64 − 16 = 48 [units.py §7]. O: p. 18: "jusques à la hauteur de 64. pieds outre la hauteur ordinaire. (5.Dem.)", "il ne soutiendra que 16. pied" (the map's copy ends here); p. 19: "haut de 48. pieds" (E-line 12163, 12166). G: the law is not named; "32. pieds" has no source.

**(2.143) The printed mean.** [comparison by this book]. (16 + 64)/2 = 40; p. 20 prints "54" for the upper head; (16 + 54)/2 = 35 [units.py §7]. O: p. 20: "il peut pousser l'eau à 54. pieds: & quand il occupe tout l'espace QO il ne la pousse qu'avec la force pour monter à 16. pieds de haut: & on peut demontrer que cela revient à la même chose que S'il la poussoit toujours avec une force egale & Suffisante pour monter à 40. pieds" (E-line 12167). G: "54" on p. 20 against "64" on p. 18.

**(2.144) The isothermal mean head.**
- S: [exact theorem with its conditions]. Head above the ordinary, $z(V) = 32\,(V_0/V - 1)$ pieds; mean over the volume expelled, $V$ from $V_0/3$ to $2V_0/3$: $\bar z = 96\ln 2 - 32 = 34.54$ pieds [units.py §7, SymPy].
- Conditions: (H); the air at the outside temperature; the mean taken over the volume of water expelled.
- Layer 1: Papin's "on peut demontrer" (7. Dem.) gives the arithmetic mean of the two end heads. In ch. VIII (p. 56, OCR) he says the 7. Dem. "est fondée sur une fausse supposition" (E-line 12167, 12168).
- G: 40 is 15.8 % above 34.54.

**(2.145) Chapter III.** [derivation inside the model]. Reservoir 65 to 60 pieds; "à la hauteur de plus de 62. pieds: Ce qui est de plus d'un tiers plus" than 40: 62½/40 = 25/16, which is more than 4/3; "un homme feroit autant & même plus d'effet que septante cinq": 50 × 3/2 = 75 [units.py §7]. O: p. 22 (E-line 12172).

**(2.146) Papin's stroke in Amontons's horses.** [comparison by this book]. 200 livres × 40 pieds / 2 s = 4000 livre·pied a second (p. 19: "l'operation entiere ne durera pas plus de deux secondes"; E-line 12166). Amontons's horse with the lieue de Paris: 60 × 12 000 / 3600 = 200 livre·pied a second. Ratio 20 horses; with 34.54 pieds, 17.27 [units.py §7]. G: two authors, two dates; the lieue is assumed.

**(2.147) to (2.169)**: reserved.

## 2.8 Dartmouth to Dudley Castle, about 1710 to 1712 (block (2.170) to (2.179))

**(2.170) Barney and Triewald.**
- S: [second-hand figure].
- O: Barney's print (1719), key 56, a manuscript note on the Science Museum Group copy, not engraved: "that Vibrates 12 times in a Minute & each stroke lifts up 10 Gall. of water 51 yards perpend." ("perpend." is a reading). Triewald 1734, p. 4 (Fraktur): "(12 lyftningar) i Minuten 10. Engelske Gallon Watn, och Grufwan war 51. Yard eller 25½ Famn diup" (IMG; E-line 12688, 12689).
- Numbers: 12 × 10 = 120 gallons a minute; 7200 an hour; 51/25½ = 2 yards a famn [units.py §8].
- G: the note on the print is handwriting of an unknown hand and date.

**(2.171) Work a minute.** [comparison by this book]. Ale gallon at 10 lb 3 oz (2.186): 120 × 10.1875 × 153 = 187 042.5 lb·ft a minute. Wine gallon (231/282 of it): 153 216 [units.py §8]. G: neither source states the kind of gallon.

**(2.172)** [open or not found]. The Oxhufwud: conversion not found. Triewald's "13. Oxhufwud" stands where Barney engraves "near 13 Hogsheads" (E-line 12625).

**(2.173) to (2.179)**: reserved.

## 2.9 Griff, Washington, Fresnes, London 1717 to 1744 (block (2.180) to (2.219))

**(2.180) Newcomen's rule as printed.** [historical claim]. Desaguliers 1744 p. 482: "From the Diameter squar'd he cut off the last Figure, calling the Figure on the left hand long Hundreds, and writing a Cypher on the right Hand, call'd the Number on that side, Pounds; and this he reckon'd pretty exact at a Mean, or rather when the Barometer stood at 30, and the Air was heavy. N. B. *This makes between* 11 *and* 12 *Pounds upon every superficial round Inch*" (IMG; E-line 12641).

**(2.181) The rule as a function of $d$.**
- S: [reconstruction by this book]. With $d^2 = 10q + \rho$ ($0 \le \rho \le 9$) and a long hundred of 112 lb: $N(d) = (112q + 10\rho)/d^2$ lb a round inch. At $d$ = 22: 5416/484 = 11.19 lb a round inch = 14.25 lb a square inch. For every $d$ from 5 to 79, $N(d) \le 11.2$. With a hundred of 100 lb, $N = 10$ for every $d$ [units.py §9].
- G: Desaguliers does not define the long hundred (E-line 12587); only 112 lb gives "between 11 and 12".

**(2.182)** [comparison by this book]. p. 468: "a Column weighing about 5800 Pounds" on 22 inches: 5800/484 = 11.98 lb a round inch [units.py §9]. E-line 12644.

**(2.183) Griff.** [second-hand figure]. 27 + 9 = 36 hundred; − 4 = 32; "the Weight of the Atmosphere 48 hundred, works with ease a Weight of 32 hundred with a Velocity of 6 Foot in 2 Seconds": 32/48 = 2/3, the low end of the printed "between ⅔ and ¾". Cost: "never cost more than 150 *l*. a Year" against "not less than 900 *l*.": 1/6 [units.py §9]. O: p. 482 (IMG; E-lines 12641 to 12645). Uncertainty: every weight is "about" (E-line 12646).

**(2.184) Beighton's steam (printed).**
- S: [measured finding].
- Measurement equation: $\beta$ = (volume of steam used in a minute) / (volume of water boiled away in a minute).
- Data: Desaguliers 1744 pp. 533 to 534: a steel-yard on the safety valve at Griff and Washington: steam of "one Pound Averdupoids on a square Inch" works the engine; "about five Pints in a Minute would feed the Boiler"; "*Griff* Cylinder held 113 Gallons of Steam every Stroke x by 16 Strokes in a Minute = 1808 Ale Gallons"; "38,2 Cubic Inches in one Pint" (IMG; E-line 12649). 113 × 16 = 1808; 1808/38.2 = 47.33 gallons; 47.3 × 282 = 13 338.6 [units.py §9].
- Author's inference: "one Cubic Inch of Water by boiling 'till its Elasticity is capable of overcoming about 1/15 of the Atmosphere, will make 13 thousand 338 Cubic Inches of Steam". The fraction is 1/15 on the page image (main agent, CH02-PLAN top); the page map has "1/14" (E-line 12649). See Part 4, item 3.
- Uncertainty: method (a) is the word "about"; method (d) on the pints: 4½ to 5½ pints gives $\beta$ = 2426.7 to 2966.0 on his own data [units.py §9]. The 113 gallons a stroke is a design figure (the cylinder), not a reading.

**(2.185) Beighton's own data.**
- S: [comparison by this book]. 1808 × 282 / (5 × 38.2) = 2669.4. With the pint as 282/8 = 35.25 cubic inches: 2892.8. The printed 13 338 is 5 times 2669.4: the proportion "38,2 Inches : 1808 Gallons" uses one pint, not five [units.py §9].
- G: p. 536 prints the ale pint "38,2"; 282/8 = 35.25 and 231/8 = 28.875 (the wine pint, printed "28,87", fits). The frame uses the printed 38.2. Modern ratio about 1672 (saturated steam at 100 °C, $v_g$ = 1.6718 m³/kg [assumption: IAPWS-IF97]). Watt's value of about 1800, which corrects the 14 000, is proved in chapter 4. Other printed values: 14 000 (Desaguliers p. 469; Bélidor art. 1317), 13 365 (Niewentit), 4000 (Payne) (E-line 13085).

**(2.186) The sign ʒ.**
- S: [reconstruction by this book]. p. 535: "weighs 10 ℔. 3 ʒ. Averdupoids" for an ale gallon; "about 14 ℔. 13 ʒ. of the Atmosphere" on a superficial inch (E-line 12617, 12660). Ounce reading: 10.1875 lb (modern water: 10.188 lb for 282 cubic inches; with Smeaton's 0.579 oz a cubic inch: 10.205); 14.8125 lb, so 1 lb = 1/14.81 of the atmosphere, near the printed 1/15. Dram reading: 10.0117 lb and 14.0508 lb, so 1/14.05 [units.py §9].
- G: the ounce reading fits both numbers; the book adopts it and names the doubt. 14 lb 13 oz = 30.16 inches of mercury; modern: 30 inches = 14.735 lb a square inch [units.py §9, §0].

**(2.187) Beighton's table.** [comparison by this book]. p. 535 (IMG; E-line 12655 to 12661). Gallons a yard of bore = $\tfrac\pi4 d^2 \times 36/282$; stroke 2 yards; 16 strokes a minute; hogsheads of 63 gallons [units.py §9]:
- 12 inches: 14.438 / 28.88 / 147.1 lb / 462.0 gallons a minute / 440.0 hogsheads an hour (printed 14,4 / 28,8 / 146 / 462 / 440).
- 7 inches: 4.913 / 9.83 / 50.1 / 157.2 / 149.73; printed 157,1 gives 157.1 × 60/63 = 149.62 against the printed 149,40.
- 11 inches: 12.132 / 24.26 / 123.6 / 388.2 / 369.73; printed "338" gallons but 369,33 hogsheads; 369.33 × 63/60 = 387.80, so 338 is probably a misprint of 388 (338 × 60/63 = 321.9).
- 4½ inches: 2.030 / 4.06 a stroke (printed "2,4") / 20.7 / 65.0 / 61.88.
- 5 inches: 80.3 × 60/63 = 76.48 (printed 66,61).

**(2.188) The worked example.** [derivation inside the model]. 50 lb a yard × 90 yards = 4500 lb on a 27-inch cylinder = 7.86 lb a square inch; at 8 lb a square inch the bore is 26.76 inches. The 7¾-inch row: 61,2 × 50 = 3060 (p. 467: 3000) [units.py §9].

**(2.189)**: reserved.

**(2.190) Bélidor's area.** [derivation inside the model]. B. F. de Bélidor, *Architecture hydraulique*, II (1739), art. 1318: piston "30 pouces", "sa superficie sera de 4 51/56 pieds quarrés"; (22/7)/4 × (30/12)² = 275/56 = 4 51/56 exactly (IMG; E-line 12671) [units.py §9].

**(2.191)** [derivation inside the model]. × "2205 livres, pesanteur d'une colonne d'air d'un pied quarré de base" = 10 828 1/8 livres [units.py §9]. E-line 12623.

**(2.192) The pumps.** [derivation inside the model]. Pump of 7 pouces, 276 pieds, 70 livres a cubic pied: 5165.4 livres; bâche of 6 pouces, 36 pieds: 495; × 3/5 = 297 [units.py §9].

**(2.193) Bélidor's sum.** [comparison by this book]. 5165 + 297 = 5462 (printed); + 4000 = 9462 against the printed 9165. The printed 9165 is 5165 + 4000: the 297 is dropped. Excess 10 828 − 9165 = 1663 (printed); 10 828 − 9462 = 1366 [units.py §9]. E-line 12583.

**(2.194)** [comparison by this book]. 10 828/9165 = 1.18; 10 828/9462 = 1.14; both below 6/5 [units.py §9].

**(2.195)** [comparison by this book]. 168/48 = 3.5 against the side note "quatre fois" (art. 1321; E-line 12591) [units.py §9].

**(2.196) Bélidor's atmosphere.** [reconstruction by this book]. 2205 = 70 × 28/12 × σ gives σ = 13.5; at σ = 14 the column is 2286.7 livres [units.py §9].

**(2.197) Fresnes output.** [measured finding: second-hand]. 15 strokes a minute; art. 1320: "elle épuise une colonne d'eau de 15 toises de hauteur sur 7 pouces de diametre, ou 155 muids" an hour (IMG; E-line 12672). A column of 7 pouces, 15 toises a minute: 180.5 muids an hour; 25 pintes a stroke: 78.1 [units.py §9]. Uncertainty: method (d): 15 ± ½ strokes. G: art. 1322: the description departs "en quelques endroits" from the engine as built (E-line 12590). The muid of 8 cubic pieds = 288 pintes is the book's [assumption].

**(2.198) Coal.** [second-hand figure]. 155 × 24 = 3720 muids a day; "deux muids de charbon de terre, chacun contenant environ 14 pieds cubes" in 24 hours; 1860 muids of water raised 46 toises for a muid of coal [units.py §9]. E-line 12674, 12708.

**(2.199), (2.200)**: reserved.

**(2.201) Duty in English units.** [comparison by this book]. 3720 × 8 × 70 × 276 = 574 963 200 livre·pied a day; 1 livre·pied = 1.15012 lb·ft; 1 muid of coal = 13.62 Winchester bushels; per bushel: 24.28 million lb·ft [units.py §9]. G: each conversion is an [assumption]; the number is for the comparison in chapter 4 only.

**(2.202) to (2.219)**: reserved.

## 2.10 Blake, Fitz-Gerald, Smeaton, London 1751 to 1759 (block (2.220) to (2.259))

**(2.220) Blake's statement.** [historical claim]. F. Blake, *Phil. Trans.* 47 (1751), pp. 197 to 200, read 23 May 1751: cylinders of equal content and the same rarefaction have the same accelerating force; by Newton, *Principia* I Prop. 39, the times of descent are as the square root of the stroke; "the broader the better". No numbers (E-line 12883).

**(2.221)** [derivation inside the model]. Under a constant acceleration $a$: $t = \sqrt{2L/a}$.

**(2.222) Blake's result.** [derivation inside the model]. With $D^2L$ constant: $t_2/t_1 = D_1/D_2$, so the strokes in a given time are as $D$ [units.py §10, SymPy]. G: the accelerating force changes with the load, friction and steam supply; Blake's model has none of them.

**(2.223)**: reserved.

**(2.224) Fitz-Gerald, February 1757.** [measured finding]. *Phil. Trans.* 50, pp. 53 to 57: the York Buildings engine (boiler 15 ft); coals "between two and three" bushels less in 6 hours; "half a bushel in the hour less"; "about 1/6 more steam" in the small boiler (E-line 12885, 12894, 13078). ½ × 6 = 3 against "two and three"; ½ × 24 = 12 against the 8 a day of November 1757; 1 + 1/6 = 7/6 [units.py §10]. Uncertainty: method (a): 2 to 3 bushels in 6 hours. No strokes a minute and no cylinder size are printed.

**(2.225) The withdrawal.** [historical claim]. November 1757, pp. 370 to 374: "the error of the former" (p. 371; E-line 12893, 13082). The cause claimed in (2.224) is withdrawn by its author.

**(2.226) to (2.229)**: reserved.

**(2.230) Smeaton's definition.** [definition]. *Phil. Trans.* 51 (1759), p. 105: power is "the weight raised ... multiplied by the height to which it can be raised in a given time" (IMG; E-line 13384, 13385; the quote in full: E-line 12961).

**(2.231) The specimen.** [derivation inside the model]. pp. 110 to 113: 75 × 86 = 6450 inches a minute; 107.5 a second; 105.8 × 0.579 = 61.26 oz; 3.83 × 21 = 80.43; × 39½/12 = 264.7 lb a minute; × 15 = $\Pi_S$ = 3970; $E_S$ = 9.375 × 135 = 1266 [units.py §10]. E-lines 13397 to 13409.

**(2.232) The virtual head.** [derivation with data of other persons]. $h_v = v^2/2g$: 14.96 to 15.05 inches for $g$ = 32.2 to 32 ft/s²; $g$ is not printed [units.py §10].

**(2.233) Table I.**
- S: [comparison by this book].
- Criterion of this frame: a printed $\Pi_S$ or $E_S$ that differs from the product of its own row ($\Pi_S$ = col. 8 × col. 4; $E_S$ = col. 7 × col. 5 × 4.5) by more than 0.5 %.
- Result: 13 of 27 rows: 1, 3, 4, 6, 7, 11, 13, 16, 18, 19, 20, 21, 22. With the three ratio columns also checked at a tolerance of 0.05: 15 rows (add 8 and 10) [units.py §10].
- Uncertainty of the table: Smeaton's own, "the greatest being about 1-8th of the quantity in question" (p. 123, OCR; E-line 13410).
- Data: Table I, p. 115 (IMG; E-lines 13412 to 13443), typed into units.py §10.

**(2.234)** [comparison by this book]. p. 116 quotes the effect of No. 25 as 785; Table I prints 783; computed 783.2 [units.py §10].

**(2.235) The load of p. 166.** [derivation inside the model]. 130 × 11.3/20 = 73.45; × 17.52 = 1286.8 (printed 1287). The same page also prints "17,25", which gives 1267.0 [units.py §10]. E-line 13485.

**(2.236) "19 times".** [comparison by this book]. 1287 × 3 = 3861; 76 800 = 640 × 120; 76 800/3861 = 19.89, printed "19 times"; Smeaton then uses √ = 4,46 = √19.89, not √19 = 4.36 [units.py §10]. E-line 13485, 13486.

**(2.237) The hogshead.** [comparison by this book]. A hogshead "consisting of 63 ale gallons" at 282 cubic inches and 0.579 oz a cubic inch = 642.9 lb, against Smeaton's 640 [units.py §10]. G: the 282 cubic inches is not on Smeaton's page (E-line 13486; the quote: E-line 14666).

**(2.238) Man and horse.** [design figure]. A man: 640 lb × 10 ft a minute = 6400 lb·ft a minute; a horse: 5 men = 32 000 [units.py §10].

**(2.239) Griff in Smeaton's horses.** [comparison by this book]. 32 hundred × 112 lb × 6 ft × 16 strokes = 344 064 lb·ft a minute = 10.752 horses = 53.76 men [units.py §10]. G: Smeaton's paper does not name fire engines (E-line 12902); the comparison is the book's.

**(2.240) to (2.259)**: reserved.

# Part 3. The join table (frame, internal)

Rule (CH02-PLAN §10.3): the last paragraph of episode k and the first paragraph of episode k+1 share a named person, a dated document, or the vessel. Where the join is "two dates only", the text says so in those words. The vessel is the object of Part 1: a vessel with the weight of the atmosphere on one side and a gas or vapour made by fire on the other.

| Join | Last paragraph of episode k | First paragraph of episode k+1 | Kind |
|---|---|---|---|
| 2.1 → 2.2 | Huygens to Oldenburg, 11 July 1675: Papin goes to London (OC7; tie T1; E-line 13570) | 22 May 1679: Hooke introduces Papin to the Royal Society (Birch III pp. 485 to 486; chapter 1 §1.8); Birch IV p. 277, 2 April 1684: Papin curator at £30 a year (E-line 13577) | person (Papin) and dated document |
| 2.2 → 2.3 | Birch IV p. 553, 23 November 1687: £22 10s, Papin leaves (E-line 13579) | Papin 1688, sent from Marburg (*Acta Erud.* Sept. 1688 p. 497): "dum Cassellis nuper commorarer" (E-line 12004) | person and dated document |
| 2.3 → 2.4 | *Acta Erud.* Sept. 1688: the fifth of air, "subduplum" (2.40) | *Acta Erud.* Aug. 1690 p. 410: "in Actis Erud. anni 1688 mens. Septemb."; p. 414: "prout in *Actis Erud. A. 1688 mens. Sept.* fusius dictum est" (E-line 11960, 11997) | dated document (Papin cites his own paper) and the vessel |
| 2.4 → 2.5 | Papin to Kassel, March 1695; *Fasciculus* 1695 (p. 58 "duplicata"; p. 63, 15 s) | Savery's patent, 25 July 1698 | two dates only |
| 2.5 → 2.6 | Savery shows his model to the Royal Society, 14 June 1699 OS = 24 June NS (Phil. Trans. 21, Numb. 253, p. 228; E-line 12759) | Amontons read at the Académie, 20 June 1699 NS (margin p. 112), four days before | two dates only. No exchange is known. Bélidor (1739, p. 310) puts the two side by side: a judgement of 1739, not a tie |
| 2.6 → 2.7 | Amontons 1699; Amontons 1702 p. 155 (about a third) | Leibniz to Papin, 29 July 1698; Leibniz's letter of 6 January 1705 with Savery's figure (Papin 1707, preface; E-line 12134) | two dates only. 2.7 opens with a letter of 1698, before 2.6 (CH02-PLAN §10.4) |
| 2.7 → 2.8 | Papin's proposition to the Royal Society, 11 February 1708: "a patent to Esquire Savery, for an Engine he had invented for that purpose" (Gerland 1881 p. 386, letter 152, after the Royal Society Register vol. IX p. 108; the date and Register page are Gerland's; tie T12; E-line 13592, 13761) | Switzer 1729 p. 342: "I am well inform'd, that Mr. *Newcomen* was as early in his Invention, as Mr. *Savery* was in his", and came in "as a Partner" to the patent (IMG; E-line 12817) | person (Savery) and dated documents |
| 2.8 → 2.9 | Desaguliers 1744 p. 533: the bargain "to draw Water for Mr. *Back* of *Woolverhampton*" (E-line 12724) | Desaguliers 1744 p. 533: Beighton's steel-yard at Griff and Washington, about 1717 (E-line 12649) | dated document (one page, p. 533) and the vessel (Newcomen's cylinder) |
| 2.9 → 2.10 | York Buildings: Desaguliers p. 466, Savery's steam "eight or ten times stronger than common Air" (E-line 12719) | Fitz-Gerald, Feb. 1757: the York Buildings engine (E-line 12885); Blake 1751: the cylinder (the vessel) | the vessel (the cylinder: Blake) and a place (York Buildings: Fitz-Gerald). For a document shared by 2.9 and Blake: two dates only. Blake has no join to a person. Smeaton's join is a use of work: Desaguliers's man rating, Smeaton p. 166 (E-line 13485) |

Weak joins, stated as such in the text: 2.4 → 2.5, 2.5 → 2.6, 2.6 → 2.7 (two dates only); Blake (no person); Smeaton (use of work).

# Part 4. Changes to the plan, and why (frame, internal)

A page map wins over the plan. Each change names its source.

## 4.1 Changes of fact

1. **The 1688 reference in Papin 1690.** CH02-PLAN §10.3 has "de quo supra dictum est", p. 412. That phrase is not in the page map of 1690. The two references to 1688 are on p. 410 ("in Actis Erud. anni 1688 mens. Septemb.") and on p. 414 ("prout in *Actis Erud. A. 1688 mens. Sept.* fusius dictum est") (E-line 11960, 11997). The join 2.3 → 2.4 uses p. 410 and p. 414.
2. **Papin's 12 lb is on a round inch.** CH02-PLAN §2 says "the weight of the air on a square inch". Papin 1681 p. 3 prints "against a hole 1 inch over" (E-line 12046): a circle of 1 inch diameter. (2.21) uses the round inch.
3. **Beighton's fraction is 1/15.** REPORT 7.2 §5b quotes "about 1/14 of the Atmosphere". The main agent saw 1/15 on p. 534 (CH02-PLAN, top). The frame uses 1/15 (2.184). Plan §5 item 14 already lists the pair.
4. **"14 lb 13 drams" in plan §5 item 7.** The plan writes the sign ʒ as "drams" and pairs it with 1/15. The two readings of one sign give different results: with drams, 14 lb 13 dr = 14.0508 lb, so 1 lb = 1/14.05 of the atmosphere; with ounces, 14 lb 13 oz = 14.8125 lb, so 1/14.81, near the printed 1/15. The ounce reading also fits "10 ℔. 3 ʒ." for 282 cubic inches of water (10.1875 lb against 10.188 modern) [units.py §9]. The frame adopts the ounce and names the doubt (2.186).
5. **L-T13 marks 17 Feb. 1757 as "(OS)".** Britain changed to New Style in September 1752. Fitz-Gerald's dates of 1757 are New Style (LEDGER.md line 1857). The writer uses no "OS" for 1757 to 1759.
6. **Smeaton's Table I: "11 rows differ".** CH02-PLAN §1 and §5 item 13 say 11 rows; REPORT 7.3 flag 12 lists 1, 3, 6, 11, 12, 13, 18, 19, 20, 21, 22. That list has no fixed criterion: it marks P:E or ratio cells in rows 12 and 19, and it leaves out rows 4, 7 and 16, where the printed Effect is 1.11 %, 1.12 % and 1.16 % below the product of its own row. The frame fixes a criterion (2.233): a printed Power or Effect more than 0.5 % from its own product. By that criterion 13 rows differ: 1, 3, 4, 6, 7, 11, 13, 16, 18, 19, 20, 21, 22. With the ratio columns at a tolerance of 0.05: 15 rows (add 8, 10) [units.py §10].
7. **Papin's "eight times" (1681).** REPORT 7.1 and CH02-PLAN §1 give 8⅓ against the printed 8. The page map also has the outside air on the outer face of the valve. So 8⅓ is the excess above the outside air, and the inside pressure is 9⅓ airs. This is a new gap; (2.22) states both.
8. **Barney's numbers are handwriting.** The numbers 12, 10, 51 on the Science Museum Group copy are a manuscript note on key 56, not engraved (REPORT 7.2 flag 8; E-line 12688). (2.170) labels them [second-hand figure] and names Triewald 1734 p. 4 as the printed source.
9. **Beighton's 11-inch row.** Not in the plan. The printed 338 gallons a minute does not give the printed 369,33 hogsheads; 388 does (369.33 × 63/60 = 387.80). The frame reads 338 as a probable misprint (2.187).
10. **Beighton's pint.** Not in the plan. p. 536 prints the ale pint "38,2" cubic inches, but 282/8 = 35.25. The ratio on five pints is 2669.4 with 38.2 and 2892.8 with 35.25 (2.185). The frame uses the printed 38.2.
11. **Amontons's lieue.** REPORT 7.3 gives the lieue implied by the man's "¼ lieue" (43 200 pieds). The frame adds the two other implied values, 12 571 3/7 pieds (400 turns at the cell-middle diameter) and 13 500 pieds ("the sixth of a horse"), and shows that 43 200 is the outlier (2.116).
12. **Amontons's 11/14.** Plan §5 item 11 asks for "the torque of the water arc against his 11/14". The frame shows that 11/14 is exactly π/4 at π = 22/7 (the mean sine for weights equally spaced in height) and gives the other spacing, 2/π = 7/11, with 31.82 horses (2.119), (2.120).

13. **The cost sentence of the chapter question.** REPORT 7.2 says that no source gives water raised per unit of coal in English units (E-line 12708). Switzer 1729 p. 328 gives 1248 hogsheads in 24 hours for "a Bushel at most" of coal (E-line 12685), with no height on that page. The head therefore says "to a stated height" (Part 1, note 20-10).

## 4.2 Changes of form

14. **Status labels.** The plan uses labels of the step 6 agents ("use of work", "judgement in print", "tie"). The frame uses only the 16 labels of BRIEF rule 5, with a qualifier after a colon where needed, for example "[measured finding: words only]", "[measured finding: second-hand]".
15. **Notation.** Plan §10.5 writes $p$ "in the author's unit" and $P$ = W per time. The frame states $p$ in airs (rule 2 of the notation) and keeps the author's heights as $H$, $H_w$; it writes work per time $\dot W$, because P is a letter of Papin's figure (the valve P, 1681) and Smeaton's "Power" is the input, written $\Pi_S$, against his "Effect", $E_S$.
16. **Huygens's life dates** are not in the record of this chapter (LIVES.md covers 1671 to 1694). The head says so; it gives no dates for him.
17. **The two lemmas** go where they are first used: $(\Lambda)$ in 2.1, (2.3); the residual-air work in 2.3, (2.45). 2.3 applies (2.45) back to Huygens's sixth, (2.47), so no forward reference is needed.

## 4.3 Step 6 numbers checked again

units.py re-runs every number of the four reports that the frame uses (185 checks, PASS). Wrong or incomplete numbers of the reports:
- REPORT 7.2 §5b: "1/14" (page: 1/15). Item 3.
- REPORT 7.3 flag 12: the list of 11 rows (item 6).
- REPORT 7.1 P1707: "69.3 per cubic pied" agrees (69.32); "DD = 201.6" agrees. NN volume: units.py gives 4985.7 cubic pouces (the report gives no volume).
- REPORT 7.1 P1681: "total 8; exact 8⅓" is correct as the excess; the absolute 9⅓ is missing (item 7).
- All other recomputations of the reports that the frame uses agree with units.py to the printed digits: 0.4781 and the table at s = 0.5 to 0.75; 12.91 and 14.43 digiti; 2546.48; 64/16/48; 34.54; 3120, 41 160; 9428 4/7, 754 2/7, 13 200, 39 2/7, 234; 19.2; 11.19, 10, 11.98; 2669.4, 13 338.6; 10 828, 9462, 1366; 168/48; 3970, 1266; 1286.8, 19.89, 4.46, 642.9.

## 4.4 Records with no source, and doubts of reading

- No source: Huygens's life dates; the *Novellae Batavae* of May 1687 (not opened); the long hundred (not defined by Desaguliers); the lieue of Amontons; the semuncia in grana; Papin's pes and digitus; the Oxhufwud; the muid of water and the pinte of Bélidor (the book's 8 cubic pieds is from Huygens's note of April 1673, not from Bélidor); the gallon at Dudley Castle; Savery's "ten or twelve Horses" (OCR, page not identified); Smeaton's "1-8th" (p. 123, OCR).
- Page image against the record: Desaguliers p. 534 prints 1/15, the report 1/14 (item 3); Barney's numbers are handwriting (item 8).
- Doubts of reading: ʒ as ounce or dram (item 4); "perpend." in Barney's note; Huygens 1693 trial fractions (not legible); Papin 1681 Exp. I "6½ consumed" (partly legible); Papin 1707 AA "de 20. à 11. pouces" (OCR, not checked on the image).
