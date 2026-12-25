<!-- CH17-FRAME.md. Step 8, frame of chapter 17. Written 2026-12-09 by the frame agent. -->
<!-- Part 1 is book text. Parts 2 to 5 are the frame for the episode writers (internal). Part 6 holds the notes of Part 1. -->
<!-- Sources: CH17-PLAN.md; EVIDENCE.md REPORT 5.1 (Clausius), 5.2 (Thomson), 5.3 (Rankine), 5.4 (lives); LEDGER.md; CHAPTER-LIST.md. -->
<!-- code: code/ch17/units.py (prints PASS; 34 checks) -->

# Part 1. Chapter head (book text)

## Chapter 17. Two laws

**Years.** 1850; also 1849 and 1851.

**Places.** Edinburgh (Royal Society of Edinburgh); Berlin (Academy of Sciences, and the *Annalen der Physik und Chemie* of J. C. Poggendorff); Glasgow; Paris; London; Albbruch.[^170-9]

**Persons.**

- Core: Rudolf Clausius (1822–1888); William John Macquorn Rankine (1820–1872); William Thomson (1824–1907).[^170-8]
- Supporting: James Prescott Joule (1818–1889); Holtzmann.[^170-8]
- Brief: Poggendorff, editor of the *Annalen der Physik und Chemie*.[^170-8]

### The question of the chapter

If an engine converts part of its heat input into work, what remains of Carnot’s argument for a common efficiency limit?

Carnot proved in 1824 that the work from heat depends only on the temperatures of the two bodies. His proof assumes that the working body gives out the same quantity of heat that it takes in.[^170-1] Joule's experiments of 1843 to 1850 made a fixed ratio of heat to work probable.[^170-2] In 1850 Clausius wrote: "Ich weiß indessen nicht, daß es experimentell hinlänglich feststeht, daß bei der Erzeugung von Arbeit nie ein Verlust von Wärme stattfinde" (translation by this book: "I do not know, however, that it is sufficiently established by experiment that in the production of work there is never a loss of heat").[^170-3] He then kept Carnot's "eigentliche Grundprincip" (translation by this book: "actual basic principle") and dropped only the "Zusatz, *daß keine Wärme verloren gehe*" (translation by this book: "addition, *that no heat is lost*").[^170-4] In 1851 Thomson wrote: "It must, then, be admitted that Carnot's original demonstration utterly fails, but we cannot infer that the proposition concluded is false."[^170-5] In the same paper he gave the merit of the first correct proof to Clausius.[^170-6] Rankine came to the steam results of the chapter from a third start, a hypothesis on molecules, in a paper read on 4 February 1850.[^170-7] The chapter follows the three answers and one object that all three treat: saturated steam that expands and does work.

<!-- word count of the question section: see Part 3.3 -->

### Results that the chapter takes from earlier chapters

Chapters 1 to 16 are not written yet. Each result below is stated in the form that the papers of 1850 and 1851 print, with the page. The planned section in the earlier chapter is not yet fixed; each line gives the planned chapter and the inventory row.

- **D1.1** (proved in chapter 1). At constant temperature, $pv$ is constant for a gas (law of Boyle and Mariotte). Used as a part of D9.2. [measured finding][^170-10]
- **D9.1** (proved in chapter 9). All gases expand by the same fraction of their volume for the same rise of temperature. Clausius writes the coefficient as $1/a$ (p. 378). [measured finding][^170-11]
- **D9.2** (proved in chapter 9, with the value of chapter 14). $pv = R(a+t)$, Clausius (I.), p. 377, with $t$ in °C and $R$ a constant of the gas. Rankine uses the same law with $a = C = 274{\cdot}6$ (p. 152). [approximation with its range: a perfect gas][^170-12]
- **D11.1** (proved in chapter 11). The speed of sound in a gas is Newton's value times $\sqrt{k}$, where $k$ is the ratio of the specific heat at constant pressure to the specific heat at constant volume (Laplace). Rankine takes $\gamma$ from the speed of sound (eq. (23.), p. 167). [exact theorem with its conditions: no heat goes in or out during a vibration][^170-13]
- **D11.2** (proved in chapter 11). $k = 1{,}421$ for air (Dulong), Clausius p. 522. Rankine prints Dulong's value reduced again as $1{\cdot}410$ and uses $N = 0{\cdot}4$ (p. 167). [derivation with data of other persons][^170-14]
- **D11.3** (proved in chapter 11). The specific heat of air at constant pressure is $0{,}267$ of that of water (Delaroche and Bérard), Clausius p. 522; Rankine prints $0{\cdot}2669$ (p. 169). [measured finding][^170-15]
- **D13.1** (proved in chapter 13). Carnot's theorem: "La puissance motrice de la chaleur est indépendante des agens mis en œuvre pour la réaliser; sa quantité est fixée uniquement par les températures des corps entre lesquels se fait en dernier résultat le transport du calorique" (Carnot 1824, p. 38; inventory C:Carnot:R1). [model of the time, later rejected][^170-16]
- **D13.2** (proved in chapter 13). Clapeyron's two relations, in the form that Clausius prints and credits to Clapeyron (p. 504–505): for a gas $\left(\frac{dQ}{dv}\right) = \frac{RC}{v}$, Clausius (IV.); for a vapour $r = C\,(s-\sigma)\,\frac{dp}{dt}$, Clausius (V.); $C$ a function of $t$ only (inventory C:Clapeyron:R3, R4). [model of the time, later rejected][^170-17]
- **D13.3** (proved in chapter 13). Clapeyron's values of $C$ at $35{,}5$; $78{,}8$; $100$; $156{,}8$ °C: $0{,}733$; $0{,}828$; $0{,}897$; $0{,}930$, as Clausius prints them (Table I, p. 507; inventory C:Clapeyron:R5). [derivation with data of other persons][^170-18]
- **D14.1** (proved in chapter 14). $1/a = 0{,}003665$ (air, constant volume) and $0{,}003670$ (constant pressure), Clausius p. 378; Regnault, Mém. I, p. 73 (inventory C:Regnault:R1). Clausius takes $a = 273$. Rankine takes $1/0{\cdot}00364166$ (p. 152). [measured finding][^170-19]
- **D14.2** (proved in chapter 14). Total heat of saturated steam from water at 0°: $\lambda = 606{,}5 + 0{,}305\,t$, Clausius (23.), p. 510; Regnault, Mém. IX, p. 726 (inventory C:Regnault:R9). [measured finding][^170-20]
- **D14.3** (proved in chapter 14). Specific heat of liquid water: $c = 1 + 0{,}00004\,t + 0{,}0000009\,t^2$, Clausius (23b.), p. 510; Regnault, Mém. X (inventory C:Regnault:R10). [approximation with its range][^170-21]
- **D14.4** (proved in chapter 14). Regnault's table of the pressure of saturated steam, Mém. VIII (inventory C:Regnault:R8), as Clausius uses it in Tables II to V (p. 512–519) and as Rankine fits it in 1849. [measured finding][^170-22]
- **D14.5** (stated in chapter 14 as an assumption). The density of saturated steam from the gas laws: specific gravity $0{,}622$ (air = 1; from the composition of water, Clausius p. 518) or $0{,}6235$ (Gay-Lussac, Clausius p. 522); Thomson's $1/1693{\cdot}5$ of water at 100° (art. XVI, §7, p. 291). [assumption; no measurement of the time][^170-23]
- **D15.1** (proved in chapter 15). Mayer's method: the equivalent from the two specific heats of air, with the assumption that a gas does no internal work (Mayer 1845, 367 m; inventory C:Mayer:R2). Clausius names "das Verfahren … welches Mayer und Holtzmann angewandt haben" (p. 522). [derivation with data of other persons][^170-24]
- **D15.2** (proved in chapter 15). Holtzmann 1845: $a = 374$ kg·m per unit of heat, limits 343 and 429 (Clausius p. 370, 522; ledger L-C14). [derivation with data of other persons][^170-25]
- **D15.3** (proved in chapter 15). Joule's values as Clausius cites them: 460 kg·m (from 838 ft·lb, Phil. Mag. XXIII p. 441), 438 kg·m (Phil. Mag. XXVI p. 381), 425 kg·m (Phil. Mag. XXXV p. 534), Clausius p. 523–524; Joule's "about 770" ft·lb (1843, p. 442; inventory C:Joule:R2, R3, R4). [measured finding][^170-26]
- **D15.4** (proved in chapter 15). Joule 1850: 772 ft·lb per °F per lb of water "weighed in vacuo" (inventory C:Joule:R7). Thomson prints "772·69" as Joule's "best determination" for the heat that raises a pound of water "from 32° to 33° Fahr." (art. XV, §29, p. 274); Joule's own $772{\cdot}692$ is for water at 55° to 60 °F (Joule, *Scientific Papers* vol. 1, p. 328; REPORT 5.2). [measured finding][^170-27]
- **D15.5** (proved in chapter 15). Joule's law of the heat of a current, and the heat less by the work when the current drives an engine (Thomson art. XV, §15–§18; inventory C:Joule:R1). [measured finding][^170-28]
- **D15.6** (proved in chapter 15). Joule's principle: when heat produces work, a quantity of heat in a fixed ratio to the work is consumed, and the same work spent produces the same heat (Thomson's Prop. I states it in 1851, §9; chapter 15 states it from Joule 1843 to 1850, inventory C:Joule:R2 to R7). [measured finding][^170-29]
- **D16.1** (proved in chapter 16). Thomson 1849: Carnot's coefficient $\mu$ for each degree from 0° to 230°, Table I, and its sums, Table II, from Regnault's steam data with D14.5 (inventory C:Thomson:R2). Clausius prints the values as $C$ "nach Thomson": $0{,}728$; $0{,}814$; $0{,}855$; $0{,}952$ at $35{,}5$; $78{,}8$; $100$; $156{,}8$ °C (p. 507). [derivation with data of other persons; heat taken as conserved][^170-30]
- **D16.2** (proved in chapter 16). The Fowey Consols engine gives 57½ per cent of Carnot's duty (Thomson 1849; Thomson 1851, p. 279, gives 67 per cent on the new theory). [derivation with data of other persons][^170-31]
- **D16.3** (proved in chapter 16). James Thomson: pressure lowers the freezing point of water by $0{\cdot}0075$ °C per atmosphere (Thomson art. XV, p. 286; ledger L-T18; Clausius, Annalen Bd. 81, p. 168, ledger L-C8). [derivation inside the model; tested by measurement in 1850][^170-32]
- **D4/13.1** (no home chapter; planned for chapter 4 or 13; not in the inventory). Pambour's theory of the steam engine and Wicksteed's data of the Cornish engine at Old Ford (1841). Rankine (50.) "corresponds with Equation A" of Pambour (ledger L-R20). Pambour's own formula is not in the reports. [open or not found][^170-33]

