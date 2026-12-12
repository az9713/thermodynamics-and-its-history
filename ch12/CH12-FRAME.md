<!-- CH12-FRAME.md. Stage W1a, frame of chapter 12. Written 2026-12-12 by the frame agent. -->
<!-- Part 1 is book text (the chapter head, its notation and its notes). Parts 2 to 4 are the frame for the episode writers (internal). -->
<!-- Sources: CH12-PLAN.md; ch12/BRIEF.md; EVIDENCE.md Part 17 (lines 44023 to 46374); LEDGER.md from line 13414 (marks 13418 to 13438 read first); LIVES.md from line 2987; ch10/CH10-FRAME.md, ch07/CH07-FRAME.md, ch09/CH09-FRAME.md (model of form and of notation); code/ch10/units.py (model of the script); code/ch12/step6-checks/ (ported inline); a census of the symbols of ch01 to ch10 and ch17 by regular expression (every Latin and Greek letter is used somewhere; the chapter keeps the meaning of an earlier chapter where it has one). -->
<!-- code: code/ch12/units.py (prints PASS; run from ROOT with: python -X utf8 -I code/ch12/units.py; add -v to list every flag, --bounds to list every data bound). Every number of this file that is not a printed number of a source comes from that script; the section is named as a code tag (an HTML comment with the path and the section) in Part 1 and as [units.py §n] in Parts 2 to 4. Sections: §0 dates, weekdays, intervals, ages; §1 to §9 the episodes 12.1 to 12.9. -->
<!-- Precision rule (chapters 6 to 10, no exception): the bound of a computed number comes from the half-unit of EVERY printed input of the computation; a count or a definition has half-width 0; a range over a premise is a "sensitivity" and never a "bound". The script gives each comparison of a printed number with a computed number three flags: H = the print is inside the half-unit of its own last digit (a rounding of the computed value); U = inside one unit but outside the half-unit (a truncation or a near miss); D = inside the data bound of the inputs. A comparison with none of the three is a real difference. -->
<!-- Modern values: none. No modern atomic weight, specific heat or ratio of specific heats is used in this frame (ledger mark 14). -->
<!-- Images: this frame opened no page image. Every IMG, OCR or SEC label below is the label of the plan, the evidence file or the ledger row. No image is assigned: ch12/img/MANIFEST.md lists none, and none was searched by step 6. -->
<!-- Chapter 11 is not written. CH11-PLAN.md exists (written 2026-12-12) and was read for Part 3; Join 0 is provisional all the same (Part 3). Files of other chapters and shared files were not touched. -->

# Part 1. Chapter head (book text)

## Chapter 12. Dulong and Petit: the heat of atoms

