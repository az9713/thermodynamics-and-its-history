<!-- CH10-FRAME.md. Stage W1a, frame of chapter 10. Written 2026-12-12 by the frame agent. -->
<!-- Part 1 is book text (the chapter head, its notation and its notes). Parts 2 to 4 are the frame for the episode writers (internal). -->
<!-- Sources: CH10-PLAN.md; ch10/BRIEF.md; EVIDENCE.md Part 15 (from line 37230); LEDGER.md from line 10224; LIVES.md from line 2257; ch10/img/MANIFEST.md; ch09/CH09-FRAME.md and code/ch09/units.py (model of form); ch09/chapter09.md (join 0: the last paragraphs of 9.10, and the July 1822 paragraphs; read only); the symbol census of ch01 to ch09 (a search of the texts, by letter); the scripts of code/ch10/step6-checks/ and code/ch10/ch10_modern_masses.py. -->
<!-- code: code/ch10/units.py (prints PASS; 624 checks; run from ROOT with: python -X utf8 -I code/ch10/units.py; add -v to list every flag). Every number of this file that is not a printed number of a source comes from that script; the section is named as a code tag (an HTML comment with the path and the section) in Part 1 and as [units.py §n] in Parts 2 to 4. Sections: §0 dates, weekdays, intervals, ages, month-only ranges, July 1822; §1 to §9 the episodes 10.1 to 10.9. -->
<!-- Precision rule of this chapter (the lesson of chapters 6 to 9, with no exception): the bound of a computed number comes from the half-unit of EVERY printed input of the computation, never from the digits of the result and never from only some inputs. A count or a definition (a volume of 100 or 300 that the author sets) has half-width 0 and the script says so. A range over a premise is a "sensitivity" and never a "bound". The script derives the half-unit from the digits of each input string (function prec_all) and gives each comparison of a printed number with a computed number three flags: H = the print is inside the half-unit of its own last digit (a rounding of the computed value); U = inside one unit but outside the half-unit (a truncation or a near miss); D = the print is inside the data bound of the inputs. A comparison with none of the three is a real difference; the script counts it as a flag of its section. -->
<!-- Modern values: only the four conventional atomic weights of the IUPAC abridged table "Atomic Weights of the Elements 2023" (CIAAW, https://iupac.qmul.ac.uk/AtWt/, read 2026-12-12): H 1.0080(2), N 14.007(1), O 15.999(1), Cl 35.45(1). No other modern number is used. The formulae H2, O2, N2, Cl2 are modern knowledge and are not in any source of 1805 to 1826. -->
<!-- Images: no page image was opened by this frame. Every IMG or OCR label below is the label of the plan, the evidence file or the ledger row. Join 0 was read from the end of ch09/chapter09.md (it exists). Files of other chapters and shared files were not touched. -->

# Part 1. Chapter head (book text)

## Chapter 10. Volumes and molecules

**Years.** 1805 (the paper on the water ratio, read on Monday 21 January 1805, which is 1 pluviôse an XIII by the conversion of this book <!-- code: code/ch10/units.py §0 -->), 1807, 1808 (the memoir read on Saturday 31 December 1808), 1809 (the printing), 1810, 1811, 1812, 1813, 1814, 1819, 1821, 1822, 1826; also 1776 (the birth of Avogadro), 1778 (the birth of Gay-Lussac) and 1911 (a later historian). The memoir was read 1440 days after the paper of 1805 <!-- code: code/ch10/units.py §0 -->. The essay of Avogadro has a month and no day ("JUILLET an 1811"). Avogadro's third memoir was read on Wednesday 14 February 1821, which is 674 days after the Monday 12 April 1819 on which Dulong and Petit read a memoir of chapter 12 <!-- code: code/ch10/units.py §0 -->. The year 1819 is not the date of any paper of Avogadro that this chapter reads.[^100-1]

**Places.** Paris (the first class of the Institut; the Société philomathique, where the memoir was read; the Faculté des sciences; Gay-Lussac's lecture room and the arsenal); Arcueil, near Paris (the house of Berthollet, where a society met "tous les 15 jours" by the preface of its first volume); Manchester (Dalton, Part II of *A New System*, 1810); Vercelli (Avogadro, named there in 1809); Turin (the Academy, the University, the chair of 1820 and its suppression in 1822); London (Davy, Wollaston, Berzelius's visit of 1812); Stockholm (Berzelius). The pages give no place for the writing of the essay of 1811.[^100-2]

**Persons.**

- Core: Joseph-Louis Gay-Lussac (born 6 September 1778 at Saint-Léonard by Arago, 6 December by later texts; died Thursday 9 May 1850; 30 y 3 m 25 d old on 31 December 1808 from Arago's date, 30 y 0 m 25 d from the later one <!-- code: code/ch10/units.py §0 -->); Amedeo Avogadro (born Friday 9 August 1776 at Turin by the act "natus pridie", baptised 10 August; he gave 9 June himself; died Wednesday 9 July 1856, 79 y 11 m 0 d; type H, from a discourse of 1911 that prints seven documents <!-- code: code/ch10/units.py §0 -->).
- Supporting: André-Marie Ampère (born 20 January 1775; 38 y 10 m 3 d old on 23 November 1813); Claude-Louis Berthollet (born 9 December 1748; died Wednesday 6 November 1822 at 73 y 10 m 28 d); Jöns Jacob Berzelius (born 20 August 1779); Alexander von Humboldt (born 14 September 1769; 35 y 4 m 7 d old on 21 January 1805) <!-- code: code/ch10/units.py §0 -->.
- Minor: Giovanni Plana and Giuseppe Botto (named in the life of Avogadro; their birth dates are in two or three forms and are not used).
- Named, with no sheet of their own: John Dalton (the rejecting reader of 1810; core of chapter 9), Humphry Davy, Thomas Thomson, Jean-Claude Delamétherie (the editor), Louis-Jacques Thénard, Jean-Baptiste Biot, François Arago, Pierre Dulong and Alexis Petit (a date only; chapter 12), William Hyde Wollaston, Michael Faraday (as the writer of a journal), Georges Cuvier (a judgement), Jean Guareschi (type H, 1911). No other person is added.[^100-3]

### The question of the chapter

At the same temperature and pressure, do equal volumes of different gases contain the same number of molecules?

Dalton’s 1808 weights for gas particles depended on assumptions about how the particles combined (Chapter 9). Gas volumes offered another line of evidence. On 21 January 1805 Humboldt and Gay-Lussac read that 100 parts of oxygen take 199.89 parts of hydrogen, and they call this "à très-peu-près 200". On Saturday 31 December 1808 Gay-Lussac reads a memoir with 16 pairs of volumes; no sentence of it says that equal volumes hold equal numbers of molecules or atoms. In 1810 Dalton rejects the exactness of the rule and writes that the two hypotheses "would be the same" if equal volumes held equal numbers of atoms. In July 1811 Avogadro states that supposition as "l'hypothèse qui se présente la première", takes the masses of the molecules from the densities of gases (oxygen 15.074 and azote 13.238 on a unit of one molecule of hydrogen), and divides the molecule so that steam has twice the volume of oxygen. The chapter then follows what other persons wrote of it, to 1826. It shows the author's question in the author's words, what each page proves, and where it does not.[^100-4]

The chapter has nine episodes. Each adds one dated document and one counted or computed quantity, and says what stays open:

- 10.1: the paper of 21 January 1805 (100 : 199.89) and the memoir of 31 December 1808 (16 pairs: 10 with a whole-number ratio, 6 with a printed deviation); the printed list of 7 June 1809; no temperature, pressure or purity printed.
- 10.2: the society at Arcueil: three printed lists of members (9, 10 and 12 names; 7 names on all three) and Berthollet's letter of 28 September 1810; the volume that reaches Dalton and Berzelius.
- 10.3: Dalton's Part II (1810): the passage that names Gay-Lussac; the number 108.9 against 111.54; "1.97" against 199.89; Table 2 with 4 of 11 simple ratios exact.
- 10.4: Avogadro, July 1811: the hypothesis and the masses from densities (15.074; 13.238).
- 10.5: the same essay: the division of the molecule, the mass of water 8.537, the two misprints ("13 + 5", "92,02"), and the seven masses against the IUPAC table (3.89 to 5.03 per cent low).
- 10.6: Ampère's letter of 1814: a particle of at least four molecules, 23 polyhedra, and a footnote that names "Avogrado".
- 10.7: January and February 1814: Avogadro's second memoir (27 bodies; arsenic 89 against 84.35) and Berzelius's table with oxygen = 100 (six ratios to Avogadro from 0.992 to 1.263).
- 10.8: Wednesday 14 February 1821 and Wednesday 24 July 1822: a third memoir (1 / 0.0624 = 16.026) and the decree that suppresses a chair.
- 10.9: the later record, 1822 to 1911: nine sets of weights in three standards.

The chapter does not say "Avogadro's law" as the name of a text of 1811: the essay says "notre hypothèse", and the name is first met in a title of 1893, second hand. It does not say that Gay-Lussac "discovered that equal volumes hold equal numbers of molecules"; the memoir has no such sentence. It does not say that Dalton "answered" the memoir: Part II names the hypothesis of measures and cites no page of the memoir. It does not say that Avogadro "distinguished the atom from the molecule"; he uses three adjectives for the molecule and does not define them, and two editors read them in two ways. It does not say that the law was "ignored for fifty years"; it says "not noticed in the sources read" and lists what was read. It does not say that Avogadro "lost his chair for the rising of 1821"; the decree gives no reason. It does not say that Humboldt "brought Gay-Lussac the eudiometer and the law", that Avogadro "turned to physics at 24", that Berzelius met Gay-Lussac in 1813, or that Berthollet wrote the preface of the first volume of the Arcueil society. It makes no claim of priority between Ampère and Avogadro.[^100-5]

### Results that the chapter takes from outside

- **From chapter 9 (join 0).** The weights of 1808 are "not fixed" (the last paragraph of 9.10); Plate IV and the table of 1805 (the weights of oxygen 5.66, 6.5, 5.5, 6 and 7); Dalton's Part I, p. 213, which the footnote of p. 209 of the memoir cites; Dalton's journal of July 1822 (five dated entries, for 6, 7, 8, 14 and 15 July) and Gay-Lussac's announcement of Dalton at the Institut on Monday 8 July 1822; Thomson's letter to Dalton of 13 November 1809 and the volume of Arcueil that reached Dalton; Gay-Lussac's life to 1808. Chapter 10 does not prove these again.
- **From chapter 9, the meaning of $\mathcal P$.** Dalton's relative weight of the ultimate particle, with hydrogen = 1.
- **From chapter 8 and chapter 6.** Davy; Berthollet and the Statique chimique (1803) (chapter 6). Davy's *Elements* (1812) and his discourse (1826) are read in this chapter and are new.
- **From chapters 1, 4 and 5.** Boyle's and Mariotte's rule that the density of a gas is as its pressure (chapter 1); the force of steam and the symbol $p$ (chapter 4); the weight of a volume of air (chapter 5). The chapter uses them as given.
- **Not proved here: the modern proof of equal numbers.** The statement "equal volumes at equal $p$ and $t$ hold equal numbers of molecules" follows from a model of a gas in which the pressure is set by the molecules' mean energy of translation and in which that energy is the same for every gas at one temperature. No chapter number is fixed for that proof; the text writes "proved in a later chapter" and does not give a number. Within the chapter the statement is the supposition of Avogadro in 1811.
- **Not used:** chapter 11 (Avogadro's memoir of 1816 on the specific heat of compound gases: a title only), chapter 12 (Berzelius's reply to Dalton; Dulong and Petit, 12 April 1819: a date only), chapter 21 (Cannizzaro; the later use). One line each, at the end of 10.9.

### Results that the chapter proves

| No. | Result | Status | Episode |
|---|---|---|---|
| (10.1) to (10.39) | 199.1 and 199.89; the mean of 12 residues, 101.3667 against the print 101.3; the print "98.7" for 198.7; the 16 pairs (10, 6, 1, 1); the densities and compositions of pp. 252 and 253 with every input at its half-unit; Davy's weights converted (111.54 against 108.9); the sulphurous chain (95.02) | [measured finding, no uncertainty printed]; [regularity with no derivation]; [comparison by this book] | 10.1 |
| (10.60) to (10.74) | Three lists (9, 10, 12; 7 on all three); the intervals of the letters (156, 58, 214 days); the gift to Dalton (317 days after the reading) | [historical claim] | 10.2 |
| (10.90) to (10.119) | Dalton's Table 1 (16 rows; 12 flags of a fixed tolerance); the passage of pp. 555 to 559; 62.5; 125 against 120; 112; 1.97; Table 2 (4 of 11) | [model of the time, with a calculation]; [comparison by this book] | 10.3 |
| (10.140) to (10.169) | R1 in its smallest setting; R2: 15.074, 13.238, 14.156, 20.775, 33.74, 11.36 and more; the five flags of the essay | [model of the time]; [derivation with data of others]; [comparison by this book] | 10.4 |
| (10.190) to (10.219) | R3: 8.537, 8.119, 4.21267 / 2, 95.02 and 142.53, 1.272 against 1.278; the seven masses against the IUPAC table | [model of the time, with a calculation]; [comparison by this book] | 10.5 |
| (10.240) to (10.254) | Ampère's 23 forms and the counts of molecules; the potash numbers | [model of the time, with a calculation] | 10.6 |
| (10.270) to (10.309) | Avogadro 1814: 27 bodies, 3 flags; arsenic 89 against 84.354; Berzelius against Avogadro: six ratios | [derivation with a hypothetical gas]; [comparison by this book] | 10.7 |
| (10.330) to (10.354) | Avogadro 1821: 16.026; azote 13.9733 against 14.0734; sulphur 2.0144 against 2.0344; the dates and the chair | [model of the time]; [derivation with data of others]; [historical claim] | 10.8 |
| (10.370) to (10.389) | The nine sets in three standards; each against the IUPAC ratio; the dates | [comparison by this book]; [historical claim] | 10.9 |

### Units and scales of the time

The chapter keeps each author's unit. It prints the author's number first and the chapter's working after it. A conversion that the source does not print is the book's own and is marked [assumption]. Every conversion of this table is computed (code tag at each row, or <!-- code: code/ch10/units.py §0 to §9 -->) or is printed in the source to which it is attributed.

| Scale or unit | Author, place | What the source prints | Conversion used by the book |
|---|---|---|---|
| Parts of volume | Gay-Lussac 1805, 1808 | "100" of one gas to a number of the other: "199.89", "100 : 200" | $V$ as parts; no unit of volume; no temperature, pressure or purity is printed for the 16 pairs |
| Density with air = 1 | Gay-Lussac 1808, p. 252, from "Biot et Arago" | "1,10359" (oxygen), "0,96913" (azote), "0,07321" (hydrogen) | $\rho_X$ with air = 1; the unit of air is not a mass; five decimals are printed for the three gases and the half-unit of each is 0.000005 <!-- code: code/ch10/units.py §1 --> |
| Weight by 100 | Gay-Lussac 1808, p. 253 | "63,72", "46,757", "86,733" | per cent by weight; recomputed in §1 from the densities |
| Relative weight, hydrogen = 1 | Dalton 1810, Table 1 | "Hydrogen 1 ... Oxygen 7 ... Azote 5" | $\mathcal P$; one number for the atom; Table 1 also prints the weight of 100 cubic inches (grains), the specific gravity (air = 1), the diameter and the atoms in a volume |
| Mass of the molecule, one molecule of hydrogen = 1 | Avogadro 1811, 1814 | "15,074", "13,238", "8,537" | $m_X$ on this unit; the book writes "on the unit of one molecule of hydrogen" at each first use |
| Mass of the molecule, one molecule of oxygen = 1 | Avogadro 1821 | "0,0624" (hydrogen), "16,026" (oxygen on hydrogen), "13,9733" | 1 / 0.0624 = 16.026 <!-- code: code/ch10/units.py §8 --> |
| Volume of oxygen = 100 | Berzelius 1814 (Annals of Philosophy) | "I shall represent its volume by the number 100" | $m_X$ on this unit; rescaled to Avogadro's by the factor 100 / 15.074 = 6.6339 <!-- code: code/ch10/units.py §7 --> |
| Oxygen = 10 | Wollaston 1814 | "oxygen 10", hydrogen "1.32" | 10 / 1.32 = 7.576 and 10 / 1.327 = 7.536 as oxygen on hydrogen <!-- code: code/ch10/units.py §9 --> |
| Hydrogen = 1, oxygen 15 | Davy 1812 | "oxygen 15" | 15 against 15.074 <!-- code: code/ch10/units.py §7 --> |
| Republican calendar | Humboldt and Gay-Lussac 1805 | "1 pluviôse an XIII" | an XIII began 23 Sept. 1804; 1 pluviôse is 120 days later and is Monday 21 Jan. 1805 <!-- code: code/ch10/units.py §0 --> |
| Dates | | All dates New Style. Weekdays are computed. | |
| Modern reference | IUPAC 2023 | H 1.0080(2), N 14.007(1), O 15.999(1), Cl 35.45(1) | used only on a line marked [comparison by this book]; the four values and their intervals are the whole of the modern input |

### Notation of the chapter

**Rules.**

1. One symbol has one meaning in the chapter. An author's letter is shown once in the author's form with its page, then in the chapter form.
2. The chapter keeps these symbols with their meaning in earlier chapters: $p$ (a pressure; chapters 1, 4 and 9) and $t$ (a reading of temperature; chapters 3, 7 and 9). In this chapter $p$ and $t$ occur only in the supposition "at equal $p$ and $t$".
3. New in this chapter, and the whole of the closed list:
   - $V$: a volume, in parts of one gas to 100 of another; also a volume of one vessel in the proof of the supposition.
   - $\rho_X$: the density of the gas $X$, with air = 1. The letter $\rho$ is used for this and for nothing else. It replaces the letter $d$ of the author's text ("d" is not used: it is the letter of a distance and of a differential in earlier chapters).
   - $m_X$: the mass of one molecule of the gas $X$ on the unit named at each use (one molecule of hydrogen = 1, or one molecule of oxygen = 1, or oxygen = 100).
   - $n$: the number of molecules in the volume $V$ (the same $n$ for every gas under the supposition).
   - $X$, $A$, $B$: names of gases in a formula, as chapter 9 uses $A$ and $B$.
   - $\mathcal P$: Dalton's relative weight of the ultimate particle, hydrogen = 1. It keeps its meaning of chapter 9 and is used only for Dalton's numbers (10.3, 10.9).
4. $\mathcal P$ is the only calligraphic letter of this chapter, and no other calligraphic letter is used in it. Chapter 9 declares $\mathcal D$, $\mathcal H$, $\mathcal L$ and $\mathcal S$ and uses in its text $\mathcal A$, $\mathcal R$, $\mathcal K$, $\mathcal N$, $\mathcal U$ and $\mathcal Q$ as well; chapter 8 uses $\mathcal W$, $\mathcal T$ and $\mathcal B$; each is local to its chapter and is not kept here. The gases are named by words and by the letters $X$, $A$, $B$, not by the modern formulae H$_2$, O$_2$, N$_2$ and Cl$_2$. A formula appears only on a line marked [comparison by this book] and is said to be modern.
5. Gay-Lussac's ratios are written as pairs of whole numbers ("100 : 200"). The standard of each author is named at its first use (hydrogen = 1, oxygen = 100, oxygen = 10, oxygen = 1).
6. Every calculation of the chapter has its tag `<!-- code: code/ch10/units.py §n -->` beside the number.

**Symbols that were not kept.** The first list was $V$, $d$ (density), $m$ (the mass of a molecule) and $n$. The letter $d$ is a diameter in chapter 2 and is not used here. The density is $\rho_X$: in chapter 1 the letter $\rho$ is the density of the air and $\rho_{\rm Hg}$ the density of mercury, so the meaning "density" is kept. The letter $\rho$ has other local meanings in chapters 2 (a radius), 3, 6 and 9; this chapter does not use them. The letter $m$ always has the subscript of a gas. $T$ (chapter 4: the Fahrenheit reading of steam) is not used: a temperature appears only as $t$. A census of the calligraphic letters in the texts of chapters 1 to 9 gives: chapter 4, $\mathcal R$ once; chapter 8, $\mathcal W$, $\mathcal T$ and $\mathcal B$; chapter 9, fourteen letters ($\mathcal D$, $\mathcal S$, $\mathcal P$, $\mathcal N$, $\mathcal L$, $\mathcal H$, $\mathcal U$, $\mathcal A$, $\mathcal R$, $\mathcal K$, $\mathcal Q$, $\mathcal W$, $\mathcal T$, $\mathcal B$). The letter $\mathcal P$ of chapter 9 is the only one kept.

**Table of symbols.** Columns: chapter symbol | meaning | unit | author's form, with first use. "—" = the author has no symbol.

| Symbol | Meaning | Unit | Author's form (first use) |
|---|---|---|---|
| $V$ | a volume | parts of one gas to 100 of another | "100 parties" (Gay-Lussac 1808, p. 218) |
| $\rho_X$ | density of the gas $X$ | air = 1 | "la pesanteur spécifique", table of p. 252 ("1,10359" for oxygen) |
| $m_X$ | mass of one molecule of $X$ | one molecule of hydrogen = 1 (1811, 1814); of oxygen = 1 (1821) | "la masse des molécules" (Avogadro 1811, p. 59) |
| $n$ | number of molecules in $V$ | pure number | "nombres égaux de molécules" (Avogadro 1814, p. 131) |
| $p$, $t$ | pressure, temperature | | "pression et température" (Avogadro 1811, p. 59) |
| $\mathcal P$ | relative weight of the ultimate particle | hydrogen = 1 | "Hydrogen 1 ... Oxygen 7" (Dalton 1810, Table 1) |

### Values that conflict

Where the sources give different values, the text shows each value with its source and page. It chooses none silently. Where the book compares, it marks the comparison [comparison by this book]. The sizes are computed <!-- code: code/ch10/units.py §0 to §9 -->.

**Dates.**
- The memoir: "Lu à la Société Philomatique, le 31 décembre 1808" (the printed volume, p. 207; a Saturday; the body is the Société philomathique and not the Institut) against "31 décembre 1809" in the abstract of the Nouveau Bulletin (a number dated March 1809; the print is a misprint, since the date would lie after its own number) <!-- code: code/ch10/units.py §0 -->. The abstract is 60 to 90 days after the reading.
- Avogadro at Vercelli: 7 October 1809 (Saturday) or 7 November 1809 (Tuesday).
- Avogadro's birth: 9 August 1776 (the act "natus pridie", a Friday) against 9 June (his own word).
- Gay-Lussac's chair at the Faculté: 14 April 1809 (Friday), 11 May 1809 (Thursday) or 1808. Gay-Lussac's birth: 6 September 1778 (Sunday) or 6 December 1778 (Sunday). Plana's birth: 6 November, 8 November or 8 February 1781.
- The decree that suppresses four chairs: Wednesday 24 July 1822 (the audience "ieri" is Tuesday 23 July) against 31 July (the body of the discourse of 1911, also a Wednesday). The pension on leaving Vercelli: lire 300 (1819) against lire 600 (1822).
- The rising in Piedmont began on 8 March 1821 (Thursday) or 10 March (Saturday).
- Avogadro's second memoir: communicated in January 1814, printed in the number of February 1814 (a gap of 1 to 58 days). Ampère's letter: in the volume dated Saturday 30 April 1814, and undated itself. Ampère's election: November 1814, day not found, 185 to 214 days after 30 April 1814 <!-- code: code/ch10/units.py §0 -->.
- Dalton's visit to Paris: five dated entries (Saturday 6, Sunday 7, Monday 8, Sunday 14, Monday 15 July 1822). Chapter 9 prints Gay-Lussac in the entries of 8, 14 and 15 July and the dinner at Arcueil in the entry of 7 July; one earlier sheet of lives gives the triple 7, 8 and 14. Both triples are subsets of the five entries and differ by one day each way (15 against 7). This chapter takes chapter 9's reading (the page images of the journal were opened for chapter 9) and does not use the second triple <!-- code: code/ch10/units.py §0 -->.

**Numbers.**
- Water: 100 : 199.89 (the paper of 1805) and 100 : 200 (the memoir, "exact"); Dalton's own "1.97 hydrogen to 1 oxygen" (Part II, p. 559) is 1.5 per cent below 2 and the 1805 print is 0.055 per cent below 200 <!-- code: code/ch10/units.py §1 -->.
- Oxygen per 100 azote in nitrous gas: **108.9** (the memoir, p. 215), **111.54** (computed from Davy's 44.05 : 55.95 and the densities of p. 252; data bound 111.516 to 111.563) and **112** (Dalton, Part II; 112.00 with his own densities 1.10 and 0.97) <!-- code: code/ch10/units.py §1, §3 -->.
- The water of the table of p. 253: 86,733 : 13,267 is an oxygen to hydrogen ratio of 6.5375; the densities of p. 252 give 88.286 per cent oxygen and a ratio of 7.5372 <!-- code: code/ch10/units.py §1 -->.
- The mass of water: 8,537 (Avogadro, from 15,074 / 2 + 1); Dalton's 7.
- Ammonia: "13 + 5" (p. 64, as printed) against "13 + 3" (what the number 8,119 needs); (13,238 + 3) / 2 = 8.119 and (13,238 + 5) / 2 = 9.119 <!-- code: code/ch10/units.py §5 -->.
- Sulphur: "92,02" (p. 65 of the essay) against 95,02 (what 142,53 needs) <!-- code: code/ch10/units.py §4 -->.
- Arsenic: "environ 89" (Avogadro 1814) against 84.354 (computed from 58 : 42 and the mass of sulphur 30.542) and 88 (from Berzelius's 34.3) <!-- code: code/ch10/units.py §7 -->.
- Avogadro 1821: azote 13,9733 (printed) against 14.0734 (0.878161 × 16.026) and 14.0760 (0.96913 / 0.06885); sulphur 2,0144 against 2.0344 <!-- code: code/ch10/units.py §8 -->.
- The two figures of oxygen in the table of Avogadro: 15,074 (1811, 1814) and 16,026 (1821).
- Oxymuriatic gas: 2,468 (computed in the memoir, p. 226) against 2,470 (the measured density); the Nouveau Bulletin has oxymuriatic acid 2 : 1 where the memoir has 3 : 1.

**Words.** The memoir has "atôme" once, as Dalton's word. Avogadro writes "molécule" with three adjectives (intégrante, constituante, élémentaire); the editions of 1889 and 1893 read them in two ways. The essay does not have the words "atome" or "particule".

### Uncertainty: the method for each measured finding

The rule of this chapter is the rule of chapters 6 to 9 with no exception: a bound comes from the half-unit of the last printed digit of every printed input of the computation (never from the digits of the result, and never from only some of the inputs). A range over a premise (a split of the molecule assumed, a density assumed, a calculated number read as if it were measured) is a sensitivity and is called so. Gay-Lussac and Dalton print no uncertainty for any number of this chapter; every bound below is the book's. <!-- code: code/ch10/units.py §1 to §9 -->

| Finding | Raw data and their printed unit | Method | Bound |
|---|---|---|---|
| Mean of the 12 residues of the first set (10.1) | 12 numbers to 0.1 (half-unit 0.05 each) | all 12 at the half-unit | 101.3167 to 101.4167; the print 101.3 lies below it by 0.0167 (flag U) |
| 199.89 (10.1) | 199.1 (0.05) and 0.004 (0.0005) | both inputs | 199.749 to 200.050 (centre 199.8996); from the 12 raw residues and 0.004: 199.632 to 200.033 (centre 199.8327); 200 lies inside both |
| 108.9 against 111.54 (10.1) | 44.05, 55.95 (0.005); 1.10359, 0.96913 (0.000005) | all four | 111.516 to 111.563; 108.9 lies below it |
| 112 with Dalton's densities (10.3) | 44.05, 55.95 (0.005); 1.10, 0.97 (0.005) | all four | 110.900 to 113.118 (centre 112.004; half-width 1.11); 108.9 lies below it |
| 62.5 (10.3) | 120 (0.5); 75 and 100 are definitions | 120 | 62.24 to 62.76; 50 lies outside |
| 15.074 and 13.238 (10.4) | 1.10359, 0.96913, 0.07321 (0.000005) | all three | 15.074 and 13.238 inside the half-unit of their own digits (H) and inside the data bound (D); the computed 13.2377 |
| 8.537 for water (10.5) | 15.074 (0.0005) | the division | 8.537 (H and D). From the raw densities (0.07321, 1.10359): 8.5366 to 8.5377. A sensitivity (not a bound), because 0.625 is calculated from those densities and not measured: with the digits of 0.625 as printed, 8.5297 to 8.5445 |
| Seven masses against the IUPAC table (10.5) | each printed mass (0.0005 or 0.005) and H, N, O, Cl (their intervals) | all five | oxygen -5.028 (-5.056 to -5.000), azote -4.734 (-4.763 to -4.705), water -4.465 (-4.493 to -4.437), ammonia -3.893 (-3.921 to -3.866), nitrous gas -4.891 (-4.919 to -4.862), oxide of azote -4.841 (-4.868 to -4.813), oxymuriatic gas -4.062 (-4.123 to -4.002), all in per cent; the upper end of every bound lies below zero |
| Berzelius against Avogadro (10.7) | each pair of printed numbers and 15.074 | all three | hydrogen 1.00031 (1.00020 to 1.00042), carbon 0.99618 (0.99544 to 0.99692), sulphur 0.99204 (0.99196 to 0.99211), mercury 1.03139 (1.02994 to 1.03284), iron 0.98178 (0.98128 to 0.98228), phosphorus 1.26254 (1.2317 to 1.29496): 1 lies outside every bound |
| Avogadro 1821 (10.8) | 0.878161 and 16.026; 0.96913 and 0.06885; 32.603 and 16.026 | all inputs | azote 14.0734 (14.0730 to 14.0739), 14.0760 from the air density; sulphur 2.0344 (2.03429 to 2.03448); the printed 13.9733 and 2.0144 lie outside |
| Dalton and the others against the IUPAC ratio 15.872 (10.9) | the printed ratio (half-unit of its digits) and H, O (their intervals) | all three | Dalton 7: -55.9 per cent (-59.1 to -52.7); Davy 15: -5.49 (-8.67 to -2.32); Avogadro 1811: -5.03 (-5.06 to -5.00); Avogadro 1821: +0.97 (+0.941 to +1.000) |

### Numbering of the chapter

- Equations: `\tag{10.k}`. Each episode has a fixed block. A number in this table is fixed and is not moved. A reserved number of the block, or a letter after a fixed number (for example (10.31a)), is free for the author of that episode.
- Notes: [^10k-n] in episode 10.k (k = 1 to 9); [^100-n] in the chapter head (Part 1).
- Results of chapters 1 to 9 are cited as the texts of those chapters give them.

| Episode | Place, years | Block | Fixed numbers |
|---|---|---|---|
| 10.1 | Paris, 21 Jan. 1805 and 31 Dec. 1808 (the water ratio; the 16 pairs) | (10.1) to (10.59) | (10.1) to (10.39) |
| 10.2 | Arcueil, 1807 to 1811 (the society and the volumes) | (10.60) to (10.89) | (10.60) to (10.74) |
| 10.3 | Manchester, 1810 (Dalton's answer and 1.97) | (10.90) to (10.139) | (10.90) to (10.119) |
| 10.4 | Vercelli (place not printed), July 1811 (the hypothesis; the masses) | (10.140) to (10.189) | (10.140) to (10.169) |
| 10.5 | The same essay (the division; the misprints; the modern table) | (10.190) to (10.239) | (10.190) to (10.219) |
| 10.6 | Paris, 1813 to 1814 (Ampère) | (10.240) to (10.269) | (10.240) to (10.254) |
| 10.7 | Jan. and Feb. 1814 (Avogadro's second memoir; Berzelius) | (10.270) to (10.329) | (10.270) to (10.309) |
| 10.8 | Turin, 14 Feb. 1821 and 24 July 1822 | (10.330) to (10.369) | (10.330) to (10.354) |
| 10.9 | 1822 to 1911 (the later record; nine sets) | (10.370) to (10.409) | (10.370) to (10.389) |

<!-- Notes of Part 1 -->

[^100-1]: Humboldt and Gay-Lussac, "Expériences sur les moyens eudiométriques et sur la proportion des principes constituants de l'atmosphère", *Journal de physique* 60, p. 129 (read at the first class of the Institut on 1 pluviôse an XIII; IMG; 10:L-G10-5). Gay-Lussac, memoir of 1808, *Mémoires de physique et de chimie de la Société d'Arcueil* tome 2 (printed "M.DCCC.IX"), pp. 207 to 234, p. 207: "Lu à la Société Philomatique, le 31 décembre 1808" (IMG; 10:L-G10-1). Avogadro 1811, *Journal de physique* 73, pp. 58 to 76. Avogadro 1821, *Memorie della R. Accademia delle Scienze di Torino* 26, pp. 1 to 162, p. 1: "Lu à la séance du 14 février 1821" (IMG). Type D. Weekdays and intervals are computed <!-- code: code/ch10/units.py §0 -->.

[^100-2]: Berthollet to Berzelius, "Arcueil près de Paris, ou Paris rue d'Enfer n:o 37. 28 7bre 1810": the society "se réunit chez moi à Arcueil" (*Jac. Berzelius Bref* 1:1, p. 9; IMG; 10:L-V10-23). The preface of the first volume, signed "Arcueil, 9 juillet 1807": the society meets "tous les 15 jours" (IMG). Avogadro's place of writing is not printed (10:L-A10-1, L-A10-2).

[^100-3]: 10:L-V10-1 to L-V10-26 and the tie events E1 and E40 to E62 of the lives sheet. The lives of Avogadro (31 events) and Ampère (19) rest on a discourse of 1911 and on one set of letters; the lives of Gay-Lussac to 1808 are in chapter 9. Birth dates of Humboldt, Ampère, Berthollet, Berzelius and Plana are from the sheets, type H or SEC, and are not tested by an act.

[^100-4]: Avogadro 1811, p. 58: "l'hypothèse qui se présente la première ... et qui paroît même la seule admissible" (IMG). Dalton, *A New System* Part II (1810), p. 556: Gay-Lussac's "notion of measures is analogous to mine of atoms; and if it could be proved that all elastic fluids have the same number of atoms in the same volume ... the two hypotheses would be the same" (IMG). Humboldt and Gay-Lussac 1805: "à très-peu-près 200" (pp. 146 to 148).

[^100-5]: The memoir, pp. 207 to 234, and the abstract in the Nouveau Bulletin des sciences N°. 18 (March 1809, pp. 298 to 301): no sentence of either says that equal volumes hold equal numbers of molecules or atoms (a search of the pages read; IMG for the memoir). Avogadro 1811, p. 76: "notre hypothèse". The name "Avogadro's law" is first met in Nernst's title of 1893 (second hand). Cuvier's report after 6 November 1822 names Proust, Dalton, Wollaston and Gay-Lussac and not Avogadro (OCR). Davy's discourse of 30 November 1826 gives "the practical part" to Wollaston and "the atomic or hypothetical part" to Dalton and names neither Avogadro nor Ampère (OCR).

---

# Part 2. The equation blocks of each episode (frame, internal)

Each item has up to six parts: **S** the statement with its status label; **O** the original form with the page; **C** the form in chapter symbols; **D** the data the proof needs; **G** the gaps to name; and the tag `[units.py §n]`. "units.py §n" is the section of `code/ch10/units.py` that fixes the number (§0 dates, weekdays, intervals, ages, month-only ranges, July 1822; §1 to §9 the episodes 10.1 to 10.9). A writer copies the numbers from here and puts `<!-- code: code/ch10/units.py §n -->` next to each. "Reserved" numbers are free for the writer of that episode. Each episode has the three parts of design 3.4: Situation, Work, Consequence.

Rule for the layers of a proof: Layer 1 is the original argument, with page numbers and each gap named "Gap: ...". Layer 2 is the modern proof, written only where Layer 1 has a gap. The phrases "it can be shown" and "obviously" are not used. Where an author prints no uncertainty (none of Gay-Lussac, Dalton, Avogadro, Ampère or Berzelius prints one for a number of this chapter), the writer prints the method and the bound of Part 1 as "[measured finding]" item 4. A bound comes from the half-unit of every printed input (Part 1, uncertainty table). A range over a premise is a sensitivity and the text calls it so.

**Status of every label of a page.** "IMG" = a page image seen by an agent of step 6 or by the plan writer; "OCR" = text only; "REC" = a catalogue record. A writer does not print a quotation marked OCR as a page-checked quotation and marks it "(OCR; page image not seen)" in the note. The long s of the print is not copied. The mark of each quotation is the one that the ledger row, the lives sheet, the evidence file or the plan gives. The "13 + 5" of p. 64 of the essay was not re-read on the image by the plan writer: the writer says so.

**Symbols in a block.** Only the closed list of Part 1: $V$, $\rho_X$, $m_X$, $n$, $p$, $t$, $X$, $A$, $B$ and (for Dalton's numbers only) $\mathcal P$. No other calligraphic letter. The modern formulae H$_2$, O$_2$, N$_2$, Cl$_2$ appear only on a line marked [comparison by this book].

**What this frame does not decide.** The day of the essay of July 1811; the day of Ampère's letter and of his election; the date of Cuvier's report; the cause of the number 108.9; whether Berzelius used Avogadro's numbers; Gay-Lussac's reply to Dalton (not found). A writer prints each as open (Part 4.6).

---

## 10.1 Paris, 21 January 1805 and Saturday 31 December 1808. From 199.89 to sixteen pairs (block (10.1) to (10.59))

**Situation (first paragraph).** Join 0 (Part 3): one date (31 Dec. 1808), one person (Gay-Lussac), one object (p. 213 of Dalton's Part I). Persons: Gay-Lussac (core), Humboldt (supporting), Berthollet and Dalton (named in the memoir). Humboldt and Gay-Lussac read their paper on the water ratio at the first class of the Institut on 1 pluviôse an XIII = Monday 21 Jan. 1805 (Journal de physique 60, p. 129, IMG; 10:L-G10-5) [units.py §0]. Gay-Lussac was 26 y 4 m 15 d old by Arago's birth date (26 y 1 m 15 d by the later one) and Humboldt 35 y 4 m 7 d [units.py §0]. Ties: Arago (R, 1852) puts the first meeting in the drawing-room at Arcueil, with Gay-Lussac's "severe criticism" of Humboldt's eudiometry (E49); Humboldt's letter of Monday 28 Oct. 1805 from Heilbronn: "accompanied by my friend M. Gay-Lussac" (E48; OCR), which is 280 days after the reading [units.py §0]. The story "Humboldt brought Gay-Lussac the eudiometer and the law" is not supported.

**(10.1) The residues of 1805.** [measured finding] S: after the spark, 100 of oxygen and 300 of hydrogen leave 12 residues: 100.8, 101.4, 100.5, 101.0, 101.0, 101.7, 102.0, 101.5, 102.0, 102.0, 101.0, 101.5 (sum 1216.4; mean 101.3667); the page prints 101.3. O: p. 146. D: each residue printed to 0.1 (half-unit 0.05). Bound: 101.3167 to 101.4167; the print lies below the bound (U) [units.py §1]. G: the page does not say how the mean was taken; no uncertainty is printed.

**(10.2) The hydrogen for 100 of oxygen.** [measured finding] S: 99.6 of oxygen absorbed 199.1 of hydrogen, and 199.1 = 400 - 101.3 - 99.6 (H and D); with the impurity 0.004 the ratio is 199.1 / 0.996 = 199.8996, printed 199.89 (U and D). Bound from the printed inputs 199.749 to 200.050; from the 12 raw residues and 0.004, centre 199.8327, bound 199.632 to 200.033. 200 lies inside both; 199.89 lies below 200 by 0.055 per cent [units.py §1]. G: the impurity (0.004), the nitrogen (0.006) and 0.0035 on the oxygen of air are on pp. 147 to 148 (OCR); no general rule: 0 hits of "rapports simples" in the paper.

**(10.3) The print "98.7".** [comparison by this book] S: the page prints 98.7 where the hydrogen for 100 of oxygen is 198.7 (the leading 1 is missing in the print; IMG). The computed need is 198.633 (bound 198.583 to 198.683; U). The OCR "14,358" for the water weight is wrong; the image reads 14,338 [units.py §1].

**(10.4) The second set.** [measured finding] S: 200 of oxygen and 200 of hydrogen: 12 residues with sum 1220.8, mean 101.7333, printed 101.7 (H and D); absorption 400 - 101.7 = 298.3; oxygen 98.3 [units.py §1].

**(10.5) The weights of water.** [measured finding] S: 85.662 : 14.338 (oxygen to hydrogen 5.974) becomes 87.41 : 12.59 (6.943) after the correction for water vapour (p. 149). Each pair sums to 100. The oxygen share rises by 1.748 points, which is 2.04 per cent of 85.662 [units.py §1].

**(10.6) The statements of the rule.** [regularity with no derivation] S: "rapports très-simples" (p. 208), "de 1 à 1, de 1 à 2, ou de 1 à 3" (p. 218), "1 ou 2 ou au plus 3" (p. 233) (IMG). G: no sentence says that equal volumes hold equal numbers of molecules or atoms. No temperature, pressure or purity is printed for any of the 16 pairs.

**(10.7) The 16 pairs.** [regularity with no derivation; comparison by this book] S: counts of this book: 10 pairs have a whole-number ratio (rows 1 to 6 and 10 to 13), 6 have a printed deviation (rows 7, 8, 9, 12, 14, 15), row 12 is in both lists, row 16 (100 : 250) is in neither: 10 + 6 - 1 + 1 = 16. The step 6 count "about 12 and 6" is not reproduced (Part 4.2). Deviations from the nearest simple ratio: row 7, 49.5 against 1/2, -1.0 per cent; row 8, 108.9 against 1, +8.9; row 9, 204.7 against 2, +2.35; row 12, 103.2 against 100 per 300, +3.2; row 14, 93 against 100, -7.0; row 15, 97.5 against 100, -2.5. In none of the six rows does the simple ratio lie inside the half-unit box of the two printed numbers. Row 16: 2.5 lies 25.0 per cent above 2 and 16.7 per cent below 3 [units.py §1]. D: the rows are in LEDGER.md, the table of every datum (from line 11178). G: the names of the pairs of rows 1 to 6 and 10 to 16 are in that table and are not repeated here.

**(10.8) The densities of p. 252, air = 1.** [derivation with data of others] S: the measured densities are those of Biot and Arago (hydrogen "Biot et Arago"); five columns are calculated in the table, not measured. Recomputed with every input at its half-unit: oxide of azote, azote + oxygen / 2 = 1.52092 (H and D); nitrous gas (azote + oxygen) / 2 = 1.03636 (H and D); ammonia (3 hydrogen + azote) / 2 = 0.59438 (H and D); steam hydrogen + oxygen / 2 = 0.625 (H and D); oxymuriatic gas (3 muriatic + oxygen) / 2 = 2.468 (U; bound 2.46805 to 2.46955, so the print lies just below the bound); carbonic oxide carbonic acid - oxygen / 2 = 0.96782 (D only; the text prints 0.9678, H and D). Measured against calculated: Cruickshanks's 0.9569 against 0.96782, -1.13 per cent; 1.038 against 1.03636, +0.16; 0.59669 against 0.59438, +0.39; 2.470 against 2.468, +0.08; Davy's 1.61414 against 1.52092, +6.13 [units.py §1]. G: the pressure and temperature of the table are not printed.

**(10.9) The compositions of p. 253.** [derivation with data of others] S: the per-cent weights recomputed from the densities with every input at its half-unit: oxide of azote 63.72 (H); nitrous gas 46.757 (U); nitric acid 30.512 (U); nitrous acid gas 34.507 (U); ammonia 81.525 (U and D); carbonic acid 72.624 (H and D); carbonic oxide 57.01 (H); SO3 57.984 (U and D); SO2 47.917 (H and D); oxymuriatic 22.35 (H and D); 77.08 + 22.92 = 100. The one real difference of the table: **water 86.733** against the 88.286 per cent that the densities give; as an oxygen to hydrogen ratio the table gives 6.5375 and the densities 7.5372 [units.py §1]. G: the printed 86,733 is the one number of the table that the densities of p. 252 do not give within the bounds.

**(10.10) Davy's weights as volumes.** [comparison by this book] S: Davy's 44.05 N : 55.95 O, converted with the densities of p. 252, gives 111.539 of oxygen per 100 of azote (bound 111.516 to 111.563); the memoir prints 108.9 and Dalton prints 112 (112.00 with his own densities 1.10 and 0.97; bound 110.900 to 113.118). 108.9 lies below both bounds. The density ratio that 108.9 would need is 1.1664; the table gives 1.1387. Davy's 63.30 N : 36.70 O gives 50.91 (printed 49.5), and 29.50 : 70.50 gives 209.87 (printed 204.7): three real differences of the same kind. The oxymuriatic number 103.2 (22.92 : 77.08 with 300 HCl) computes to 103.30 (bound 103.234 to 103.374) and is a fourth. A sensitivity (premise: the muriatic gas holds three quarters of its weight of gas): 77.48 [units.py §1]. G: the cause of 108.9 is not found (10:L-G10-9); the book prints both numbers and does not correct either.

**(10.11) The sulphurous chain, pp. 220 to 222.** [derivation with data of others] S: 2 × 2.265 + 1.10359 = 5.63359 (H and D); oxygen per 100 of sulphur 100 × 1.10359 / (2.265 - 1.10359) = 95.0216, printed 95.02 (H and D); 138 × 2/3 = 92 and 114 × 2/3 = 76; with 92 the density of the acid would be 2.30314 [units.py §1].

**(10.12) The fixed-tolerance count.** [comparison by this book] S: the original script of the memoir flags 11 of its lines at fixed tolerances (oxymuriatic gas 2.468; carbonic oxide 0.96782; nitrogen per cent of nitrous gas 46.757, of nitric acid 30.512, of nitrous acid gas 34.507 and of ammonia 81.525; oxygen per cent of water 86.733 and of SO3 57.984; the corrected oxymuriatic 22.35; ammonium muriate 38.35; and O per 300 of HCl 103.2) and 2 printed statements (the densities of p. 215; the mercury of p. 230, where 12.02 is computed and the unit of 8,20 is not defined). The new method of Part 1 finds 5 real differences in section 1 (water 86.733; 108.9; 49.5; 204.7; 103.2) [units.py §1]. The two counts answer different questions and the text does not merge them.

**(10.13) The abstract.** [historical claim] S: the Nouveau Bulletin N°. 18 (March 1809, pp. 298 to 301) prints "31 décembre 1809", which would lie after its own number; it is 60 to 90 days after 31 Dec. 1808. It has no Dalton, and gives oxymuriatic acid 2 : 1 where the memoir has 3 : 1 (10:L-G10-13). 1 / 0.9569 = 1.045 and 1 / 0.9678 = 1.033 against the Bulletin's 1 : 1.054; 1.929 + 0.55180 = 2.4808 for its 2,480 (an inference: Kirwan's density 1.929 is an assumption) [units.py §0, §1].

**(10.14) Dates and intervals.** [historical claim] S: Monday 21 Jan. 1805 to Saturday 31 Dec. 1808: 1440 days; the preface of Thursday 9 July 1807 to the memoir: 541 days; to the list of Wednesday 7 June 1809: 699 days; the memoir to the list of 7 June 1809: 158 days; the memoir to Monday 27 Feb. 1809 (Thénard and Gay-Lussac at the Institut on muriatic acid): 58 days; 27 Feb. to 7 June 1809: 100 days. Gay-Lussac was 30 y 3 m 25 d old on 31 Dec. 1808 (30 y 0 m 25 d by the later date); Dalton 42 y 3 m 26 d [units.py §0]. The note of p. 217 on the water in muriatic gas ("depuis la lecture") is in the first printing.

**(10.15) to (10.39): reserved.**

**Proofs to write (10.1).** The mean of 12 residues; the chain 199.1 / 0.996; the bound of both; the recomputation of the 5 densities and 12 compositions with prec_all; the conversion of Davy's weights. Layer 1: Gay-Lussac's own arithmetic on pp. 215 to 222. Layer 2: none (arithmetic on printed numbers).

**Measured findings (four items each).** The water ratio 1805: eudiometer; impurity 0.004, nitrogen 0.006, 0.0035 on the oxygen of air; no uncertainty printed; bound (10.2). The 16 pairs 1808: no uncertainty printed; no temperature, pressure or purity; the book's bound is none, and the text says so.

**Ties used.** E48 (Humboldt and Gay-Lussac, 28 Oct. 1805), E49 (at Arcueil; told by Arago, R), E50 and E51 (Humboldt with Berthollet and Biot: co-membership). **Not found:** Annales de chimie tome 53 (1805; Dalton cites it); the Saturday habit of the Société philomathique; the cause of 108.9.

**Consequence (last paragraph).** The memoir names Dalton (pp. 209, 210 and 231; "atôme" once, as Dalton's word) and Berthollet ("l'a déjà fortement combattue", pp. 209 to 210). 10.2 follows the printed volume.

**Notes.** [^101-n]. Rows 10:L-G10-1 to L-G10-16 and the table of every datum.

---

## 10.2 Arcueil, 1807 to 1811. The society and the volumes (block (10.60) to (10.89))

**Situation (first paragraph).** Join 1: the printed memoir (10.1) is in the second volume of a society. Persons: Berthollet and Gay-Lussac (the tie); Berzelius (supporting); Dalton (named; E12, E60); Thomson (named; D36); Humboldt, Laplace, Biot, Thénard, Malus, Decandolle, Collet-Descostils, A.-B. Berthollet.

**(10.60) Three lists.** [historical claim] S: the lists of members: 9 names (1807, IMG), 10 names (7 June 1809, IMG), 12 names (1817, OCR). Seven names are on all three (including Gay-Lussac and Berthollet). On the list of 1809 and not on that of 1817: A.-B. Berthollet, Collet-Descostils, Malus; on the list of 1817 and not on that of 1809: Arago, Bérard, Chaptal, Dulong, Poisson. 10 - 3 + 5 = 12. Ampère, Avogadro, Plana, Botto and Dalton are on none of the three [units.py §2]. G: a list is a list of members of a society; it does not say who was at which meeting.

**(10.61) The preface.** [historical claim] S: signed "Arcueil, 9 juillet 1807" (Thursday): the society meets "tous les 15 jours". The preface is 541 days before the memoir and 699 days before the list of 7 June 1809 [units.py §0]. A meeting every 15 days gives 24.33 meetings in 365 days (a count of this book; no meeting date is known) [units.py §2].

**(10.62) The letters of Berthollet and Berzelius.** [historical claim] S: Berthollet to Berzelius on Monday 26 Feb. 1810; Berzelius to Berthollet on Wednesday 1 Aug. 1810 (156 days later); Berthollet's answer of Friday 28 Sept. 1810 (58 days after the second, 214 days after the first): "les deux premiers volumes des mémoires d'une Société qui se réunit chez moi à Arcueil" (IMG; 10:L-V10-23). Berthollet was 61 y 9 m 19 d old and Berzelius 31 y 1 m 8 d [units.py §0, §2]. Early 1811 (the editor's date): Berzelius's thanks, "les déterminations de plusieurs combinaisons de substances gazeuses faites par M. Gay-Lussac m'ont aidé considérablement" (IMG; 10:L-V10-24; use of work). 28 Sept. 1810 is 146 days before Davy's reading of Thursday 21 Feb. 1811 (10.5) [units.py §0].

**(10.63) The volume reaches Dalton.** [historical claim] S: the same gift reached Dalton in autumn 1809 (the day is not found); Thomson to Dalton on Monday 13 Nov. 1809: "The most important paper respecting your atomic theory is by Gay-Lussac"; 13 Nov. is 159 days after the list of 7 June 1809 and 317 days after 31 Dec. 1808; Dalton to his brother on Monday 11 Dec. 1809 is 28 days after Thomson's letter [units.py §0, §2]. Dalton's footnote (Part II, p. 353) names the volume and Berthollet's paper and not the giver (10:L-G10-11). The memoir has "très-favorables à cette théorie" (p. 231) and "n'est pas entièrement exacte" (p. 210). Berthollet's own Introduction to the French Thomson (1809, OCR) has "attention circonspecte" and no statement on volumes: the memoir describes him as more hostile than his own text is (10:L-G10-14).

**(10.64) to (10.74): reserved.**

**Proofs to write.** None with a calculation: counts and intervals.

**Ties used.** E1 (Gay-Lussac and Berthollet: the place, type D; "friends" is type R, Arago 1852 and Cuvier 1824), E52 (Berthollet and Berzelius, five letters 1810 to 1812; IMG for four), E52b (use of work), E60 (Thomson and Dalton). **Not found:** any letter between Gay-Lussac and Berthollet, 1807 to 1810; Berzelius's own letters to Gay-Lussac; the later letters of Berthollet and Berzelius, 1812 to 1822; a plate of the Arcueil volumes; Berthollet's house.

**Consequence (last paragraph).** 10.3 is Dalton's answer in print.

**Notes.** [^102-n]. Rows 10:L-V10-1 to L-V10-4, L-V10-23, L-V10-24, 10:L-G10-11, L-G10-14.

---

## 10.3 Manchester, 1810. Dalton's answer and the number 1.97 (block (10.90) to (10.139))

**Situation (first paragraph).** Join 2. Persons: Dalton (the rejecting reader), Gay-Lussac (named), Davy (numbers), Henry (the dedication of Part II to Davy and Henry; 10:L-G10-6). A New System Part II, title page 1810, preface Nov. 1810 (OCR), which is 34 to 63 days after 28 Sept. 1810 [units.py §0]. The appendix pp. 555 to 559 was written before it.

**(10.90) Table 1 (p. 560).** [model of the time, with a calculation] S: 16 rows with the atom weight $\mathcal P$, the weight of 100 cubic inches in grains, the specific gravity (air = 1), the diameter and the atoms in a given volume (hydrogen: 1, 2.5, .08, 1.000, 1000; oxygen: 7, 34, 1.10, .794, 2000; azote 5, 30.2, .97, .747, 2400). The fixed-tolerance script flags 12 of its checks: the weight of 100 cubic inches of muriatic acid; the diameter of muriatic acid; the atoms of ammonia; the atoms of sulphurous acid; the compositions of nitrous oxide (by volume), nitric acid (by atoms), oxymuriatic acid (by volume), sulphuric acid (by volume), olefiant gas (by atoms), carbonic oxide (by atoms), muriate of ammonia (by volume); and Davy's conversion 108.9 [units.py §3]. G: Dalton prints the table without the working.

**(10.91) The passage of pp. 555 to 559.** [historical claim; model of the time] S: 85.7 + 14.3 = 100 and 87.4 + 12.6 = 100; 87.4 / 12.6 = 6.94 ("nearly 7 to 1") and 2 × 87.4 / 12.6 = 13.87 ("nearly 14 times"); 85 / 15 = 5 2/3 and 2 × 85 / 15 = 11 1/3; the atoms of Table 1 per volume, oxygen to hydrogen 2000 : 1000 = 2 [units.py §3]. The sentence "notion of measures is analogous to mine of atoms; and if it could be proved ... the two hypotheses would be the same" (p. 556, IMG): the link to atoms is made by Dalton, as a condition. He says Gay-Lussac "could not but see (page 188, Part 1.)" that he had held and dropped a similar hypothesis; the page (188) and p. 71 of Part I are OCR (10:L-G10-16).

**(10.92) The ammonia step.** [model of the time, with a calculation] S: 100 of ammonia = 150 of hydrogen need 75 of oxygen; per 100 of nitrous gas with Henry's 120 the figure is 100 × 75 / 120 = 62.5 (bound 62.24 to 62.76; 50 lies outside); 250 hydrogen need 125 oxygen against 120, a difference of 5, which is 4.0 per cent of 125 [units.py §3].

**(10.93) 112 and 108.9.** [comparison by this book] S: 112 with Dalton's densities (centre 112.004; bound 110.900 to 113.118; half-width 1.11); with the memoir's densities 111.539 (bound 111.516 to 111.563); 108.9 lies below both. Dalton's 112 is 12 per cent above 100 (the book's reading of his remark that Davy has overrated the oxygen) [units.py §1, §3]. The cause of 108.9 is not found.

**(10.94) 1.97.** [comparison by this book] S: "the most exact experiments I have ever made gave 1.97 hydrogen to 1 oxygen" (p. 559) is 1.5 per cent below 2 (1.97 ± 0.005, that is 196.5 to 197.5 per 100 of oxygen, below both chains of 10.1: 199.75 and 199.63); the 1805 paper, which Dalton calls "perfectly satisfactory" (p. 275, IMG), has 199.89, which is 0.055 per cent below 200. The ratio of the two deviations is 27.3 [units.py §1]. G: Dalton's experiments are not printed.

**(10.95) Table 2 (p. 560).** [model of the time] S: 11 pairs of measures; 4 have an exact ratio from 1 to 3 (water 1 : 2; oxymuriatic 1 : 3; sulphuric 1 : 2; muriate of ammonia 1 : 1); 7 do not [units.py §3].

**(10.96) to (10.119): reserved.**

**Proofs to write.** The passage's arithmetic with bounds (10.92, 10.93). Layer 1: Dalton's nine stages. Layer 2: none.

**Ties used.** E60 (Thomson and Dalton), E12 (the gift). Judgements in print, not ties: Dalton on Gay-Lussac (1810). **Not found:** Gay-Lussac's reply in print (Part II appendix, Alembic extract, Arcueil tome 3 searched); any text of Dalton that cites a page of the memoir.

**Consequence (last paragraph).** Two judgements in print in two directions and no act of one man toward the other (Part 4.2 item 6). Avogadro 1821 (p. 6): Dalton "ne paraît faire aucun cas du principe" (10:L-R10-31).

**Notes.** [^103-n]. Rows 10:L-G10-6 to L-G10-10.

---

## 10.4 July 1811. The hypothesis and the masses (block (10.140) to (10.189))

**Situation (first paragraph).** Join 3. Persons: Avogadro (core); Gay-Lussac, Dalton (named); Delamétherie (the journal). *Journal de physique* tome 73, number "JUILLET an 1811", pp. 58 to 76. Month only: no day, place or addressee is printed (10:L-A10-1, L-A10-2). Avogadro was 34 y 10 m 22 d old on 1 July and 34 y 11 m 22 d on 31 July; the essay is 130 to 160 days after Davy's reading of 21 Feb. 1811 and 276 to 306 days after 28 Sept. 1810 [units.py §0]. No age or interval to the day is printed.

**(10.140) R1: the hypothesis.** [model of the time] S: first sentence: "M. Gay-Lussac a fait voir dans un Mémoire intéressant (*Mémoires de la Société d'Arcueil*, tome II) ..." (10:L-A10-3). The hypothesis is on p. 58 ("l'hypothèse qui se présente la première ... et qui paroît même la seule admissible"; IMG; "pression et température" come at p. 59). Layer 1 in eight stages (the essay's argument: simplicity, a picture of the caloric); Gaps named by the evidence: the whole-number step; arguments of simplicity; the "mixed" hypothesis admitted; "molécules intégrantes" undefined at p. 58; no condition on the gas. Layer 2 (modern, assumed): $n$ molecules in the volume $V$ of a gas $A$ at $p$ and $t$, and $n$ in $V$ of a gas $B$ at the same $p$ and $t$: the mass of the volume of $A$ is $n m_A$ and of $B$ is $n m_B$, so the ratio of the masses of two equal volumes is $m_A / m_B$, and the ratio of the densities $\rho_A / \rho_B$ is the same [units.py §4: SymPy]. The equality of $n$ itself is an assumption in Layer 1; in the modern model it follows from the statement that the pressure is two thirds of the number of molecules per unit volume times the mean energy of translation of one molecule, that energy being the same for every gas at one $t$ (assumed premise; not proved in this chapter; chapter number not fixed) [units.py §4: SymPy].

**(10.141) R2: the masses from densities.** [derivation with data of others] S: $m_{\rm oxygen} = 1.10359 / 0.07321 = 15.074$ (H and D); $m_{\rm azote} = 0.96913 / 0.07321 = 13.2377$, printed 13.238 (H and D); nitrous gas 1.03636 / 0.07321 = 14.156; oxide of azote 1.52092 / 0.07321 = 20.775; oxymuriatic 2.470 / 0.07321 = 33.74; carbon gas 0.832 / 0.07321 = 11.36; carbonic acid 1.5196 / 0.07321 = 20.75 (U); carbonic oxide 0.96782 / 0.07321 = 13.22; sulphurous acid 2.265 / 0.07321 = 30.94; mercury gas 13.25 / 0.07321 = 181 (all H and D except where marked). The mercury gas density 100 × 1.10359 / 8.32 = 13.264 against the printed 13.25 is a real difference (bound 13.256 to 13.272). The densities are all from the table of p. 252 (leaf 263), where hydrogen is "Biot et Arago"; 0.625, 1.03636 and 1.52092 are calculated there, not measured [units.py §4].

**(10.142) Against Dalton.** [comparison by this book] S: 15.074 / 6 = 2.512 and 13.238 / 5 = 2.648 and 8.537 / 7 = 1.220; the ratios of Avogadro's masses to Dalton's atom weights are not a constant [units.py §4]. G: the units are not the same (a molecule of the gas against an atom).

**(10.143) The five flags of the essay.** [comparison by this book] S: the script of step 6 flags 5 lines: water 0.625 / 0.0732 (the page prints the density of hydrogen with 4 digits); nitrous acid density 57.542 × 0.07321 against 4.21267; the density of SO2 with "92,02"; the density of mercury gas; the radical of sulphuretted hydrogen with one H [units.py §4].

**(10.144) to (10.169): reserved.**

**Proofs to write.** R1 in its smallest setting (Layer 2); the recomputations of R2 with prec_all.

**Ties used.** E59 (Delamétherie and Avogadro, a tie for 1814 and use of work for 1811). **Not found:** any date of writing or reading of the essay; a covering letter. "Avogadro's law" is first met in Nernst's title of 1893.

**Consequence (last paragraph).** The division of the molecule (10.5).

**Notes.** [^104-n]. Rows 10:L-A10-1 to L-A10-5, L-A10-8.

---

## 10.5 The same essay. The division of the molecule, a footnote and two misprints (block (10.190) to (10.239))

**Situation (first paragraph).** Join 4: the same essay, the next page. Persons: Avogadro; Davy, Thomson, Dalton (named). The objection of p. 60: if one molecule of one gas met one of another, a compound would have the volume of one gas; steam has twice the volume of the oxygen.

**(10.190) The division.** [model of the time] S: Layer 1 (R3, pp. 60 to 62): the molecule "se partage en deux ou plusieurs parties"; the four examples (water, ammonia, oxide of azote, nitrous gas). Layer 2 (a count with the printed volumes): 2 volumes of hydrogen and 1 of oxygen give 2 of steam; if each oxygen molecule stayed whole, $n$ oxygen molecules could give at most $n$ molecules of steam; 2 volumes of steam hold $2n$ by the supposition; so each oxygen molecule gives two parts, one for each molecule of steam. G: nothing in the essay tests the division except the predictions below.

**(10.191) The mass of water.** [model of the time, with a calculation] S: the molecule of water is "une demi-molécule d'oxigène avec une molécule ... d'hydrogène" (p. 61 note); $m_{\rm water} = m_{\rm oxygen}/2 + 1 = 15.074 / 2 + 1 = 8.537$ on the unit of one molecule of hydrogen = 1 (H and D). From the raw densities (0.07321 and 1.10359): 8.53715, bound 8.5366 to 8.5377. A sensitivity, not a bound (0.625 is calculated and not measured): 8.5297 to 8.5445 from the digits of 0.625. With the density 0.0732 as p. 63 prints it, 8.537 is a real difference [units.py §4, §5].

**(10.192) Ammonia and "13 + 5".** [comparison by this book] S: (13.238 + 3) / 2 = 8.119 (H and D). The print "13 + 5" (p. 64) would give (13.238 + 5) / 2 = 9.119; the size of the misprint is (5 - 3) / 2 = 1. The other bodies: nitrous gas (15.074 + 13.238) / 2 = 14.156; oxide of azote (15.074 + 2 × 13.238) / 2 = 20.775; nitrous acid 15.074 + 3 × 14.156 = 57.542 (all H and D) [units.py §5]. G: "13 + 5" was not re-read on the image; the editions of 1889 and 1893 correct it.

**(10.193) The prediction for nitrous acid gas.** [model of the time] S: the density 57.542 × 0.07321 = 4.2123, printed 4.21267 (D only); half is 2.106335 against the 2.10633 verified by Gay-Lussac (air = 1; 10:L-R10-3) [units.py §5].

**(10.194) "92,02".** [comparison by this book] S: 95.02 + 95.02 / 2 = 142.53 (H and D); with the print 92.02 the sum would be 138.03. The page prints 92,02 "au lieu de 92 (1)"; the arithmetic needs 95,02 (10:L-A10-15; checked on the image by the plan writer; the editions of 1889 and 1893 correct it, the discourse of 1911 keeps 92,02) [units.py §4, §5].

**(10.195) Muriatic gas.** [model of the time] S: (2.470 + 0.07321) / 2 = 1.272 (H); Kirwan's 1.278 is 0.47 per cent above [units.py §5]. The footnote of p. 65, "Ceci étoit écrit avant que j'eusse vu le Mémoire de M. Davy", follows Davy's memoir read on Thursday 21 Feb. 1811 (10:L-A10-7).

**(10.196) The seven masses against the modern table.** [comparison by this book] S: with the IUPAC conventional values (H 1.0080, N 14.007, O 15.999, Cl 35.45) the modern masses on the unit of one molecule of hydrogen are oxygen 15.872, azote 13.896, water 8.936, ammonia 8.448, nitrous gas 14.884, oxide of azote 21.832, oxymuriatic gas 35.169; the printed masses are below them by 5.03, 4.73, 4.47, 3.89, 4.89, 4.84 and 4.06 per cent (bounds in Part 1; every upper end is below zero). The ratios without hydrogen: O$_2$/N$_2$ −0.31 per cent, O$_2$/H$_2$O −0.59. The mean of printed over modern is 0.9544 (largest departure 0.70 per cent). One low factor of about 4.6 per cent on the hydrogen unit fits the seven; that is an inference of this book. The formulae are modern knowledge [units.py §5]. The step 6 range "4.5 to 5.0" covered 3 of the 7 bodies, and "a modern density of hydrogen about 0.0695" was a recollection: both are dropped.

**(10.197) Dalton's numbers against the modern atom ratios.** [comparison by this book] S: oxygen on hydrogen 15.872 and azote on hydrogen 13.896 (modern); Dalton's 7 is −55.9 per cent (bound −59.1 to −52.7) and 5 is −64.0 per cent; N/O: Dalton 5/7 is −18.4 per cent against the modern 0.8755; Avogadro's 13.238 / 15.074 is +0.31 per cent [units.py §5].

**(10.198) to (10.219): reserved.**

**Proofs to write.** The count of (10.190); the masses with prec_all; the modern comparison with all five inputs.

**Ties used.** Davy (named; the footnote). **Not found:** the sources of Fourcroy and Thénard (4.16 for mercury), Hassenfratz (iron), Proust (48) and Rose (phosphorus). Words: no definition of "molécule intégrante", "constituante" or "élémentaire"; the sense is set by use (the table of three kinds of molecule in the evidence file); the editors of 1889 and 1893 read them differently.

**Consequence (last paragraph).** The last sentence (p. 76): "notre hypothèse ... n'est au fond que le système de Dalton" with a new means of precision (10:L-A10-5).

**Notes.** [^105-n]. Rows 10:L-A10-6, L-A10-7, L-A10-15.

---

## 10.6 Paris, 1813 to 1814. Ampère's letter to Berthollet (block (10.240) to (10.269))

**Situation (first paragraph).** Join 5: a footnote that names Avogadro. Persons: Ampère (supporting); Berthollet, Davy, Gay-Lussac; Avogadro (named); Clément, Désormes (iodine); Faraday (the journal; source only). Davy at Paris, Oct. 1813 to Mar. 1814. Tuesday 23 Nov. 1813: Ampère (38 y 10 m 3 d old), Clément and Désormes show iodine to Davy (Faraday's journal p. 95, IMG; E40). Wednesday 8 Dec. 1813: Davy and Faraday hear Gay-Lussac lecture to about two hundred pupils (p. 99, IMG; E43). Ampère to Roux, Friday 11 Mar. 1814 (39 y 1 m 19 d): his talks with Davy gave him "une impulsion des plus grandes pour la chimie" (OCR; E41). 23 Nov. to 8 Dec. is 15 days; 8 Dec. to 11 Mar. is 93 days; 23 Nov. to 11 Mar. is 108 days; 11 Mar. to the volume date Saturday 30 Apr. 1814 is 50 days; 30 Apr. to Ampère's letter to Pictet of Saturday 3 Sept. 1814 is 126 days [units.py §0, §6].

**(10.240) The letter.** [model of the time] S: *Annales de chimie* 90, pp. 43 to 86 (the volume is dated 30 Apr. 1814; the letter is undated): a particle of at least four molecules; at equal pressure and temperature the particles of all gases are at the same distance (pp. 46 to 47); no weight and no density is printed; euchlorine (pp. 83 to 85): he disagrees with Davy. The footnote of p. 47: "Depuis la rédaction de mon Mémoire, j'ai appris que M. Avogrado avait fait de cette dernière idée la base d'un travail" (IMG; no title, journal, date or page; the plan writer did not re-read it) [units.py §6].

**(10.241) The 23 polyhedra.** [model of the time, with a calculation] S: the table of p. 71 has 23 forms; for each, vertices = 4 × (tetrahedra) + 6 × (octahedra) and faces = the sum of the face kinds (both rules hold for all 23); the five primitive forms have 4, 6, 8, 12 and 14 molecules; the 23 forms have 18 different numbers of molecules, from 4 to 50 [units.py §6].

**(10.242) The molecules of the gases.** [model of the time, with a calculation] S: with 4 molecules for a particle of oxygen, azote or hydrogen and 8 for chlorine: nitrous gas 1/2 + 1/2 = 4 molecules; nitrous oxide 1 + 1/2 = 6; steam 1 + 1/2 = 6; ammonia 1/2 + 3/2 = 8; hydrochloric gas 1/2 + 1/2 = 6; euchlorine (pp. 83 to 85) as the evidence file reads it: 8 molecules of oxygen and 24 of chlorine, 32 in all, which is 2 particles of oxygen and 3 of chlorine on these counts [units.py §6]. G: the counts of the letter are those of the evidence file; the page was not re-read.

**(10.243) The potash numbers.** [model of the time] S: 100 + 19.945 = 119.945; the oxygen of the retained water, 19.945 × 4/3 = 26.593 (both H and D); 30.139 against a quarter of 119.945 is +0.51 per cent [units.py §6].

**(10.244) The priority statements.** [historical claim] S: Gay-Lussac's memoir on iodine (Annales 91, 31 July 1814) names Ampère in a note; Ampère writes that he made the discovery first (10:L-V10-9; Ampère's word only); Ampère to Pictet on 3 Sept. 1814: the manuscript is "entre les mains de Monsieur Berthollet" (10:L-R10-11; SEC). Ampère enters the Académie in Nov. 1814 (day not found).

**(10.245) to (10.254): reserved.**

**Proofs to write.** The face and vertex rules for 23 forms; the counts of molecules. Layer 1: Ampère's table; Layer 2: none.

**Ties used.** E40, E41, E42 (a judgement in print, not a tie), E43, E45 (Ampère and Berthollet: his wish, Ampère's answer), E46 (a judgement in print both ways). **Not found:** Berthollet's reply; Davy's own words on Ampère and Gay-Lussac in 1813 to 1814; the day of Ampère's election.

**Consequence (last paragraph).** Two statements in two directions, both resting on Ampère's word (decision 9 of the plan). Avogadro 1821 (p. 12) repeats it.

**Notes.** [^106-n]. Rows 10:L-R10-8 to L-R10-12, L-V10-9.

---

## 10.7 January and February 1814. Avogadro's second memoir and Berzelius's table (block (10.270) to (10.329))

**Situation (first paragraph).** Join 6: Avogadro's memoir that does not name Ampère. Persons: Avogadro (37 y 1 m 21 d old on Thursday 30 Sept. 1813); Berzelius (supporting); Davy, Wollaston, Thomson (named); Delamétherie. The Réflexions on Berzelius's electro-chemical theory are dated Thursday 30 Sept. 1813 (Annales de chimie 88, pp. 286 to 292): nothing on weights or volumes (10:L-R10-36). Wollaston read his scale on Thursday 4 Nov. 1813 (35 days later) [units.py §0]. The second memoir was communicated in January 1814 and printed in the number of February 1814 (Journal de physique 78, pp. 131 to 156; IMG at p. 131; leaf = page + 6; 10:L-R10-1).

**(10.270) The second memoir.** [derivation with a hypothetical gas] S: it restates the hypothesis ("volumes égaux de substances gazeuses, à pression et température égales, représentent des nombres égaux de molécules", p. 131) and gives a mass for 23 bodies besides the four gases (27 in all; the evidence file's "19" stops at magnesium). For each solid it computes the density of an imagined gas from an assumed ratio of volumes (the oxides of one metal hold oxygen as 1 : 2 : 3 : 4, "sans quoi il faut admettre des nombres fractionnaires", p. 144; no independent test). No table, no "atome", no Ampère (10:L-R10-7). Fixed-tolerance script: 3 flags: the fluorium radical in oxygen units, and the two arsenic lines with 89 [units.py §7].

**(10.271) Arsenic.** [comparison by this book] S: 2 × 30.542 × 58 / 42 = 84.354; the print "environ 89" is 5.5 per cent above it; from Berzelius's 34.3, 2 × 15.074 / 0.343 = 88 (H and D). The data bound of 84.354 does not contain 89 (real difference) [units.py §7]. The note of p. 155 on Davy's extract compares oxygen 15 with Dalton's 7 1/2; 15.074 is 0.49 per cent above 15 [units.py §7].

**(10.272) Berzelius's table.** [comparison by this book] S: Annals of Philosophy, Dec. 1813 to May 1814; the table of pp. 362 to 363; "I shall represent its volume by the number 100" (p. 451). Rescaled by 100 / 15.074 = 6.6339, Berzelius over Avogadro: hydrogen 1.0003, carbon 0.996, sulphur 0.992, mercury 1.031, iron 0.982, phosphorus 1.263 (flag); the nitric radicle 0.906 and the muriatic radicle 0.624 are not the bodies of Avogadro's azote and chlorine. Five of the six agree within 3.15 per cent; with every printed input at its half-unit, 1 lies outside the bound of each of the six [units.py §7]. 2 × 6.636 + 100 = 113.272; 100 / 6.636 = 15.0693 [units.py §7].

**(10.273) to (10.309): reserved.**

**Proofs to write.** The arsenic comparison and the six ratios with their bounds.

**Ties used.** E52 (Berthollet and Berzelius), E53 (Berzelius and Davy, 1812; one party, R), E55 (Berzelius and Thomson, a date only), E59. **Not found:** whether Berzelius used Avogadro's numbers (he names neither Avogadro nor Ampère in the instalments read); Berzelius's tables of 1818 and 1819; any page image of Wollaston 1814.

**Consequence (last paragraph).** Berzelius to Gilbert, Saturday 8 Oct. 1814 (35 days after Ampère's letter to Pictet): he answers "M. Avogrado's remarks" on the electro-chemical theory (10:L-R10-17). Thomson 1810 and 1817 and the Annals 1813 to 1816 do not name Avogadro (0 hits in 9 OCR volumes; 10:L-R10-27); Thomson, Annals Jan. 1816: "M. Ampere has demonstrated" the proportion of the particles to the volume (10:L-R10-28).

**Notes.** [^107-n]. Rows 10:L-R10-1 to L-R10-7, L-R10-13 to L-R10-18, L-R10-27, L-R10-28.

---

## 10.8 Turin, Wednesday 14 February 1821 and Wednesday 24 July 1822 (block (10.330) to (10.369))

**Situation (first paragraph).** Join 7. Persons: Avogadro; Plana and Botto (brief); Berzelius, Ampère, Dalton (named). Avogadro's life (type H and D): licence in philosophy 1789; doctor of ecclesiastical law 1796; secretary of the Prefecture of the Eridano 1801; named at Vercelli 1809; pension of lire 300 on leaving Vercelli (Saturday 18 Sept. 1819; 43 y 1 m 9 d old); effective member of the Academy of Turin (Sunday 21 Nov. 1819); the first chair of sublime physics at Turin by the patents of Monday 6 Nov. 1820, 100 days before the reading of the memoir. Plana's letter of 29 Oct. 1816 (reused): "il est très-rare de voir les hommes occuper les places qui sont dues à leur mérite".

**(10.330) The memoir.** [model of the time] S: "Nouvelles considérations ..." (Memorie 26, pp. 1 to 162; "Lu à la séance du 14 février 1821", p. 1, IMG): the hypothesis again (p. 11, IMG) with two new sentences; on Dalton: "ne paraissent faire aucun cas du principe" (p. 6); on Berzelius (his Essai p. 52: "un nombre égal d'atomes"); on Ampère: "avant de connaître mes mémoires" (p. 12). Avogadro was 44 y 6 m 5 d old. The memoir was read 674 days after the Dulong and Petit memoir and 515 days after the pension; 22 days before Thursday 8 March 1821 (the rising in Piedmont begins on 8 or 10 March) [units.py §0].

**(10.331) The new numbers.** [derivation with data of others] S: hydrogen 0.0624 on oxygen = 1, so oxygen 1 / 0.0624 = 16.026 (H and D); carbon 12.0823 / 16.026 = 0.75392 (H and D); sulphur 2.2447 / 0.06885 = 32.603 (H and D). Real differences: azote printed 13.9733 against 0.878161 × 16.026 = 14.0734 (bound 14.0730 to 14.0739) and 0.96913 / 0.06885 = 14.0760; sulphur printed 2.0144 against 32.603 / 16.026 = 2.0344 (bound 2.03429 to 2.03448). Chlorine 36.12x / 16.026: the last digit of 36.12x is cut on the crop; with 36.12 the ratio is 2.2538 against the print 2.2535 (D only). The oxygen 16.026 is 6.32 per cent above 15.074 and 0.97 per cent above the IUPAC ratio 15.872; azote 13.9733 is 5.55 per cent above 13.238; sulphur 32.603 is 6.75 per cent above 30.542. The fixed-tolerance script flags 5 lines [units.py §8]. G: "1819" is not the date of this paper.

**(10.332) The decree.** [historical claim] S: the decree of Wednesday 24 July 1822 (the audience "ieri" is Tuesday 23 July; the body of the discourse of 1911 says 31 July, a Wednesday) suppresses four chairs (palaeography, archaeology, sublime physics, public economy), keeps lire 600 a year (twice lire 300), and gives no reason (IMG). 525 days after the reading; 625 days after the patents of 6 Nov. 1820; 105 days before the death of Berthollet; the chair is restored for Cauchy on Thursday 5 Jan. 1832, 3452 days after the decree, and Avogadro returns provisionally on Friday 28 Nov. 1834, 1058 days later, at 58 y 3 m 19 d [units.py §0, §8]. "He lost his chair for supporting the rising of 1821" is not supported by any document read.

**(10.333) to (10.354): reserved.**

**Proofs to write.** 1 / 0.0624; the three real differences with their bounds.

**Ties used.** E56 (Plana and Avogadro, 1816; reused), E57 (Botto and Avogadro; reused). **Not found:** the day of his marriage; the Berzelius Essai of 1819; any document of 1821 on his part; his words "Je crois avoir été des premiers" at the page.

**Consequence (last paragraph).** The decree gives no reason. The later record is 10.9.

**Notes.** [^108-n]. Rows 10:L-R10-29 to L-R10-35, L-V10-10 to L-V10-17.

---

## 10.9 1822 to 1911. What the later record says (block (10.370) to (10.409))

**Situation (first paragraph).** Join 8. Persons: Cuvier, Davy, Wollaston (named); Guareschi (type H); Avogadro (his own later citations). Cuvier's report after Wednesday 6 Nov. 1822 names Proust, Dalton, Wollaston and Gay-Lussac ("M. Gay-Lussac a rendu cette loi certaine pour tous les gaz") and does not name Avogadro (10:L-V10-18; OCR; date of the report not read). Davy's discourse (Thursday 30 Nov. 1826; the day is not printed in the text read) is 1485 days after 6 Nov. 1822 [units.py §0].

**(10.370) The nine sets.** [comparison by this book] S: the later record has nine sets of weights in three standards: Dalton 1808 and 1810 (hydrogen = 1; oxygen 7), Avogadro 1811 and 1814 (15.074) and 1821 (16.026), Davy 1812 (oxygen 15), Berzelius 1814 (oxygen = 100; 100 / 6.636 = 15.0693 on hydrogen = 1), Wollaston (oxygen = 10, hydrogen 1.32, so 7.576; with 1.327, 7.536; the two readings differ by 0.53 per cent), Ampère 1814 (no weight). Against the IUPAC ratio 15.872: Dalton 7 −55.9 per cent; Davy 15 −5.49; Avogadro 1811 −5.03; Avogadro 1821 +0.97; the IUPAC ratio is 2.267 times Dalton's 7; Avogadro's 15.074 is 2.153 times 7; half of 15.074 is 7.67 per cent above 7. N/O: Dalton 5/7 −18.4 per cent; Avogadro 1811 +0.31; Avogadro 1821 (13.9733 / 16.026) −0.41. Wollaston's nitrogen 17.54 on oxygen 10 is 1.754 [units.py §9].

**(10.371) The later citations.** [historical claim] S: Avogadro cites himself in 1827 ("principe que j'ai énoncé le premier"), 1832 and 1843 (three dates, through Guareschi; 10:L-A10-13). Guareschi (1911, type H) says the law was disregarded for 40 to 50 years (that is, to 1851 to 1861 from 1811) and cited under Ampère's name (10:L-A10-14). Nernst's title of 1893 is 82 years after 1811. Avogadro died on Wednesday 9 July 1856, 29188 days after his birth (by the act) [units.py §9]. The book writes "not noticed in the sources read" (Part 4.2).

**(10.372) The tests (a) to (e).** [historical claim] S: (a) partly; (b) supported as Ampère's word; (c) supported for 1814; (d) half; (e) not supported in general (10:L-R10 tests; the table of the evidence file).

**(10.373) to (10.389): reserved.**

**Proofs to write.** None with a derivation: the nine columns by conversion factor and the IUPAC comparison.

**Consequence (last paragraph).** To chapter 12 (Dalton and Berzelius; the Dulong and Petit memoir of 12 April 1819); to chapter 21 (the later use of the numbers). One line each.

**Notes.** [^109-n]. Rows 10:L-V10-18, 10:L-R10-31 to L-R10-40, L-A10-13, L-A10-14.

---

# Part 3. The joins (frame, internal)

Each episode opens with a first paragraph that repeats the last item of the episode before. A join written "two dates only" means that no document links the two episodes by an act of a person. The chapter says so in its own words. The text of join 0 is taken from the last paragraphs of 9.10 and from the end of 9.9 in `ch09/chapter09.md`, which exist and were read in full for this part (read only; the file was not edited). Each citation of chapter 9 is by the sentence, not by a line number.

| Join | From (end of) | To (start of) | What carries over | Kind |
|---|---|---|---|---|
| 0 | Chapter 9, 9.10, last paragraph: "The weights of 1808 are not fixed, and the chapters that follow take them up: chapter 10 reads Gay-Lussac's combining volumes of 31 Dec. 1808; chapter 12 reads Berzelius's attack; chapter 21 reads what later chemists did with the numbers." The end of 9.9: "Gay-Lussac's combining volumes, read on Saturday 31 Dec. 1808, ... are for chapter 10"; "whose first meeting in a document found is Dalton's journal of July 1822, with entries for 8, 14 and 15 July in Paris" | 10.1 | **One date:** Saturday 31 Dec. 1808, which chapter 9 names in 9.9 and 9.10. **One person:** Gay-Lussac, the president who announced Dalton at the Institut on Monday 8 July 1822, which is 4937 days (13 y 6 m 8 d) after that Saturday [units.py §0]. **One object:** p. 213 of Dalton's Part I, which the footnote of p. 209 of the memoir cites (with the words "n'ont point de rapport avec les miennes" in the same note, as the evidence file reads it) | A date, a person and an object. **Chronology note:** chapter 9 ends in 1844 and chapter 10 begins on Monday 21 Jan. 1805, which is 1440 days before the Saturday of the join [units.py §0]. The text of 10.1 says that it goes back. Chapter 9's sentence "chapters 12 and 21 take up what later chemists did with the numbers" is the same as in the last paragraph; nothing in chapter 9 is edited |
| 1 | 10.1: the memoir is printed in the second volume of a society | 10.2 | The printed volume (the preface of Thursday 9 July 1807 is 541 days before the memoir; the list of Wednesday 7 June 1809 is 158 days after it [units.py §0]) | One document, two dates. The memoir was read at the Société philomathique; the volume is the society of Arcueil's |
| 2 | 10.2: the volume reaches Dalton (autumn 1809; Thomson's letter of 13 Nov. 1809 is 317 days after the reading) | 10.3 | The volume, Thomson's sentence and Dalton's footnote of Part II (p. 353) | A named person (Thomson) and an object (the volume). Dalton's preface (Nov. 1810) is 34 to 63 days after 28 Sept. 1810 [units.py §0]: two months only |
| 3 | 10.3: Dalton's p. 556, "the two hypotheses would be the same" | 10.4 | The condition on the number of atoms in a volume; Avogadro's last sentence, "notre hypothèse ... n'est au fond que le système de Dalton" (p. 76) | A named quantity (the number of particles in a volume). Two prints in two directions and no act of one man toward the other. Date: Nov. 1810 and July 1811, two months only (no day for either) |
| 4 | 10.4: the masses from the densities of p. 252 | 10.5 | The same essay and the same table: the objection of p. 60 and the division of the molecule | Same document |
| 5 | 10.5: the footnote that follows Davy's memoir (read Thursday 21 Feb. 1811) | 10.6 | The person Davy, who is in Paris from Oct. 1813; Ampère's talks with him | A named person. **Chronology exception:** 10.6 begins on Tuesday 23 Nov. 1813, 54 days after the Thursday 30 Sept. 1813 with which 10.7 begins [units.py §0]; 10.6 is placed before 10.7 although 10.7 begins 54 days earlier (the order of the plan; see Part 4.2 item 9 and Part 4.7 item 9) |
| 6 | 10.6: the footnote that names "Avogrado" (no title, journal, date or page) | 10.7 | Avogadro's second memoir, communicated in Jan. 1814 and printed in Feb. 1814, which does not name Ampère; Berzelius's table (Dec. 1813 to May 1814), which names neither | A named person (Avogadro) and a negative: neither text names the other's author. Two dates only for the order of the two texts |
| 7 | 10.7: Berzelius to Gilbert, Saturday 8 Oct. 1814 ("M. Avogrado's remarks") | 10.8 | Avogadro's third memoir names Berzelius and Ampère (pp. 11 and 12); 2321 days from 8 Oct. 1814 to 14 Feb. 1821 [units.py §0] | A named person (Avogadro) and a gap of 2321 days with no document in the record |
| 8 | 10.8: the decree of Wednesday 24 July 1822 | 10.9 | The later record: 105 days later Berthollet dies (6 Nov. 1822), and Cuvier's report is after that day [units.py §0] | Two dates and a named person. The record after 1822 is by others |
| 9 | 10.9 | Chapters 11, 12, 14, 15 and 21 | The nine sets of weights (to chapter 12: Dalton's reply to Berzelius and the Dulong and Petit memoir of 12 Apr. 1819; to chapter 21: the later use of the numbers); Avogadro's memoir of 1816 on specific heat (a title only; chapter 11) | A named question: which set is right? Chapters 11, 12 and 21 are written after this chapter. Chapter 9's remark that the vapour table goes to chapter 14 and Joule to chapter 15 is kept by chapter 9 |

**Join-0 text (a model, not final).** "Chapter 9 ended with the weights that Dalton printed in 1808 and said that they are not fixed; it handed on one date, Saturday 31 December 1808, on which Gay-Lussac read a memoir of combining volumes. This chapter begins earlier, on Monday 21 January 1805, with a paper of Humboldt and Gay-Lussac in which 100 parts of oxygen take 199.89 parts of hydrogen, and it reaches the Saturday of 1808, 1440 days later. Gay-Lussac is the person who joins the two chapters: he is the president who, on Monday 8 July 1822, 4937 days after that Saturday, announced Dalton to the Institut. The object is a page: p. 213 of Dalton's Part I, which a footnote of p. 209 of the memoir names. The chapter does not say that Dalton answered the memoir or that Gay-Lussac replied to Dalton; no such text was found."

**Chronology.** The chapter is in order of the main dated work of each episode, with the exceptions of the table: 10.1 begins in 1805 (before the date that chapter 9 hands on); 10.2 begins in 1807, before the memoir; 10.6 begins on 23 Nov. 1813, after 10.7 begins on 30 Sept. 1813 (join 5); 10.9 reaches 1911. A writer does not hide an exception: the first paragraph of the episode says it.

---

# Part 4. Changes, checks and doubts (frame, internal)

## 4.1 The decision on the number of episodes

The plan lets the main agent merge 10.4 and 10.5, or split 10.1 into the paper of 1805 and the memoir of 1808. The nine episodes stay as they are. 10.4 (the hypothesis R1 and the masses R2) and 10.5 (the division R3, the two misprints and the modern table) are one essay, but they carry different content: 10.4 states a supposition and takes numbers from a table of others; 10.5 is the one place where the essay changes the unit of the molecule, with a count, a footnote and two misprints, and it holds the comparison with the IUPAC table. A merge would give eight episodes and would put 3 real differences, 5 flags of the essay and the modern table in one section. 10.1 stays whole: the paper of 1805 and the memoir of 1808 give one number (199.89, then 100 : 200) and are 1440 days apart <!-- code: code/ch10/units.py §0 -->. A split would give ten episodes against the nine of the brief and of stage W2. The owners of the shared items are in 4.5.

## 4.2 Changes of fact against the plan, the brief and the step 6 text

1. **The 16 pairs.** The plan says "about 12 exact and 6 deviating". The recount gives 10 pairs with a whole-number ratio, 6 with a printed deviation, row 12 in both lists, and row 16 (100 : 250) in neither: 10 + 6 - 1 + 1 = 16 [units.py §1]. The frame uses the recount.
2. **"19 bodies".** The plan's 19 for Avogadro 1814 stops at magnesium. The table has 23 bodies besides the four gases (27 in all) [units.py §7].
3. **The mean of the residues.** The paper of 1805 prints a mean of 101.3. The 12 printed residues give 101.3667 and every input at its half-unit gives 101.3167 to 101.4167: the print lies below the bound (U). The plan does not note this [units.py §1].
4. **The old labels "ok" and "FLAG".** The step 6 scripts compared each printed number with a computed one at one fixed tolerance. The all-inputs rule changes some labels. Oxymuriatic 2.468 is U (the print lies 0.00005 below the bound of the inputs); carbonic oxide 0.96782 is D only; nitrous gas 46.757, nitric acid 30.512 and nitrous acid gas 34.507 are U. Real differences (none of H, U, D) in section 1: water 86.733, Davy's 108.9, 49.5 and 204.7, and oxymuriatic 103.2. The plan's count of fixed-tolerance flags stays as it is (memoir 11, Dalton 12, essay 5, Avogadro 1814 3, Berzelius 3, Avogadro 1821 5) and the new real differences are counted by section: s1 5, s4 1 (the mercury gas density 13.25), s7 1 (arsenic), s8 3 (azote twice, sulphur) [units.py §1, §4, §7, §8]. Chlorine 2,2535 (the plan's "36.12x" flag) is D only with 36.12: the last digit is cut on the crop [units.py §8].
5. **The oxymuriatic density.** The plan writes "(3 × 1.278 + 1.10359) / 2 = 2.4688 (p. 226 prints 2,468)". The bound of the inputs is 2.46805 to 2.46955; the print 2.468 lies 0.00005 outside it [units.py §1].
6. **Dalton and Gay-Lussac, 1808 to 1810.** The plan's decision 6: two prints in two directions and no act of one man toward the other. Kept. The frame does not write "Dalton answered the memoir".
7. **The hydrogen unit.** The plan says "one low factor of about 5 per cent on the hydrogen unit". The mean of printed over modern is 0.9544 (a factor of 4.6 per cent), the largest departure of one body is 0.70 per cent [units.py §5]. The text writes "about 4.6 per cent" and labels it an inference of this book.
8. **The symbol $d$.** The plan writes $d$ for the density and $m$ for the mass of a molecule. The frame writes $\rho_X$ and $m_X$ (Part 1).
9. **The order of 10.6 and 10.7.** The plan puts Ampère's letter (10.6) before Avogadro's second memoir (10.7). The letter is in the volume dated 30 Apr. 1814, the memoir is printed in Feb. 1814; the letter is undated. The order is kept (the plan's) and the chronology exception is in join 5. A writer who reverses the order tells the main agent.
10. **The weekdays.** All the plan's weekdays (59) are asserted [units.py §0]; none differs.
11. **The July 1822 triple.** The lives sheet has Gay-Lussac in the entries of 7, 8 and 14 July 1822; chapter 9 has the dinner at Arcueil on 7 July and Gay-Lussac in the entries of 8, 14 and 15. Decision: chapter 10 uses chapter 9's reading (it was made from the page images of W. C. Henry pp. 164 to 165); the lives sheet's triple is kept here as a record and is not used. The only claim chapter 10 needs is the one on which both agree: Gay-Lussac announced Dalton at the Institut on Monday 8 July 1822. This frame did not open the images, so it settles nothing from the page; it keeps both triples on record [units.py §0].
12. **"Ignored for fifty years".** Not used; the text writes "not noticed in the sources read" (plan decision 11).

## 4.3 Changes of form against the model (chapter 9)

- The notation is a closed list (Part 1): $V$, $\rho_X$, $m_X$, $n$, $p$, $t$, $X$, $A$, $B$ and $\mathcal P$ for Dalton only. Chapter 9 declared five calligraphic letters and used nine more in its text; chapter 10 uses one.
- The uncertainty table of Part 1 is built from the half-units of all printed inputs (the lesson of chapters 6 to 9), with the H, U and D flags of units.py. The chapter-9 form used the flags only for its vapour table.
- The only Layer 2 proofs are small: R1 (the ratio of the masses of equal volumes equals the ratio of the masses of the molecules, with SymPy), the modern equal-numbers statement, and the count of the division of the molecule. No long computation is in a Layer 2.
- The modern values are four numbers of one table (IUPAC 2023), with their intervals. The frame does not use any other modern number.
- Part 1 holds no working name (plan, report, ledger, step, agent, frame, brief, the script's name). The code tags in Part 1 are HTML comments.
- No image is assigned in the frame; `ch10/img/MANIFEST.md` (13 files) is the list.

## 4.4 Numbers checked again

Every number of Parts 1 and 2 that is not a printed number comes from `code/ch10/units.py` (624 checks, PASS). The flags of the step 6 scripts are re-implemented at their fixed tolerances and asserted by count: memoir of 1808 11 (and 2 printed statements), Dalton 1810 12, essay of 1811 5, Avogadro 1814 3, Berzelius 1814 3, Avogadro 1821 5. The all-inputs method adds the real differences by section: 5 (s1), 1 (s4), 1 (s7), 3 (s8); all the other comparisons are H, U or D. The extra checks are the data bounds (the 1805 chain, the conversion of Davy's weights, 62.5, the seven masses, the six Berzelius ratios, Avogadro 1821), the SymPy proof of R1, the list counts, the intervals and the ages. The step 6 check scripts (`code/ch10/step6-checks/`) were not run again; their data were ported inline and compared with the plan. The modern comparison reproduces `code/ch10/ch10_modern_masses.py` (seven rows) with intervals on all five inputs.

## 4.5 Owners of shared items

| Item | Owner | Other episodes |
|---|---|---|
| The paper of 1805 and 199.89 | 10.1 | 10.3 (Dalton's comparison with 1.97) |
| The 16 pairs and the table of p. 252 and p. 253 | 10.1 | 10.4 (the densities), 10.5 |
| 108.9, 111.54 and 112 | 10.1 (the memoir's number and the bound) | 10.3 (Dalton's 112) |
| The printed list of 7 June 1809 | 10.2 | 10.1 (the interval of 158 days) |
| The gift to Dalton and Thomson's letter | 10.2 | 10.3 |
| Table 1 and Table 2 of Dalton, 62.5, 1.97 | 10.3 | 10.9 (the sets) |
| R1, R2 and the masses 15.074 and 13.238 | 10.4 | 10.5, 10.7, 10.9 |
| The division, 8.537, "13 + 5", "92,02" | 10.5 | 10.4 (the five flags) |
| The modern comparison (seven masses) | 10.5 | 10.9 (the IUPAC ratio) |
| The footnote that names "Avogrado" | 10.6 | 10.8 (Avogadro 1821 p. 12) |
| The 23 polyhedra | 10.6 | |
| Arsenic 89 against 84.354 | 10.7 | |
| Berzelius's table and the six ratios | 10.7 | 10.9 |
| 16.026, the azote and sulphur differences | 10.8 | 10.9 |
| The decree of 24 July 1822 | 10.8 | 10.9 |
| The nine sets in three standards | 10.9 | 10.7, 10.8 |
| The July 1822 visit (Dalton in Paris) | chapter 9 | join 0 only |

## 4.6 Records with no source, and what the chapter does with each

- The day of the essay of July 1811; its place of writing; its addressee: open; month only; ranges, no age or interval to the day.
- The day of Ampère's letter and of his election (Nov. 1814); the day of the printing of the Feb. 1814 memoir: open.
- The date of Cuvier's report (after 6 Nov. 1822) and of the discourse of Davy (30 Nov. 1826 is from the task and is not printed in the text read): printed with the label.
- The cause of 108.9; the sources of 4.16 (mercury), Hassenfratz (iron), Proust (48) and Rose (phosphorus): not found.
- Gay-Lussac's reply to Dalton; any letter between Gay-Lussac and Berthollet (1807 to 1810); the later letters of Berthollet and Berzelius (1812 to 1822); Berzelius's tables of 1818 and 1819 and the Essai of 1819: not found.
- The Saturday habit of the Société philomathique: not found.
- Avogadro's birth (the act, 9 Aug. 1776, "natus pridie"; his own 9 June); Gay-Lussac's birth (Arago's 6 Sept., later texts' 6 Dec.): both shown, neither chosen.
- The reason of the decree of 1822: none in the decree; the political reason is type H and R only.
- Which edition corrects "13 + 5" and "92,02": 1889 and 1893 correct both; the discourse of 1911 keeps 92,02.

## 4.7 Doubts

1. **"13 + 5" (p. 64) was not re-read on the page image** by the plan writer. The size of the misprint (1 in the mass of ammonia) rests on the number 8,119 being printed with the sum "13 + 3".
2. **The July 1822 triple.** Chapter 9 (8, 14, 15) and the lives sheet (7, 8, 14) differ. This frame did not open the images of W. C. Henry pp. 164 to 165. The decision (4.2 item 11) rests on chapter 9's reading. If the image of the entry for 7 July names Gay-Lussac, the join text still holds (it needs 8 July only).
3. **The names of the pairs of rows 1 to 6 and 10 to 16** of the memoir's list are in the table of every datum in the ledger and are not repeated here; a writer reads that table and not this frame for the names.
4. **The euchlorine counts** (8 molecules of oxygen, 24 of chlorine) are the evidence file's reading of pp. 83 to 85; the page was not re-read.
5. **Chlorine 36.12x.** The last digit is cut on the crop. The half-unit used (0.005) is that of a two-decimal print; with the digit 36.124 as the evidence file reads it, the half-unit would be 0.0005 and the print 2,2535 would lie outside the data bound.
6. **The mercury of p. 230.** The numbers 12,01 and 961 are not reproduced from the printed inputs because the unit of "8,20" is not defined; 12.02 is computed under one reading (10.12) [units.py §1].
7. **Fixed-tolerance counts and the all-inputs counts answer different questions** (4.2 item 4). A writer who prints either says which.
8. **Birth dates and ages.** Humboldt, Ampère, Berthollet, Berzelius and Plana come from the lives sheets (type H or SEC). They are used for the ages stated and for no other claim.
9. **The order of 10.6 and 10.7** (4.2 item 9; join 5).
10. **Dalton's Table 1 and Table 2 were ported inline** from the script of step 6 and were not read again on the page; the page images that exist are pp. 274, 275, 556, 557, 559 and 560.
11. **The "meeting every 15 days"** count (24.33 in a year) is an inference; no meeting date is known.
12. **The 4.6 per cent factor** on the hydrogen unit is an inference of this book. A different standard of hydrogen (a different table) changes it.

## 4.8 What the record did not have (for the report)

Gay-Lussac's reply to Dalton; any text of Dalton that cites a page of the memoir; the Annales de chimie tome 53 (1805); the cause of the number 108.9; the date of writing or reading of the essay of 1811; a covering letter for it; the sources of the numbers of Fourcroy and Thénard, Hassenfratz, Proust and Rose; Berthollet's reply to Ampère; the day of Ampère's election; Berzelius's own letters to Gay-Lussac and his tables of 1818 and 1819; the Essai of 1819; Cuvier's report as an image and its date; the proceedings text of Davy's discourse; any page image of Wollaston 1814; any letter between Gay-Lussac and Berthollet, 1807 to 1810; the Saturday habit of the Société philomathique; the civil records of Avogadro's marriage and of Gay-Lussac; a plate of the Arcueil volumes; the page image of Avogadro 1811 p. 64; Roscoe 1895 pp. 175 to 176; page images of Dalton Part I pp. 71 and 188; any uncertainty printed by an author for a measured number of this chapter.