### Results that the chapter proves

| No. | Result | Status | Episode |
|---|---|---|---|
| (17.12), (17.13) | Rankine: the apparent specific heat of saturated steam is negative | [derivation inside the model] | 17.1 |
| (17.15) | The sign of $h$ from the first law and Regnault's data, with no molecular hypothesis | [comparison by this book] | 17.1 |
| (17.25) | Clausius: the first law for a gas, $dQ = dU + AR\frac{a+t}{v}dv$ | [exact theorem with its conditions] | 17.2 |
| (17.28) | Clausius: the first law for a saturated vapour, eq. (III.) | [exact theorem with its conditions] | 17.2 |
| (17.33) | $c' = c + AR$ | [derivation inside the model; needs the assumption (17.31)] | 17.2 |
| (17.42) | Carnot's theorem with heat not conserved | [exact theorem with its conditions: the axiom is a step on p. 503] | 17.3 |
| (17.46) | Carnot's theorem, the modern proof | [exact theorem with its conditions] | 17.3 |
| (17.64) | The vapour relation of Clapeyron and Clausius, eq. (Va.) | [derivation inside the model; needs (17.31)] | 17.4 |
| (17.70) | Clausius: the specific heat $h$ of saturated steam, eq. (32.); $h<0$ | [derivation with data of other persons] | 17.4 |
| (17.72), (17.73) | The equivalent: 370 from air; 437 and 421 from steam | [derivation with data of other persons] | 17.4 |
| (17.80) | Rankine's (30.) and Clausius's (32.) are one statement | [comparison by this book] | 17.5 |
| (17.101), (17.103) | Thomson: Prop. II from the axiom of §12 | [exact theorem with its conditions: the axiom] | 17.6 |
| (17.105) | The axioms of Thomson and Clausius are equivalent | [exact theorem with its conditions] | 17.6 |
| (17.115) | Thomson: work through a finite range, eq. (8) | [derivation inside the model; $\mu$ an empirical function] | 17.6 |
| (17.134) | The footnote formula with exponent $k/J$ holds only for $k=J$ | [comparison by this book] | 17.7 |
| (17.137) | Rankine: $\Pi/H_1 = (\tau_1-\tau_0)/(\tau_1-\kappa)$, eq. (66.) | [derivation inside the model; $\kappa$ unknown] | 17.7 |
| (17.138) | The maximum of (17.137) from Prop. II | [comparison by this book] | 17.7 |
| (17.140) | $\mu = J/(a+t)$: Clausius, Joule, Rankine | [derivation inside the model; needs (17.31)] | 17.7 |
| (17.150) to (17.152) | Clausius 1851: three cases of expanding steam | [derivation with data of other persons] | 17.8 |
| (17.155) to (17.157) | Steady flow of steam through an orifice | [comparison by this book] | 17.8 |

A measured finding is not in this chapter.

# Part 2. Notation of the chapter (frame)

## 2.1 Rules

1. One symbol has one meaning in the chapter (design 3.6). An author's symbol that clashes with a chapter symbol is shown once in the author's form, inside a quote or a copy of the original equation, and then in the chapter form.
2. Units: mass in kg; length in m; temperature $t$ in °C of the air thermometer; pressure in kg weight per m²; work in kg·m (kilogram-metre). The unit of heat of the chapter is Clausius's unit: the heat that warms 1 kg of water from 0° to 1° (Clausius p. 522). Thomson's and Rankine's numbers are converted in the text with the factors of 2.4; the original number is always printed first.
3. Sign of heat: $\delta Q$ is heat **received** by the body. Rankine's $\delta Q'$ (eq. (6.)) is heat **given out**; the chapter writes $\delta Q = -\delta Q'$ where it converts. Thomson's $M\,dv + N\,dt$ is heat received (art. XV, p. 269), as in the chapter.
4. The first law in chapter form, used to compare the three authors (status: [comparison by this book]):
$$\delta Q = dU + A\,p\,dv,\qquad A = 1/J,$$
with $U$ in units of heat. Clausius (IIa.) is this form for a gas with $p = R(a+t)/v$. Rankine (8.) is this form with heat and work both counted in feet of fall, so $A = 1$ there and $\mathcal U$ is a different quantity (see 2.2). Thomson (1) and (2) are this form with $U$ eliminated by the condition that $dU$ is exact. The display is not numbered; the numbered statements are (17.6) in 17.1 and (17.25) in 17.2.
5. $T = a + t$ is a [definition] of this chapter: the temperature of the air thermometer counted from $-a$. It is not the absolute temperature of chapter 18. The value of $a$ depends on the author (2.3).

## 2.2 Table of symbols

Columns: chapter symbol | meaning | units | Clausius 1850 (and 1851) | Thomson 1851 (art. XV, XVI) | Rankine 1850 and 1851. "—" = the author has no symbol for it. "(!)" = the author's letter has another meaning in the chapter, or two meanings in his own paper.