**Years.** 1815 (a paper on the expansion of gases and the thermometers, read at the Institut on Monday 29 May 1815), 1816, 1818 (the commission's report on Monday 2 March; the prize on Monday 16 March, 1022 days after the paper of 1815; Petit's paper on machines; Berzelius arrives in Paris on Monday 24 August), 1819 (Berzelius's letter of Monday 1 March; the memoir presented on Monday 12 April, 392 days after the prize), 1820 (Petit dies on Wednesday 21 June, 436 days after the memoir; the paper on water), 1821 (Biot's notice, read on Thursday 15 February, 675 days after the memoir), 1823 (Dulong elected on Monday 27 January; the ordinance of Thursday 9 October), 1828 (the printed date, Sunday 18 May, of Dulong's memoir on gases), 1829 (the memoir is printed), 1830 (the steam text), 1838 (Dulong's funeral on Friday 20 July; Monday 17 September and Monday 19 November in the Académie) <!-- code: code/ch12/units.py §0 -->. Also 1785 (Dulong's birth, "au commencement de 1785"), 1791 (Petit's birth, Sunday 2 October), 1811 (the question that the Institut set for another prize, Monday 7 January) and 1855 (the printing of Arago's speech). The title page of the volume that holds the prize memoir reads 1817; the numbers of that memoir are of February to April 1818. The month of the number that holds the memoir of 1819 is not printed.[^120-1]

**Places.** Paris (the Académie des sciences at the Institut; the École polytechnique, where Petit taught physics and Dulong had been a pupil; the Société philomathique); Alfort (the École royale d'Alfort, where Dulong taught in 1818); Arcueil, near Paris (Berthollet's laboratory, where Berzelius lived and worked in 1819 and which the joint paper of 1820 thanks); Vesoul (Petit's birth); Rouen (Dulong's birth); St Petersburg (the letter of Hess of Friday 12 October 1838, Julian calendar, which is Wednesday 24 October 1838 New Style) <!-- code: code/ch12/units.py §9 -->. The pages do not name the place of any of the cooling experiments.[^120-2]

**Persons.**

- Core: Pierre Dulong (born "au commencement de 1785" at Rouen by Arago; the day, 12 or 13 February, is from a later source and is not a document of the time; 33 y 1 m 4 d old at the prize, 34 y 2 m 0 d on 12 April 1819, 37 y 11 m 15 d on 27 January 1823 and 53 y 5 m 8 d at his funeral on 20 July 1838, all from the date 12 February; one day more or less from 13 February <!-- code: code/ch12/units.py §0 -->); Alexis Petit (born Sunday 2 October 1791 at Vesoul; 26 y 5 m 14 d old at the prize, 27 y 6 m 10 d on 12 April 1819; died Wednesday 21 June 1820 with 28 completed years, 28 y 8 m 19 d by the date of Biot, who writes "vingt-neuf ans" <!-- code: code/ch12/units.py §0 -->).
- Supporting: Jöns Jacob Berzelius (born Friday 20 August 1779; 39 y 0 m 4 d old on his arrival in Paris on Monday 24 August 1818, which is 231 days before the memoir of 12 April 1819, and 39 y 6 m 9 d old on 1 March 1819 <!-- code: code/ch12/units.py §0 -->); François Arago (brother-in-law of Petit; the speaker at Dulong's grave; the sorter of Dulong's papers).
- Named, with no sheet of their own: Claude-Louis Berthollet (his laboratory at Arcueil), Joseph-Louis Gay-Lussac (editor of the Annales; Dulong's printed letter to him), Louis-Jacques Thénard (whose lecture Dulong gave in January 1819), Jean-Baptiste Biot (the report of 1815 and the notice on Petit of 1821), Hachette, Magendie (Petit's physician), André-Marie Ampère (named in Petit's paper and a member of the steam commission), Joseph Fourier (the rapporteur of the prize), Prony and Girard (named with Arago and Ampère as the commission of the steam text), John Dalton (judged in the memoir of 1819), Hess (the letter of 1838), Laroche and Bérard (the measures of specific heats of gases of 1813), Clément and Gahn (the outing of Thursday 13 May 1819). The lists of persons beyond these, and the persons of the later notice of 1838, are in the episodes. No other person is added.[^120-3]

### The question of the chapter

Does each atom hold the same heat?

Chapter 7 read the specific heats that Laplace and Lavoisier measured; chapter 9 read Dalton's weights of 1808; chapter 10 read the weights that Berzelius and Avogadro gave to the same particles. This chapter reads one measurement that crosses those chapters: the heat that a body takes for one degree, per weight, multiplied by the weight of its atom. On Monday 12 April 1819 a memoir of Petit and Dulong prints a table of 13 simple bodies, 12 metals and sulphur, with the specific heat, the weight of the atom (oxygen = 1) and their product, and states: "Les atomes de tous les corps simples ont exactement la même capacité pour la chaleur" (p. 405). The 13 printed products have a mean 0.37528 and span 4.13 per cent; the product of platinum is printed 0,3740 where the specific heat times the weight is 0.350424 <!-- code: code/ch12/units.py §5 -->. Twelve of the 13 weights equal the weights of Berzelius's *Essai* of 1819 divided by 100 and multiplied by 1, 3/4, 1/2, 1/3 or 1/4, within 0.22 per cent; the memoir names no source for any weight <!-- code: code/ch12/units.py §6 -->. The chapter reads this memoir from its apparatus (the law of cooling that won the prize of Monday 16 March 1818), its companion papers (Petit on machines; Berzelius and Dulong on water), its first judgements, and the work that Dulong did alone after Petit's death: the ratio of the specific heats of gases from the pitch of a pipe (1829), the steam to 23.934 atmospheres (1830) and the note of 1838. It shows the authors' words, what each page proves, and where it does not.[^120-4]

The chapter has nine episodes. Each adds one dated document and one counted or computed quantity, and says what stays open:

- 12.1: the mercury and air thermometers, 1815 to 1818: mercury minus air at 300 degrees is 8 1/3, then 8.23, then 7.30; the prize of Monday 16 March 1818.
- 12.2: the law of cooling in print, 1818: the law in vacuum with a = 1.0077 (1.007665 from the printed 1.165 per 20 degrees), the contact law with an exponent 1.233, the seven laws and their printed errors.
- 12.3: Petit's paper on machines, 1818: 17 and 72.2 kilogram-metres from one passage of heat (4.25 times).
- 12.4: Berzelius and Dulong, August 1818 to 1820: the letter of 1 March 1819 and the paper on water: 12.488 parts of hydrogen per 100 of oxygen (printed mean) against 12.4843.
- 12.5: Monday 12 April 1819: the table of page 403 and the law of page 405: 13 products, 4.13 per cent, platinum 0,3740 against 0.350424.
- 12.6: 1819 to 1821: the weights against the *Essai* of Berzelius, the first judgements, and Petit's death.
- 12.7: 1823 to 1829: Dulong's pipe: k = 1,421 for air, the compression heat 0,421, and a printed date that is a Sunday.
- 12.8: 1823 to 1830: the ordinance, the commission and the steam to 23.934 atmospheres at 224.15 degrees; Boyle's rule to 27 atmospheres.
- 12.9: 1838: Dulong's death, the papers that Arago found, a scrap in the ashes and the table of heats of combustion.

The chapter does not write "the law of Dulong and Petit" as a phrase of 1819 to 1822: the authors write "la loi" and "notre loi", and no print read has the phrase. It does not write that they "corrected" Berzelius's weights, or that "tellurium and cobalt were wrong": no document says so, and the memoir names no weight as changed. It does not write that the products are "exactly" equal as a measured result: the print says "exactement", and the table has a spread of 4.13 per cent on weights that the authors chose. It does not write that the memoir shows specific heats rising with temperature: that is in the prize memoir (iron, p. 148) and not in the memoir of 1819. It does not write "Arago and Dulong" as the printed authors of the steam text: its head prints no name. It does not write "Dulong's 1,410": that is Rankine's own reduction, and Dulong prints 1,421. It does not write that Dulong lost an eye and fingers in an explosion of nitrogen chloride in 1811: the speech names neither the substance nor a year. It does not write that Petit died of tuberculosis or taught at a lycée, that Dulong and Petit divided the work, or that Berzelius visited Dalton in 1818 or quarrelled with him. It does not name 1817 as the year of the prize memoir, and it does not call Dulong's work of 1829 the first measurement of the ratio of the specific heats. It makes no claim of priority between Dulong and Petit, between Berzelius and Dulong for the density of hydrogen, or for the law of atomic heats.[^120-5]

### Results that the chapter takes from outside

- **From chapter 11 (join 0; proved there).** Delaroche and Bérard's measures of the specific heats of gases (*Annales de chimie* 85, 1813: air 0.2669 against water per equal weight; the memoir of 1819 names "MM. Laroche et Berard" at pp. 398 and 406; Dulong prints their numbers as column 11 of his table of 1829); Laplace's theorem that the speed of sound is Newton's speed times the square root of the ratio $k$ of the two specific heats, and the relation of Poisson between temperature and volume in a sudden change (both proved in chapter 11); the experiments of Clément and Desormes and of Gay-Lussac and Welter on $k$ (chapter 11). Chapter 12 uses these as premises, states each as the author prints it, and says where the author cites a demonstration and does not give one.
- **From chapter 9.** Dalton's weights of 1808 (Plate IV: hydrogen 1, oxygen 7: 9:L-T9-9) and his use of the word "atom" (9:L-T9-11). The memoir of 1819 describes an idea of Dalton in its own words (p. 397; p. 398, "C'est ce que M. Dalton a fait") and rejects it; the sentence is not Dalton's sentence of 1808, and the memoir cites no title or page of his.
- **From chapter 10.** Berzelius's table of 47 bodies with oxygen = 100 (May 1814: 10:L-R10-14), and Berzelius's arrival in Paris on Monday 24 August 1818 (the sheet BZ10). Avogadro takes the water weights of Berzelius and Dulong in 1821 and quotes "MM. Petit et Dulong" (10:L-R10-34 and 10:L-R10-35). Dulong's note of 1829 names Avogadro once (p. 129), in one line.
- **From chapters 3 and 7.** The specific heat $c$ of a body per unit weight with water = 1, the quantity of heat $Q$, and the method of mixtures (chapters 3 and 7); Laplace and Lavoisier's measures, which the memoir of 1819 names as reliable (pp. 398 and 409).
- **From chapters 1, 4 and 5.** Boyle's and Mariotte's rule $pV$ = constant (chapter 1); the force of steam $e$ and the ordinary engine (chapter 4); the weight of a volume of air (chapter 5).
- **Proofs added by this chapter, in the smallest setting.** The functional equation behind the law of cooling in vacuum (12.2), the step from the specific heat of a body to the heat of a particle (12.5), the relation between pitch, speed and $k$ in the pipe and the heat of a sudden compression (12.7). A modern statement is given only with its assumptions and only where the memoir has a gap.
- **Not proved here: the law of atomic heats.** The memoir of 1819 derives nothing: the law is a regularity of 13 products with a printed spread of 4.13 per cent <!-- code: code/ch12/units.py §5 -->, and the authors state it as a law. No proof is invented. The statement of a heat per atom that holds at high temperature and fails at low temperature needs a model of the solid; it is proved in a later chapter (the list of chapters puts the later history at chapters 28 and 38).
- **Not used:** chapter 13 (Carnot cites Petit's paper at p. 86, and Clapeyron takes from Dulong the compression heat 0,421 and from the steam text the pressures to 224 degrees), chapter 14 (Regnault, a date only), chapters 15 and 17 (Clausius and Rankine use $k$ = 1,421 of Dulong; Rankine's 1·410 is his own reduction), chapter 21 (the rule that fixes atomic weights). One line each, at the end of 12.9.

### Results that the chapter proves

| No. | Result | Status | Episode |
|---|---|---|---|
| (12.1) to (12.29) | Mercury minus air at 300 degrees, 8 1/3, 8.23, 7.30; the table of 8 rows with every input at its half-unit; the revisions 0.10333 and 0.93; the eight pairs of p. 118 (means -32.452 and -32.42); the worked measurement of p. 134 (5550.5 against 5550); the scale of uniform dilatation (204.61, 314.15); the dates of the prize (1008, 14, 1022 days) | [measured finding]; [second-hand figure]; [historical claim] | 12.1 |
| (12.40) to (12.84) | The law in vacuum $\mathcal V = \mu a^{\theta}(a^{\Delta t}-1)$, with $a$ = 1.007665 from 1.165 per 20 degrees; its proof; the time law; the contact law with $b$ = 1.2327 and $\chi$ = 0.4500, 0.3796, 0.5170, 0.5008; the radiating ratio 5.707; iron 10.93 and 14.30 per cent; the printed errors | [model of the time, with a calculation]; [derivation inside the model of the time]; [measured finding] | 12.2 |
| (12.100) to (12.114) | 1700 cm$^3$ against 10 m: 17 kilogram-metres; 666 g of water against 2500 g of air: 72.19 against 72.2; 4.247 times; the paddle wheel with its maximum at $x = u/2$ | [derivation inside the model]; [second-hand figure] | 12.3 |
| (12.130) to (12.164) | The three weighings of p. 389 with every input at its half-unit; the printed mean 12.488 against 12.4843; the hydrogen atom 6.244; 1/15.97 against "presque un douzième"; the letter of 1 March 1819 (88.94 : 11.06 gives 12.435); the *Essai* 12.435 | [measured finding]; [comparison by this book] | 12.4 |
| (12.180) to (12.224) | The 13 products: mean 0.3752846, spread 4.130 per cent, 7 within 1 per cent and 11 within 2; platinum 0.350424 against 0,3740; three readings of platinum (4.130, 8.722, 4.129); the heat of a particle $\mathcal C_X = c_X m_X$ | [measured finding]; [regularity with no derivation]; [comparison by this book] | 12.5 |
| (12.240) to (12.284) | The weights against the *Essai*: 12 of 13 within 0.22 per cent of a factor; products 3.9812 against 1.04218; five rows with a non-integer count of oxygen atoms; the selection test; the dates 436, 239, 675 days; Petit's death | [comparison by this book]; [reconstruction by this book]; [historical claim] | 12.6 |
| (12.300) to (12.354) | $k$ from the pitch: air 1.4216 (print 1,421); the eleven values of $k'$ with every input at its half-unit; the spread 0.016 (3.80 per cent of 0.421); the compression of 1/267 (0.4217 and 0.4205); the proposition of p. 156 | [measured finding]; [derivation inside the model]; [historical claim] | 12.7 |
| (12.370) to (12.414) | The steam table: 11 rows, pressures from the metres of mercury, the adopted formula at 24 atmospheres (224.02) and at 50 (265.91); Perkins 20.11 against 35; Boyle's 17 rows ($pV$ ratio 1.00766); the printed digits 233,4 and 18.872 | [measured finding]; [comparison by this book] | 12.8 |
| (12.430) to (12.444) | The dates of 1838; Hess's date in the two calendars; the combustion table (hydrogen 3106.64 mean, carbonic oxide 3130.33, ratio 1.0076) | [historical claim]; [second-hand figure] | 12.9 |

### Units and scales of the time

The chapter keeps each author's unit. It prints the author's number first and the chapter's working after it. A conversion that the source does not print is the book's own and is marked [assumption]. Every conversion of this table is computed (code tag) or is printed in the source to which it is attributed. **No modern value is used.**

| Scale or unit | Author, place | What the source prints | Conversion used by the book |
|---|---|---|---|
| Specific heat, water = 1 | Petit and Dulong 1819 | "capacité pour la chaleur", "0,0314" (platinum), "0,1880" (sulphur) | $c$ per equal weight; the table of p. 403 has four decimals |
| Weight of the atom, oxygen = 1 | Petit and Dulong 1819 | "11,16" (platinum), "2,011" (sulphur) | $m_X$ with oxygen = 1 (the memoir's footnote 2, p. 403) |
| Weight of the atom, oxygen = 100 | Berzelius, *Essai* 1819 | "1215.226" (platinum), "201.166" (sulphur) | divided by 100 to compare with the memoir; the factors 1, 3/4, 1/2, 1/3, 1/4 are the book's reading <!-- code: code/ch12/units.py §6 --> |
| Product of the two | the memoir p. 403 | "0,3740" (platinum) | $\mathcal C_X = c_X m_X$ in the chapter; the print is compared with $c \times m$ with each input at its half-unit <!-- code: code/ch12/units.py §5 --> |
| Reading of the mercury thermometer and of the air thermometer | the prize memoir 1818 | "mercure", "thermomètre à air"; Tableau 1 (p. 120) prints the air reading for each mercury reading | $t_{\rm Hg}$ and $t_{\rm air}$ with the subscript at each use; both scales read 0 at melting ice and 100 at boiling water (Tableau 1 prints 0 and 100 for both) |
| Speed of cooling | the prize memoir | "vitesse du refroidissement", degrees per minute | $\mathcal V$ in degrees per minute |
| Specific heat of a gas per equal weight, water = 1 | Laroche and Bérard 1813, as printed by Petit 1818 and Dulong 1829 | "0,267" (air); column 11 of the table of 1829 | $c_{(p)}$, at constant pressure; $c_{(V)}$ at constant volume is $c_{(p)}$ over $k$ |
| Density with air = 1 | Dulong 1829 | "1,1026" (oxygen), "0,0688" (hydrogen) | $\rho_X$, air = 1 (chapter 10) |
| Vibrations in a second | Dulong 1829 | "n" of the pipe, "seconde sexagésimale" | $\nu$ per second [assumption: the unit is the second of time; the memoir's phrase "seconde sexagésimale" is kept and not defined further] |
| Speed of sound | Dulong 1829 | "vN" 279.29 (Newton's formula), "v0" 333.0 | metres per second [assumption: the memoir's unit is the metre; the page prints no unit symbol for these] |
| Pressure | the steam text 1830 | metres of mercury (e.g. 1.62916) and atmospheres (2.14) | 1 atmosphere = 0.76 m of mercury; $p$ in atmospheres is $f/0.76$ with each input at its half-unit <!-- code: code/ch12/units.py §8 --> |
| Work | Petit 1818 | kilogram-metre (kg m) | $W$ in kg m; 1700 cm$^3$ of water is 1.7 kg <!-- code: code/ch12/units.py §3 --> |
| Heat of vaporization | Petit 1818 | "666 grammes d'eau" for one degree | the heat that raises 666 g of water by 1 degree vaporizes 1 g of water |
| Temperature of the expansion | Dulong 1829 | "0,00375" | $\beta$ = 0.00375; $1/\beta$ = 266.67 <!-- code: code/ch12/units.py §7 --> |
| Calendar | | All dates New Style. Weekdays are computed. The letter of Hess is dated Julian: 12 October 1838 (Julian) is 24 October 1838 (New Style) | 12 days <!-- code: code/ch12/units.py §9 --> |
| Modern reference | | none | none |

### Notation of the chapter

**Rules.**

1. One symbol has one meaning in the chapter. An author's letter is shown once in the author's form with its page, then in the chapter form. The prize memoir uses $V$, $m$, $a$, $b$, $c$, $t$, $\theta$ for the speed of cooling, a coefficient, a base, two exponents, an excess and a temperature; the memoir of 1829 uses $n$, $P$, $k$, $a$ and $t$ for a number of vibrations, a density, the ratio of the specific heats, a coefficient of expansion and a temperature. Where an author's letter has a different meaning in an earlier chapter of this book, the chapter uses another letter for it (the table below).
2. **Census of earlier chapters.** A search of the mathematics of chapters 1 to 10 and 17 finds every Latin letter and almost every Greek letter in use with some local meaning. The test of the chapter is therefore not whether a letter is free but whether the chapter keeps the meaning that the letter has where it recurs: $c$ (specific heat per unit weight, water = 1: chapters 3 and 7), $M$ (a mass), $p$ (a pressure: chapters 1, 4, 9 and 10), $t$ (a reading on a stated scale: chapters 3, 7 and 9), $t_C$ and $\Delta t$ (chapter 9: a centigrade reading and a difference of two readings), $V$ (a volume: chapters 1, 3, 5, 9 and 10), $e$ (the force of a vapour: chapters 4 and 9), $m_X$ and $\rho_X$ (chapter 10: the mass of one particle of the body $X$ on a unit named at each use; the density with air = 1). A letter that an earlier chapter uses with a local meaning that this chapter does not need (for example $\nu$ in chapters 1, 3, 5 and 6, or $\xi$ in chapters 1, 2, 3 and 9) is given a new meaning below, stated at its first use in each episode.
3. **A body is named by a subscript**: $c_X$, $m_X$, $\rho_X$, with $X$ the name of the body (for example $c_{\rm Pt}$ for platinum). The modern formulae of gases and of oxides are not used; a body is named as the author names it.
4. **The two thermometers.** $t_{\rm Hg}$ is a reading of the mercury thermometer and $t_{\rm air}$ a reading of the air thermometer, both with 0 at melting ice and 100 at boiling water. $t$ with no subscript is a reading on the scale that the sentence names (chapters 3, 7, 9).
5. **Cooling.** $\theta$ is the reading of the enclosure; $\Delta t$ is the excess of the reading of the cooling body over $\theta$ (the memoir's $t$, p. 252: the chapter does not use $t$ for an excess, because $t$ is a reading); $\mathcal V$ is the speed of cooling in degrees per minute (the memoir's $V$: the chapter keeps $V$ for a volume). The laws of cooling are written in these three letters.
6. **A gas in a pipe.** $\nu$ is the number of vibrations in one second (the memoir's $n$: the chapter does not use $n$, which is the number of molecules in chapter 10); $\lambda$ the wave length; $v$ the speed of sound; $v_N$ the speed from Newton's formula; $v_0$ the observed speed at 0 degrees; $\rho_X$ the density of the gas with air = 1 (the memoir's $P$); $k$ the ratio of the specific heat at constant pressure $c_{(p)}$ to the specific heat at constant volume $c_{(V)}$ (Dulong's own letter and Poisson's). $k'$ is the value of $k$ for a gas other than air. The subscripts $(p)$ and $(V)$ have brackets so that a subscript $p$ is never read as an exponent or as a constant of the contact law.
7. **Absolute reading.** $\beta$ = 0.00375 is Dulong's coefficient of expansion of gases (printed "0,00375"; $1/\beta$ = 266.67, and 267 in Petit's paper and in the compression of 1/267). $\mathcal T = t_C + 1/\beta$ is the reading counted from the point where a gas of the coefficient $\beta$ would have no volume (chapter 9 has the same idea as $\mathcal H$ for Dalton's zero of heat; here it is Dulong's number).
8. **The heat of a particle.** $m_X$ (oxygen = 1, as the memoir prints; the *Essai* has oxygen = 100 and the chapter says so each time) and $c_X$ (water = 1) give $\mathcal C_X = c_X\,m_X$, which the memoir calls the product of the specific heat and the weight of the atom (p. 403). $\mathcal C_X$ is the only calligraphic letter for a result; the other calligraphic letters of chapters 8 and 9 are local to those chapters and are not kept.
9. **Work.** $W$ is a work in kilogram-metres (Petit; the letter $W$ of chapters 1, 5 and 6 is a weight there and is not used in that sense in this chapter). In the proof of the paddle wheel (12.3) $M$, $u$ and $x$ are local letters defined at their use.
10. **Water.** $M_{\rm O}$ is the weight of oxygen lost by the oxide, $M_{\rm w}$ the weight of water formed, and $\xi = 100\,(M_{\rm w}-M_{\rm O})/M_{\rm O}$ the parts of hydrogen per 100 parts of oxygen by weight (the memoir's "hydrogène pour 100 d'oxygène", p. 389).
11. **The ratio of radiating powers.** $\psi$ is the ratio of the radiating power of glass to that of silver (the memoir's 5.707, pp. 255 and 359), and $r$ the ratio of the speeds of cooling in a gas at the pressures $2p$ and $p$ (the memoir's 1.366, 1.301, ...).
12. Fractions are printed as the author prints them ($8\tfrac13$), then reduced in the chapter's working. A decimal comma of the print is written as a decimal point in the chapter's working, and the author's form keeps the comma ("0,0314").
13. Every calculation of the chapter has its tag `<!-- code: code/ch12/units.py §n -->` beside the number.

**Symbols that were not kept.** The first list was $c_p$ (the exponent of the pressure in the contact law), $V$ (the speed of cooling), $n$, $n'$ (numbers of vibrations), $P$ (the density of a gas), $W$ (the weight of the atom) and $a$ for the coefficient 0,00375. Each clashes with an earlier chapter or with another use in this chapter. $c_p$ would be read as a specific heat at constant pressure, which 12.7 needs; the exponent of the pressure is $\chi$. $V$ is a volume in the table of the thermometers and in Boyle's series; the speed of cooling is $\mathcal V$. $n$ is the number of molecules in chapter 10; the number of vibrations is $\nu$. $P$ is a pressure in chapter 9 and $\rho_X$ is the density of chapter 10. $W$ is a weight in chapters 1, 5 and 6; the weight of the atom is $m_X$ as in chapter 10. The letter $a$ stays for the base of the law in vacuum (the memoir's $a$ = 1.0077); the coefficient of expansion is $\beta$. $T$ (chapter 4: the Fahrenheit reading of steam) is not used; the absolute reading is $\mathcal T$.

**Table of symbols.** Columns: chapter symbol | meaning | unit | author's form, with first use. "—" = the author has no symbol for it.

| Symbol | Meaning | Unit | Author's form (first use) |
|---|---|---|---|
| $c$, $c_X$ | specific heat per unit weight | water = 1 | "capacité pour la chaleur" (Petit and Dulong 1819, p. 395); "0,0314" (p. 403) |
| $m_X$ | weight of the atom of $X$ | oxygen = 1 (memoir); oxygen = 100 (*Essai*) | "poids de l'atome", "11,16" (p. 403) |
| $\mathcal C_X$ | heat of the particle, $c_X m_X$ | the product of the two units | "le produit du poids de l'atome par la capacité" (p. 403); "0,3740" |
| $t_{\rm Hg}$, $t_{\rm air}$, $t_C$ | a reading on the mercury, the air, the centigrade scale | degree | "mercure", "air" (Tableau 1, p. 120) |
| $\theta$ | reading of the enclosure | degree | "$\theta$" (prize memoir, p. 252) |
| $\Delta t$ | excess of the body over the enclosure | degree | "$t$" (p. 252) |
| $\mathcal V$ | speed of cooling | degree per minute | "$V$", "vitesse du refroidissement" (p. 252) |
| $\mu$, $a$ | coefficient and base of the law in vacuum | — | "$m$", "$a$" = "1,0077" (p. 252) |
| $b$ | exponent of the excess in the contact law | — | "$b$" = "1,233" (p. 353) |
| $\chi$ | exponent of the pressure in the contact law | — | "$c$" = "0,45", "0,38", "0,517", "0,501" |
| $r$ | ratio of the speeds of cooling at pressures $2p$ and $p$ | — | "1,366", "1,301" (air, hydrogen) |
| $\psi$ | ratio of the radiating powers of glass to silver | — | "5,707" (pp. 255, 359) |
| $p$ | a pressure | atmosphere, metre of mercury, or as the pressure of a gas in a vessel | "p" (contact law); "2,14 atm." (steam text) |
| $W$ | a work | kilogram-metre | "17 kilogrammètres", "72,2" (Petit 1818, p. 294) |
| $M_{\rm O}$, $M_{\rm w}$, $\xi$ | weight of oxygen lost, weight of water formed, hydrogen per 100 of oxygen | the weighing unit | "12,434" (Berzelius and Dulong 1820, p. 389) |
| $\nu$ | vibrations in one second | per second | "$n$" (Dulong 1829, p. 149) |
| $\lambda$, $v$, $v_N$, $v_0$ | wave length, speed of sound, Newton's speed, observed speed at 0 degrees | metre, metre per second | "279,29", "333,0" (p. 150) |
| $\rho_X$ | density of the gas $X$, air = 1 | air = 1 | "$P$"; "1,1026" (oxygen) |
| $k$, $k'$ | ratio of the specific heats of air; of another gas | — | "$k$", "1,421" (air) |
| $c_{(p)}$, $c_{(V)}$ | specific heat at constant pressure; at constant volume | water = 1 | "0,267" (air, Laroche and Bérard) |
| $\beta$ | coefficient of expansion of gases | per degree | "0,00375" (p. 149) |
| $\mathcal T$ | reading from the point of no volume of a gas, $t_C + 1/\beta$ | degree | "266,66" (1/0,00375) |
| $e$ | force of a vapour | atmosphere | "élasticité" (the steam text, p. 108) |

### Values that conflict

Where the sources give different values, the text shows each value with its source and page. It chooses none silently. Where the book compares, it marks the comparison [comparison by this book]. The sizes are computed <!-- code: code/ch12/units.py §0 to §9 -->.

**Dates.**
- The prize memoir: the title page of the volume reads 1817; the numbers are February to April 1818; the commission's report is Monday 2 March 1818 and the prize Monday 16 March 1818, 14 days later. The date on which the memoir was read or deposited is not found <!-- code: code/ch12/units.py §0 -->. The order of the names changes within three pages: Petit and Dulong in the sealed note of 2 March (p. 323), "MM. Dulong et Petit" for the prize (p. 324).
- Dulong's memoir on gases: the head prints "séance du 18 mai 1828", a Sunday; it stands in the number of May 1829 by inference. Printed date and number are 1828 and 1829.
- The steam text: the royal ordinance of **9 October 1823** (a Thursday, read on the image) against "7 octobre 1828" in the text of the OCR.
- Petit's death: **Wednesday 21 June 1820** (Biot, IMG) against 29 June (Jamin 1855, a later source); his marriage, November 1814 (Biot) against 4 November (a later source); Biot's "seize mois après son mariage" against 29 months from 4 November 1814 to 5 April 1817 and 1 day <!-- code: code/ch12/units.py §0 -->.
- Berzelius leaves Paris on **12 June 1819, a Saturday**; one source of the lives has "Monday".
- Dulong: born "au commencement de 1785" (Arago); 12 or 13 February (a later source); the funeral Friday 20 July 1838; the day of death (18 or 19 July) is not found.
- The sitting of **Monday 3 December 1838** against the header "5" (a Wednesday); Hess's "Compte rendu du 13 septembre" (a Thursday) against the sitting of Monday 17 September 1838.

**Numbers.**
- Mercury minus air at 300 degrees: **8 1/3** (1815), **8.23** (the translation of 1816), **7.30** (the prize memoir, printed 1818); at 250 degrees 5.83 then 4.95; at 200 degrees the print of 1816 has the air reading 187.05 where the difference 2.95 needs 197.05 <!-- code: code/ch12/units.py §1 -->.
- The base of the law in vacuum: **1.0077** (printed) against **1.007665** (= 1.165$^{1/20}$); 1.0077$^{20}$ = 1.1658, against the printed 1.165 <!-- code: code/ch12/units.py §2 -->.
- The pressure exponent of hydrogen: **0,315** (p. 366) against **0,38** (pp. 350 and 354); 1.301 gives 0.3796. The ratios **3,45 and 0,965** are ratios at 1 m; at 0.76 m they are 3.527 and 0.9476 <!-- code: code/ch12/units.py §2 -->. The second law: "décroissent" (p. 365) against "croît" (p. 252). The sign of the time law (p. 263).
- Petit 1818: **17** and **72.2** kg m (72.19 recomputed; 72.10 with 10/267 for the printed 0.0375); the ratio 4.247 <!-- code: code/ch12/units.py §3 -->.
- The water paper: the printed mean **12.488** against the mean of the three printed values, **12.4843** (a real difference of 0.0037: the data bound of the three inputs is 12.4838 to 12.4848); "presque un douzième" for the old 13.27 against 6.26 per cent, 1/15.97 <!-- code: code/ch12/units.py §4 -->. The density of hydrogen: **0,0695** (the letter of 1 March 1819) against **0.0687 or 0.0688** (the paper; 0.0688 is the computed value). The atom of hydrogen: 6.25 (letter) against 6.244 (paper).
- The table of 1819: the platinum product **0,3740** (printed) against $c\times m$ = **0.350424**, 6.73 per cent above; the gold weight 12,43 (the last digit is partly covered by an ink spot); the mean of the 13 products **0.37528**; spread **4.130 per cent**; max/min **1.04218**; with the *Essai* weights the products span **3.9812** <!-- code: code/ch12/units.py §5, §6 -->.
- Dulong 1829: $k$ = **1,421** (air), oxygen 1,413 to 1,417, hydrogen 1,405 to 1,409 (spread 0.016, 3.80 per cent of $k-1$ = 0.421); the OCR "0,00575" for **0,00375**; the note p. 155 with the OCR "0,421 : 0,557".
- The steam text: **233,4** (p. 108) for 223.3 (Roche's formula at the thirtieth row; a difference of 10.10); "0°,4" for the largest departure, where the largest is **0.73** (the first row); the Boyle experiments: **39** printed, **42** rows counted; the print 18.872 where 501.3 × 76 / 2023.666 = 18.8266 <!-- code: code/ch12/units.py §8 -->. The reduction "1·410" is Rankine's, not Dulong's.
- The number of rows of the table for which the *Essai* implies a non-integer count of oxygen atoms: five (bismuth 1.5, gold 1.5, iron 1.5, silver 0.499, cobalt 0.667) <!-- code: code/ch12/units.py §6 -->.

**Words.** The memoir of 1819 has "atome" (pp. 395 to 413) and no definition of "atome", "molécule" or "particule"; Dulong's memoir of 1829 (47 pages, 113 to 159) has no "atome". "Quelque chose d'arbitraire" is on p. 404, not on p. 405.

### Uncertainty: the method for each measured finding

The rule of this chapter is the rule of chapters 6 to 10 with no exception: a bound comes from the half-unit of the last printed digit of every printed input of the computation (never from the digits of the result, and never from only some of the inputs). A range over a premise is a sensitivity and is called so. Petit and Dulong print no uncertainty for the table of 1819; Dulong prints, for each $k$, the sentence that attributes the differences to experimental error (p. 154); the steam text prints no bound; every bound below is the book's. <!-- code: code/ch12/units.py §1 to §9 -->

| Finding | Raw data and their printed unit | Method | Bound |
|---|---|---|---|
| Air reading for each mercury reading (12.1) | the volume $V$ of one mass of air to 4 decimals (half-unit 0.00005) and $V(100)$ = 1.3750 | $100\,(V-1)/(V(100)-1)$, both inputs at the half-unit | at 300 degrees 292.641 to 292.746 (print 292.70, U and D); at 200 degrees 197.0004 to 197.0796 (print 197.05, U and D); at 360 degrees 349.940 to 350.060 (print 350.00, H and D) |
| Means of the eight pairs of p. 118 (12.1) | eight readings to 0.01 (half-unit 0.005) | all eight at the half-unit | mercury -32.4575 to -32.4475 (print -32.452, H and D); air -32.425 to -32.415 (print -32.42, H and D) |
| Scale of uniform dilatation (12.1) | the denominators 5550, 5425, 5300 (counts of the print, half-unit 1/2 each) | $t \times 5550 / N$ | 204.589 to 204.627 (print 204.61, H and D); 314.121 to 314.181 (print 314.15, H and D) |
| Radiating ratio 5.707 (12.2) | 2.374 and 0.416 (half-units 0.0005 and 0.0005) | the quotient | 5.6987 to 5.7148 (computed 5.7067; print H and D) |
| 72.2 kg m (12.3) | 1925 dm$^3$ (printed) and 0.0375 m | the product | 72.0725 to 72.3025 (computed 72.1875; print H and D). A sensitivity (not a bound): 72.097 with 10/267 for the printed 0.0375 |
| Hydrogen per 100 of oxygen, p. 389 (12.4) | the loss of oxygen and the weight of water, 3 decimals (half-unit 0.0005 each) | $(M_{\rm w}-M_{\rm O})/M_{\rm O}$ | first weighing 12.4200 to 12.4464 (print 12.434, U and D); second 12.5917 to 12.6114 (12.601, U and D); third 12.4053 to 12.4310 (12.418, H and D) |
| The printed mean 12.488 (12.4) | the three printed values 12.434, 12.601, 12.418 | the mean of the three, each at its half-unit | 12.4838 to 12.4848 (computed 12.4843). **The print 12.488 lies outside the bound: a real difference of 0.0037** |
| Letter of 1 March 1819 (12.4) | 11.06 and 88.94 (half-unit 0.005 each) | 11.06 / 88.94 | 12.4290 to 12.4417 (computed 12.4354; the *Essai* prints 12.435, H and D) |
| Hydrogen atom 6.244 (12.4) | 12.488 (half-unit 0.0005) | half | 6.24375 to 6.24425 (print H and D) |
| The 13 products against $c \times m$ (12.5) | each $c$ (half-unit 0.00005) and each weight (half-unit 0.005, 0.0005 or 0.00005 by its digits) | the product with both inputs | 12 rows inside their bound; platinum: $c \times m$ 0.350424, bound 0.349709 to 0.351139, print 0.3740 outside (a real difference). The half-unit of one printed product is 0.0133 per cent of the mean; the spread 4.130 per cent is 310 half-units |
| The factor of each weight against the *Essai* (12.6) | each memoir weight and each *Essai* weight at its half-unit | $m_{\rm memoir} / (m_{\rm Essai}/100)$ | the factor lies inside the bound in 9 of 12 rows; outside it, by the digits of the print, in silver, nickel and sulphur (the three rows where the print is a truncation of the product of the *Essai* weight and the factor); the largest distance from a factor is nickel, 0.204 per cent |
| $k$ of air (12.7) | 333.0 and 279.29 (half-units 0.05 and 0.005) | $(v_0/v_N)^2$ | 1.42112 to 1.42208 (computed 1.42160; print 1,421, U) |
| The eleven values $k'$ (12.7) | 1.421, the density, $n'$, $n$ = 500.4, and the two temperatures, each at its half-unit | $k' = k\rho\,(\nu'/\nu)^2\,(1+\beta t)/(1+\beta t')$ | for oxygen 1.4100 to 1.4222 (print 1,415), 1.4118 to 1.4240 (1,417), 1.4077 to 1.4198 (1,413); hydrogen 1.4029 to 1.4165 (1,409) and 1.3990 to 1.4126 (1,405); the print lies inside every bound (D) |
| Pressures from metres of mercury (12.8) | $f$ in metres (4 or 5 digits) | $f/0.76$ | at 18.1894 m: 23.933355 to 23.933487 (print 23.934, U); the other ten rows are H or U and D |

### Numbering of the chapter

- Equations: `\tag{12.k}`. Each episode has a fixed block. A number in this table is fixed and is not moved. A reserved number of the block, or a letter after a fixed number (for example (12.41a)), is free for the author of that episode.
- Notes: `[^12k-n]` in episode 12.k (k = 1 to 9); `[^120-n]` in the chapter head (Part 1).
- Results of chapters 1 to 11 are cited as the texts of those chapters give them; chapter 11 is cited as "(proved in chapter 11)".

| Episode | Place, years | Block | Fixed numbers |
|---|---|---|---|
| 12.1 | Paris, 1815 to 1818 (the thermometers; the prize) | (12.1) to (12.39) | (12.1) to (12.29) |
| 12.2 | Paris, 1818 (the law of cooling in print) | (12.40) to (12.99) | (12.40) to (12.84) |
| 12.3 | Paris, July 1818 (Petit's 17 and 72.2 kg m) | (12.100) to (12.129) | (12.100) to (12.114) |
| 12.4 | Paris and Arcueil, 24 Aug. 1818 to 1820 (the water) | (12.130) to (12.179) | (12.130) to (12.164) |
| 12.5 | Paris, 12 Apr. 1819 (the table of p. 403; the law of p. 405) | (12.180) to (12.239) | (12.180) to (12.224) |
| 12.6 | 1819 to 1821 (the weights; the judgements; Petit's death) | (12.240) to (12.299) | (12.240) to (12.284) |
| 12.7 | Paris, 1823 to 1829 (Dulong's pipe) | (12.300) to (12.369) | (12.300) to (12.354) |
| 12.8 | Paris, 1823 to 1830 (the ordinance; the steam; Boyle) | (12.370) to (12.429) | (12.370) to (12.414) |
| 12.9 | Paris, 1838 (the death; the papers; the table) | (12.430) to (12.459) | (12.430) to (12.444) |

<!-- Notes of Part 1 -->

[^120-1]: Biot's report on the paper of 1815, *Bulletin des sciences par la Société philomathique*, June 1815, pp. 107 to 112 (the figure 8 1/3 at 300 degrees; IMG); the head of the translation reads "29 mai 1815" (OCR). Annales de chimie et de physique 7, pp. 322 to 324: Fourier's commission, "digne du prix" (Monday 2 March 1818; the note names "M. Petit, professeur à l'École polytechnique, et M. Dulong, professeur à l'École royale d'Alfort", p. 323, IMG) and the prize "MM. Dulong et Petit" (Monday 16 March 1818, p. 324, OCR); p. 113, note 1 (IMG). Annales 10, p. 395: "(Présentées à l'Académie des Sciences le 12 avril 1819.)" and p. 429: "M. Dulong lit les *Recherches* qu'il a faites en commun avec M. Petit" (IMG). Weekdays and intervals are computed <!-- code: code/ch12/units.py §0 -->. 12:L-C12-1 to L-C12-6; 12:L-A12-1; 12:V12-4, V12-5. Type D.

[^120-2]: Biot's notice on Petit, Annales de chimie et de physique 16, pp. 327 to 335 (read Thursday 15 February 1821; IMG): Vesoul, 2 October 1791. Arago, speech at the grave, 20 July 1838, printed in the *Notices biographiques* 3 (1855), pp. 581 to 585 (p. 582: Rouen, "au commencement de 1785"; IMG). The École royale d'Alfort is named at p. 323 of Annales 7 (IMG). Berzelius, *Reseanteckningar* (1903), p. 184 (Arcueil; IMG) and Annales 15, p. 387 (the laboratory of Berthollet; OCR). Hess's letter of 12 October 1838 (Julian), *Comptes rendus* 7 (OCR). 12:V12-1 to V12-3. Type D for Biot and for the speech of 1838 (printed 1855); the dates of birth from a later source are not documents of the time.

[^120-3]: The lives and ties: 12:V12-1 to V12-23 and the tie events; Dulong's printed letter to Gay-Lussac, Annales 8, pp. 103 to 104 ("la profonde estime et l'amitié sincère"; OCR); Berzelius gave Dulong "ett halft exemplar af tabellerna" before Friday 15 January 1819 (*Reseanteckningar* p. 181; IMG). The addressee of the letters (C. Palmstedt) and the place (Arcueil) are inferences. Type D.

[^120-4]: Petit and Dulong, "Recherches sur quelques points importans de la théorie de la chaleur", Annales de chimie et de physique 10, pp. 395 to 413 (p. 403 the table, p. 405 the law, both IMG; the head prints "Par MM. Petit et Dulong"). Berzelius, *Essai* (Paris, Méquignon-Marvis, title page 1819; the day of issue is not found). The comparison of the weights is by this book <!-- code: code/ch12/units.py §6 -->; 12:L-A12-1 to L-A12-9. Type D for the prints; the comparison is a [comparison by this book].

[^120-5]: Each phrase named here was searched in the pages read and in the notes of the sheets; none was found as a document of the time. A negative of this kind is an absence in the pages read, not a claim that no such text exists. Type H.

---

# Part 2. The equation blocks of each episode (frame, internal)

Each item has up to six parts: **S** the statement with its status label; **O** the original form with the page; **C** the form in chapter symbols; **D** the data the proof needs; **G** the gaps to name; and the tag `[units.py §n]`. "units.py §n" is the section of `code/ch12/units.py` that fixes the number (§0 dates, weekdays, intervals, ages; §1 to §9 the episodes 12.1 to 12.9). A writer copies the numbers from here and puts `<!-- code: code/ch12/units.py §n -->` next to each. "Reserved" numbers are free for the writer of that episode. Each episode has the three parts of design 3.4: Situation, Work, Consequence. A writer who needs a number that is not here writes a script in `code/ch12/`, runs it, and tags the number.

Rule for the layers of a proof: Layer 1 is the original argument, with page numbers and each gap named "Gap: ...". Layer 2 is the modern proof, written only where Layer 1 has a gap. The phrases "it can be shown" and "obviously" are not used. Where an author prints no uncertainty, the writer prints the method and the bound of Part 1 as "[measured finding]" item 4. A bound comes from the half-unit of every printed input; a range over a premise is a sensitivity and the text calls it so. Two kinds of count answer two questions and are never merged: the flags of the fixed-tolerance scripts of step 6 (the "old flags") and the real differences of the all-inputs rule (Part 4.4).

**Status of every label of a page.** "IMG" = a page image seen by an agent of step 6 or by the plan writer; "OCR" = text only; "SEC" = a later source (not a document of the time). A writer does not print a quotation marked OCR as a page-checked quotation and marks it "(OCR; page image not seen)" in the note. The long s of the print is not copied. The mark of each quotation is the one that the ledger row, the lives sheet, the evidence file or the plan gives.

**Symbols in a block.** Only the closed list of Part 1. The modern formulae of gases are not used. No modern number is used.

**What this frame does not decide.** The date of reading of the prize memoir; the month of the numbers of 1819 and 1829; the day of issue of the *Essai*; the date of reading of the joint paper on water; Dulong's day of birth and of death and his marriage; the members and the day of the steam commission of 1823; pages 110 and 111 of tome 43. A writer prints each as open (Part 4.6).

---

## 12.1 Paris, 1815 to 1818. The table that moved, and the prize (block (12.1) to (12.39))

**Situation (first paragraph).** Join 0 (Part 3, provisional): the object (the specific heat of a gas), one person (Gay-Lussac) and one dated document (*Annales de chimie* 85, 1813); the time steps back from 1823 to 1815, and the paragraph says so. Persons: Dulong, Petit (core); Fourier (the rapporteur), Biot (the report of 1815). Monday 29 May 1815: a paper on the expansion of gases and the mercury and air thermometers is read at the Institut (the translation's head; OCR); Biot's report in the *Bulletin* of June 1815 (IMG) puts the laws of cooling as the aim. The prize "relatif à la marche des thermomètres et aux lois du refroidissement" (p. 322, IMG). Ages: Petit 23 y 7 m 27 d on 29 May 1815, 26 y 5 m 14 d on 16 March 1818; Dulong 33 y 1 m 4 d on 16 March 1818 by the date 12 February 1785 [units.py §0]. Ties: Dulong and Petit, the "communauté de travail qui s'était établie entre lui et M. Dulong" (Biot, p. 335, IMG; 12:V12-5); Petit named a member of the Société philomathique on Saturday 21 February 1818, 23 days before the prize (Biot p. 328, IMG) [units.py §0].

**(12.1) The air reading.** [reconstruction by this book] S: in Tableau 1 (p. 120, IMG) the printed air reading for each mercury reading is $100\,(V-1)/(V_{100}-1)$ with $V$ the printed volume of one mass of air ($V$ = 1 at 0) and $V_{100}$ = 1.3750. The eight rows: mercury -36, 0, 100, 150, 200, 250, 300, 360 with $V$ = 0.8650, 1.0000, 1.3750, 1.5576, 1.7389, 1.9189, 2.0976, 2.3125 and air -36, 0, 100, 148.70, 197.05, 245.05, 292.70, 350.00. All eight prints lie inside the data bound (flags: HD for -36, 0, 100, 360; UD for 150, 200, 250, 300) [units.py §1]. G: the memoir's own formula is not reproduced; the relation is this book's reading of the table.

**(12.2) The differences.** [measured finding] S: mercury minus air is 1.30, 2.95, 4.95, 7.30, 10.00 at 150, 200, 250, 300, 360 degrees [units.py §1].

**(12.3) 1815.** [measured finding; second-hand figure] S: mercury minus air at 300 degrees is 8 1/3 (Bulletin, June 1815, p. 110, IMG); the air reading is 300 - 25/3 = 875/3 = 291.67 [units.py §1]. O: the Bulletin's own words and page are copied by the writer.

**(12.4) 1816.** [second-hand figure] S: the German translation of 1816 (a translation of a translation; Ostwald's Klassiker no. 44) has the air readings 148.70, 187.05, 244.17, 291.77 at mercury 150, 200, 250, 300 and the differences 1.30, 2.95, 5.83, 8.23. The print 187.05 does not agree with the difference 2.95, which needs 197.05 [units.py §1]. G: Annales tome 2 (1816), the first printing, is not found.

**(12.5) The revisions.** [comparison by this book] S: at 300 degrees 25/3 - 8.23 = 31/300 = 0.10333 (1815 to 1816); 8.23 - 7.30 = 0.93 (1816 to 1818); at 250 degrees 5.83 - 4.95 = 0.88; the air reading for mercury 300 is 292.70 in 1818 and 291.77 in 1816, a difference of 0.93 [units.py §1]. G: the cause of the revision is not printed.

**(12.6) The eight pairs of p. 118.** [measured finding] S: footnote (1) gives eight pairs of readings near -32 degrees (mercury: -36.29, -34.72, -33.31, -32.27, -31.63, -31.26, -30.46, -29.68; air: -36.18, -34.84, -33.40, -32.13, -31.54, -31.04, -30.59, -29.64). The mean of the mercury readings is -12981/400 = -32.4525 (print -32.452, H and D); of the air readings -32.42; the mean difference is -13/400 = -0.0325. Five of the eight differences are negative and three positive [units.py §1]. G: the fixed-tolerance script of step 6 flags the printed mean and the printed difference at its tolerance 0.0005; the all-inputs bound does not (2 old flags, 0 real differences).

**(12.7) The worked measurement of p. 134.** [measured finding] S: at 100 degrees $h$ = 0.58250 - 0.03855 = 0.54395 and $h'$ = 0.58250 - 0.02875; $h'-h$ = 0.00980; the coefficient $(h'-h)/(100\,h)$ is the reciprocal of 5550.5, where the memoir prints 5550 [units.py §1]. G: the meaning of the three numbers (the reference height and two readings) is to be read from the image by the writer.

**(12.8) The scale of uniform dilatation of mercury (Tableau 2).** [measured finding] S: air 100, 200, 300 correspond to 100, 204.61, 314.15 with the denominators 5550, 5425, 5300; the prints are inside the bound (H and D) [units.py §1].

**(12.9) The air extremes.** [comparison by this book] S: the hydrogen value 2.1003 of the footnote of pp. 122 to 123 lies between the printed air extremes 2.0948 and 2.1027 [units.py §1]. G: the quantity the numbers measure is to be read from the image.

**(12.10) The mercury reading at air 300.** [comparison by this book] S: by linear interpolation between the rows 292.70 and 350.00 of Tableau 1, the mercury reading at air 300 is 307.64; p. 137 prints 307.64 [units.py §1].

**(12.11) Dates.** [historical claim] S: Monday 29 May 1815 to Monday 2 March 1818: 1008 days; to Monday 16 March 1818: 1022 days; 2 March to 16 March: 14 days; Saturday 21 February 1818 to the prize: 23 days; Monday 16 March 1818 to Monday 12 April 1819: 392 days [units.py §0].

**(12.12) The commission and the prize.** [historical claim] S: Monday 2 March 1818, Fourier's report, "digne du prix"; the sealed note names "M. Petit, professeur à l'École polytechnique, et M. Dulong, professeur à l'École royale d'Alfort" (p. 323, IMG); Monday 16 March 1818, the prize to "MM. Dulong et Petit" (p. 324, OCR); the cahier of February carries the footnote of 16 March (p. 113) and a "Note ajoutée" (p. 154). The order of the names is Petit-Dulong in the notice of 2 March and in the head of 1819, Dulong-Petit on the head of the prize memoir (pp. 113, 225, 337); the Bulletin of 1815 prints the order Dulong-Petit in its title and Petit-Dulong in its body (mark 9 of the chapter 12 section of the ledger). 12:L-C12-1 to L-C12-6.

**(12.13) to (12.29): reserved.** (12.30) to (12.39): reserved.

**Proofs to write (12.1).** The air reading from the volume (12.1); the revisions (12.5); the mean of eight pairs with the half-unit; the measurement of p. 134 with its denominator; the scale of uniform dilatation. Layer 1: the memoir's own arithmetic on pp. 118 to 137; Layer 2: none (arithmetic on printed numbers).

**Measured findings (four items each).** Mercury minus air: (1) the volume of the air thermometer; (2) Tableau 1; (3) "marche des thermomètres" (the authors' words from p. 322 and the table); (4) the bound of (12.1); no uncertainty is printed.

**Ties used.** Dulong and Petit (12:V12-5, with Biot p. 335, IMG); Petit and the Société philomathique (12:V12-4). **Not found:** the programme of the prize, Fourier's report, the other commissioners, the date the memoir was sent in, the first printing of tome 2 of 1816.

**Consequence (last paragraph).** The same cahiers carry the law of cooling that the prize crowned: 12.2.

**Notes.** [^121-n]. Rows 12:L-C12-1 to L-C12-6, 12:V12-4, V12-5, V12-15.

---

## 12.2 Paris, 1818. The law of cooling in print (block (12.40) to (12.99))

**Situation (first paragraph).** Join 1: the prize memoir, whose head prints "Par MM. DULONG et PETIT (1)", in tome 7. Persons: Dulong, Petit; Richmann, Newton, Laroche (named). The memoir has two parts, pp. 113 to 154, then pp. 225 to 264 and 337 to 367, in three cahiers; reprint in the *Journal de l'École polytechnique*, tome 11, 18th cahier, pp. 189 to 294 (not used for quotations: OCR only; it repeats the 0,315 and the "décroissent") (Part 4.2).

**(12.40) The assumption of Newton.** [historical claim] S: the authors call Newton's statement an assumption "à priori" (p. 225) and name the law "loi de Richmann" from p. 227. G: the earlier papers were not opened by the step 6 agent; the history of the law in chapters 3, 8 and 9 is cited by those chapters.

**(12.41) The law in vacuum.** [model of the time, with a calculation] S: $\mathcal V = \mu\,a^{\theta}\,(a^{\Delta t}-1)$ with the base $a$ = 1.0077 (p. 252, IMG). O: the memoir writes $V = m\,a^{\theta}(a^{t}-1)$. C: the chapter's letters of rule 5 of the notation. The constant $\mu$ depends on the body (glass 2.037 at $\theta$ = 0; silver 0.357).

**(12.42) Layer 1 of the law.** [derivation inside the model of the time] S: the speed of cooling in vacuum is the difference of two functions of the reading, $\mathcal V = F(\theta+\Delta t) - F(\theta)$ (the form the plan gives for the argument of p. 252). G: the memoir states the exponential form as the result of its experiments. The step from finite readings to a derivative in $\Delta t$ needs that $\mathcal V$ is differentiable in $\Delta t$ at 0; the data of a table cannot establish that.

**(12.43) Layer 2: the exponential form.** [exact theorem with its conditions] S (to prove): let $F$ be differentiable with $F'$ continuous and positive on an interval. Suppose that for every $h$ there is a number $g(h)$ with $\mathcal V(\theta+h,\Delta t) = g(h)\,\mathcal V(\theta,\Delta t)$ for all $\theta$ and $\Delta t$ (the printed fact that the speed rises by the same factor for every 20 degrees of $\theta$ whatever $\Delta t$). Then $F'(\theta+h)F'(0) = F'(\theta)F'(h)$; hence $F'(x) = F'(0)\,a^{x}$ for some $a>0$; hence $F(x) = (F'(0)/\ln a)\,a^{x} + \text{const}$ and $\mathcal V = \mu a^{\theta}(a^{\Delta t}-1)$ with $\mu = F'(0)/\ln a$. D: the steps are (1) differentiate at $\Delta t$ = 0; (2) set $\theta$ = 0 to find $g(h) = F'(h)/F'(0)$; (3) the function $y = F'/F'(0)$ is continuous and positive with $y(x+h) = y(x)y(h)$; (4) $y(nx) = y(x)^n$, so $y(p/q) = y(1)^{p/q}$ on the rationals, and by continuity $y(x) = y(1)^x$; (5) integrate. SymPy checks (units.py §2): $F(\theta+t)-F(\theta) = m a^{\theta}(a^{t}-1)$ for $F = m a^{\theta}$; $F'(\theta+t)F'(0) = F'(\theta)F'(t)$ for $F' = n a^{\theta}$; $\mathcal V(\theta+20,t)/\mathcal V(\theta,t) = a^{20}$; the differential equation $y' = \lambda y$ has the solution $Ce^{\lambda x}$ with $a = e^{\lambda}$ [units.py §2]. G: the step (4) needs the continuity of $F'$, which the data do not give.

**(12.44) The value of $a$.** [measured finding] S: the factor 1.165 for 20 degrees gives $a$ = 1.165$^{1/20}$ = 1.007665; the footnote prints 1.0077 and "(1,00375)^2 = 1.00751" (1.00375$^2$ = 1.007514); 1.0077$^{20}$ = 1.1658, not 1.165. The calculated columns of the memoir follow $a$ = 1.00766, not 1.0077 [units.py §2]. G: do not compute a table from 1.0077 and compare it with the printed columns.

**(12.45) The coefficients.** [measured finding] S: $\mu\,a^{\theta}$ is 2.037, 2.374, 2.766, 3.222, 3.754 for $\theta$ = 0, 20, 40, 60, 80 (the product of 2.037 and 1.165$^{\theta/20}$ agrees with the print within 0.003); for silver 0.416 and 0.658 at $\theta$ = 20 and 80 from 0.357. The small-excess slope at $\theta$ = 0 is 2.037 $\ln a$ = 0.015555 degree per minute per degree [units.py §2].

**(12.46) The observed and calculated columns.** [comparison by this book] S: five series (glass at $\theta$ = 0, 20, 40, 60, 80) of observed and calculated speeds; in four rows the printed calculated speed differs by more than 0.015 from $\mu(a^{\Delta t}-1)$ computed with $a = 1.165^{1/20}$ (the fixed-tolerance script flags 4) [units.py §2]. G: the series are tabulated in the cooling table of the evidence file.

**(12.47) The tests of Richmann.** [comparison by this book] S: $\mathcal V(200)/\mathcal V(100)$ = 7.40/2.30 = 3.2174, which the memoir calls "plus que triple" (this exceeds 3); $\mathcal V(240)/\mathcal V(80)$ = 10.69/1.74 = 6.1437, "environ six fois" [units.py §2].

**(12.48) The enclosure ratios.** [comparison by this book] S: for neighbouring enclosures 0 and 20, 20 and 40, 40 and 60, 60 and 80 degrees the ratios of the observed speeds at equal excess have the counts 9, 10, 8, 8 and the means 1.1674, 1.1601, 1.1679, 1.1598 (minimum 1.1437, maximum 1.2087), against the printed 1.165 [units.py §2].

**(12.49) The radiating ratio.** [measured finding] S: 2.374/0.416 = 5.707 (computed 5.7067; bound 5.6987 to 5.7148; print H and D) (pp. 255 and 359, OCR) [units.py §2].

**(12.50) The time law.** [derivation inside the model of the time] S: $x = \ln\!\big((a^{t}-1)/a^{t}\big)/(M\ln a) + \text{const}$ is the integral of $dt/(M(a^{t}-1))$; SymPy: $d/dt\,[\ln((a^t-1)/a^t)/(M\ln a)] = 1/(M(a^t-1))$ [units.py §2]. G: the signs of the time law on p. 263 differ; the writer shows the print and does not correct it.

**(12.51) The contact law.** [model of the time, with a calculation] S: $\mathcal V = \mu_X\,p^{\chi}\,(\Delta t)^{b}$ with $b$ = 1.233 (pp. 353, 354, 365, IMG): doubling the excess multiplies the speed by 2.35, and $b = \ln 2.35/\ln 2$ = 1.2327; $2^{1.233}$ = 2.3500 within 0.005 [units.py §2].

**(12.52) The pressure exponent.** [measured finding] S: $\chi = \log_2 r$ for $r$ = 1.366 (air), 1.301 (hydrogen), 1.431 (carbonic acid), 1.415 (olefiant gas) gives 0.4500, 0.3796, 0.5170, 0.5008; the print has 0,45, 0,38, 0,517, 0,501 and, once, 0,315 for hydrogen (p. 366), which lies 0.0646 below 0.3796. The means of the printed lists of ratios are 1.3594 (air, 31 values) and 1.2996 (hydrogen, 25 values), against the printed 1.366 and 1.301 [units.py §2].

**(12.53) The ratios at 1 m and at 0.76 m.** [comparison by this book] S: with the coefficients $\mu_{\rm air}$ = 0.00919, $\mu_{\rm hydrogen}$ = 0.0318, $\mu_{\rm carbonic\ acid}$ = 0.00887 (as the cooling table of the evidence file gives them; the page is read by the writer) the ratios to air at 1 m are 3.460 and 0.9652 (the print "3,45" and "0,965"); at 0.76 m they are 3.527 and 0.9476. Old flags of the fixed-tolerance script: 4 [units.py §2].

**(12.54) Iron and platinum.** [measured finding] S: the mean specific heats of iron 0.1098, 0.1150, 0.1218, 0.1255 at 100, 200, 300, 350 degrees (p. 148, IMG): the rise from 0.1098 to 0.1218 is 10.93 per cent and to 0.1255 is 14.30 per cent; platinum 0.0355 at both ends, and the printed 317.9 needs 0.0355 $\times$ 300/317.9 = 0.03350 for 0 to 100 degrees [units.py §2]. G: this is the rise of the specific heat with temperature that the memoir of 1819 does not contain.

**(12.55) The seven laws.** [regularity with no derivation] S: the seven laws of pp. 364 to 366 with the printed errors: the second law "décroissent" (p. 365) against "croît" (p. 252); the sixth law 0,315 against 0,38; "3,45 and 0,965" as ratios at 1 m. G: "programme": p. 261 says that the work at 500 to 600 degrees "n'est point comprise dans le programme" (OCR; the page was not compared).

**(12.56) to (12.84): reserved.** (12.85) to (12.99): reserved.

**Proofs to write (12.2).** The functional equation (12.43) in full with the continuity argument; the time law; the exponents from the ratios. Layer 1: the memoir's argument, pp. 252 and 263. Layer 2: (12.43).

**Measured findings.** The law in vacuum: (1) $\mathcal V = \mu a^{\theta}(a^{\Delta t}-1)$; (2) the five series of the table; (3) the authors' claim of generality (p. 257); (4) no uncertainty printed; the book's check is the 4 rows of (12.46) and the enclosure ratios of (12.48).

**Ties used.** Dulong and Petit (joint authors). **Not found:** the plates; a word-for-word comparison with the reprint; the time law of p. 263 (the signs differ).

**Consequence (last paragraph).** The apparatus of the cooling method (silver vessel, ice enclosure, rarefied air) is the one of the memoir of 1819 (12.5); the paper of Petit that stands in the cahiers of 1818 follows: 12.3.

**Notes.** [^122-n]. Rows 12:L-C12-7 to L-C12-15.

---

## 12.3 Paris, July 1818. Petit's seventeen kilograms and seventy-two (block (12.100) to (12.129))

**Situation (first paragraph).** Join 2: Petit, one of the two names on the prize memoir, publishes a paper alone in tome 8 of the same Annales, in the same cahier as a paper of Thénard read on Monday 27 July 1818: 133 days after the prize and 28 days before Berzelius reaches Paris (24 August) [units.py §0]. Persons: Petit; Ampère (named); Thénard (same cahier). Petit teaches the theory of machines at the École polytechnique (Biot p. 329: "Les premiers essais de ce travail ont été publiés par Petit, en 1818"); the paper is in Annales 8, pp. 287 to 305, with no date of reading.

**(12.100) The aim.** [historical claim] S: "La théorie des machines ... est presque entièrement à créer" (p. 287, IMG).

**(12.101) The steam.** [derivation inside the model] S: 1 g of steam at 100 degrees takes about 1700 cm$^3$; against the pressure of a column of water 10 m high (1 kg on each cm$^2$) the work of the steam is 1.7 dm$^3$ $\times$ 10 m = 17 kg m [units.py §3]. D: the page prints 17 (p. 294, IMG). G: the page prints 17; the derivation as pressure times volume is this book's reading of the figures, and the writer checks the memoir's own wording on the image.

**(12.102) The air.** [derivation with data of other persons] S: the heat that vaporizes 1 g of water would warm 666 g of water by 1 degree, and so would warm 666/0.267 = 2494.4 g of air (the print says 2500 g, a rounding) by 1 degree, with 0.267 the specific heat of air of Laroche and Bérard [units.py §3]. G (named by this book): the text applies 0.267 to a heating in which the elasticity rises, "dans cet état"; whether 0.267 is the specific heat at constant pressure or at constant volume is not stated in the pages read; Dulong prints Laroche and Bérard's numbers as the constant-pressure column of his table of 1829, and 12.7 returns to it.

**(12.103) The rise of the elasticity.** [derivation inside the model] S: 10 m/267 = 0.03745 m (print 0m,0375); the number 267 is the reciprocal of the coefficient 0.00375 that Dulong uses in 12.7 and is not named in Petit's text [units.py §3].

**(12.104) The volume.** [derivation inside the model] S: 2500 g of air at 770 cm$^3$ per gram is 1925 dm$^3$; the 0.770 dm$^3$ per gram is not printed [units.py §3].

**(12.105) The work.** [derivation inside the model] S: raising a weight of water equal to the volume 1925 dm$^3$ by 0.0375 m gives 1925 $\times$ 0.0375 = 72.1875 kg m, printed 72.2 (inside the bound 72.0725 to 72.3025; H and D); with 10/267 for 0.0375 the work is 72.097 [units.py §3].

**(12.106) The ratio.** [comparison by this book] S: 72.2/17 = 4.247, the memoir's "plus que quadruple" (p. 294, IMG) [units.py §3].

**(12.107) The sentence that draws no conclusion.** [historical claim] S: "Quoique je ne prétende déduire ... aucune conséquence" (p. 294, IMG). The paper does not name Carnot, whose text of 1824 cites it (chapter 13).

**(12.108) Vis viva and the paddle wheel.** [derivation inside the model] S: for a mass $M$ with speed $u$ that gives a part of its motion to a wheel at speed $x$, the quantity $M u^2 - M x^2 - M(u-x)^2$ is largest at $x = u/2$, with the value $M u^2/2$ and second derivative $-4M$ (SymPy) [units.py §3]. G: this is the script of step 6; the equations (1) and (2) of Petit's paper are OCR-damaged, and 16 of the 19 pages are OCR only. The writer reads the page image of the equations before printing a line of Petit's derivation.

**(12.109) Ampère.** [historical claim] S: Petit writes that a person, Ampère, "m'a dit être parvenu, de son côté, à plusieurs des résultats" (pp. 297 to 298, OCR). A statement in print by Petit about Ampère, not a tie of two acts.

**(12.110) to (12.114): reserved.** Reserved to (12.129).

**Proofs to write (12.3).** The units of (12.101) (1 kg on 1 cm$^2$ under 10 m of water); the arithmetic of (12.102) to (12.106); the paddle wheel (12.108). Layer 1: pp. 293 to 294; Layer 2: the maximum by calculus, with the second derivative.

**Measured findings.** None: the figures are computed inside the paper from Laroche and Bérard's 0.267 [second-hand figure]; the book states the bound of (12.105).

**Ties used.** Petit and Ampère (named, not a tie); Petit and Thénard (the same cahier, not a tie). **Not found:** the date of reading; the 16 pages not read on the image.

**Consequence (last paragraph).** Chapter 13: Carnot's footnote on Petit (p. 86) and the citation of Dulong and Petit 1818 at pp. 64 to 65. In this chapter the next person to arrive is Berzelius: 12.4.

**Notes.** [^123-n]. Rows 12:G12-22 to G12-26.

---

## 12.4 Paris and Arcueil, 24 August 1818 to 1820. Berzelius and Dulong, and the water (block (12.130) to (12.179))

**Situation (first paragraph).** Join 3: after Petit's paper (July 1818) the person who arrives is Berzelius, who reaches Paris on Monday 24 August 1818, 28 days after the cahier of 27 July (12.3), and meets Dulong. Persons: Berzelius (supporting), Dulong; Berthollet, Gay-Lussac, Thénard, Arago, Biot, Clément, Gahn (named). Berzelius is 39 y 0 m 4 d old on arrival; Berthollet receives him (the sheet BT12) [units.py §0]. This episode begins in August 1818, 28 days after the cahier of 12.3 (time goes forward there), and runs to 1820 (the paper is in tome 15 of the Annales; the month is not found), past the start of 12.5 on Monday 12 April 1819; the first paragraph of 12.5 says so (Part 3, chronology).

**(12.130) The dates of the stay.** [historical claim] S: Monday 24 August 1818 (arrival); Friday 15 January 1819 (Dulong, "vikarierande för Thénard", lectures on definite proportions from half a copy of Berzelius's tables: RB p. 181, IMG; the letter does not name which tables); Monday 1 March 1819 (the letter, 45 days after 15 January); Thursday 25 March 1819 (the analyses at Arcueil are finished; 24 days after the letter); Monday 12 April 1819 (the memoir; 42 days after the letter); Wednesday 12 and Thursday 13 May 1819 (the outing to Jouy with Dulong, Clément and Gahn; 49 days after 25 March; OCR); Saturday 12 June 1819 (Berzelius leaves Paris with Brongniart; 61 days after the memoir; OCR) [units.py §0].

**(12.131) The letter of 1 March 1819.** [historical claim] S: "Jämte dessa är jag sysselsatt att i sällskap med Dulong närmare bestämma vattnets sammansättning ... Detta gaf oss anledning att företaga en series af försök ... Vi finna vattnet sammansatt af 88,94 d. syre mot 11,06 d. väte ... Vätgasens egentliga vikt är 0,0695, och vikten af en partikel väte är 6,25 eller något ringare." (RB p. 185, IMG). Berzelius found, at the cobalt oxide, that water must hold more oxygen; he mentioned it to Dulong, who had found the weight of hydrogen lower than Biot gives it. The place (Arcueil) and the addressee (C. Palmstedt) are inferences; the dateline "1 mars" is on p. 184 and was not compared. The tie is the one of 12:V12-16, V12-17 (the plan, decision 10).

**(12.132) The measurement equation.** [definition] S: for each weighing the loss $M_{\rm O}$ of the oxide (the oxygen) and the gain $M_{\rm w}$ of the tube (the water), and $\xi = 100\,(M_{\rm w}-M_{\rm O})/M_{\rm O}$, the parts of hydrogen per 100 of oxygen; the share of oxygen in 100 of water is $100\,M_{\rm O}/M_{\rm w}$, which equals $10000/(100+\xi)$ (SymPy) [units.py §4].

**(12.133) The three weighings.** [measured finding] S (p. 389, IMG; the oxygen of the second row read on the full-size image: the OCR gives 10,892): $(M_{\rm O},M_{\rm w})$ = (8.051, 9.052), (10.832, 12.197), (8.246, 9.270); $\xi$ computed 12.4332, 12.6016, 12.4181, printed 12.434, 12.601, 12.418 (U and D, U and D, H and D); oxygen in 100 water 88.9417, 88.8087, 88.9536 (print 88.942, 88.809, 88.954); hydrogen 11.0583, 11.1913, 11.0464 (print 11.058, 11.191, 11.046) [units.py §4]. Bounds in Part 1.

**(12.134) The printed mean.** [comparison by this book] S: the printed mean is 12.488; the mean of the three printed values is 12.4843 (12.4843333), 0.0037 below it; the data bound of the three is 12.4838 to 12.4848, so the print lies outside it: **a real difference**, with no bound inherited from any other input. The spread of the three (maximum minus minimum) is 0.183; the mean without the second weighing is 12.426; the means of the printed per cents are 88.9017 and 11.098 [units.py §4]. G: the memoir prints no formula for the mean (the weights of the three weighings may have been given different weights): the book does not choose.

**(12.135) The old value.** [comparison by this book] S: the old figure 13.27 differs from 12.488 by (13.27 - 12.488)/12.488 = 6.26 per cent, that is 1/15.97; the memoir says "presque un douzième", and 1/12 is 8.33 per cent [units.py §4].

**(12.136) The hydrogen atom and the density.** [derivation inside the model] S: the atom of hydrogen is 12.488/2 = 6.244 (H and D; bound 6.24375 to 6.24425); the density 6.244/100 $\times$ 1.1026 = 0.0688 (computed 0.068846; H), against the 0.0687 printed as the measured value; nitrogen 0.976/1.1026 $\times$ 100 = 88.52 (printed atom 88.518); the vapour of water 50 + 6.244 = 56.244; the share of oxygen in water from the atoms 100/112.488 $\times$ 100 = 88.90 [units.py §4]. G: the page for the nitrogen figures is p. 395, OCR; the writer reads it.

**(12.137) The letter against the paper.** [comparison by this book] S: the letter's 88.94 : 11.06 gives $\xi$ = 12.4354 (bound 12.4290 to 12.4417; the *Essai* prints 12.435, H and D), which is the first weighing and not the mean; the letter's density 0.0695 is 1.02 per cent above 0.0688; the letter's particle 6.25 against 6.244 [units.py §4]. G: no claim of priority between Berzelius and Dulong for the density of hydrogen: the letter has 0.0695, the paper 0.0687 or 0.0688, Thomson 1820 "0·0688, or 0·0689".

**(12.138) The *Essai*.** [second-hand figure] S: 100 of oxygen give 112.435 of water; the atom is (112.435 - 100)/2 = 6.2175; 12.435 differs from 12.488 by 0.053, 0.42 per cent [units.py §4]. The memoir of 1819 names no source for any of its 13 weights (12.5); the book does not say that the water work enters them or that it does not.

**(12.139) The fixed-tolerance count.** [comparison by this book] S: the step 6 script of this paper flags 0 rows and 1 mean (the printed mean 12.488); the all-inputs rule finds 1 real difference (the same mean) [units.py §4].

**(12.140) to (12.164): reserved.** (12.165) to (12.179): reserved.

**Proofs to write (12.4).** The identity of (12.132); the arithmetic of (12.133) to (12.138) with every input at its half-unit. Layer 1: the paper's own arithmetic (pp. 389 to 395); Layer 2: none.

**Measured findings (four items).** The water of 1820: (1) $\xi$ of (12.132); (2) the three weighings; (3) the authors' inference (12.488, the hydrogen atom 6.244); (4) no uncertainty is printed; the book's bounds are those of Part 1 and the spread of the three is 0.183.

**Ties used.** Berzelius and Dulong (the gift of the tables on 15 January 1819; the water on 1 March 1819; the outing of 13 May 1819); Berzelius and Berthollet (the laboratory at Arcueil, p. 387 of the paper, OCR). **No tie found:** Berzelius and Dalton in 1818 (not in the journal; OCR search); "Berzelius visited Dalton" is not supported (V12-19 is not a tie). **Not found:** the day of reading of the paper; the place of the work (Arcueil by inference).

**Consequence (last paragraph).** The notice in the *Annals of Philosophy* XIII (April 1819) p. 317 ("very nearly 0.069", OCR); the *Essai* of 1819 with the first-weighing value; Th. de Saussure's footnote of 1820; Avogadro 1821 takes the weights (10:L-R10-34). The memoir of 12 April 1819 uses the apparatus of 12.2: 12.5.

**Notes.** [^124-n]. Rows 12:L-A12-12 to L-A12-14, L-A12-18, L-A12-19, 12:V12-16, V12-17.

---

## 12.5 Paris, Monday 12 April 1819. The table of page 403 and the law of page 405 (block (12.180) to (12.239))

**Situation (first paragraph).** Join 4: the apparatus of the prize memoir (12.2) and Berzelius's presence (12.4) meet in one document. The sitting (Annales 10, p. 429, IMG): "M. Dulong lit les *Recherches* qu'il a faites en commun avec M. Petit"; the head of the memoir (p. 395): "Par MM. Petit et Dulong. (Présentées à l'Académie des Sciences le 12 avril 1819.)" Pp. 395 to 413, 19 printed pages. The month of the number is not printed (April by inference). Dulong is 34 y 2 m 0 d old by the date 12 February (34 y 1 m 30 d by the 13th); Petit 27 y 6 m 10 d; Berzelius 39 y 7 m 23 d [units.py §0].

**(12.180) The announcement.** [historical claim] S: "the memoir, whose head says it was presented on 12 April 1819 and whose reading the minutes give to Dulong" (decision 2 of the plan). The first print of the law by another person is *Annals of Philosophy* XIII, June 1819, pp. 463 to 464 (OCR).

**(12.181) The aim and the views rejected.** [historical claim] S: pp. 396 to 398: the earlier views (Irvine, Crawford, Dalton); p. 397: "les quantités de chaleur unies aux particules élémentaires des fluides élastiques seraient les mêmes pour chacun d'eux"; p. 398: "C'est ce que M. Dalton a fait"; the only good measures of gases are those of Laroche and Bérard (p. 398); Laplace and Lavoisier named (pp. 398, 409). The idea is Dalton's as the memoir words it; it is not Dalton's sentence of 1808.

**(12.182) The method.** [measured finding, item 1 and 2] S: a silver vessel of the powder, an enclosure at the temperature of melting ice, air at 2 mm, an excess of 10 to 5 degrees, the thermometer read to "un demi-centième de degré", masses at most 30 g, durations at least 15 minutes; the method of Mayer and Leslie; the formula and the corrections are "réservés". G: the memoir prints no measurement equation, no uncertainty and no raw data; the apparatus of 12.2 is the one named.

**(12.183) The table of 13 bodies (p. 403, IMG).** [measured finding] D: body, specific heat $c_X$, weight of the atom $m_X$ (oxygen = 1), product as printed. Bismuth 0,0288, 13,30, 0,3830; lead 0,0293, 12,95, 0,3794; gold 0,0298, 12,43, 0,3704; platinum 0,0314, 11,16, 0,3740; tin 0,0514, 7,35, 0,3779; silver 0,0557, 6,75, 0,3759; zinc 0,0927, 4,03, 0,3736; tellurium 0,0912, 4,03, 0,3675; copper 0,0949, 3,957, 0,3755; nickel 0,1035, 3,69, 0,3819; iron 0,1100, 3,392, 0,3731; cobalt 0,1498, 2,46, 0,3685; sulphur 0,1880, 2,011, 0,3780. The ink spot on the gold weight and a stain on the copper product do not hide a digit (the S6c comparison of the page image).

**(12.184) The statistics of the 13 products.** [comparison by this book] S: the mean is 0.3752846; (maximum - minimum)/mean = 4.130 per cent; maximum/minimum = 0.3830/0.3675 = 1.04218; the maximum is bismuth, the minimum tellurium; 7 rows lie within 1 per cent of the mean and 11 within 2; beyond 2 per cent are bismuth (+2.056) and tellurium (-2.074); beyond 1 per cent are bismuth, lead, gold, tellurium, nickel, cobalt. The half-unit of one printed product is 0.0133 per cent of the mean, so the spread is 310 half-units [units.py §5]. G: the memoir prints no number for the spread.

**(12.185) Products against $c \times m$.** [comparison by this book] S: with each of $c$ and $m$ at its half-unit, 12 of the 13 printed products lie inside the data bound of $c \times m$; platinum does not: $c \times m$ = 0.0314 $\times$ 11.16 = 0.350424 (bound 0.349709 to 0.351139) against the printed 0,3740, 6.73 per cent above; the weight that 0,3740 needs is 11.91, not 11.16 [units.py §5]. The fixed-tolerance script at four decimals flags 4 rows (old flags); the all-inputs rule finds 1 real difference. The two counts answer different questions.

**(12.186) Three readings of platinum.** [comparison by this book] S: reading A (printed 0,3740): mean 0.37528, spread 4.130 per cent; reading B (the product $c \times m$ = 0.350424): mean 0.37347, spread 8.722 per cent, platinum -6.171 per cent, bismuth +2.551, nickel +2.257, 5 rows within 1 per cent and 10 within 2; reading C (platinum left out): mean 0.37539, spread 4.129 per cent [units.py §5]. G: the book does not say which reading the authors had.

**(12.187) Pairs of rows.** [comparison by this book] S: zinc and tellurium share the weight 4.03; their specific heats are in the ratio 1.0164, and 1.62 per cent of the zinc value; the weights of bismuth and sulphur are in the ratio 6.614 [units.py §5].

**(12.188) The step from the specific heat of a body to the heat of a particle.** [model of the time] O: p. 404, with the wording slip "densités des atomes" and "quelque chose d'arbitraire" (p. 404, not p. 405). C: for equal weights of two bodies the numbers of particles are inversely as the weights of the atoms; so the heat of a particle is $\mathcal C_X = c_X m_X$ up to a constant. Layer 1 gap: that equal weights hold numbers of particles inversely as $m_X$ is a definition of the weight of the atom; the memoir does not say that the particle of a simple body and the particle of a compound are objects of one kind. Layer 2 (to write): let $w$ be a weight of the body $X$; the number of particles is $w/m_X$; the heat taken per degree by that weight is $w\,c_X$; so the heat per degree of one particle is $w\,c_X/(w/m_X) = c_X m_X$ (SymPy: the ratio of the heats of two particles is $(c_1 m_1)/(c_2 m_2)$) [units.py §5]. The high-temperature limit and the failure of the law at low temperature belong to a later chapter; they are named, not proved.

**(12.189) The law.** [regularity with no derivation] S: "on est autorisé à en conclure la loi suivante :" and, on its own line, "Les atomes de tous les corps simples ont exactement la même capacité pour la chaleur." (p. 405, IMG). The memoir prints no derivation; none is invented. The choice among the weights: "nous avons dû nous décider en faveur de celle qui établissait la relation la plus simple entre les élémens que nous comparions" (p. 405, IMG).

**(12.190) The promise and the gases.** [historical claim] S: p. 406: the law as a possible "contrôle" of analysis and, "dans certains cas", the most exact means to the proportions (a promise); oxygen and nitrogen agree with the law within "erreurs probables"; hydrogen "un peu trop faible"; no number is printed. Compounds: "un rapport très-simple", no number; pp. 408 to 412 the heat of combination and Davy's charcoal in the pile; p. 413 the distance of particles and the dilatation of liquids.

**(12.191) The four items of the table.** [measured finding] S: (1) the measurement equation is not printed; (2) the data are the 13 specific heats and weights; (3) the authors' inference is the law "exactement"; (4) no uncertainty is printed: the spread of 4.130 per cent is this book's [units.py §5].

**(12.192) to (12.224): reserved.** (12.225) to (12.239): reserved.

**Proofs to write (12.5).** The statistics of (12.184) with exact fractions; the product against $c \times m$ with all inputs at their half-unit; the three readings; Layer 2 of (12.188). Layer 1: pp. 403 to 405.

**Ties used.** Dulong and Petit (the memoir, "en commun"); Berzelius and Dulong (12.4: the memoir names no source for any weight, so the water work is not shown to enter them). **Not found:** any number for the agreement with the methods of mixtures; the compounds; the bodies measured and left out; "loi de Dulong et Petit" as a phrase of the time.

**Consequence (last paragraph).** The 13 weights come from somewhere that the memoir does not say: 12.6 compares them with Berzelius's *Essai*.

**Notes.** [^125-n]. Rows 12:L-A12-1 to L-A12-9.

---

## 12.6 1819 to 1821. The weights, the first judgements, and Petit's death (block (12.240) to (12.299))

**Situation (first paragraph).** Join 5: the weights of the table come from a document that the memoir does not name. The *Essai* of Berzelius has the title-page date 1819 (the Wellcome copy); the day of issue is not found; the "tabellerna" that Berzelius gave Dulong before 15 January 1819 are not named in the letter, and the *Essai* is an inference (decision 11). Persons: Dulong, Petit, Berzelius; Biot, Arago, Hachette, Magendie (ties of Petit).

**(12.240) The ratios.** [comparison by this book] S: the memoir weight divided by the *Essai* weight over 100 gives bismuth 0.7498, lead 0.5002, gold 0.5000, platinum 0.9183, tin 0.4998, silver 0.2497, zinc 0.4997, tellurium 0.4997, copper 0.5000, nickel 0.4990, iron 0.5000, cobalt 0.3333, sulphur 0.9997 [units.py §6]. D: the *Essai* weights (oxygen = 100): sulphur 201.166, bismuth 1773.8, lead 2589.00, gold 2486.0, platinum 1215.226, tin 1470.68, silver 2703.21, zinc 806.45, tellurium 806.45, copper 791.39, nickel 739.51, iron 678.43, cobalt 738.00.

**(12.241) The factors.** [comparison by this book] S: the nearest of 1, 3/4, 2/3, 1/2, 1/3, 1/4 is the factor of the memoir in each of the 12 rows (bismuth 3/4; lead, gold, tin, zinc, tellurium, copper, nickel, iron 1/2; silver 1/4; cobalt 1/3; sulphur 1); the largest distance of a ratio from its factor is nickel, 0.204 per cent (below 0.22); with every input at its half-unit the factor lies inside the data bound in 9 of the 12 rows and outside it in silver, nickel and sulphur [units.py §6]. Platinum (0.9183) fits none.

**(12.242) The products with the *Essai* weights.** [comparison by this book] S: the 13 products $c \times m_{\rm Essai}/100$ have maximum silver 1.5057 and minimum sulphur 0.3782, so the ratio is 3.9812, against 1.04218 with the weights of the memoir [units.py §6].

**(12.243) The implied number of oxygen atoms.** [comparison by this book] S: with the number $n_E$ of oxygen atoms that the *Essai* counts for the body, the ratio of (12.240) times $n_E$ is a whole number (within 0.01) in 7 of the 12 rows other than platinum and not in five: bismuth 1.5, gold 1.5, iron 1.5, silver 0.499, cobalt 0.667 (the first count of the plan reads four) [units.py §6]. These numbers are not in the memoir. G: sulphur is counted with 1 oxygen for this test.

**(12.244) The print against the rounding.** [comparison by this book] S: the printed memoir weight is the half-up rounding of $m_{\rm Essai}/100 \times$ factor to the printed number of decimals in 9 rows (lead 12.945 is printed 12.95), and the truncation in silver (6.758 printed 6.75), nickel (3.6976 printed 3.69) and sulphur (2.01166 printed 2.011) [units.py §6]. G: nickel 3.69 equals 738.00/200, the cobalt weight (the *Essai*'s 739.51/200 = 3.6976).

**(12.245) The selection test.** [reconstruction by this book] S: for each row, which of the six candidate factors puts $c \times m_{\rm Essai}/100 \times f$ nearest the mean of the table: the memoir's factor in the 12 rows that have one (for platinum, which has none, the factor 1, product 0.3816, +1.7 per cent); the best product is within 2.09 per cent of the mean in every row. With the six candidates the nearest rival is 2/3 for bismuth, 9.25 per cent below the mean; with the five factors of the memoir (without 2/3) the nearest rivals are platinum's 23.74 per cent and sulphur's 24.42 per cent, and every other row has a rival more than 26 per cent from the mean [units.py §6]. G: this is a test by this book; the memoir says only that the choice went to "la relation la plus simple".

**(12.246) The judgements.** [historical claim] S: Berzelius, Sunday 2 May 1819 (20 days after the memoir; RB p. 190, IMG): "ofantligt viktig", names Dulong only, "alla enkla gaser" (the memoir is about solids; two flags); *Annals of Philosophy* XIII, June 1819, pp. 463 to 464: "These laws, if well founded, may be justly classed among the most important developed by modern chemistry" (OCR); translation XIV, September 1819; Biot, read Thursday 15 February 1821 (675 days after the memoir): the equality "est si exacte" (Annales 16, pp. 333 to 334, IMG) [units.py §0]. Judgements in print, not ties.

**(12.247) Petit's life.** [historical claim] S: wife died Saturday 5 April 1817 (Biot p. 335: "elle mourut le 5 avril 1817"); Biot says "seize mois après son mariage", which is 29 months and 1 day from 4 November 1814; "maladie de poitrine" for two years, Magendie his physician; died Wednesday 21 June 1820 with 28 completed years (Biot: "à l'âge de vingt-neuf ans"); 436 days after the memoir; Biot's notice 239 days after the death; monument by the pupils [units.py §0]. G: "tuberculosis" is not supported; Jamin 1855 has 29 June (later source).

**(12.248) The division of the work.** [open or not found] S: no document divides the work between Dulong and Petit; the order of names is shown as each document prints it. Berzelius names Dulong only and the *Essai* names Dulong twice and Petit never: no personal contact between the authors and Berzelius on the law was found.

**(12.249) to (12.284): reserved.**

**Proofs to write (12.6).** The 13 ratios; the factors with data bounds; the products; the selection test with exact fractions; the intervals. Layer 1: the memoir's p. 405 sentence on the choice; Layer 2: none.

**Ties used.** Biot with Petit (the notice, 12:V12-9 to V12-15); Petit and Arago (brother-in-law); Petit and Hachette and Magendie (12:V12-10). **Not found:** Berzelius's own judgement on the law in 1819 to 1822; the funeral éloges of Ampère and Gay-Lussac for Petit.

**Consequence (last paragraph).** Dulong works alone from 1821 (the record of the memoir of 1829): 12.7. Chapter 12's next document is Dulong's memoir on gases, "séance du 18 mai 1828".

**Notes.** [^126-n]. Rows 12:L-A12-10, L-A12-11, L-A12-15 to L-A12-17, 12:V12-9 to V12-15, V12-18.

---

## 12.7 Paris, 1823 to 1829. Dulong's pipe (block (12.300) to (12.369))

**Situation (first paragraph).** Join 6: Petit died on Wednesday 21 June 1820; Dulong, alone, is elected to the Académie on Monday 27 January 1823, 950 days later; he is 37 y 11 m 15 d old [units.py §0]. Persons: Dulong; Laroche and Bérard, Laplace, Poisson, Clément and Desormes, Gay-Lussac and Welter, Haycraft, de la Rive and Marcet, Despretz, Chladni, Savart (named); Avogadro (one line, p. 129). The election: 36 votes, Fresnel 20 (OCR); the ordinance that confirms the nomination is read on Monday 31 March 1823, 63 days later (OCR). The memoir is headed "(Académie des Sciences; séance du 18 mai 1828.)" (p. 113, IMG): a Sunday; it stands in the number of May 1829 (inference). The date 18 May 1828 is 1683 days after the ordinance of 9 October 1823 and 3715 days before Dulong's funeral [units.py §0]. It has 47 pages (113 to 159), "PREMIÈRE PARTIE".

**(12.300) Premise P1.** [model of the time] S: (the speed of sound/Newton's speed)$^2$ = $k$, the ratio of the specific heat at constant pressure to the specific heat at constant volume: $(v_0/v_N)^2 = k$ (p. 131, IMG). The theorem is Laplace's, with Poisson's development (proved in chapter 11); Dulong cites Laplace ("une des inspirations les plus heureuses"), Poisson, Biot, Clément and Desormes, Gay-Lussac and Welter (pp. 126 to 129, OCR). G: Dulong takes the premise by citation; the chapter says so and does not prove it again.

**(12.301) The pipe.** [measured finding] S: a pipe of 60 cm is sounded with each gas and the nodal surface is at the same place, so the wave length is the same; $\nu\lambda = v$. O: the note p. 149: n : n' :: $\sqrt{1+0{,}00375\,t}\,\sqrt{k}$ : $\sqrt{1+0{,}00375\,t'}\,\sqrt{k'}/\sqrt{P}$. C: $\nu : \nu' :: \sqrt{(1+\beta t)\,k} : \sqrt{(1+\beta t')\,k'/\rho}$ with $\rho$ the density of the gas, air = 1 (SymPy, units.py §7: the relation solves to $k' = k\,\rho\,(\nu'/\nu)^2\,(1+\beta t)/(1+\beta t')$) [units.py §7]. G: the writer derives the relation from $v^2 = k\,g h\,(1+\beta t)/\rho$ with the premise (12.300), and names the assumption that the gas is at one pressure.

**(12.302) $k$ of air.** [measured finding] S: $k = (333.0/279.29)^2$ = 1.4216 (bound 1.42112 to 1.42208); the print is 1,421 (U) [units.py §7].

**(12.303) The table of seven gases, 12 columns (p. 150, IMG; printed sideways).** [measured finding] D: gas, $\nu$, $t$, $\rho$, $v_N$, $v_0$, $k$ as printed: air $\nu$ 500.4 at 22 degrees, $\rho$ 1, $v_N$ 279.29, $v_0$ 333.0, $k$ 1,421; oxygen 474.9, 475.2, 474.5 at 21, $\rho$ 1,1026, 266.0, 317.17, $k$ 1,415, 1,417, 1,413; hydrogen 1883.6, 1881.0 at 17, 0,0688, 1064.8, 1269.5, $k$ 1,409, 1,405; carbonic acid 393.18, 392.68 at 22 and 20.5, 1,524, 226.24, 261.6, $k$ 1,337, 1,340; carbonic oxide 501.3, 503.07 at 15, 0,974, 283.0, 337.4, $k$ 1,423, 1,433; oxide of azote 392.7 at 20.5, 1,527, 226.0, 261.9, $k$ 1,343; olefiant gas 466.9 at 16, 0,981, 281.99, 314.0, $k$ 1,240 [units.py §7]. G: the names of the gases are copied from the image by the writer; the chapter uses no modern formula. Nitrogen is not in the table.

**(12.304) The eleven values $k'$.** [derivation inside the model] S: each $k'$ of the table from $k$, $\rho$, $\nu'$, $\nu$ = 500.4 and the two temperatures with every input at its half-unit: in all 11 the print lies inside the data bound (D); H and D for carbonic acid at 393.18 and oxide of azote; U and D for eight; D only for oxygen at 474.9; the computed values are 1.4161, 1.4179, 1.4137 (oxygen), 1.4097, 1.4058 (hydrogen), 1.3370, 1.3406 (carbonic acid), 1.4236, 1.4336 (carbonic oxide), 1.3433 (oxide of azote), 1.2394 (olefiant gas) [units.py §7]. The fixed-tolerance script of step 6 flags 6 items of the whole of section 7 (the plan says 7; a rerun of the script gives 6) (old flags).

**(12.305) Columns 9 to 12.** [comparison by this book] S: column 12 prints $k-1$ as 0,337, 0,423, 0,343, 0,240 for carbonic acid, carbonic oxide, oxide of azote, olefiant gas; column 9 prints 1,249, 1,227, 1,754 for the three gases that have it, and 0.421/0.337 = 1.2493, 0.421/0.343 = 1.2274, 0.421/0.240 = 1.7542; column 10 prints 1,175 (carbonic acid), and (1.249 + 0.421)/1.421 = 1.1752; column 11 prints 1,258, 1,35, 1,553 for the same three gases (and 0,976, 0,903, 1,034 for oxygen, hydrogen, carbonic oxide) [units.py §7]. The unit of column 11 is read from the image. G: p. 155, note: "0,421 : 0,557" as the OCR reads it cannot give 1,249 (0.421/0.557 = 0.756); the page is to be read.

**(12.306) The spread.** [comparison by this book] S: air 1.421, oxygen 1.413 to 1.417, hydrogen 1.405 to 1.409: the spread is 0.016, which is 3.80 per cent of $k-1$ = 0.421; Dulong attributes the differences to experimental error (p. 154) [units.py §7].

**(12.307) The compression of 1/267.** [derivation inside the model] S: 1/0.00375 = 266.67 and 1/267 = 0.003745. O (p. 153): $k-1$ read as the rise of temperature of a compression of 1/267 from 0 degrees. C: with $\mathcal T V^{k-1}$ = constant for a sudden change (Poisson's relation, proved in chapter 11), the rise is $\mathcal T\big[(1/(1-1/267))^{k-1}-1\big]$ = 0.4217 for $\mathcal T$ = 266.67 and $k-1$ = 0.421; the first-order value $(k-1)\mathcal T/267$ = 0.4205; with $\mathcal T$ = 267 the first-order value is $k-1$ = 0.421 exactly (SymPy: $T_2 - T_1 = T_1((V_1/V_2)^{k-1} - 1)$) [units.py §7]. G: whether the relation is shown in 12.7 or cited to chapter 11 is for the writer; Dulong prints 0,421 as the rise.

**(12.308) The proposition of p. 156.** [historical claim] S: "des volumes égaux de tous les fluides élastiques pris à une même température et sous une même pression, étant comprimés ou dilatés subitement d'une même fraction de leur volume, dégagent ou absorbent la même quantité absolue de chaleur"; "les variations de température qui en résultent sont en raison inverse de leur chaleur spécifique à volume constant" (p. 156, IMG; the conditional "nous serions conduits"). With $Q = c_{(V)}\,\Delta T$, the temperature change is $Q/c_{(V)}$ (SymPy), and column 9 is $c_{(V)}$ = 0.421/($k-1$) [units.py §7]. G: three gases only (spread 0.016, 3.8 per cent of $k-1$); the premise of p. 154 that the specific heat at constant volume does not change between the two temperatures is not stated; the memoir has no "atome" in its 47 pages.

**(12.309) to (12.354): reserved.** (12.355) to (12.369): reserved.

**Proofs to write (12.7).** The relation of (12.301) in full; the $k'$ of each row with every input at its half-unit; (12.307) with the adiabatic relation from chapter 11; (12.308) as a conditional with its premise. Layer 1: pp. 131 to 156; Layer 2: (12.301) and (12.307).

**Measured findings (four items).** $k$: (1) $k' = k\rho(\nu'/\nu)^2(1+\beta t)/(1+\beta t')$; (2) the table of p. 150; (3) "nous serions conduits" (p. 156) and the sentence of p. 154; (4) the bounds of (12.302) and (12.304).

**Ties used.** Dulong and Laroche and Bérard (use of their numbers); Dulong and Laplace, Poisson, Clément and Desormes, Gay-Lussac and Welter (use of work). **Not found:** the second part of the memoir; the Mémoires of 1831; the source of each gas density.

**Consequence (last paragraph).** Clapeyron 1834 takes the compression heat 0,421 (chapter 13); Clausius 1850 uses 1,421 and the proposition; Rankine's 1·410 is his own (chapters 15 and 17). Dulong's next printed work is the commission's text on steam: 12.8.

**Notes.** [^127-n]. Rows 12:G12-1 to G12-9, 12:V12-6.

---

## 12.8 Paris, 1823 to 1830. The ordinance, the commission and the steam to 24 atmospheres (block (12.370) to (12.429))

**Situation (first paragraph).** Join 7: the ordinance of Thursday 9 October 1823 comes 255 days after Dulong's election, and 1683 days before the date printed on his memoir of 1829 (12.7) [units.py §0]. Persons: Dulong; Prony, Arago, Ampère, Girard (the commission as the text names it); Perkins (a figure sent to Clément). The royal ordinance of 9 October 1823 (IMG; the OCR read "7 octobre 1828") requires fusible plates at a temperature 10 to 20 degrees above the working temperature; the Government consults the Académie; the work goes to a commission "dont la composition a subi quelques changemens" (pp. 76 to 77, OCR); "MM. de Prony, Arago, Ampère, Girard et moi" (p. 77, OCR). The head of the text (tome 43, pp. 74 to 110) prints no author; the text says "la commission" and "nous", and Dulong writes "moi" for the member who built the apparatus; "Arago and Dulong" is a convention. No document of 1823 names a commission "of 1823" in the print.

**(12.370) The tower and the boiler.** [measured finding] S: a tower of mercury and a boiler (the plates of tome 43, leaves 115 and 117, not collected); the steam is measured to 23.934 atmospheres and 224.15 degrees on the mercury thermometer (220.33 on the air thermometer by the text); one coefficient of the formula is fitted at the highest point. G: pages 110 and 111 (the table to 50 atmospheres and the signatures) are not in the scan; the 30 observations of pp. 99 to 100 were not transcribed.

**(12.371) The eleven rows of the table (p. 108, IMG).** [measured finding] D: the row number $n$, the pressure $f$ in metres of mercury, the pressure in atmospheres, the observed temperature and four calculated columns: 1: 1.62916, 2.14, 123.7, 123.54, 123.58, 123.45, 122.97; 3: 2.1816, 2.8705, 133.3, 133.54, 133.43, 133.34, 132.9; 5: 3.4759, 4.5735, 149.7, 150.39, 150.23, 150.3, 149.77; 8: 4.9383, 6.4977, 163.4, 164.06, 163.9, 164.1, 163.47; 9: 5.6054, 7.3755, 168.5, 169.07, 169.09, 169.3, 168.7; 15: 8.840, 11.632, 188.5, 188.44, 188.63, 189.02, 188.6; 21: 13.061, 17.185, 206.8, 206.15, 207.04, 207.43, 207.2; 22: 13.137, 17.285, 207.4, 206.3, 206.94, 207.68, 207.5; 25: 14.0634, 18.504, 210.5, 209.55, 210.3, 211.06, 210.8; 28: 16.3816, 21.555, 218.4, 216.29, 218.01, 218.66, 218.5; 30: 18.1894, 23.934, 224.15, 222.09, 233.4, 224.0, 224.02 [units.py §8]. The pressure in atmospheres is $f/0.76$ with each input at its half-unit: the flags are H for rows 1, 25 and 28; H and D for rows 3, 9 and 15; U and D for rows 5, 8, 21 and 22; and U only for row 30, where the print 23.934 lies 0.0005 above the data bound 23.933355 to 23.933487.

**(12.372) The four formulas.** [reconstruction by this book] S: the four calculated columns of the table are headed by the formulas of Tredgold (1), Roche (2), Coriolis (3) and the formula adopted (4) (IMG). They are reproduced within 0.2 degree by the following forms, except in 4 comparisons (the fixed-tolerance script flags: Roche at row 21, Tredgold at row 28, Roche at row 30, and the text's "0°,4" against 0.73; old flags): column 1, $85\,(100f)^{1/6} - 75$; column 2, $100 + 11\,(\log_{10}1000f - \log_{10}760)/\big(0.1644 - 0.03(\log_{10}1000f - \log_{10}760)\big)$; column 3, $\big(2.878\,p^{1/5.355} - 1\big)/0.01878$ with $p$ in atmospheres; column 4, the formula adopted by the commission, $100 + 100\,(p^{1/5} - 1)/0.7153$, that is $p = (1 + 0.7153\,(t-100)/100)^5$ [units.py §8]. G: the forms are this book's reconstruction from the printed columns; the printed formulas are read from the image by the writer.

**(12.373) The adopted formula.** [approximation with its range] S: at 23.934 atmospheres the formula gives 224.02 (print 224.02) against the observed 224.15; the inverse, $(1+0.7153\times 1.2402)^5$, gives 23.934 within 0.01; the largest of observed minus adopted is 0.73 at the first row (123.7 against 122.97), where the text says "0°,4" [units.py §8].

**(12.374) The misprint.** [comparison by this book] S: the second calculated column (Roche) of the thirtieth row: the form of (12.372) gives 223.296 where the print is 233.4, a difference of 10.10 (a digit transposed) [units.py §8]. The OCR reads 233,4 and the image was read at display size.

**(12.375) The pressures printed in the text of p. 109.** [second-hand figure] S: every half atmosphere from 1 to 8, every atmosphere from 8 to 24, every 5 from 25 to 50: 15 + 16 + 6 = 37 entries; the formula gives 100.00 at 1 atmosphere and 265.91 at 50; "à 50 atmosphères, l'erreur ne serait pas d'un degré" is asserted by the authors and not tested [units.py §8]. G: the printed table of 110 and 111 is not in the scan; the 265.91 is computed by this book.

**(12.376) Perkins.** [second-hand figure] S: the formula at 215 degrees gives 20.11 atmospheres (1 + 0.7153 $\times$ 1.15)$^5$, against the 35 atmospheres told for the engine of Perkins [units.py §8].

**(12.377) Boyle's rule to 27 atmospheres.** [measured finding] D: the third series (p. 89, IMG): 17 rows, $p$ in cm of mercury from 76 (the reference volume 501.3) to 2049.868, the observed and calculated $V$; the calculated $V$ is $501.3\times 76/p$. The product $pV$ has minimum 37822.08 (p = 999.236) and maximum 38111.70 (p = 2023.666), ratio 1.00766; the last pressure is 2049.868 cm = 26.97 atmospheres; the largest departure of $V$ observed from $V$ calculated is 0.737 per cent at p = 999.236 (37.851 against 38.132); at p = 2023.666 the print has 18.872 where 501.3 $\times$ 76/2023.666 = 18.8266 (digits probably transposed) [units.py §8]. S: p. 91: "dans aucun cas, la différence entre le calcul et l'observation ne s'élève à 1/100, qu'elle est pour la plupart de 1/200 environ, et pour quelques-uns presque nulle"; "On peut donc regarder la loi de compression de l'air atmosphérique comme étant vérifiée directement jusqu'à 27 atmosphères" (OCR for the second sentence). The number of experiments: 39 printed, 42 rows counted; the fixed-tolerance script flags 1.

**(12.378) to (12.414): reserved.** (12.415) to (12.429): reserved.

**Proofs to write (12.8).** The pressure conversion; the adopted formula and its inverse; the departures of Boyle's rule. Layer 1: the commission's own arithmetic, pp. 106 to 109; Layer 2: none (the formula is empirical; no derivation is printed and none is invented).

**Measured findings (four items).** Steam: (1) the mercury tower and the thermometers; (2) the table of p. 108; (3) "vérifiée directement jusqu'à 27 atmosphères"; (4) the bounds of (12.371) and the departure of (12.377); no uncertainty is printed.

**Ties used.** Dulong and Arago (the commission; the speech; the sorting of the papers); Dulong and Ampère (a joint text); Dulong and Prony and Girard (the commission as named). **Not found:** pages 110 and 111; the date of reading; the commission's members and day; the signatures.

**Consequence (last paragraph).** Clapeyron 1834 uses the pressures to 224 degrees (chapter 13); the table is the one that Regnault replaces (chapter 14). Dulong's last years: 12.9.

**Notes.** [^128-n]. Rows 12:G12-10 to G12-21.

---

## 12.9 Paris, 1838. Dulong's death and the scrap in the ashes (block (12.430) to (12.459))

**Situation (first paragraph).** Join 8: Dulong's last printed work is the commission's text of 1830 (12.8); he is 53 y 5 m 8 d old at his funeral on Friday 20 July 1838, 3715 days after the sitting printed on his memoir (Sunday 18 May 1828) [units.py §0]. Persons: Dulong, Arago; Hess (a letter from St Petersburg); Coriolis, Thénard, Poisson, Poinsot, Poncelet (the commission). Arago speaks for the Académie (pp. 582 to 583, IMG): an orphan at four, the École polytechnique at sixteen, illness, medicine among the poor, the eye and two fingers (no substance, no year), "que le souvenir de ses glorieux travaux".

**(12.430) The sittings.** [historical claim] S: Monday 23 July 1838, the attendance is noted; Monday 30 July, 20 and 27 August 1838: the place of director of studies, Arago's commission, Coriolis presented and elected 42 of 43 on 27 August (38 days after the funeral); Monday 22 October: the candidacy for the place in the section of physics; Monday 3 December 1838 (the header prints "5", a Wednesday): the place is adjourned six months, 29 against 18 (OCR) [units.py §0]. G: the page images are not opened.

**(12.431) Arago on the papers.** [historical claim] S: Monday 17 September 1838, 59 days after the funeral (OCR; Comptes rendus 7, pp. 603 to 604): the papers that the family gave Arago: the manuscript on animal heat presented Monday 2 December 1822 (5768 days before 17 September 1838); the work on the specific heats of gases "ni rédigés ni même coordonnés"; "un petit carré de papier" in the ashes of the chimney of Dulong's study [units.py §0, §9]. G: all OCR.

**(12.432) Hess.** [historical claim] S: Hess's letter from St Petersburg, dated Friday 12 October 1838 (Julian) = Wednesday 24 October 1838 New Style, names the "Compte rendu du 13 septembre" (13 September 1838 was a Thursday), where the sitting of the Académie was Monday 17 September; the law "la même quantité de chaleur, pour la même quantité d'oxigène" (OCR) [units.py §9]. G: neither date is chosen.

**(12.433) The table of 19 November 1838.** [second-hand figure] S: Monday 19 November 1838, 63 days after 17 September, a note with the table from the laboratory registers (22 substances, 71 values; the counts are the report's and are OCR); the hydrogen gives 5 pairs (gas, oxygen) of which the oxygen is twice the gas in 3 (the pairs 3108.6 and 3111.3 are OCR damaged), the marsh gas 4 pairs of which the oxygen is half the gas in all 4; the mean of the five hydrogen numbers is 3106.64, the mean of three carbonic oxide numbers 3130.33, and the ratio 1.0076 [units.py §9]. The fixed-tolerance script flags 2 (OCR digits). One sentence links the specific heats and the heats of combustion; "atome" does not occur. G: the writer reads the sentence from the OCR text and says that the page image was not seen.

**(12.434) Dates.** [historical claim] S: funeral Friday 20 July 1838 to Monday 17 September 1838: 59 days; 17 September to 19 November: 63 days; 19 November to 3 December: 14 days; 20 July to 19 November: 122 days; Monday 27 August 1838 is 38 days after the funeral [units.py §0].

**(12.435) to (12.444): reserved.** (12.445) to (12.459): reserved.

**Proofs to write (12.9).** None beyond the dates and the means of (12.433). Layer 1: the note; Layer 2: none.

**Ties used.** Dulong and Arago (the funeral speech; the sorting of the papers); Dulong and Hess (a letter to the Académie); Dulong and Coriolis (the successor in the École). **Not found:** the day of death; the steam commission of 1823; the report's signatures; Dulong's marriage; the page images of the Comptes rendus.

**Consequence (last paragraph).** Join 9: the chapter hands on by the two documents that Clapeyron cites in 1834: Dulong 1829 (the compression heat of air 0°,421) and the commission's pressures to 224 degrees; chapter 13 starts in 1801, with the engines that Carnot names, and comes back to those two numbers (13.6 and 13.7). The later history of the law (Regnault, Neumann, Kopp) is for chapter 14 and after; the rule that fixes atomic weights is for chapter 21; the product that is not constant is for chapters 28 and 38. One line each.

**Notes.** [^129-n]. Rows 12:G12-27 to G12-31, 12:V12-1 to V12-3, V12-7, V12-8, V12-23.

---

# Part 3. The join table (frame, internal)

Rule of the check for step 8: for each join, the last paragraph of one episode and the first paragraph of the next share a named person, a dated document, a named quantity, or the object. Where a join rests on two dates only, the text says "two dates only". Every join has the status "provisional" until the two paragraphs are written and read side by side. The one object of the chapter is the heat of a body per degree. The one question is: does each atom hold the same heat?

**Source of join 0.** `CH11-PLAN.md` (written 2026-12-12, the seventeenth session) exists and was read for this table. It is a plan, not a chapter text, and chapter 11 is not written. Join 0 is therefore **provisional**, as `CH12-PLAN.md` section 10 requires. The statements of `CH11-PLAN.md` that this join uses: chapter 11 has eight episodes; it ends in April 1823 (the sheet of the *Mécanique céleste*, livre XII) with Laplace's 337.144 and 337.715 m/s against the observed 340.889 m/s, and with the ratio of the specific heats printed as 1,3748 on the word of two chemists whose paper does not exist in print (episode 11.8, "Consequence"); it hands on "Dulong's measurement of 1829"; it asks that chapter 12 say what Dulong measures against 1,3748 and not call 1829 "the first" measurement of the ratio (entry "gives"); it finds no visitor tie of the kind of chapter 12 (decision D9); it hands to later chapters the specific heat of air per weight 0.2669 and the table of Delaroche and Bérard (air = 1; 0.9033 to 1.5530).

| Join | From | To | What the two paragraphs share | Time | Status |
|---|---|---|---|---|---|
| 0 | chapter 11, last paragraph (11.8) | 12.1, first paragraph | **Object:** the specific heat of a gas: the value 0.2669 (and 0.267) of Delaroche and Bérard, the ratio 1,3748 that Laplace prints, and, in 12.7, the ratio $k$ that Dulong measures by the pitch of a pipe. **Person:** Gay-Lussac (with Welter, he communicated to Laplace the four experiments whose mean, 1,3748, Laplace prints in chapter 11; no print by Gay-Lussac or Welter gives the ratio; in chapter 12 one of the two editors of the *Annales* in which every paper of the chapter is printed). **Dated document:** *Annales de chimie* 85, 1813, in which Delaroche and Bérard print 0.2669, and the prize question that the Institut set on Monday 7 January 1811; the prize memoir of 1818 answers "le prix de physique relatif à la marche des thermomètres et aux lois du refroidissement" (p. 322, IMG). | **The time steps back**: chapter 11 ends in April 1823; 12.1 begins in 1815 (Monday 29 May 1815). The first sentence of 12.1 says it. 1823 to 1815 is eight years. | provisional |
| 1 | 12.1 | 12.2 | **Dated document:** the prize memoir of Dulong and Petit in tome 7 of the *Annales* (the three cahiers, pp. 113 to 154, 225 to 264, 337 to 367); the prize of Monday 16 March 1818. **Persons:** Dulong, Petit. **Quantity:** the air thermometer against the mercury thermometer, which is the thermometer of the law of cooling. | forward (1815 to March 1818, then the print of 1818) | provisional |
| 2 | 12.2 | 12.3 | **Person:** Petit, the second name of the prize memoir. **Dated document:** *Annales* 8, cahier of Monday 27 July 1818 (133 days after the prize), where Petit publishes alone. The law of cooling of 12.2 and the steam of 12.3 are both a heat per degree; the steam work uses 0.267 of Delaroche and Bérard (the object of join 0). | forward (Feb. to Apr. 1818, then July 1818) | provisional |
| 3 | 12.3 | 12.4 | **Person:** Dulong, who, 28 days after the cahier of 27 July, meets Berzelius (arrival Monday 24 August 1818). **Dated documents:** the cahier of 27 July 1818 and the arrival of 24 August 1818. A shared person is Petit's colleague Dulong, not Petit. | forward, 28 days | provisional |
| 4 | 12.4 | 12.5 | **Dated document:** the memoir read on Monday 12 April 1819 (head: "Présentées à l'Académie des Sciences le 12 avril 1819"), 42 days after Berzelius's letter of Monday 1 March 1819. **Persons:** Dulong, Berzelius (the memoir names no source for any of the 13 weights, so the book does not say that the water work enters them). **Quantity:** the weight of an atom, oxygen = 1. | **Two dates only for the order**: 12.4 runs from 24 August 1818 to 1820 and 12.5 begins on 12 April 1819, inside it. The first paragraph of 12.5 says that the water paper of 1820 is told in 12.4 and is later than the memoir. | provisional |
| 5 | 12.5 | 12.6 | **Quantity:** the 13 weights of the table of p. 403 and the 13 weights of Berzelius's *Essai*. **Dated documents:** the memoir of 12 April 1819; Berzelius's letter of Sunday 2 May 1819 (20 days after the memoir). **Persons:** Dulong, Petit, Berzelius. | forward (April 1819; the *Essai* has the date 1819 on the title page and no day) | provisional |
| 6 | 12.6 | 12.7 | **Person:** Dulong, now alone. **Dated documents:** Petit's death on Wednesday 21 June 1820 (the last date of 12.6) and Dulong's election to the Académie on Monday 27 January 1823, 950 days later; Dulong's memoir of 1828 to 1829 is the first work of Dulong alone that the chapter tells (12.1 to 12.6 tell joint work). **Quantity:** the specific heat of air 0.267 (12.3, 12.5) and the pipe. | forward (1820, then 1823 and 1828 to 1829) | provisional |
| 7 | 12.7 | 12.8 | **Person:** Dulong (and Arago, named as the author in the convention of 12.8). **Dated documents:** the election of 27 January 1823 and the ordinance of Thursday 9 October 1823, 255 days later; the memoir of Sunday 18 May 1828, printed 1829. **Quantity:** the compression of air and the pressure of a gas (Boyle's rule to 27 atmospheres in 12.8; the compression 1/267 in 12.7). | **Two dates only for the order**: 12.7 begins in January 1823 and reaches 1829; 12.8 begins with the ordinance of October 1823 and reaches 1830. The two spans overlap. The first paragraph of 12.8 says it. | provisional |
| 8 | 12.8 | 12.9 | **Persons:** Dulong, Arago. **Dated document:** the text of tome 43 (1830) is Dulong's last printed work; the funeral of Friday 20 July 1838 (Arago speaks for the Académie). **Quantity:** the table of pressures to 24 atmospheres; the heats of combustion of the note of 19 November 1838. | forward (1830, then 1838); the day of the text of 1830 is not known, so the text says "eight years" or "in 1830 and in 1838" and gives no count of days | provisional |
| 9 | 12.9 | chapter 13 | **Dated documents:** Dulong 1829 (the compression heat of air, 0°,421) and the commission's text of 1830 (pressures to 224 degrees), the two documents that Clapeyron cites in 1834. **Persons:** Petit (his paper of 1818 and Carnot's footnote at p. 86, from `CH13-PLAN.md` join 0) and Dulong. **Object:** the specific heat of air, 0,267, with the table of Delaroche and Bérard (chapter 11). The last paragraph of 12.9 says that chapter 13 starts in 1801, with the engines that Carnot names, and comes back to those two numbers at 13.6 and 13.7. | **The time steps back**: 12.9 ends in 1838; chapter 13 begins in 1801. The text says it. | provisional on both sides |

**Proposed text of join 0 (a model for the writer of 12.1, not book text).** One sentence for each of the three shared items and one for the step back in time. Model: "Chapter 11 ended in April 1823 with a number that two chemists had measured and that only Laplace printed, as communicated to him: 1,3748, the ratio of the two specific heats of air, with which Laplace corrected the speed of sound and still fell 3.174 m short. The same Gay-Lussac who communicated that number, with Arago, edited the *Annales* in which this chapter begins. The chapter goes back eight years, to Monday 29 May 1815, when a prize question that the Institut had set on Monday 7 January 1811 was still open, and it asks a different question of the same object, the heat that a body holds for each degree." The writer replaces the model by his own words after he reads the last paragraph of chapter 11 as written. If chapter 11 ends differently, the writer keeps the three shared items and changes the text; he tells the main session.

**What chapter 12 says about 1,3748 and 1,421 (instruction from the plan of chapter 11).** The chapter does not call Dulong's 1829 measurement "the first" measurement of the ratio. It says what Dulong measures against the 1,3748 of Laplace: $k$ of air = 1,421 (computed 1.4216), which differs from 1,3748 by 0.0462, that is 3.36 per cent of 1,3748 [units.py §7]. The two numbers are not from one method: 1,3748 is a mean of four experiments of Gay-Lussac and Welter that Laplace prints; 1,421 is the square of the ratio of two speeds (the observed 333.0 and the speed from Newton's formula 279.29) in a pipe. The premise that the squared ratio of the speeds is the ratio of the specific heats is Laplace's theorem (proved in chapter 11).

**Chronology exceptions, as the text must tell them.**
1. Join 0: 1823 to 1815 (steps back eight years).
2. Join 4: 12.4 runs to 1820, 12.5 begins on 12 April 1819 (inside the span of 12.4).
3. Join 7: 12.7 begins in January 1823 and reaches 1829; 12.8 begins in October 1823 and reaches 1830.
4. Join 9: 1838 to 1801.
The plan (section 10, item 4) names two exceptions: "12.4 begins in Aug. 1818 (before 12.3 ends)" and "12.7 begins with the election of 1823 (before 12.8 ends)". The first of the two does not hold in this frame: 12.4 begins on 24 August 1818, 28 days after the dated document of 12.3 (27 July 1818); the real overlap is 12.4 and 12.5. The second holds in the form of item 3. Part 4.2 records the change.

**The last paragraph of each episode and the first of the next (check for step 8).** A writer keeps the sentence of "Consequence" in Part 2 that names the next episode, and the next writer begins "Situation" with the shared item of this table. Both write the shared item with the same number and the same date.

---

# Part 4. Changes, checks, owners, doubts (frame, internal)

## 4.1 Decision: nine episodes, no merge

The plan has nine episodes. The task of this stage allowed a merge of 12.1, 12.2 and 12.3. This frame keeps nine. Reason: the three episodes are three documents with three separate pages of proof. 12.1 is the paper of 1815 with its tables of the thermometers and the prize (Annales 7, pp. 113 to 154 and pp. 322 to 324). 12.2 is the law of cooling of pp. 225 to 264 and 337 to 367, with the functional equation of Layer 2. 12.3 is Petit's own paper of July 1818 in tome 8 (pp. 287 to 305), which has its own units and its own figures (17 kg m and 72.2 kg m). A merge would put two Layer 2 proofs and one separate paper into one episode. The alternative, to merge 12.1 and 12.2 (one prize memoir, one episode), is possible and loses the table that moved (8 1/3, 8.23, 7.30). The main session may change this decision before the writers start; the blocks of Part 1 then change too.

## 4.2 Changes against the plan (`CH12-PLAN.md`)

1. **Flag count of the gases script.** The plan says `gases.py` has "7 FLAG". A rerun of `code/ch12/step6-checks/gases/gases.py` prints "flags: 6" and PASS. This frame uses 6 (12.304).
2. **Implied oxygen counts.** The plan says four non-integer counts. A recount gives five: bismuth 1.5, gold 1.5, iron 1.5, silver 0.499, cobalt 0.667 (12.243).
3. **Selection test.** A first reading of the plan says that every rival factor lies 25 per cent or more from the mean. With the six candidates 1, 3/4, 2/3, 1/2, 1/3, 1/4 the nearest rival is 2/3 for bismuth, 9.25 per cent below the mean. With the five factors of the memoir (no 2/3) the nearest rivals are platinum at 23.74 and sulphur at 24.42 per cent, and every other row is above 26 per cent (12.245). No sentence of the chapter says "25 per cent or more".
4. **"0°,4".** The text of the commission says that the largest difference between the table and the observations is "0°,4". The table has 0.73 at row 1 (12.373). The text and the table are shown side by side.
5. **The ratio 1/16.** The plan has 1/16.0 for the old and new weight of hydrogen. The script gives 6.26 per cent, which is 1/15.97 (12.135).
6. **Boyle.** The flag of `boyle.py` is at p = 2023.666 (print 18.872; recomputed 18.8266). The largest departure of V observed from V calculated is at p = 999.236 (0.737 per cent). The two rows are different (12.377).
7. **Ratio lists.** The list of air has 31 values (mean 1.3594), the list of hydrogen 25 values (mean 1.2996). The first count of this stage (30 and 26) was wrong (12.52).
8. **Chronology.** The plan names the exception "12.4 begins in Aug. 1818 (before 12.3 ends)". 12.3's dated document is 27 July 1818 and 12.4 begins on 24 August 1818, 28 days later. The real overlap is 12.4 (to 1820) and 12.5 (12 April 1819) (Part 3).
9. **The ledger sentence on the water.** The ledger (mark 6) says that the memoir of 1819 names no source for any weight. A sentence that the water work "does not enter" the weights is therefore not in the frame (12.138, join 4).
10. **Notation.** The plan fixes one notation (section 10, item 5). This frame changes eight letters to keep each letter at the meaning it has in chapters 1 to 10 and 17: the contact exponent $c_p$ became $\chi$; the speed of cooling $V$ became $\mathcal V$; the number of vibrations $n$ became $\nu$; the density $P$ became $\rho_X$; the weight of the atom $W$ became $m_X$; the coefficient 0,00375 is $\beta$; the absolute reading is $\mathcal T$; the product $cW$ is $\mathcal C_X = c_X m_X$. Part 1 has the full table of symbols.
11. **Dulong's age.** The day of birth, 12 or 13 February 1785, is from a later source (Arago's speech has only "au commencement de 1785"). Ages in 12.5 are given for both days where they differ (34 y 2 m 0 d and 34 y 1 m 30 d on 12 April 1819).

## 4.3 Changes of form

Part 1 follows `ch10/CH10-FRAME.md`: head, years, places, persons, question, episode list, what the chapter does not say, results from outside, results table, units, notation, values that conflict, uncertainty table, numbering table, notes `[^120-n]`. Part 2 gives for each item the parts S (statement and status), O (original form), C (form in chapter symbols), D (data) and G (gaps), with a `[units.py §n]` tag. This frame has the blocks of the numbering table with room for the writer: the fixed items come first in each block and the rest is reserved. The file `code/ch12/units.py` has the section number n = 0 for dates and n = 1 to 9 for the episodes.

## 4.4 Numbers checked again

`python -X utf8 -I code/ch12/units.py` prints "checks: 346" and PASS. Two counts are kept apart and never merged: (a) the all-inputs rule (every printed input at its half-unit) finds two real differences, the printed mean 12.488 of 12.4 and the printed product 0,3740 of platinum in 12.5; (b) the fixed-tolerance flags of the step 6 scripts (old flags), printed by `units.py` per script: tables_2 1, tables_1a 2, tables_1b2 4 (and 4 rows beyond 0.015), tables_1c 4, petit 0, water1820 0 rows and 1 mean, table1819 4, weights_essai 0, gases 6, steam 4, boyle 1, combustion 2. A writer quotes the count of the rule that he states. Block check: no number outside its block and no number in two blocks (checked by a short script of this stage on the item headings; 0 outside, 0 repeated). The file has no control character and no tab. Notation in Part 1: every ledger id in Part 1 is of the form `12:L-A12-1` or `12:V12-4` or an HTML-comment code tag; the words "plan", "frame", "step" and the name of a script are not in Part 1.

## 4.5 Owners of shared items

| Item | Owner (first full statement and proof) | Others that use it |
|---|---|---|
| 0.267 (0.2669) of Delaroche and Bérard; Laroche and Bérard's table | chapter 11 (stated and cited by this chapter) | 12.3 uses it in 12.102; 12.5 names the authors (pp. 398, 406); 12.7 uses it as $c_{(p)}$ |
| $\beta$ = 0.00375 and 1/267 | 12.7 (12.301, 12.307) | 12.3 uses 10 m/267 and does not name $\beta$ (12.103) |
| $a$ = 1.007665 and the functional equation | 12.2 (12.43, 12.44) | 12.5 uses the apparatus only |
| Hydrogen density 0,0688 | 12.4 (12.136) | 12.7 prints the same number in the table of p. 150 |
| 12.488 and the hydrogen atom 6.244 | 12.4 (12.134, 12.136) | 12.5 does not use them |
| The 13 weights and the 13 products | 12.5 (12.183 to 12.185) | 12.6 compares them with the *Essai* |
| The *Essai* weights and the factors | 12.6 (12.240, 12.241) | none |
| Petit's death, 21 June 1820 | 12.6 (12.247) | 12.1 gives ages only |
| Compression heat 0,421 and $k$ = 1,421 | 12.7 (12.302, 12.307) | 12.9 and chapter 13 cite it |
| The pressures to 224 degrees; 23.934 atmospheres | 12.8 (12.371, 12.373) | 12.9 and chapter 13 cite them |
| Berzelius's letters | 12.4 (1 March 1819) and 12.6 (2 May 1819) | each episode keeps its own letter |
| Arago | 12.8 (the commission, as the text names it) and 12.9 (the speech, the papers) | 12.6 (named only) |

## 4.6 Records with no source (open in the frame)

1. Date of reading of the prize memoir; Fourier's report; the other commissioners; the programme of the prize (12.1).
2. The day of issue of Berzelius's *Essai*; the month of the number of 1819 and of 1829; the month of tome 15 of the *Annales* (the water paper of 1820) (12.4, 12.5).
3. The day of reading of the joint paper on water (12.4).
4. Dulong's marriage; his day of death; his day of birth (12 or 13 February 1785).
5. The members and the day of the steam commission of 1823; pages 110 and 111 of tome 43 (the table to 50 atmospheres and the signatures); the 30 observations of pp. 99 to 100 (12.8).
6. The statements "Gay-Lussac and Arago edit the *Annales*" and "Dulong writes to Gay-Lussac in 1818" (join 0, 12.1): from `CH12-PLAN.md` section 10; this stage did not check a document for them.
7. The unit of the speed of cooling (degrees per minute) and the "seconde sexagésimale" as the unit of time: assumptions, flagged in Part 1.
8. The second part of Dulong's memoir of 1829 and the Mémoires of 1831.

## 4.7 Doubts

1. **No page image was opened by this stage.** Every page and every quotation in Parts 1 and 2 comes from the plan, the ledger rows and the step 6 scripts. A writer reads the page image of each quotation marked OCR (and of the equations of Petit's paper, 16 of 19 pages OCR only) before print.
2. **Data of the checks.** The step 6 scripts' data were ported into `units.py` inline and were not read again on page images by this stage.
3. **Pages of $b$ and $\psi$.** The pages 353, 354 and 365 for $b$ = 1.233, and 255 and 359 for the radiating ratio, come from the data index of the ledger; the ratio is OCR only.
4. **The letter $k$.** `CH11-PLAN.md` fixes no letter for the ratio of the specific heats. Poisson prints $k$ for the ratio (Annales 23, p. 10, IMG), and Biot (1802) writes $k$ for the ratio minus one (k = 0,2869; the speed is Newton's times $\sqrt{1+k}$). This chapter takes $k$ as the ratio, with Poisson and with Dulong's own letter. The writer of 12.7 says in one sentence that Biot's $k$ in chapter 11 is a different quantity, and follows chapter 11 if it fixes another letter.
5. **The names of the gases in the table of p. 150 and the names Tredgold, Roche and Coriolis** for the formulas of p. 108 are as the ledger and the scripts give them; the writer reads them on the image.
6. **The forms of 12.372.** The four forms are this book's reconstruction from the printed columns; the printed formulas are not copied here.
7. **Berzelius's letter of 2 May 1819** says "all simple gases" and "a few days ago"; the flag of the lives report stays open (ledger mark 3 (iv)).
8. **The 12.5 reading of platinum.** The book does not say which of the three readings (printed 0,3740; the product 0.350424; platinum left out) the authors had.
9. **Chapter 11 is not written.** Join 0 is provisional. A writer of 12.1 reads the last paragraph of chapter 11 as written before he writes.

## 4.8 What the record did not have

Pages 110 and 111 of tome 43; the first printing of tome 2 (1816) of the *Annales*; the programme of the prize and Fourier's report; the date of reading of the prize memoir; the plates of the three cahiers; a word-for-word comparison with the reprint of the *Journal de l'École polytechnique*; the 16 pages of Petit's paper on the image; the Comptes rendus images of 1838; the day of death of Dulong; the commission of 1823 (members, day); the second part of Dulong's memoir of 1829; any number from the authors for the agreement of the law with the methods of mixtures; any document that divides the work between Dulong and Petit; any contact of Berzelius with Dalton in 1818 (the claim that Berzelius visited Dalton is not supported); a chapter 11 text.


<!-- Main session 2026-12-12: join 0 aligned with CH12-PLAN.md section 10 join 0 (fixed from CH11-PLAN.md section 10 item 8) and with ch11/CH11-FRAME.md. Where this frame still says "provisional" for join 0, read: fixed on the plan side; the writer of 12.1 still reads the last paragraph of chapter 11 as written. -->