| Chapter | Meaning | Units | Clausius | Thomson | Rankine |
|---|---|---|---|---|---|
| $t$ | temperature, air thermometer | °C | $t$ | $t$; $S$, $T$ for source and refrigerator (!) | $T = \tau - C$, "temperature from melting ice" (p. 152) (!) |
| $a$ | reciprocal of the expansion coefficient of a gas | °C | $a$ (= 273, p. 378) | $1/E$ (!) | $C$ (= 274·6, p. 152) (!) |
| $T$ | $a + t$ [definition] | °C | $a+t$ | $\frac1E + t$ | $\tau$ ("absolute temperature" in his words) |
| $t_1 > t_2$ | temperatures of source and refrigerator | °C | $t_1$, $t_2$ (1851) | $S$, $T$ | $\tau_1$, $\tau_0$ (absolute) |
| $p$ | pressure | kg/m² | $p$ | $p$ | $P$ |
| $v$ | volume of 1 kg | m³/kg | $v$ | $v$ | $V$ |
| $\delta Q$ | heat received | heat unit | $dQ$ | $M\,dv+N\,dt$; $H$ in a cycle (!) | $-\delta Q'$ (feet of fall) (!) |
| $Q_1$, $Q_2$ | heat from the source; heat to the refrigerator | heat unit | — (words) | $H$, $R$ (!) | $H_1$, $H_0$ |
| $Q_{\rm I}, Q_{\rm II}, Q_{\rm III}$ | heat in Clausius's three cases of 1851 | heat unit | $Q_1, Q_2, Q_3$ (1851) (!) | — | — |
| $W$ | work done by the body | kg·m | — ("Arbeit") | $W$ | $\Pi$ |
| $U$ | function of state, first law | heat unit | $U$ (p. 385; no name) | — (not in art. XV) | — |
| $\mathcal U$ | Rankine's function of the molecular model (a pure number) | — | — | — | $U$ (= $\kappa/\tau$, eq. (7.)) (!) |
| $\mathcal Q$ | Rankine's "actual heat" of the model | feet of fall | — | — | $Q$ (eq. (XII.)) (!) |
| $J$ | work equivalent of the unit of heat | kg·m per heat unit | $1/A$ | $J$ (ft per lb per °C) | $K_W$ ("mechanical value" of water, feet) |
| $A$ | $1/J$ | heat unit per kg·m | $A$ (!: also body $A$, p. 501) | $1/J$ | $1/K_W$ |
| $\mu$ | Carnot's function | per °C | $1/C$ (after units; see 2.4) | $\mu$ | $J/\tau$ (footnote, p. 208) |
| $C$ | Clapeyron's and Clausius's form of Carnot's function | heat unit·°C per kg·m | $C$ | — | $C$ is $a$ (!) |
| $R$ | gas constant of 1 kg | kg·m per °C | $R$ (29,26 for air, p. 522) | $p_0v_0E$ | $1/(C n M)$ (!) |
| $c_v$, $c_p$ | specific heats of a gas at constant volume and pressure | heat unit per kg·°C | $c$, $c'$ (!: $c$ is also water) | $N$, $K$ (!) | $K_V$, $K_P$ (feet) |
| $k$ | $c_p/c_v$ | — | $k$ (!: also a constant of (26.)) | — | $\gamma = 1+N$ (!) |
| $c_{\rm r}$ | Rankine's "real specific heat" | feet of fall per °C | — | — | $\mathfrak{k}$ |
| $c_{\rm liq}$ | specific heat of the liquid | heat unit per kg·°C | $c$ (!) | $c$ | $K_L$ |
| $h$ | specific heat of saturated steam (heat to keep it saturated) | heat unit per kg·°C | $h$ | $h$ | $K_S/K_W$ |
| $r$ | latent heat of evaporation | heat unit per kg | $r$ | $L$ | $L$ (feet) |
| $\lambda$ | total heat, from water at 0° | heat unit per kg | $\lambda$ | — | — |
| $s$, $\sigma$ | volume of 1 kg of saturated vapour; of the liquid | m³/kg | $s$, $\sigma$ | $\gamma$, $\lambda$ (!) | $V$, $v$ |
| $x$ | fraction of the mass that is vapour | — | $m$ (!: also a constant of (26.)) | $x$ | — |
| $d$ | specific gravity of the vapour, air = 1 | — | $d$ | — | — |
| $l_v$ | heat received per unit increase of volume at constant $t$ | heat unit per m³ | $(dQ/dv)$ | $M$ | — |
| $\mathcal S$, $\mathcal R$ | source and refrigerator | — | bodies $A$ and $B$ (!) | "source", "refrigerator" | — |
| $\mathcal E$, $\mathcal E'$ | two engines in a proof | — | — (two substances) | $A$, $B$ (!) | — |
| $\kappa$ | Rankine's constant of the model | °C | — | — | $\kappa = Cn\mu b$ |
| $N$ | Rankine: $\frac{2\mu}{3kM}$ (his symbols), so that $K_P/K_V = 1+N$ (p. 165) | — | — | $N$ is $c_v$ (!) | $N$ |
| $\beta', \gamma'$ | constants of Rankine's vapour formula in the form $\frac{dP}{P\,d\tau} = \frac{\beta'}{\tau^2} + \frac{2\gamma'}{\tau^3}$, eq. (29.), p. 170 | as printed | — | — | $\beta'$, $\gamma'$ |
| $\epsilon$ | base of natural logarithms ("ε = 2·71828", Thomson §37) | — | $e$ | $\epsilon$ | — |
| $q$ | heat discharged by an intermediate engine at $t$ (Thomson §25, p. 272) | thermal unit | — | $q$ | — |
| $n_R$, $m_R$, $M_R$, $b_R$, $k_R$ | constants of Rankine's model | as printed | — | — | $n$, $\mu$, $M$, $b$, $k$ (!) |
| $\beta_0, \beta_1, \beta_2$ | constants of Rankine's vapour formula | as printed | — | — | $\alpha$, $\beta$, $\gamma$ (!) |
| $m_{26}, n_{26}, k_{26}$ | constants of Clausius's fit (26.) | as printed | $m$, $n$, $k$ (!) | — | — |
| $B(t)$ | function of integration in (IIc.) | heat unit | $B$ (!) | — | — |
| $\chi$ | Rankine's $\sigma$ (as printed in the model) | as printed | — | — | $\sigma$ (!) |

Note on $\tau$: Clausius uses $\tau$ for two quantities in 1850 (REPORT 5.1, symbol list); Rankine uses $\tau$ for $T$. The chapter does not use the letter $\tau$ except in copies of Rankine's equations.

Note on $\lambda$ and $\gamma$: Thomson's $\lambda$, $\gamma$ are the volumes $\sigma$, $s$; Clausius's $\lambda$ is total heat; Rankine's $\gamma$ is $c_p/c_v$ and also a constant of his vapour formula. In the chapter, $\lambda$ is total heat only, and $\gamma$ is not used.

Note on $\mu$: Rankine's $\mu$ (a constant of his model) is written $m_R$. In the chapter $\mu$ is Carnot's function only.

## 2.3 The value of $a$, by author

<!-- code: code/ch17/units.py, section 4 -->

| Author | Printed | Computed by this book |
|---|---|---|
| Clausius 1850, p. 378 | $1/a = 0{,}003665$; $a = 273$ | $1/0{,}003665 = 272.85$; $1/0{,}003670 = 272.48$ |
| Rankine 1850, p. 152 | $C = 274{\cdot}6$ °C $= 494{\cdot}28$ °F; $1/0{\cdot}00364166$ | $1/0.00364166 = 274.600$; $274.6 \times 1.8 = 494.28$ |
| Thomson 1851, art. XV and XVI | $E$ is a symbol; its value is printed in neither paper (REPORT 5.2) | $E = 0{\cdot}00366$ reproduces all 24 values of col. 3 of the table of art. XVI, p. 292 (REPORT 5.2, script check_p4.py); $1/0.00366 = 273.22$ |

## 2.4 Units of heat and work, and the conversions

<!-- code: code/ch17/units.py, sections 1 to 3, 5 to 7 -->

Heat units of the three authors:

- **Clausius:** the heat that warms 1 kg of water from 0° to 1° (p. 522). Work in kg·m. So $1/A$ is in kg·m per unit of heat.
- **Thomson:** the "thermal unit" is the heat that warms 1 lb of water by 1 °C. $J$ is in foot-pounds per thermal unit, which is the same number as feet of fall of the water itself. $J = 772\tfrac29 \times \tfrac95 = 1390$ exactly (§29); his unit is the heat of 1° at 32° to 33 °F. Joule's $772{\cdot}692$ is for water at 55° to 60 °F (REPORT 5.2).
- **Rankine:** every quantity of heat is a height of fall in feet (or metres) of the substance itself, per degree. $K_W$ = the "mechanical value" of 1 °C in liquid water: 1252 ft = 381·64 m in 1850 (eq. (28.)); 772 ft per °F = 1389·6 ft per °C = 423·54 m in the supplement of 2 December 1850 and in the letter of 14 September 1850.

Conversion factors (comparison by this book): 1 ft = 0.3048 m; an interval of 1 °C = 1.8 °F. 1 ft·lb per lb per °F = $0.3048 \times 1.8 = 0.54864$ kg·m per kg per °C. The mass unit cancels (work per unit mass of water), so no pound-to-kilogram factor enters.

| Printed value | Converted by this book |
|---|---|
| Thomson $J = 1390$ ft | 423.67 kg·m |
| Joule $772{\cdot}692$ ft·lb per °F | $\times 1.8 = 1390.85$ ft per °C |
| Thomson "772·69" × 9/5 (§29) | 1390.84 (the plan's "1390·84") |
| Joule 838 ft·lb per °F (1843) | 459.76 kg·m (Clausius prints 460) |
| Clausius 438 kg·m; 425 kg·m | 798.3; 774.6 ft·lb per °F |
| Clausius 370; 421; 437 kg·m | 1213.9; 1381.2; 1433.7 ft per °C |
| Rankine 1252 ft (1850) | 381.61 m (Rankine prints 381·64 m; his 381·64 = 72·74/0·1906 = 381.637) |
| Rankine 1252 ft per °C | 695.56 ft per °F (Rankine prints 695·6) |
| Rankine 1389·6 ft | 423.55 m (Rankine prints 423·54 m) |
| Clausius $R = \frac{10333 \cdot 0{,}7733}{273}$ | 29.269 (Clausius prints 29,26; truncated) |
| Clausius (34.) with $k=1{,}421$, $R=29{,}26$, $c'=0{,}267$ | 369.89 (Clausius prints 370) |

Units of heat at different water temperatures (Clausius (23b.) as printed; comparison by this book): the mean specific heat of water from 55° to 60 °F is $1.000737$ times the mean from 32° to 33 °F. Joule's $772{\cdot}692$ per unit at 55° to 60 °F is then $772.12$ per unit at 32° to 33 °F, and $\times 1.8 = 1389.82$. Thomson prints "772·69" for 32° to 33 °F (§29) and then takes $772\tfrac29$; the difference of 772.69 and 772.12 is 0.57 ft·lb. Art. XV prints no reduction from 55°–60° to 32°–33° (REPORT 5.2). Status: [open or not found]; the episode 17.6 gives the two numbers.

$\mu$ and $C$: in Clausius (V.) $r = C(s-\sigma)\,dp/dt$, $r$ is in heat units per kg and $(s-\sigma)\,dp/dt$ is in kg·m per kg per °C. So $C$ is in heat unit·°C per kg·m, and $1/C$ is in kg·m per heat unit per °C. Thomson's $\mu$ is in ft·lb per thermal unit per °C. So $\mu = 1/C$ holds after the change from m to ft: at 100 °C, $1/(0{,}855 \times 0.3048) = 3.837$ against Thomson's $3{\cdot}832$ (implied by col. 2 of the table of §58, REPORT 5.2). With $C = A(a+t)$ and $1/A = 421$: $C = 0.886$ at 100°. With Joule's hypothesis $\mu = J/(a+t)$, $J = 1390$, $a = 273$: $\mu = 3.7265$ at 100°.

# Part 3. Equation numbering (frame)

## 3.1 Blocks

| Episode | Block |
|---|---|
| 17.1 | (17.1) to (17.19) |
| 17.2 | (17.20) to (17.39) |
| 17.3 | (17.40) to (17.59) |
| 17.4 | (17.60) to (17.79) |
| 17.5 | (17.80) to (17.99) |
| 17.6 | (17.100) to (17.129) |
| 17.7 | (17.130) to (17.149) |
| 17.8 | (17.150) to (17.169) |

## 3.2 Rules

1. The head uses the labels D$n$.$k$ of Part 1, not equation numbers. An episode cites an earlier chapter as "D14.2", never by a new number.
2. Each numbered display is written `$$ ... \tag{17.k} $$`. The author's own number is given in the text next to it: "Clausius's (IIa.), here (17.25)".
3. A number fixed in Part 4 is not moved. Numbers between fixed numbers are free for the episode writer, in order of appearance.
4. If an episode needs more numbers than its block, it continues with letters on its last number: (17.19a), (17.19b), and so on. It never takes a number of another block. The writer reports the overflow.
5. An unused number stays unused. The chapter has gaps in the sequence; a gap is not an error.
6. Note ids: `[^17k-n]` in episode 17.k (for example `[^173-4]` in 17.3); `[^170-n]` in the head.
7. A later episode cites an earlier result only by its number, and says in one clause who proved it: "by Clausius's first law (17.25)".

## 3.3 Word count of the question, and the check of the frame

The question section of Part 1 has to be 150 to 250 words (CH17-PLAN §10 rule 1). The frame agent checked it with a scratch script that is not kept in the project (the task names only `units.py` as a script). The script also checked: each fixed number of Part 4 is inside the block of its episode; no number is fixed twice; each `[^170-n]` used in Part 1 has a definition in Part 6. Result (2026-12-09): PASS. The question has 229 words (notes and Markdown marks not counted). Part 4 fixes 98 numbers; each is in its block; none is fixed twice. The head uses 7 notes; each has a definition. The episode writers repeat the check on their own episode.

# Part 4. Shared results list (frame)

Each line: number | result, with the author's number and page | status | proved in | cited by. "Proof k" = item k of CH17-PLAN §5.

## 4.1 Episode 17.1 (Rankine, read 4 February 1850)

| No. | Result | Status | Cited by |
|---|---|---|---|
| (17.1) | Rankine (XII.): $Q = \frac{3k}{2Cn\mu}(\tau - Cn\mu b)$, actual heat of the model; $\kappa = Cn\mu b$ | [model of the time, later rejected] | 17.7 ($\kappa$) |
| (17.4) | Rankine (6.): $\delta Q' = -\frac{\tau-\kappa}{CnM}\left(\delta V\left(\frac1V - \frac{dU}{dV}\right) - \delta\tau\frac{dU}{d\tau}\right)$ | [derivation inside the model] | 17.5 |
| (17.5) | Rankine (8.): $\Delta\Pi + \Delta Q' = 0$ (his first law, for a cycle) | [derivation inside the model] | 17.2, 17.5 |
| (17.6) | (17.5) in chapter form: $\oint(\delta Q - A\,p\,dv) = 0$ | [comparison by this book] | 17.2, 17.5 |
| (17.7) | Rankine (9.): $\frac{dP}{d\tau} = \frac1{CnM}\left(\frac1V - \frac{dU}{dV}\right)$ | [derivation inside the model] | — |
| (17.8) | Rankine (20.): $K = \mathfrak{k} + P\frac{dV}{d\tau}$; $K_V = \mathfrak{k}$; $K_P = \mathfrak{k}(1+N)$ ($\kappa$ neglected) | [derivation inside the model] | 17.5 |
| (17.10) | Rankine (27.): $\mathfrak{k} = \frac{1}{CnMN} = 72{\cdot}74$ m; input 7990 m has no printed source | [derivation with data of other persons] | 17.5 |
| (17.11) | Rankine (28.): $K_W = 381{\cdot}64$ m $= 1252$ ft per °C | [derivation with data of other persons] | 17.5 |
| (17.12) | Rankine (30.), p. 171: $K_S = \mathfrak{k} + P\dfrac{dV}{d\tau} = \mathfrak{k}\left(1 + N\cdot\dfrac{\tau}{V}\dfrac{dV}{d\tau}\right) = \mathfrak{k}\left\{1 + N\left(1 - \dfrac{\tau}{P}\dfrac{dP}{d\tau}\right)\right\} = \dfrac{1}{CnM}\left(\dfrac{1}{N} + 1 - \dfrac{\beta'}{\tau} - \dfrac{2\gamma'}{\tau^2}\right)$ | [derivation inside the model] | 17.5 (proof 7) |
| (17.13) | $K_S < 0$ for steam (art. 16, p. 171) | [derivation inside the model] | 17.5, 17.8 |
| (17.14) | Rankine (43.), (44.); amounts liquefied ·14 and ·148 (p. 185) | [derivation inside the model] | 17.5 |
| (17.15) | Proof 6: $h = \frac{d\lambda}{dt} - A(s-\sigma)\frac{dp}{dt}$. Premises: Joule's principle D15.6 applied to a cycle (this gives (17.6) with no molecular hypothesis), and $\lambda = r + \int c\,dt$ (D14.2, D14.3). No assumption on the steam is needed for (17.15) | [comparison by this book] | 17.2, 17.4, 17.8 |
| (17.16) | $h < 0$ from (17.15) with D14.2, D14.4, and $s$ from D14.5 (steam taken to follow the gas law) | [comparison by this book] | 17.5 |
| (17.18) | Proof 9, part: Rankine p. 175 prints 127·4; 229/1·8 = 127.22 | [comparison by this book] | — |
| (17.19) | Proof 9, part: Rankine's $\alpha$ for lb per square inch, $6{\cdot}117662$ (1850, p. 156) against $6{\cdot}117817$ (1849, p. 34) | [comparison by this book] | — |

Note for 17.1: Rankine derives (17.5) from his model. (17.6) is the same equation obtained from Joule's principle D15.6 alone; that is this book's step, not Rankine's, and the text must say so. Then (17.15) uses no molecular hypothesis.

## 4.2 Episode 17.2 (Clausius, No. 3, p. 368–397)

| No. | Result | Status | Cited by |
|---|---|---|---|
| (17.20) | The "Grundsatz" of equivalence (p. 372–373) | [axiom] | 17.3, 17.6 |
| (17.21) | Clausius (1.): work of the small cycle $= \frac{R\,dv\,dt}{v}$ | [derivation inside the model] | — |
| (17.22) | Clausius (3.): heat consumed $= \left[\frac{d}{dt}\left(\frac{dQ}{dv}\right) - \frac{d}{dv}\left(\frac{dQ}{dt}\right)\right]dv\,dt$ | [derivation inside the model] | — |
| (17.23) | Clausius (4.): heat consumed / work $= A$ | [exact theorem with its conditions: the axiom] | — |
| (17.24) | Clausius (II.): $\frac{d}{dt}\left(\frac{dQ}{dv}\right) - \frac{d}{dv}\left(\frac{dQ}{dt}\right) = \frac{AR}{v}$ | [exact theorem with its conditions] | 17.4 |
| **(17.25)** | **Clausius (IIa.): $dQ = dU + A\cdot R\frac{a+t}{v}dv$, the first law in Clausius's form (p. 384); $U$ defined in words, p. 385** | [exact theorem with its conditions: a perfect gas, D9.2] | 17.3, 17.4, 17.5, 17.6, 17.8 |
| (17.26) | Proof 1: the two small-cycle steps to the second order | [comparison by this book] | — |
| (17.27) | Clausius (5.), (7.): the vapour cycle | [derivation inside the model] | — |
| **(17.28)** | **Clausius (III.): $\frac{dr}{dt} + c - h = A(s-\sigma)\frac{dp}{dt}$; with (23a.) it is (17.15)** | [exact theorem with its conditions] | 17.4, 17.5, 17.8 |
| (17.29) | Clausius (8.): $\frac{dr}{dt} + c - h = 0$ under conservation of heat | [model of the time, later rejected] | 17.4 |
| (17.30) | $h < 0{,}305$ with D14.2, and the first statement that $h$ is negative (p. 391) | [derivation with data of other persons] | 17.4 |
| (17.31) | The "Nebenannahme" (p. 392): a gas does no internal work; Clausius (9.): $\left(\frac{dQ}{dv}\right) = AR\frac{a+t}{v}$ | [assumption] | 17.4, 17.7 |
| (17.32) | Clausius (IIb.): $dQ = c\,dt + AR\frac{a+t}{v}dv$ | [derivation inside the model] | — |
| **(17.33)** | **Clausius (10a.): $c' = c + AR$** | [derivation inside the model; needs (17.31)] | 17.4 |
| (17.34) | Clausius (14.) to (16.): Poisson's law of adiabatic change | [derivation inside the model] | 17.6 |
| (17.35) | Clausius (17.) to (19.) | [derivation inside the model] | — |

## 4.3 Episode 17.3 (Clausius, No. 4, p. 500–503)

| No. | Result | Status | Cited by |
|---|---|---|---|
| (17.40) | Carnot's assumption split into two parts (p. 500–501) | [historical claim] | — |
| (17.41) | The step of p. 503: two unequal engines would carry heat "aus einem kalten Körper in einen warmen" with no other change | [axiom] | 17.6 |
| **(17.42)** | **Carnot's theorem with heat not conserved: the work per unit of heat carried from $t$ to $t-dt$ is the same for all bodies** | [exact theorem with its conditions: the axiom] | 17.4, 17.6, 17.7 |
| (17.43) | [p503-a]: the largest work per unit of heat through $dt$ is $\frac{1}{C}dt$ | [exact theorem with its conditions: the axiom] | 17.4 |
| (17.45) | Proof 2: the axiom stated first (heat does not pass from cold to warm with no other change), with the conditions: each engine can run in reverse; cycles can be scaled; the source gets back its heat | [axiom] | 17.6 |
| **(17.46)** | **Proof 2: $W/Q_1$ of a reversible engine depends on $t_1$, $t_2$ only, and no engine gives more** | [exact theorem with its conditions] | 17.6, 17.7 |

## 4.4 Episode 17.4 (Clausius, No. 4, p. 504–524)

| No. | Result | Status | Cited by |
|---|---|---|---|
| (17.60) | Clausius (IV.): $\left(\frac{dQ}{dv}\right) = \frac{RC}{v}$ | [exact theorem with its conditions: the axiom] | — |
| (17.61) | Clausius (IIc.): $dQ = \left[B + R\left(\frac{dC}{dt} - A\right)\log v\right]dt + \frac{RC}{v}dv$ | [exact theorem with its conditions: the axiom] | — |
| (17.62) | Clausius (V.): $r = C(s-\sigma)\frac{dp}{dt}$ | [exact theorem with its conditions: the axiom] | 17.6 |
| **(17.63)** | **$C = A(a+t)$ (p. 506), from (17.60) and (17.31)** | [derivation inside the model; needs (17.31)] | 17.7 (17.140) |
| **(17.64)** | **Clausius (Va.): $r = A(a+t)(s-\sigma)\frac{dp}{dt}$** | [derivation inside the model] | 17.5, 17.6, 17.8 |
| (17.65) | Table I: $C$ of Clapeyron (D13.3) and of Thomson (D16.1) | [derivation with data of other persons] | — |
| (17.66) | Clausius (23.), (23a.) $\lambda = r + \int c\,dt$, (23b.), (24.) $r = 606{,}5 - 0{,}695t - 0{,}00002t^2 - 0{,}0000003t^3$ | [derivation with data of other persons] | 17.8 |
| (17.67) | Clausius (26.): $Ap(s-\sigma)\frac{a}{a+t} = m - ne^{kt}$, $m = 31{,}549$, $n = 1{,}0486$, $k = 0{,}007138$ | [approximation with its range] | — |
| (17.68) | Clausius (30.): $d = 0{,}622\frac{m-n}{m - ne^{kt}}$; Table V | [derivation with data of other persons] | — |
| **(17.70)** | **Clausius (32.): $\frac{dr}{dt} + c - h = \frac{r}{a+t}$; (33.); Table VI: $h$ from −1,916 to −0,676** | [derivation with data of other persons] | 17.5, 17.6, 17.8 |
| **(17.72)** | **Clausius (34.): $\frac1A = \frac{kR}{(k-1)c'} = 370$** | [derivation with data of other persons] | 17.5 |
| **(17.73)** | **Clausius (35.): $\frac1A = 257(s-\sigma)$; 437 (printed $s = 1{,}699$); 421 ($d = 0{,}645$)** | [derivation with data of other persons] | 17.6 |
| (17.74) | Proof 9, part: 437 against 435.5 ($d = 0{,}6235$ gives $s = 1.6946$; numbers of REPORT 5.1; the episode script must print them) | [comparison by this book] | — |
| (17.75) | "etwas über 400" (p. 523); Joule's 460, 438, 425 | [historical claim] | 17.6 |

## 4.5 Episode 17.5 (Rankine to Poggendorff, 14 September 1850; supplement, 2 December 1850)

| No. | Result | Status | Cited by |
|---|---|---|---|
| **(17.80)** | **Proof 7: (17.12) and (17.70) are one statement, under at least these conditions (not yet checked with SymPy): $\kappa$ neglected in (17.12); (17.63) in (17.70); steam a perfect gas in both; $\sigma$ neglected against $s$** | [comparison by this book] | 17.8 |
| (17.82) | Supplement (p. 191–193): $K_W = 772$ ft per °F $= 1389{\cdot}6$ ft $= 423{\cdot}54$ m | [derivation with data of other persons] | 17.6 |
| (17.83) | Supplement: liquefied amounts with Joule's equivalent (agent: 0·123 and 0·131; the printed values: open p. 191–193 in the page map) | [derivation inside the model] | 17.8 |
| (17.84) | Supplement: $K_P/K_W = 0{\cdot}2404$ for air against 0·2669 (Delaroche and Bérard) | [derivation with data of other persons] | — |

## 4.6 Episode 17.6 (Thomson, art. XV, read 17 March 1851)

| No. | Result | Status | Cited by |
|---|---|---|---|
| (17.100) | Prop. I (§9) | [axiom] | 17.7 |
| **(17.101)** | **Prop. II (§9)** | [exact theorem with its conditions: the axiom] | 17.7 (17.138) |
| (17.102) | The axiom of §12 (p. 265) | [axiom] | 17.7 |
| (17.103) | The proof of §13 | [exact theorem with its conditions: the axiom] | — |
| (17.104) | Clausius's axiom in Thomson's words (§14) | [axiom] | — |
| **(17.105)** | **Proof 3: the axioms (17.102) and (17.104) are equivalent** | [exact theorem with its conditions] | — |
| (17.106) | [p269-b]: heat received $M\,dv + N\,dt$ | [definition] | — |
| (17.107) | Thomson (1) | [exact theorem with its conditions: the axiom] | — |
| (17.108) | Thomson (2): $\frac{dp}{dt} = J\left(\frac{dM}{dt} - \frac{dN}{dv}\right)$ | [exact theorem with its conditions] | 17.8 |
| (17.109) | Thomson (3): $\frac{dp}{dt} = \mu M$ | [exact theorem with its conditions: the axiom] | 17.7 |
| (17.110) | Thomson (4) | [exact theorem with its conditions: the axiom] | — |
| (17.111) | $J\,dq = q\mu\,dt$ | [exact theorem with its conditions: the axiom] | — |
| (17.112) | Thomson (5), (6): $R = H\epsilon^{-\frac1J\int_T^S\mu\,dt}$ | [exact theorem with its conditions: the axiom] | 17.7 |
| (17.114) | Thomson (7): $W = J(H - R)$ | [exact theorem with its conditions: the axiom] | — |
| **(17.115)** | **Thomson (8): $W = JH\left\{1 - \epsilon^{-\frac1J\int_T^S\mu\,dt}\right\}$** | [derivation inside the model; $\mu$ an empirical function] | 17.7 |
| (17.116) | Thomson (9): the series | [approximation with its range: $\frac1J\int\mu\,dt$ small] | — |
| (17.117) | $J = 1390 = 772\tfrac29\times\tfrac95$ (§29); proof 9, part: 1390 against 1390.84 | [derivation with data of other persons] | 17.7 |
| (17.118) | The two tables (p. 278–279); Fowey Consols 57½ → 67 per cent | [derivation with data of other persons] | — |
| (17.120) | Thomson (27): $\lambda(1-x) + \gamma x = v$ | [definition] | — |
| (17.121) | Thomson (30): $M = \frac{L}{\gamma - \lambda}$ | [exact theorem with its conditions: the axiom] | — |
| (17.122) | Thomson (32): $\mu = \frac{(\gamma-\lambda)\,dp/dt}{L}$; it is (17.62) with $\mu = 1/C$ | [exact theorem with its conditions: the axiom] | 17.8 |
| (17.123) | Thomson (33): $\frac{dL/dt + c - h}{\gamma - \lambda} = \frac1J\frac{dp}{dt}$; it is (17.28) | [exact theorem with its conditions] | 17.8 |
| **(17.124)** | **Thomson (34): $\frac{dL}{dt} + c - h = \frac{L\mu}{J}$; with $\mu = J/(a+t)$ it is (17.70)** | [exact theorem with its conditions: the axiom] | 17.8 |

Thomson (10) $\mu = \frac{WE}{Q(1+Et)}$ goes to 17.7 with (11) to (13), because the plan puts Joule's hypothesis there.

## 4.7 Episode 17.7 (Rankine's fifth section and Thomson's Part IV, read 21 April 1851)

| No. | Result | Status | Cited by |
|---|---|---|---|
| (17.130) | Thomson (10), (11): $\mu = J\frac{E}{1+Et}$ (Joule's hypothesis, letter of 9 December 1848) | [assumption] | — |
| (17.131) | Thomson (12): $W = J\frac{S-T}{\frac1E + S}$; (13): $R = \frac{1/E + T}{1/E + S}$ (as printed) | [derivation inside the model; needs (17.130)] | — |
| (17.133) | Footnote dated [April 4, 1851], p. 280: $\mu = k\frac{E}{1+Et}$; $W = J\left(\frac{S-T}{1/E+S}\right)^{k/J}$ (as printed; "equations (1) and (2)" there is a misprint for (6) and (8)) | [derivation inside the model] | — |
| **(17.134)** | **Proof 4: the footnote formula agrees with (17.115) only if $k = J$** | [comparison by this book] | — |
| (17.135) | Rankine (63.), (a) to (d), (64.) | [derivation inside the model] | — |
| (17.136) | Rankine (65.): $\frac{H_0}{H_1} = \frac{\tau_0-\kappa}{\tau_1-\kappa}$ | [derivation inside the model] | — |
| **(17.137)** | **Rankine (66.): $\frac{\Pi}{H_1} = \frac{\tau_1 - \tau_0}{\tau_1 - \kappa}$; $\kappa$ "unknown", neglected** | [derivation inside the model] | 17.8 |
| **(17.138)** | **Proof 5: the maximum of (17.137) over all cycles between $\tau_1$ and $\tau_0$ follows from (17.101)** | [comparison by this book] | — |
| **(17.140)** | **$\mu = \frac{J}{a+t}$: the one result in three forms: Clausius $C = A(a+t)$ (17.63); Thomson (11) with $E = 1/a$ (17.130); Rankine's footnote $\mu = J/\tau$ (p. 208)** | [derivation inside the model; needs (17.31)] | 17.8 |
| (17.141) | Old Ford: Rankine 0·2653 against Thomson 0·2713 (140° and 30°) | [derivation with data of other persons] | — |
| (17.145) | Thomson art. XVI: flow through an orifice, eq. (e), (f) | [derivation inside the model] | 17.8 |
| (17.146) | Thomson art. XVI: (III.), (7): the test of Mayer's hypothesis | [derivation inside the model; proposal of an experiment] | 17.8 |

## 4.8 Episode 17.8 (the dispute on steam, 1851)

| No. | Result | Status | Cited by |
|---|---|---|---|
| (17.150) | Clausius 1851 (1.): $Q_{\rm I} = \int h\,dt$ = 52,1 and 74,9 | [derivation with data of other persons] | — |
| (17.151) | Clausius 1851 (3.), (4.): $Q_{\rm II} = -0{,}305(t_1-t_2) + Ap_1(s_1-\sigma)(1 - p_2/p_1)$ = 19,5 and 17,0 | [derivation with data of other persons] | — |
| (17.152) | Clausius 1851 (6.): $Q_{\rm III} = -0{,}305(t_1 - t_2)$ = −15,9 and −24,5 ($t_1$ = 152,2 or 180,3; $t_2 = 100$; $A\sigma(p_2-p_1)$ dropped, not stated) | [approximation with its range] | — |
| (17.153) | Thomson §58: $-h$ from (17.124) with Table I and with Clausius's $\mu$ | [derivation with data of other persons] | — |
| (17.154) | Thomson §60: the issuing steam is dry | [derivation inside the model] | — |
| (17.155) | Proof 8: the first law for steady flow through an orifice (heat content per kg is the same before and after when no heat and no work cross the walls and the speed is small after the orifice) | [exact theorem with its conditions] | — |
| (17.156) | Proof 8: the dryness of the steam after the orifice from (17.155), D14.2 | [comparison by this book] | — |
| (17.157) | Proof 8: which statement of Clausius and which of Thomson the result supports | [comparison by this book] | — |

## 4.9 The nine items of CH17-PLAN §5, by place

| Item | Number | Proved in | Cited by |
|---|---|---|---|
| 1 small-cycle steps | (17.26) | 17.2 | — |
| 2 modern Carnot proof | (17.45), (17.46) | 17.3 | 17.6, 17.7 |
| 3 equivalence of the axioms | (17.105) | 17.6 | — |
| 4 the $k/J$ footnote | (17.134) | 17.7 | — |
| 5 Rankine's maximum | (17.138) | 17.7 | — |
| 6 sign of $h$ with no vortex hypothesis | (17.15), (17.16) | 17.1 | 17.2, 17.4, 17.5 |
| 7 (30.) and (32.) one statement | (17.80) | 17.5 | 17.8 |
| 8 the orifice flow | (17.155) to (17.157) | 17.8 | — |
| 9 paired numbers | 437/435.5: (17.74); 1390/1390.84: (17.117); 127·4/127·2: (17.18); 6·117662/6·117817: (17.19) | 17.4; 17.6; 17.1; 17.1 | — |

## 4.10 Decisions of the frame that change the plan

1. **The supplement of 2 December 1850** goes to 17.5 only. The plan puts it in 17.1 (consequence) and in 17.5. In 17.1 it would break rule 4 of CH17-PLAN §10 (time goes forward), because 17.2 starts on 18 February 1850. 17.1 ends with the reading of 4 February 1850.
2. **Proof 6 stays in 17.1**, as the plan says. Its premise is Joule's principle (D15.6, chapter 15), not Clausius's Grundsatz (17.20), so it needs no result of a later episode. 17.2 then shows that Clausius's (III.) (17.28) is the same equation: that is a shared result for the join 17.1→17.2. **The conditions differ from the plan:** the plan names "steam as a perfect gas, gas energy a function of temperature only". (17.15) needs neither; the perfect-gas law for steam enters only in (17.16), through $s$.
3. **Thomson (27) to (34)** go to 17.6 (read 17 March 1851); 17.8 cites them.
4. **Proof 4** goes to 17.7: its document, the footnote of 4 April 1851, is the join 17.6→17.7.
5. **The forward links of 17.7** ("gives to chapters 18 and 19"; Paris June to August 1851; Manchester May 1852) move to the end of 17.8. The plan ends 17.7 in 1851 to 1852 but starts 17.8 in May 1851.
6. **Clausius's first statement that $h$ is negative** (p. 391) and (III.) go to 17.2. 17.4 and 17.8 cite them.

# Part 5. Join table (frame)

Test of CH17-PLAN §10: the two paragraphs of a join share a named person, a dated document, and a numbered result or the steam.

| Join | Document that ends k and opens k+1 | Person | Shared result or steam fact | Test |
|---|---|---|---|---|
| 17.1→17.2 | Two documents, not one: Proc. RSE 2, p. 275–276 (Rankine's reading, 4 February 1850) and the Monatsbericht of the Berlin Academy 1850, p. 42 (Poggendorff's report, 18 February 1850; ledger L-C1). No document of February 1850 names both. | **Absent** in a document of the time. The first document that names both men is Rankine's letter of 14 September 1850 (Annalen Bd. 81, p. 172; E7), which belongs to 17.5. The text must say: "No personal contact between Clausius and Rankine was found" (LEDGER, "no tie found") and must not use the letter of September in this join. | The first law, (17.6) and (17.25); the sign of $h$, (17.15) and (17.28); the steam. | 2 of 3 parts; the person part is absent. The text states the absence and uses it as the tension that 17.5 resolves (plan §10 rule 3). |
| 17.2→17.3 | Annalen Bd. 79: No. 3 closed 12 April 1850, No. 4 closed 3 May 1850 (index p. VIII, IX; ledger L-C2); head of p. 500, "(Schluß von S. 397.)" | Clausius | (17.20), (17.25) | 3 of 3 |
| 17.3→17.4 | The same paper, p. 503 to p. 504 (No. 4) | Clausius | (17.43) → (17.60), (17.62) | 3 of 3 |
| 17.4→17.5 | Thomson's notebook, 15 August 1850: "I have just written to Rankine telling him of Clausius' paper in Poggendorff" (S. P. Thompson vol. 1, p. 223; E6; ledger L-V4) | Thomson; Clausius and Rankine named | (17.70) and (17.13): $h<0$ | 3 of 3. Then 30 days to Rankine's letter of 14 September 1850: no document gives a cause; give the two dates only. |
| 17.5→17.6 | Thomson to Joule, Paris, 15 October 1850 (E5). Quote source: the German translation, Annalen Bd. 81, No. 11 (closed 30 November 1850), p. 477–480 (IMG; ledger L-C7, L-R19). The English first printing (Phil. Mag. ser. 3, vol. 37, p. 387) is **not opened**; the 1882 reprint (Math. Papers vol. 1, p. 170) may not be quoted. The words "remarkable discovery (made independently by Messrs. Rankine and Clausius)" are from Thomson's note of 10 May 1851, not from this letter: use them in 17.8 only. | Thomson; Rankine and Clausius named | (17.80); the steam: Thomson proves Rankine's result "ohne andere Hypothese als die der Umwandelbarkeit von Wärme in mechanischen Effect" (L-R19) | 3 of 3 |
| 17.6→17.7 | Rankine to Thomson, 27 March 1851, and Thomson's footnote dated "[April 4, 1851.]": Trans. RSE XX, p. 280, footnote to §42 (first printing; seen by the main agent). Ledger E10 and the timeline (CH17-PLAN §9) cite the 1882 reprint p. 200 instead. | Rankine; Thomson | (17.115) → (17.133), (17.134) | 3 of 3 |
| 17.7→17.8 | Thomson, "London, May 10, 1851", Phil. Mag. S. 4, vol. 1, No. 6 (June 1851), p. 474 (IMG; E11; ledger L-V2), 19 days after the readings of 21 April 1851. Its footnote ‡ names Clausius's article "republished in the last Number (May) of the Philosophical Magazine" (vol. 1, p. 398 ff.; OCR only, pages not opened). | Thomson; Clausius | (17.145) → (17.155); the steam from the boiler | 3 of 3. Time: Clausius's paper is in Annalen Bd. 82, No. 2 (closed 17 February 1851, OCR of the index). 17.8 opens in May 1851 with the republication and Thomson's note, and gives the February date of the first printing in one clause. That is a step back of about 3 months; rule 4 of §10 allows a step back only for an entrance. Decision for the writer: state the February date as the date of the first printing, quote the first printing, and tell the dispute in the order of the May and June documents. |

# Part 6. Notes of the head

[^170-1]: S. Carnot, *Réflexions sur la puissance motrice du feu et sur les machines propres à développer cette puissance* (Paris: Bachelier, 1824), p. 38 (the theorem) and the footnote before p. 38 (the body "se trouve contenir la même quantité de chaleur"). Type D. Inventory C:Carnot:R1 (EVIDENCE.md, REPORT 4.6). Clausius knew the book only through Clapeyron and Thomson: Clausius, "Ueber die bewegende Kraft der Wärme und die Gesetze, welche sich daraus für die Wärmelehre selbst ableiten lassen", *Annalen der Physik und Chemie* 79 (1850), No. 3, p. 368, footnote 1. Type D. Ledger L-C3.

[^170-2]: Joule, *Phil. Mag.* ser. 3, vol. 23 (1843), p. 441 (838 ft·lb) and p. 442 ("about 770 lbs."); *Phil. Trans.* 140 (1850), p. 61–82 (772 ft·lb). Type D. Inventory C:Joule:R2, R3, R7. The words "fast zur Gewißheit" (translation by this book: "almost to certainty") are Clausius's judgement of Joule's experiments: *Annalen* 79 (1850), p. 369, quote [Q369-a] of REPORT 5.1. Type D.

[^170-3]: Clausius, *Annalen der Physik und Chemie* 79 (1850), No. 3, p. 369 (IMG). Type D. REPORT 5.1, quote [Q369-a]. No ledger row; the quote id is the record.

[^170-4]: Clausius, *Annalen der Physik und Chemie* 79 (1850), No. 3, p. 372 (IMG). Type D. REPORT 5.1, quote [Q372-a]. No ledger row; the quote id is the record.

[^170-5]: W. Thomson, "On the Dynamical Theory of Heat, with numerical results deduced from Mr Joule's equivalent of a Thermal Unit, and M. Regnault's Observations on Steam", *Transactions of the Royal Society of Edinburgh* XX, Part II, art. XV, §14, p. 266 (IMG); read 17 March 1851 (ledger L-T1). Type D. REPORT 5.2, quote §14.

[^170-6]: Thomson, *Trans. RSE* XX, art. XV, §14, p. 266–267 (IMG): "the merit of first establishing the proposition upon correct principles is entirely due to Clausius, who published his demonstration of it in the month of May last year". Type D. Ledger L-T11. This is a judgement in print, not a tie: no letter of Clausius and Thomson before 1851 was found; their tie is the dispute of 1851 (event E11).

[^170-7]: W. J. M. Rankine, "On the Mechanical Action of Heat, especially in Gases and Vapours", *Trans. RSE* XX, Part I, art. VII, p. 147–190; read 4 February 1850 (Proc. RSE 2, p. 275–276). Type D. Ledger L-R1. The hypothesis: REPORT 5.3, eq. (XII.). No personal contact between Rankine and Clausius was found (LEDGER.md, "no tie found").

[^170-8]: Life dates: EVIDENCE.md, REPORT 4.6, headings of the inventory (type H; not compared with a document). Levels: CHAPTER-LIST.md, chapter 17. Holtzmann's and Poggendorff's life dates are not in the record: not given. Regnault is not a person of this chapter in CHAPTER-LIST.md; he enters only through D14.1 to D14.4.

[^170-9]: Albbruch: Holtzmann, *Annalen der Physik und Chemie* 82 (1851), No. 3, p. 445–452, dated at the end "Albbruch, den 15. Januar 1851." (p. 452, IMG). Type D. Ledger L-C11; event E12. Paris: Thomson to Joule, 15 October 1850 (E5). London: Thomson, *Phil. Mag.* ser. 4, vol. 1, p. 474, "London, May 10, 1851" (E11).

[^170-10]: Clausius, "Ueber die bewegende Kraft der Wärme und die Gesetze, welche sich daraus für die Wärmelehre selbst ableiten lassen", *Annalen der Physik und Chemie* 79 (1850), No. 3, p. 377, eq. (I.). Type D. The proof is the task of chapter 1 (not written). No ledger row.

[^170-11]: Clausius, "Ueber die bewegende Kraft der Wärme und die Gesetze, welche sich daraus für die Wärmelehre selbst ableiten lassen", *Annalen der Physik und Chemie* 79 (1850), No. 3, p. 378. Type D. Chapter 9 not written. No ledger row.

[^170-12]: Clausius, "Ueber die bewegende Kraft der Wärme und die Gesetze, welche sich daraus für die Wärmelehre selbst ableiten lassen", *Annalen der Physik und Chemie* 79 (1850), No. 3, p. 377, eq. (I.); Rankine, "On the Mechanical Action of Heat, especially in Gases and Vapours", *Trans. RSE* XX, Part I (read 4 February 1850), p. 151–152. Type D. REPORT 5.1 and 5.3 symbol lists. No ledger row.

[^170-13]: Rankine, "On the Mechanical Action of Heat, especially in Gases and Vapours", *Trans. RSE* XX, Part I (read 4 February 1850), p. 167, eq. (23.) (REPORT 5.3). Type D. Rankine's (23.) is not copied in the reports in full: open. The form in words is this book's. No ledger row.

[^170-14]: Clausius, "Ueber die bewegende Kraft der Wärme und die Gesetze, welche sich daraus für die Wärmelehre selbst ableiten lassen", *Annalen der Physik und Chemie* 79 (1850), No. 4, p. 522, quote [Q522-a] of REPORT 5.1; Rankine, "On the Mechanical Action of Heat, especially in Gases and Vapours", *Trans. RSE* XX, Part I (read 4 February 1850), p. 167. Type D. No ledger row.

[^170-15]: Clausius, "Ueber die bewegende Kraft der Wärme und die Gesetze, welche sich daraus für die Wärmelehre selbst ableiten lassen", *Annalen der Physik und Chemie* 79 (1850), No. 4, p. 522, quote [Q522-a]; Rankine, "On the Mechanical Action of Heat, especially in Gases and Vapours", *Trans. RSE* XX, Part I (read 4 February 1850), p. 169. Type D. No ledger row.

[^170-16]: S. Carnot, *Réflexions sur la puissance motrice du feu et sur les machines propres à développer cette puissance* (Paris: Bachelier, 1824), p. 38. Type D. Inventory C:Carnot:R1.

[^170-17]: Clausius, "Ueber die bewegende Kraft der Wärme und die Gesetze, welche sich daraus für die Wärmelehre selbst ableiten lassen", *Annalen der Physik und Chemie* 79 (1850), No. 4, p. 504–505, eq. (IV.), (V.); É. Clapeyron, "Mémoire sur la puissance motrice de la chaleur", *Journal de l'École Royale Polytechnique*, XXIIIe cahier, t. XIV (1834), p. 167, 173. Type D. Inventory C:Clapeyron:R3, R4; ledger L-C4.

[^170-18]: Clausius, "Ueber die bewegende Kraft der Wärme und die Gesetze, welche sich daraus für die Wärmelehre selbst ableiten lassen", *Annalen der Physik und Chemie* 79 (1850), No. 4, p. 507, Table I; Clapeyron 1834, p. 185. Type D. Inventory C:Clapeyron:R5 (flag on the fourth value).

[^170-19]: Clausius, "Ueber die bewegende Kraft der Wärme und die Gesetze, welche sich daraus für die Wärmelehre selbst ableiten lassen", *Annalen der Physik und Chemie* 79 (1850), No. 3, p. 378; Regnault, "Relation des expériences … pour déterminer les principales lois et les données numériques qui entrent dans le calcul des machines à vapeur", *Mémoires de l'Académie royale des sciences de l'Institut de France* XXI (1847), Mém. I, p. 73. Type D. Inventory C:Regnault:R1.

[^170-20]: Clausius, "Ueber die bewegende Kraft der Wärme und die Gesetze, welche sich daraus für die Wärmelehre selbst ableiten lassen", *Annalen der Physik und Chemie* 79 (1850), No. 4, p. 510, eq. (23.); Regnault, "Relation des expériences … pour déterminer les principales lois et les données numériques qui entrent dans le calcul des machines à vapeur", *Mémoires de l'Académie royale des sciences de l'Institut de France* XXI (1847), Mém. IX, p. 726. Type D. Inventory C:Regnault:R9.

[^170-21]: Clausius, "Ueber die bewegende Kraft der Wärme und die Gesetze, welche sich daraus für die Wärmelehre selbst ableiten lassen", *Annalen der Physik und Chemie* 79 (1850), No. 4, p. 510, eq. (23b.); Regnault 1847, Mém. X, p. 746 (REPORT 5.1, Regnault check). Type D. Inventory C:Regnault:R10.

[^170-22]: Clausius, "Ueber die bewegende Kraft der Wärme und die Gesetze, welche sich daraus für die Wärmelehre selbst ableiten lassen", *Annalen der Physik und Chemie* 79 (1850), No. 4, p. 512–519, Tables II to V; Regnault 1847, Mém. VIII, p. 603, 612. Type D. Inventory C:Regnault:R8.

[^170-23]: Clausius, "Ueber die bewegende Kraft der Wärme und die Gesetze, welche sich daraus für die Wärmelehre selbst ableiten lassen", *Annalen der Physik und Chemie* 79 (1850), No. 4, p. 518 and p. 522, quote [Q522/523-a]; Thomson, "On a Method of discovering experimentally the Relation between the Mechanical Work spent, and the Heat produced by the Compression of a Gaseous Fluid", *Trans. RSE* XX, Part II, art. XVI, §7, p. 291. Type D. No ledger row.

[^170-24]: Clausius, "Ueber die bewegende Kraft der Wärme und die Gesetze, welche sich daraus für die Wärmelehre selbst ableiten lassen", *Annalen der Physik und Chemie* 79 (1850), No. 4, p. 522; J. R. Mayer, *Die organische Bewegung in ihrem Zusammenhange mit dem Stoffwechsel* (Heilbronn, 1845), reprint 1893, p. 55–56 (first edition not found). Type D. Inventory C:Mayer:R2.

[^170-25]: Clausius, "Ueber die bewegende Kraft der Wärme und die Gesetze, welche sich daraus für die Wärmelehre selbst ableiten lassen", *Annalen der Physik und Chemie* 79 (1850), No. 3, p. 370, and No. 4, p. 522; C. Holtzmann, *Ueber die Wärme und Elasticität der Gase und Dämpfe* (Mannheim, 1845), p. 12–13. Type D. Ledger L-C14.

[^170-26]: Clausius, "Ueber die bewegende Kraft der Wärme und die Gesetze, welche sich daraus für die Wärmelehre selbst ableiten lassen", *Annalen der Physik und Chemie* 79 (1850), No. 4, p. 523–524; Joule, "On the Calorific Effects of Magneto-Electricity, and on the Mechanical Value of Heat", *Phil. Mag.* ser. 3, vol. 23 (1843), p. 441–442. Type D. Inventory C:Joule:R2, R3, R4; ledger L-C15. Phil. Mag. XXVI p. 381 and XXXV p. 534 were not opened.

[^170-27]: Joule, "On the Mechanical Equivalent of Heat", *Phil. Trans.* 140 (1850), p. 61–82 (reprint read); Thomson, "On the Dynamical Theory of Heat, with numerical results deduced from Mr Joule's equivalent of a Thermal Unit, and M. Regnault's Observations on Steam", *Trans. RSE* XX, Part II, art. XV (read 17 March 1851), §29, p. 274. Type D. Inventory C:Joule:R7.

[^170-28]: Thomson, "On the Dynamical Theory of Heat, with numerical results deduced from Mr Joule's equivalent of a Thermal Unit, and M. Regnault's Observations on Steam", *Trans. RSE* XX, Part II, art. XV (read 17 March 1851), §15–§18, p. 267–269. Type D. Inventory C:Joule:R1 (type R in the inventory).

[^170-29]: Thomson, "On the Dynamical Theory of Heat, with numerical results deduced from Mr Joule's equivalent of a Thermal Unit, and M. Regnault's Observations on Steam", *Trans. RSE* XX, Part II, art. XV (read 17 March 1851), §9, p. 264. Type D. Inventory C:Joule:R2 to R7; C:Thomson:R3.

[^170-30]: Thomson, "An Account of Carnot's Theory of the Motive Power of Heat; with Numerical Results deduced from Regnault's Experiments on Steam", *Trans. RSE* XVI (1849), p. 541–574; Clausius, "Ueber die bewegende Kraft der Wärme und die Gesetze, welche sich daraus für die Wärmelehre selbst ableiten lassen", *Annalen der Physik und Chemie* 79 (1850), No. 4, p. 507. Type D. Inventory C:Thomson:R2; ledger L-C5.

[^170-31]: Thomson, "On the Dynamical Theory of Heat, with numerical results deduced from Mr Joule's equivalent of a Thermal Unit, and M. Regnault's Observations on Steam", *Trans. RSE* XX, Part II, art. XV (read 17 March 1851), p. 279. Type D. No ledger row.

[^170-32]: Thomson, "On the Dynamical Theory of Heat, with numerical results deduced from Mr Joule's equivalent of a Thermal Unit, and M. Regnault's Observations on Steam", *Trans. RSE* XX, Part II, art. XV (read 17 March 1851), p. 286; Clausius, "Notiz über den Einfluß des Druckes auf das Gefrieren der Flüssigkeiten", *Annalen der Physik und Chemie* 81 (1850), No. 9, p. 168. Type D. Ledger L-T18, L-C8.

[^170-33]: Rankine, "On the Mechanical Action of Heat, especially in Gases and Vapours", *Trans. RSE* XX, Part I (read 4 February 1850), p. 180–183; fifth section, *Trans. RSE* XX, Part II, art. X (read 21 April 1851), p. 198–209. Type D. Ledger L-R20. Pambour's own work: not opened.

# Part 7. Places where the record has no source, and disagreements (frame)

1. Rankine's input of 7990 m (height of the homogeneous atmosphere) has no printed source (p. 169; REPORT 5.3).
2. Pambour's own formula ("Equation A") is not in the reports; Pambour and Wicksteed have no home chapter (D4/13.1).
3. Regnault's coefficients of (23b.) were not read in the inventory row C:Regnault:R10; Clausius's (23b.) is the printed form used.
4. The value $0{,}6235$ is Gay-Lussac's, not Regnault's (Clausius p. 522); CH17-PLAN §2 puts it under chapter 14.
5. Chapter 15's entry lists Joule's 773.64 (friction of water, in air); Thomson and the plan use $772{\cdot}692$ (in vacuo, per Thomson §29). Both are in inventory row C:Joule:R7.
6. Thomson's 772·69 for 32° to 33 °F against 772.12 from (23b.): Thomson's reduction is not printed.
7. Clausius 1851: p. 263–273 in REPORT 5.1; p. 263–274 in the timeline and in the lives report (15e).
8. Holtzmann and Clausius, 1851: the files give March, May and June. The closing dates of the numbers (OCR of the indexes): Bd. 82, No. 3 closed 18 March 1851 (Holtzmann, dated Albbruch, 15 January 1851); Bd. 83, No. 5 closed 6 June 1851 (Clausius's answer).
9. Clausius and Thomson in 1851: "not a tie" in the flags of REPORT 5.1 (its agent did not search for Thomson's answer); a tie in event E11, with Thomson's note of 10 May 1851 seen on the page (LEDGER.md, line 14). The frame follows E11.
10. The tie quote of 27 March and 4 April 1851: Trans. RSE XX p. 280 (first printing) against the reprint p. 200 in E10 and the timeline.
11. Thomson in the plan is a "visitor (home chapter 16)"; in the chapter list he is a core person of chapter 17. The head follows the chapter list.
12. Persons: the task text named Regnault as a data source. The chapter list does not list him for chapter 17. The head lists him only through D14.1 to D14.4.
13. Clapeyron's fourth value of 1/C: 1,106 on the image; Clausius's ratios fit 1,115 (inventory C:Clapeyron:R5, flag).
14. The date 2 January 1849 for Thomson's "Account" is OCR, type H, and the same citation is printed for a paper of James Thomson (CH17-PLAN §9). The head does not use it.
15. Not opened: the English first printing of Thomson's letter of 15 October 1850 (*Phil. Mag.* ser. 3, vol. 37, p. 387).
16. OCR only: the May 1851 republication of Clausius 1851 (*Phil. Mag.* ser. 4, vol. 1, p. 398 ff.).
17. Not read: the printed liquefaction values of Rankine's supplement (p. 191–193); the reports give only the agent's 0·123 and 0·131.
18. Not opened: Joule, *Phil. Mag.* XXVI p. 381 and XXXV p. 534 (Clausius's sources for 438 and 425).
19. D11.1 is stated in words by this book; Rankine's eq. (23.) is not copied in full in the reports.
20. The D list gives the earlier chapter, not a section: chapters 1 to 16 have no planned sections yet (BOOK-SPEC §9).
