## Chapter 30. Ions

For dilute sugar solutions, counting dissolved molecules lets us predict two measurements. One is the pressure across a membrane that holds back the sugar. The other is the drop in the freezing point. Chapter 29 found a puzzle when the solute changed. Many salts give about twice the predicted effect. Some give even more. Van 't Hoff wrote the excess as a factor $i$, computed it from measurements made by others, and printed that a letter from Svante Arrhenius had pointed to a possible reason.[^300-1]

> **Question.** Why can a mole of salt in water produce more osmotic pressure than a mole of sugar at the same volume and temperature?

The reason proposed was that a part of the salt is not whole. In water it is split into ions, parts that carry opposite electric charges and that move independently of one another. A thermometer then counts each part as a particle, and the electric current is carried by the parts alone. If this is right, and if the parts move as they would at extreme dilution and do not otherwise act on one another, then two instruments that have nothing in common, the thermometer and the resistance bridge, must give one number for one solution at one temperature. Arrhenius put the two columns side by side for 86 substances in a paper issued in December 1887.[^300-2] In the same double number of the same journal Max Planck, in Kiel, had inferred a splitting of dissolved molecules from the laws of heat, an assumption on dilute solutions, and freezing points that Raoult had measured. The paper uses no electrical measurement and does not say what the parts are.[^300-3]

The chapter follows the proposal from a thesis of 1884 to the measurements that could contradict it: the change of the split with dilution, the speed at which a salt spreads through water, and the voltage between two solutions of one salt. It then takes up the second question that Chapter 29 left open. An equilibrium fixes the quotient of two rates and neither of them. What fixes a rate? The chapter ends with an exchange of 1892 on what Planck's proof had shown.

### Starting quantities

Chapter 27 gives the chemical potential, the condition of equilibrium for a reaction, and the electrical work of a reversible cell. Chapter 28 gives the weights of states at a fixed temperature. Chapter 29 gives the equilibrium constant and its change with temperature (§29.3), the freedom that equilibrium leaves to the single rate (§29.4), the osmotic pressure and its modern derivation (§29.6), the lowering of the freezing point (§29.7), and the factor $i$ with the model (29.438). Each section defines the electrical terms where it first uses them.

| Symbol | Quantity | Meaning or units |
|---|---|---|
| $T$, $T_0$, $t$ | Absolute temperature; melting point of the pure solvent; time | K; K; s. A Celsius temperature is $\theta_C$. Planck prints $\vartheta$ for $T$. |
| $c$, $c_j$, $c^\circ$ | Concentration of formula units; of species $j$; standard concentration | mol/m³ or mol/L as stated; $c^\circ=1$ mol/L. |
| $m$ | Molality of formula units | mol per kg of water. Ostwald's and van 't Hoff's $m$ for the split fraction, which §30.5 also shows, is $\alpha$. |
| $\nu_+$, $\nu_-$, $g$ | Cations and anions in one formula unit; $g=\nu_++\nu_-$ | Dimensionless. Arrhenius prints $k$ for $g$. |
| $z_+$, $z_-$ | Magnitudes of the charge numbers | Both positive; $\nu_+z_+=\nu_-z_-$. |
| $\alpha$ | Fraction of formula units that is split | Between 0 and 1. In 1887 it is called an activity coefficient. That is not the modern activity coefficient. |
| $i$ | Van 't Hoff's factor | Number of dissolved particles for each formula unit, in the ideal dilute model. |
| $\kappa$, $\Lambda$, $\Lambda_0$ | Conductivity; conductivity divided by $c$; its limit for extreme dilution | S/m; S m²/mol. Units of the time are stated at use. |
| $u_+$, $u_-$ | Mobilities of cation and anion: speed divided by field strength | m²/(V s). Nernst prints $u$ and $v$, and his units of 1888 and 1889 differ. |
| $t_+$, $t_-$ | Transport numbers: shares of the current | $t_++t_-=1$. |
| $D_+$, $D_-$, $D$ | Diffusion coefficients of the ions and of the salt | m²/s. Nernst's $k$ is in cm² per day. |
| $J_j$ | Flux of species $j$ | mol/(m² s). |
| $\varphi$ | Electric potential | V. Nernst prints $P$ in 1888; his sign is stated at use. In §30.4, $\varphi_j$ is one of Planck's functions of $T$ and $p$. |
| $\mathcal E$, $\mathsf F$ | Voltage of a cell (electromotive force); Faraday constant | V; C/mol. |
| $P$, $P'$ | Nernst's constants of 1889 for an electrode reversible to the cation or to the anion; $P$ is his solution tension | A pressure in his model (§30.7). In §30.6, $P$ is his electric potential of 1888. |
| $\mu_j$, $a_j$ | Chemical potential; activity | J/mol; dimensionless. |
| $\Phi$ | Planck's function $S-(U+pV)/T$ | J/K; equal to $-G/T$. |
| $K$ | Equilibrium constant of the split | Dimensionless, with $c^\circ$. In §30.6, the force that moves one mole at 1 cm/s. |
| $K_f$, $L$, $M_w$ | Freezing constant; heat of fusion; molar mass of the solvent | K kg/mol; J/mol; kg/mol. |
| $\Pi$ | Osmotic pressure | Pa. |
| $k$ | Rate constant | §30.8; units set by the order. In §30.5, Planck's constant of a solution; in §30.6, Nernst's diffusion coefficient. |
| $A$ | Constant of the rate formula of 1889 | K. It is not the factor before the exponential, which many later texts write $A$. |
| $q$ | Heat taken up when active sugar forms | Calories for each gram molecule, as printed. |
| $E_a$ | $RT^2\,d\ln k/dT$ | J/mol. A later name, activation energy, belongs to it. |
| $R$, $k_{\rm B}$ | Gas constant; Boltzmann's constant | J/(mol K); J/K. Values of the time are stated at use. |

## 30.1 Stockholm and Uppsala, 1883–1884. The part that conducts

### Situation

<figure id="fig30-1" class="fig gallery">
<a href="img/arrhenius-dahllof-1895.jpg"><img src="img/arrhenius-dahllof-1895.jpg" alt="Seated man with a paper on the knee, photograph by the Dahllöf studio, Stockholm, about 1895. The library that holds it names the sitter “Svante Arctenius”. Wikimedia Commons files the picture under Svante Arrhenius, and this book has no other ground for the name." width="1363" height="1900"></a>
<figcaption><strong>Fig. 30.1.</strong> Seated man with a paper on the knee, photograph by the Dahllöf studio, Stockholm, about 1895. The library that holds it names the sitter “Svante Arctenius”. Wikimedia Commons files the picture under Svante Arrhenius, and this book has no other ground for the name. <a href="https://commons.wikimedia.org/wiki/File:No-nb_bldsa_1c076.jpg">Commons, File:No-nb bldsa 1c076.jpg</a></figcaption>
</figure>

The letter that van 't Hoff cited in 1887 (§29.8) came from Svante Arrhenius, who had by then worked on electrolytes for about four years. On 6 June 1883 a memoir in French by Arrhenius on the galvanic conductivity of electrolytes was presented to the Royal Swedish Academy of Sciences. It was printed in 1884 in two parts, one of measurements and one of chemical theory.[^301-1] The question that the memoir takes up is a question about dilution. A solution of salt, acid or base in water conducts electricity. Add water and the conducting power of the whole vessel falls, because less dissolved substance lies between the metal plates. Divide that conducting power by the amount of substance, and the quotient rises for many substances. In the measurements below it rises by 0.6 to 4 percent for each doubling of the volume of calcium chloride and by 46 to 48 percent for aqueous ammonia. Why does the conducting power of one dissolved molecule rise when the solution is diluted?

**The words.** Two metal plates, the *electrodes*, dip into a liquid and are joined to a source of voltage. The one joined to the negative pole is the *cathode*, the other the *anode*. A liquid that conducts and is decomposed at the plates is an *electrolyte*. The parts of the dissolved body that travel through it are its *ions*: the *cations* move to the cathode, the *anions* to the anode. The *resistance* $R$ of the vessel is the voltage divided by the current, and the *conductance* is $1/R$. For a vessel of fixed shape, $1/R$ is proportional to a property of the liquid, the *conductivity* $\kappa$. A vessel whose electrodes have the area $\mathcal A$ and the distance $\ell$, with a uniform field between them, has $R=\ell/(\kappa\mathcal A)$. The *molar conductivity* $\Lambda=\kappa/c$ is the conductivity divided by the concentration $c$ of dissolved formula units.

**What was known about the parts.** A steady current changes the amount of salt near each electrode. W. Hittorf measured these changes. Hittorf's paper of 1853 on the electrolysis of silver nitrate gives, for nine solutions, the share of the deposited silver that the current had carried toward the cathode through the liquid. The share falls from 53.2 percent in the most concentrated solution to about 47.4 percent in the dilute ones; the mean of the five most dilute is 47.44 percent.[^301-2] F. Kohlrausch had measured the conductivities of solutions, and the memoir takes comparison figures from Kohlrausch's work.[^301-3]

**The man and the place.** Arrhenius, born in 1859, studied at Uppsala. In James Walker's account of 1928 it seems to have been the student's first intention to take chemistry under Cleve as the main subject, before turning to physics. In the same account the professor of physics there, Thalén, did not encourage independent work in the laboratory, and in September 1881 Arrhenius moved to Stockholm. Wilhelm Ostwald, writing decades later, put the move down to a clash with Thalén.[^301-4] In Stockholm Professor Edlund gave the student access to the Academy's physical institute and procured instruments and materials. The experiments began in the winter of 1882–83.[^301-5] Walker also reports, from Arrhenius's own account, where the subject came from: Cleve had stressed in lectures that the molecular weight of a body such as sugar, which cannot be evaporated without decomposing, could not be determined. This is a recollection passed on by a historian, and no document of 1882 was found for it.[^301-6]


<figure id="fig30-2" class="fig gallery">
<a href="img/cleve-wilhelmson-1905.jpg"><img src="img/cleve-wilhelmson-1905.jpg" alt="P. T. Cleve, painting by Carl Wilhelmson, 1905." width="1503" height="1332"></a>
<figcaption><strong>Fig. 30.2.</strong> P. T. Cleve, painting by Carl Wilhelmson, 1905. <a href="https://commons.wikimedia.org/wiki/File:Per_Teodor_Cleve.jpg">Commons, File:Per Teodor Cleve.jpg</a></figcaption>
</figure>
### Work

#### 1. What a model of moving ions gives

The arithmetic that the memoir's argument uses is set out first, in modern form. The model has ions that move through the water, and three premises. First, each ion of one kind drifts with a mean speed proportional to the electric field $E$; the factor is the *mobility* $u$, so that the speed is $uE$. Second, the ions move independently: the mobility of one kind does not depend on the other ions present. Third, the water does not flow, the current is steady, and concentration gradients are absent in the part of the vessel considered.

Let the cations have the concentration $c_+$, the mobility $u_+$ and the charge $+z_+e$, where $e$ is the elementary charge, and let $u_-$, $c_-$ and $-z_-e$ belong to the anions. Through a cross section of area $\mathcal A$ there pass, in one second, the cations that lay within the distance $u_+E$ on one side of it, $u_+Ec_+\mathcal A$ moles. Each mole carries the charge $z_+\mathsf F$, where $\mathsf F$ is the Faraday constant, the charge of one mole of elementary charges. The anions cross in the opposite direction and carry negative charge, so their current points the same way as that of the cations. The current divided by $\mathcal A E$ is

$$\kappa=\mathsf F\,(z_+u_+c_++z_-u_-c_-). \tag{30.1}$$

The share of the current that one kind carries is its *transport number*:

$$t_\pm=\frac{z_\pm u_\pm c_\pm}{z_+u_+c_++z_-u_-c_-},\qquad t_++t_-=1. \tag{30.2}$$

Now suppose that of each formula unit dissolved, the fraction $\alpha$ is split into $\nu_+$ cations and $\nu_-$ anions, and that the rest carries no current. This is a further premise. Then $c_+=\alpha\nu_+c$ and $c_-=\alpha\nu_-c$, and (30.1) divided by $c$ gives

$$\Lambda=\alpha\,\mathsf F\,(\nu_+z_+u_++\nu_-z_-u_-). \tag{30.3}$$

Electrical neutrality, $\nu_+z_+=\nu_-z_-$, reduces the transport numbers of one salt to $t_+=u_+/(u_++u_-)$. They do not contain $\alpha$. The molar conductivity contains the product of $\alpha$ and a sum of mobilities, and a measurement of $\Lambda$ alone cannot separate the two.

#### 2. What Hittorf's experiment measures

<figure id="fig30-3" class="fig drawn">
<a href="fig/transport-cell.svg"><img src="fig/transport-cell.svg" alt="A vessel in three parts with silver electrodes. Silver ions cross each boundary toward the cathode and nitrate ions toward the anode. The salt falls at the cathode, is unchanged in the middle and rises at the anode." width="600" height="675"></a>
<figcaption><strong>Fig. 30.3.</strong> Modern reconstruction. Transport of ions in silver nitrate between silver electrodes, for one mole of charge. The shares 0.474 for silver and 0.526 for nitrate are this book’s mean of five values that Hittorf measured in 1853 on dilute solutions, subtracted from 1 for nitrate. No uncertainty is printed. </figcaption>
</figure>

Equation (30.2) can be tested against the raw figures of 1853. Take a salt of one univalent cation and one univalent anion, silver nitrate, and pass the charge $Q$ between a cathode on which silver is deposited and an anode of silver. The pages of Hittorf cited here show the cathode part; the silver anode and the balance of the anode part are added by this book. Divide the vessel into a part around the cathode, a middle part whose content does not change, and a part around the anode. The premises are that no water moves between the parts, or that a correction for it is made, and that diffusion and convection do not mix them during the run.

At the cathode $Q/\mathsf F$ moles of silver leave the solution as metal. Into the cathode part migrate $t_+Q/\mathsf F$ moles of silver ions from the middle. The silver in that part therefore falls by $(1-t_+)Q/\mathsf F=t_-Q/\mathsf F$. Nitrate migrates out of it by the same amount, so the part loses $t_-Q/\mathsf F$ moles of the salt. Around the anode silver dissolves from the electrode and the same argument gives a gain of $t_-Q/\mathsf F$ moles of salt. Hittorf's quantity is

$$t_+=1-\frac{\text{loss of silver around the cathode}}{\text{silver deposited}}. \tag{30.4}$$

The equation that turns the weighings into the number is (30.4); the data are these, in grams of silver:

| Solution (parts of water to 1 of salt) | Deposited | Lost around cathode | Carried | Share |
|---|---:|---:|---:|---:|
| VII (49.44) | 0.2470 | 0.1300 | 0.1170 | 47.4 % |
| VIII (104.6) | 0.1888 | 0.0992 | 0.0896 | 47.4 % |
| IX (247.3) | 0.0863 | 0.0452 | 0.0411 | 47.6 % |

The losses were weighed as silver chloride: for VIII, 0.4515 g before and 0.3197 g after electrolysis, a difference that corresponds to 0.0992 g of silver. The shares recompute to 47.37, 47.46 and 47.62 percent; the print gives 47.4, 47.4 and 47.6, the page does not decide whether the printed 47.4 for VIII is the quotient cut off after one decimal place or a slip. The inference is that the silver ion carries 47.4 percent of the current in these solutions and the nitrate ion 52.6 percent. For the influence of the water Hittorf estimated, for solution I, a correction of 0.0005 g on 0.6698 g of silver carried, and wrote that it lies within the errors of observation; the two pages print no figure for those errors. The five dilute values lie between 47.3 and 47.6, and Hittorf wrote that beyond solution V further dilution does not change the number.[^301-7]

The measurement gives a ratio of speeds. It gives neither speed, and it does not count the ions.

#### 3. A method for very dilute solutions

<figure id="fig30-4" class="fig gallery">
<a href="img/arrhenius-1884-memoir-title.jpg"><img src="img/arrhenius-1884-memoir-title.jpg" alt="Title of the first part of Arrhenius’s memoir, presented on 6 June 1883 and printed in Stockholm in 1884." width="1170" height="1900"></a>
<figcaption><strong>Fig. 30.4.</strong> Title of the first part of Arrhenius’s memoir, presented on 6 June 1883 and printed in Stockholm in 1884. <a href="https://archive.org/details/recherchessurla00arrhgoog">Internet Archive, recherchessurla00arrhgoog</a></figcaption>
</figure>

A current through a solution changes the surfaces of the electrodes, and a voltage arises there that opposes the source (*polarization*). Arrhenius used short currents of alternating direction, produced by a drum turned by hand, a *dépolarisateur* built by P. M. Sörensen in Stockholm: one turn of the crank reverses the current 24 times. The current of one cell is split into two branches that pull the needle of a differential galvanometer in opposite directions. With the liquid in one branch, the known resistance in the other is adjusted until the deflection is zero. A switch then puts a second, variable known resistance in place of the liquid, and this is adjusted until the deflection is zero again; its value is taken as the resistance of the liquid. The crank was turned once a second, in time with a metronome.[^301-8] The measurement equation is then $R_{\rm liquid}=R_{\rm known}$. In a few cases another method, Edlund's, was used, and those results carry an asterisk. The author estimated the probable error of a resistance measured by the first method at one percent, with the polarization as the essential cause.[^301-9]

The conductivity of the dissolved substance is taken as the conductivity of the solution less that of the water. With the resistance $w$ of the solution and $w_0$ of the water, measured in the same vessel at the same temperature, the memoir sets

$$l=\frac{10000}{w}-\frac{10000}{w_0} \tag{30.5}$$

in an arbitrary unit.[^301-10] The premise is that the conductivities of water and dissolved substance add, a result that the memoir says it had shown for salts in a later proposition. For acids, bases and unstable salts the memoir states that (30.5) does not apply and uses the figures only for comparisons.

**Dilution exponent.** A salt is examined in a series of solutions, each made from the one before by adding water. Let two successive solutions have volumes in the ratio $1:u$ (here $u$ is a ratio of volumes, as in the memoir, and not a mobility), and conductivities $l$ in the ratio $m:1$. The memoir reduces every pair to the doubling of the volume, under the premise that the decrease goes on evenly. If the conductivity falls by the factor $x$ at each doubling, then $u=2^p$ and $m=x^p$ for the same number $p$ of doublings, so that

$$x=m^{\,\ln 2/\ln u}. \tag{30.6}$$

The memoir writes it as $\log\log x=\log\log m-\log\log u+\log\log 2$ and calls $x$ the *exposant de dilution*.[^301-11] In modern symbols the meaning is this. The volume that holds one mole, $1/c$, doubles, and the conductivity falls by $x$, so

$$\frac{\Lambda(2V)}{\Lambda(V)}=\frac{2}{x}, \tag{30.7}$$

where $V$ is that volume. A molar conductivity that does not change corresponds to $x=2$. A value below 2 means that $\Lambda$ rises on dilution.

**Data.** For calcium chloride the memoir prints the following series. The temperatures of the five solutions lay between 15.0 and 15.5 °C. The fourth column is the ratio of the conductivities of two successive solutions, printed as the ratio of resistances, after the water has been subtracted and the values reduced to one temperature with temperature coefficients.[^301-12]

| Resistance observed, ohm | Ratio of volumes $u$ | Printed ratio $m$ | $x$ from (30.6) | Printed $x$ (Table B) | $\Lambda(2V)/\Lambda(V)$ |
|---:|---:|---:|---:|---:|---:|
| 276 | | | | | |
| 1 423 | 5.75 | 5.19 | 1.920 | 1.92 | 1.041 |
| 8 240 | 6.40 | 5.97 | 1.949 | 1.95 | 1.026 |
| 35 800 | 5.07 | 4.93 | 1.976 | 1.98 | 1.012 |
| 105 200 | 4.42 | 4.36 | 1.987 | 1.99 | 1.006 |

The recomputed values agree with Table B to 0.004 or better.[^301-13] The product of the four volume ratios is 824.7 and the product of the four conductivity ratios is 666.0. Over a dilution of about 825 times the molar conductivity of calcium chloride therefore rose by the factor 1.24, and most of the rise lies in the first two steps.

The raw resistances show how much the correction for the water does. The ratio of the last two, 105 200 to 35 800 ohm, is 2.94, against the printed 4.36. The asterisk row is the one measured by Edlund's method. If the temperature reduction is left out, the printed ratios of the last three steps are reproduced by a water resistance in the vessel of about 230 000 to 250 000 ohm, and the memoir mentions a water with a conductivity term of 0.04, or 250 000 ohm.[^301-14] In the last solution, then, nearly half of the measured conductance belongs to the water. A probable error of one percent in each resistance, taken as independent from one to the other (a premise of this estimate), gives an error of 0.6 percent in $x$ for two resistances without subtraction, and about 1.1 percent, or 0.02 in $x$, for the last step, where the subtraction magnifies it. The one percent is stated for the first method; the pages of the memoir cited here give no figure for Edlund's. This estimate is this book's.

The exponents near 2 that stand in Table B for many salts in dilute solution are the finding of this part. One substance in the same table of observations behaves differently. Aqueous ammonia has resistances of 3 827, 9 220 and 25 800 ohm for volume ratios of 7.54 and 12.78 and printed ratios of 2.50 and 3.05, so that $x$ is 1.37 and 1.35.[^301-15] These values lie 3 to 4 percent below $\sqrt2=1.414$. For a split of one body into two parts the law of mass action makes $\alpha^2c/(1-\alpha)$ constant, (30.242) of §30.5, so that a small $\alpha$ is proportional to the square root of the volume $1/c$. With constant mobilities, (30.3) and (30.7) then give $x=2/\sqrt2=\sqrt2$. The memoir of 1884 has no such law.

Part 1 counts 47 preparations in one table and 45 bodies in its closing summary; the pages cited here do not explain the difference.[^301-16] Its table of exponents for stronger solutions, Table B′, is not the author's own measurement: it was computed from the numbers of R. Lenz.[^301-17]

#### 4. The conclusion of Part 1: complexes that break

<figure id="fig30-5" class="fig gallery">
<a href="img/arrhenius-1884-plate.jpg"><img src="img/arrhenius-1884-plate.jpg" alt="Plate of the first part of the memoir: the circuit of the measurement (Fig. 2), a contact piece (Fig. 3), the resistance cell in its tube (Fig. 4) and small diagrams of circular currents (Fig. 5). Fig. 1 is missing from this scan; its space is blank." width="858" height="1350"></a>
<figcaption><strong>Fig. 30.5.</strong> Plate of the first part of the memoir: the circuit of the measurement (Fig. 2), a contact piece (Fig. 3), the resistance cell in its tube (Fig. 4) and small diagrams of circular currents (Fig. 5). Fig. 1 is missing from this scan; its space is blank. <a href="https://archive.org/details/recherchessurla00arrhgoog">Internet Archive, recherchessurla00arrhgoog</a></figcaption>
</figure>

Proposition 13, which stands before the closing summary of Part 1, reads: “La limite, à laquelle tend à s'approcher la complexité d'un sel normal dissous à une atténuation extrême, est d'un même degré pour tous les sels normaux. Probablement cette limite ne sera pas atteinte, avant que les sels ne se soient divisés en molécules simples, représentées par la formule chimique moléculaire.” (“The limit that the complexity of a normal salt in extreme dilution tends to approach is of one degree for all normal salts. Probably this limit will not be reached before the salts have divided into simple molecules, represented by the chemical molecular formula”, this book's translation.)[^301-18] The summary states that salts in solution consist of molecular complexes that break up in part on dilution.[^301-16] The last step of the division is to simple *molecules*. No ion appears in this proposition.

#### 5. Part 2: an active part and an inactive part

The theory was at first meant as an appendix to the measurements. The author then recast it and much enlarged it, in large part on the urging of S. O. Pettersson, professor in Stockholm.[^301-19] It starts with ammonia. Caustic potash has about 205 times the molecular conductivity of ammonia at one equivalent a liter, and the conductivity of ammonia rises on dilution, and the memoir explains this by a small quantity of ammonium hydroxide that grows as water is added. From this case and from acids it draws proposition 15: “La solution aqueuse d'un hydrate quelconque se compose, hors l'eau, de deux parties, l'une active (électrolytique), l'autre inactive (non-électrolytique). Ces trois parties constituantes, l'eau, l'hydrate actif, et l'hydrate inactif, forment un équilibre chimique, tel qu'à une dilution la partie active augmente et la partie inactive diminue.” (“The aqueous solution of any hydrate is composed, apart from the water, of two parts, one active (electrolytic), the other inactive (non-electrolytic). These three constituents, the water, the active hydrate and the inactive hydrate, form a chemical equilibrium, such that on dilution the active part increases and the inactive part decreases”, this book's translation.)[^301-20]

What makes the two parts differ is left open, with three possibilities. The active part may be a compound of the inactive part with the solvent, which the author thought probable. The inactivity may come from molecular complexity, as in Part 1. Or the difference may be one of purely physical properties.[^301-20] The word *hydrate* here covers the acid or base in water; the proposition is extended to bases, and the author allows that for dissolved salts inactivity and complexity merge.

#### 6. The coefficient of activity

To fix ideas, the memoir defines a number: “Le coëfficient d'activité d'un électrolyte est le nombre exprimant le rapport du nombre d'iones qu'il y a réellement dans l'électrolyte, au nombre d'iones qui y seraient renfermés, si l'électrolyte était totalement transformé en molécules électrolytiques simples.” (“The activity coefficient of an electrolyte is the number expressing the ratio of the number of ions really in the electrolyte to the number of ions it would contain if the electrolyte were wholly converted into simple electrolytic molecules”, this book's translation.)[^301-21] The definition counts ions, not molecules. In the letters of (30.3), for one formula unit that yields $\nu_+$ cations and $\nu_-$ anions, with $N_{\rm ion}$ the number of ions present and $N_{\rm f}$ the number of formula units dissolved,

$$\alpha=\frac{N_{\rm ion}}{(\nu_++\nu_-)\,N_{\rm f}}. \tag{30.8}$$

It equals the fraction of formula units that is split if a unit is either whole or wholly split, so that no partly split forms exist. The memoir does not state that premise. The word *activity* is not the modern activity coefficient, which measures a departure from ideal behavior; (30.8) is a fraction.

#### 7. The hypothesis of Williamson and Clausius

<figure id="fig30-6" class="fig gallery">
<a href="img/kohlrausch-patzig-1875.jpg"><img src="img/kohlrausch-patzig-1875.jpg" alt="Friedrich Kohlrausch, photograph by Otto Patzig, Würzburg, about 1875." width="1211" height="1900"></a>
<figcaption><strong>Fig. 30.6.</strong> Friedrich Kohlrausch, photograph by Otto Patzig, Würzburg, about 1875. <a href="https://commons.wikimedia.org/wiki/File:Friedrich_Kohlrausch.jpg">Commons, File:Friedrich Kohlrausch.jpg</a></figcaption>
</figure>

The memoir then takes over a hypothesis that others had made: “Cette hypothèse admet, comme on le sait bien, qu'une molécule électrolytique dans une solution soit divisée en ses deux iones librement mobiles, bien qu'aucun courant ne passe à travers la solution.” (“This hypothesis admits, as is well known, that an electrolytic molecule in a solution is divided into its two freely mobile ions, although no current passes through the solution”, this book's translation.)[^301-22] A footnote names Williamson (1851) and Clausius (1857), and calls the hypothesis the one on which the whole following theory is founded. Among the reasons it gives for the hypothesis is this: it alone can explain “qu'une solution saline est électrolysée par un courant d'une intensité aussi petite qu'on le voudra” (“that a saline solution is electrolyzed by a current of as small an intensity as one likes”, this book's translation).[^301-22]

The argument can be put as follows, as a model argument of this book. Suppose that the ions of a molecule are bound, and that a field must pull with at least the force $f^{\ast}$ to part them. The pull of a field $E$ on one ion of charge $ze$ is $zeE$. If $zeE<f^{\ast}$, no molecule comes apart, no ion moves, and no current of ions flows. A solution would then have a threshold voltage below which it does not conduct in the bulk. Observation, as the footnote states it, is that a current of any small strength electrolyzes the solution, so $f^{\ast}=0$ as far as that observation reaches: a molecule exchanges its parts without any field. The argument is not a theorem. It rests on the premises that the whole current in the liquid is carried by ions, that the field is uniform, and that parting requires a fixed force. A thermal theory would have to allow for the thermal motion that parts some molecules at any field, and that case is what the hypothesis asserts.

The same footnote reports two objections. Hittorf held that the hypothesis requires free electricity on the surface of the conducting liquid while a current passes; the memoir answers that static charge can be spread on the surface of an electrolytic conductor as on a metal. The second is the objection of chemists: “Si l'on a une solution de $KCl$ en eau, ladite hypothèse exige que quelques-uns des $K$ (du $KCl$) soient libres et mobiles dans le dissolvant. Cela admis, pourquoi ce potassium libre ne décompose-t-il pas l'eau entourante, comme le ferait le potassium métallique?” (“If one has a solution of KCl in water, the said hypothesis requires that some of the K (of the KCl) be free and mobile in the solvent. That admitted, why does this free potassium not decompose the surrounding water, as metallic potassium would?”, this book's translation.) The memoir says that the objection falls without difficulty under a deeper analysis, if one accepts the chemical theory that follows.[^301-22] In the modern account the answer lies in the charge: a potassium ion has lost an electron and is surrounded by water molecules, so it is not metallic potassium. The footnote of 1884 does not say this. A further remark in Part 2 mentions an attempt by Hittorf to remove the difficulty and judges it unsatisfactory.[^301-23]

#### 8. Active means moving

The memoir then ties the definition to the motion. To each pair of ions, it says, belongs one electrolytic molecule that can take part in a *circular current*: an exchange of partners in which the ions of different molecules meet, unite and part, so that ions circulate without a net current. A molecule takes part if its ions have the motion that the hypothesis claims. If only a fraction $1/n$ of the molecules can take part in such motion at a given time, the activity coefficient is $1/n$. “Il ne faut donc pas qu'une différence chimique existe entre les parties active et inactive.” (“So no chemical difference between the active and inactive parts need exist”, this book's translation.)[^301-24] For ammonia, the memoir writes the coefficient as a product of two factors: the fraction of the ammonia that exists as hydroxide, and the share of that hydroxide that shows a motion of ions, added up over the single, double, triple and higher complexes.[^301-24]

In the chapter on heat of neutralization the memoir goes further for perfectly active electrolytes, those in which every molecule takes part: “Les iones sont complètement libres dans leurs mouvements les uns autour des autres, de sorte qu'ils ne s'unissent pas de préférence à l'un des iones (de signe contraire) plutôt qu'aux autres.” (“The ions are completely free in their motions around one another, so that they do not unite with one of the ions of opposite sign in preference to the others”, this book's translation.)[^301-25] So the text of 1884 does speak of free ions. What it does not contain, in the parts of the memoir used here, is a count in which each free ion is a separate particle, and no freezing point or osmotic pressure is brought to bear on the ions.

#### 9. A coefficient with no absolute value

Part 2 then meets the difficulty that (30.3) stated. The coefficient is a ratio of numbers of ions, and nothing in the measurements counts ions. The memoir has molecular conductivities, $\lambda$, of solutions that hold one gram-equivalent in a liter, computed from Kohlrausch's data: hydrochloric acid $284\cdot10^{-7}$, nitric $296\cdot10^{-7}$, sulfuric (half a molecule) $192\cdot10^{-7}$, phosphoric (a third) $20\cdot10^{-7}$, acetic $1{,}26\cdot10^{-7}$; potassium chloride $911\cdot10^{-8}$, sodium chloride $698\cdot10^{-8}$; caustic potash $172\cdot10^{-7}$ and caustic ammonia $0{,}84\cdot10^{-7}$.[^301-26] It then says what it does with them: “En raison de ce que la valeur absolue du coëfficient d'activité n'a pu être calculée jusqu'ici, nous avons posé ce coëfficient égal à la conductibilité moléculaire ($\lambda$)” (“Since the absolute value of the activity coefficient could not be computed so far, we have set this coefficient equal to the molecular conductivity ($\lambda$)”, this book's translation).[^301-27] It adds that this agrees with reality only at extreme dilution, that it is approximately valid at moderate ones, that no method was known for correcting the conductivity for the molecular weight and the fluidity of the solvent, and that the chemical theory needs only relative values.

**The unit.** The pages of the memoir cited here give no unit for $\lambda$. Take Kohlrausch's unit to be the conductivity of mercury, $1.063\cdot10^6$ S/m at 0 °C (this book's assumption). Then $\Lambda=\lambda\times1063$ S m²/mol, and potassium chloride has $\Lambda=9.68\cdot10^{-3}$ S m²/mol, or 96.8 S cm²/mol. A check comes from a figure that the memoir quotes from Kohlrausch for a very dilute solution of potassium chloride: a potential of one volt across one millimeter moves the ions at one twentieth of a millimeter a second.[^301-23] The field is $10^3$ V/m and the mobility of each ion $5\cdot10^{-8}$ m²/(V s), so that (30.3) with $\alpha=1$ gives $\Lambda=\mathsf F\times10^{-7}=9.65\cdot10^{-3}$ S m²/mol. The two numbers differ by 0.4 percent, although one belongs to a concentrated and one to a very dilute solution and the speed is printed to one figure. The agreement is consistent with the assumed unit and supports nothing beyond it.

**What $\lambda$ can rank.** Proposition 22 states the use that the memoir makes: “Plus la solution (atténuée) d'un acide conduit l'électricité bien, plus la partie active en est grande.” (“The better a dilute solution of an acid conducts, the larger is its active part”, this book's translation.)[^301-24] By (30.3), a ratio of $\lambda$ equals a ratio of $\alpha$ only if the sums of mobilities are equal. Two numbers from the list show that they are not equal in general: hydrochloric acid has 3.12 times the $\lambda$ of potassium chloride. Modern chemistry treats both as fully split; the factor comes from the mobility of the hydrogen ion. Among acids the hydrogen ion is common, and if it moves several times faster than any anion, the sums differ by little. With a hydrogen mobility of $35\cdot10^{-8}$ and anion mobilities from $4$ to $8\cdot10^{-8}$ m²/(V s), chosen here to be of the size of modern values, the sums differ by about 10 percent. A difference of 10 percent in the sums cannot reverse a ranking in which two values of $\lambda$ differ by a factor of ten or more; hydrochloric acid exceeds acetic acid by a factor of 225. A ranking across classes, such as an acid against a salt, is not protected in this way.

**The additive structure.** Kohlrausch's law of the independent migration of ions (1876) says that at great dilution a molar conductivity is the sum of one part for the cation and one for the anion, which is (30.3) with $\alpha=1$. The list at one equivalent a liter tests it away from that limit. Potassium exceeds sodium by $213\cdot10^{-8}$ in the chlorides ($911-698$) and by $247\cdot10^{-8}$ in the iodides ($976-729$), 16 percent more. A sum of independent parts would give equal differences. At this concentration the premise of independence fails by this amount, or the split fractions of the four salts differ, or both; the numbers do not say which.[^301-26]

**What a ratio of conductivities needs.** With (30.3), the ratio of two molar conductivities of one substance at concentrations $c_1$ and $c_2$ is

$$\frac{\Lambda(c_1)}{\Lambda(c_2)}=\frac{\alpha_1\,\Sigma_1}{\alpha_2\,\Sigma_2},\qquad \Sigma=\mathsf F\,(\nu_+z_+u_++\nu_-z_-u_-). \tag{30.9}$$

It equals $\alpha_1/\alpha_2$ only if $\Sigma_1=\Sigma_2$. Take, as a test, $\alpha_1=0.50$ and $\alpha_2=0.60$ with $\Sigma$ in the ratio $14:12$: the conductivities are then in the ratio 0.97 while the fractions are in the ratio 0.83. The step of setting $\alpha$ equal to the ratio of $\Lambda$ to its limit at extreme dilution, (30.62) in §30.2, holds if the splitting is complete in the limit and the sum of mobilities does not change with dilution. The memoir of 1884 names the difficulty of the fluidity and the molecular weight. It does not make the step with numbers: in the parts of the memoir used here, no $\Lambda$ at a finite dilution is divided by a limit to give a fraction.

#### 10. Mass action from active parts

With relative coefficients, the memoir builds a theory of chemical equilibrium. Four electrolytes $AB$, $CD$, $AD$ and $CB$ are mixed, made of the positive ions $A$ and $C$ and the negative ions $B$ and $D$. The memoir writes the speed of the exchange as a difference of two products of active masses, each active mass being the coefficient times the number of equivalents, and places equilibrium where the speed vanishes. Start with one equivalent of $AB$, $n$ of $CD$, $q$ of $AD$ and $p$ of $CB$, let $\xi$ equivalents of $AB$ be transformed, and let $\alpha$, $\delta$, $\beta$, $\gamma$ be the coefficients of $AB$, $CD$, $AD$, $CB$. The condition is

$$\alpha\,\delta\,(1-\xi)(n-\xi)=\beta\,\gamma\,(p+\xi)(q+\xi). \tag{30.10}$$

The memoir prints it with $x$ for $\xi$, and it prints the solution of the quadratic. From this the memoir states that the final result is the same in whichever form the four ions are added, and, for any number of electrolytes, that at equilibrium the product of the active masses of two of them with no ion in common equals that of the two opposed ones, as if the others were not present.[^301-28] The premise about the ions is stated in the chapter on heat of neutralization: an ion's probability of meeting another ion of opposite sign “est la même, quel que soit cet ione-ci” (“is the same, whatever this ion may be”, this book's translation).[^301-25] The author wrote that these formulas were deduced without knowledge of those of Guldberg and Waage: “nous ignorions complètement celles de MM. Guldberg et Waage” (“we were wholly unaware of those of Messrs Guldberg and Waage”, this book's translation), and that theirs became known through Lothar Meyer's book when the larger part of the memoir was written.[^301-29]

If the four were ideal molecular solutes, §29.3 would give $(p+\xi)(q+\xi)=K(1-\xi)(n-\xi)$ with a constant $K$ at a fixed temperature. The two forms agree if the quotient $\alpha\delta/(\beta\gamma)$ is constant; it is then $K$. It is constant if each coefficient keeps its value while the composition changes. No statement of this premise was found on the pages of the memoir cited here. In the later treatment of §30.5 the split fraction of an electrolyte depends on the concentrations of its ions from every source, so that an added common ion lowers it; this is later knowledge. Equation (30.10) with coefficients taken from each electrolyte alone is therefore an approximation. In the case $p=q=0$, $n=1$ and $\alpha\delta=\beta\gamma$ it gives $\xi=1/2$.

The summary claims that the theory has high probability and is to be preferred to the chemical theories published till then, and concedes the limit: it holds for electrolytes only.[^301-30] The answer to the narrower scope is that most chemical knowledge rests on the reactions of electrolytes, which seem to play in chemistry the part that gases play in the mechanical theory of heat. Part 2 also records a consultation. The author asked Hammarsten, professor at Uppsala, about the theory's explanation of the hydrochloric acid in the stomach, reports the answer that acceptance of the theory would be an advantage for physiological chemistry, and thanks Hammarsten.[^301-31]

### Consequence

The two parts, printed in 1884, were presented to the University of Uppsala as a doctoral dissertation. Walker reports the marks: the dissertation was awarded a fourth class (*non sine laude approbatur*) and the defense a third (*cum laude approbatur*), and with such marks Arrhenius “could not normally become a docent in the University of Upsala”. No record of the faculty was found, so the marks rest on Walker.[^301-32] Walker says that the award amounted to a condemnation. The disputation, Walker also says, passed off successfully.

The author sent copies to Clausius, Lothar Meyer, Ostwald and van 't Hoff, Walker writes. Ostwald, who was coming to the view that the speeds of reactions in which acids take part are connected with the electric conductivities of the acids, printed in 1884 a notice of preliminary experiments of his own and wrote that Arrhenius, “working in another range of ideas”, had meanwhile published similar ones with “a very notable theory of chemical affinity”. Ostwald gave the author “not only priority of publication but priority of the idea” of that connection. These are Walker's English words for Ostwald's German; the German print was not opened.[^301-33] Walker also reports an abstract of 30 pages by Oliver Lodge in the report of the British Association for 1886.[^301-33]

In August 1884 Ostwald visited Arrhenius in Uppsala. Walker writes that Ostwald's offer to have Arrhenius appointed docent in Riga led, “no doubt”, to the favorable reception of an application for a similar post in physical chemistry at Uppsala.[^301-34] Ostwald's memoirs, written four decades later, describe the visit and report a later remark of Arrhenius that without it the application at Uppsala would not have gone through. They also report a question of Cleve, who doubted that sodium atoms swim about singly in a beaker of salt solution. The same memoirs say that the theory of dissociation was not yet stated then, so the wording may not be that of 1884. The objection itself is in print in the memoir, in the footnote on free potassium.[^301-35]

At the end of 1884 the memoir holds the following. It has an active and an inactive part of a dissolved electrolyte, a coefficient defined as a ratio of numbers of ions, the hypothesis that the ions of a molecule in water are freely mobile, the statement that in perfectly active electrolytes the ions are free of one another, and a theory of equilibrium with coefficients taken as proportional to molar conductivities. In the parts of the memoir used here it has no absolute value of the coefficient, no count in which each ion is a separate particle, and no link to the freezing points that Raoult was measuring. Two ways to a number remain open: a molar conductivity at extreme dilution with a constant sum of mobilities, on which (30.62) rests, or a second quantity, independent of conductivity, that counts the particles. What number would a thermometer give for the same solutions, and could it give the fraction that conductivity left undetermined? An answer was put in a letter to van 't Hoff dated Würzburg, 30 March 1887; the next section begins there.[^301-36]

## 30.2 Würzburg, Graz and Stockholm, 1886–1887. Two ways to count

### Situation

<figure id="fig30-7" class="fig gallery">
<a href="img/wurzburg-kohlrausch-group-1887.jpg"><img src="img/wurzburg-kohlrausch-group-1887.jpg" alt="Seven men around an instrument, February 1887, Würzburg; the photographer is unknown. Wikimedia Commons describes them as Friedrich Kohlrausch with doctoral students and co-workers, and names Arrhenius third and Nernst fourth among the four standing, counted from the left. The names rest on that description; the picture itself has none." width="1900" height="1381"></a>
<figcaption><strong>Fig. 30.7.</strong> Seven men around an instrument, February 1887, Würzburg; the photographer is unknown. Wikimedia Commons describes them as Friedrich Kohlrausch with doctoral students and co-workers, and names Arrhenius third and Nernst fourth among the four standing, counted from the left. The names rest on that description; the picture itself has none. <a href="https://commons.wikimedia.org/wiki/File:Kohlrausch_et_al_WS1886-87_W%C3%BCrzburg.jpg">Commons, File:Kohlrausch et al WS1886-87 Würzburg.jpg</a></figcaption>
</figure>

On 30 March 1887 Svante Arrhenius wrote a letter from Würzburg to van 't Hoff in Amsterdam. It proposed that a number which van 't Hoff had taken from thermometers could also be computed from measurements of electrical resistance. This section follows that proposal from the letter to a paper issued in December.

Arrhenius was then on the road. According to James Walker's memorial lecture on Arrhenius of 1928, Edlund's influence had obtained for Arrhenius in December 1885 a traveling scholarship from the Academy of Sciences, and in 1886 Arrhenius worked with Ostwald in Riga and with Friedrich Kohlrausch in Würzburg.[^302-1] One document shows the two at work together. In a paper on the viscosity of solutions Arrhenius wrote that Kohlrausch had prompted him to test some solutions of standard strength for viscosity and had put at his disposal the very solutions whose conductivity Kohlrausch had measured.[^302-2]

The thesis of §30.1 had divided a dissolved electrolyte into an active part, which conducts, and an inactive part, which does not. It had given the fraction of the active part a name and a definition, and no absolute value. Its argument rested on the hypothesis of Williamson and Clausius that the ions of an active molecule move freely.

The other half of the matter came from van 't Hoff. §29.7 and §29.8 showed that the osmotic pressure and the lowering of the freezing point of a dilute solution of sugar follow the number of dissolved molecules, with the constant of the gas law. For salts in water the effect is larger. Van 't Hoff wrote it with a factor $i$, found for each substance from experiment: about 1 for sugar, and about 2 for many salts of two ions.[^302-3] Walker states that van 't Hoff's memoir, printed with the year 1886, did not reach Arrhenius until March 1887.[^302-4]

So there were two numbers. One, the factor $i$, came from a thermometer: it said how many times more particles a salt behaved as than it had formula units. The other, the active fraction, was to come from an electrical resistance. Neither instrument uses the reading of the other. What was lacking was a relation between their readings.

### Work

#### 1. The letter of 30 March

The original of the letter has not been seen for this book. Walker prints a passage from it in English, and the wording below is Walker's translation.[^302-4] It begins with the effect of van 't Hoff's memoir: “Your paper has cleared up for me to a remarkable degree the constitution of solutions.” Then comes the argument. If sodium chloride behaved normally, that is, if it consisted of simple molecules in water, its $i$ would be 1. Since $i$ is much larger, “the natural explanation is to say that NaCl is partially dissociated, just as we say that at high temperatures I₂ is dissociated.”

The comparison with iodine is exact in one respect. Iodine vapor at high temperature has a density below that of I₂, and the cause is a splitting of molecules into two atoms, so that a given mass gives more particles. The pressure counts particles. The same reading of $i$ for sodium chloride gives more particles than formula units. The letter then grants that the assumption might be deemed very rash, were it not that electrolytes are already taken, on other grounds, to be partly decomposed into their ions. It adds that these ions carry very large charges of opposite sign, so that a solution of sodium chloride cannot in all cases be treated as if it consisted simply of sodium and chlorine. “The pressure on the walls can not, however, be appreciably affected, so that in this case the solution acts as if Na and Cl were free.”[^302-5]

Three further statements in the same passage fix what is to be tested.[^302-5] First, the substances with abnormal values in Raoult's experiments are the electrolytes, organic ones such as oxalic acid included. Second, “the coefficient $i$ must lie between unity and the number of the ions.” The letter gives examples: nearly 2 for NaCl, KCl, KNO₃ and NaOH, which have two ions, and almost 3 for Ba(OH)₂, CaCl₂ and K₂SO₄, which have three. Third: “From the above assumption we can even calculate the value of $i$ from the conductivity, and this I shall probably soon carry out; till now time has failed me.”

The second statement is a bound. It follows from counting, as (29.438) shows, and it can fail: a substance with $i$ below 1 or above the number of its ions would contradict it. The third is a promise of a second measurement. Nothing was computed yet. The letter also translates the old vocabulary into the new one: what the thesis had called active molecules “are thus the same as dissociated molecules.”

Van 't Hoff answered on 7 April. In Walker's English: “Your statement that the number of ions roughly keeps pace with the values of $i$, and that the conductivity also increases with $i$, agrees with most of the cases known to me.” Walker reports from the same reply that van 't Hoff had until then thought of the splitting into ions as affecting only an extremely small part of a salt, and saw no grave difficulty in assuming more.[^302-6] Arrhenius wrote again on 13 April. The letter reports that Emil Fischer, with whom Arrhenius had discussed the matter in Würzburg, was friendly to the idea but thought that most chemists would oppose so far-reaching a dissociation. It then names what Arrhenius took to be the only reason for the older view that only a minute quantity of an electrolyte is dissociated. It was “a strong feeling of aversion to a dissociation at so low a temperature, without any actual facts against it being brought forward.” And it states the rule for the fraction: “The degree of dissociation can be simply found on this assumption by taking the ratio of the molecular conductivity of the solution in question to the molecular conductivity at the most extreme dilution.”[^302-6]

With that sentence both counts were written down. One is $i$ from the freezing point. The other is a ratio of two conductivities, from which a count of particles follows. The letters reach us through a lecture given forty-one years later, in a translation; the print of 1887 comes next.

#### 2. Graz, April 1887: an active molecule is a split one

Twenty-one days after the letter of 30 March Arrhenius signed the paper on viscosity at Graz, on 20 April 1887. It was issued on 4 July in the sixth number of the first volume of the *Zeitschrift für physikalische Chemie*.[^302-7] Its subject is the internal friction of water with something dissolved in it. By the paper's summary, a small quantity of a non-conductor raises the friction, and a small quantity of some salts lowers it. To explain the second fact Arrhenius used the active molecules of the thesis, and stated what they are:

> “Die aktiven Moleküle sind so konstituiert, dass ihre Jonen dem von der Clausius-Williamsonschen Hypothese geforderten freien Bewegungszustande genügen, oder mit anderen Worten, die aktiven Moleküle sind faktisch als dissociiert anzusehen.”

(“The active molecules are so constituted that their ions satisfy the state of free motion required by the Clausius-Williamson hypothesis, or in other words, the active molecules are in fact to be regarded as dissociated”, this book's translation.) The salts that lower the friction, the paper says in its summary, “theilweise aus aktiven (dissociierten) Molekülen in der Lösung bestehen” (consist in solution partly of active, that is dissociated, molecules).[^302-8] The reasoning about friction is a conjecture that split molecules, being less compound, rub less. It plays no part in what follows. The words *active* and *dissociated* were thus set equal in a paper issued in July, before van 't Hoff's German paper of October and Arrhenius's own of December.

Graz was also a meeting place. Wilhelm Ostwald recalled that he went there from Vienna and found Arrhenius working in the physics institute, where L. Boltzmann was professor, and that Arrhenius introduced him to Walther Nernst, a young man in the same field, with whom Arrhenius had become friends.[^302-9] Nernst returns in §30.6 and §30.7. A group photograph at Graz dated October 1887 (Fig. 28.12) is described as showing Boltzmann, Nernst and Arrhenius; the names rest on the Wikimedia Commons description, and a photograph shows presence, not joint work.

#### 3. A fraction and a formula

<figure id="fig30-8" class="fig gallery">
<a href="img/zpc-1887-p633-i-formula.jpg"><img src="img/zpc-1887-p633-i-formula.jpg" alt="Page 633 of the paper of 1887, with the coefficient of activity and the formula that gives i from it." width="1328" height="1900"></a>
<figcaption><strong>Fig. 30.8.</strong> Page 633 of the paper of 1887, with the coefficient of activity and the formula that gives $i$ from it. <a href="https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1">Internet Archive, sim_zeitschrift_physikalische_chemie_1887_1</a></figcaption>
</figure>

The paper on dissociation was issued on 27 December 1887. Its heading says that it is taken from the proceedings of the Stockholm Academy of 8 June and 9 November; the Swedish text was not opened for this book, so no part of the argument is assigned here to either date.[^302-10] It begins from van 't Hoff's law, which holds for the majority of bodies, with the solutions of electrolytes in water among the exceptions.

The first step is the kinetic picture. With Clausius, part of the molecules of an electrolyte must be taken as dissociated into ions with independent motion. The pressure on a wall comes from the impacts of the smallest moving parts. So a dissociated molecule presses as its ions would if they were free. The paper draws the consequence:

> “Wenn man also berechnen könnte, ein wie grosser Teil von den Molekülen eines Elektrolytes in seine Jonen dissociiert ist, so würde man auch nach van't Hoffs Gesetz den osmotischen Druck berechnen können.”

(“So if one could compute how large a part of the molecules of an electrolyte is dissociated into its ions, one could also compute the osmotic pressure by van 't Hoff's law”, this book's translation.)[^302-11] Then comes the fraction. The paper restates the earlier definition as a ratio of molecules: “Mit Aktivitätskoeffizient habe ich das Verhältnis zwischen der Anzahl der aktiven und der Summe aktiver und inaktiver Moleküle bezeichnet” (“by activity coefficient I have denoted the ratio of the number of active molecules to the sum of active and inactive molecules”, this book's translation). The thesis had worded it as a ratio of numbers of ions (§30.1). The fraction is taken to be 1 at infinite dilution.[^302-11] This fraction is called $\alpha$ from here on. It is a share of formula units. It is not the quantity that modern chemistry calls an activity coefficient.

The count takes a few lines. Let $m$ molecules be inactive and $n$ active (the paper's $m$ is a number here, not a molality), and let each active molecule split into $g$ ions. The paper writes $k$ for $g$, with $g=2$ for KCl and $g=3$ for BaCl₂ and K₂SO₄. The number of particles is $m+gn$, the number of formula units $m+n$, and $i$ is their quotient:[^302-12]

$$i=\frac{m+gn}{m+n}=\frac{m+n+(g-1)n}{m+n}=1+(g-1)\,\alpha,\qquad \alpha=\frac{n}{m+n}. \tag{30.61}$$

This is the model (29.438), now with a meaning for $\alpha$. As a statement about numbers it is exact, and it has premises that must be listed, because each can fail. One kind of split: every unit that splits gives the same $g$ particles. No intermediate: no unit is split part of the way. No association: whole units are not joined in pairs or larger groups. Nothing else in the solvent contributes particles. Under these premises $0\le\alpha\le1$ gives $1\le i\le g$, which is the bound of the letter.

The second relation is the one that the letter of 13 April had stated. For solutions that are not too concentrated, meaning, in the paper's words, those “in welchen störende Umstände, wie innere Reibung etc. vernachlässigt werden können” (in which disturbing circumstances such as internal friction can be neglected), the fraction is set equal to the ratio of the molecular conductivity of the solution to the upper limit that this conductivity approaches on dilution.[^302-13] In this book's signs, with $\Lambda=\kappa/c$ the conductivity divided by the concentration and $\Lambda_0$ its limit,

$$\alpha=\frac{\Lambda(c)}{\Lambda_0}. \tag{30.62}$$

(30.61) is arithmetic. (30.62) is a statement about how ions move, and its premises are taken up in subsection 6.

The third ingredient is the thermometer. Raoult had measured how much a dissolved body lowers the freezing point of water, and reduced the reading to one gram-molecule. Writing $t$ for that molecular lowering in degrees, the paper takes[^302-14]

$$i=\frac{t}{18.5},$$

with 18.5 the value that cane sugar gives, against 18.7 or 18.9 from van 't Hoff's theory (§29.7). The page says that $t$ belongs to one gram-molecule “in einem Liter Wasser”, in one liter of water. That is wrong by a factor of 10, as the next subsection shows; the value 18.5 belongs to 100 g of water. The evidence from the data is in §30.3.

So each substance in water now has two computed values of one quantity, by two chains that do not meet before the end:

| Chain | Reading | Step | Result |
|---|---|---|---|
| Thermometer | lowering of the freezing point, per gram in 100 g of water | times the molecular weight, divided by 18.5 | $i$ |
| Resistance | resistance of a solution in a cell of known geometry | $\kappa$, then $\Lambda=\kappa/c$, then $\alpha=\Lambda/\Lambda_0$ | $i=1+(g-1)\alpha$ |

In the first chain Raoult measured and reduced, and Arrhenius divided. In the second, others measured the conductivities, and Arrhenius formed the ratio and applied the formula. §30.3 sets the two results side by side.

#### 4. What a thermometer counts

*This derivation is modern.* It gives the rule $i=t/18.5$ with its constant, and it shows where ions enter. §29.7 derived the freezing constant for one solute by two routes; here the point is that the solute may be several species at once.

**Premises.** (i) Constant temperature and pressure at each comparison. (ii) The ideal dilute solution: the dissolved particles of each species $j$ are so far apart that they act on one another only through the reaction that makes and unmakes them. Then

$$\mu_j=\mu_j^\circ+RT\ln\frac{c_j}{c^\circ}, \tag{30.63}$$

where $\mu_j$ is the chemical potential, $c_j$ the concentration of species $j$, $c^\circ=1$ mol/L and $\mu_j^\circ$ depends on $T$, $p$ and the solvent. The premise is applied to every species, a charged one included. (iii) The volume of the solution is that of the solvent, to first order in the solute.

At fixed $T$ and $p$ the Gibbs–Duhem relation of Chapter 27 reads $n_w\,d\mu_w+\sum_j n_j\,d\mu_j=0$, with $n_w$ the amount of solvent and $n_j$ that of species $j$. Keep $n_w$ fixed and add solute. By premise (iii) the volume does not change, so $d\mu_j=RT\,dn_j/n_j$ from (30.63), and $\sum_j n_j\,d\mu_j=RT\sum_j dn_j$. Integrate from the pure solvent, where $\mu_w=\mu_w^*$:

$$\mu_w=\mu_w^*-\frac{RT}{n_w}\sum_j n_j. \tag{30.64}$$

The solvent is affected by the sum of the amounts of all particles. No mass, size or charge of a particle appears. This is the reason why a count of particles is what a freezing point can tell.

**The freezing point.** (iv) The solid that separates is pure ice. (v) The latent heat $L$ of fusion per mole is constant over the interval and the lowering is small beside $T_0$, the melting point of pure water. At the freezing point $T$ of the solution, ice and the water of the solution have equal chemical potential: $\mu_{\rm ice}(T)=\mu_w^*(T)-RT\sum_jn_j/n_w$. The difference $\mu_w^*-\mu_{\rm ice}$ vanishes at $T_0$, and its derivative with respect to $T$ is $-(S_{\rm liq}-S_{\rm ice})=-L/T_0$ there. Hence $\mu_w^*(T)-\mu_{\rm ice}(T)\simeq L(T_0-T)/T_0$, and

$$T_0-T\simeq\frac{RT_0^2}{L}\,\frac{\sum_jn_j}{n_w}.$$

For one electrolyte at molality $m$ (moles of formula units per kilogram of water), $\sum_jn_j/n_w=i\,m\,M_w$, with $M_w$ the molar mass of water and $i$ the number of particles for each formula unit. So

$$T_0-T=K_f\,i\,m,\qquad K_f=\frac{RT_0^2M_w}{L}. \tag{30.65}$$

With the modern values $R=8.3145$ J/(mol K), $T_0=273.15$ K, $L=6009.5$ J/mol and $M_w=0.018015$ kg/mol, $K_f=1.860$ K kg/mol. One gram-molecule in 100 g of water is $m=10$ mol/kg, so the formal lowering for $i=1$ is 18.60 K, against the 18.5 of the paper; van 't Hoff's own formula, with $T=273$ and a heat of fusion of 79 calories per gram, gives 18.87. These are slopes. The law does not say that a solution of 10 mol/kg freezes 18.6 K low, since it holds for dilute solutions; the number 18.5 is a lowering of a very dilute solution divided by its concentration. Here the slip of the print shows itself: one gram-molecule in one liter would lower the freezing point of a non-electrolyte by about 1.86 K, and the quotient $t/18.5$ would then give $i\approx0.1$ instead of 1.

**The pressure.** (vi) The molar volume $V_w$ of the solvent does not depend on pressure. Let a wall that passes water only separate the solution, at pressure $p+\Pi$, from pure water at $p$. Equilibrium asks for $\mu_w^*(p+\Pi)-RT\sum_jn_j/n_w=\mu_w^*(p)$. The left difference of $\mu_w^*$ is $V_w\Pi$. With $V=n_wV_w$ from premise (iii) and $c=n/V$ the concentration of formula units,

$$\Pi=i\,cRT. \tag{30.66}$$

(30.65) and (30.66) contain the same $i$ because both rest on (30.64). At one temperature and concentration, measuring one gives the other, so the lowering of the freezing point, which needs a thermometer, can stand for the osmotic pressure, which needs a membrane. Chapter 29 gave the historical cycles that linked them.

#### 5. Why the ions cannot be sorted

The pressure law counts an ion as a particle. It does not follow that the ions can be collected like the products of an ordinary splitting. The paper takes up this point, the one point about the expected objections that it chooses to stress:

> “obgleich der gelöste Körper gegen die Wand des Gefässes einen osmotischen Druck ausübt, ganz als ob er in seinen Jonen teilweise dissociiert wäre, so ist doch die Dissociation, die hier in Frage kommt, nicht völlig gleich mit derjenigen, die z. B. bei dem Zerfallen eines Ammoniumsalzes bei höherer Temperatur vorkommt.”

(“although the dissolved body exerts an osmotic pressure on the wall of the vessel just as if it were partly dissociated into its ions, the dissociation in question here is not quite the same as that which occurs, for example, when an ammonium salt decomposes at higher temperature”, this book's translation.) The ions, it goes on, carry “sehr grossen Quantitäten Elektrizität von untereinander entgegengesetzter Art” (very large quantities of electricity of opposite kinds), so that they cannot be separated to a perceptible degree without very great expenditure of energy.[^302-15]

*A modern estimate* shows the size. Take one liter of a 1 mol/L solution of a salt of two univalent ions, and move one millionth of its ions apart: $10^{-6}$ mol of cations into one sphere of water of 1 liter, the same amount of anions into another, far away. Each sphere then carries a charge of magnitude $Q=10^{-6}\,\mathsf F=0.096$ C, with $\mathsf F$ the Faraday constant, and has radius $\mathcal R=6.2$ cm. Assume that both spheres are surrounded by water of relative permittivity $\varepsilon_r=78.4$ (about 25 °C), so that the energy of each charged sphere is at least $Q^2/(8\pi\varepsilon_0\varepsilon_r\mathcal R)$, the value with all charge on its surface. For the two,

$$W\ge\frac{Q^2}{4\pi\varepsilon_0\,\varepsilon_r\,\mathcal R}\approx1.7\times10^{7}\ {\rm J}. \tag{30.67}$$

The thermal quantity $RT$ for the two moles of ions in the liter is about 5 kJ. So in this arrangement the separation of one ion in a million costs at least 3400 times that thermal quantity. Thermal motion does not bring about such a separation. A macroscopic volume in the interior of a solution therefore holds equal amounts of positive and negative charge to very high accuracy. A formula unit with $\nu_+$ cations of charge number $z_+$ and $\nu_-$ anions of charge number $-z_-$ is itself neutral, $\nu_+z_+=\nu_-z_-$, and the estimate says that the volume holds the two kinds of ion in that proportion. The ions are free in the sense of (30.64), where each counts alone, and bound in the sense that their numbers in a volume cannot be chosen independently. §30.6 uses both halves at once.

#### 6. What a resistance counts

*The argument is modern in its form.* §30.1 gave the conductivity of a solution of ions as a sum over species, each moving at a speed proportional to the field, (30.1), and for one electrolyte with split fraction $\alpha$, (30.3),

$$\Lambda=\alpha\,\mathsf F\,(\nu_+z_+u_++\nu_-z_-u_-),$$

where $u_+$ and $u_-$ are the mobilities, speed divided by field strength. Abbreviate $U=\nu_+z_+u_++\nu_-z_-u_-$. Let $U(c)$ be its value at concentration $c$ and $U_0$ its limit at extreme dilution. **Premises:** the split is complete in that limit, so $\Lambda_0=\mathsf F U_0$. Then

$$\frac{\Lambda(c)}{\Lambda_0}=\alpha(c)\,\frac{U(c)}{U_0}. \tag{30.68}$$

The ratio equals $\alpha$ when $U(c)=U_0$. It is sufficient that neither mobility changes between extreme dilution and $c$. With complete splitting at extreme dilution, this premise gives (30.62). It is no consequence of the laws of heat. Thermodynamics fixes equilibrium states, and a mobility is a property of motion. Arrhenius's condition that internal friction and other disturbances be negligible is a statement of this premise, without a measure of when it is met.

The two instruments also differ in what they can resolve. A thermometer counts every particle, the whole units included, so the split fraction is what remains after 1 is subtracted: $\alpha=(i-1)/(g-1)$. An error $\delta i$ gives $\delta\alpha=\delta i/(g-1)$. A resistance counts only the ions. For a substance that is split by one percent, $i$ is about 1.01, and an error of 5 percent in $i$ gives an error of 0.05 in a fraction of 0.01: the thermometer cannot then measure the split at all, while a conductivity known to 1 percent fixes $\alpha=0.01$ to about 0.0001, provided that $\Lambda_0$ is known and the mobilities do not change. For a weak electrolyte $\Lambda$ stays far below its limit at the concentrations that are measured, so that $\Lambda_0$ has to be built from other measurements; §30.5 returns to this.

#### 7. What an agreement would show

Suppose the two chains give the same $i$ for a substance. What has been shown? Each chain has a premise that can fail. One premise is common to both and is made here: the split fraction is the same in the two experiments. The freezing reading belongs to about 0 °C and the conductivity to 18 or 25 °C, and the two concentrations need not agree (§30.3). Let the true count differ from the ideal (30.61) by a factor $\varphi_{\rm os}$, because particles act on one another: $i_{\rm f}=[1+(g-1)\alpha]\,\varphi_{\rm os}$, the value that the thermometer gives. Let the ratio of mobility sums be $\beta=U(c)/U_0$, so that the resistance gives, by (30.62) and (30.61), $i_{\rm c}=1+(g-1)\,\alpha\beta$. Then

$$i_{\rm f}-i_{\rm c}=(\varphi_{\rm os}-1)\,[1+(g-1)\alpha]+(g-1)\,\alpha\,(1-\beta). \tag{30.69}$$

If $\varphi_{\rm os}=1$ and $\beta=1$, the difference vanishes. These conditions are sufficient. They are not necessary: the two terms have opposite signs when both $\varphi_{\rm os}$ and $\beta$ are below 1, and they can cancel.

Take numbers chosen for the purpose. Let a salt with $g=2$ be completely split, $\alpha=1$, and let interaction lower both the count and the mobilities: $\varphi_{\rm os}=0.93$ and $\beta=0.86$. Then

$$i_{\rm f}=2\times0.93=1.86,\qquad i_{\rm c}=1+0.86=1.86. \tag{30.70}$$

The two values are equal. A reader who trusts both premises concludes that 86 percent of the salt is split, and is wrong: all of it is. In general, for $\alpha=1$ and $g=2$, the columns agree when $\beta=2\varphi_{\rm os}-1$. So agreement of two numbers tests the pair of premises together with the splitting. It does not test one of them alone, and by itself it does not fix $\alpha$. *Later knowledge:* the theory that Debye and Hückel published in 1923, and Onsager's extension of its part on conductivity, give a salt that is completely split both a count below $g$ and a conductivity that falls with concentration.

What a comparison can do is rule out. A non-conductor with $i$ near 2 would contradict the joint hypothesis, and so would a salt that conducts like potassium chloride and has $i$ near 1. A table with salts of $g=2$, 3 and 4 also tests more than a single pair of numbers, because (30.61) gives each type a different slope $g-1$.

#### 8. Where each premise can break

The paper does not repeat most of the objections that it expects from chemists: they are mainly those brought against Clausius's hypothesis, “und welche ich früher als vollkommen unhaltbar darzustellen gesucht habe” (and which I have earlier tried to show to be wholly untenable).[^302-16] The reference is to the thesis, where one footnote answers the question why free potassium in solution does not decompose water (§30.1). Two premises of the count need a closer look. The paper names the one; the other is this book's addition.

**Association.** The paper states that its calculation assumed something without saying so: that the inactive molecules are single and not joined into larger complexes. It names the sign of a failure in advance. If molecules were joined, “würden natürlich die Ziffern der vorletzten Kolumne kleiner, als diejenigen der letzten Kolumne ausgefallen sein” (the figures of the next-to-last column, from freezing, would of course have come out smaller than those of the last, from conductivity).[^302-17] The algebra is short. Let a part $y$ of the whole units be bound in pairs that do not conduct. The $(1-\alpha)$ whole units per formula unit then make $(1-\alpha)(1-y/2)$ particles, and

$$i_{\rm f}=1+(g-1)\,\alpha-\frac{(1-\alpha)\,y}{2}, \tag{30.71}$$

while the conductivity, if mobilities stay constant, still gives $1+(g-1)\alpha$. Pairing can only lower the freezing value. The paper names a group of salts where it believes that this happens; §30.3 gives their numbers. It also answers the chemists who held that dissolved bodies are in general made of complexes: the separation of ions on dilution needs much work, so a complex may well fall apart in water too, and heat absorbed on dilution, which had been read as evidence for complexes, can be put down to activation.[^302-18] Neither answer is a measurement.

**One kind of split.** The formula assumes that a unit is split completely or not at all. Sulfuric acid offers a splitting in two stages: first into H⁺ and HSO₄⁻, then into two H⁺ and SO₄²⁻. Let a fraction $\alpha_1$ of the formula units have lost the first hydrogen ion, and of these a fraction $\alpha_2$ the second. Counting particles,

$$i=(1-\alpha_1)+2\alpha_1(1-\alpha_2)+3\alpha_1\alpha_2=1+\alpha_1+\alpha_1\alpha_2. \tag{30.72}$$

The formula $i=1+2\alpha$ of (30.61) with $g=3$ reproduces this count if $\alpha=\alpha_1(1+\alpha_2)/2$. Now the conductivity. With mobilities $u_{\rm H}$, $u_{\rm A}$ of HSO₄⁻ and $u_{\rm B}$ of SO₄²⁻, each independent of concentration, and completion of both stages at extreme dilution,

$$\frac{\Lambda}{\Lambda_0}=\alpha_1\left[(1-\alpha_2)\,\frac{u_{\rm H}+u_{\rm A}}{2u_{\rm H}+2u_{\rm B}}+\alpha_2\right]. \tag{30.73}$$

(30.73) equals $\alpha_1(1+\alpha_2)/2$ for every $\alpha_1>0$ and every $\alpha_2<1$ only if the bracket's first ratio is 1/2, that is, only if $u_{\rm A}=u_{\rm B}$. Nothing in the premises makes these two mobilities equal, and a substance with two stages can then give two different values of $i$ with every other premise met. An intermediate ion can thus part the two columns even where no forces between ions act.

The paper's formula has a single $k$ for each substance and does not take up this case. The objections that it expects are about whether the split happens at all. The two premises above are about whether the count of its products is the one assumed.

### Consequence

The paper states its assumptions as two.[^302-19]

> “1) Dass van't Hoffs Gesetz nicht nur für die Mehrzahl, sondern für alle Körper gültig ist, auch für diejenigen, die früher als Ausnahmen betrachtet worden sind (Elektrolyte in wässeriger Lösung). 2) Dass jeder Elektrolyt (in wässeriger Lösung) teils aus (in elektrolytischer und chemischer Beziehung) aktiven, teils aus inaktiven Molekülen besteht, welche letztere jedoch bei Verdünnung sich in aktive umsetzen, so dass in unendlich verdünnten Lösungen nur aktive Moleküle vorkommen.”

(“1) That van 't Hoff's law holds not only for most but for all bodies, also for those formerly regarded as exceptions (electrolytes in aqueous solution). 2) That every electrolyte in aqueous solution consists partly of molecules that are active, electrolytically and chemically, and partly of inactive ones, which however turn into active ones on dilution, so that in infinitely dilute solutions only active molecules occur”, this book's translation.) The first turns an exception into the test. The second is the hypothesis. Neither contains (30.62); that identification was made in the calculation.

Of equation (1), here (30.61), the paper says that it gives a connection between $i$ and $\alpha$, “welche Grössen die Hauptrollen in den beiden in der letzten Zeit von van't Hoff und von mir entwickelten chemischen Theorien spielen” (the two quantities that play the chief parts in the two chemical theories developed of late by van 't Hoff and by me). It also points to a use for chemists: if van 't Hoff's law holds generally, one has “ein ausserordentlich bequemes Mittel, das Molekulargewicht jedes in einer Flüssigkeit löslichen Körpers zu bestimmen” (an extraordinarily convenient means of determining the molecular weight of every body soluble in a liquid), a means that, as a footnote says, had already been used.[^302-20]

Van 't Hoff had by then announced in print that a conductivity test remained to be made, in the paper issued in October (§29.8). Arrhenius's paper of December carried out that test for many substances at once. The question is now one that numbers can answer. How well do the two counts agree, and where do they fail? §30.3 opens the table.

## 30.3 Stockholm, June to November 1887. Ninety substances

### Situation

On 27 December 1887 the double number of the *Zeitschrift für physikalische Chemie* that closed its first volume was issued in Leipzig. It carried Arrhenius's paper on dissociation, taken from the proceedings of the Stockholm Academy, with a table on three of its pages.[^303-1] The table lists substances dissolved in water, in four classes: non-conductors, bases, acids and salts. For each it gives a fraction $\alpha$ and two values of $i$, one from the lowering of the freezing point and one from $\alpha$ by (30.61). The paper names no measurement of its author among the sources of either column. The freezing points were Raoult's, apart from three taken from older work of Rüdorff. The conductivities were Kohlrausch's and Ostwald's, with a few of Grotrian and of Klein.[^303-2]

The relations (30.61) and (30.62) and their premises are those of §30.2. What remains is to ask of the numbers how close the two columns come, how close they should come, where they do not, and whether something simpler would do as well.

### Work

#### 1. What the two columns were computed from

The paper states the concentration to which its numbers refer. All of them, it says, are computed on the assumption that 1 g of the substance is dissolved in 1 liter of water, “wie thatsächlich in den Versuchen von Raoult” (as was in fact done in Raoult's experiments).[^303-3] Raoult's tables say otherwise. Their coefficient of lowering is referred to 1 g of substance in 100 g of water, and the molecular lowering is that coefficient times the molecular weight. For 55 substances of the table the lowering printed in Raoult's memoirs, divided by 18.5, was compared with the freezing column. It gives the printed $i$ to the last figure in 54; the other is potassium nitrate, where the difference is one of rounding.[^303-4] So the freezing column is Raoult's molecular lowering, per 100 g of water, divided by 18.5.

The fraction $\alpha$ can be tested in the same way. For 20 electrolytes of the table Kohlrausch's table of 1885 gives the conductivity divided by the concentration at a series of concentrations. Take as $\Lambda_0$ the largest value in each column, interpolate to the concentration in question, and form the ratio.[^303-5] Five examples:

| Substance | $\alpha$ printed | ratio at 10 g per liter | ratio at 1 g per liter |
|---|---|---|---|
| HCl | 0.90 | 0.90 | 0.98 |
| KCl | 0.86 | 0.85 | 0.93 |
| NaCl | 0.82 | 0.81 | 0.91 |
| K₂SO₄ | 0.67 | 0.69 | 0.85 |
| MgSO₄ | 0.40 | 0.41 | 0.62 |

Over the 20 substances the mean distance between the printed $\alpha$ and the ratio is 0.013 at 10 g per liter and 0.134 at 1 g per liter. The column fits about 1 g in 100 cm³. The statement of 1 g in 1 liter is out by a factor of 10, as was the statement about one gram-molecule in a liter (§30.2). Both slips are in the description. The freezing column, as shown above, fits 1 g in 100 g of water. *A check with later dissociation constants*, which were not available to the computation, points the same way for acetic acid: they give $\alpha=0.032$ at 1 g per liter and 0.010 at 10 g per liter, and the table prints 0.01.

This matters for what is being compared. Equal weights are not equal numbers of molecules. One gram in 100 g of water is 0.27 mol/kg of hydrogen chloride, 0.13 of potassium chloride, 0.057 of potassium sulfate and 0.029 of cane sugar, so the substances stand in the table at molalities that differ by a factor of 9 among these four. The concentrations of Raoult's experiments were not the 1 g that the paper states. In June 1888 the author wrote that Raoult had used very different amounts, from 0.816 g per 100 cm³ (lithium hydroxide) to 16.2 g (zinc sulfate), and had computed from them the lowering for one-percent solutions by Blagden's law of proportionality, which the salts do not obey.[^303-22] The two values of $i$ in a row therefore need not refer to the same concentration.

The temperatures differ too, and the paper says so. The freezing values hold very slightly below 0 °C. The conductivity values for acids and bases, from Ostwald, hold at 25 °C, and the others at 18 °C. This is named as a circumstance that lessens the comparability of the last two columns, “wenn auch nicht in besonders hohem Grade” (though not to any particularly high degree).[^303-6]

On completeness the paper says that the table lists, “der Vollständigkeit halber” (for the sake of completeness), all bodies for which a reasonably secure computation of $i$ by both methods had been possible. Where conductivities were lacking, for cupric chloride and tetramethylammonium hydroxide, those of a close relative were used, zinc chloride and tetraethylammonium hydroxide.[^303-7]

#### 2. The table

<figure id="fig30-9" class="fig gallery">
<a href="img/zpc-1887-p634-table.jpg"><img src="img/zpc-1887-p634-table.jpg" alt="Page 634, the first page of the table: non-conductors, bases and acids, with the split fraction and both values of i." width="1455" height="1900"></a>
<figcaption><strong>Fig. 30.9.</strong> Page 634, the first page of the table: non-conductors, bases and acids, with the split fraction and both values of $i$. <a href="https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1">Internet Archive, sim_zeitschrift_physikalische_chemie_1887_1</a></figcaption>
</figure>

The figures below are those of the print, read on the page images.[^303-1] The names are put into English. The print writes J for iodine and Fl for fluorine; the modern signs are used. $g$ is the number of ions per formula unit, the paper's $k$. The print has no column for it. Where $\alpha$ is above zero, $g$ follows from the printed conductivity value. For the four electrolyte rows with $\alpha=0.00$ (boric acid, hydrocyanic acid, hydrogen sulfide, aniline) it is this book's assignment. Where the print has a dash, this table has one. In the columns, “freezing” is $t/18.5$ and “conductivity” is $1+(g-1)\alpha$.

**Non-conductors**

| Substance | Formula | $g$ | $\alpha$ | freezing | conductivity |
|---|---|---|---|---|---|
| methyl alcohol | CH₃OH | 1 | 0.00 | 0.94 | 1.00 |
| ethyl alcohol | C₂H₅OH | 1 | 0.00 | 0.94 | 1.00 |
| butyl alcohol | C₄H₉OH | 1 | 0.00 | 0.93 | 1.00 |
| glycerin | C₃H₅(OH)₃ | 1 | 0.00 | 0.92 | 1.00 |
| mannitol | C₆H₁₄O₆ | 1 | 0.00 | 0.97 | 1.00 |
| invert sugar | C₆H₁₂O₆ | 1 | 0.00 | 1.04 | 1.00 |
| cane sugar | C₁₂H₂₂O₁₁ | 1 | 0.00 | 1.00 | 1.00 |
| phenol | C₆H₅OH | 1 | 0.00 | 0.84 | 1.00 |
| acetone | C₃H₆O | 1 | 0.00 | 0.92 | 1.00 |
| ethyl ether | (C₂H₅)₂O | 1 | 0.00 | 0.90 | 1.00 |
| ethyl acetate | C₄H₈O₂ | 1 | 0.00 | 0.96 | 1.00 |
| acetamide | C₂H₃ONH₂ | 1 | 0.00 | 0.96 | 1.00 |

**Bases**

| Substance | Formula | $g$ | $\alpha$ | freezing | conductivity |
|---|---|---|---|---|---|
| barium hydroxide | Ba(OH)₂ | 3 | 0.84 | 2.69 | 2.67 |
| strontium hydroxide | Sr(OH)₂ | 3 | 0.86 | 2.61 | 2.72 |
| calcium hydroxide | Ca(OH)₂ | 3 | 0.80 | 2.59 | 2.59 |
| lithium hydroxide | LiOH | 2 | 0.83 | 2.02 | 1.83 |
| sodium hydroxide | NaOH | 2 | 0.88 | 1.96 | 1.88 |
| potassium hydroxide | KOH | 2 | 0.93 | 1.91 | 1.93 |
| thallium hydroxide | TlOH | 2 | 0.90 | 1.79 | 1.90 |
| tetramethylammonium hydroxide | (CH₃)₄NOH | 2 | — | 1.99 | — |
| tetraethylammonium hydroxide | (C₂H₅)₄NOH | 2 | 0.92 | — | 1.92 |
| ammonia | NH₃ | 2 | 0.01 | 1.03 | 1.01 |
| methylamine | CH₃NH₂ | 2 | 0.03 | 1.00 | 1.03 |
| trimethylamine | (CH₃)₃N | 2 | 0.03 | 1.09 | 1.03 |
| ethylamine | C₂H₅NH₂ | 2 | 0.04 | 1.00 | 1.04 |
| propylamine | C₃H₇NH₂ | 2 | 0.04 | 1.00 | 1.04 |
| aniline | C₆H₅NH₂ | 2 | 0.00 | 0.83 | 1.00 |

**Acids**

| Substance | Formula | $g$ | $\alpha$ | freezing | conductivity |
|---|---|---|---|---|---|
| hydrogen chloride | HCl | 2 | 0.90 | 1.98 | 1.90 |
| hydrogen bromide | HBr | 2 | 0.94 | 2.03 | 1.94 |
| hydrogen iodide | HI | 2 | 0.96 | 2.03 | 1.96 |
| fluorosilicic acid | H₂SiF₆ | 2 | 0.75 | 2.46 | 1.75 |
| nitric acid | HNO₃ | 2 | 0.92 | 1.94 | 1.92 |
| chloric acid | HClO₃ | 2 | 0.91 | 1.97 | 1.91 |
| perchloric acid | HClO₄ | 2 | 0.94 | 2.09 | 1.94 |
| sulfuric acid | H₂SO₄ | 3 | 0.60 | 2.06 | 2.19 |
| selenic acid | H₂SeO₄ | 3 | 0.66 | 2.10 | 2.31 |
| phosphoric acid | H₃PO₄ | 4 | 0.08 | 2.32 | 1.24 |
| sulfurous acid | H₂SO₃ | 3 | 0.14 | 1.03 | 1.28 |
| hydrogen sulfide | H₂S | 3 | 0.00 | 1.04 | 1.00 |
| iodic acid | HIO₃ | 2 | 0.73 | 1.30 | 1.73 |
| phosphorous acid | P(OH)₃ | 2 | 0.46 | 1.29 | 1.46 |
| boric acid | B(OH)₃ | 1 | 0.00 | 1.11 | 1.00 |
| hydrogen cyanide | HCN | 2 | 0.00 | 1.05 | 1.00 |
| formic acid | HCOOH | 2 | 0.03 | 1.04 | 1.03 |
| acetic acid | CH₃COOH | 2 | 0.01 | 1.03 | 1.01 |
| butyric acid | C₃H₇COOH | 2 | 0.01 | 1.01 | 1.01 |
| oxalic acid | (COOH)₂ | 3 | 0.25 | 1.25 | 1.49 |
| tartaric acid | C₄H₆O₆ | 3 | 0.06 | 1.05 | 1.11 |
| malic acid | C₄H₆O₅ | 3 | 0.04 | 1.08 | 1.07 |
| lactic acid | C₃H₆O₃ | 2 | 0.03 | 1.01 | 1.03 |

**Salts**

| Substance | Formula | $g$ | $\alpha$ | freezing | conductivity |
|---|---|---|---|---|---|
| potassium chloride | KCl | 2 | 0.86 | 1.82 | 1.86 |
| sodium chloride | NaCl | 2 | 0.82 | 1.90 | 1.82 |
| lithium chloride | LiCl | 2 | 0.75 | 1.99 | 1.75 |
| ammonium chloride | NH₄Cl | 2 | 0.84 | 1.88 | 1.84 |
| potassium iodide | KI | 2 | 0.92 | 1.90 | 1.92 |
| potassium bromide | KBr | 2 | 0.92 | 1.90 | 1.92 |
| potassium cyanide | KCN | 2 | 0.88 | 1.74 | 1.88 |
| potassium nitrate | KNO₃ | 2 | 0.81 | 1.67 | 1.81 |
| sodium nitrate | NaNO₃ | 2 | 0.82 | 1.82 | 1.82 |
| ammonium nitrate | NH₄NO₃ | 2 | 0.81 | 1.73 | 1.81 |
| potassium acetate | KC₂H₃O₂ | 2 | 0.83 | 1.86 | 1.83 |
| sodium acetate | NaC₂H₃O₂ | 2 | 0.79 | 1.73 | 1.79 |
| potassium formate | KCHO₂ | 2 | 0.83 | 1.90 | 1.83 |
| silver nitrate | AgNO₃ | 2 | 0.86 | 1.60 | 1.86 |
| potassium chlorate | KClO₃ | 2 | 0.83 | 1.78 | 1.83 |
| potassium carbonate | K₂CO₃ | 3 | 0.69 | 2.26 | 2.38 |
| sodium carbonate | Na₂CO₃ | 3 | 0.61 | 2.18 | 2.22 |
| potassium sulfate | K₂SO₄ | 3 | 0.67 | 2.11 | 2.33 |
| sodium sulfate | Na₂SO₄ | 3 | 0.62 | 1.91 | 2.24 |
| ammonium sulfate | (NH₄)₂SO₄ | 3 | 0.59 | 2.00 | 2.17 |
| potassium oxalate | K₂C₂O₄ | 3 | 0.66 | 2.43 | 2.32 |
| barium chloride | BaCl₂ | 3 | 0.77 | 2.63 | 2.54 |
| strontium chloride | SrCl₂ | 3 | 0.75 | 2.76 | 2.50 |
| calcium chloride | CaCl₂ | 3 | 0.75 | 2.70 | 2.50 |
| cupric chloride | CuCl₂ | 3 | — | 2.58 | — |
| zinc chloride | ZnCl₂ | 3 | 0.70 | — | 2.40 |
| barium nitrate | Ba(NO₃)₂ | 3 | 0.57 | 2.19 | 2.13 |
| strontium nitrate | Sr(NO₃)₂ | 3 | 0.62 | 2.23 | 2.23 |
| calcium nitrate | Ca(NO₃)₂ | 3 | 0.67 | 2.02 | 2.33 |
| lead nitrate | Pb(NO₃)₂ | 3 | 0.54 | 2.02 | 2.08 |
| magnesium sulfate | MgSO₄ | 2 | 0.40 | 1.04 | 1.40 |
| ferrous sulfate | FeSO₄ | 2 | 0.35 | 1.00 | 1.35 |
| copper sulfate | CuSO₄ | 2 | 0.35 | 0.97 | 1.35 |
| zinc sulfate | ZnSO₄ | 2 | 0.38 | 0.98 | 1.38 |
| copper acetate | Cu(C₂H₃O₂)₂ | 3 | 0.33 | 1.68 | 1.66 |
| magnesium chloride | MgCl₂ | 3 | 0.70 | 2.64 | 2.40 |
| mercuric chloride | HgCl₂ | 3 | 0.03 | 1.11 | 1.05 |
| cadmium iodide | CdI₂ | 3 | 0.28 | 0.94 | 1.56 |
| cadmium nitrate | Cd(NO₃)₂ | 3 | 0.73 | 2.32 | 2.46 |
| cadmium sulfate | CdSO₄ | 2 | 0.35 | 0.75 | 1.35 |

Twelve non-conductors, 15 bases, 23 acids and 40 salts make 90 rows. In 86 of them both values of $i$ are given.

#### 3. How close the columns come

<figure id="fig30-10" class="fig drawn">
<a href="fig/two-columns.svg"><img src="fig/two-columns.svg" alt="Scatter plot of i from freezing points against i from conductivity for 86 substances, with the line on which the two values are equal. Most points lie near the line; phosphoric acid and hydrofluosilicic acid lie far above it." width="600" height="700"></a>
<figcaption><strong>Fig. 30.10.</strong> Modern reconstruction. The two columns of 1887 for the 86 substances that have both values, out of 90 listed. On the line the two methods agree. No uncertainties are printed. </figcaption>
</figure>

The paper's own judgment is that a comparison shows “ein besonders stark ausgeprägter Parallelismus” (a particularly strongly marked parallelism) between the last two columns, and that this shows afterwards that the assumptions of the calculation are in the main correct.[^303-8] A parallelism can be measured. Let $d=i_{\rm f}-i_{\rm c}$, freezing minus conductivity. The following is this book's count over the 86 rows.

| Class | rows | mean $d$ | mean $\lvert d\rvert$ | mean $\lvert d\rvert/i_{\rm c}$ | above 5% | above 10% | above 15% |
|---|---|---|---|---|---|---|---|
| non-conductors | 12 | −0.057 | 0.063 | 6.3% | 7 | 1 | 1 |
| bases | 13 | −0.012 | 0.068 | 4.7% | 4 | 2 | 1 |
| acids | 23 | +0.043 | 0.174 | 11.8% | 11 | 7 | 5 |
| salts | 38 | −0.090 | 0.169 | 9.7% | 20 | 11 | 6 |
| all | 86 | −0.038 | 0.140 | 9.0% | 42 | 21 | 13 |

The last three columns count the rows in which $\lvert d\rvert$ exceeds the stated share of $i_{\rm c}$; a row exactly at the share is not counted. The correlation coefficient of the two columns over all rows is 0.926.

To judge these figures an expected scatter is needed. The paper estimates its own errors. Values of $i$ computed from Ostwald's $\alpha$, it says, should not be wrong by more than 5 percent. Those from Kohlrausch are somewhat less certain, mainly because the limiting conductivity is hard to compute accurately, and those from Grotrian's and Klein's data may in unfavorable cases be wrong by 10 to 15 percent. For Raoult's figures errors of 5 percent, or somewhat more, are “nicht unwahrscheinlich” (not improbable).[^303-9] If the two errors are independent and each is 5 percent, their difference has a spread of

$$\sigma_d=\sqrt{\sigma_{\rm f}^2+\sigma_{\rm c}^2}\approx7\%. \tag{30.121}$$

The estimates are limits or guesses rather than standard deviations, and the paper does not say which row's $\alpha$ came from which author, so (30.121) is a yardstick and no statistical test. Against it, 32 of the 86 rows lie beyond 7 percent. If the two figures of 5 percent are limits, the difference cannot much exceed 10 percent, and 21 rows exceed it. If they are spreads of normal errors (a premise of this check), about 4 rows should lie beyond 14 percent, and 14 do. On either reading, errors of the stated size in Ostwald's and Raoult's figures do not account for the whole of the disagreement. The larger errors that the paper allows for a few conductivity data could account for a few rows.

The non-conductors give a second yardstick, from inside the table. For them $\alpha=0$ and $g=1$, so the theory contains no adjustable quantity and the conductivity column is exactly 1. Any departure of the freezing column is the error of that column, of the number 18.5, or of the ideal solution. The twelve values run from 0.84 to 1.04 with a mean of 0.943. Phenol, at 0.84, is 16 percent low. A departure of 10 percent in a salt row is therefore not by itself evidence about ions.

One small feature comes from rounding. In 13 rows with $g=3$ the printed conductivity value differs by 0.01 from $1+2\alpha$ computed from the printed $\alpha$. Barium hydroxide has $\alpha=0.84$, hence 2.68, against 2.67 printed. In all 13 the printed value is the lower one. Each is within what a rounding of $\alpha$ to two places allows, which is consistent with $i$ having been computed before $\alpha$ was rounded.

#### 4. What the conductivity adds

A correlation of 0.93 looks strong and is partly built in. Rows with $g=1$ have both values near 1, and rows with $g=3$ lie higher than rows with $g=2$; a column that knew the type of each substance and nothing else would already correlate with the freezing column. Three comparisons separate the type from the measurement.

First, within one type. For the 44 electrolyte rows with $g=2$ the correlation of the two columns is 0.896; for the 28 with $g=3$ it is 0.951.

Second, against the two extreme assumptions, over the 74 rows of bases, acids and salts with both values, called electrolyte rows here:

| Prediction of the freezing value | mean $\lvert i_{\rm f}-{\rm prediction}\rvert$ |
|---|---|
| no splitting, $i=1$ | 0.729 |
| complete splitting, $i=g$ | 0.697 |
| $i=1+(g-1)\alpha$, $\alpha$ from conductivity | 0.153 |

Third, against an average fraction. Give each row, in place of its own $\alpha$, the mean $\alpha$ of the other rows of the same class and the same $g$. For the 72 rows where this can be done, the mean distance from the freezing value is 0.392, against 0.141 with each substance's own $\alpha$. The measurement on the individual substance reduces the error to 36 percent of what the best guess from its class gives. Leaving out the four rows whose $g$ is assigned moves these figures little: 0.677 for complete splitting, 0.765 for none, 0.156 for the fraction; correlations of 0.887 and 0.947; and 0.389 against 0.143 for the class average.

The third comparison isolates what the individual measurement contributes. A number obtained from the electrical resistance of one solution predicts, substance by substance, part of what a thermometer reads in another. Acetic acid and hydrogen chloride are both acids with $g=2$; the conductivities put one at 1.01 and the other at 1.90, and the freezing points give 1.03 and 1.98. §30.2 showed what such agreement cannot do: it tests the count together with the constancy of the mobilities, not either alone.

#### 5. Rows beyond the bounds

(30.61) confines $i$ to the interval from 1 to $g$. Among the 74 rows of bases, acids and salts the freezing column leaves it in ten, not counting boric acid, whose $g$ is this book's assignment. Five lie above $g$: hydrogen bromide and iodide at 2.03, perchloric acid at 2.09, lithium hydroxide at 2.02, and fluorosilicic acid at 2.46. Five lie below 1: aniline at 0.83, copper sulfate at 0.97, zinc sulfate at 0.98, cadmium iodide at 0.94 and cadmium sulfate at 0.75. Six of the ten lie within the stated 5 percent of the bound: hydrogen bromide, hydrogen iodide, perchloric acid and lithium hydroxide above it, and copper sulfate and zinc sulfate below it. Fluorosilicic acid, aniline, cadmium iodide and cadmium sulfate lie farther out. The bound for fluorosilicic acid rests on the paper's two ions; with the three of H₂SiF₆ the row lies inside it. Boric acid, at 1.11, lies above the bound for the assigned $g=1$; with a larger $g$ it would lie inside.

The paper names the four low salts, with magnesium and ferrous sulfate, as exceptions, and explains them by inactive molecules joined to one another, citing Hittorf's transport numbers as evidence of such complexes.[^303-10] §30.2 showed that joining whole units in pairs lowers the freezing value, (30.71). The table now allows a question about size that the paper did not put. Let the unsplit part, $1-\alpha$ per formula unit, be gathered into uncharged aggregates of $s$ units each, which do not conduct. The split part gives $g\alpha$ particles and the aggregates $(1-\alpha)/s$, so that

$$i=g\,\alpha+\frac{1-\alpha}{s}, \qquad s=\frac{1-\alpha}{i_{\rm f}-g\,\alpha}. \tag{30.122}$$

**Premises:** $\alpha$ is the split fraction as the conductivity gives it, all aggregates have one size, and they behave as ideal particles. With $s=1$, (30.122) is (30.61). With $s=2$ it is (30.71) at $y=1$, every unsplit unit paired.

| Salt | $\alpha$ | $i$ if all unsplit units are paired | $i_{\rm f}$ | $s$ required |
|---|---|---|---|---|
| FeSO₄ | 0.35 | 1.025 | 1.00 | 2.2 |
| CuSO₄ | 0.35 | 1.025 | 0.97 | 2.4 |
| MgSO₄ | 0.40 | 1.100 | 1.04 | 2.5 |
| ZnSO₄ | 0.38 | 1.070 | 0.98 | 2.8 |
| CdI₂ | 0.28 | 1.200 | 0.94 | 7.2 |
| CdSO₄ | 0.35 | 1.025 | 0.75 | 13 |

On the printed figures pairing is enough in none of the six. The denominator $i_{\rm f}-g\,\alpha$ is small, between 0.22 and 0.30 in the four lighter sulfates, so the error of 5 percent that the paper allows Raoult moves $s$ widely: ferrous sulfate 1.9 to 2.6, copper sulfate 2.0 to 2.9, magnesium sulfate 2.0 to 3.2, zinc sulfate 2.3 to 3.6, cadmium iodide 4.9 to 14, cadmium sulfate 7 to 52. Within that error pairs could serve for ferrous sulfate, and they miss narrowly for copper and magnesium sulfate. Groups clearly larger than pairs are needed for zinc sulfate and the two cadmium salts. The last figure rests on a weak datum: the freezing values of the three cadmium rows are the ones taken from Rüdorff, who, the paper remarks, used very large quantities of the substances, so that these figures cannot claim much accuracy.[^303-9] The four other sulfates rest on Raoult's numbers. For them either the complexes are larger than a double molecule, or $\alpha$ at the concentration of the freezing experiment is not the value printed. In a memoir dated June 1888 the author set out new freezing points (§30.5). For magnesium, zinc, copper and cadmium sulfate the departures from theory that Raoult's figures gave, 26 to 44 percent, became 1 to 17 percent at the two greatest dilutions of the new runs.[^303-23] The sizes in the table above describe the figures of 1887.

The pairs could also be charged, or formed from an ion and a molecule. Then they would conduct, and (30.122) would not apply. The paper does not specify.

#### 6. The other exceptions, named and unnamed

One large difference is set aside before the comparison is judged. For fluorosilicic acid the freezing value is 2.46 and the conductivity value 1.75. Ostwald, the paper says, had shown that this acid in all probability “in Wasserlösung teilweise in 6HFl und SiO₂ zerfällt” (breaks up partly into 6HF and SiO₂ in aqueous solution), which would explain Raoult's large value.[^303-6] In full, with water, the reaction is H₂SiF₆ + 2 H₂O → 6 HF + SiO₂. One formula unit gives six molecules of HF, and SiO₂ besides if that stays dissolved, so a partial decomposition of this kind can raise $i$ to 2.46 with room to spare. It is a second reaction that the count of (30.61) did not include.

The sign of the other differences is informative. Joining units lowers the freezing value below the conductivity value. Among the salts it lies below in 23 rows, above in 13, and the two are equal in 2. The 13 cannot come from association into uncharged aggregates that do not conduct. The largest among them are chlorides:

| Substance | $i_{\rm f}$ | $i_{\rm c}$ | $\alpha$ from freezing | $\alpha$ printed |
|---|---|---|---|---|
| LiCl | 1.99 | 1.75 | 0.99 | 0.75 |
| MgCl₂ | 2.64 | 2.40 | 0.82 | 0.70 |
| SrCl₂ | 2.76 | 2.50 | 0.88 | 0.75 |
| CaCl₂ | 2.70 | 2.50 | 0.85 | 0.75 |

If the freezing values are taken as right, the count as ideal, and the split fraction as the same at the temperature and concentration of both experiments, the printed $\alpha$ is too small, and by (30.68) the sum of mobilities at the working concentration is between 0.76 and 0.88 of its limiting value in these four salts. The premise that would then fail is the one in (30.62). No discussion of these four rows was found in the paper. *Later knowledge:* the mobilities of ions do fall with rising concentration, through the forces between the ions, in the theory that Onsager built on that of Debye and Hückel in the 1920s.

The row with the largest difference in the whole table is phosphoric acid: $i_{\rm f}=2.32$, $i_{\rm c}=1.24$. With $g=4$ the freezing value would ask for $\alpha=0.44$ where the conductivity gives 0.08. No explanation of this row was found in the paper. In June 1888 the author put it down to a wrong determination of the content in Raoult's experiment; the departure was then 87 percent with Raoult's figure and 5 and 1 percent with new ones.[^303-23] *A check with later knowledge*, this book's, agrees: a first dissociation constant of about $7\times10^{-3}$ at 25 °C gives $i\approx1.23$ at 10 g per liter.

#### 7. A rival rule: constants for the ions

A comparison of one hypothesis with no other can mislead. Raoult had a separate rule for the same lowerings. The molecular lowering of a salt, Raoult found, is the sum of a contribution from each of its ions, and the contribution depends only on the sign and the valence: 20 for a univalent negative ion, 11 for a divalent negative one, 15 for a univalent positive one and 8 for a positive ion of two or more valences.[^303-11] In symbols, with $\tau_+$ and $\tau_-$ the two contributions,

$$t_{\rm R}=\nu_+\tau_++\nu_-\tau_-. \tag{30.123}$$

Arrhenius's prediction of the same quantity is

$$t_{\rm A}=18.5\,[1+(g-1)\alpha]. \tag{30.124}$$

The first has four constants, chosen to fit freezing data. The second has one constant, fixed by cane sugar, and one number for each substance, taken from a measurement of another kind. The sum can be applied to any substance whose ions can be placed by sign and valence; placing those that the list covers only by “etc.” is this book's reading. The first set below holds 44 bases, strong acids and salts for which this book has both a lowering reported by Raoult and a value of $\alpha$. Weak acids are left out of it, because the paper offers them as failures of the sum, and their omission favors the sum; the last line adds eight of them. This book's computation of the departures from the observed values, in degrees of molecular lowering:

| Set | rows | (30.124), mean | (30.124), root mean square | (30.123), mean | (30.123), root mean square |
|---|---|---|---|---|---|
| all | 44 | 2.4 | 3.1 | 3.4 | 6.0 |
| without the five below | 39 | 2.1 | 2.7 | 2.6 | 3.7 |
| MgSO₄, ZnSO₄, CuSO₄, copper acetate, HgCl₂ | 5 | 4.5 | 5.5 | 9.3 | 14.5 |
| the 44 with eight weak acids | 52 | 2.7 | 3.7 | 5.1 | 8.3 |

The rule with $\alpha$ is closer over the whole set and over the 39. It is not closer in most single rows of the 44: it wins in 22. With the eight weak acids it wins in 29 of 52. For the three sulfates Raoult's sum, 19, is within 1.2 degrees of the observed values, while (30.124) gives 25.9 for magnesium sulfate against 19.2 observed. For mercuric chloride and copper acetate the order is the reverse, and by a large margin: 19.4 and 30.7 from the conductivity, 20.5 and 31.1 observed, 48 from the sum of ions.

So, in this book's judgment, closeness of fit to strongly split salts does not decide between the two. What decides is the behavior where they part, and the origin of the numbers. A sum of constant ionic contributions is what (30.124) reduces to when $\alpha=1$, with every ion contributing 18.5. Arrhenius makes this point in a footnote: Raoult, by giving smaller values to the ions of the less dissociated salts, has forced these bodies “künstlich” (artificially) into a general law of additivity, and the trick works because salts are in general less dissociated the higher the valence of their ions.[^303-12] The paper then prints eight substances for which Raoult's sum fails:

| Substance | computed by the sum | found | Substance | computed by the sum | found |
|---|---|---|---|---|---|
| weak acids | 35 | 19 | lead acetate | 48 | 22.2 |
| copper acetate | 48 | 31.1 | aluminum acetate | 128 | 84.0 |
| potassium antimonyl tartrate | 41 | 18.4 | ferric acetate | 128 | 58.1 |
| mercuric chloride | 48 | 20.4 | platinum chloride | 88 | 29.0 |

For the substances of the first column of names, the paper says, conductivity shows that they are very little dissociated; the others are closely related, so that the same may be supposed, though they had not been examined electrically.[^303-13] On the view of the paper none of them is an exception: they obey “ganz denselben Gesetzen” (entirely the same laws) as the bodies formerly taken to be normal. (Mercuric chloride stands here with 20.4; its row in the large table, 1.11, corresponds to 20.5.)

#### 8. Properties that add up

The last third of the paper argues from a different kind of fact.[^303-14] If a salt is completely split, and each ion behaves independently of the others present, then a property $P$ of a dilute solution containing $n$ formula units of salt is the value $P_w$ for water plus a term for each ion,

$$P-P_w=n\,(\nu_+\pi_++\nu_-\pi_-), \tag{30.125}$$

with $\pi_j$ a constant of ion $j$. Then for four salts that share their ions in pairs the constants cancel:

$$P({\rm KCl})-P({\rm NaCl})=P({\rm KNO_3})-P({\rm NaNO_3}).$$

Now allow a fraction $1-\alpha_s$ of salt $s$ to remain unsplit, with its own contribution $\pi_s$, and write $\delta_s=\pi_s-\nu_+\pi_+-\nu_-\pi_-$ for the change that joining the ions makes. Then $P-P_w=n[\nu_+\pi_++\nu_-\pi_-+(1-\alpha_s)\delta_s]$, and the two sides of the cross-difference differ by

$$D=n\,[(1-\alpha_1)\delta_1-(1-\alpha_2)\delta_2-(1-\alpha_3)\delta_3+(1-\alpha_4)\delta_4], \tag{30.126}$$

for salts numbered in the order written above. $D$ vanishes if the salts are completely split. It also vanishes if joining changes the property very little ($\delta_s\approx0$), or if the four products cancel. Each of the three is sufficient. An observed cross-difference of zero therefore does not show that the salts are split. The paper grants that the splitting is never complete at the dilutions studied, but holds that for salts that are 80 or 90 percent split the error of assuming completeness is not large.[^303-14] The third of the three cases it states itself, for the heats below.

**Heat of neutralization.** The paper's table of heats, from Thomsen and Berthelot, gives for each base and acid the heat released in dilute solution, and in brackets the difference from the chloride. The print gives no unit; the figures are those of kilocalories per equivalent, 13.7 corresponding to 57.3 kJ.[^303-15]

| Base | HCl, HBr, HI | HNO₃ | acetic | formic | ½ oxalic | ½ H₂SO₄ | ½ H₂S | HCN | ½ CO₂ |
|---|---|---|---|---|---|---|---|---|---|
| NaOH | 13.7 | 13.7 (0.0) | 13.3 (−0.4) | 13.4 (−0.3) | 14.3 (+0.6) | 15.8 (+2.1) | 3.8 (−9.9) | 2.9 (−10.8) | 10.2 (−3.5) |
| KOH | 13.7 | 13.8 (+0.1) | 13.3 (−0.4) | 13.4 (−0.3) | 14.3 (+0.6) | 15.7 (+2.0) | 3.8 (−9.9) | 3.0 (−10.7) | 10.1 (−3.6) |
| NH₃ | 12.4 | 12.5 (+0.1) | 12.0 (−0.4) | 11.9 (−0.5) | 12.7 (+0.3) | 14.5 (+2.0) | 3.1 (−9.3) | 1.3 (−11.1) | 5.3 (−7.1) |
| ½ Ca(OH)₂ | 14.0 | 13.9 (−0.1) | 13.4 (−0.6) | 13.5 (−0.5) | — | — | 3.9 (−10.1) | — | — |
| ½ Ba(OH)₂ | 13.8 | 13.9 (+0.1) | 13.4 (−0.4) | 13.5 (−0.3) | — | — | — | — | — |
| ½ Sr(OH)₂ | 14.1 | 13.9 (−0.2) | 13.3 (−0.8) | 13.5 (−0.6) | — | — | — | — | — |

The print has “KON” for potassium hydroxide, a misprint. Of the 34 bracketed differences 33 agree with the printed heats; for ammonia with sulfuric acid the difference is 2.1 where 2.0 is printed, by rounding or slip.

*A modern form of the argument* shows what the table can tell. Take a univalent acid and base, and make a cycle: split the unsplit part of each reactant, let hydrogen and hydroxyl ions form water, and let part of the salt's ions rejoin. With $Q_w$ the heat released by H⁺ + OH⁻ → H₂O, $D_{\rm a}$, $D_{\rm b}$, $D_{\rm s}$ the heats absorbed in splitting one mole of acid, base and salt, and $\alpha_{\rm a}$, $\alpha_{\rm b}$, $\alpha_{\rm s}$ the fractions already split,

$$Q=Q_w-(1-\alpha_{\rm a})D_{\rm a}-(1-\alpha_{\rm b})D_{\rm b}+(1-\alpha_{\rm s})D_{\rm s}. \tag{30.127}$$

**Premises:** dilute solutions, no heat of dilution, one stage of splitting. When all three are completely split, $Q=Q_w$ for every pair: strong acids with strong bases give nearly one number, as the first two columns do. The deficit is taken against the chloride of the same base, so the term of the base cancels. If hydrogen chloride is completely split and the two salts have equal terms $(1-\alpha_{\rm s})D_{\rm s}$, the deficit of a weak acid measures $(1-\alpha_{\rm a})D_{\rm a}$, a product. The salts of the table are not completely split, so the reading is approximate. For hydrocyanic acid the deficit is 10.8. For acetic acid, of which the table says that 1 percent is split, the deficit is 0.4: if the salt terms differ little, its splitting absorbs little heat. A small deficit therefore does not show a split acid. An excess such as the 2.1 of sulfuric acid can come from the salt term, where the sulfate is partly unsplit and $D_{\rm s}>0$, from a negative $D_{\rm a}$, or from the failure of a premise such as the single stage, (30.72). The paper adds that sodium and potassium sulfate are about equally dissociated, so that their errors cancel in cross-differences, “ein Umstand, infolgedessen die additiven Eigenschaften etwas häufiger vorkommen, als man andernfalls vermuten könnte” (a circumstance because of which additive properties occur somewhat more often than one would otherwise suppose).[^303-15] That is the third case of (30.126), stated in words.

**Volume and weight.** Add to a liter of water small amounts $x$ and $y$ of two ions. The volume becomes $(1+ax+by)$ liters and the weight $(1+cx+dy)$ kilograms, with constants belonging to the ions. To first order the specific weight is

$$\frac{1+cx+dy}{1+ax+by}\approx1+(c-a)\,x+(d-b)\,y. \tag{30.128}$$

The page prints $(b-d)\,y$ for the last term, a slip of sign; the conclusion, that specific weight is additive, is unaffected.[^303-16] The constants themselves, the paper says, had not yet been determined.

**Refraction.** For the molecular refraction equivalents, taken from Ostwald's textbook, the paper gives the values for potassium, sodium and hydrogen compounds and the differences.[^303-17]

| Compound | K | Na | H | K − Na | K − H |
|---|---|---|---|---|---|
| chloride | 18.44 | 15.11 | 14.44 | 3.3 | 4.0 |
| bromide | 25.34 | 21.70 | 20.63 | 3.6 | 4.7 |
| iodide | 35.33 | 31.59 | 31.17 | 3.7 | 4.2 |
| nitrate | 21.80 | 18.66 | 17.24 | 3.1 | 4.5 |
| sulfate | 30.55 | — | 22.45 | — | 2 × 4.1 |
| hydroxide, water | 12.82 | 9.21 | 5.95 | 3.6 | 6.8 |
| formate | 19.93 | 16.03 | 13.40 | 3.9 | 6.5 |
| acetate | 27.65 | 24.05 | 21.20 | 3.6 | 6.5 |
| tartrate | 57.60 | 50.39 | 45.18 | 2 × 3.6 | 2 × 6.2 |

The differences follow from the entries to the last figure, except that K − H is 6.87 for water and 4.56 for the nitrate, printed 6.8 and 4.5. The potassium minus sodium column runs from 3.1 to 3.9, in compounds that are all highly split. The paper points out that the potassium minus hydrogen column falls into two groups: 4.0 to 4.7 where the hydrogen compound is a strong acid, 6.2 to 6.8 where it is water or formic, acetic or tartaric acid. Here the two groups do not overlap, and a property without any electricity in it sorts the acids as the conductivity does. In the reading of (30.125), a weakly split acid lacks the separate contribution of the hydrogen ion.

**Conductivity and freezing.** Kohlrausch's sum of ionic conductivities is the case that §30.1 treated. The paper reports that one set of ionic values serves only the most split substances. For sulfates and carbonates of univalent metals Kohlrausch needed smaller ones, and for the sulfates of the magnesium series smaller still: the sulfate share, per equivalent, is 40 in the second set and 22 in the third, a ratio of 0.55.[^303-18] An ion's constant that changes with its partner is not a constant of the ion. The paper's reading is that the same ion values hold throughout and that the fraction split differs. This is what fixes $\alpha$ for a weak electrolyte in the table: $\Lambda_0$ is not extrapolated from the substance itself but added up from ions measured in strong ones. As an illustration, Kohlrausch's numbers of 1879 give $278+49=327$ for hydrogen chloride and $278+23=301$ for acetic acid; which sums entered each printed $\alpha$ is not stated. The paper finds that the values of $i$ so obtained for weak bases and acids, mercuric chloride and copper acetate “gut übereinstimmen” (agree well) with Raoult's.[^303-19] In this book's count the 18 electrolyte rows with $\alpha<0.2$ have a mean $\lvert d\rvert$ of 0.115, and of 0.058 if phosphoric acid is left out.

#### 9. Two tests on equilibria

A count of particles enters the law of chemical equilibrium as an exponent. Van 't Hoff had written the law for dilute solutions with the factor $i$ of each substance, $\sum(\pm a\,i\,\ln c)=$ const, where $a$ is the number of molecules in the reaction and solids drop out (§29.8).[^303-20] Two of the examples can be put to Arrhenius's model.

The first is the exchange of barium carbonate and potassium sulfate,

$${\rm BaCO_3+K_2SO_4\rightleftharpoons BaSO_4+K_2CO_3}.$$

Guldberg and Waage had found $\ln c_{\rm sulfate}-\ln c_{\rm carbonate}=$ const. Van 't Hoff, taking $i=2.11$ and 2.26 from freezing data, wrote the coefficient of the carbonate as 1.07, and 1.14 for the sodium salts. With ions the potassium ion is common to both dissolved salts and drops out, and what the two solids fix is the ratio of the sulfate and carbonate ion concentrations: the coefficient is exactly 1, for ideal solutions with both salts completely split. The departure from 1 came from giving each salt its own $i$. Arrhenius's conductivity values give $2.38/2.33=1.02$ for potassium and $2.22/2.24=0.99$ for sodium, closer to 1 than the freezing values give.

The second is the solution of calcium carbonate in water charged with carbon dioxide, on which Schloesing had found

$$0.37866\,\ln c_{\rm H_2CO_3}-\ln c_{\rm Ca(HCO_3)_2}={\rm const}.$$

Van 't Hoff expected the coefficient 0.39, using $i=2.56$ for the calcium bicarbonate, a value for which no source is given on the page. With complete splitting into Ca²⁺ and 2 HCO₃⁻, carbonic acid unsplit and the solutions ideal,

$$c\,(2c)^2=K\,c_{\rm H_2CO_3}\quad\Rightarrow\quad\ln c=\tfrac13\ln c_{\rm H_2CO_3}+{\rm const}. \tag{30.129}$$

The coefficient is $1/3$, which is 12 percent below the measured 0.37866. To reproduce the measurement by van 't Hoff's formula the bicarbonate needs $i=1/0.37866=2.641$, that is $\alpha=0.82$. The table of 1887 has no bicarbonate, so it gives no value to put in. The measured exponent lies above that of complete ideal splitting, and incomplete splitting raises it in the same direction. The two readings, partial splitting and a departure from the ideal solution, are not distinguished by this one number.

### Consequence

What does the table establish? For 74 electrolyte rows a fraction measured electrically predicts the freezing value with a mean error of 0.153, against 0.697 for complete splitting and 0.729 for none, and it does better than the average of its own class by more than a factor of two. It does not establish the agreement to within the errors of measurement: 21 of 86 rows differ by more than 10 percent, the sum of the two stated errors. On the printed figures six salts need more than pairing, though for three of them an error of about 5 percent would nearly or wholly remove the need. Thirteen salts, four chlorides most of all, differ in the sense that pairing cannot produce. Phosphoric acid has the largest difference, 1.08, with no explanation found in the paper. The paper itself grants that the chemists' dislike of a complete dissociation was “nicht ohne eine gewisse Berechtigung” (not without some justification), since at the dilutions actually used it is never complete.[^303-21]

What fixes $\alpha$, in this paper, is a measurement: the ratio of two conductivities, with the limiting one taken from the substance itself or summed from ions. Nothing in it says how $\alpha$ must change when the solution is diluted, beyond the statement that it goes to 1. A splitting that goes back and forth is a chemical equilibrium, and an equilibrium has a law. To write that law one needs a way of counting dissolved particles that does not pass through conductivity at all. §30.4 takes up such a count, made from the entropy. The numbers themselves were revisited by their author in 1888; §30.5 gives that memoir.[^303-23]

## 30.4 Kiel, 1887. Molecules counted by entropy

### Situation

<figure id="fig30-11" class="fig gallery">
<a href="img/planck-duhrkoop-1910.jpg"><img src="img/planck-duhrkoop-1910.jpg" alt="Max Planck, photograph by Rudolf Dührkoop, about 1910." width="1073" height="1536"></a>
<figcaption><strong>Fig. 30.11.</strong> Max Planck, photograph by Rudolf Dührkoop, about 1910. <a href="https://commons.wikimedia.org/wiki/File:Max_Planck_c1910.jpg">Commons, File:Max Planck c1910.jpg</a></figcaption>
</figure>

The factor $i$ of §29.8 had been read off freezing points and vapor pressures. Arrhenius's explanation of it rested on a second instrument, the measurement of conductivity, and on a hypothesis about parts that carry charge. In the same months a physicist in Kiel reached the count of dissolved molecules from the laws of heat, with no electrical measurement at all.

Max Planck was 29 in July 1887. He had been extraordinary professor at Kiel since the spring of 1885. By his own later account the second law of thermodynamics had been his subject since his doctorate of 1879, and that dissertation had drawn little notice.[^304-1] In 1887 he issued a series of memoirs in the *Annalen der Physik und Chemie* under one title, on the principle of the increase of entropy. The second is dated Kiel, February 1887, and treats gases that fall apart. The third is dated July 1887 and treats any physical or chemical change.[^304-2]

The data on solutions came from François-Marie Raoult, whose freezing measurements §29.7 used. For each solvent Raoult had found two groups of values of the molecular lowering, one about twice the other, and had called the larger one normal. The smaller values he explained by molecules that join in pairs. Planck asked why the larger number should be the normal one. In a short paper of October 1887 he put it so: “Indessen drängt sich gleich hier die Frage auf, welche Gründe es denn sind, die dazu veranlassen, gerade immer den grösseren der beiden Zahlenwerte als den normalen anzusehen” (“But here the question at once presses, what reasons there are that lead one always to regard just the larger of the two numbers as the normal one”, this book's translation).[^304-3] A measurement cannot answer that. A theory that predicts the normal value from other data can.

### Work

Two results of this section are used later in the chapter. The first is the condition that Planck puts on every reaction in equilibrium:

$$\sum_j\nu_j\,\frac{\partial\Phi}{\partial n_j}=0,\qquad \Phi=S-\frac{U+pV}{T}.\tag{30.181}$$

Here $n_j$ is the amount of the kind $j$, counted in molecules, $\nu_j$ is the whole number by which that kind changes in one step of the reaction, positive for a product and negative for a reactant, and $T$ and $p$ are fixed. The second is his premise for a dilute solution, which is (30.189) below. $T$ is the absolute temperature, which Planck writes $\vartheta$.

#### 1. The condition of equilibrium

The third memoir starts from one sentence: “Durch jeden in der Natur stattfindenden Process wird die Summe der Entropien aller Körper, welche durch den Process irgendwelche Veränderungen erleiden, vergrössert” (“By every process that takes place in nature the sum of the entropies of all bodies that undergo any change through the process is increased”, this book's translation).[^304-4]

**Premises.** A system of homogeneous bodies has one temperature $T$ and one pressure $p$. It stands in a reservoir that keeps both fixed and that exchanges heat with it reversibly. A change $\delta$ is imagined, not carried out: it may alter $T$, $p$ and the numbers $n_j$ of the system about the values that the reservoir fixes. The only work is work of pressure. The entropy principle is applied to system and reservoir together.

**Derivation.** Let $\delta Q$ be the heat that the system takes from the reservoir. The reservoir loses entropy $\delta Q/T$. The first law gives $\delta Q=\sum(\delta U+p\,\delta V)$, the sum running over the bodies. Hence, for every change that can happen,

$$\sum\Bigl(\delta S-\frac{\delta U+p\,\delta V}{T}\Bigr)\ge 0.\tag{30.182}$$

Each body has $S$, $U$ and $V$ as definite functions of $T$, $p$ and its numbers $n_j$. If only $T$ and $p$ change and the composition stays fixed, the change of each body is reversible, and

$$dS=\frac{dU+p\,dV}{T}.\tag{30.183}$$

So the parts of (30.182) that come from $\delta T$ and $\delta p$ are zero. What is left contains only the changes of composition. With $\Phi=S-(U+pV)/T$, whose partial derivatives at fixed $T$ and $p$ are $\partial S/\partial n_j-(\partial U/\partial n_j+p\,\partial V/\partial n_j)/T$, it is

$$\sum_{\rm bodies}\sum_j\frac{\partial\Phi}{\partial n_j}\,\delta n_j\ge0.\tag{30.184}$$

Planck states the meaning in words: a process that runs by itself is always one in which the changes of the numbers $n_j$ make $\sum\Phi$ grow. Equilibrium holds when $\sum\Phi$ can grow by no conceivable change of the $n_j$.[^304-5]

Now let the change be a reaction: $\delta n_j=\nu_j\,\delta\xi$, where $\xi$ counts the steps. **Two further premises** are needed. The reaction is reversible, so that $\delta\xi$ may have either sign. And every substance that takes part is present in a finite amount, so that $\delta\xi$ can indeed have either sign without a number becoming negative. Then (30.184) holds for $\delta\xi>0$ and for $\delta\xi<0$, and the factor of $\delta\xi$ must vanish. That is (30.181). Where several independent reactions are possible, one such equation holds for each. If a substance is absent, only one sign is allowed and the condition is an inequality.

**The link with Chapter 27.** At fixed $T$ and $p$, $G=U+pV-TS$, so that

$$\Phi=-\frac{G}{T},\qquad \frac{\partial\Phi}{\partial n_j}=-\frac{\mu_j}{T},\tag{30.185}$$

and (30.181) is $\sum_j\nu_j\mu_j=0$. Planck's function is the Gibbs free energy divided by $-T$. Planck says so himself in the introduction: the content of his basic equations “deckt sich der Sache nach vollständig mit der schon vor Jahren von J. W. Gibbs gegebenen, leider noch viel zu wenig gekannten Theorie” (“agrees entirely in substance with the theory given by J. W. Gibbs years ago, which is unfortunately still far too little known”, this book's translation).[^304-6]

The derivatives with respect to $T$ and $p$ follow from (30.183). At fixed composition,

$$\frac{\partial\Phi}{\partial T}=\frac{U+pV}{T^2},\qquad \frac{\partial\Phi}{\partial p}=-\frac{V}{T}.\tag{30.186}$$

Proof:

$$\begin{aligned}\frac{\partial\Phi}{\partial T}={}&\frac{\partial S}{\partial T}-\frac1T\left(\frac{\partial U}{\partial T}+p\,\frac{\partial V}{\partial T}\right)\\&+\frac{U+pV}{T^2},\end{aligned}$$

and the first two terms cancel by (30.183). The second derivative is obtained in the same way, with the extra term $-V/T$ from differentiating $pV$.

Planck claims more than a new form. The condition (30.181), he writes, contains all that any reversible cycle could ever give, so that it replaces the method of cycles, which needs a new construction for each case: “Denn durch keinen Kreisprocess, und wäre er noch so künstlich ersonnen, kann je die Erkenntniss einer Wahrheit vermittelt werden, die etwas Neues, von dem Entropieprincip Unabhängiges lehrte” (“For by no cycle, however artfully it might be devised, can the knowledge of a truth ever be conveyed that taught something new, independent of the entropy principle”, this book's translation).[^304-7] Van 't Hoff's derivations of §29.7 used such cycles.

#### 2. A first test, on gases

The second memoir, of February, applies the principle to one gas that splits into others, such as $\mathrm{N_2O_4}$ into two molecules of $\mathrm{NO_2}$. Let $x$ be the fraction, by mass, of the gas that has split, and let one molecule give $n$ molecules. The premises are: the products and the unsplit gas are perfect gases; they form a mechanical mixture, so that entropy, energy and pressure add; and the atomic heats do not change on splitting. Planck calls the last one a very simple assumption that is perhaps not exactly right.[^304-8] The result for $n=2$ is

$$\frac{1-x^2}{x^2}=\frac{a\,b^{1/T}}{T}\,p,\tag{30.187}$$

with two constants $a$ and $b$ to be found by experiment, or

$$x=\Bigl(1+\frac{a\,b^{1/T}}{T}\,p\Bigr)^{-1/2}.\tag{30.188}$$

He writes $\mu$ for $x$. At low pressure $x$ tends to 1, and no temperature is singled out as a temperature of decomposition.

**Measured finding.** The test uses vapor densities of $\mathrm{N_2O_4}$ measured by Henri Sainte-Claire Deville and Louis Troost in 1867, at about one atmosphere (747 to 764 mm), from which Al. Naumann had computed the degree of splitting. Planck fixes $a$ and $b$ by two rows, $26.7^\circ$ with $x=0.1996$ and $100.1^\circ$ with $x=0.8923$ (the table on p. 202 prints 0.8922 for that row), taking $T=273.4+\theta_C$ and $p=755.5$ mm, and prints ${}^{10}\!\log a=0.4210-9$ and ${}^{10}\!\log b=2869$.[^304-9]

| $\theta_C$ | $x$ computed | $x$ observed | observed minus computed |
|---:|---:|---:|---:|
| 26.7 | 0.1996 | 0.1996 | 0 |
| 35.4 | 0.2711 | 0.2565 | $-0.0146$ |
| 39.8 | 0.3131 | 0.2923 | $-0.0208$ |
| 49.6 | 0.4187 | 0.4004 | $-0.0183$ |
| 60.2 | 0.5441 | 0.5284 | $-0.0157$ |
| 70.0 | 0.6575 | 0.6557 | $-0.0018$ |
| 80.6 | 0.7633 | 0.7661 | $+0.0028$ |
| 90.0 | 0.8361 | 0.8483 | $+0.0122$ |
| 100.1 | 0.8922 | 0.8922 | 0 |
| 111.3 | 0.9331 | 0.9267 | $-0.0064$ |
| 121.5 | 0.9566 | 0.9623 | $+0.0057$ |
| 135.0 | 0.9751 | 0.9869 | $+0.0118$ |

The computed column is reproduced from (30.188) to within 0.0002. Two rows agree by construction. In the other ten, the root mean square difference is 0.0126 and the largest is 0.0208. No uncertainty of the measurements is given. Planck notes that a better choice of constants would give better agreement. A least-squares fit of the same twelve rows, which is this book's, gives ${}^{10}\!\log a=-8.945$ and ${}^{10}\!\log b=2998$ and lowers the root mean square over all twelve from 0.0115 to 0.0071. The agreement is consistent with (30.187); it is not a test against other forms of law. At other pressures, Planck writes, he found the agreement as good as could be expected, except at lower temperatures, where it is much worse. His example is $p=101$ mm at $22.5^\circ$: the formula gives 0.428, Naumann observed 0.390, a difference of 0.038. Near condensation, he says, the formula fails.[^304-10] For iodine vapor at 727.7 mm, with constants again taken from two observations, he computes 0.089, 0.145, 0.238, 0.523, 0.662 and 0.740 at $855^\circ$, $940^\circ$, $1043^\circ$, $1275^\circ$, $1390^\circ$ and $1468^\circ$, against observed values of Fr. Meier and Crafts of 0.086, 0.145, 0.250, 0.505, 0.662 and 0.731. In the constant-volume form on p. 201 the memoir prints a factor $1/T$ under the square root that does not belong there; solving $(1-x)/x^2=a\,b^{1/T}R/v$, with $v$ the volume of a unit of mass, gives $x=2/\bigl[1+\sqrt{1+4ab^{1/T}R/v}\bigr]$.[^304-11] The second memoir contains no solution, no salt and no charge.

#### 3. The dilute solution

The third memoir takes up solutions in its fourth section.

**The premise of dilution.** A solution is dilute if the number of molecules of the solvent is very large against the numbers of the molecules of the dissolved substances. Planck calls this “die nothwendige, aber auch hinreichende Bedingung” (“the necessary and also sufficient condition”, this book's translation) for all that follows.[^304-12] From it he takes that the energy and the volume of the solution are linear in the numbers:

$$U=n_wu_w+\sum_jn_ju_j,\qquad V=n_wv_w+\sum_jn_jv_j,\tag{30.189}$$

where the suffix $w$ marks the solvent and $u_j$, $v_j$ depend on $T$, $p$ and the nature of the substances, but not on the numbers. Planck gives the meaning of the two equations: further dilution releases no heat, and it produces no contraction and no expansion. Each can be checked for a given solution before the results are applied to it.[^304-13] Note that (30.189) is a premise. It is not a consequence of the second law. In words that this book adds, it says that a dissolved molecule meets only solvent, so that adding more solvent does not change its surroundings.

**Step 1. The entropy at fixed composition.** At fixed numbers, (30.183) holds for the whole solution: $dS=(dU+p\,dV)/T$. With (30.189) this is

$$dS=\frac{n_w(du_w+p\,dv_w)+\sum_jn_j(du_j+p\,dv_j)}{T}.\tag{30.190}$$

The numbers $n_j$ are arbitrary and $u_j$, $v_j$ do not depend on them, so each coefficient is by itself a complete differential in $T$ and $p$. There are functions $s_j(T,p)$ with $ds_j=(du_j+p\,dv_j)/T$. Integration gives

$$S=n_w\bigl(s_w+B_w\bigr)+\sum_jn_j\bigl(s_j+B_j\bigr).\tag{30.191}$$

The quantities $B$ are constants of integration. They do not depend on $T$ or $p$. They may depend on the numbers, and the whole of the dependence on composition that $s_j(T,p)$ cannot carry sits in them. Planck calls their computation a task of the greatest importance.[^304-14]

**Step 2. The path to the gas.** Since $B$ does not depend on $T$ and $p$, one may compute it where the computation is easy. Planck raises $T$ and lowers $p$ with the numbers fixed, until every substance, the solvent included, is a perfect gas, because the bonds between the molecules can be loosened in this way as far as one likes. The state need not be attainable by experiment: “Dabei ist es übrigens ganz gleichgültig, ob der genannte Zustand im Experimente wirklich erreicht werden kann, ja ob er überhaupt einen stabilen Gleichgewichtszustand darstellt oder nicht” (“Here it is entirely indifferent whether the state named can really be reached in experiment, indeed whether it represents a stable state of equilibrium at all or not”, this book's translation).[^304-15]

**Step 3. The gas.** For a mixture of perfect gases the third memoir had already derived the entropy. It uses two inputs: a gas mixture does no internal work on mixing, and Avogadro's law holds, so that the partial pressure is proportional to the number of molecules. Planck chooses the unit of molecular weight so that the gas constant is $R=1$. Then the entropy per unit amount of the kind $j$ is $(c_j+1)\ln T-\ln p-\ln C_j+k_j$, where

$$C_j=\frac{n_j}{n_w+\sum_ln_l},\qquad C_w=\frac{n_w}{n_w+\sum_ln_l}\tag{30.192}$$

are the number fractions, which he calls concentrations, $c_j$ is the specific heat at constant volume and $k_j$ a constant.[^304-16] Comparing with (30.191) term by term gives $B_j=-\ln C_j$. Because $B$ does not depend on $T$ and $p$, the same values hold in the liquid. The entropy of a dilute solution is

$$S=n_w\bigl(s_w-\ln C_w\bigr)+\sum_jn_j\bigl(s_j-\ln C_j\bigr).\tag{30.193}$$

With $\varphi_j=s_j-(u_j+pv_j)/T$, which again depends on $T$ and $p$ alone,

$$\Phi=n_w(\varphi_w-\ln C_w)+\sum_jn_j(\varphi_j-\ln C_j).\tag{30.194}$$

**The derivative.** (30.181) needs $\partial\Phi/\partial n_i$. The terms with $\ln C$ depend on all the numbers, so the derivative is not obtained term by term. Write $N_{\rm tot}=\sum_ln_l$ with the solvent included. Then $-\sum_ln_l\ln C_l=-\sum_ln_l\ln n_l+N_{\rm tot}\ln N_{\rm tot}$, and differentiation with respect to $n_i$ gives $-\ln n_i-1+\ln N_{\rm tot}+1=-\ln C_i$. Hence

$$\frac{\partial\Phi}{\partial n_i}=\varphi_i-\ln C_i.\tag{30.195}$$

Put into (30.181), this gives

$$\sum_i\nu_i\ln C_i=\sum_i\nu_i\varphi_i\equiv\ln K,\qquad\text{or}\qquad\prod_iC_i^{\nu_i}=K.\tag{30.196}$$

The right side does not depend on the concentrations: it is a function of $T$ and $p$ alone.[^304-17] This is the law of mass action of Chapter 29, derived for a dilute solution from the entropy principle and the premise (30.189). In the language of Chapter 27, comparing (30.185) with (30.195) gives $\mu_i=\mu_i^\circ(T,p)+RT\ln C_i$, with $\mu_i^\circ=-RT\varphi_i$. To first order in the dilution $C_i$ is $c_i$ divided by the number of solvent molecules in a unit of volume, so the form (30.63) with concentrations follows from it.

Planck compares (30.196) with the law of Guldberg and Waage. It differs in that $C$ is a number fraction and not a mass per volume, that it counts molecules and not chemical equivalents, that the solvent's own $C$ appears, and that $K$ is now known to be $\exp\sum\nu\varphi$, a thermodynamic function. He notes that the apparent deviations had recently led van 't Hoff to give that theory a much altered form. Planck keeps the form and attacks the count.[^304-18]

The dependence of $K$ on the conditions follows from (30.186), applied to each $\varphi_i$, which is the $\Phi$ per unit amount without its concentration term:

$$\Bigl(\frac{\partial\ln K}{\partial T}\Bigr)_p=\frac{Q_0}{T^2},\qquad \Bigl(\frac{\partial\ln K}{\partial p}\Bigr)_T=-\frac{V_0}{T},\tag{30.197}$$

with $Q_0=\sum\nu_i(u_i+pv_i)$ the heat taken in by one step and $V_0=\sum\nu_iv_i$ the change of volume, again in units with $R=1$. The first is the equation of §29.3. The second, Planck thought, had probably not been derived before in this generality.[^304-19]

**The gap.** Step 2 is where the argument is incomplete. The relation that keeps $B$ fixed, $\partial S/\partial T=(\partial U/\partial T+p\,\partial V/\partial T)/T$ at fixed numbers, must hold at every point of the path, and so must the linear forms (30.189). A change of phase on the way splits one body of fixed composition into two of different composition, and then the relation for one body does not apply. Planck offers no proof that for a given solute and solvent a path exists along which the solution stays one homogeneous body and stays linear in the numbers. His answer that the state need not be reachable by experiment does not settle it, because the difficulty is in the path, not in the end point. The result $B_j=-\ln C_j$ is right for a dilute solution; the next part reaches it by a different route.

#### 4. The same result from statistical mechanics (a modern proof)

The following derivation was not available to Planck in 1887. It replaces step 2 by a model of the solution, and it needs no path to the gas.

**Premises.** (i) The solution holds $N_w$ solvent molecules and $N_s$ solute particles, with $N_s\ll N_w$. (ii) The solute particles do not interact with one another; each interacts only with solvent. (iii) The volume open to a solute particle is proportional to the number of solvent molecules, $N_wv$, with $v$ independent of composition. (iv) The solute particles of one kind are indistinguishable. (v) Temperature and pressure are fixed. (vi) The link $F=-k_{\rm B}T\ln Z$ between the partition function $Z(\beta)$ of (28.243), $\beta=1/(k_{\rm B}T)$, and the free energy $F=U-TS$ is taken from statistical mechanics.

Because a solute particle meets no other solute particle, the sum over its states separates from the rest. Its partition function is the available volume times a factor $q(T)$ that depends on the particle and its surroundings in the solvent. For $N_s$ indistinguishable particles,

$$Z=Z_w(N_w)\,\frac{\bigl(N_w\,v\,q(T)\bigr)^{N_s}}{N_s!}.\tag{30.198}$$

Take $F=-k_{\rm B}T\ln Z$, use $\ln N_s!\approx N_s\ln N_s-N_s$, and add $pV$, where the volume of the solution is linear in $N_w$ and $N_s$. The Gibbs free energy has the form

$$G=N_wg_w(T,p)+N_sg_s(T,p)+k_{\rm B}T\Bigl(N_s\ln\frac{N_s}{N_w}-N_s\Bigr),\tag{30.199}$$

where $g_w$ is the free energy per molecule of pure solvent and $g_s$ collects the terms of one solute particle that do not depend on the numbers. The derivative with respect to $N_w$, at fixed $N_s$, is

$$\mu_w=g_w(T,p)-k_{\rm B}T\,\frac{N_s}{N_w}.\tag{30.200}$$

Only the first term and the logarithm in (30.199) depend on $N_w$, and $\partial\ln(N_s/N_w)/\partial N_w=-1/N_w$. The derivative with respect to $N_s$ is $g_s+k_{\rm B}T\ln(N_s/N_w)$, and its term in the numbers, divided by $-T$, is Planck's $-\ln C$ of the solute in (30.195), with $C\approx N_s/N_w$ and the gas constant replaced by $k_{\rm B}$. Nothing about the solute appears in (30.200) except its number. That is the content of the statement that the laws of dilute solutions count particles. It rests on premise (ii): particles that act on one another over a long distance spoil it, which is the matter of §30.5.

**The freezing point.** (30.200) is (30.64) of §30.2 written for one molecule of solvent: $RT\sum_jn_j/n_w$ per mole is $k_{\rm B}TN_s/N_w$ per molecule. The steps from (30.64) to (30.65) use this form, pure ice, a constant heat of fusion and a small lowering. They apply without change and give

$$T_0-T=\frac{k_{\rm B}T_0^2}{L_1}\,\frac{N_s}{N_w},\tag{30.201}$$

with $L_1$ the heat of fusion per molecule. The statistical route thus derives from a model what §30.2 took as the premise (30.63).

If each formula unit of salt gives $i$ particles, $N_s$ is $i$ times the number of formula units, and the lowering is $i$ times that of an unsplit substance. Per mole, with $L=N_{\rm A}L_1$ and $R=N_{\rm A}k_{\rm B}$, (30.201) is $(RT_0^2/L)(n_s/n_w)$. With $n_s/n_w=imM_w$ for molality $m$ and solvent molar mass $M_w$, this is $K_fim$ with $K_f=RT_0^2M_w/L$, which is (30.65).

**How large is the neglect.** For water, with the modern $L=6010$ J/mol, $K_f=1.860$ K kg/mol. For 0.2 mol of particles per kg the first-order formula gives a lowering of 0.372 K. The exact ideal-solution form, $-\ln x_w=(L/R)(1/T-1/T_0)$ with $x_w$ the mole fraction of water and constant $L$, gives 0.371 K. At 1 mol per kg the two give 1.860 K and 1.831 K, which differ by 1.6 percent. The differences that the next paragraphs discuss are factors of 2.

#### 5. Planck's freezing point, and the count

<figure id="fig30-12" class="fig gallery">
<a href="img/annalen-1887-p503-planck-footnote3.jpg"><img src="img/annalen-1887-p503-planck-footnote3.jpg" alt="Page 503 of the Annalen of 1887: the end of Planck’s paper, dated Kiel, July 1887, with footnote 3, which cites Arrhenius." width="1188" height="1900"></a>
<figcaption><strong>Fig. 30.12.</strong> Page 503 of the <em>Annalen</em> of 1887: the end of Planck’s paper, dated Kiel, July 1887, with footnote 3, which cites Arrhenius. <a href="https://archive.org/details/sim_annalen-der-physik_1887_32_11">Internet Archive, sim_annalen-der-physik_1887_32_11</a></figcaption>
</figure>

Planck reaches the same formula from (30.196). The system is a solution of $n$ molecules of water and $n_1$ of salt, in contact with $n'$ molecules of ice. One molecule of water freezes: $\nu=-1$, $\nu_1=0$, $\nu'=1$. The concentration of the ice is 1, so that (30.196) gives $-\ln C=\varphi'-\varphi$, where $\varphi'$ belongs to ice and $\varphi$ to liquid water. With $n_1\ll n$ this is

$$\frac{n_1}{n}=\varphi'-\varphi.\tag{30.202}$$

Expand both functions about the freezing point $T_0$ of pure water, where $\varphi_0'=\varphi_0$. By (30.186), $\partial\varphi/\partial T=(u+pv)/T^2$. So

$$\varphi'-\varphi\approx(T-T_0)\,\frac{(u'+pv')-(u+pv)}{T_0^2}.\tag{30.203}$$

The bracket is the change of $u+pv$ on freezing, $-Q_0$, where $Q_0$ is the heat of fusion of one molecule. Hence

$$\frac{n_1}{n}=(T_0-T)\,\frac{Q_0}{T_0^2}.\tag{30.204}$$

The premises here are four: the solution is dilute; the ice is pure; the lowering is small, so that the expansion can stop after the first term; and $Q_0$ is taken at $T_0$. With $T_0=273$, a heat of melting of 80 cal/g, and his value of $R=828\cdot10^5$ erg for the 2 g of hydrogen that he takes as unit, Planck obtains $Q_0=730.2$ in his units and

$$\frac{n_1}{n}=\frac{T_0-T}{102}.\tag{30.205}$$

The computed value of $T_0^2/Q_0$ is 102.07. For a 1 percent solution of a substance of molecular weight $m_1$ he finds $(T_0-T)\,m_1/18.2=1$, taking $100/18$ as 5.6; with $100/18$ unrounded the factor is 18.4.[^304-20] In modern units his $T_0^2/Q_0$ is a freezing constant of $102.07\times0.018=1.837$ K kg/mol, 1.2 percent below 1.86. His gas constant is 0.41 percent below the modern one, and his heat of melting is rounded to 80. A dissolved substance that gives two kinds of molecules, or more, enters (30.202) through $\sum n_j/n$: the lowering counts all dissolved molecules, whether they are alike or not. The formula, he writes, “beansprucht genaue numerische Gültigkeit” (“claims exact numerical validity”, this book's translation).[^304-21] On the same page two displayed lines, the equilibrium formula and the one after it, have $-\varphi'+\varphi$ where (30.202) has $\varphi'-\varphi$. Page 498 and the final formula on p. 502 have the right sign. The pages do not say whether the author or the printer made the slip.[^304-21]

**The argument about deviations.** Planck then compares with Raoult, Wüllner, Rüdorff and de Coppet, and finds departures that insufficient dilution does not explain for most salts. He is not ready to give up the entropy principle, or the rule that every substance can be brought into the gas state where Avogadro's law holds, before every other assumption has been tried. So the formula stands, and the error is in the count:

> “Jede scheinbare Abweichung von der Theorie ist ein Anzeichen dafür, dass die Molecüle des Salzes in der Lösung nicht diejenigen sind, die man gemeiniglich als solche betrachtet, sondern dass das Salz in der Lösung eine chemische Veränderung erfahren hat.”
>
> (“Every apparent departure from the theory is a sign that the molecules of the salt in the solution are not those that are commonly regarded as such, but that the salt in the solution has undergone a chemical change”, this book's translation.)[^304-22]

This step is an inference, not a theorem. It assumes that the only unknown in (30.204) is the number of molecules. A solvent bound by the solute, departures from the dilute form at the concentrations measured, and mixed crystals in the ice could produce the same readings, and (30.204) alone does not tell them apart.

#### 6. The paper of October: numbers

<figure id="fig30-13" class="fig gallery">
<a href="img/zpc-1887-p577-planck.jpg"><img src="img/zpc-1887-p577-planck.jpg" alt="Page 577, the opening of Planck’s paper on the molecular constitution of dilute solutions, 1887." width="1344" height="1900"></a>
<figcaption><strong>Fig. 30.13.</strong> Page 577, the opening of Planck’s paper on the molecular constitution of dilute solutions, 1887. <a href="https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1">Internet Archive, sim_zeitschrift_physikalische_chemie_1887_1</a></figcaption>
</figure>

The short paper in the *Zeitschrift für physikalische Chemie* turns the same formula to Raoult's quantity, the molecular lowering $T_{\rm mol}$: the lowering caused by 1 part of substance in 100 parts of solvent, times the molecular weight $M$. Planck calls it $T$; the letter is not a temperature. A solution of 1 part by weight holds $n_1/n_0=iM_0/(100M)$ molecules of solute per molecule of solvent, where $M_0$ is the molecular weight of the solvent and $i$, the *Zersetzungskoeffizient* (coefficient of decomposition), counts the particles that each normal molecule gives. From (30.201), with $L$ per mole written as $q_0M_0$, $q_0$ being the heat of fusion of 1 g in calories, the molar masses cancel:

$$T_{\rm mol}=\frac{R}{100}\,\frac{T_0^2}{q_0}\,i.\tag{30.206}$$

With $R=1.97$ cal/(mol K), which is Planck's figure (the modern one is 1.987), the factor is 0.0197. For $i=1$ it is the normal value $T_{\rm norm}$, and

$$i=\frac{T_{\rm mol}}{T_{\rm norm}}.\tag{30.207}$$

**Measured finding.** The data are Raoult's lowerings and Pettersson's heats of fusion; Planck computes $T_{\rm norm}$. Neither Raoult's nor Pettersson's paper was opened for this book. The columns are as printed, and the last is recomputed from (30.206) with the factor 0.0197.[^304-23]

| Solvent | $T_0$ | $q_0$ (cal/g) | $T_{\rm norm}$ printed | Raoult's $T_{\rm mol}$ | $T_{\rm norm}$ recomputed |
|---|---:|---:|---:|---|---:|
| Acetic acid | 290.2 | 44.34 | 37.5 | 36–40; 19 | 37.42 |
| Formic acid | 281.9 | 58.44 | 26.8 | 28; 14 | 26.79 |
| Benzene | 278.4 | 29.09 | 52.5 | 47–51; 25 | 52.49 |
| Nitrobenzene | 278.7 | 22.30 | 68.7 | 68; 34 | 68.62 |
| Water | 273.4 | 79.58 | 18.5 | 33–43; 17–20 | 18.50 |

The computed values differ from the printed ones by less than 0.09, which changes none of the conclusions. In the first four solvents the theoretical value lies near the larger of Raoult's two: those dissolved substances keep their normal molecules, and the smaller value belongs to double molecules, $i=1/2$. In water the case is reversed. The theoretical value lies near the smaller one, 18.5, so that the substances with the large value, mostly 37, have $i$ near 2.

> “Hier behalten die Stoffe, welche die molekulare Gefrierpunktserniedrigung 18·5 liefern, ihr Molekulargewicht in der Lösung bei, während für die übrigen $i$ nahe = 2 wird; d. h. sie erleiden in der Lösung eine Zersetzung, indem sich jedes Molekül in 2 spaltet.”
>
> (“Here the substances that give the molecular lowering of the freezing point 18.5 keep their molecular weight in solution, while for the others $i$ becomes nearly 2; that is, they undergo in solution a decomposition, each molecule splitting into 2.” This book's translation.)[^304-24]

For barium and strontium chloride Raoult found about 50, and Planck concludes $i$ nearly 3. The ratio $50/18.5$ is 2.70. In the model (30.61) with $g=3$ ions, $i=2.70$ is $\alpha=0.85$; Planck states no such model. The range 33 to 43 for water spans $i$ from 1.78 to 2.32. No uncertainty is printed for any of these numbers. Where $i$ is not a whole number or its reciprocal, Planck writes, one must assume an incomplete decomposition, and in some cases the solution may not have been dilute enough.[^304-24] Apart from the two chlorides, he names no substance with its value.

The exponent in the law of mass action then takes care of itself. If a dissolved substance takes part in a reaction with $i$ molecules in place of one, “es tritt daher die Zahl $i$ von selber in den Exponenten der Guldberg-Waageschen Formel ein” (“the number $i$ therefore enters of itself into the exponent of the Guldberg–Waage formula”, this book's translation).[^304-25] No special factor in the law of equilibrium is needed, as long as the molecules are counted correctly. The paper also draws a general consequence: that the observation of a purely physical process, freezing, gives an essential view into the chemical constitution of a solution.[^304-25]

#### 7. What the count does not say

The thermodynamics gives the number of particles, not what they are. No word for an ion, a charge or conductivity occurs in the six pages of the October paper. Among the observations that the July memoir counts in favor of decomposition is the ease with which the weakest electric currents decompose dilute solutions, but no electrical measurement enters the derivation. A salt $\mathrm{AB}$ with $i=2$ is consistent with two charged parts; it is as consistent with two neutral ones. The third memoir, of July, does name a source for the idea of parts. After listing observations from other fields that seem to him to speak for decomposition in all dilute solutions, Planck writes:

> “Diese Auffassung schliesst sich übrigens gut den von L. Meyer, W. Ostwald, S. Arrhenius über die Beschaffenheit der Molecüle gelöster Stoffe entwickelten Ansichten an, indem sie nur noch um einen Schritt weitergeht und die Stufe des Zersetzungsgrades numerisch feststellt.”
>
> (“This conception agrees well, moreover, with the views developed by L. Meyer, W. Ostwald, S. Arrhenius on the nature of the molecules of dissolved substances, in that it goes only one step further and fixes the degree of decomposition numerically.” This book's translation.)[^304-26]

The footnote cites two works of Arrhenius: the paper on the viscosity of solutions, dated April 1887, at p. 297, and, without a page, the memoir of §30.1, which Planck gives by the date of its presentation, 6 June 1883. On p. 297 of the paper, Arrhenius writes that the active molecules of the theory are in fact to be regarded as split into ions.[^304-26] So Planck knew of the ionic reading and cited it. His equations take nothing from it: no conductivity datum enters pages 468 to 502. Planck's result is independent of Arrhenius's in its method and its evidence, freezing and vapor pressure against conductivity. It was not reached without knowledge of the other work. In 1892, in a reply to Arrhenius that belongs to §30.8, Planck wrote that when he finished the third memoir he had not known Arrhenius's paper printed two months earlier for the British Association's committee on electrolysis, and he restated that the method gave nothing on the nature of the molecules, “weder die chemische noch die elektrische” (“neither the chemical nor the electrical”, this book's translation).[^304-27]

### Consequence

The paper of October appeared in the double number of the *Zeitschrift* that was issued on 27 December 1887, the number that also carries Arrhenius's paper on dissociation.[^304-28] It reached readers with a footnote that Planck had not written. The editor, signing “W. O.”, referred them to van 't Hoff: “Vgl. indessen J. H. van't Hoff, diese Zeitschr. S. 496 und die S. 481 angeführten älteren Schriften desselben Verfassers” (“Compare, however, J. H. van't Hoff, this journal p. 496 and the older writings of the same author cited on p. 481”, this book's translation).[^304-29] Planck himself had added that the ninth number of the journal reached him shortly after he had sent off his work, and that van 't Hoff, starting from other considerations, had developed a quite similar proposition.[^304-30]

Three routes now led to one number. Van 't Hoff's came from the osmotic pressure and Raoult's measurements (§29.7). Arrhenius's came from conductivity. Planck's came from the entropy principle, a premise of dilution and freezing data, and it gave the law of mass action for a dilute solution in its ordinary form, with the dissolved molecules counted as they are present, where van 't Hoff had written a modified form with the factor $i$. So if a salt splits into ions, and the ions are particles of the dilute solution, the split is a chemical reaction with an equilibrium constant $K(T,p)$. Then (30.196) says how the fraction split must change when the solution is diluted. Planck was called to Berlin in the spring of 1889.[^304-31] What stood in print on 27 December 1887 was a law of equilibrium for dilute solutions and two counts of particles. The question that follows is what dilution does to a split that obeys that law, and whether one constant describes it.

## 30.5 Leipzig and Amsterdam, 1888. The dilution law

### Situation

<figure id="fig30-14" class="fig gallery">
<a href="img/leipzig-agricultural-institute-1880.jpg"><img src="img/leipzig-agricultural-institute-1880.jpg" alt="The agricultural institute in Leipzig, Brüderstrasse 34, wood engraving in Die Gartenlaube, 1880. Physical chemistry was housed there from 1887, after the date of the engraving." width="1900" height="1463"></a>
<figcaption><strong>Fig. 30.14.</strong> The agricultural institute in Leipzig, Brüderstrasse 34, wood engraving in <em>Die Gartenlaube</em>, 1880. Physical chemistry was housed there from 1887, after the date of the engraving. <a href="https://commons.wikimedia.org/wiki/File:Die_Gartenlaube_(1880)_b_209.jpg">Commons, File:Die Gartenlaube (1880) b 209.jpg</a></figcaption>
</figure>

At the end of 1887 two statements about solutions stood side by side in print. A dissolved substance in high dilution obeys a law of chemical equilibrium (§30.4). And the particles in a solution of an electrolyte are more numerous than its formula units, which Arrhenius explains by a partial split into charged parts. Put together, the two statements make a prediction that a conductivity bridge can test. If a part of the dissolved molecules has split, and the split is a chemical equilibrium like any other, then dilution must shift it by a definite rule.

Wilhelm Ostwald had the measurements for such a test. He had measured the conductivity of acids and bases at many dilutions, in Riga and then in Leipzig. In January 1888 he dated a short note, “Zur Theorie der Lösungen”, at the second chemical laboratory in Leipzig. It begins by naming the researches of van 't Hoff, Planck and Arrhenius on dilute solutions, and then the result that had to be tested: “Eines der merkwürdigsten Ergebnisse dieser Forschungen ist, dass die nach dem gewöhnlichen Sprachgebrauch durch die kräftigsten Verwandtschaften zusammengehaltenen Verbindungen, wie z. B. Chlorkalium, Chlorwasserstoff, Kaliumhydroxyd, thatsächlich in verdünnten Lösungen als in sehr weitgehendem Maasse dissociiert angesehen werden müssen” (“One of the most remarkable results of these researches is that the compounds which in ordinary speech are held together by the strongest affinities, such as potassium chloride, hydrogen chloride and potassium hydroxide, must in fact be regarded, in dilute solutions, as dissociated to a very large degree”, this book's translation). He adds that little can be said against a result derived from plausible premises by thermodynamics, and then states his purpose: before one accepts such a change of view, one wants to test it as sharply as possible.[^305-1]


<figure id="fig30-15" class="fig gallery">
<a href="img/leipzig-institute-floor-plans-1892.jpg"><img src="img/leipzig-institute-floor-plans-1892.jpg" alt="Ground floor and upper floor of the same building, from Leipzig und seine Bauten, 1892. That work, p. 191, assigns the ground-floor rooms to physical chemistry." width="1175" height="1900"></a>
<figcaption><strong>Fig. 30.15.</strong> Ground floor and upper floor of the same building, from <em>Leipzig und seine Bauten</em>, 1892. That work, p. 191, assigns the ground-floor rooms to physical chemistry. <a href="https://commons.wikimedia.org/wiki/File:Landwirtschaftl_institut_Leipzig_und_seine_bauten_Seite_190x.jpg">Commons, File:Landwirtschaftl institut Leipzig und seine bauten Seite 190x.jpg</a></figcaption>
</figure>
### Work

#### 1. The note of January

The test rests on an analogy with gases. For a gas in which one molecule falls into two, the theory of dissociation then in use gave $p/p_1^2={\rm const}$ at fixed temperature, where $p$ is the pressure of the unsplit part, $p_1$ the pressure of one of the two products, and the two products are present in equal numbers. Van 't Hoff had shown that the dissolved substance in a dilute solution has an osmotic pressure that follows the gas laws. Ostwald sets the “pressure” in the solution proportional to the amount of the substance and inversely proportional to the volume $v$. With $u$ for the unsplit amount and $u_1$ for the split amount, the gas formula becomes[^305-2]

$$\frac{u}{u_1^{2}}\,v={\rm const}.$$

The amounts are not measured directly. Ostwald takes them from the conductivity, as Arrhenius had proposed. Let $\mu_v$ be the molecular conductivity of the electrolyte when one mole is dissolved in $v$ liters, and $\mu_\infty$ the limit of $\mu_v$ at infinite dilution. The split fraction is $\mu_v/\mu_\infty$, so that $u:u_1=(\mu_\infty-\mu_v):\mu_v$. There follows, “als für alle binären Elektrolyte gültiges Verdünnungsgesetz” (as a dilution law valid for all binary electrolytes, this book's translation),[^305-2]

$$\frac{\mu_\infty-\mu_v}{\mu_v^{2}}\,v={\rm const}.$$

A binary electrolyte is one whose molecule splits into two parts. Ostwald prints no table in this note. He says that the result of his calculations speaks decidedly in favor of the theory. The formula, he writes, contains the general rules that he had found empirically for the dilution of acids and bases, more than a hundred substances together, and it gives numbers that agree completely in some cases, while in others they differ by amounts “von der Grössenordnung derjenigen … welche man an Gasen konstatiert hat” (of the order of those found with gases, this book's translation).[^305-2]

#### 2. The law derived from the condition of equilibrium (a modern proof)

Ostwald carries a gas formula over to solutions by analogy. The law follows without the analogy from the condition of equilibrium of §30.4, and the derivation shows which premises it needs.

**Premises.** (i) Temperature and pressure are fixed. (ii) The solution is ideal and dilute: the chemical potential of each dissolved kind $j$ is $\mu_j=\mu_j^\circ(T,p)+RT\ln(c_j/c^\circ)$, where $c_j$ is its concentration and $c^\circ=1$ mol/L. The $\mu_j$ here are chemical potentials, not Ostwald's conductivities. (iii) One formula unit splits directly into $\nu_+$ positive ions and $\nu_-$ negative ions, with $g=\nu_++\nu_-$, and no intermediate ion exists in appreciable amount. (iv) The ions that the water itself supplies are neglected. These premises are sufficient. None is claimed to be necessary.

**Derivation.** Let $c$ be the concentration of the substance as weighed out and $\alpha$ the fraction of it that has split. The concentrations are then $(1-\alpha)c$ for the unsplit molecules, $\nu_+\alpha c$ for the positive ions and $\nu_-\alpha c$ for the negative ions. Equilibrium requires $\sum_j\nu_j\mu_j=0$, with $\nu_j=-1$ for the unsplit molecule. Insert premise (ii) and define $K$ by $RT\ln K=-\sum_j\nu_j\mu_j^\circ$. Then $\prod_j(c_j/c^\circ)^{\nu_j}=K$, and with the three concentrations,

$$K=\nu_+^{\nu_+}\nu_-^{\nu_-}\,\frac{\alpha^{g}\,(c/c^\circ)^{g-1}}{1-\alpha}.\tag{30.241}$$

$K$ is a dimensionless number that depends on $T$, on $p$, on the solvent and on the substance, and not on $c$. For a binary electrolyte, $\nu_+=\nu_-=1$, this is

$$\frac{\alpha^{2}\,c}{(1-\alpha)\,c^\circ}=K.\tag{30.242}$$

With $c=1/v$ in mol/L, (30.242) reads $\alpha^2/\bigl((1-\alpha)v\bigr)=Kc^\circ$, which is Ostwald's relation with $\alpha=\mu_v/\mu_\infty$. When the split fraction is small, $1-\alpha$ is close to 1, and

$$\alpha\simeq\sqrt{Kc^\circ/c}\qquad(\alpha\ll1).\tag{30.243}$$

#### 3. One split fraction for each concentration

<figure id="fig30-16" class="fig drawn">
<a href="fig/dilution-law.svg"><img src="fig/dilution-law.svg" alt="Three curves of the split fraction against concentration on a logarithmic scale, with measured points on each. The fraction rises on dilution, and the curve with the larger constant lies higher." width="600" height="600"></a>
<figcaption><strong>Fig. 30.16.</strong> Modern reconstruction. The dilution law for three acids, each with the mean of Ostwald’s printed constants of 1888, converted to mol/L. Points are the fractions that Ostwald prints. The lines are not an independent test: each constant comes from the same readings. </figcaption>
</figure>

A law of this kind must give one physical answer for each concentration. It does, and the proof is short.

**Claim.** For $K>0$ and each $c>0$ equation (30.241) has exactly one solution $\alpha$ between 0 and 1, and $\alpha\to1$ as $c\to0$.

**Proof.** Write (30.241) as $h(\alpha)=a(c)$, with

$$h(\alpha)=\frac{\alpha^{g}}{1-\alpha},\qquad a(c)=\frac{K\,(c^\circ/c)^{g-1}}{\nu_+^{\nu_+}\nu_-^{\nu_-}},\qquad g\ge2.\tag{30.244}$$

The function $h$ is continuous on $0\le\alpha<1$, starts at $h(0)=0$, and grows without bound as $\alpha\to1$. Its derivative, $\alpha^{g-1}\bigl(g-(g-1)\alpha\bigr)/(1-\alpha)^2$, is positive for $0<\alpha<1$. So $h$ takes each positive value once. As $c\to0$ the right side $a(c)$ grows without bound, since $g\ge2$, and the solution must approach 1. ∎

For a binary electrolyte the solution can be written out. With $s=Kc^\circ/c$,

$$\alpha=\frac{-s+\sqrt{s^{2}+4s}}{2}.\tag{30.245}$$

Two consequences follow. Under these premises every weak electrolyte becomes a strong one in high dilution, in the sense that its split fraction approaches 1. And the approach can be far off the range of an experiment. For acetic acid with the constant that Ostwald's table gives below, $\alpha=0.9$ is reached at $c=1.6\times10^{-6}$ mol/L, one mole in 625,000 liters, a solution about 610 times more dilute than the most dilute in his acetic acid table. There premise (iv) also begins to fail: pure water supplies about $10^{-7}$ mol/L of hydrogen ions (modern value), some 7 percent of what the acid supplies.

The square-root rule (30.243) is an approximation, and its error can be stated. From (30.242) it follows that $\sqrt{Kc^\circ/c}=\alpha/\sqrt{1-\alpha}$, so the rule exceeds the true $\alpha$ by the factor $(1-\alpha)^{-1/2}$. The excess is 0.36 percent at $\alpha=0.0071$ and 5.9 percent at $\alpha=0.109$, the ends of the acetic acid table. At $\alpha=0.69$, which appears in another of Ostwald's tables, the rule is 80 percent too high.

#### 4. From conductivity to the split fraction

The equilibrium law is a statement about $\alpha$. A measurement gives $\Lambda$, the molar conductivity that Ostwald writes $\mu_v$. The bridge between them is one more premise: that the ions move with the same mobilities at every dilution, so that

$$\alpha=\frac{\Lambda}{\Lambda_0}=\frac{\mu_v}{\mu_\infty}.\tag{30.246}$$

Ostwald names this premise himself, in April: “Es ist nämlich die molekulare Leitfähigkeit μ der Anzahl der Jonen proportional gesetzt worden. Dies gilt offenbar nur unter der Voraussetzung, dass in den verglichenen Lösungen die Jonen sich unter gleichen Verhältnissen bewegen können” (“For the molecular conductivity μ has been set proportional to the number of the ions. This evidently holds only on the condition that in the solutions compared the ions can move under the same circumstances”, this book's translation). His reason for doubt is the viscosity of the liquid, which a dissolved substance can raise.[^305-3]

With (30.246), equation (30.242) takes the form in which he computes. Writing $m$ for $\mu_v/\mu_\infty$,

$$\frac{m^{2}}{(1-m)\,v}=C.$$

His $m$ is the $\alpha$ of this section, not the molality of §30.2. His tables give $m$ in percent and put that number into the numerator. The printed constant $C$ is therefore $10^4$ times $\alpha^2/\bigl((1-\alpha)v\bigr)$, and $K=C\times10^{-4}$ when $v$ is in liters per mole.

#### 5. The tables of April

<figure id="fig30-17" class="fig gallery">
<a href="img/zpc-1888-p278-ostwald-table.jpg"><img src="img/zpc-1888-p278-ostwald-table.jpg" alt="Page 278 of Ostwald’s paper of 1888: the dilution law and the table for acetic acid." width="1397" height="1900"></a>
<figcaption><strong>Fig. 30.17.</strong> Page 278 of Ostwald’s paper of 1888: the dilution law and the table for acetic acid. <a href="https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2">Internet Archive, sim_zeitschrift_physikalische_chemie_1888_2</a></figcaption>
</figure>

The long memoir is dated April 1888. Ostwald states the form of the law and writes that a binary electrolyte must give the same $C$ at every dilution: “Dies trifft nun vollkommen zu” (this now holds completely, this book's translation). The constant, he adds, stays fixed over a range wider than any in which the formula of dissociation had been or could be tested on gases.[^305-4] The first table is that of acetic acid, computed with $\mu_\infty=360$.

| $v$ (liters) | $\mu_v$ | $m$ (percent) | $C$ as printed |
|---:|---:|---:|---:|
| 4 | 2.566 | 0.712 | 0.1277 |
| 8 | 3.663 | 1.018 | 0.1306 |
| 16 | 5.184 | 1.440 | 0.1315 |
| 32 | 7.271 | 2.020 | 0.1289 |
| 64 | 10.24 | 2.840 | 0.1298 |
| 128 | 14.36 | 3.983 | 0.1292 |
| 256 | 20.13 | 5.588 | 0.1292 |
| 512 | 28.13 | 7.810 | 0.1295 |
| 1024 | 39.28 | 10.91 | 0.1305 |

Between $v=4$ and $v=1024$ the volume changes by a factor of 256 and $m$ by a factor of 15. The mean of the nine printed values, this book's mean, is 0.1297, and the largest departure from it is 1.5 percent. The corresponding $K$ is $1.30\times10^{-5}$. One entry does not follow from its own row: at $v=32$ the printed $\mu_v$ and $m$ give 0.1301, not 0.1289. The difference, 0.9 percent, is within the scatter of the column. The page states no temperature for this table.[^305-5]

The table also shows the square-root rule at work. On quadrupling $v$ from 4 to 16 the conductivity rises by a factor of 2.020. On quadrupling from 256 to 1024 it rises by 1.951, less than 2, because $1-\alpha$ has begun to fall.[^305-5]

Three further tables follow. The means and departures in the last two columns are this book's.

| Acid | $\mu_\infty$ | $v$ (liters) | $m$ (percent) | mean $C$ | largest departure |
|---|---:|---|---|---:|---:|
| acetic | 360 | 4–1024 | 0.71–10.9 | 0.1297 | 1.5 % |
| angelic | 350 | 32–2048 | 4.0–27.8 | 0.517 | 1.1 % |
| α-chloroisocrotonic | 360 | 16–1024 | 14.5–69.3 | 15.36 | 0.7 % |
| o-oxysalicylic (1:2:3) | 350 | 64–2048 | 24.0–76.1 | 11.83 | 0.5 % |

The constants run over a factor of 118 from the weakest acid to the strongest. Ostwald says that the tables were computed from a larger set of measurements “ohne besondere Auswahl” (without special selection, this book's translation), and that the formula applies to weak acids as to strong ones within the range of $m$ from 0.7 to 76 percent.[^305-6]

Two rows need a remark, because the departures in the small table depend on them. For α-chloroisocrotonic acid at $v=1024$ the printed $\mu_v=252.1$ gives $m=70.03$ percent, but the table prints 69.32. The printed $C=15.30$ follows from 69.32. For oxysalicylic acid at $v=2048$ the printed $\mu_v=260.2$ gives $m=74.34$, the table prints 76.10, and $\mu_v$ would have to be 266.35. Again $C$ follows from the printed $m$; from $\mu_v$ it would be 10.52. Which of the two numbers in each row is misprinted cannot be decided from the page. If the printed conductivities are right, the largest departures are 3.4 percent for the one acid and 9.3 percent for the other, not 0.7 and 0.5.[^305-6]

#### 6. What an error of the measurement does to the constant

The constancy of $C$ is a stricter test in some parts of the range than in others. Differentiate the logarithm of $C\propto\alpha^2/(1-\alpha)$:

$$\frac{dC}{C}=\frac{2-\alpha}{1-\alpha}\,\frac{d\alpha}{\alpha}.\tag{30.247}$$

For small $\alpha$ an error of 1 percent in the conductivity gives 2 percent in $C$. At $\alpha=0.90$ the factor is 11, and at $\alpha=0.95$ it is 21. Ostwald states the two cases: an error of measurement of 1 percent changes the constant by more than 12 percent at $m=90$ and by more than 25 percent at $m=95$. His figures agree with the finite change for an error upward, 12.1 and 25.9 percent; an error downward gives 10.1 and 17.6 percent. He concludes that near the limit a secure computation of the constant is no longer possible, and he does not doubt that the formula holds there too.[^305-7]

The limit $\mu_\infty$ enters in another way. For a weak acid, $1-m$ is close to 1 and $C$ is close to $\mu_v^2/(\mu_\infty^2v)$. A wrong $\mu_\infty$ then rescales every value of $C$ by nearly the same factor and leaves the column as constant as before. Ostwald notes that a change of $\mu_\infty$ by a few units has no effect on the result for acetic acid, where the largest conductivity reaches one ninth of the limit. That is so for the constancy. The value of $K$ moves as $\mu_\infty^{-2}$. The test of constancy checks the form of the law and not the scale of the constant.

Whether the test can be trusted also depends on the water. Ostwald's earlier measurements in Riga had given him a constant that fell steadily with dilution. New ones in Leipzig did not. He traced the difference to the water: the Riga water, distilled from river water, held traces of ammonia that neutralized part of the acid. The Leipzig water had a specific conductivity of $1.8$ to $2.0\times10^{-7}$ in his unit.[^305-8]

#### 7. Concentrated solutions

In concentrated solutions, Ostwald reports, the constant comes out regularly too small, the more so the stronger the solution. He names two causes and a third that he sets aside. The molecules take up room, so that $v$ should be replaced by $v-b$, as van der Waals had done for gases. The viscosity changes the resistance to the moving ions, so that the measured conductivity should be multiplied by the viscosity of the solution relative to water. The third cause, the action of the molecules on one another, he does not compute.[^305-9]

He tries the two corrections on butyric acid, with $\mu_\infty=360$, $b=0.1$ liter as a round figure, and viscosities measured at 25 °C.

| $v$ (liters) | $\mu_v$ | $C$ uncorrected | $C$ corrected |
|---:|---:|---:|---:|
| 2 | 1.726 | 0.1152 | 0.1538 |
| 4 | 2.648 | 0.1359 | 0.1554 |
| 8 | 3.870 | 0.1475 | 0.1549 |
| 32 | 7.874 | 0.1530 | 0.1551 |
| 256 | 22.06 | 0.1560 | 0.1560 |
| 1024 | 42.40 | 0.1535 | 0.1535 |

Uncorrected, the constant at $v=2$ lies 25 percent below the values from $v=32$ onward. Corrected, the ten printed values of the full table, of which six are shown, spread over 1.6 percent. At $v=2$ the correction raises $C$ by a factor of 1.335. Of this the viscosity supplies 1.263, the square of the measured 1.124, and the volume 1.053. So the large part of the correction rests on a measured quantity and the small part on the chosen $b$. In one cell of the printed table the corrected conductivity at $v=256$ reads 12.06. At the corrected volume of 255.9 liters this gives 0.0454. The likely reading 22.06 gives 0.1563, close to the printed 0.1560. The table above retains that printed constant. The uncorrected entry at 8 liters also does not follow from its row: 3.870 gives 0.1460, not 0.1475.[^305-10]

The corrections are Ostwald's. They are not part of the law (30.242), and their success for one weak acid does not show that they suffice for a strong electrolyte.

#### 8. Planck in Kiel, February

Max Planck reached the same law by the route of §30.4, without the analogy. His memoir on chemical equilibrium in dilute solutions is dated Kiel, February 1888, a month after Ostwald's note. It applies the condition of §30.4 to a substance that splits into two ions, with $n_0$ molecules of solvent, $n_1$ unsplit molecules and $n_2$ ions of each kind. The condition becomes $n_2^2/(n_0n_1)=K$. In terms of the factor $i$ and the percentage content $P$ of the solution he writes the solution as

$$i=1+\frac{\sqrt{1+2kP}-1}{kP},$$

where $k$ is a constant at fixed temperature and pressure. For a binary electrolyte $\alpha=i-1$, and squaring the root shows that this $\alpha$ satisfies $\alpha^2(kP/2)=1-\alpha$. That is (30.242) with $c$ proportional to $P$. His $K$ is a ratio of numbers of molecules; it differs from the $K$ of this section by the concentration of the water.[^305-11]

Planck first held the formula against vapor pressures, Tammann's near 100 °C, and found a direct contradiction. The factor $i$ computed from them mostly rose with concentration, where the formula makes it fall. He suggested that the equilibrium in a solution might take a very long time to establish itself, as it does in some partly dissociated gases. He published the formula nevertheless, because Arrhenius had shown that $i$ can also be computed from the conductivity, which for a binary electrolyte gives $i=1+\alpha$. That offered another test.[^305-12]

Planck had been testing the law against Kohlrausch's conductivities. He reports why he broke off that test: “las ich eine Notiz von Ostwald, in welcher eine Formel für die Abhängigkeit des Leitungsvermögens von der Verdünnung mitgetheilt ist, die zwar nicht der Form, wohl aber der Sache nach vollkommen übereinstimmt mit der von mir oben gegebenen” (“I read a note by Ostwald in which a formula is communicated for the dependence of the conductivity on the dilution, which agrees completely with the one given by me above, not indeed in form but in substance”, this book's translation). Since Ostwald had reserved a fuller communication, Planck held that he should not anticipate it. He calls the ratio of the two conductivities, which is $\alpha$ here, the “Activitätscoëfficient” of the solution. The word had then another sense than the activity coefficient of today.[^305-12]

He added one remark on the conductivity itself. The conductivity per volume is proportional to $\alpha P$. By the formula above it therefore has the form $a(\sqrt{1+bP}-1)$, with two constants $a$ and $b=2k$. Planck writes that even at moderate dilutions it fits the observations noticeably better than the usual quadratic interpolation. A second approximation agrees considerably better still in the cases he had examined, he says, “und in diesem Umstand sehe ich die kräftigste Stütze für die Theorie” (and in this circumstance I see the strongest support for the theory, this book's translation). Neither form can produce the maximum of conductivity that lithium chloride shows, and for concentrated solutions, he writes, the theory does not suffice. He prints no table of the comparison.[^305-13]

#### 9. March and April: an objection and three answers

The second volume of the *Zeitschrift* carried the dispute. In March 1888 the physicist Eilhard Wiedemann, at Erlangen, attacked the hypothesis that salts of strong acids and strong bases are almost completely split in high dilution, “eine Ansicht, die unseren bisherigen Anschauungen vollkommen widerstreitet” (a view completely at odds with our previous conceptions, this book's translation). He had three objections.[^305-14]

The first concerns Planck's freezing-point formula, $E={\rm const}\cdot n_1/n$, where $E$ is the lowering, $n_1$ the number of dissolved molecules and $n$ that of the solvent. A lowering larger than expected can come from a larger $n_1$. It can also, Wiedemann says, come from a smaller $n$. Water near its freezing point contains clusters, “Eismoleküle” made of several liquid molecules. That makes $n$ smaller, and it explains, he says, why water shows the anomaly and benzene does not.[^305-15] His second objection is that additive properties prove nothing. Arrhenius had argued that many properties of dilute salt solutions are sums of one term for each ion. But heat capacity, molecular volume, refraction and magnetism of solids and pure liquids are sums of atomic terms too, “und doch kann man wohl kaum behaupten, dass die festen Körper und die reinen Flüssigkeiten aus freien Atomen bestehen” (and yet one can hardly maintain that solid bodies and pure liquids consist of free atoms, this book's translation). The third is that theories of conduction in liquids are still too unsettled to carry a proof.[^305-15]

Planck's answer, dated Kiel, April 1888, takes up the first objection. It fails, he writes, because the number $n$ does not matter: “denn der Wert von $E$ wird durch eine Änderung der Molekühlzahl $n$ gar nicht alteriert” (for the value of $E$ is not altered at all by a change of the number of molecules $n$, this book's translation; “Molekühlzahl” is so printed). The argument is short enough to give whole. The constant in the formula is $\vartheta^2/q$, with $q$ the heat of fusion of one molecule of solvent, in units in which the gas constant is absorbed.[^305-16] So

$$E=\frac{\vartheta^{2}}{q}\,\frac{n_1}{n}=\vartheta^{2}\,\frac{n_1}{nq}.\tag{30.248}$$

The product $nq$ is the heat of fusion of the whole solvent, fixed by its weight. Let the solvent consist of clusters of $f$ water molecules each. There are then $n/f$ particles, each with the heat of fusion $fq$, and $nq$ is unchanged. The whole anomaly must therefore be booked on $n_1$. The argument supposes what Planck's formula supposes, a dilute solution in which the solute molecules mix with whatever particles the solvent consists of.[^305-16]

In the modern form of the same formula, (30.65), this is visible at once: $K_f=RT_0^2M_w/L$ contains the molar heat of fusion only through $L/M_w$, the heat of fusion of one gram. Planck adds that he had since shown in general that an equilibrium in infinite dilution does not depend on a polymerization of the solvent, and that it therefore allows no conclusion about the molecules of the solvent, although in moderately dilute solutions the case is different.[^305-16]

Ostwald's answer, dated Leipzig, April 1888, does not use this cancellation. He grants that a false $n$ in the formula would give a proportionally false $n_1$. He then argues from the facts. If water polymerized near the freezing point, no aqueous solution could show a normal lowering unless the solute polymerized in the same proportion; yet non-electrolytes give normal values, and equal numbers of molecules of KCl, K₂SO₄, CuCl₂ and CuSO₄ lower the freezing point by different amounts. Each case would need a further hypothesis, where Arrhenius has one. The two answers reject Wiedemann's proposal by different roads. Planck's says that clusters of the solvent would leave the lowering where it was; Ostwald's treats them as changing it, and shows that the change would not match the facts.[^305-17]

Against the second objection Ostwald replies with logic. Arrhenius, he writes, did not conclude from additive properties to dissociation: “wenn die Stoffe dissociiert sind, müssen die fraglichen Eigenschaften additiv sein, und dieser Schluss und seine erfahrungsmässige Bestätigung wird durch den Einwand gar nicht berührt” (if the substances are dissociated, the properties in question must be additive, and this inference and its confirmation by experience are not touched by the objection at all, this book's translation). The reply answers a charge of false logic. The solids show that additivity can have another cause, so additivity cannot by itself establish the split. It remains a consequence that the hypothesis had to pass.[^305-17]

To the third objection Ostwald answers that in the light of Arrhenius's views the complication of conduction in solutions largely disappears, and that its main problems find a very simple and clear solution.[^305-17]

#### 10. April: the potassium atoms and the siphon

<figure id="fig30-18" class="fig gallery">
<a href="img/zpc-1888-p271-siphon.jpg"><img src="img/zpc-1888-p271-siphon.jpg" alt="Page 271 of Ostwald’s paper of 1888: two vessels joined by a siphon, in a thought experiment." width="1307" height="1900"></a>
<figcaption><strong>Fig. 30.18.</strong> Page 271 of Ostwald’s paper of 1888: two vessels joined by a siphon, in a thought experiment. <a href="https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2">Internet Archive, sim_zeitschrift_physikalische_chemie_1888_2</a></figcaption>
</figure>

The long memoir of April answers a doubt that Ostwald had met among colleagues. “Man scheut sich”, he writes, to regard potassium chloride as split in solution, for “man kann sich nicht denken, dass Kaliumatome, welche einzeln in wässerigen Flüssigkeiten herumschwimmen, nicht auf das Wasser einwirken sollten, um Kaliumhydroxyd und Wasserstoff zu bilden” (one cannot imagine that potassium atoms swimming singly in watery liquids should not act on the water to form potassium hydroxide and hydrogen, this book's translation).[^305-18] His answer has two parts. A substance that reacts readily is one that gives up its parts readily, so strong affinity toward other bodies is no sign of a firm bond within the molecule. And the ions are not the free elements. They carry charges that he calls “enormen” (enormous), as he says Arrhenius had pointed out, and the electric state alters chemical affinity: zinc that hydrochloric acid attacks is protected when it is joined to the positive pole of a suitable cell. When the potassium ions give up their charge at a cathode, they act on the water at once.

He then offers an experiment in thought. Two insulated vessels, $A$ and $B$, hold potassium chloride solution and are joined by a siphon filled with the same solution. A negatively charged body $K$ is brought near $A$. By induction $A$ becomes positive and $B$ negative. Remove the siphon, then the body, and the charges stay where they are. By Faraday's law electricity moves through a solution together with ions, so the positive charge of $A$ means that positively charged potassium atoms in $A$ have no chlorine to match them. And the charges arrive at once, while Kohlrausch's computation gives ions speeds of millimeters in a second. The chlorine that charges $B$ therefore cannot be the chlorine that was bound to the potassium at $A$. It must have been in $B$ already: “es müssen jederzeit überall in der Lösung freie Jonen vorhanden sein, oder der Elektrolyt in der Lösung muss dissociiert sein” (at every time there must be free ions everywhere in the solution, or the electrolyte in the solution must be dissociated, this book's translation).[^305-19]

The argument shows that free carriers of both signs are present throughout. It does not fix how many. The charge that induction places on such a vessel is small. Take $10^{-8}$ coulomb (this book's assumption: 10 picofarad charged to 1000 volts). About $10^{-13}$ mole of ions of each sign carries it, a fraction $10^{-11}$ of the salt in a tenth of a liter of 0.1 mol/L solution. Speed asks for more, but not for much. With one molecule in a million split, such a solution would still pass the charge on within about half a millisecond (the relaxation time $\varepsilon/\kappa$ of modern physics). The size of the split has to come from elsewhere, from the freezing points or the conductivities.

#### 11. June: new freezing points

In June 1888 Arrhenius, then in Leipzig, dated a memoir on freezing points that he had measured at the beginning of the year in Amsterdam, on forty substances, preferring those that had been hardest to reconcile with the theory; van 't Hoff picked the materials for their purity. Its aim was to revisit the cases in which Raoult's older values did not fit the theory. The mean departure of observation from theory, over 35 substances, fell from 22.5 percent with Raoult's values (23.0 by this book's recomputation) to 6.5 and 7.2 percent at Arrhenius's two greatest dilutions. The memoir calls this “less than a third” of the old value. That holds for the root mean square, which is what the printed figures are; for the plain averages of the same columns, 15.5 and 5.7 percent by this book's computation, the ratio is 0.37.[^305-20]

His conclusion is stated for high dilution: “Das van’t Hoffsche Gesetz ist für sehr verdünnte wässerige Lösungen mit grosser Annäherung richtig” (van 't Hoff's law is correct with close approximation for very dilute aqueous solutions, this book's translation), and in electrolytes the ions are to be treated as free molecules. He also prints what does not fit. For salts the agreement falls off markedly as the concentration rises, and in some cases the molecular lowering grows with concentration “während die Dissociationstheorie das Gegenteil fordern würde” (while the theory of dissociation would demand the opposite, this book's translation). His examples are LiCl, CaCl₂, SrCl₂ and MgCl₂, leaving aside the greatest dilutions. For lithium chloride the factor $i$ observed rises from 1.94 to 2.00 between 0.099 and 0.458 mol/L, while the $i$ computed from conductivity falls from 1.80 to 1.70. For two of the others, CaCl₂ and SrCl₂, his computed values are borrowed from the conductivities of the barium salt, which by his account differ by hardly one percent. A conjecture of Planck, that the dissociation might need a long time to reach its end state, Arrhenius rejects because no observation showed the vapor pressure, freezing point, osmotic pressure or resistance of a salt solution changing with time. He puts the cause in the premise of extreme dilution under which the laws were derived.[^305-21] His last sentence is nevertheless: “Nach den neuen Bestimmungen giebt es keinen bekannten Ausnahmefall von Bedeutung” (after the new determinations there is no known exception of importance, this book's translation).[^305-22]

The memoir states the dilution law, and states it for a narrower class than Ostwald's note of January: “Das Verdünnungsgesetz für das Leitungsvermögen schwacher einwertiger Säuren ergiebt sich aus dem van’t Hoffschen Gesetz und aus der Dissociationstheorie. Die Übereinstimmung zwischen Theorie und Erfahrung ist weit grösser als in den entsprechenden Fällen für Gase” (the dilution law for the conductivity of weak monobasic acids follows from van 't Hoff's law and the theory of dissociation; the agreement between theory and experience is far greater than in the corresponding cases for gases, this book's translation). The freezing points could hardly test that law. A weak acid at the concentrations of the freezing experiments is split to a few percent or less. For acetic acid at 0.135 mol/L the lowering is 0.268 °C and the computed $i$ is 1.01; one percent of that lowering is 0.0027 °C, below the total error of about 0.005 °C that Arrhenius states for his thermometry.[^305-22]

#### 12. September: Amsterdam

The broad test came from Amsterdam. Van 't Hoff and L. Th. Reicher dated a paper there in September 1888. They give the law to Ostwald and, shortly after, to Planck: the conclusion was drawn “neulich von Ostwald und kurz nachher von Planck” from Arrhenius's theory, and Ostwald had already tested it in several cases. On the next page, under a dividing line, one of the two writes in the first person that he publishes the measurements because Ostwald had kindly held back Ostwald's own publications on the subject until the writer's study, of which Ostwald had learned by chance, had arrived.[^305-23]

Their law is $m^2/\bigl(v(1-m)\bigr)=K$, which is (30.242) with $v$ in liters and $\alpha=m$. They took $\mu_\infty$ for each acid from the conductivity of its sodium salt, which in dilute solution is nearly completely split, corrected by the known difference between a sodium compound and a hydrogen compound, and they prepared water by distillation over phosphoric acid to remove ammonia, because their dilutions reach one ten-thousandth normal. One constant is fixed for each table from its measurements; the table then sets the observed percentage of split molecules beside the computed one. For acetic acid at 14.1 °C, with $\log K=5.25-10$, that is $K=1.78\times10^{-5}$:[^305-24]

| $v$ (liters) | $\mu$ | $100m$ observed | $100m$ computed |
|---:|---:|---:|---:|
| 0.994 | 1.27 | 0.402 | 0.42 |
| 15.9 | 5.26 | 1.66 | 1.67 |
| 1500 | 46.6 | 14.7 | 15.0 |
| 7480 | 95.1 | 30.1 | 30.5 |
| 15000 | 129 | 40.8 | 40.1 |

The volume runs over a factor of 15,000. At $v=15000$ (30.245) gives 40.0 percent, against the printed 40.1. Further tables cover acetic acid at 19.1 °C, butyric acid at two temperatures, and benzoic, shikimic, formic and monochloroacetic acid. In the last of these the split fraction reaches 96.3 percent observed against 97.1 computed at $v=20{,}700$ liters. The authors note that for formic and monochloroacetic acid they had to use unplatinized electrodes, which made the measurements less certain. The agreement looks close, but (30.247) has the factor 28 there: the observed row by itself would give $K=1.21\times10^{-3}$, 24 percent below the table's $1.58\times10^{-3}$. The authors close by calling this an excellent confirmation of Ostwald's dilution law and add: “kein einziger Fall von gewöhnlicher Dissociation ist innerhalb so weiter Grenzen geprüft worden” (not a single case of ordinary dissociation has been tested within such wide limits, this book's translation).[^305-25]

One comparison shows what the tests did and did not settle. At $v$ near 16 the two laboratories measured nearly the same conductivity for acetic acid, 5.184 in Leipzig and 5.26 in Amsterdam at 14.1 °C. Their constants differ by a factor of 1.37. Most of that comes from the limit: Ostwald took $\mu_\infty=360$, the Amsterdam table 316, and $(360/316)^2=1.30$. The two units are taken here to be the same, which the pages cited here do not state. Ostwald states 25 °C for his resistance measurements where he describes the viscosities of butyric acid, and the Amsterdam limit rises with temperature, from 316 at 14.1 °C to 335 at 19.1 °C. Carried on linearly to 25 °C, the Amsterdam limit would be 357, close to Ostwald's 360. Why the two conductivities nearly agree although the temperatures differ cannot be decided from these pages. Each series has a constant $C$, and the two values of $K$ for acetic acid differ by 37 percent.[^305-5][^305-24]

#### 13. Salts (this book's computation)

The tables of 1888 are tables of acids. What does the law give for a salt? Arrhenius's memoir of June prints, for sodium chloride, the factor $i$ computed from conductivity at five concentrations. With $\alpha=i-1$ one can form the quantity that (30.242) says is constant.[^305-26]

| $c$ (mol/L) | 0.047 | 0.117 | 0.194 | 0.324 | 0.539 |
|---|---:|---:|---:|---:|---:|
| $i$ from conductivity | 1.88 | 1.84 | 1.82 | 1.79 | 1.74 |
| $\alpha^2c/\bigl((1-\alpha)c^\circ\bigr)$ | 0.30 | 0.52 | 0.72 | 0.96 | 1.14 |

With the limit that Arrhenius used, the quantity rises by a factor of 3.8. An error of measurement of 1 percent in $\alpha$ does not account for this, since the factor of (30.247) lies between 9.3 and 4.8 here and such an error moves the quantity by less than 10 percent. A limit larger or smaller by 5 percent changes the factor to 4.5 or 2.8 and leaves a rise.

The limit is the weak point, and the law must be given its best case. Treat both $K$ and $\Lambda_0$ as unknown and fit them to the five values. With $\Lambda_0$ lowered by 10.85 percent and $K=2.16$, the law reproduces the five values of $i$ within 0.008. The largest absolute difference is about 0.00783 at 0.117 mol/L. Rounding the reduction to 11 percent and the constant to 2.2 raises the maximum to about 0.00813 at 0.0467 mol/L. Rounding to two decimals allows only 0.005, but an error of 1 percent in $\alpha$ is 0.007 to 0.009. With an error of that size, which is assumed here and not printed, these five numbers do not exclude the law. The price lies outside them. The fitted law lets the molar conductivity rise by only 2 percent between 0.047 mol/L and zero concentration, while the limit that Arrhenius used requires a rise of 14 percent. The decision rests on conductivities at higher dilution, which the table does not print. Planck's formula for the conductivity, with its two constants, is a fit of this two-constant kind; he prints no table from which its limit could be compared. Arrhenius did not form this quantity for any salt, and no statement of 1888 or 1889 that the law fails for salts was found in volumes 2 to 4 of the *Zeitschrift*.[^305-26]

If the limit is Arrhenius's, one or more of the premises fails for this salt. The two suspects are the ideal solution and the constant mobility. The reason lies in the range of the electric force (modern physics, stated without proof beyond the estimate). Molecules that attract one another at short range, with an energy that falls off like $1/r^6$, feel their near neighbors; the sum over the distant ones, $\int r^{-6}\,4\pi r^2dr$, converges, so their effect on $\mu_j$ is proportional to the concentration and vanishes in high dilution, which leaves the $\ln c_j$ of premise (ii). The energy of two charges falls off as $1/r$, and the sum over the distant ions of one sign grows as the square of the radius. It stays finite only because ions of the two signs compensate, and the compensation is a property of the whole solution, which changes with its concentration. In water at 25 °C the energy of two unit charges equals $k_{\rm B}T$ at a distance of 0.715 nm, and the distance over which the other ions screen a charge is 9.6 nm at 0.001 mol/L, 3.0 nm at 0.01 mol/L and 0.96 nm at 0.1 mol/L. Over the concentrations of the sodium chloride table the screening distance runs from 1.4 nm down to 0.41 nm, the same order as the 0.715 nm. Debye and Hückel computed the leading effect of this compensation in 1923, 35 years after the events of this section, and found a correction to $\mu_j$ that varies as $\sqrt c$.

### Consequence

By September 1888 the split of a weak acid had passed a test that could have failed. One constant for each acid reproduced its conductivity over a range of volumes that reached a factor of 15,000 in Amsterdam, and the law behind it had been derived from the second law by Planck and carried over from gases by Ostwald. The hypothesis of free ions now predicted a number, the constant $K$, that a measurement at another dilution could contradict.

The pages of 1888 also show limits. The test held for acids that are split in part. Its constancy did not fix the scale of $K$. In concentrated solutions Ostwald needed corrections for volume and viscosity. For some salts the freezing points of June departed from theory in the wrong direction, and the law, applied to sodium chloride with the limit then in use, gives a quantity that rises almost fourfold. These five values cannot decide whether the law fails there or only the limit (subsection 13). That a theory of strong electrolytes must include forces that reach across many molecules follows from the range of the electric force (later physics, estimated above), and not from this table.

The law says what fraction of the molecules has split. It says nothing about what the pieces do. An ion that carries charge moves in a field, and it also moves without one, from a place where it is crowded to a place where it is not. How fast it does so, and what happens when the two ions of a salt would move at different rates, is the subject of the next section.

## 30.6 Leipzig, July 1888. Two ions that must travel together

### Situation

<figure id="fig30-19" class="fig gallery">
<a href="img/nernst-perscheid-1906.jpg"><img src="img/nernst-perscheid-1906.jpg" alt="Walther Nernst, photograph by Nicola Perscheid, 1906." width="871" height="1345"></a>
<figcaption><strong>Fig. 30.19.</strong> Walther Nernst, photograph by Nicola Perscheid, 1906. <a href="https://commons.wikimedia.org/wiki/File:Walther_Nernst_by_Nicola_Perscheid_1906.jpeg">Commons, File:Walther Nernst by Nicola Perscheid 1906.jpeg</a></figcaption>
</figure>

In July 1888 Walther Nernst dated, at the physical-chemical laboratory in Leipzig, a paper on the motion of dissolved bodies. Its first part, on diffusion, went out with an issue of the *Zeitschrift für physikalische Chemie* on 11 September.[^306-1] Nernst was 24 years old. Born at Briesen in West Prussia on 25 June 1864, Nernst had attended the Gymnasium at Graudenz and then studied at Zürich, Berlin and Graz. A doctorate from Würzburg, dated May 1887, treated electric effects that appear in a metal plate when heat flows through it in a magnetic field. The dissertation records joint work on these effects with A. von Ettingshausen of Graz and thanks Friedrich Kohlrausch for the use of the Würzburg laboratory. From 1887 Nernst was assistant to Wilhelm Ostwald in Leipzig; by Ostwald's later recollection it was Arrhenius who had brought the two together at Graz (§30.2).[^306-2]

The problem of the paper can be put in two sentences. A salt in solution has two kinds of ion, and §30.1 showed that under an electric field they move at different speeds. When the same salt spreads from a concentrated solution into water, it spreads with one speed, described by one coefficient.

That coefficient comes from A. Fick, who proposed in 1855 (Berthollet had probably stated the rule in 1803, as Nernst notes[^306-4]) that the amount of salt crossing a surface in unit time is proportional to the area and to the slope of the concentration. Fick built the law on Fourier's treatment of the flow of heat.[^306-3] Nernst wrote it for a diffusion cylinder of cross-section $q$, over a time $z$, as

$$S=-k'qz\,\frac{dc}{dx}, \tag{30.301}$$

where $S$ is the amount of salt that passes, $c$ the concentration and $k'$ a constant of the substance in the given solvent, the diffusion coefficient. Nernst's judgment of the law was that it “ist rein formaler Natur und sagt nichts über die Natur der bei der Hydrodiffusion in Wirksamkeit tretenden Kräfte aus” (is of a purely formal nature and says nothing about the nature of the forces that act in hydrodiffusion; this book's translation).[^306-4] The coefficient had to be measured for each substance. No convincing law connected it with any other property of the body. A link with electrical conduction had been suspected several times, first probably by G. Wiedemann, and Long (1880) and Lenz (1882) among others had concluded from experiments that there is one.[^306-6]

What had changed since 1855 was that two other properties now seemed to carry the needed information. Van 't Hoff had given dissolved molecules a pressure that follows the gas laws (§29.6), so a difference of concentration could be read as a difference of pressure, and a difference of pressure as a force. Kohlrausch had computed, from conductivities and from Hittorf's transport numbers, how fast each kind of ion moves under a given force. A force and a speed per unit force give a speed. If Arrhenius's ions exist, the coefficient of a dilute salt should follow from electrical measurements alone, with no free constant.

This made diffusion a test. A dissociation that produced two neutral parts would let the faster part run ahead of the slower one, and the two would be found in different places after some days. Arrhenius made the point some years later, in the dispute of 1892 that §30.8 reports: against Planck, who had assumed a dissociation without saying that the parts are charged, Arrhenius objected that an ordinary dissociation, unlike an electrolytic one, cannot be reconciled with the facts of diffusion.[^306-5] In 1888 the question had a positive form. Charged parts cannot run far ahead of one another. What, then, does the salt as a whole do, and at what rate?


<figure id="fig30-20" class="fig gallery">
<a href="img/nernst-dissertation-1887-title.jpg"><img src="img/nernst-dissertation-1887-title.jpg" alt="Title page of Nernst’s Würzburg doctoral dissertation, printed in Leipzig in 1887." width="1142" height="1900"></a>
<figcaption><strong>Fig. 30.20.</strong> Title page of Nernst’s Würzburg doctoral dissertation, printed in Leipzig in 1887. <a href="https://archive.org/details/IA41549819_0210">Internet Archive, IA41549819_0210</a></figcaption>
</figure>
### Work

#### 1. A force on a dissolved substance

<figure id="fig30-21" class="fig gallery">
<a href="img/nernst-dissertation-1887-figures.jpg"><img src="img/nernst-dissertation-1887-figures.jpg" alt="Plate of the dissertation, Figs. 1 to 3: the circuit, the magnet poles and the metal plate." width="600" height="640"></a>
<figcaption><strong>Fig. 30.21.</strong> Plate of the dissertation, Figs. 1 to 3: the circuit, the magnet poles and the metal plate. <a href="https://archive.org/details/IA41549819_0210">Internet Archive, IA41549819_0210</a></figcaption>
</figure>

Nernst began with substances that do not split, and the argument for them carries over to ions. In a diffusion cylinder of cross-section $q$ let the osmotic pressure at position $x$ be $p$. The slab between $x$ and $x+dx$ is pushed by $p\,q$ from one side and $(p+dp)\,q$ from the other, so the dissolved substance in it receives the force $-q\,dp$. The slab holds $q\,dx\,c$ moles. The force on one mole is therefore

$$-\frac{1}{c}\,\frac{dp}{dx}.\tag{30.302}$$

In a gas the pressure equalizes almost at once, whereas diffusion in a liquid can take many days. Nernst drew the consequence: the dissolved molecules meet large frictional resistances, “so müssen wir annehmen, dass der Bewegung der letzteren sich bedeutende Reibungswiderstände entgegen stellen” (so we must assume that considerable frictional resistances oppose the motion of the latter; this book's translation).[^306-6] A mole then does not keep accelerating. It moves at the speed at which friction balances the driving force. Let $K$ be the force needed to move one mole at 1 cm/s. The terminal speed in cm/s is the force divided by $K$, and the amount crossing is speed times concentration times area times time:

$$S=-\frac{qz}{K}\,\frac{dp}{dx}.$$

With $p=p_0c$, where $p_0$ is the osmotic pressure at unit concentration, this is

$$S=-\frac{qz\,p_0}{K}\,\frac{dc}{dx},\qquad k'=\frac{p_0}{K}.\tag{30.303}$$

Equation (30.303) has the form of (30.301). Fick's law comes out as a result, with its coefficient split into two parts: a pressure that van 't Hoff's law supplies for every substance alike, and a friction that belongs to the substance. The premises are three. The solution is so dilute that the dissolved molecules rub against the solvent and seldom against one another, so that $K$ does not depend on $c$. The dissolved substance does not polymerize, so that $p$ is proportional to $c$. The solvent does not stream. The third premise is not stated in the paper. Under these premises, Nernst wrote of Fick's law that “dasselbe beansprucht hiernach für verdünnte Lösungen strenge Gültigkeit” (it accordingly claims strict validity for dilute solutions; this book's translation).[^306-7]

In modern symbols the same content reads as follows. The chemical potential of a dilute solute is $\mu=\mu^\circ+RT\ln(c/c^\circ)$, by (30.63). The force on a mole is $-d\mu/dx=-(RT/c)\,dc/dx$. If $f$ is the friction coefficient of one mole, force per speed in SI units, the flux $J$, in moles per square meter and second, is

$$J=-\frac{RT}{f}\,\frac{dc}{dx},\qquad D=\frac{RT}{f}.\tag{30.304}$$

The pressure $p_0$ of the paper is $RT$ expressed in the units of the day. Nernst took it from gas densities: 23080 kilograms weight per square centimeter at 0 °C for one mole in one cubic centimeter, multiplied by $(1+0.00367\,t)$ at $t$ degrees Celsius.[^306-8] One page of the paper prints 0.0367 in this factor; later pages have 0.00367, which is the reciprocal of 273.[^306-9]

The formula can be run backwards: a measured coefficient gives the friction. With $k$ in cm² per day, the unit of the tables, the paper finds $K=1.99\times10^9\,(1+0.00367\,t)/k$ kilograms weight. For urea at 7.5° with $k=0.81$ this is $2.5\times10^9$, the weight of 2.5 million metric tons needed to drag one mole, 60 grams, through water at one centimeter per second. For cane sugar it is $6.7\times10^9$ and for albumin $33\times10^9$. The eight entries of the paper's two tables agree with a recomputation within 2.5 percent. Nernst concluded that the friction grows with the molecular weight, but more slowly than the weight does.[^306-10]

#### 2. The friction of an ion

For an ion the friction does not have to be found from diffusion. It can be taken from the electric current. In a field every ion reaches a speed at which friction balances the electric force, and the conductivity counts those speeds (§30.1, (30.1)). The force on one mole of univalent ions in a known field is known: it is the charge $\mathsf F$ of a mole times the field. Speed divided by force is then a property of the ion and the solvent, whatever produced the force.

The step “whatever produced the force” is a premise. It says that the water resists an ion pushed by a difference of concentration exactly as it resists the same ion pulled by a field. Nernst used it without remark. Its justification through the statistics of the motion of a single particle is later knowledge (Einstein, 1905).

Nernst expressed the friction of an ion as a force $J_{\rm N}$ in kilograms weight per mole at 1 cm/s. (The paper writes $J$ with a subscript for anion or cation; the letter $J$ without the subscript N is the flux here.) With the ionic mobility $u$ in Kohlrausch's unit, referred to mercury, the paper gives

$$J_{\rm N}=\frac{0.8917\times10^{4}}{u}\ \text{kg}.\tag{30.305}$$

Kohlrausch's mobilities of 1885 refer to a particular dilution at which not every molecule of the salt is split. The theory is meant for complete splitting, the limit of great dilution. Nernst therefore multiplied all the mobilities by 1216/1047 = 1.16, the ratio that Kohlrausch's measurements give for potassium chloride between extreme dilution and the dilution of the table. One factor for every ion assumes that every salt of the list is split in the same proportion at that dilution. The assumption is this book's way of stating what the single factor does.[^306-11] The numbers that resulted, in units of $10^{-7}$, are these:

| Cation | K | NH₄ | Na | Li | Ag | H |
|---|---:|---:|---:|---:|---:|---:|
| $u$ | 60 | 58 | 37 | 28 | 49 | 315 |

| Anion | Cl | Br | I | NO₃ | ClO₃ | C₂H₃O₂ | OH | formate | benzenesulfonate |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $v$ | 63 | 64 | 64 | 56 | 49 | 30 | 166 | 43 | 27 |

Three of the anion values, for bromide, formate and benzenesulfonate, Nernst computed from Ostwald's measurements.[^306-12] From p. 620 of the paper on, $u$ belongs to the cation and $v$ to the anion. These are speeds under equal forces. For univalent ions they are also in the ratio of the speeds in one field, because the forces that one field exerts on the two ions have equal size.

#### 3. The flux of one ion

The modern statement of what subsections 2 and 1 supply together is one equation for each kind of ion. Let the solution contain ions of concentrations $c_+$ and $c_-$, with charge numbers $z_+$ and $z_-$, both counted as positive, and let $\varphi$ be the electric potential. The premises are these. Temperature and pressure are uniform. Each ion is an ideal dilute solute, present in a positive concentration. Its friction is the same for the force from the concentration and for the force from the field. Ions do not act on one another except through $\varphi$. The solvent does not stream.

The force on a mole of cations is $-\nabla\mu_+-z_+\mathsf F\,\nabla\varphi$: the first term is the osmotic force, the second the electric one, directed down the potential for a positive charge. For anions the second term has the opposite sign. Multiplying the force by the speed per unit force $1/f_\pm$ and by the concentration gives the flux. With $D_\pm=RT/f_\pm$ as in (30.304),

$$J_\pm=-D_\pm\bigl(\nabla c_\pm\pm z_\pm c_\pm\,\mathsf F\,\nabla\varphi/RT\bigr).\tag{30.306}$$

The same friction fixes the mobility. In a uniform solution in a field of strength $|\nabla\varphi|$ the concentration term vanishes, and the speed of an ion is $J_\pm/c_\pm$, of size $D_\pm z_\pm\mathsf F|\nabla\varphi|/RT$. The mobility $u_\pm$ is that speed divided by the field strength, so that

$$D_\pm=\frac{RT\,u_\pm}{z_\pm\mathsf F}.\tag{30.307}$$

Two features of (30.307) matter below. A doubly charged ion with the same mobility as a singly charged one has half the diffusion coefficient, because the field pulls it twice as hard. And the relation turns a conductivity measurement, which gives $u_\pm$ through (30.1) and (30.2), into the diffusion coefficient that the ion would have if it were free to move alone. No ion in a solution of one salt is free to move alone.

#### 4. Two ions, one speed

<figure id="fig30-22" class="fig drawn">
<a href="fig/two-ions.svg"><img src="fig/two-ions.svg" alt="Arrows for the speeds of hydrogen and chloride ions. Alone, under the same force, hydrogen is five times as fast. Together, without current, both move at one speed between the two." width="600" height="700"></a>
<figcaption><strong>Fig. 30.22.</strong> Modern reconstruction for hydrochloric acid, with the mobilities 315 and 63 of 1888 in the unit of that paper. The arrows are to scale. The electric field that the difference of speeds builds up gives both ions the speed 2·315·63/(315 + 63) = 105. </figcaption>
</figure>

The paper states the difficulty with hydrochloric acid. Bring two solutions of different concentration into contact. Both ions are present in equal amounts in each, so both are under the same osmotic pressure and feel the same force from it. The hydrogen ion, however, moves faster than the chloride ion under the same force; Nernst says about six times as fast.[^306-13] The table of speeds in the same paper gives $315/63=5.0$. The page does not say which other value the “six” comes from. At the first moment, then, more hydrogen than chloride crosses the boundary. The dilute side gains an excess of positive charge and the concentrated side keeps an excess of negative charge.

This cannot go far. Nernst's ground was electrostatic: “Nun verlangt aber das Grundgesetz der Elektrostatik, dass im Innern eines Leiters freie Elektrizität nicht bestehen kann” (now the fundamental law of electrostatics requires that no free electricity can exist in the interior of a conductor; this book's translation). Applied to an electrolyte, the paper continues, this means that the two ions are always present in equivalent amounts in the interior of the solution. So forces must be added to the osmotic ones which “das langsamer wandernde Jon beschleunigen, das schneller wandernde verzögern, so dass die Geschwindigkeit der beiden Jonen gleich wird” (speed up the more slowly moving ion and slow down the faster one, so that the velocity of the two ions becomes equal; this book's translation). The charges that exert these forces sit, in Nernst's account, on the surface of the diffusing liquid.[^306-14]

**Nernst's computation.** Nernst wrote $P$ for the potential of these charges and required that the two ions move with equal speed.[^306-15] For univalent ions, with $p$ the common osmotic pressure, the condition is

$$u\left(\frac1c\frac{dp}{dx}-\frac{dP}{dx}\right)=v\left(\frac1c\frac{dp}{dx}+\frac{dP}{dx}\right).\tag{30.308}$$

The left side is, up to the friction factor, the speed of the cation and the right side that of the anion, each counted positive toward smaller $x$. Solving for the field gives

$$\frac{dP}{dx}=\frac1c\,\frac{u-v}{u+v}\,\frac{dp}{dx}.\tag{30.309}$$

The signs show that Nernst's $P$ is minus the modern potential, $P=-\varphi$. Putting (30.309) back into either side, and using (30.305) for the frictions, Nernst found that both ions cross at the same rate,

$$S=-1.121\times10^{-4}\,qz\,p_0\,\frac{2uv}{u+v}\,\frac{dc}{dx},\tag{30.310}$$

and that for dilute salt solutions too Fick's law “ebenfalls strenge Gültigkeit besitzt” (likewise has strict validity).[^306-15] At 18 °C the coefficient in cm² per day is

$$k=\frac{uv}{u+v}\times0.04768\times10^{7}.\tag{30.311}$$

The letter $R$ does not occur in the paper. The modern form $D=2RT\,u_+u_-/[\mathsf F(u_++u_-)]$ is (30.311) rewritten.

The argument is a balance of forces on each ion, with the condition of equal speed imposed by hand on a quantity, $P$, that the paper does not otherwise determine. What it leaves unsaid is why equal speed and not merely a small difference of speed is required, and what happens to the solvent. The flux equations close the first gap.

**The modern proof.** Take one salt that splits completely into $\nu_+$ cations and $\nu_-$ anions, so that $\nu_+z_+=\nu_-z_-$, and let $c$ be the concentration of the salt in formula units. Two conditions are added to the premises of (30.306). *Local neutrality*: at every point $z_+c_+=z_-c_-$, so that $c_\pm=\nu_\pm c$. This is an approximation, tested in subsection 5. *No current*: no wire or electrode draws charge from the diffusion cylinder, so that $z_+J_+=z_-J_-$. Write $\psi=\mathsf F\varphi/RT$, a potential measured in units of $RT/\mathsf F$, which is 25.1 mV at 18 °C. Insert (30.306) into the condition of no current:

$$z_+D_+\nu_+\bigl(\nabla c+z_+c\,\nabla\psi\bigr)=z_-D_-\nu_-\bigl(\nabla c-z_-c\,\nabla\psi\bigr).$$

The common factor $\nu_+z_+=\nu_-z_-$ cancels. Collecting the field terms,

$$(z_+D_++z_-D_-)\,c\,\nabla\psi=-(D_+-D_-)\,\nabla c,$$

so that

$$\nabla\varphi=-\frac{RT}{\mathsf F}\,\frac{D_+-D_-}{z_+D_++z_-D_-}\,\nabla\ln c.\tag{30.312}$$

Now put (30.312) into the cation flux and divide by $\nu_+$ to obtain the flux of salt $J$:

$$J=-D_+\nabla c\left(1-z_+\frac{D_+-D_-}{z_+D_++z_-D_-}\right).$$

The bracket is

$$\begin{aligned}&\frac{z_+D_++z_-D_--z_+D_++z_+D_-}{z_+D_++z_-D_-}\\&\quad=\frac{D_-(z_++z_-)}{z_+D_++z_-D_-}.\end{aligned}$$

Hence

$$J=-D\,\nabla c,\qquad D=\frac{D_+D_-(z_++z_-)}{z_+D_++z_-D_-}.\tag{30.313}$$

The same $J$ follows from the anion flux, as the condition of no current requires. Fick's law with a coefficient independent of concentration is a result under these premises. It was not put in.

**Where the salt's coefficient lies.** Invert (30.313):

$$\frac1D=\frac{z_-}{z_++z_-}\,\frac1{D_+}+\frac{z_+}{z_++z_-}\,\frac1{D_-}.\tag{30.314}$$

The two weights are positive and add to one, so $1/D$ is a weighted mean of $1/D_+$ and $1/D_-$. A weighted mean lies between the two values. Therefore $D$ lies between $D_+$ and $D_-$: the salt is slower than its faster ion and faster than its slower ion. For equal charges the weights are one half each, and $D$ is the harmonic mean, $2D_+D_-/(D_++D_-)$. A harmonic mean is pulled toward the smaller number. If $D_+$ becomes much smaller than $D_-$, $D$ approaches $2D_+$, twice the slower ion's own value, however fast the other ion is.

For hydrochloric acid with the speeds above, $D$ is one third of the hydrogen ion's own coefficient and $5/3$ of the chloride ion's. The field does both jobs that Nernst described. It points so as to hold the hydrogen ion back and to drag the chloride ion along. For potassium chloride, with 60 against 63, the two ions nearly keep pace unaided, the field is small, and $D$ is within 0.1 percent of the arithmetic mean.

#### 5. How good is neutrality?

The derivation assumed $z_+c_+=z_-c_-$ and then found a field. A field that changes from place to place has charges as its source, so the two statements cannot both be exact. The question is how large the missing charge is compared with the charge of either kind of ion. The check that follows is modern. It computes the field under the assumption of neutrality, asks what charge density that field requires, and compares. It tests that the assumption is consistent with its own result; it is not a derivation of neutrality.

Take a boundary layer of thickness $\ell$ in which $\ln c$ passes smoothly from its value on one side to its value on the other, as $\tfrac12\Delta\tanh(x/\ell)$ does about the middle value, with $\Delta=\ln(c_{\rm I}/c_{\rm II})$ and $c_{\rm I}$ the larger concentration. The Poisson equation gives the charge density as $\rho_{\rm el}=-\varepsilon\,d^2\varphi/dx^2$, where $\varepsilon$ is the permittivity of water. For one univalent salt, (30.312) gives

$$\left|\frac{\rho_{\rm el}}{\mathsf Fc}\right|=\frac{\varepsilon RT}{\mathsf F^2c}\,\frac{|D_+-D_-|}{D_++D_-}\,\left|\frac{d^2\ln c}{dx^2}\right|=2\,\frac{|D_+-D_-|}{D_++D_-}\,\lambda^2\left|\frac{d^2\ln c}{dx^2}\right|,\tag{30.315}$$

with $\lambda^2=\varepsilon RT/(2\mathsf F^2c)$. The length $\lambda$ is the screening length of Debye and Hückel (1923), which is later knowledge. For the profile named, $|d^2\ln c/dx^2|$ is at most $0.385\,\Delta/\ell^2$. Take hydrochloric acid, 0.1 and 0.01 moles per liter, a layer of 1 mm, and a permittivity of 80 times that of the vacuum. The largest field is 19 V/m. At the lower concentration $\lambda=3.0$ nm, and the excess charge is at most $1.1\times10^{-11}$ of $\mathsf Fc$. The ratio scales as $(\lambda/\ell)^2$. In a layer 10 nm thick it would be 0.11, and neutrality would no longer be a good approximation there.

So the field that holds the two ions together is produced by an excess of one of them that no chemical analysis of the solution would find. This is the sense in which the two ions “must travel together”. The requirement is not that no charge ever separates. It is that a separation of one part in $10^{11}$ already produces a field large enough to stop further separation.

#### 6. Twenty salts

<figure id="fig30-23" class="fig gallery">
<a href="img/zpc-1888-p627-nernst-table3.jpg"><img src="img/zpc-1888-p627-nernst-table3.jpg" alt="Page 627 of Nernst’s paper of 1888: the first part of Table 3, observed and theoretical diffusion coefficients." width="1314" height="1900"></a>
<figcaption><strong>Fig. 30.23.</strong> Page 627 of Nernst’s paper of 1888: the first part of Table 3, observed and theoretical diffusion coefficients. <a href="https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2">Internet Archive, sim_zeitschrift_physikalische_chemie_1888_2</a></figcaption>
</figure>

The test is Table 3 of the paper. For twenty acids, bases and salts Nernst collected diffusion coefficients measured by J. D. R. Scheffer, Schumeister, de Heen and Wroblewski, together with values that Stefan had computed from Graham's experiments. Nernst reduced each to 18 °C, averaged the values of each observer and then averaged the observers, and set beside the mean the value from (30.311).[^306-16] The temperature reduction is Nernst's own too: 2.6 percent per degree for salts and 2.4 percent for acids and bases, taken from the temperature coefficients of the mobilities. The columns “measured” and “theory” below are as printed, in cm² per day. The last column, computed for this book, is the measured mean divided by the theoretical value, less one.

| Electrolyte | Measured | Theory | Deviation, percent |
|---|---:|---:|---:|
| HCl | 2.30 | 2.49 | −7.6 |
| HNO₃ | 2.22 | 2.27 | −2.2 |
| KOH | 1.85 | 2.10 | −11.9 |
| NaOH | 1.40 | 1.45 | −3.4 |
| NaCl | 1.08 | 1.12 | −3.6 |
| NaBr | 1.10 | 1.13 | −2.7 |
| NaI | 1.05 | 1.12 | −6.3 |
| NaNO₃ | 1.03 | 1.06 | −2.8 |
| sodium formate | 0.95 | 0.95 | 0.0 |
| sodium acetate | 0.78 | 0.79 | −1.3 |
| sodium benzenesulfonate | 0.74 | 0.74 | 0.0 |
| KCl | 1.29 | 1.47 | −12.2 |
| KBr | 1.40 | 1.48 | −5.4 |
| KI | 1.34 | 1.48 | −9.5 |
| KNO₃ | 1.22 | 1.38 | −11.6 |
| NH₄Cl | 1.30 | 1.44 | −9.7 |
| LiCl | 0.97 | 0.92 | +5.4 |
| LiBr | 1.05 | 0.93 | +12.9 |
| LiI | 0.94 | 0.93 | +1.1 |
| AgNO₃ | 1.27 | 1.25 | +1.6 |

Nernst's verdict was that the agreement “lässt nichts zu wünschen übrig” (leaves nothing to be desired; this book's translation). The mean deviation, the paper says, lies wholly within the errors due to the measurement of the diffusion coefficient, to the imperfect knowledge of $u$ and $v$, and to the circumstance that the theoretical value may in many cases hold only for greater dilutions than those of the measurements.[^306-17]

This book's figures for the table are these. The mean of the deviations with their signs is −3.5 percent. The mean of their sizes is 5.6 percent, and the largest is 12.9 percent, for lithium bromide. Fourteen measured values lie below theory, four above, and two agree to the printed digit. Ten of the twenty lie within 5 percent and fourteen within 8 percent. Nernst put the probable error of a measured coefficient at no less than 5 to 8 percent, and that of $u$ and $v$ at 2 to 3 percent in general.[^306-18] So six of the twenty differ from theory by more than the larger of the author's error bounds: KOH, KCl, KI, KNO₃, NH₄Cl and LiBr.

A good agreement does not show that no other rule would do as well. The harmonic mean in (30.311) can be tried against other ways of combining two speeds, each scaled so that it agrees with (30.311) when $u=v$. With the theoretical value recomputed from the speeds, the mean size of the deviation is 5.5 percent for the harmonic mean, 10.1 percent for the geometric mean $\sqrt{uv}$, 14.7 percent for the arithmetic mean $(u+v)/2$, and 25 percent for the rule that the salt spreads with the coefficient of its slower ion alone. Allowing each rule one factor fitted to the twenty values gives 5.1, 9.8, 21 and 18 percent. The comparison is this book's. The data prefer the harmonic mean among these four by a factor of about two in the deviation. It does not follow that no fifth rule fits better. The harmonic mean is singled out by the derivation, which needs no fitted factor: the best such factor, 0.96, differs from 1 by less than the scatter.

Some printed numbers do not recompute. For hydrochloric acid the difference column gives −0.26 where 2.30 less 2.49 is −0.19, and for nitric acid −0.03 where the printed values give −0.05. One reduced coefficient for lithium chloride is printed as 0.93; from the measured 0.65 at 5.4° the reduction gives 0.97.[^306-19] The text on p. 629 has a larger slip. Nernst names as striking that the potassium compounds “sämtlich grössere k aufweisen, als der theoretischen Formel entspricht” (all show larger $k$ than corresponds to the theoretical formula; this book's translation). In the table all five potassium rows have measured values *smaller* than theory.[^306-20] The table and the sentence cannot both be right, and the five pairs of numbers in the table recompute.

On the same page Nernst argued that measurements made at finite concentration would differ little from the limit, in all likelihood and in most cases by less than 1 percent, for a salt with a large coefficient of activity, in a cylinder where the concentration nowhere exceeds a tenth of the normal solution.[^306-21] Many of the entries in the table were measured at concentrations from 0.5 to 3.7 times normal. For these the argument of the page gives no bound.

**What the factor two does.** In (30.313) with equal charges, both ions are pushed by their own osmotic pressure. Suppose instead that one formula unit counted as a single particle, pushed once, and dragged the friction of both ions. Then $D$ would be $RT/(f_++f_-)=D_+D_-/(D_++D_-)$, exactly half the harmonic mean. Every theoretical number in the table would be halved, and the measured values would exceed theory by a mean of 93 percent. The argument is this book's, and its premise is artificial: an unsplit molecule would have a friction of its own, which conductivity does not give. What the comparison shows is narrower. If the frictions are taken from the ions, the data require that each ion be counted as a particle that pushes. This is the count that the freezing point gave in §30.2, now read from the speed of spreading.

#### 7. Two salts at once

Nernst turned next to mixtures, where the field depends on every ion present. Marignac had placed solutions of two salts in one vessel, let them diffuse into water, and measured in what ratio the two arrived in the outer vessel.[^306-22] Nernst wrote down the fluxes for three kinds of ion with one of them shared, and then an approximation: the two salts pass out in the ratio of their concentrations times the speeds of the ions in which they differ. For equal weights this gives a ratio by weight equal to the ratio of those two speeds.

The approximation has an exact case behind it, shown here in modern form. Let two univalent salts share one ion, and let the two unshared ions, say two anions of concentrations $c_1$ and $c_2$, have the same profile shape: $c_1/c_2$ is the same at every point. This holds at the start if both concentrations fall across the boundary in the same proportion, as they do between a mixture and a diluted sample of the same mixture. Then $\nabla c_1/c_1=\nabla c_2/c_2$, and by (30.306) each flux is $J_i=-D_ic_i\left(\nabla\ln c_i-\nabla\psi\right)$, with the same bracket for both. Hence

$$\frac{J_1}{J_2}=\frac{D_1c_1}{D_2c_2}.\tag{30.316}$$

The field has canceled. Later the premise fails, because the faster ion leaves sooner and the two profiles separate. How far (30.316) is off then depends on how different $D_1$ and $D_2$ are.

Marignac's ratios and the ratios of speeds bear this out as far as they go:[^306-23]

| Pair | Ratio found | Ratio of speeds |
|---|---:|---:|
| KCl / KNO₃ | 1.06 | 1.12 |
| NaCl / NaNO₃ | 1.04 | 1.12 |
| NH₄Cl / NH₄NO₃ | 1.05 | 1.12 |
| KBr / KNO₃ | 1.08 | 1.14 |
| KI / KNO₃ | 1.10 | 1.14 |
| KCl / NH₄Cl | 1.16 | 1.03 |
| KNO₃ / NH₄NO₃ | 1.02 | 1.03 |
| AgNO₃ / NaNO₃ | 1.17 | 1.32 |
| KCl / NaCl | 1.43 | 1.62 |
| KNO₃ / NaNO₃ | 1.47 | 1.62 |
| NH₄Cl / NaCl | 1.15 | 1.57 |
| HCl / KCl | 3.0 | 5.3 |
| HNO₃ / KNO₃ | 3.0 | 5.3 |

In the first seven rows, where the two speeds differ by 14 percent at most, the found ratio is within 0.13 of the computed one. In the last six, where the speeds differ by 32 percent or more, the found ratio is the smaller in every case, and for the two acids it is 3.0 against 5.3. A faster ion that has already run ahead has a flattened profile, so one may expect a shortfall. This book has not integrated the equations to test its size. The paper reports no uncertainty for Marignac's ratios.

#### 8. The voltage where two solutions meet

The same field that equalizes the speeds is a voltage across the layer between two solutions. Nernst obtained it in the eighth section of the paper by integrating (30.309) from one solution to the other:[^306-24]

$$P_1-P_0=p_0\,\frac{u-v}{u+v}\,\log\frac{p_1}{p_2}.\tag{30.317}$$

The logarithm is the natural one. The index 0 on the left should be 2, to match the right side. With $p_0$ now taken as the pressure of a solution that holds in one cubic centimeter the ions carrying one electromagnetic unit of charge, the paper found

$$E=0.0235\,\frac{u-v}{u+v}\,\log\frac{p_1}{p_2}\ \text{volt}$$

for the potential difference of two solutions of one salt at different concentrations. The factor 0.0235 is $RT/\mathsf F$ at 0 °C, where the modern value is 23.54 mV. The text does not name the temperature. At 18 °C, the temperature of the mobilities, the factor is 25.09 mV.[^306-25]

**The modern form.** The right side of (30.312) is the gradient of a function of $c$ alone, provided that $D_+$ and $D_-$ are constant (a constant ratio of the two is sufficient) and that there is one salt, so that one concentration fixes both ions. It can then be integrated through the layer from solution I, of concentration $c_{\rm I}$, to solution II, of concentration $c_{\rm II}$, whatever the shape of the profile between them. By (30.2), for one salt

$$t_+=\frac{z_+D_+}{z_+D_++z_-D_-},\qquad t_-=1-t_+,$$

so that

$$\frac{t_+}{z_+}-\frac{t_-}{z_-}=\frac{D_+-D_-}{z_+D_++z_-D_-}.$$

Therefore

$$\varphi_{\rm II}-\varphi_{\rm I}=\frac{RT}{\mathsf F}\left(\frac{t_+}{z_+}-\frac{t_-}{z_-}\right)\ln\frac{c_{\rm I}}{c_{\rm II}}.\tag{30.318}$$

This is the voltage of a liquid junction. The end values alone enter. The layer may be sharp or a centimeter wide, and it broadens as diffusion goes on; as long as the two end solutions keep their concentrations, the voltage does not change. It vanishes if $D_+=D_-$, which for univalent ions means equal mobilities, however large the ratio of concentrations.

For the sign, take $c_{\rm I}>c_{\rm II}$ and univalent ions. If the cation is faster, $\varphi_{\rm II}>\varphi_{\rm I}$: the dilute side is positive, as in the account of hydrochloric acid above. With the speeds of 1888 and a tenfold ratio of concentrations at 18 °C, (30.318) gives +38.5 mV for hydrochloric acid, −1.4 mV for potassium chloride and −15.0 mV for sodium chloride. These are computed values for this book; the paper prints none.

The formula has a consequence that Nernst stated. As $c_{\rm II}$ goes to zero the logarithm grows without bound, by 38.5 mV for each further factor of ten in the hydrochloric acid case. Helmholtz had found, by thermodynamics, an infinitely large electromotive force in a concentration cell with pure water at one electrode. Nernst wrote that “durch rein mechanische Betrachtungen geleitet” (guided by purely mechanical considerations, this book's translation) one must assume such infinite differences between every solution of a salt with unequally mobile ions and pure water.[^306-26] The conclusion rests on the premise that the ideal law holds down to zero concentration and that the salt is the only source of ions. Water itself supplies some ions, which is later knowledge and which removes the premise before the limit is reached.

One thing the junction voltage is not: it is not a quantity that a voltmeter can read by itself. To connect a meter, two metal contacts must dip into the two solutions, and at each of them a further potential difference arises. Nernst said so at once. The forces of (30.317) act in concentration currents, “sie sind aber deshalb nicht die einzig wirksamen” (but they are not for that reason the only ones acting; this book's translation), because forces seated at the two surfaces between metal and liquid are added to them.[^306-27]

### Consequence

The paper delivered a diffusion coefficient for a dilute salt from electrical data and the gas law, with no quantity fitted. Over twenty electrolytes it agreed with measured values with a mean deviation of 5.6 percent, by this book's count. The fraction $\alpha$ of split molecules does not appear in the result, because the theory is for the limit in which all are split. The paper indicated how to treat a partly split salt, the unsplit part diffusing like sugar and the split part as above, and did not carry it out.[^306-28]

What the test reaches and what it does not can be listed. It joins three things, van 't Hoff's pressure, Arrhenius's ions and Kohlrausch's mobilities, and a success supports the three together. It does not reach the premise that one friction serves for both kinds of force, except as far as the numbers agree. It cannot show that neutral parts would fail for every possible choice of their frictions. It rests on coefficients for which the author estimates an error of at least 5 to 8 percent, about the size of the mean deviation. Nernst's own summary was that here the two hypotheses, van 't Hoff's on osmotic pressure and Arrhenius's on electrolytic dissociation, “schienen in der That sich auch hier auf das Beste zu bewähren” (indeed seemed here too to prove themselves in the best way; this book's translation).[^306-29]

The paper closed with a list of five kinds of force that can shift ions in a solvent: electric, osmotic, gravitational and centrifugal, magnetic, and electromagnetic. Conduction is the first alone, diffusion the first two together. Nernst announced further papers on the others and predicted that, if the principles used are right, an electrolyte carrying a current in a magnetic field must show effects that stand in a surprising analogy to those which Hall, Ettingshausen and Nernst had observed in metals.[^306-30]

The next step lay elsewhere. A cell has two more places where a force acts: its electrodes. The paper reports work, under way for some time, on the currents between solutions of acids and salts of different strength, with mercury electrodes covered by the insoluble mercury salt of the acid concerned. A first use of such a cell, to find the heat of dilution of sulfuric acid, had led to results very far from the truth, and the paper promises to return to it.[^306-31] §30.7 takes up the question that this leaves. What does the voltage of a whole cell measure, when both electrodes and both salts are the same?

## 30.7 Berlin and Leipzig, 1889. Two equal electrodes in one salt

### Situation

<figure id="fig30-24" class="fig gallery">
<a href="img/sitzungsberichte-1889-p83-nernst.jpg"><img src="img/sitzungsberichte-1889-p83-nernst.jpg" alt="Page 83 of the Berlin Academy’s Sitzungsberichte, 1889: the opening of Nernst’s paper, presented by Helmholtz on 17 January." width="1233" height="1900"></a>
<figcaption><strong>Fig. 30.24.</strong> Page 83 of the Berlin Academy’s <em>Sitzungsberichte</em>, 1889: the opening of Nernst’s paper, presented by Helmholtz on 17 January. <a href="https://archive.org/details/sitzungsberichte1889deut">Internet Archive, sitzungsberichte1889deut</a></figcaption>
</figure>

On 17 January 1889 the Berlin Academy met in full session, and the second item of business was short: “Hr. von Helmholtz legte vor eine Abhandlung von Hrn. Dr. Nernst in Leipzig zur Theorie umkehrbarer galvanischer Elemente” (“Mr. von Helmholtz presented a paper by Dr. Nernst in Leipzig on the theory of reversible galvanic cells”, this book's translation).[^307-1] The extract appeared in the Academy's proceedings in February. The long memoir, “Die elektromotorische Wirksamkeit der Jonen” (the electromotive action of ions, this book's translation), is dated from the second (physical-)chemical laboratory at Leipzig, May 1889, and filled pages 129 to 181 of the fourth volume of Ostwald's journal.[^307-2]

The question was old. A galvanic cell gives a voltage, and in few cases had anyone computed it from other measurements. Nernst's opening sentence of the extract names two: the currents of induction and the currents set up by differences of concentration, both computed by Helmholtz with thermodynamics. Of the second, Nernst wrote that the intimate connection between the voltage and the vapor pressures of the solutions around the two electrodes and the transport number was proved, “so sind wir doch weit davon entfernt, über die Art und Weise, wie der galvanische Strom in einer solchen Kette zu Stande kommt, eingehende Vorstellungen zu besitzen” (“yet we are far from possessing detailed ideas of the manner in which the current comes about in such a cell”, this book's translation).[^307-3] Helmholtz's thermodynamics gave the total and said nothing about where in the cell the voltage arises.

§30.6 had supplied one of the places. The boundary between a concentrated and a dilute solution of one salt carries a voltage, set by the unequal speeds of the ions. A cell has two more boundaries, those between metal and liquid. The question of this section is what the voltage of a cell measures when both electrodes are of one kind and both solutions hold one salt, at two concentrations.

### Work

#### 1. The cell, and what is assumed

<figure id="fig30-25" class="fig gallery">
<a href="img/zpc-1889-p157-nernst-cell.jpg"><img src="img/zpc-1889-p157-nernst-cell.jpg" alt="Page 157 of Nernst’s paper of 1889, woodcut Fig. 2: two pairs of tubes joined by capillary siphons, with the vessels A and B of the concentration cell." width="1310" height="1900"></a>
<figcaption><strong>Fig. 30.25.</strong> Page 157 of Nernst’s paper of 1889, woodcut Fig. 2: two pairs of tubes joined by capillary siphons, with the vessels A and B of the concentration cell. <a href="https://archive.org/details/sim_zeitschrift_physikalische_chemie_1889_4">Internet Archive, sim_zeitschrift_physikalische_chemie_1889_4</a></figcaption>
</figure>

Such an arrangement is a *concentration cell*. It has four parts in a row: an electrode, the concentrated solution, the dilute solution, an electrode like the first. With silver in silver nitrate Nernst wrote it as[^307-18]

$$\mathrm{Ag},\ 0.1\ \mathrm{AgNO_3},\ 0.01\ \mathrm{AgNO_3},\ \mathrm{Ag}.$$

The other kind that Nernst built has mercury covered with its insoluble chloride, calomel, dipping into hydrochloric acid:[^307-18]

$$\mathrm{Hg},\ \mathrm{Hg_2Cl_2},\ 0.1\ \mathrm{HCl},\ 0.01\ \mathrm{HCl},\ \mathrm{Hg_2Cl_2},\ \mathrm{Hg}.$$

An electrode is *reversible* in Nernst's sense if a quantity of electricity can be sent from it into the liquid and then back the same way with no work required for the round trip. Silver in a solution of a silver salt qualifies, since silver dissolves and then deposits again. Platinum in dilute acid does not, because the outward passage leaves a mixture of hydrogen and oxygen behind.[^307-4] About reversible electrodes Nernst added a statement that the whole argument uses: at such an electrode electricity crosses “gleichzeitig mit ponderabler Masse und nur mit dieser” (at the same time as ponderable mass and only with it; this book's translation). Silver that passes a current into the solution goes into solution as charged silver. The metal electrode in the calomel cell exchanges not the cation but the anion, so there are two classes: electrodes reversible with respect to the cation, such as silver, and electrodes reversible with respect to the anion, such as calomel.[^307-5]

The signs need one convention. Call solution I the concentrated one, of concentration $c_{\rm I}$, and solution II the dilute one, $c_{\rm II}<c_{\rm I}$. Let $\varphi_{\rm M}$ be the potential of an electrode metal, $\varphi$ that of the liquid beside it, and let the voltage of the cell be

$$\mathcal E=\varphi_{\rm M}(\mathrm{II})-\varphi_{\rm M}(\mathrm I),$$

the potential of the terminal at the dilute side minus that of the terminal at the concentrated side.

The premises of what follows are these. Each electrode is reversible to one of the two ions. There is one salt, split completely into ions that behave as ideal dilute solutes. The ratio of the speeds of the two ions is the same at all concentrations between $c_{\rm II}$ and $c_{\rm I}$. No current flows, or so little that it disturbs nothing. The temperature is 18 °C, taken as 291 K as in Nernst's arithmetic (273 + 18), so that $RT/\mathsf F=25.08$ mV.

One point must be faced before the work starts. A cell of this kind is not in equilibrium, even on open circuit: salt goes on diffusing from I to II, and that process cannot be run backward. The arguments below treat the electrical transport as reversible and leave the diffusion as something that goes on beside it and enters no balance. Nernst said it in his own way, comparing a cell made only of liquid junctions to a reservoir of compressed gas whose piston does not quite seal: the current is inseparable from diffusion, which is not reversible.[^307-6]

#### 2. The junction again

The formula for the boundary between the solutions was that of 1888, but the extract of January derived it afresh, by a way that Nernst announced as different from the earlier one. No forces on single ions appear; there is a count of work. Let both ions be univalent. Send the quantity of electricity $+1$ through the boundary from the solution in which the ions have the osmotic pressure $p_1$ to the one with $p_2$. The share $u/(u+v)$ goes with cations in the direction of the current and the share $v/(u+v)$ with anions against it, where $u$ and $v$ are Kohlrausch's mobilities. Each share costs the work of compressing or expanding its ions, $\int V\,dp$ between the two pressures. With the gas law $pV=p_0$ for the quantity of ions that carries unit charge, the two works add to[^307-35]

$$E_1-E_2=\frac{u-v}{u+v}\,p_0\ln\frac{p_1}{p_2}.\tag{30.361}$$

This is (30.318) if Nernst's potentials $E_1$, $E_2$ are read with the opposite sign to the modern $\varphi$, as in 1888, and if $p_0$ stands for $RT/\mathsf F$. The argument is the one that subsection 5 extends to the whole cell. In the long memoir Nernst obtained $p_0=0.02347$ volt at 0 °C, or $0.860\cdot10^{-4}\,T$ volt at the absolute temperature $T$, from the gas constant for hydrogen and the electrochemical equivalent.[^307-7] The modern value of $R/\mathsf F$ is $0.8617\cdot10^{-4}$ V/K, so Nernst's constant is low by 0.2 percent.

The speeds used in 1889 are not those of §30.6. The memoir took Kohlrausch's values for 18 °C without the factor of 1.16 that had raised them to the limit of great dilution, among them hydrogen 272, potassium 52, sodium 32, lithium 24, silver 42 and chloride 54.[^307-36]

The memoir estimated the largest junction voltage that could be observed: a normal solution of an acid with a much faster cation, against one not much below 1/1000 normal, since impurities in water forbid greater dilution. The dilute side would charge positive, by at most “0·15 Volt”.[^307-8] Taking $(u-v)/(u+v)=1$, the formula gives 0.162 volt at 0 °C and 0.173 at 18 °C; the printed number is smaller than both, and the page does not say how it was formed.

To test the junction by itself Nernst built chains of liquids in which the two electrodes dip into identical solutions, so that their voltages cancel. The chain ran: silver chlorate at 0.025, silver chlorate at 0.0025, silver benzenesulfonate at 0.0025, silver benzenesulfonate at 0.025, silver chlorate at 0.025 (equivalents per liter).[^307-9] Four liquid boundaries remain. Two lie between solutions of one salt at two concentrations, and each follows (30.318). The other two lie between different salts at equal concentration. These Nernst did not need to compute. Their voltage depends on the mobilities and not on the common concentration (subsection 8 below shows this for a common anion, and the argument for a common cation is the same with the charges exchanged), so the one at 0.0025 and the one at 0.025 cancel. What is left is

$$\mathcal E_{\rm I}=\frac{RT}{\mathsf F}\left(\frac{u_1-v_1}{u_1+v_1}-\frac{u_2-v_2}{u_2+v_2}\right)\ln\frac{p_1}{p_2}.\tag{30.362}$$

Here 1 is silver chlorate and 2 silver benzenesulfonate, $p_1/p_2$ is the larger pressure over the smaller, and the voltages compared below are magnitudes. The transport numbers of the anions are 0.505 and 0.346.

The voltage is proportional to the logarithm of the concentration ratio. With a second pair of concentrations, 0.01 and 0.002, the ratios of the voltages should stand as $\ln10:\ln5=1.43$. Nernst measured 0.0146 and 0.0101 volt, a ratio of 1.45.[^307-10] The direction of the current was also the predicted one. The absolute size was not. From the printed transport numbers of the two salts, (30.362) gives 0.0183 and 0.0128 volt at 18 °C, so the measured values are 0.80 and 0.79 of the computed ones, by this book's recomputation.

Nernst met the same shortfall in a longer series of chains with other electrolytes and dealt with it by dividing each measured voltage first by its mobility factor, $(u_1-v_1)/(u_1+v_1)-(u_2-v_2)/(u_2+v_2)$, and then by $T\ln10$. The result should be the constant 0.860·10⁻⁴. It came out 0.78 for acids and 0.72 for the other electrolytes (in units of 10⁻⁴). A correction for incomplete dissociation, replacing the ratio of concentrations by the ratio of the conductivities, raised both by about 4 percent, to 0.81 and 0.75, and left a “Diskrepanz von 6 bez. 13%” (discrepancy of 6 and 13 percent, this book's translation).[^307-11] Its origin, Nernst wrote, must stay undiscussed here, whether it lay in the numbers used, above all the mobilities (which Nernst thought not probable), or in applying the principle of superposition to electrolytes that are not ideal. Nevertheless the memoir claimed that here for the first time, on the basis of a detailed idea of how a galvanic cell works, its electromotive force had been computed from other physical quantities with fair approximation. The claim is Nernst's own.[^307-12]

#### 3. The voltage at an electrode

Now the two boundaries between metal and liquid. Let $E$ be the potential difference between a metal and the electrolyte and $p$ the osmotic pressure of the metal's ions in the electrolyte. To pass the electric quantity $+1$ from the solution into the metal, together with the ions that carry it, costs the work $E$. In modern signs $E$ will prove to be the potential of the solution less that of the metal, in keeping with the reversed sign of Nernst's potentials. If $p$ is changed to $p+dp$, the change in the work is that of compressing the quantity of cation which carries $+1$ from $p+dp$ to $p$, so that $dE=-V\,dp$, where $V$ is the volume of that quantity. The gas law in the form $pV=p_0$ then gives $dE=-p_0\,dp/p$. Integrating and putting the constant of integration under the logarithm,

$$E=p_0\ln\frac{P}{p},\tag{30.363}$$

with $P$ another constant.[^307-13] The letter $P$, which in the paper of 1888 stood for a potential, now stands for a constant with the dimension of a pressure. For electrodes reversible to the anion the same reasoning gives $E'=p_0\ln(p/P')$.[^307-14]

The modern statement of the same physics is an equality of electrochemical potentials. Take a metal M in equilibrium with its ion M⁺ in solution (a silver electrode). Ions cross in both directions until no net transfer remains, which means that the chemical potential of an ion in the solution plus $\mathsf F\varphi$ equals the chemical potential of an atom in the metal minus the chemical potential of the metal's electrons, plus $\mathsf F\varphi_{\rm M}$. With (30.63) for the ion,

$$\mu^\circ+RT\ln\frac{c}{c^\circ}+\mathsf F\varphi=\text{const}+\mathsf F\varphi_{\rm M},$$

and hence

$$\varphi_{\rm M}-\varphi=\frac{RT}{\mathsf F}\ln\frac{c}{C}.\tag{30.364}$$

Here $C$ collects every constant of the metal and the ion. Comparing with (30.363), $E=\varphi-\varphi_{\rm M}$ and $P$ is the osmotic pressure that an ion concentration $C$ would have. For an electrode reversible to an anion of charge number $z_-$, the sign of the charge reverses:

$$\varphi_{\rm M}-\varphi=\text{const}-\frac{RT}{z_-\mathsf F}\ln\frac{c_-}{c^\circ}.\tag{30.365}$$

Both (30.364) and (30.365) contain a constant that the premises do not fix. The potential difference between a metal and a liquid contains terms that no voltmeter measures alone, since a voltmeter needs a second electrode. This is later knowledge about what the constant can mean. Nernst left the matter at the statement that $P$ is a constant of the electrode.

Nernst gave $P$ a picture. A solid in contact with a liquid drives molecules into it as a liquid drives vapor into a space. By analogy with vapor tension Nernst named the pressure at which the dissolving stops the *solution tension* (Lösungstension) of the body.[^307-15] For a metal that sends charged ions into water, the electrode and the liquid charge oppositely, and the charges set up a voltage that halts further dissolving long before a weighable amount has gone. A metal with a large solution tension charges negative against its salt solution. Ostwald communicated unpublished observations that zinc is negative in solutions of its sulfate, chloride and bromide at concentrations of 1/2, 1/20 and 1/200 normal, from which Nernst inferred that the solution tension of zinc exceeds the osmotic pressure of the metal in a half-normal solution, about 2 to 3 atmospheres.[^307-16]

This is a model of the time and not part of the thermodynamic argument. Nernst took a measured view of it: one may operate with the concept of electrolytic solution tension, “wenn man über seine physikalische Deutung auch noch im Unklaren ist” (even if one is still unclear about its physical interpretation; this book's translation), just as one uses osmotic pressure without settling whether it comes from attraction to the solvent or from collisions of the dissolved molecules.[^307-17] What the cell voltage requires is only that $P$ be the same at both electrodes, which holds because they are of the same metal in solutions of the same kind.

#### 4. Adding the three voltages

<figure id="fig30-26" class="fig drawn">
<a href="fig/cell-voltages.svg"><img src="fig/cell-voltages.svg" alt="Scheme of a cell with two equal electrodes and two solutions, marked with three voltages, and bars of the electrode part, the junction and their sum for a silver cell and a calomel cell." width="600" height="825"></a>
<figcaption><strong>Fig. 30.26.</strong> Modern reconstruction. Computed voltages at 18 °C: a silver cell with silver nitrate 0.1 and 0.01 mol/L and a nitrate transport number 0.527, and a calomel cell with hydrochloric acid in the ratio 10 to 1 and the mobilities of 1889. The two electrode voltages are shown only as their sum, which does not contain the unknown solution tension. The junction has the sign of the electrode part in both cells and adds 3.1 and 38.6 mV to it. </figcaption>
</figure>

The voltage of a cell is the sum of the two electrode voltages and the junction voltage. For the silver cell, with $p_1$ and $p_2$ the osmotic pressures of the cation at the two electrodes, Nernst wrote[^307-18]

$$E_{\rm II}=p_0\left(\ln\frac{P}{p_1}+\frac{u-v}{u+v}\ln\frac{p_1}{p_2}-\ln\frac{P}{p_2}\right)=p_0\,\frac{2v}{u+v}\ln\frac{p_2}{p_1}.\tag{30.366}$$

The three terms are, in order, $\varphi-\varphi_{\rm M}$ at electrode I, $\varphi(\mathrm{II})-\varphi(\mathrm I)$ across the junction, and $\varphi_{\rm M}-\varphi$ at electrode II, so their sum is $\mathcal E$ as defined above. The unknown $P$ drops out. For the calomel cell the same addition gives[^307-18]

$$E_{\rm III}=p_0\,\frac{2u}{u+v}\ln\frac{p_1}{p_2}.\tag{30.367}$$

Because $v/(u+v)$ and $u/(u+v)$ are the transport numbers of anion and cation, (30.366) and (30.367) say that the voltage of a concentration cell follows from the gas law and the transport numbers, with nothing else to be measured. The numbers $p_0$ and the concentrations fix the scale.

The signs can be read from the chemistry. In the silver cell $E_{\rm II}<0$: the terminal at the dilute side is negative, because silver there goes into solution more readily and leaves its electrons on the metal. In the calomel cell $E_{\rm III}>0$: the terminal at the dilute side is positive. The difference between the two is what one expects if silver is charged by cations and calomel by anions.

The junction term has a sign of its own. It adds to the electrode terms in a cation-reversible cell when the anion is faster and opposes them when the cation is faster; in an anion-reversible cell the reverse holds. Nernst worked out both limits.[^307-19] With a very fast cation the junction voltage approaches the difference of the electrode voltages. Hydrochloric acid comes near: in a calomel cell the junction is 0.67 times the electrode part. With a very fast anion, $(u-v)/(u+v)$ approaches $-1$, the junction cancels the electrode part, and the calomel cell's voltage falls toward zero. Sodium hydroxide came nearest among the electrolytes that Nernst tested; a lithium hydroxide cell would have come nearer, with a ratio of 0.72.

#### 5. The same voltage from reversible work

The sum of the three terms can be checked by an argument that mentions no boundary at all. It is the modern form of Nernst's reasoning and uses only the work done by the whole cell.

Let the anion-reversible cell, with its concentrations held by large reservoirs, deliver current very slowly, and let one faraday pass. Inside the cell the positive charge moves from the concentrated solution I to the dilute solution II, and it returns through the external wire from terminal II to terminal I. Three things happen.

1. At electrode II the anion-reversible electrode takes up electrons from the wire, and one mole of univalent anions goes into solution II.
2. At electrode I one mole of univalent anions is removed from solution I.
3. Across the junction $t_+$ faradays are carried by cations from I to II and $t_-$ faradays by anions from II to I, by the definition of the transport numbers in (30.2).

Add the changes in solution II. It gains anions, one from the electrode less $t_-$ that left, so $1-t_-=t_+$; and it gains $t_+$ moles of univalent cations. Solution I loses the same. The net effect of one faraday is that $t_+$ moles of salt go from the concentrated to the dilute solution. For charge numbers $z_+$ and $z_-$ the same count gives $t_+/z_-$ moles of anions and $t_+/z_+$ moles of cations. For a salt that splits into $\nu_+$ cations of charge $z_+$ and $\nu_-$ anions of charge $z_-$, with $\nu_+z_+=\nu_-z_-$ and $g=\nu_++\nu_-$ ions per formula unit, one faraday moves $t_+/(\nu_+z_+)$ formula units.

The free energy that this releases is what the cell can deliver as electrical work at most. By (30.63), moving one formula unit of salt from I to II changes the free energy by $gRT\ln(c_{\rm II}/c_{\rm I})$, so per faraday

$$\Delta G=\frac{t_+}{\nu_+z_+}\,gRT\ln\frac{c_{\rm II}}{c_{\rm I}}.$$

Since the electrical work is $\mathsf F\mathcal E=-\Delta G$,

$$\mathcal E=t_+\,\frac{g}{\nu_+z_+}\,\frac{RT}{\mathsf F}\ln\frac{c_{\rm I}}{c_{\rm II}}.\tag{30.368}$$

The premises are those listed above, with the transport number constant between $c_{\rm II}$ and $c_{\rm I}$. Nothing about solution tensions or about the shape of the junction enters. For a salt such as hydrochloric acid, $g=2$, $\nu_+z_+=1$, and (30.368) reads $2t_+(RT/\mathsf F)\ln(c_{\rm I}/c_{\rm II})$, which is (30.367). With electrodes reversible to the cation, the count runs with anions and cations exchanged, and $\mathcal E=-t_-\,\frac{g}{\nu_-z_-}\frac{RT}{\mathsf F}\ln\frac{c_{\rm I}}{c_{\rm II}}$.

Now the check. From (30.365), the two anion-reversible electrodes differ in $\varphi_{\rm M}-\varphi$ by $(RT/z_-\mathsf F)\ln(c_{\rm I}/c_{\rm II})$, and from (30.318) the junction adds $(RT/\mathsf F)(t_+/z_+-t_-/z_-)\ln(c_{\rm I}/c_{\rm II})$. The sum is

$$\mathcal E=\frac{RT}{\mathsf F}\left(\frac1{z_-}+\frac{t_+}{z_+}-\frac{t_-}{z_-}\right)\ln\frac{c_{\rm I}}{c_{\rm II}}=t_+\left(\frac1{z_+}+\frac1{z_-}\right)\frac{RT}{\mathsf F}\ln\frac{c_{\rm I}}{c_{\rm II}},$$

and $1/z_++1/z_-=g/(\nu_+z_+)$. The two routes give the same formula for every valence type. The agreement is a test of consistency and not of truth: both use the ideal law of (30.63) and both use the transport numbers. Its value is that the second route never mentions a potential difference at any single boundary, so the sum is free of whatever model is made of the electrode.

*The general form is later knowledge.* If the transport number varies with concentration and the ideal law is replaced by the activity, the count per faraday holds for each thin step, and $\mathcal E=\frac{g}{\nu_+z_+}\frac{RT}{\mathsf F}\int_{a_{\rm II}}^{a_{\rm I}}t_+\,d\ln a_\pm$, on the premise that the mean activity $a_\pm$ is the variable on which $t_+$ depends and that the solvent's own transport is neglected.

#### 6. The measurements

<figure id="fig30-27" class="fig gallery">
<a href="img/zpc-1889-p161-tab5.jpg"><img src="img/zpc-1889-p161-tab5.jpg" alt="Page 161 of Nernst’s paper of 1889, Tab. V: observed and calculated electromotive forces." width="1311" height="1900"></a>
<figcaption><strong>Fig. 30.27.</strong> Page 161 of Nernst’s paper of 1889, Tab. V: observed and calculated electromotive forces. <a href="https://archive.org/details/sim_zeitschrift_physikalische_chemie_1889_4">Internet Archive, sim_zeitschrift_physikalische_chemie_1889_4</a></figcaption>
</figure>

**Silver nitrate.** For the cell with 0.1 and 0.01 normal silver nitrate Nernst measured 0.055 volt at 18 °C, the mean of numerous determinations. The anion's transport number, 0.527, came from the agreeing measurements of Hittorf and of Loeb and Nernst. Then (30.366) reads

$$\begin{aligned}&0.860\cdot10^{-4}\times291\times2\times0.527\times\ln10\\&\quad=0.0608\ \text{volt},\end{aligned}$$

the printed value. With the full natural logarithm the product is 0.0607362 volt, or 0.0607 to four decimal places. Using 2.302 for the logarithm gives 0.06072 volt. Replacing $\ln10$ by the logarithm of the ratio of conductivities, taken from Kohlrausch, lowers it to 0.0572 (again one unit of the last digit above the product, 0.0571), which differs from the measurement by 4 percent. Nernst judged the difference far smaller than the errors of observation, since at such dilutions the two electrodes are never quite alike.[^307-20]

**An earlier measurement.** J. Miesler had reported 0.0162 volt for silver nitrate and 0.0107 volt for silver acetate at a concentration ratio of 2 to 1. Nernst computed 0.0183 and 0.0129 volt from (30.366), and concluded that Miesler's values were good to about 10 to 20 percent only, against the 1 to 2 percent that the printed table suggested. The nitrate value is reproduced here. With the speeds of the memoir's own table (acetate 26, silver 42) the acetate comes to 0.0133 volt and not 0.0129, and the number used is not stated.[^307-21]

**Mercury and calomel.** The second kind of cell was steadier, and Nernst reported means reliable to 1 to 2 percent. Table V of the memoir gives twelve electrolytes. Column VI computes (30.367) with the ratio of concentrations, column V with the ratio of conductivities.[^307-22] Voltages are in volts; concentrations in equivalents per liter.

| Electrolyte | $c_{\rm I}$ | $c_{\rm II}$ | observed | computed (V) | computed (VI) | observed against V |
|---|---:|---:|---:|---:|---:|---:|
| HCl | 0.105 | 0.0180 | 0.0710 | 0.0717 | 0.0736 | −1.0% |
| HCl | 0.1 | 0.01 | 0.0926 | 0.0939 | 0.0962 | −1.4% |
| HBr | 0.126 | 0.0132 | 0.0932 | 0.0917 | 0.0940 | +1.6% |
| KCl | 0.125 | 0.0125 | 0.0532 | 0.0542 | 0.0565 | −1.8% |
| NaCl | 0.125 | 0.0125 | 0.0402 | 0.0408 | 0.0429 | −1.5% |
| LiCl | 0.1 | 0.01 | 0.0354 | 0.0336 | 0.0355 | +5.4% |
| NH₄Cl | 0.1 | 0.01 | 0.0546 | 0.0531 | 0.0554 | +2.8% |
| NaBr | 0.125 | 0.0125 | 0.0417 | 0.0404 | 0.0425 | +3.2% |
| sodium acetate | 0.125 | 0.0125 | [0.066] | 0.0604 | 0.0636 | +9.3% |
| NaOH | 0.235 | 0.030 | 0.0178 | 0.0183 | 0.0188 | −2.7% |
| NH₄OH | 0.305 | 0.032 | [0.024] | 0.0188 | 0.0293 | +27.7% |
| KOH | 0.1 | 0.01 | [0.0348] | 0.0298 | 0.0307 | +16.8% |

The square brackets are the memoir's. It marks these three measurements as uncertain through secondary disturbances and excludes them from its judgment. Column VI agrees with a recomputation from the speeds of the memoir within 0.00015 volt in every row. In column V the ammonia row recomputes to 0.0161 and not 0.0188 volt, with Kohlrausch's conductivities interpolated between the printed concentrations (this book's choice). Interpolation linear in both logarithms gives 0.0148 volt. Neither interpolation gives 0.0188, and the source of this difference was not found.

For the other nine rows the mean deviation of observed from column V, taken without sign, is 2.4 percent (this book's statistic); five rows are within 2 percent, and the largest is lithium chloride at 5.4 percent. Against column VI, without the correction for conductivity, the mean is 3.2 percent. The correction helps in the mean and hurts for lithium chloride, where column VI fits to 0.3 percent. Nernst's reading was that the numbers of columns IV and V mostly agree to better than 2 percent and that the differences lie within the errors of observation and the uncertainties of $u$ and $v$.[^307-37]

The data can be asked which laws they exclude. Two rivals are easy to state. In the first the junction voltage is left out, so that the cell's voltage is that of the electrodes, $(RT/\mathsf F)\ln(c_{\rm I}/c_{\rm II})$. In the second the junction is as large as the electrodes and adds to them, giving twice that. With the same concentration correction as column V, the mean deviations over the nine rows are 39 percent and 48 percent, against 2.4 percent. The rows that decide are hydrochloric acid, hydrobromic acid and sodium hydroxide, where the junction is large. In potassium chloride and ammonium chloride the junction is small, and those rows cannot distinguish the theory from the first rival.

#### 7. Helmholtz's formula and a factor of two

Helmholtz had obtained the voltage of a concentration cell in 1877 by thermodynamics, from the vapor pressures of the solutions and the transport number. (Nernst's introduction gives the year as 1879; the footnote further on gives 26 November 1877, which is the date on the reprint.)[^307-23] Helmholtz's formula is more general than Nernst's, because it is not limited to dilute solutions, but it does not split the voltage into parts.[^307-24] Nernst wrote it for dilute solutions in a form with the vapor pressure $\pi_0$ of water, $\pi$ of the solution, $S$ grams of water per gram of salt, and the salt's molecular weight $m$. Setting it equal to the new formula requires

$$\frac{\pi_0-\pi}{\pi_0}=2\,\frac{\nu_1}{\nu_2},\tag{30.369}$$

where $\nu_1$ is the number of molecules of salt and $\nu_2$ that of water. The constants of the two formulas, 0.867 and 0.860, differ by 0.8 percent, and would agree exactly, Nernst wrote, if water vapor, hydrogen and oxygen were ideal gases.[^307-25]

The factor 2 in (30.369) is the point. Van 't Hoff and Planck had derived by thermodynamics that the relative lowering of the vapor pressure of a dilute solution equals the ratio of molecules of solute to molecules of solvent. For a salt of two univalent ions, (30.369) says twice that. The ions count as two molecules. Nernst noted that the same interpretation had led Arrhenius to treat the ions as free molecules and Planck to suppose that a dissociation occurs in dilute solutions, and that the electrical measurement now arrived at van 't Hoff's vapor-pressure law “auf einem ganz neuen Wege” (by a completely new route, this book's translation), in the form needed for electrolytes.[^307-26] On the premise that Helmholtz's thermodynamics holds, the cell measurements test the factor 2 independently of freezing points (§30.2). The test is as good as the agreement of Table V, within a few percent, and it rests on salts of one valence type.

#### 8. Two different salts at one junction

So far one salt fills the cell. Nernst also put two solutions of different salts in contact, at equal partial pressures of the ion to which the electrodes respond, so that the electrode voltages cancel and the liquid boundary alone remains. With calomel electrodes, hydrochloric acid at 0.086 normal stood against chlorides of potassium, sodium and lithium at 0.1 normal, because the acid was judged slightly more dissociated at equal concentration. Each value in the memoir's Table VI, the mean of very many single measurements, may be uncertain by 0.001 volt.[^307-27] The memoir prints no formula for these junctions. It gives the reason for the voltage instead: when potassium chloride touches lithium chloride of equal concentration, more potassium ions diffuse into the lithium solution than lithium ions back, so the lithium side charges positive.[^307-28] Of these cells with two different electrolytes Nernst wrote that their work comes from the mixing of two solutions without any change of pressure.[^307-32]

The formula came in the following year, from Planck in Berlin. Planck's paper on the potential difference between two dilute solutions of univalent electrolytes opens with the words that the theory of the excitation of electricity in dilute solutions was “von Nernst aufgestellte und dann von mir strenger begründete” (set up by Nernst and then founded more strictly by me; this book's translation), and it takes up the case that neither had computed, two solutions that differ in kind.[^307-29] For a common anion and equal concentrations, the result is simple. Here is a proof in the modern form, for a junction that has reached a steady state.

Let a flat layer of thickness $\ell$ connect solution I, of salt 1 with cation $D_1$, to solution II, of salt 2 with cation $D_2$, both at concentration $c$, with the common anion $D_a$, and keep the end solutions fixed. Let $s=c_1+c_2$ be the total cation concentration. Electroneutrality makes the anion concentration $s$ too. With constant diffusion coefficients, (30.306) gives $J_1=-D_1(\nabla c_1+c_1\nabla\psi)$, $J_2$ likewise, and $J_a=-D_a(\nabla s-s\nabla\psi)$, with $\psi=\mathsf F\varphi/RT$. In a steady state each flux is constant through the layer, and with no current $J_1+J_2=J_a$. Adding $J_1/D_1+J_2/D_2=-(\nabla s+s\nabla\psi)$ to $J_a/D_a=-(\nabla s-s\nabla\psi)$ shows that $\nabla s$ is constant. Since $s=c$ at both ends, $s=c$ everywhere. Subtracting them shows then that $\nabla\psi$ is a constant, $\psi'$. The fluxes are $J_a=D_ac\,\psi'$, and each cation obeys a linear equation, $c_i'+\psi'c_i=-J_i/D_i$. With $c_1=c$, $c_2=0$ at side I and $c_1=0$, $c_2=c$ at side II, and $V=\psi_{\rm II}-\psi_{\rm I}=\psi'\ell$, its solutions give

$$J_1=\frac{D_1c\,\psi'\,e^{-V}}{1-e^{-V}},\qquad J_2=-\frac{D_2c\,\psi'}{1-e^{-V}}.$$

Putting these and $J_a$ into $J_1+J_2=J_a$ gives $D_1e^{-V}-D_2=D_a(1-e^{-V})$, hence

$$\varphi_{\rm II}-\varphi_{\rm I}=\frac{RT}{\mathsf F}\ln\frac{D_1+D_a}{D_2+D_a}.\tag{30.370}$$

Neither $c$ nor $\ell$ remains, which is why the two such junctions of subsection 2 canceled. The premises are ideal univalent ions, constant diffusion coefficients, neutrality, a flat steady layer with fixed ends, no current and no motion of the water. Planck's treatment is more general.

For univalent ions $D$ is proportional to the mobility, so (30.370) can be tested with the speeds of the memoir (hydrogen 272, potassium 52, sodium 32, lithium 24, chloride 54). At 18 °C Planck computed the six junctions between the chlorides of hydrogen, potassium, sodium and lithium, and (30.370) reproduces the six printed numbers to 0.0001 volt. The observed ones are from Nernst: three from the memoir, and three that Nernst reduced from 0.086 to 0.1 normal and sent in a letter.[^307-30]

| Junction | observed (V) | Planck computed (V) | ratio |
|---|---:|---:|---:|
| HCl : KCl | 0.0285 | 0.0282 | 1.01 |
| HCl : NaCl | 0.035 | 0.0334 | 1.05 |
| HCl : LiCl | 0.040 | 0.0358 | 1.12 |
| KCl : NaCl | 0.0040 | 0.0052 | 0.77 |
| KCl : LiCl | 0.0069 | 0.0077 | 0.90 |
| NaCl : LiCl | 0.0027 | 0.0024 | 1.13 |

Planck called the agreement, given the uncertainties of the mobilities, a decided confirmation of the theory.[^307-38] Two of the observed numbers carry less weight than the rest: a footnote says that the values for HCl : NaCl and HCl : LiCl were obtained from the observations by simple enlargement in the same proportion and are less certain. In the small junctions an error of 0.001 volt, the limit that Nernst gave for Table VI, is 14 to 37 percent of the value.

The two kinds of junction can be put into one cell. Nernst built the chain mercury, calomel, 0.103 HCl, 0.0091 HCl, 0.0091 KCl, calomel, mercury, and measured 0.118 volt at 18 °C.[^307-31] The computation adds the electrode difference, the junction inside the acid and the junction between acid and potassium chloride at 0.0091, taken from Table VI. The memoir's parts are 0.0613, 0.0394 and 0.0215 volt, with the sum 0.1222, which exceeds the measurement by 3.6 percent. The first part recomputes to 0.0607 volt, not 0.0613, a difference of 1 percent that is more than rounding and whose source the page does not show; the correction reduces the sum to 0.1216 volt. The 0.0215 belongs to the pair of subsection 8, 0.086 normal hydrochloric acid against 0.1 normal potassium chloride, which Nernst then took to hold equal numbers of chloride ions. The 0.0285 in the table above rests on the view that Planck reports in 1890, that the acid is only as strongly split as the salts, so that equal concentrations hold equal numbers of ions.[^307-30] On that view (30.370) gives 0.0282 volt at the equal concentration 0.0091, and the three parts 0.0607, 0.0394 and 0.0282 add to 0.128 volt, 9 percent above the measurement (this book's computation). The close agreement of the memoir rests on the smaller number. With the same chain the memoir reports that leaving out the 0.0091 acid lowered the voltage by about 6 percent. Junction voltages do not add like the voltages of electrodes: a direct boundary between the 0.103 acid and the 0.0091 chloride is not the sum of the two steps.

### Consequence

The cell turned a voltage into a number with a meaning. A voltmeter across two equal electrodes reads the free energy released per faraday when salt passes from the concentrated to the dilute solution: for calomel electrodes in hydrochloric acid at 0.1 and 0.01 normal, the ideal value by (30.368) at 18 °C is 96.4 mV, or 9.3 kJ for each faraday (Table V has 92.6 mV measured). A measurement with electrical instruments thus gives a thermodynamic quantity, which Chapter 38 will use for chemical equilibria. It says nothing about how long anything takes.

What the memoir did not settle is as definite. It did not give the value of any single electrode, because the solution tensions cancel from the cells it measured, and the closing paragraph names the determination of those tensions in absolute measure as a prospect: if it should succeed, one might expect real progress on the questions that had occupied physicists since Volta's time.[^307-33] The discrepancy of the liquid chains remained open. Nernst did not discover that the voltage of a concentration cell goes with a transport number and with the logarithm of the concentrations; Helmholtz had that in 1877. What the memoir added is the mechanism of free ions, the derivation of the constant from the gas law, a split of the voltage into the three places where it arises, and cells with a second, sparingly soluble salt and with two different electrolytes. At the end of the memoir Nernst thanked Ostwald, “meinem hochverehrten Chef” (my highly honored chief; this book's translation), for much stimulus in the work and Dr. J. Wagner for supplying titrated solutions.[^307-34]

The number of the journal with the memoir was issued on 20 August 1889. On 18 April 1890 Planck's extension to two different salts was before the Physical Society in Berlin.[^307-39] The ions had now been read in three measurements: in the freezing point, in conduction and diffusion, and in the voltage of cells. Each needed them as particles in solution. The remaining question of the chapter is what one can learn when a chemical change itself is watched in time.

## 30.8 Leipzig, 1889, and Berlin, 1892. What fixes a rate, and what a proof is worth

### Situation

In July 1889 Svante Arrhenius dated a paper in the second (physical-)chemical laboratory at Leipzig. It was issued on 20 August in the fourth volume of the *Zeitschrift für physikalische Chemie*, in the same number as a paper by Nernst on the electromotive action of ions.[^308-1] Its subject was the inversion of cane sugar. Water splits the sugar into two simpler sugars, and an acid speeds the change. Arrhenius began from a point that belongs to this chapter. The speed of reactions caused by electrolytes goes with their conductivity, so one may take the number of active ions to set the speed, but the proportionality does not hold strictly. A neutral salt added to an acid can raise the speed although it lowers the number of active hydrogen ions.[^308-2]

To treat that difficulty he first had to say how the speed depends on temperature. Section 29.4 left the matter at a gap. Heat theory fixes the difference of the temperature slopes of two opposite rate constants,

$$\frac{d\ln k_+}{dT}-\frac{d\ln k_-}{dT}=\frac{q}{2T^{2}},$$

which is (29.182), with $q$ in calories and 2 the gas constant in the units of the time. It leaves a common function of temperature free. Van 't Hoff had proposed for one rate constant the form $d\log k/dT=A/T^2+B$, which is (29.181). Arrhenius objected that $B$ could be any function of the temperature, so that no definite law follows, and that a new hypothesis was needed. Section 29.4 quotes the objection. What follows it on the same pages is the subject here.

A rate constant $k$ is the factor that turns amounts into a speed. For the inversion at a fixed amount of acid, the concentration $c_\mathrm{S}$ of the sugar falls as $dc_\mathrm{S}/dt=-k\,c_\mathrm{S}$, with $k$ in 1/s. For a reaction whose speed goes with the product of two concentrations, $k$ has other units. Only ratios of $k$ at different temperatures enter the argument below, and ratios have no unit.

The reactions that Arrhenius collected run between about 6 and 19 percent faster for each degree. The speeds of molecules rise by less than 0.2 percent. The question of this section is what else changes by so much.

The second half of the section returns to the first question of the chapter. In 1892 Arrhenius printed an objection to Max Planck's proof that salts in water are split, and Planck printed a reply. The two texts name a premise on which the derivation of 1887 rests, and they ask what only an experiment can settle.

### Work

#### Nineteen temperatures

<figure id="fig30-28" class="fig gallery">
<a href="img/philmag-1885-p326-hood-curves.jpg"><img src="img/philmag-1885-p326-hood-curves.jpg" alt="Page 326 of the Philosophical Magazine, 1885: John J. Hood’s curves for the oxidation of ferrous sulfate at different temperatures, and Table I." width="1175" height="1900"></a>
<figcaption><strong>Fig. 30.28.</strong> Page 326 of the <em>Philosophical Magazine</em>, 1885: John J. Hood’s curves for the oxidation of ferrous sulfate at different temperatures, and Table I. <a href="https://archive.org/details/londonedinburg5201885lond">Internet Archive, londonedinburg5201885lond</a></figcaption>
</figure>

The series that Arrhenius put at the head of this argument came from London print. John J. Hood, a doctor of science of London, published it in the *Philosophical Magazine* of October 1885.[^308-3] Hood oxidized ferrous sulfate with potassium chlorate in sulfuric acid. Each solution held 0.5637 g of iron as sulfate, 0.2057 g of potassium chlorate and 3.099 g of free sulfuric acid in 260 cm³. It stood in a water bath. Samples of 10 cm³ were titrated with permanganate, so that $y$, the volume of permanganate used, measures the iron not yet oxidized. Hood ran two and often four solutions at each temperature and gives the means. A run whose thermometer moved by $\pm0.1$ °C was rejected. The temperatures were 10 to 32 °C.[^308-4]

At each temperature the readings obey $y\,(a+t)=b$, with $t$ the time in minutes and $a$, $b$ two fitted numbers. Differentiate $y=b/(a+t)$:

$$\frac{dy}{dt}=-\frac{b}{(a+t)^{2}}=-\frac{y^{2}}{b}.$$

So $1/b$ is the rate constant of a reaction that goes with the square of $y$, whatever $a$ is. The two reagents are in equivalent amounts: the iron can give up about 10.1 millimoles of electrons and the chlorate can take up the same number, so the chlorate left is proportional to $y$. The rate at the Celsius temperature $\theta_C$, counted in units of the rate at 10 °C, is therefore $b_{10}/b_{\theta}$. This is the equation that turns the readings into the numbers. The values of $b$ fall from 3327.8 at 10 °C to 465.3 at 32 °C, so the rate rises by the factor 7.15.[^308-5]

Hood noticed that the ratio of $b$ at one degree to $b$ at the next has a mean of 1.093. The single values run from 1.064 to 1.120. Hood wrote the rate as $\rho=(1.093)^{\theta-10^{\circ}}$, so that the logarithm of the rate is linear in the Celsius temperature. The conclusion is cautious: “So far as these experiments go, it would seem probable that, for this reaction at least, the temperature function is of an exponential form.”[^308-5] No uncertainty of $b$ is printed.

#### One formula for eight tables

<figure id="fig30-29" class="fig gallery">
<a href="img/zpc-1889-p227-arrhenius-hood.jpg"><img src="img/zpc-1889-p227-arrhenius-hood.jpg" alt="Page 227 of Arrhenius’s paper of 1889: formula (1), with Hood’s measurements compared with it." width="1287" height="1900"></a>
<figcaption><strong>Fig. 30.29.</strong> Page 227 of Arrhenius’s paper of 1889: formula (1), with Hood’s measurements compared with it. <a href="https://archive.org/details/sim_zeitschrift_physikalische_chemie_1889_4">Internet Archive, sim_zeitschrift_physikalische_chemie_1889_4</a></figcaption>
</figure>

Arrhenius wrote: “Diejenigen, welche bei gewöhnlicher Temperatur untersucht sind, sind einer Relation unterworfen von der Form” (“those that were examined at ordinary temperature obey a relation of the form”, this book's translation).[^308-6] With $k$ for his $\rho$, and $T_1$, $T_2$ for the two absolute temperatures, the relation is

$$k(T_2)=k(T_1)\exp\!\left[\frac{A\,(T_2-T_1)}{T_1T_2}\right].\tag{30.421}$$

$A$ is a constant with the unit of a temperature, different for each reaction. It is not the factor that many later texts put before an exponential and also call $A$. The absolute temperatures of the tables are $\theta_C+273$. Later texts call (30.421) the Arrhenius equation.

A later definition gives the slope a name that serves below. The **activation energy** of a rate constant is

$$E_a\equiv RT^{2}\,\frac{d\ln k}{dT},\tag{30.422}$$

with $R$ the gas constant. Neither the words nor the definition were found in the paper. Since $(T_2-T_1)/(T_1T_2)=1/T_1-1/T_2$, the formula (30.421) says that $\ln k=\text{constant}-A/T$. Then $d\ln k/dT=A/T^2$, and $E_a=RA$ at every temperature where the formula holds. In van 't Hoff's form (29.181) this is $B=0$.

Two readings fix the two constants. Take the logarithm of (30.421) and solve for $A$:

$$A=\frac{T_1T_2}{T_2-T_1}\,\ln\frac{k(T_2)}{k(T_1)}.\tag{30.423}$$

This is how Arrhenius proceeded. In each table two calculated values stand in brackets, and they are the observations that served to fix the constants.[^308-6] The other rows are the test.

His table for Hood takes 11 of the 19 temperatures and leaves out 11, 13, 15, 17, 19, 21, 23 and 25 °C. The column “formula” has $A=7695$, fixed at 14 and 28 °C.[^308-7]

| $\theta_C$, °C | 10 | 12 | 14 | 16 | 18 | 20 | 22 | 24 | 28 | 30 | 32 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| observed | 1.00 | 1.21 | 1.46 | 1.73 | 2.11 | 2.51 | 2.96 | 3.59 | 5.08 | 6.04 | 7.15 |
| (30.421) | 1.00 | 1.21 | (1.46) | 1.76 | 2.11 | 2.54 | 3.02 | 3.62 | (5.08) | 6.04 | 7.11 |
| Hood's formula | (1.00) | 1.19 | 1.43 | 1.70 | 2.04 | 2.43 | 2.91 | 3.47 | 4.96 | 5.92 | 7.07 |

There are seven reactions in eight tables, with 63 observed values in all. The table below gives for each the range, the printed $A$, and the root-mean-square difference of $\ln k$ between the observations and the two calculated columns as printed. The differences and the percentages are this book's. The last column is the increase of $k$ per degree that follows from the printed $A$, at the upper and lower end of the range.[^308-8]

| set, reaction, observer | °C | $A$, K | rms (30.421) | rms, earlier empirical formula | percent per degree |
|---|---|---:|---:|---:|---:|
| 1, ferrous sulfate and chlorate, Hood | 10–32 | 7695 | 0.009 | 0.023 | 8.6–10.0 |
| 2, ethyl acetate and caustic soda, Warder | 3.6–37.7 | 5579 | 0.025 | 0.023 | 5.9–7.5 |
| 3a, cane sugar, Urech | 1–40 | 12800 | 0.078 | | 13.9–18.5 |
| 3b, cane sugar, Spohr | 25–55 | 12820 | 0.021 | | 12.6–15.5 |
| 4, ethylate and methyl iodide, Hecht and Conrad | 0–30 | 9850 | 0.036 | 0.018 | 11.3–14.1 |
| 5, chloroacetic acid in water, Schwab | 80–130 | 13280 | 0.027 | | 8.5–11.2 |
| 6, sodium chloroacetate and soda, Schwab | 70–130 | 13060 | 0.120 | 0.049 | 8.4–11.7 |
| 7, dibromosuccinic acid in water, Schwab | 15–101 | 11110 | 0.092 | 0.054 | 8.2–14.3 |

Sets 5 to 7 are the three series that van 't Hoff printed and that §29.4 discusses. Arrhenius names the observer, Schwab, who worked in van 't Hoff's laboratory.[^308-9] Urech and Spohr measured the same reaction, and their constants are 12800 and 12820. Arrhenius read this agreement as showing that the formula holds from 1° to 55°.[^308-10]

A few entries do not follow from the arithmetic. At 1 °C in set 3a the print gives the observed value 0.434 and the calculated value 0.491, both above the values at 10 °C. The formula gives 0.0491, so both are ten times too large: the decimal point has slipped, in print or in calculation, which of the two is undecided. In set 7 the printed temperatures 60 and 70 stand for 60.2 and 70.1 °C, which §29.4 lists, and the calculated values agree with the latter. At 80 °C the printed 2060 should be 2009; the page does not show whether this is a slip of calculation or of print. The first row prints “15·?” where van 't Hoff's book has about 15 °C. There the formula gives 1.65, not the printed 3.6. The observation 4.2 is then 2.5 times the formula, not 1.17 times; the source of the 3.6 is undecided.[^308-8]

#### How much the fits test

<figure id="fig30-30" class="fig drawn">
<a href="fig/rate-temperature.svg"><img src="fig/rate-temperature.svg" alt="Three graphs against 1000 over T. Hood&#x27;s nineteen rate values lie near a straight line. A second set, sodium chloroacetate, lies near a straight line too, but its distances from the line are positive at both ends and negative in the middle." width="600" height="1050"></a>
<figcaption><strong>Fig. 30.30.</strong> Modern reconstruction. Above: Hood’s 19 values of 1885, the formula of 1889 with A = 7695 K, and Hood’s own rule of a factor 1.093 per degree. Middle and below: the sodium chloroacetate set from the paper of 1889 with its least-squares straight line, and the distance of each point from the line. The points lie above the line at both ends and below it between them. The observers print no uncertainties. </figcaption>
</figure>

Arrhenius drew the balance in one sentence: “Der hauptsächliche Beweis für die Anwendbarkeit dieser Formel wird von den beiden sehr ausgedehnten Reihen von Hood und Warder gegeben, in welchen beiden Fällen die Formel (1) besser die Versuchsdaten wiedergiebt, als die eigens dazu erfundenen empirischen Formeln” (“the chief proof that this formula applies is given by the two very extensive series of Hood and Warder, in both of which formula (1) renders the experimental data better than the empirical formulas invented for them”, this book's translation).[^308-11] For Warder the table above does not bear this out: 0.025 against 0.023, although Warder's formula has three constants and (30.421) two. For Hood it does, 0.009 against 0.023. But the two formulas compared there are not treated alike. Hood's is tied to the value at 10 °C and has one free number.

Give both shapes two free constants and fit them by least squares to the same rows: $\ln k$ linear in $1/T$, which is (30.421), and $\ln k$ linear in $\theta_C$, which is Hood's. On all 19 of Hood's temperatures the root-mean-square differences are 0.0091 and 0.0111. The best factor per degree is 1.0934, Hood's own. So most of the margin between 0.009 and 0.023 comes from the point at which Hood's formula was tied.

The reason that the two shapes are so close can be computed. **Premises:** the temperatures lie in $T_m-D\le T\le T_m+D$ with $D\ll T_m$, and they are spread evenly. With $\delta=T-T_m$,

$$\frac1T=\frac1{T_m}-\frac{\delta}{T_m^{2}}+\frac{\delta^{2}}{T_m^{3}}-\dots\tag{30.424}$$

A straight line in $\theta_C$ can absorb the first two terms. It cannot absorb the third. To this order the best line leaves $(\delta^2-D^2/3)/T_m^3$, because the mean of $\delta^2$ over an even spread is $D^2/3$ and $\delta^2-D^2/3$ is uncorrelated with $\delta$. Its mean square is $D^4(1/5-1/9)=4D^4/45$. So the two forms of $\ln k$ differ, in root mean square, by about $A\,D^2\sqrt{4/45}\,/T_m^3$. For Hood, $A=7695$, $D=11$ K and $T_m=294$ K give 0.011. That is the size of the scatter. A range of 22 degrees can hardly tell the two laws apart.

The same comparison on every set, two constants each and equal weights, gives this. Set 1 is taken with all 19 temperatures and set 3a with the corrected value at 1 °C.

| set | 1 | 2 | 3a | 3b | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| linear in $1/T$ | 0.009 | 0.024 | 0.059 | 0.016 | 0.034 | 0.023 | 0.116 | 0.235 |
| linear in $\theta_C$ | 0.011 | 0.043 | 0.138 | 0.026 | 0.013 | 0.075 | 0.036 | 0.053 |

Five sets prefer the form of Arrhenius and three prefer the form of Hood, namely 4, 6 and 7, as Arrhenius himself conceded for those three.[^308-11] A further term shows where the plots bend. Fit $\ln k$ by a quadratic in $1000/T$. The coefficient of the square is $2.4\pm0.6$ for set 4, $6.2\pm0.7$ for set 6 and $3.7\pm0.3$ for set 7, so these plots curve upward. Without the doubtful first row of set 7 the value is $2.7\pm0.5$. Sets 2 and 3a curve the other way, $-1.5\pm0.3$ and $-2.6\pm0.6$, while set 3b, the same reaction as 3a, gives $1.5\pm0.5$; for the 11 rows of set 1 the value is $0.9\pm0.3$. The errors are standard errors from the scatter about the fit, and the observers' own errors are not printed. Arrhenius put the misfit of sets 6 and 7 down to experiment. Thermometers are poorer at high temperature, he wrote, and an error of one degree changes a rate by 10 to 15 percent. Sealed tubes and the solubility of glass add trouble.[^308-11] The data alone cannot decide between that and a real curvature. Agreement over a narrow range, then, supports (30.421) as a useful form. It does not single it out.

#### Why collisions do not give it

The second half of the argument asks what in a solution can change so much. Arrhenius gave the size of the effect first: the specific speed rises, per degree at ordinary temperature, “um etwa 10% bis 15%” (“by about 10 to 15 percent”, this book's translation).[^308-12] Two of his own eight tables lie at or below 10 percent, Warder's at 6 to 8 and Hood's at 9 to 10. The argument does not depend on this.

A first idea is that warmer molecules meet more often. In the kinetic theory of gases the speed of the molecules, he wrote, rises only by about 1/6 percent per degree, and the number of collisions in the same ratio.[^308-12] **Proof of the figure.** For a gas with Maxwell's distribution of velocities, every mean speed is proportional to $\sqrt T$, and at fixed density so is the collision frequency. Therefore

$$\frac{d\ln\sqrt T}{dT}=\frac1{2T}=0.17\ \text{percent per kelvin at }298\ \text{K}.\tag{30.425}$$

Arrhenius said that nothing certain is known for liquids and supposed that the figure there is not very different. The internal friction of a liquid changes by only about 2 percent per degree, so it cannot be the cause either. Last, most physical properties change by about the same amount for each degree, at 0° as at 50°. The absolute increase of a rate per degree is about twice as large at 6° as at 0°, four times at 12°, and “etwa dreissig ($2^5$) mal” (“about thirty ($2^5$) times”, this book's translation) at 30°.[^308-12] A doubling in every 6 degrees is a rise of $2^{1/6}-1=12$ percent per degree.

#### A hypothetical sugar

One thing does change that much: the amount of a species in an equilibrium with a large heat. Arrhenius knew a case. A neutral salt added to a weak base can lower its rate of reaction very much, because it lowers the number of free hydroxyl ions that do the work.[^308-13] So he asked whether the rate rises with temperature because the bodies that truly react become more numerous.

One of the reacting bodies is the hydrogen ion of the acid. For strong acids its amount at fixed acid content even falls a little on heating, by about 0.05 percent per degree at 25 °C. The cause must therefore lie in the other partner. Since the amount of sugar does not change with temperature, he concluded that the other partner is not ordinary sugar.[^308-14] “Dieser hypothetische Körper, nennen wir ihn „aktiven Rohrzucker“, muss mit zunehmender Temperatur sehr schnell zunehmen (um etwa 12 Prozent pro Grad) auf Kosten des gewöhnlichen „inaktiven“ Rohrzuckers” (“This hypothetical body, let us call it ‘active cane sugar,’ must increase very rapidly with rising temperature, by about 12 percent per degree, at the expense of the ordinary ‘inactive’ cane sugar”, this book's translation).[^308-14] It is formed from sugar with uptake of heat, $q$ calories for each gram molecule. He assumed that its amount stays vanishingly small at all temperatures used, since sugar solutions do not change their properties much on heating.

Write $\mathrm{S}$ for ordinary sugar, $\mathrm{S}^*$ for the active form, and $K_{\rm a}=[\mathrm{S}^*]/[\mathrm{S}]$. (The paper writes $M_a=k\,M_i$. Its $k$ there is not a rate constant.) Van 't Hoff's equilibrium law of §29.3, with 2 for the gas constant, gives

$$\frac{d\ln K_{\rm a}}{dT}=\frac{q}{2T^{2}},\qquad K_{\rm a}(T_2)=K_{\rm a}(T_1)\exp\!\left[\frac{q\,(T_2-T_1)}{2T_1T_2}\right],\tag{30.426}$$

the second form for constant $q$. Arrhenius then added one assumption: the rate is “nur proportional den Mengen von wirksamen Körpern” (“proportional only to the amounts of the active bodies”, this book's translation).[^308-15] For a fixed amount of active acid the rate constant then obeys the same law as $K_{\rm a}$. That is (30.421) with $A=q/2$. He added that smaller departures from the formula can be explained by this: $A$, half the heat of the change, is in general a function of the temperature and constant only to a first approximation.[^308-15]

The letter $q$ changes sense in the paper. On p. 231, in the law of equilibrium, it is heat set free; on p. 233 and here it is heat taken up.[^308-12][^308-14] For the inversion, Spohr's $A=12820$ gives $q=25{,}640$ calories for each gram molecule. With the modern $R=1.987$ calories per degree it is 25,473. The two bracketed rows of that table give $A=12790$, not the printed 12820, which would lower $q$ by 60 calories; the reason for the difference is undecided.

The gap is plain from the list of premises. The paper reports no measurement of the amount of active sugar, and none of $q$ apart from the rate itself. So the equality $A=q/2$ is not a test of the hypothesis. Arrhenius said as much in advance: one cannot get further without a new hypothesis, “welche gewissermassen eine Umschreibung der gefundenen Thatsachen ist” (“which is in a sense a paraphrase of the facts found”, this book's translation).[^308-12]

#### What the hypothesis needs

The modern form of the argument names a premise that the paper does not state.

**Premises.** (i) $\mathrm{S}\rightleftarrows\mathrm{S}^*$ is fast compared with the next step, so that $K_{\rm a}$ holds while the reaction runs. (ii) The solution is ideal and dilute. (iii) $K_{\rm a}=\exp(\Delta S/R-\Delta H/RT)$ with $\Delta S$ and $\Delta H$ independent of $T$. (iv) The product forms in a step $\mathrm{S}^*+{\rm H}^+$ with rate $k_2[\mathrm{S}^*][{\rm H}^+]$. (v) $[{\rm H}^+]$ and the amount of water do not change with $T$.

**Proof.** Let $c_\mathrm{S}=[\mathrm{S}]+[\mathrm{S}^*]$ be all the sugar. Then $[\mathrm{S}^*]=K_{\rm a}c_\mathrm{S}/(1+K_{\rm a})$, so the rate is $k\,c_\mathrm{S}[{\rm H}^+]$ with

$$k=\frac{k_2K_{\rm a}}{1+K_{\rm a}}.\tag{30.427}$$

Now $d\ln[K_{\rm a}/(1+K_{\rm a})]=d\ln K_{\rm a}/(1+K_{\rm a})$, and $d\ln K_{\rm a}/dT=\Delta H/RT^2$. With (30.422),

$$E_a=\frac{\Delta H}{1+K_{\rm a}}+RT^{2}\,\frac{d\ln k_2}{dT}.\tag{30.428}$$

So the measured slope equals the heat of forming the active body if $K_{\rm a}\ll1$ **and** $k_2$ does not depend on temperature. The first condition is in the paper. The second is not stated; it is contained in the words “proportional only to the amounts”. If instead $k_2=C\,e^{-E_{\rm st}/RT}$ with constants $C$ and $E_{\rm st}$, and $K_{\rm a}\ll1$, then $E_a=\Delta H+E_{\rm st}$. The slope gives the sum, and the rate measurements cannot separate the two terms.

#### What a thermal population gives, and what it does not

Arrhenius's two forms of sugar are the smallest case of a general relation between the slope and the energies of molecules. The relation and its proof are modern. **Premises:** a molecule has finitely many states $i$, of energy $\varepsilon_i$ and weight $g_i$. The states keep their thermal populations while the reaction runs. A molecule in state $i$ reacts with a coefficient $\kappa_i\ge0$ that does not depend on $T$, and at least one $\kappa_i$ is positive. Let $\beta=1/k_{\rm B}T$, with $k_{\rm B}$ Boltzmann's constant. Then

$$k=\frac{\sum_i g_i\kappa_i e^{-\beta\varepsilon_i}}{\sum_i g_i e^{-\beta\varepsilon_i}}.\tag{30.429}$$

**Proof of the slope.** Differentiate $\ln k$, the logarithm of the numerator less the logarithm of the denominator. Each derivative is minus a weighted mean of $\varepsilon_i$. The first mean has the weights $g_i\kappa_ie^{-\beta\varepsilon_i}$: it is the mean energy of the molecules that react. The second has the weights $g_ie^{-\beta\varepsilon_i}$: it is the mean energy of all molecules. So

$$-\frac{d\ln k}{d\beta}=\langle\varepsilon\rangle_{\rm reacting}-\langle\varepsilon\rangle_{\rm all}.\tag{30.430}$$

Since $d\beta/dT=-1/k_{\rm B}T^2$, the activation energy (30.422) is this difference multiplied by Avogadro's number $N_{\rm A}$. For two states, an inactive one at energy zero with $\kappa=0$ and an active one at $\varepsilon^*$ with $\kappa=k_2$, the reacting mean is $\varepsilon^*$ and the mean of all is $\varepsilon^*K_{\rm a}/(1+K_{\rm a})$, with $K_{\rm a}=g\,e^{-\beta\varepsilon^*}$ and $g$ the ratio of the two weights. The difference is $\varepsilon^*/(1+K_{\rm a})$, which is (30.428) with constant $k_2$.

Two things follow. If no state below an energy $\varepsilon_0$ reacts, then $E_a\ge N_{\rm A}(\varepsilon_0-\langle\varepsilon\rangle_{\rm all})$. A threshold far above the mean energy of all molecules makes the slope large. But both means depend on $T$ in general, so $E_a$ depends on $T$. Thermal populations alone do not give a constant $A$.

The thermal weight $e^{-\beta\varepsilon}$ belongs to a single state. It is not the fraction of molecules above an energy. **Premises:** a classical gas in thermal equilibrium, translational energy in three dimensions. The density of $\eta=\varepsilon/k_{\rm B}T$ is then $(2/\sqrt\pi)\sqrt\eta\,e^{-\eta}$, from Maxwell's distribution. Integrate by parts above $x=E_0/k_{\rm B}T$, and put $\eta=s^2$ in the integral that remains:

$$F(x)=\frac{2}{\sqrt\pi}\int_x^\infty\sqrt\eta\,e^{-\eta}\,d\eta
=\operatorname{erfc}\sqrt x+2\sqrt{\frac x\pi}\,e^{-x}.\tag{30.431}$$

Here $\operatorname{erfc}$ is the complementary error function, $\operatorname{erfc}z=(2/\sqrt\pi)\int_z^\infty e^{-s^2}ds$. The ratio $F(x)/e^{-x}$ is 1.56, 2.76 and 5.17 at $x=1$, 5 and 20, and it grows without bound, at least as $2\sqrt{x/\pi}$.

The same formula shows in one example how a small rise of temperature can change a number by much. Take the $x=A/T$ of the inversion at 298 K, which is 43. For large $x$ the second term dominates, and $d\ln F/dT\approx(x-\tfrac12)/T$. That is 14 percent per degree. Between 298 and 299 K the fraction $F$ computed in full grows by 15 percent, while the mean speed grows by 0.17 percent. The relative rise of that fraction is about 90 times the relative rise of the mean speed. This is an illustration, not a theory of the inversion: nothing here shows that the energy of translation is what a sugar molecule needs.

A curved plot also needs no error of measurement. **Premises:** two independent channels with positive constants $a_1$, $a_2$ and constant molar energies $E_1\ne E_2$, so that $k=a_1e^{-E_1\lambda}+a_2e^{-E_2\lambda}$ with $\lambda=1/RT$. Let $w=a_1e^{-E_1\lambda}/k$ be the share of the first. Then $d\ln k/d\lambda=-[wE_1+(1-w)E_2]$ and $dw/d\lambda=-w(1-w)(E_1-E_2)$. Hence

$$\frac{d^{2}\ln k}{d\lambda^{2}}=w\,(1-w)\,(E_1-E_2)^{2}>0.\tag{30.432}$$

The graph of $\ln k$ against $1/T$ is convex: on heating, the channel of the larger energy gains share and the slope steepens. This shows that two exponential terms give a curved plot. It does not show why sets 4, 6 and 7 curve.

#### Salts, acids, and the ions again

The rest of the paper, pp. 234 to 248, returns to the difficulty with which it began, with measurements of his own and of others on the inversion. Dissolved substances that do not conduct rarely changed the rate by more than 10 percent for each gram equivalent in a liter, the alcohols hardly at all. Neutral salts did much more. At 39.5 °C, 0.05-normal nitric acid inverted the sugar at the rate 29.9, in units of $10^{-4}$ per minute. With 0.4-normal potassium nitrate added the rate was 33.9. From the conductivity, the salt lowers the dissociation of the acid by 8.9 percent, so that $29.9\times0.911=27.2$ was to be expected if the rate followed the hydrogen ions alone. The observed rate is 1.25 times that. For his own measurements Arrhenius put the error of a mean at about one percent, and said that 0.1 degree changes the rate by 1.2 to 1.4 percent.[^308-16] Arrhenius read this with his hypothesis: the salt raises the share of active sugar. An acid then acts twice, through its hydrogen ions, which invert, and through all its ions, which raise the share of active sugar.[^308-17] The hypothesis so covered the temperature effect and the salt effect, at the price of a species that the paper does not isolate. (Later knowledge: a theory of how the ions of a salt change the behavior of other ions in a solution came from Debye and Hückel in 1923; this book does not use it here.)

### Consequence

#### Stockholm and Berlin, 1892

<figure id="fig30-31" class="fig gallery">
<a href="img/zpc-1892-p330-arrhenius.jpg"><img src="img/zpc-1892-p330-arrhenius.jpg" alt="Page 330 of the Zeitschrift of 1892: Arrhenius’s objection to Planck’s proof." width="1427" height="1900"></a>
<figcaption><strong>Fig. 30.31.</strong> Page 330 of the <em>Zeitschrift</em> of 1892: Arrhenius’s objection to Planck’s proof. <a href="https://archive.org/details/sim_zeitschrift_physikalische_chemie_1892_9">Internet Archive, sim_zeitschrift_physikalische_chemie_1892_9</a></figcaption>
</figure>

The last exchange of this chapter is about what Planck had proved. Planck had lectured at Halle in September 1891. In a paper dated Stockholm, February 1892, Arrhenius wrote that in this lecture Planck had, in his view, “die Mitwirkung der von ihm repräsentierten Arbeitsmethode nicht unbedeutend überschätzt” (“considerably overrated the contribution of the method of work that he represents”, this book's translation). He quoted Planck as writing in 1888 that the proof of the dissociation of electrolytes which Arrhenius had given could not claim the rank of a fully valid proof. He also read a sentence of the lecture as a claim by Planck to priority for the view that electrolytes are dissociated; Planck's reply rejects that reading.[^308-18]

On priority he set out dates. His first computation of the degree of dissociation from conductivity and van 't Hoff's law had been printed in May 1887, in a circular of the British Association's committee on electrolysis. His paper for the *Zeitschrift* had gone to the Swedish Academy on 8 June. Planck's memoir on the factor $i$ was dated July, and it cites a passage of Arrhenius from April (§30.4). He added that Planck had assumed an ordinary dissociation, not an electrolytic one, and that an ordinary one cannot be reconciled with the facts of diffusion (§30.6).[^308-19]

On the proof his point was one premise. No one can derive van 't Hoff's law, he wrote, from the two principal laws of heat alone. Planck claims to have done so and forgets that at the start he assumed something that is “keineswegs selbstverständlich” (“by no means self-evident”, this book's translation): that the energy of a solution of $n$ molecules of water and $n_1,n_2,\dots$ of dissolved bodies has the form $U=nu+n_1u_1+n_2u_2+\dots$, with $u,u_1,u_2$ depending on pressure and temperature alone. This is (30.189). It is meant to hold at infinite dilution, and even if one grants it there, the range in which it holds well enough might be so narrow that observation cannot reach it. The proof would bind only after someone had examined how nearly the premise holds for Raoult's solutions, to which Planck applied the result.[^308-20] Arrhenius asked in addition for a relation by which one could compute, at least roughly, from the known departures from that premise the size of the departures from van 't Hoff's law.[^308-20]

Then he put numbers to it. Raoult's freezing solutions held about half a gram molecule per liter of water, about 111 molecules of water for one of salt. Arrhenius listed, from Thomsen's measurements, the heat developed when such solutions are diluted with as much water again as they contain. From the premise it follows, as Arrhenius wrote that Planck himself stresses, that such a dilution produces no heat. From 100 molecules of water the print gives $+1059$ calories for zinc acetate, $+823$ for zinc chloride, $-757$ for lead nitrate and $-100$ for sodium chloride, though 0 for ammonium chloride and $+1$ for formic acid. These figures, he concluded, show that the premise is in practice “recht weit davon entfernt” (“quite far from”, this book's translation) being satisfied.[^308-21] He ended with a hope: “Man ist wohl berechtigt zu hoffen, dass die noch etwas mangelhaften Prämissen des höchst interessanten Beweises von Herrn Planck in der Zukunft als exakt bewiesen werden” (“One may well hope that the still somewhat defective premises of Mr. Planck's highly interesting proof will in future be proved exact”, this book's translation). Until then van 't Hoff's proof, which rests on experience, was to be counted the most secure.[^308-22]

Planck's reply is dated Berlin, May 1892. “Dieser Einwand ist jedoch nicht stichhaltig” (“This objection, however, is not sound”, this book's translation). The formula, he wrote, says that dilution produces no heat only if all the molecule numbers stay unchanged. If they change, by dissociation or by the formation of hydrates, there is in general a heat. When on dilution a molecule of kind 1 splits into one of kind 2 and one of kind 3, the heat $u_2+u_3-u_1$ is taken up. He had not stressed this restriction when he set up the formula. The measured heats are therefore compatible with it, and they even allow further conclusions, though not always unique ones.[^308-23] The statement can be proved in three lines. **Premises:** fixed $T$ and $p$; (30.189) for $U$ and for $V$, so that the enthalpy is $H=n_wh_w+\sum_jn_jh_j$ with $h=u+pv$; the added water is pure and has the same $h_w$. The heat taken up is the change of $H$. Adding $m$ molecules of water, during which $\xi$ molecules of kind 1 become $\xi$ of kind 2 and $\xi$ of kind 3, gives

$$\Delta H_{\rm dil}=H_{\rm after}-H_{\rm before}-mh_w=\xi\,(h_2+h_3-h_1).\tag{30.433}$$

With $\xi=0$ there is none. Planck writes $u_2+u_3-u_1$; the difference of the $h$ adds the work $p\,(v_2+v_3-v_1)$ done against the pressure. It follows, as this book's observation, that a measured heat of dilution alone cannot tell a change of the molecule numbers from a failure of the linear form. Both give $\Delta H_{\rm dil}\ne0$.

On the range, Planck conceded Arrhenius's point. The formula and the whole deduction built on it hold for dilute solutions only, and nothing is known beforehand about how far they apply to more concentrated ones. One must even ask whether the range is too narrow for observation. “Diese Frage kann in jedem Falle nur durch die Erfahrung entschieden werden” (“This question can in every case be decided only by experience”, this book's translation).[^308-24] He then restated what he held, with references to the Halle lecture. The dissociation follows “nicht aus den beiden Hauptsätzen der Wärmetheorie an und für sich, sondern aus der Annahme gewisser idealer Prozesse” (“not from the two principal laws of the theory of heat in themselves, but from the assumption of certain ideal processes”). This route shows nothing about the nature of the molecules, chemical or electrical. To the whole method of such processes one should ascribe “keine beweisende Kraft, sondern nur eine heuristische Bedeutung” (“no force of proof, but only a heuristic meaning”; translations this book's).[^308-24] He regretted that another remark had led Arrhenius to suppose that he claimed a priority not due to him, though he did not think that its context allowed the supposition, and, as §30.4 reports, he had not known the paper in the British circular.[^308-24] In a late autobiography Planck recalled that Arrhenius had disputed his proof “in ziemlich unfreundlicher Weise” (“in a rather unfriendly way”, this book's translation), pointing out that the hypothesis of dissociation concerns ions, which are charged, and that Planck had answered that the laws of heat hold whether particles are charged or not.[^308-25] That is a memory, set down long afterwards.


<figure id="fig30-32" class="fig gallery">
<a href="img/zpc-1892-p636-planck.jpg"><img src="img/zpc-1892-p636-planck.jpg" alt="Page 636 of the same volume: Planck’s reply." width="1432" height="1900"></a>
<figcaption><strong>Fig. 30.32.</strong> Page 636 of the same volume: Planck’s reply. <a href="https://archive.org/details/sim_zeitschrift_physikalische_chemie_1892_9">Internet Archive, sim_zeitschrift_physikalische_chemie_1892_9</a></figcaption>
</figure>
#### What each kind of evidence supports

<figure id="fig30-33" class="fig gallery">
<a href="img/arrhenius-bergh-1911.jpg"><img src="img/arrhenius-bergh-1911.jpg" alt="Svante Arrhenius, painting by Richard Bergh, 1911." width="1632" height="1900"></a>
<figcaption><strong>Fig. 30.33.</strong> Svante Arrhenius, painting by Richard Bergh, 1911. <a href="https://commons.wikimedia.org/wiki/File:Arrhenius,_Svante_(av_Richard_Bergh_1911).jpg">Commons, File:Arrhenius, Svante (av Richard Bergh 1911).jpg</a></figcaption>
</figure>

The chapter asked why salts count for more molecules than they contain. The answer proposed was that a part $\alpha$ of each salt is split into ions that move independently. The kinds of evidence brought for it do not support the same statement.

| evidence | what it supports, on its premise | what it leaves open |
|---|---|---|
| conductivity (§§30.1, 30.5) | a share $\alpha=\Lambda/\Lambda_0$, if mobilities do not change with dilution | the premise itself; whether strong salts obey the dilution law, which the five values for sodium chloride in §30.5 do not decide |
| freezing points (§§30.2, 30.3) | a count of particles for each formula unit, if the solution is ideal | what the particles are |
| Planck's derivation (§30.4) | the laws of dilute solutions, from two laws of heat, linear $U$ and $V$, and a passage to the gas state | the range of the linear forms; any charge |
| diffusion and cell voltage (§§30.6, 30.7) | ions with their own speeds, carrying charge, joined only by the need for neutrality | full splitting is assumed, not derived |
| rates against temperature (this section) | an exponential in $1/T$ over a limited range, for some reactions | whether an active species exists |

Conductivity and freezing point, two measurements of different kinds, give values of the factor $i$ that agree for many substances (§30.3). Planck's derivation gives the law of the freezing point from the linear forms without a hypothesis about what a molecule is. Arrhenius objected that the linear forms need proof, and Planck answered that only experience can settle their range.

Planck's reply also names a possible limit of the reasoning from heat theory. A contradiction with experience that might one day appear, he wrote, would force a change in the usual way of reasoning from heat theory, and he referred to a page of his Halle lecture.[^308-24] There he had written that he would by no means call it unthinkable that the method of ideal processes might one day lead to a statement that experience contradicts. That would be a gain, for it would open for the first time the prospect of fixing the limit up to which the method, and perhaps the second law itself, holds.[^308-26] So the method by which Planck had counted dissolved particles, and perhaps the second law, might have a limit. Is the increase of entropy exact, or only very probable? Chapter 31 takes up that question.

## Symbols used in individual sections

A letter can change its meaning from one section to another.

### §30.1

| Symbols | Meaning in this section |
|---|---|
| $R$, $\mathcal A$, $\ell$, $\kappa$, $\Lambda$ | Resistance of a vessel (ohm; not the gas constant); area and distance of the plates (m², m); conductivity (S/m); molar conductivity (S m²/mol). |
| $E$, $e$, $\mathsf F$, $Q$, $f^{\ast}$ | Field strength (V/m); elementary charge (C); Faraday constant (C/mol); charge passed (C); binding force in a model argument (N). |
| $c$, $c_+$, $c_-$, $u$, $u_+$, $u_-$, $z_+$, $z_-$, $\nu_+$, $\nu_-$, $t_+$, $t_-$ | Concentrations of formula units and of ions; mobilities (m²/(V s)); charge numbers; ions in a formula unit; transport numbers. |
| $\alpha$, $N_{\rm ion}$, $N_{\rm f}$, $\Sigma$ | Split fraction, in 1884 a ratio of numbers of ions; numbers of ions present and of formula units dissolved; $\mathsf F(\nu_+z_+u_++\nu_-z_-u_-)$. |
| $w$, $w_0$, $l$ | Resistances of the solution and of the water (ohm); conductivity of the dissolved substance in the unit of the memoir. |
| $u$, $m$, $x$, $p$, $V$ | In subsection 3: ratio of the volumes of two successive solutions, ratio of their conductivities, dilution exponent, number of doublings, volume that holds one mole. |
| $\lambda$ | Molecular conductivity as the memoir prints it (unit not stated on the pages cited here). |
| $\xi$, $n$, $p$, $q$, $\alpha$, $\beta$, $\gamma$, $\delta$, $K$ | In subsection 10: equivalents exchanged; amounts at the start; coefficients of the four electrolytes; equilibrium constant of the exchange. |
| $I$ | In the problems and solutions: electric current (A). |
| $AB$, $CD$, $AD$, $CB$, $A$, $B$, $C$, $D$ | The four electrolytes of the memoir and their positive and negative ions. |

### §30.2

| Symbols | Meaning in this section |
|---|---|
| $i$, $i_{\rm f}$, $i_{\rm c}$, $g$, $k$, $\alpha$, $m$, $n$ | Van 't Hoff's factor, from freezing and from conductivity; ions per formula unit ($k$ in the paper of 1887); split fraction; in (30.61), numbers of inactive and active molecules. |
| $t$ | Molecular lowering of the freezing point, per gram-molecule in 100 g of water (K). |
| $\mu_j$, $\mu_w$, $\mu_w^*$, $\mu_{\rm ice}$, $c_j$, $n_j$, $n_w$, $V_w$, $V$, $M_w$, $L$ | Chemical potentials (J/mol); concentrations; amounts of the species and of water (mol); molar volume of water; volume; molar mass of water; heat of fusion (J/mol). |
| $S_{\rm liq}$, $S_{\rm ice}$, $T_0$, $\Pi$, $K_f$, $m$, $p$ | Molar entropies (J/(mol K)); melting point of water; osmotic pressure; freezing constant; molality (from (30.65) on); pressure. |
| $Q$, $\mathcal R$, $W$, $\varepsilon_0$, $\varepsilon_r$ | In the estimate: charge and radius of a sphere; work of separation; electric constant; relative permittivity. |
| $U$, $U_0$, $\beta$, $\varphi_{\rm os}$, $\Lambda_0$ | $\nu_+z_+u_++\nu_-z_-u_-$ and its limit; $U(c)/U_0$; factor by which interaction changes the particle count; limit of $\Lambda$. |
| $y$, $\alpha_1$, $\alpha_2$, $u_{\rm H}$, $u_{\rm A}$, $u_{\rm B}$ | Part of the whole units bound in pairs; fractions of the two stages of a split; mobilities of H⁺, HSO₄⁻ and SO₄²⁻. |
| $j$, $d$, $\delta i$, $\delta\alpha$ | Index of a species; differential; errors. |

### §30.3

| Symbols | Meaning in this section |
|---|---|
| $\alpha$, $g$, $i_{\rm f}$, $i_{\rm c}$, $d$, $\sigma_d$, $\sigma_{\rm f}$, $\sigma_{\rm c}$ | Split fraction; ions per formula unit; $i$ from freezing and from conductivity; their difference; spreads of the difference and of the two values. |
| $s$, $t_{\rm R}$, $t_{\rm A}$, $\tau_+$, $\tau_-$ | Formula units in an uncharged aggregate; molecular lowering by Raoult's sum and by Arrhenius's rule (K); Raoult's contribution of each ion. |
| $P$, $P_w$, $\pi_j$, $\pi_s$, $\delta_s$, $D$, $n$ | A property of a solution and of its water; contribution of an ion and of the unsplit salt; their difference; cross-difference; number of formula units. |
| $Q$, $Q_w$, $D_{\rm a}$, $D_{\rm b}$, $D_{\rm s}$, $\alpha_{\rm a}$, $\alpha_{\rm b}$, $\alpha_{\rm s}$, $\alpha_1$, $\alpha_2$, $\delta_1$ to $\delta_4$ | Heat of neutralization and of water formation; heats of splitting acid, base and salt; their split fractions; fractions and differences of the four salts. |
| $x$, $y$, $a$, $b$, $c$, $d$, $K$ | In (30.128), added amounts of two ions and their constants, as in the print; concentrations and constant in the two equilibrium tests. |
| $j$ | Index of an ion. |

### §30.4

| Symbols | Meaning in this section |
|---|---|
| $\Phi$, $S$, $U$, $V$, $p$, $G$, $H$, $F$, $Z$, $\beta$ | Planck's function (J/K); entropy, energy, volume, pressure, Gibbs and Helmholtz energies; partition function; $1/(k_{\rm B}T)$. |
| $n_j$, $n_w$, $n$, $n_1$, $n'$, $\nu_j$, $\nu_1$, $\nu'$, $\xi$, $\delta Q$ | Amounts of the kinds present; water, salt and ice; stoichiometric numbers; extent of reaction; heat taken from the reservoir. |
| $\vartheta$, $\theta_C$, $x$, $\mu$, $a$, $b$, $m_1$, $v$ | Planck's letter for $T$; Celsius temperature; fraction of a gas split (his $\mu$); two fitted constants; molecular weight of a dissolved substance; volume of a unit of mass. |
| $u_w$, $u_j$, $v_w$, $v_j$, $s_w$, $s_j$, $B_w$, $B_j$, $B$, $N_{\rm tot}$, $d$, $c_j$, $k_j$ | Energy, volume and entropy per unit amount; constants of integration; total amount; heat capacity and constant of the gas entropy. |
| $C_j$, $C_w$, $C_i$, $C$, $\varphi_j$, $\varphi_w$, $\varphi'$, $\varphi$, $K$, $Q_0$, $V_0$, $\mu_i$, $\mu_i^\circ$ | Number fractions; Planck's functions of $T$ and $p$ (of ice and of liquid water); constant of (30.196); heat and volume change of one step; chemical potentials. |
| $N_s$, $N_w$, $q(T)$, $g_w$, $g_s$, $L_1$, $N_{\rm A}$, $x_w$, $v$ | In the statistical proof: numbers of molecules; factor of one solute particle; free energies per molecule; heat of fusion per molecule; Avogadro's number; mole fraction of water; volume per solvent molecule. |
| $T_{\rm mol}$, $T_{\rm norm}$, $q_0$, $M$, $M_0$, $i$, $\alpha$ | Raoult's molecular lowering and its normal value; heat of fusion of 1 g (cal/g); molecular weights of solute and solvent; Planck's coefficient of decomposition; split fraction. |
| $j$, $w$, $i$, $l$, $d$, $\delta$ | Indices of the kinds present and of the solvent; differential; change. |

### §30.5

| Symbols | Meaning in this section |
|---|---|
| $p$, $p_1$, $u$, $u_1$, $v$ | In the note of January: pressures of the unsplit gas and of a product; unsplit and split amounts; volume that holds one mole (L). |
| $\mu_v$, $\mu_\infty$, $\mu$, $m$, $C$, $\Lambda$, $\Lambda_0$ | Molecular conductivity at volume $v$ and its limit, in the unit of the paper; split fraction (not molality); printed constant; the same conductivities in this book's letters. |
| $c$, $c_j$, $c^\circ$, $K$, $\alpha$, $\nu_j$, $\nu_+$, $\nu_-$, $g$, $\mu_j$, $\mu_j^\circ$ | Concentrations; constant of the split; split fraction; ion numbers. In subsections 2 and 13, $\mu_j$ is a chemical potential. |
| $h(\alpha)$, $a(c)$, $s$, $b$ | The two sides of (30.244); $Kc^\circ/c$; Ostwald's molecular volume (L). |
| $i$, $P$, $k$, $K$, $n_0$, $n_1$, $n_2$, $a$, $b$ | In subsection 8: factor $i$; percentage content; Planck's constant of a solution; his ratio of numbers of molecules; numbers of molecules of solvent, unsplit substance and ions of one kind; the two constants of his conductivity formula. |
| $E$, $n_1$, $n$, $\vartheta$, $q$, $f$, $M_w$, $K_f$, $L$ | In subsection 9: freezing lowering; numbers of molecules of solute and solvent; temperature; heat of fusion per molecule; molecules in a cluster. |
| $r$, $\varepsilon$, $\kappa$, $k_{\rm B}$ | In subsections 10 and 13: distance; permittivity; conductivity; Boltzmann's constant. |
| $j$, $d$, $A$, $B$, $K$ | Index of a kind; differential; the two vessels of Ostwald's thought experiment and the charged body. |

### §30.6

| Symbols | Meaning in this section |
|---|---|
| $S$, $q$, $z$, $x$, $k'$, $k$, $c$ | In the paper of 1888: amount of salt that passes; cross-section (cm²); time (not a charge number); position; diffusion coefficient (cm²/s and cm²/day); concentration. |
| $p$, $p_0$, $p_1$, $p_2$, $K$, $t$, $\nabla$, $\ell$ | Osmotic pressures; pressure at unit concentration (in subsection 8, of a solution that holds in 1 cm³ the ions of one electromagnetic unit of charge); force on one mole at 1 cm/s (kg weight; not an equilibrium constant); Celsius temperature; gradient; thickness of a layer. |
| $f$, $f_+$, $f_-$, $J$, $J_+$, $J_-$, $D$, $D_+$, $D_-$, $J_{\rm N}$ | Friction coefficient of one mole; fluxes (mol/(m² s)); diffusion coefficients (m²/s); Nernst's friction of an ion (kg weight). |
| $u$, $v$, $u_+$, $u_-$, $z_+$, $z_-$, $c_+$, $c_-$, $\nu_+$, $\nu_-$, $t_+$, $t_-$ | Nernst's speeds of cation and anion under equal forces; the same as mobilities; charges, concentrations, ion numbers and transport numbers. |
| $P$, $P_0$, $P_1$, $E$, $\varphi$, $\varphi_{\rm I}$, $\varphi_{\rm II}$, $c_{\rm I}$, $c_{\rm II}$, $\psi$ | Nernst's potential, $P=-\varphi$; voltage; electric potential; concentrations of the two solutions; $\mathsf F\varphi/RT$. |
| $\Delta$, $\rho_{\rm el}$, $\varepsilon$, $\lambda$ | $\ln(c_{\rm I}/c_{\rm II})$; charge density; permittivity; screening length. |
| $c_1$, $c_2$, $c_i$, $D_1$, $D_2$, $D_i$, $J_1$, $J_2$, $J_i$ | Concentrations, diffusion coefficients and fluxes of two anions in (30.316). |
| $\mu$, $\mu^\circ$, $\alpha$ | Chemical potential; split fraction. |
| $d$ | Differential. |

### §30.7

| Symbols | Meaning in this section |
|---|---|
| $\mathcal E$, $\mathcal E_{\rm I}$, $c_{\rm I}$, $c_{\rm II}$, $\varphi_{\rm M}$, $\varphi$ | Voltage of the cell or of the liquid chain; concentrations, the first the larger; potentials of an electrode metal and of the liquid beside it. |
| $p$, $p_1$, $p_2$, $p_0$, $V$, $u$, $v$, $u_1$, $v_1$, $u_2$, $v_2$ | Osmotic pressures; factor that turns a logarithm into volts; volume of the ions that carry unit charge; mobilities, in subsection 2 also of the two salts of the chain. |
| $E$, $E'$, $E_1$, $E_2$, $E_{\rm II}$, $E_{\rm III}$, $P$, $P'$ | Nernst's potential differences and voltages of the two cells; constants of an electrode reversible to the cation or anion. |
| $\mu^\circ$, $c$, $c_-$, $C$, $z_-$, $z_+$, $\nu_+$, $\nu_-$, $g$, $t_+$, $t_-$, $\Delta G$, $a_\pm$, $a_{\rm I}$, $a_{\rm II}$ | Standard chemical potential; concentrations; constant of an electrode; charges and ion numbers; transport numbers; change of free energy; mean activity and its values. |
| $\pi_0$, $\pi$, $S$, $m$, $\nu_1$, $\nu_2$ | Vapor pressure of water and of the solution; grams of water per gram of salt; molecular weight; numbers of molecules of salt and water. |
| $D_1$, $D_2$, $D_a$, $J_1$, $J_2$, $J_a$, $c_1$, $c_2$, $c_i$, $J_i$, $D_i$, $s$, $\psi$, $\psi'$, $\ell$, $V$ | In (30.370): coefficients, fluxes and concentrations of two cations and one anion; total cation concentration; $\mathsf F\varphi/RT$, its slope and its difference; thickness of the layer. |
| $d$ | Differential. |

### §30.8

| Symbols | Meaning in this section |
|---|---|
| $k$, $k_+$, $k_-$, $T_1$, $T_2$, $A$, $B$, $q$, $E_a$, $c_{\rm S}$, $t$ | Rate constants; two temperatures; constants of the rate formulas; heat of a reaction or of forming the active sugar (calories); activation energy; concentration of sugar; time. |
| $y$, $a$, $b$, $b_{10}$, $b_\theta$, $\theta$, $\theta_C$, $\rho$ | Hood's volume of permanganate, fitted constants, Celsius temperature and relative rate. |
| $T_m$, $D$, $\delta$ | Middle temperature, half width of the range and distance from the middle. |
| $\mathrm{S}$, $\mathrm{S}^*$, $K_{\rm a}$, $M_a$, $M_i$, $k_2$, $\Delta S$, $\Delta H$, $C$, $E_{\rm st}$ | Ordinary and active sugar; their ratio (the paper's $M_a=k\,M_i$); coefficient and energy of the second step; entropy and enthalpy of the change. |
| $\varepsilon_i$, $g_i$, $\kappa_i$, $\varepsilon_0$, $\varepsilon^*$, $\varepsilon$, $g$, $\beta$, $k_{\rm B}$, $N_{\rm A}$ | Energy, weight and reaction coefficient of a molecular state; energies; ratio of weights; $1/(k_{\rm B}T)$. |
| $\eta$, $x$, $E_0$, $F(x)$, $s$, $z$, $\operatorname{erfc}$ | $\varepsilon/k_{\rm B}T$; $E_0/k_{\rm B}T$; a threshold energy; fraction of molecules above it; integration variables; complementary error function. |
| $a_1$, $a_2$, $E_1$, $E_2$, $w$, $\lambda$ | Constants and molar energies of two channels; share of the first; $1/RT$. |
| $U$, $V$, $H$, $n$, $n_1$, $n_2$, $n_w$, $n_j$, $u$, $u_1$, $u_2$, $u_3$, $v_2$, $v_3$, $v_1$, $h_w$, $h_j$, $h_1$, $h_2$, $h_3$, $h$, $m$, $\xi$, $\Delta H_{\rm dil}$, $\alpha$, $\Lambda$, $\Lambda_0$ | Energy, volume and enthalpy of a solution; molecule numbers; energy, volume and enthalpy per molecule; added water; molecules that split; heat taken up on dilution; split fraction and conductivities. |
| $p$, $d$, $j$ | Pressure; differential; index. |

## Not found

- **Early documents.** No record of the university faculty was found for the marks of the thesis of 1884, and no document of 1882 for Cleve's remark in the lectures. The original of the letter of 30 March 1887 to van 't Hoff was not seen; its wording is Walker's English.
- **The memoir of 1884.** Figure 1 of its plate is missing from the scan used. The pages of the memoir cited here give no unit for the molecular conductivity and do not explain why one table counts 47 preparations and the summary 45 bodies. The papers of Williamson and of Clausius that it cites, and Kohlrausch's paper of 1876, were not opened.
- **The paper of 1887.** The Swedish text presented to the Academy was not opened, so no part of the argument is assigned to 8 June or to 9 November. The paper does not say which value of $\alpha$ came from which observer. No explanation of the difference for phosphoric acid was found in it.
- **Raoult and the heats of fusion.** The papers of Raoult and of Pettersson that Planck cites in 1887, and the gas data of Deville and Troost, were not opened. No uncertainty is printed for the freezing values or for the factors $i$.
- **Dilution law.** Which of two printed numbers is wrong in two rows of Ostwald's tables cannot be decided from the page. No temperature is stated for the table of acetic acid. The pages cited here do not state that the Leipzig and Amsterdam conductivity units are the same. No statement of 1888 or 1889 that the law fails for salts was found in volumes 2 to 4 of the journal.
- **Diffusion.** Marignac's paper was not opened, and no uncertainty is reported for its ratios. A printed sentence on the potassium compounds contradicts the table beside it.
- **Cell voltages.** How the printed limit of 0.15 volt was formed, the number used for silver acetate, the computed ammonia entry of Table V, the source of the difference in one part of the last chain, and the cause of the shortfall in the liquid chains remain open. The originals of Helmholtz's paper of 1877 and of Miesler's measurements were not opened.
- **Rates.** The publications of the observers whose data Arrhenius used, apart from Hood's, were not opened, and no uncertainty is printed for the eight tables. The year of Hood's death was not found. Where a printed entry does not follow from the arithmetic, the pages do not decide whether the slip is one of calculation or of print. No measurement of the amount of active sugar is reported.
- **The exchange of 1892.** The British Association's circular of 1887 and Thomsen's volume that Arrhenius cites were not opened.

## Problems

Each problem states its data and assumptions. Where a problem takes values from a section, it says so. The other numbers are set for the exercises; they are not measurements and are not claims about the past. Unless a problem says otherwise, $R=8.31446\,\mathrm{J/(mol\,K)}$, $\mathsf F=96485\,\mathrm{C/mol}$, temperatures are absolute, $c^\circ=1\,\mathrm{mol/L}$, and solutions are ideal and dilute.

**Problem 30.1. A cell of two ions (§30.1).** A cell has two plane electrodes of area $1.0\,\mathrm{cm^2}$, $10\,\mathrm{cm}$ apart, filled with a solution of a salt of two univalent ions, $c=10\,\mathrm{mol/m^3}$, completely split. The mobilities are $u_+=4.0\times10^{-8}$ and $u_-=6.0\times10^{-8}\,\mathrm{m^2/(V\,s)}$. A voltage of $10\,\mathrm V$ is applied. Neglect the voltages at the electrodes, diffusion, motion of the water and the change of the current with time. (a) Find the conductivity $\kappa$ and the molar conductivity $\Lambda$. (b) Find the resistance and the current. (c) Find the transport numbers and the drift speeds. (d) Divide the vessel into a cathode part, an unchanged middle part and an anode part. Find the change of the amount of salt in each end part after one hour, first when the cation is deposited at the cathode and an anode of the same metal dissolves, then when both ions leave the solution at inert electrodes.

**Problem 30.2. What each instrument resolves (§30.2).** A salt that splits into two ions is dissolved at a molality of $0.100\,\mathrm{mol/kg}$. Take $K_f=1.860\,\mathrm{K\,kg/mol}$. (a) The freezing point falls by $0.189\,\mathrm K$. Find $i$ and $\alpha$, and the error of $\alpha$ for an error of $0.005\,\mathrm K$ in the lowering. (b) For the same solution $\Lambda/\Lambda_0=0.016$, with $\Lambda$ and $\Lambda_0$ each known to 0.5 percent and their errors independent. Find the error of $\alpha$. (c) State the premises that each of the two routes needs.

**Problem 30.3. A row that does not fit (§30.3).** For sodium sulfate the table of §30.3 gives $\alpha=0.62$, $i=1+2\alpha=2.24$ from conductivity and $i=1.91$ from freezing. A formula unit splits into three ions. (a) Can the joining of unsplit units into uncharged pairs, (30.71), produce the difference? (b) What size of aggregate in (30.122) would? (c) Suppose instead that the count from freezing is right and the mobilities change. What ratio $\beta=U(c)/U_0$ does (30.68) then require? Comment.

**Problem 30.4. Planck's condition for ice (§30.4).** Barium chloride is dissolved in water at $0.100\,\mathrm{mol/kg}$ with $i=2.70$. The ice that separates is pure. Take $T_0=273.15\,\mathrm K$, a heat of fusion $L=6010\,\mathrm{J/mol}$, $R=8.3145\,\mathrm{J/(mol\,K)}$ and a molar mass of water of $0.018015\,\mathrm{kg/mol}$. (a) Write the difference $\varphi'-\varphi$ of Planck's functions of ice and liquid water, per mole and divided by $R$, to first order in $T_0-T$. (b) Find the freezing point lowering from (30.202). (c) Compare with the lowering for an unsplit substance and for complete splitting into three ions.

**Problem 30.5. The dilution law (§30.5).** A weak acid of two ions has $K=1.78\times10^{-5}$ in (30.242). (a) Show that there is exactly one split fraction between 0 and 1 at $c=0.010\,\mathrm{mol/L}$, and find it. (b) Compare with the square-root rule (30.243). (c) At what concentration is $\alpha=0.5$? (d) The conductivity is read 1 percent too high, with $\Lambda_0$ exact, once at $0.010\,\mathrm{mol/L}$ and once at the concentration of (c). By what percent is $K$ wrong in each case?

**Problem 30.6. Barium chloride diffusing (§30.6).** In one electric field and in a common unit, take the speed of the barium ion as 30 and that of the chloride ion as 54. The salt is completely split, $18\,{}^\circ\mathrm C$, $T=291.15\,\mathrm K$, and the speeds do not change with concentration. (a) Find $D/D_-$ and $D_+/D_-$. (b) Find $t_+$. (c) Find the voltage of the junction between solutions of $0.1$ and $0.01\,\mathrm{mol/L}$, the potential of the dilute side less that of the concentrated side. (d) What goes wrong if the double charge of barium is left out of (30.307)?

**Problem 30.7. The silver cell (§30.7).** For the cell Ag | AgNO₃ 0.1 mol/L | AgNO₃ 0.01 mol/L | Ag at $18\,{}^\circ\mathrm C$, take $T=291\,\mathrm K$, the transport number of nitrate $t_-=0.527$, and the salt ideal and completely split. (a) Find the difference of the two electrode voltages, the junction voltage and the voltage of the cell, the terminal at the dilute side less the other. (b) Check the result against the formula from reversible work, (30.368) and the form below it. (c) The measured voltage is $0.055\,\mathrm V$ (§30.7). Take the conductivities of the two solutions, in one unit, as 8.86 and 1.017, and put their ratio in place of the concentration ratio in (a). By what percent does the result change, and by what percent does it then differ from the measurement?

**Problem 30.8. Two channels and a curved plot (§30.8).** A reaction has two independent channels with molar energies $E_1=50$ and $E_2=100\,\mathrm{kJ/mol}$ and constant factors such that both contribute equally at $300\,\mathrm K$. (a) Find the activation energy (30.422) at $280$, $300$ and $320\,\mathrm K$. (b) Show that the graph of $\ln k$ against $1/T$ is convex. (c) An observer fits a straight line to values between $280$ and $320\,\mathrm K$ and reports one activation energy. What does the number mean?

## Solutions

**Solution 30.1.** (a) By (30.1), $\kappa=\mathsf F\,c\,(u_++u_-)$, that is, $96485\times10\times1.0\times10^{-7}$ or $0.0965\,\mathrm{S/m}$, and $\Lambda=\kappa/c=9.65\times10^{-3}\,\mathrm{S\,m^2/mol}$.

(b) $R=\ell/(\kappa\mathcal A)$, that is, $0.10/(0.0965\times10^{-4})$ or $1.036\times10^4$ ohm, and the current is $I=10\,\mathrm V/R=0.965\,\mathrm{mA}$.

(c) $t_+=u_+/(u_++u_-)=0.40$ and $t_-=0.60$. The field is $100\,\mathrm{V/m}$, so the speeds are $4.0\times10^{-6}$ and $6.0\times10^{-6}\,\mathrm{m/s}$.

(d) The charge is $Q=I\times3600\,\mathrm s=3.47\,\mathrm C$, and $Q/\mathsf F=0.0360\,\mathrm{mmol}$. With electrodes of the cation's metal, the cathode part loses $t_-Q/\mathsf F=0.0216\,\mathrm{mmol}$ of salt and the anode part gains the same. With inert electrodes the cathode part loses $t_-Q/\mathsf F=0.0216\,\mathrm{mmol}$: cations are discharged, $Q/\mathsf F$ of them, and $t_+Q/\mathsf F$ arrive. The anode part loses $t_+Q/\mathsf F=0.0144\,\mathrm{mmol}$. The two losses add to $Q/\mathsf F$, the salt decomposed.

**Solution 30.2.** (a) $i=\Delta T/(K_f m)$, that is, $0.189/(1.860\times0.100)=1.016$, and $\alpha=i-1=0.016$. An error of $0.005\,\mathrm K$ gives $\delta i=0.005/0.186=0.027=\delta\alpha$. The error is larger than $\alpha$: the freezing point does not resolve this split.

(b) The relative errors add in quadrature: $\sqrt{0.5^2+0.5^2}=0.71$ percent, so $\delta\alpha=0.00011$.

(c) Both routes need one kind of split into two particles, with no partly split forms. The freezing route also needs an ideal dilute solution, so that whole units are not joined, pure ice, a constant heat of fusion and a small lowering; it reads $\alpha$ from $i=1+\alpha$. The conductivity route needs complete splitting at extreme dilution and mobilities that do not change between that limit and this concentration. The two values of $\alpha$ are comparable only if the split fraction is the same at the temperatures and concentrations of the two measurements.

**Solution 30.3.** (a) By (30.71), $1.91=2.24-(1-0.62)\,y/2$, so $y=1.74$. A part cannot exceed 1. With every unsplit unit paired, $i=2.05$. Pairs cannot produce the difference.

(b) By (30.122) with $g=3$, $s=(1-\alpha)/(i_{\rm f}-g\alpha)$, that is, $0.38/(1.91-1.86)=7.6$. The denominator is a small difference of two numbers, so $s$ is very sensitive to $\alpha$.

(c) The fraction from freezing is $\alpha=(1.91-1)/2=0.455$. Then $\beta=0.62/0.455=1.36$: the mobilities at the working concentration would have to exceed their limiting values, which the fall of $\Lambda$ with concentration does not suggest. Pairs cannot produce the difference, and a change of mobilities needs $\beta$ above 1. Aggregates of 7.6 units would produce it, but that size rests on a denominator of 0.05. An error of the figures, two different concentrations, charged pairs such as NaSO₄⁻, or a particle count below the ideal one remain possible.

**Solution 30.4.** (a) By (30.203) and (30.204), per mole and divided by $R$, $\varphi'-\varphi=(T_0-T)\,L/(RT_0^2)$. Here $L/R=722.8\,\mathrm K$, so the difference grows by 0.009688 for each kelvin.

(b) The ratio of amounts is $n_1/n=i\,m\,M_w$, that is, $2.70\times0.100\times0.018015=0.004864$, with $n_1$ the dissolved particles. Hence $T_0-T=0.004864/0.009688=0.502\,\mathrm K$.

(c) An unsplit substance gives $0.186\,\mathrm K$, three ions $0.558\,\mathrm K$. A measured lowering of $0.502\,\mathrm K$ would give $i=2.70$ only if the solution is dilute and the ice is pure.

**Solution 30.5.** (a) The function $h(\alpha)=\alpha^2/(1-\alpha)$ rises from 0 without bound on $0<\alpha<1$, because its derivative $\alpha(2-\alpha)/(1-\alpha)^2$ is positive. So $h(\alpha)=Kc^\circ/c=1.78\times10^{-3}$ has one root. By (30.245), $\alpha=0.0413$.

(b) $\sqrt{1.78\times10^{-3}}=0.0422$, too high by the factor $(1-\alpha)^{-1/2}=1.021$.

(c) $h(0.5)=0.5$, so $c=2Kc^\circ=3.56\times10^{-5}\,\mathrm{mol/L}$.

(d) By (30.247) the factor $(2-\alpha)/(1-\alpha)$ is 2.04 at $\alpha=0.0413$ and 3 at $\alpha=0.5$, so $K$ is too high by about 2.0 and 3.0 percent. The finite change of 1 percent gives 2.1 and 3.0 percent.

**Solution 30.6.** (a) By (30.307), $D_+:D_-=(30/2):54$, so $D_+/D_-=0.278$. By (30.313) with $z_+=2$ and $z_-=1$, $D=3D_+D_-/(2D_++D_-)$, that is, $3\times15\times54/84=28.9$ in the same unit, and $D/D_-=0.536$. $D$ lies between $D_+$ and $D_-$.

(b) $t_+=2D_+/(2D_++D_-)=30/84=0.357$, equal to $u_+/(u_++u_-)$, as (30.2) requires for one salt.

(c) $t_+/2-t_-/1=-0.464$. With $RT/\mathsf F=25.09\,\mathrm{mV}$ and $\ln10$ for the concentration ratio, (30.318) gives $-26.8\,\mathrm{mV}$. The dilute side is negative, because chloride is faster.

(d) With $D_+=30$ one finds $D=3\times30\times54/(60+54)=42.6$ and $D/D_-=0.79$. The formula for two univalent ions, $2uv/(u+v)$, gives $D/D_-=0.71$. Both are wrong. A given field pushes the doubly charged ion twice as hard, so equal speed in a field means half the diffusion coefficient.

**Solution 30.7.** (a) $RT/\mathsf F=25.077\,\mathrm{mV}$. By (30.364), $\varphi_{\rm M}-\varphi=(RT/\mathsf F)\ln(c/C)$ at each electrode, so the electrode difference, dilute less concentrated, is $(RT/\mathsf F)\ln(c_{\rm II}/c_{\rm I})=-57.74\,\mathrm{mV}$. The junction (30.318) is $(RT/\mathsf F)(t_+-t_-)\ln(c_{\rm I}/c_{\rm II})$ with $t_+=0.473$, which is $-3.12\,\mathrm{mV}$. The sum is $-60.86\,\mathrm{mV}$: the dilute terminal is negative.

(b) For electrodes reversible to the cation, $\mathcal E=-t_-\,[g/(\nu_-z_-)](RT/\mathsf F)\ln(c_{\rm I}/c_{\rm II})$ with $g=2$ and $\nu_-z_-=1$. This is $-2\times0.527\times57.74=-60.86\,\mathrm{mV}$.

(c) Every term of (a) is proportional to the logarithm of the concentration ratio. Replacing $\ln10$ by $\ln(8.86/1.017)$ therefore lowers $60.86\,\mathrm{mV}$ by 6 percent, to $57.21\,\mathrm{mV}$. (§30.7 quotes Nernst's 0.0572 V.) The salt is less completely split at 0.1 than at 0.01 mol/L, so the concentration ratio overstates the ratio of ion concentrations. The remaining difference from 0.055 V is about 4 percent. Nernst put his difference within the errors of the electrodes.

**Solution 30.8.** (a) The activation energy is $E_a=w_1E_1+w_2E_2$, with $w_i$ the shares of the two channels, and $w_2/w_1=e^{-(E_2-E_1)(1/T-1/300)/R}$. At $280\,\mathrm K$, $w_2=0.193$ and $E_a=59.6\,\mathrm{kJ/mol}$; at $300\,\mathrm K$, $w_2=0.500$ and $E_a=75.0$; at $320\,\mathrm K$, $w_2=0.778$ and $E_a=88.9$.

(b) By (30.432) the second derivative of $\ln k$ with respect to $1/RT$ is $w(1-w)(E_1-E_2)^2>0$, and $1/RT$ is proportional to $1/T$.

(c) It is a mean of $E_a$ over the interval, and it depends on the interval and on the weighting of the points. It is the energy of neither channel.

[^300-1]: Type D. J. H. van 't Hoff, “Die Rolle des osmotischen Druckes in der Analogie zwischen Lösungen und Gasen”, [*Zeitschrift für physikalische Chemie* 1](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n506/mode/1up) (1887), 481–508, pp. 501–503. The print gives no date for the letter.

[^300-2]: Type D. S. Arrhenius, “Über die Dissociation der in Wasser gelösten Stoffe”, *Zeitschrift für physikalische Chemie* 1 (1887), 631–648, from communications to the Swedish Academy of 8 June and 9 November 1887; the table is on pp. 634–636. It lists 90 substances, 86 of them with both values.

[^300-3]: Type D. M. Planck, “Über die molekulare Konstitution verdünnter Lösungen”, *Zeitschrift für physikalische Chemie* 1 (1887), 577–582, October 1887. The longer memoir of July 1887 names Arrhenius (*Annalen der Physik und Chemie* 32, p. 503, note 3); see §30.4.

[^301-1]: Type D. S. Arrhenius, *Recherches sur la conductibilité galvanique des électrolytes*, Bihang till K. Svenska Vet.-Akad. Handlingar, Band 8, N:o 13 (part 1, “La conductibilité des solutions aqueuses extrêmement diluées déterminée au moyen du dépolarisateur”) and N:o 14 (part 2, “Théorie chimique des électrolytes”), Stockholm, 1884. Both title pages say “Mémoire présenté à l'Acad. R. des Sciences de Suède le 6 juin 1883”. [Scan](https://archive.org/details/recherchessurla00arrhgoog).

[^301-2]: Type D. W. Hittorf, “Ueber die Wanderungen der Ionen während der Elektrolyse”, *Annalen der Physik und Chemie* 89 (1853), [p. 203](https://archive.org/details/sim_annalen-der-physik_1853_89_6/page/n30/mode/1up): the table of nine solutions, the column “Ueberführung des Silbers” and the mean 47.44 percent. The other parts of the paper were not read.

[^301-3]: Type D. Part 2, [p. 14](https://archive.org/details/recherchessurla00arrhgoog/page/n84/mode/1up) and [p. 15](https://archive.org/details/recherchessurla00arrhgoog/page/n85/mode/1up), with the footnotes citing Kohlrausch of 1876 and 1879. Those two papers were not opened.

[^301-4]: Type H and R. Sir James Walker, “Arrhenius Memorial Lecture” (1928), reprinted in the *Annual Report* of the Smithsonian Institution for 1928, [p. 716](https://archive.org/details/b30626985/page/n5/mode/1up) (the year of birth, the intention to study chemistry under Cleve) and p. 717. W. Ostwald, *Lebenslinien*, vol. 1 (1926), p. 221, read in a transcription with page markers.

[^301-5]: Type D. Part 1, [p. 3](https://archive.org/details/recherchessurla00arrhgoog/page/n7/mode/1up) (winter 1882–83) and [p. 4](https://archive.org/details/recherchessurla00arrhgoog/page/n8/mode/1up): “M. le Professeur Edlund, qui non seulement nous a accordé l'entrée à l'institution physique de l'Académie des Sciences à Stockholm, mais aussi procuré les instruments et les matériaux nécessaires” (“Professor Edlund, who not only granted us entry to the physical institution of the Academy of Sciences in Stockholm but also procured the necessary instruments and materials”, this book's translation).

[^301-6]: Type H, reporting Arrhenius's account. Walker, p. 717.

[^301-7]: Type D. Hittorf, [p. 202](https://archive.org/details/sim_annalen-der-physik_1853_89_6/page/n29/mode/1up) (solutions VII to IX, with the weights of silver chloride) and [p. 203](https://archive.org/details/sim_annalen-der-physik_1853_89_6/page/n30/mode/1up): “Bei der Lösung V. erreicht die Einwirkung des Wassers eine Gränze. Eine gröſsere Verdünnung ändert die Zahl nicht weiter” (“At solution V the influence of the water reaches a limit. A greater dilution does not change the number further”, this book's translation). On the correction, p. 203: “so klein, daſs sie innerhalb der Beobachtungsfehler liegt” (“so small that it lies within the errors of observation”, this book's translation). The notation $t_\pm$, the premises and equation (30.4) are this book's.

[^301-8]: Type D. Part 1, [p. 5](https://archive.org/details/recherchessurla00arrhgoog/page/n9/mode/1up) (galvanometer and *dépolarisateur* by Sörensen, the latter already described by Edlund), p. 6 (24 reversals for one turn), [p. 7](https://archive.org/details/recherchessurla00arrhgoog/page/n11/mode/1up) (the procedure) and [p. 8](https://archive.org/details/recherchessurla00arrhgoog/page/n12/mode/1up) (one turn a second; the asterisk for Edlund's method).

[^301-9]: Type D. Part 1, [p. 16](https://archive.org/details/recherchessurla00arrhgoog/page/n20/mode/1up): “à peu près la même erreur probable (un pour cent) de la valeur de la résistance” (“about the same probable error (one per cent) of the value of the resistance”, this book's translation).

[^301-10]: Type D. Part 1, [p. 24](https://archive.org/details/recherchessurla00arrhgoog/page/n28/mode/1up), formula (4), and [p. 25](https://archive.org/details/recherchessurla00arrhgoog/page/n29/mode/1up). The letter $w_0$ is this book's for the printed letter of the water's resistance. The restriction for acids, bases and unstable salts is on [p. 26](https://archive.org/details/recherchessurla00arrhgoog/page/n30/mode/1up).

[^301-11]: Type D. Part 1, [p. 25](https://archive.org/details/recherchessurla00arrhgoog/page/n29/mode/1up) and [p. 26](https://archive.org/details/recherchessurla00arrhgoog/page/n30/mode/1up), formula (5); the name is on [p. 34](https://archive.org/details/recherchessurla00arrhgoog/page/n38/mode/1up).

[^301-12]: Type D. Part 1, [p. 31](https://archive.org/details/recherchessurla00arrhgoog/page/n35/mode/1up), Table A, calcium chloride. The meaning of the fourth column is on [p. 27](https://archive.org/details/recherchessurla00arrhgoog/page/n31/mode/1up). The fifth resistance carries an asterisk, which p. 8 assigns to Edlund's method.

[^301-13]: Type D for the printed exponents: Part 1, [p. 35](https://archive.org/details/recherchessurla00arrhgoog/page/n39/mode/1up), Table B, row CaCl₂ (1,92, 1,95, 1,98 and 1,99). The recomputed values, the column $\Lambda(2V)/\Lambda(V)$ and the products are this book's. The columns of Table B are headed by conductivities, not concentrations.

[^301-14]: Type D for the two water values; the water resistances are this book's estimate. Part 1, [p. 25](https://archive.org/details/recherchessurla00arrhgoog/page/n29/mode/1up), mentions two waters with values 0,5 and 0,04 of the water term, which this book reads in the unit of formula (4).

[^301-15]: Type D. Part 1, [p. 32](https://archive.org/details/recherchessurla00arrhgoog/page/n36/mode/1up), “Eau d'ammoniaque”. The exponents are this book's computation with (30.6).

[^301-16]: Type D. Part 1, [p. 27](https://archive.org/details/recherchessurla00arrhgoog/page/n31/mode/1up) (“ils sont, en tout, 47 de nombre”, “there are 47 of them in all”, this book's translation) and [p. 62](https://archive.org/details/recherchessurla00arrhgoog/page/n66/mode/1up) (“45 corps différents”, “45 different bodies”; also the statement on molecular complexes).

[^301-17]: Type D. Part 1, [p. 34](https://archive.org/details/recherchessurla00arrhgoog/page/n38/mode/1up): “le tableau B′ a été calculé après les nombres de M. Lenz”.

[^301-18]: Type D. Part 1, [p. 61](https://archive.org/details/recherchessurla00arrhgoog/page/n65/mode/1up).

[^301-19]: Type D. Part 2, [p. 3](https://archive.org/details/recherchessurla00arrhgoog/page/n73/mode/1up), with footnote 1: “En grande partie à l'exhortation de M. S. O. Pettersson, professeur à l'université de Stockholm, des conseils éclairés et encourageants duquel nous rendons des grâces sincères et respectueuses” (“In large part at the urging of Mr S. O. Pettersson, professor at the university of Stockholm, for whose enlightened and encouraging advice we give sincere and respectful thanks”, this book's translation).

[^301-20]: Type D. Part 2, [p. 5](https://archive.org/details/recherchessurla00arrhgoog/page/n75/mode/1up), proposition 15 and the text after it. The ammonia argument begins on p. 3; its continuation on p. 4 is read in the machine text of the scan.

[^301-21]: Type D. Part 2, pp. 5–[6](https://archive.org/details/recherchessurla00arrhgoog/page/n76/mode/1up). The symbols of (30.8) and the premise about partly split forms are this book's.

[^301-22]: Type D. Part 2, [p. 6](https://archive.org/details/recherchessurla00arrhgoog/page/n76/mode/1up), text and footnote 2. The sentence on the freely mobile ions ends on [p. 7](https://archive.org/details/recherchessurla00arrhgoog/page/n77/mode/1up). The model argument is this book's. Williamson's and Clausius's papers were not opened.

[^301-23]: Type D. Part 2, [p. 31](https://archive.org/details/recherchessurla00arrhgoog/page/n101/mode/1up), which cites Kohlrausch of 1879 for the speed.

[^301-24]: Type D. Part 2, [p. 13](https://archive.org/details/recherchessurla00arrhgoog/page/n83/mode/1up), proposition 22 and the text on the coefficient; the exchange of partners and the circular currents are described on [p. 7](https://archive.org/details/recherchessurla00arrhgoog/page/n77/mode/1up).

[^301-25]: Type D. Part 2, [p. 72](https://archive.org/details/recherchessurla00arrhgoog/page/n142/mode/1up).

[^301-26]: Type D for the printed values: part 2, [p. 14](https://archive.org/details/recherchessurla00arrhgoog/page/n84/mode/1up) (acids), [p. 15](https://archive.org/details/recherchessurla00arrhgoog/page/n85/mode/1up) (bases and chlorides, iodides; the footnote gives one equivalent a liter). The values are Kohlrausch's data as the memoir computed them. Kohlrausch's paper of 1876 was not opened; the law and its year are taken from W. Fritz, *Neue Deutsche Biographie* 12, [entry on Kohlrausch](https://www.deutsche-biographie.de/gnd118777718.html) (Type H). The differences, the conversion to SI units, the ratios and the mobility estimate are this book's.

[^301-27]: Type D. Part 2, [p. 16](https://archive.org/details/recherchessurla00arrhgoog/page/n86/mode/1up).

[^301-28]: Type D. Part 2, [p. 22](https://archive.org/details/recherchessurla00arrhgoog/page/n92/mode/1up) (the speed and the equilibrium, equations (1) and (2) of the memoir), [p. 23](https://archive.org/details/recherchessurla00arrhgoog/page/n93/mode/1up) (proposition 23 and the solution) and [p. 36](https://archive.org/details/recherchessurla00arrhgoog/page/n106/mode/1up) (proposition 32). The print's list of the four bodies at equilibrium on p. 22 ends in “CD” where CB is meant. The comparison with the ideal equilibrium constant is this book's.

[^301-29]: Type D. Part 2, [p. 87](https://archive.org/details/recherchessurla00arrhgoog/page/n157/mode/1up), footnote 1; it says that the formulas became known to the author through Lothar Meyer's book, when the larger part of the memoir was written.

[^301-30]: Type D. Part 2, [p. 87](https://archive.org/details/recherchessurla00arrhgoog/page/n157/mode/1up) and [p. 89](https://archive.org/details/recherchessurla00arrhgoog/page/n159/mode/1up).

[^301-31]: Type D. Part 2, [p. 31](https://archive.org/details/recherchessurla00arrhgoog/page/n101/mode/1up), footnote 1.

[^301-32]: Type H. Walker, [p. 724](https://archive.org/details/b30626985/page/n13/mode/1up).

[^301-33]: Type H. Walker, p. 724, quoting W. Ostwald, *Journal für praktische Chemie* (2) 30 (1884), p. 93, and Lodge's report of 1886. Neither print was opened.

[^301-34]: Type H. Walker, [p. 725](https://archive.org/details/b30626985/page/n14/mode/1up).

[^301-35]: Type R. Ostwald, *Lebenslinien*, vol. 1, pp. 215–223 (Cleve on p. 222), read in a transcription with page markers; this section paraphrases it. The footnote is on [p. 6](https://archive.org/details/recherchessurla00arrhgoog/page/n76/mode/1up) of part 2.

[^301-36]: Type H. Walker, [p. 725](https://archive.org/details/b30626985/page/n14/mode/1up), gives the date, the place and the opening of the letter in English. The original was not found.

[^302-1]: Type H. J. Walker, “Arrhenius Memorial Lecture”, *Journal of the Chemical Society* 1928, reprinted in *Annual Report of the Smithsonian Institution* 1928, 715–735, [p. 725](https://archive.org/details/b30626985/page/n14/mode/1up). Walker knew Arrhenius.

[^302-2]: Type D. S. Arrhenius, “Über die innere Reibung verdünnter wässeriger Lösungen”, *Zeitschrift für physikalische Chemie* 1 (1887), 285–298, [p. 295](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n300/mode/1up).

[^302-3]: Type D. J. H. van 't Hoff, “Die Rolle des osmotischen Druckes in der Analogie zwischen Lösungen und Gasen”, *Zeitschrift* 1: the factor on [p. 501](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n506/mode/1up), cane sugar with $i=1$ on [p. 503](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n508/mode/1up). The values for salts are those of the Stockholm memoir, [p. 26](https://archive.org/details/svenskavetenskap21kung2/page/n557/mode/1up), discussed in §29.8.

[^302-4]: Type H for the date of receipt and type D, at second hand and in translation, for the letter. Walker, [pp. 725](https://archive.org/details/b30626985/page/n14/mode/1up)–[726](https://archive.org/details/b30626985/page/n15/mode/1up). The pages were compared with their images.

[^302-5]: Type D through H. Walker, [p. 726](https://archive.org/details/b30626985/page/n15/mode/1up). The wording is Walker's translation; the quoted sentences are as printed there.

[^302-6]: Type D through H. Van 't Hoff's reply of 7 April and Arrhenius's letter of 13 April, Walker [pp. 726–727](https://archive.org/details/b30626985/page/n15/mode/1up). The reports on the reply and on Emil Fischer are Walker's.

[^302-7]: Type D. The paper is signed “Graz, den 20. April 1887”, [p. 298](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n303/mode/1up); the issue date of Heft 6 is in the [contents of volume 1](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n3/mode/1up). A note after the paper says that its table of p. 295 had been printed in the British Association Report of 1886; that print was not opened.

[^302-8]: Type D. [*Zeitschrift* 1, p. 297](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n302/mode/1up) and, for the summary, [p. 298](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n303/mode/1up).

[^302-9]: Type R. W. Ostwald, *Lebenslinien* (1926–27), vol. I, pp. 255–256, read in the transcription at zeno.org, which has page markers and no page images; paraphrased.

[^302-10]: Type D. S. Arrhenius, “Über die Dissociation der in Wasser gelösten Stoffe”, *Zeitschrift* 1 (1887), 631–648, [p. 631](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n636/mode/1up); issue date in the [contents](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n5/mode/1up).

[^302-11]: Type D. [*Zeitschrift* 1, p. 632](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n637/mode/1up), with the reference to Clausius, *Annalen* 101, 347 (1857).

[^302-12]: Type D. [*Zeitschrift* 1, p. 633](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n638/mode/1up), equation (1). The list of premises is this book's.

[^302-13]: Type D. [*Zeitschrift* 1, pp. 632–633](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n637/mode/1up).

[^302-14]: Type D. [*Zeitschrift* 1, p. 633](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n638/mode/1up). That the print means 100 g of water is this book's finding, argued here from the size of the constant and in §30.3 from the data.

[^302-15]: Type D. [*Zeitschrift* 1, p. 638](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n643/mode/1up). The estimate that follows is this book's, with modern constants.

[^302-16]: Type D. [*Zeitschrift* 1, p. 637](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n642/mode/1up), with footnote 2 pointing to the thesis, part 2, pp. 6 and 31.

[^302-17]: Type D. [*Zeitschrift* 1, p. 638](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n643/mode/1up). The algebra is this book's.

[^302-18]: Type D. [*Zeitschrift* 1, p. 639](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n644/mode/1up).

[^302-19]: Type D. [*Zeitschrift* 1, p. 637](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n642/mode/1up).

[^302-20]: Type D. [*Zeitschrift* 1, p. 638](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n643/mode/1up). The print spells the verb “hinweissen” in the sentence on equation (1). The footnote on molecular weights cites Raoult, *Annales* (6) 8, 317 (1886), and Paternò and Nasini, *Berichte* 1886, 2527.

[^303-1]: Type D. S. Arrhenius, “Über die Dissociation der in Wasser gelösten Stoffe”, *Zeitschrift für physikalische Chemie* 1 (1887), 631–648, table on [pp. 634–636](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n639/mode/1up); date of issue from the [contents of the volume](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n5/mode/1up). Counts, means and correlations in this section are this book's.

[^303-2]: Type D. [*Zeitschrift* 1, p. 636](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n641/mode/1up). Rüdorff's figures are cited there from Ostwald, *Lehrbuch der allgemeinen Chemie* 1, p. 414.

[^303-3]: Type D. [*Zeitschrift* 1, p. 633](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n638/mode/1up).

[^303-4]: Type D. F.-M. Raoult, *Annales de chimie et de physique* (6) 2 (1884), [pp. 100–101](https://archive.org/details/s696id13665450/page/n99/mode/1up) (acids) and pp. 82–83 (bases and some salts); (6) 4 (1885), [pp. 402–403](https://archive.org/details/s696id13665470/page/n403/mode/1up) and 407 (salts).

[^303-5]: Type D. F. Kohlrausch, *Annalen der Physik und Chemie* 26 (1885), Table IV, [pp. 195–196](https://archive.org/details/sim_annalen-der-physik_1885_26_10/page/n34/mode/1up); concentrations there are gram-equivalents per liter. The interpolation, linear in the logarithm of the concentration, is this book's.

[^303-6]: Type D. [*Zeitschrift* 1, p. 637](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n642/mode/1up).

[^303-7]: Type D. [*Zeitschrift* 1, pp. 636–637](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n641/mode/1up).

[^303-8]: Type D. [*Zeitschrift* 1, p. 637](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n642/mode/1up).

[^303-9]: Type D. [*Zeitschrift* 1, p. 636](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n641/mode/1up).

[^303-10]: Type D. [*Zeitschrift* 1, p. 639](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n644/mode/1up), citing Hittorf, *Annalen der Physik und Chemie* 106 (1859). Equation (30.122) and the table of sizes are this book's.

[^303-11]: Type D. [*Zeitschrift* 1, p. 647](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n652/mode/1up), reporting Raoult, *Annales* (6) 4 (1885), p. 416.

[^303-12]: Type D. [*Zeitschrift* 1, pp. 647–648](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n652/mode/1up), footnote 6.

[^303-13]: Type D. [*Zeitschrift* 1, p. 648](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n653/mode/1up).

[^303-14]: Type D. [*Zeitschrift* 1, pp. 640–641](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n645/mode/1up). Equations (30.125) and (30.126) put the argument in symbols and are this book's.

[^303-15]: Type D. [*Zeitschrift* 1, pp. 642–643](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n647/mode/1up). Equation (30.127) is this book's.

[^303-16]: Type D. [*Zeitschrift* 1, p. 644](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n649/mode/1up).

[^303-17]: Type D. [*Zeitschrift* 1, p. 645](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n650/mode/1up), from Ostwald, *Lehrbuch*, p. 443.

[^303-18]: Type D. [*Zeitschrift* 1, pp. 645–646](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n650/mode/1up). The print gives no unit for these values.

[^303-19]: Type D. [*Zeitschrift* 1, p. 647](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n652/mode/1up).

[^303-20]: Type D. J. H. van 't Hoff, “Die Rolle des osmotischen Druckes in der Analogie zwischen Lösungen und Gasen”, [*Zeitschrift* 1, p. 505](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n510/mode/1up), with the law on pp. 502–503. The treatment with ions is this book's.

[^303-21]: Type D. [*Zeitschrift* 1, p. 642](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n647/mode/1up).
[^303-22]: Type D. S. Arrhenius, “Über den Gefrierpunkt verdünnter wässeriger Lösungen”, [*Zeitschrift für physikalische Chemie* 2 (1888), p. 503](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n518/mode/1up), with footnote 1.

[^303-23]: Type D. The same memoir, [pp. 502–503](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n517/mode/1up); dated Leipzig, June 1888, on p. 505. The percentages are deviations from the theoretical values as the author computed them in 1888.

[^304-1]: Type R. M. Planck, autobiography in [*Les Prix Nobel en 1919–1920*](https://archive.org/details/lesprixnobelnob00clevgoog) (Stockholm, 1922), p. 118; M. Planck, *Wissenschaftliche Selbstbiographie*, in the 2001 reprint [*Vorträge, Reden, Erinnerungen*](https://archive.org/details/max-planck.-vortrage-reden-erinnerungen), pp. 55–56. Both are recollections written many years later.

[^304-2]: Type D. M. Planck, “Ueber das Princip der Vermehrung der Entropie. Zweite Abhandlung. Gesetze der Dissociation gasförmiger Verbindungen”, [*Annalen der Physik und Chemie* 31](https://archive.org/details/sim_annalen-der-physik_1887_31_6/page/n44/mode/1up) (1887), 189–203; “Dritte Abhandlung. Gesetze des Eintritts beliebiger thermodynamischer und chemischer Reactionen”, [*Annalen* 32](https://archive.org/details/sim_annalen-der-physik_1887_32_11/page/n125/mode/1up) (1887), 462–503.

[^304-3]: Type D. M. Planck, “Über die molekulare Konstitution verdünnter Lösungen”, [*Zeitschrift für physikalische Chemie* 1](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n583/mode/1up) (1887), 577–582, p. 578. Raoult's values as Planck reports them are on pp. 577–578; Planck cites *Comptes rendus* 95, 1030 (1882), not opened for this book.

[^304-4]: Type D. [*Annalen* 32, p. 463](https://archive.org/details/sim_annalen-der-physik_1887_32_11/page/n126/mode/1up).

[^304-5]: Type D. [*Annalen* 32, pp. 465–470](https://archive.org/details/sim_annalen-der-physik_1887_32_11/page/n132/mode/1up). The statement of equilibrium as a maximum of $\Sigma\Phi$ is on pp. 469–470. The counting variable $\xi$ and the two premises on the sign are this book's.

[^304-6]: Type D. [*Annalen* 32, p. 462](https://archive.org/details/sim_annalen-der-physik_1887_32_11/page/n125/mode/1up). Planck cites Gibbs, *Transactions of the Connecticut Academy* 3 (1874–78).

[^304-7]: Type D. [*Annalen* 32, p. 472](https://archive.org/details/sim_annalen-der-physik_1887_32_11/page/n135/mode/1up). The page prints the condition as equation (I).

[^304-8]: Type D. [*Annalen* 31, pp. 189–200](https://archive.org/details/sim_annalen-der-physik_1887_31_6/page/n51/mode/1up); the assumption on the atomic heats is on p. 196.

[^304-9]: Type D. [*Annalen* 31, pp. 201–202](https://archive.org/details/sim_annalen-der-physik_1887_31_6/page/n56/mode/1up). The data are from H. Sainte-Claire Deville and L. Troost, *Comptes rendus* 64, p. 240 (1867), as computed by Naumann; neither was opened for this book.

[^304-10]: Type D. [*Annalen* 31, p. 202](https://archive.org/details/sim_annalen-der-physik_1887_31_6/page/n57/mode/1up). The root mean square differences and the fitted constants are this book's.

[^304-11]: Type D. [*Annalen* 31, pp. 201–203](https://archive.org/details/sim_annalen-der-physik_1887_31_6/page/n56/mode/1up). The iodine data are from F. Meier and Crafts, as Planck cites them; not opened.

[^304-12]: Type D. [*Annalen* 32, p. 485](https://archive.org/details/sim_annalen-der-physik_1887_32_11/page/n148/mode/1up).

[^304-13]: Type D. [*Annalen* 32, p. 486](https://archive.org/details/sim_annalen-der-physik_1887_32_11/page/n149/mode/1up). The sentence on solvent surroundings is this book's.

[^304-14]: Type D. [*Annalen* 32, pp. 486–487](https://archive.org/details/sim_annalen-der-physik_1887_32_11/page/n150/mode/1up).

[^304-15]: Type D. [*Annalen* 32, pp. 487–488](https://archive.org/details/sim_annalen-der-physik_1887_32_11/page/n151/mode/1up).

[^304-16]: Type D. [*Annalen* 32, pp. 478–482 and 488](https://archive.org/details/sim_annalen-der-physik_1887_32_11/page/n151/mode/1up). Planck writes $C=n/(n+n_1+\cdots)$ with $n$ for the solvent.

[^304-17]: Type D. [*Annalen* 32, pp. 488–489](https://archive.org/details/sim_annalen-der-physik_1887_32_11/page/n152/mode/1up), equations (IV) and (IVa). The derivative (30.195) is stated there; the step through $N_{\rm tot}$ is this book's.

[^304-18]: Type D. [*Annalen* 32, pp. 489–493](https://archive.org/details/sim_annalen-der-physik_1887_32_11/page/n152/mode/1up); the remark on van 't Hoff is on [p. 463](https://archive.org/details/sim_annalen-der-physik_1887_32_11/page/n126/mode/1up).

[^304-19]: Type D. [*Annalen* 32, pp. 493–495](https://archive.org/details/sim_annalen-der-physik_1887_32_11/page/n156/mode/1up).

[^304-20]: Type D. [*Annalen* 32, pp. 497–499](https://archive.org/details/sim_annalen-der-physik_1887_32_11/page/n161/mode/1up). The value $T_0^2/Q_0=102.07$, the comparison with the modern constant and the unrounded 18.4 are this book's.

[^304-21]: Type D. [*Annalen* 32, p. 502](https://archive.org/details/sim_annalen-der-physik_1887_32_11/page/n165/mode/1up); compare p. 498.

[^304-22]: Type D. [*Annalen* 32, p. 501](https://archive.org/details/sim_annalen-der-physik_1887_32_11/page/n164/mode/1up). The data and the authors named are on pp. 499–501.

[^304-23]: Type D. [*Zeitschrift* 1, pp. 579–581](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n586/mode/1up). Planck cites Pettersson, *Journal für praktische Chemie* 24 (1881); not opened for this book.

[^304-24]: Type D. [*Zeitschrift* 1, p. 581](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n586/mode/1up). The ratios 2.70, 1.78 and 2.32 and the value of $\alpha$ are this book's.

[^304-25]: Type D. [*Zeitschrift* 1, p. 582](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n587/mode/1up).

[^304-26]: Type D. [*Annalen* 32, pp. 502–503](https://archive.org/details/sim_annalen-der-physik_1887_32_11/page/n165/mode/1up) and footnote 3, which cites S. Arrhenius, “Über die innere Reibung verdünnter wässeriger Lösungen”, [*Zeitschrift* 1](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n302/mode/1up) (1887), 285–298, p. 297, and also “Mém. de l'Acad. de sc. de Suède. 6. Juni 1883”, the memoir of §30.1. Footnotes 1 and 2 name L. Meyer's *Moderne Theorien* and Ostwald's textbook.

[^304-27]: Type D. M. Planck, “Erwiderung auf einen von Herrn Arrhenius erhobenen Einwand”, [*Zeitschrift* 9](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1892_9/page/n648/mode/1up) (1892), 636–637, dated Berlin, May 1892, p. 637.

[^304-28]: Type D. [*Zeitschrift* 1](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1), contents of the volume, which give the day of issue of the double number 11 and 12; the October paper is dated on p. 582.

[^304-29]: Type D. [*Zeitschrift* 1, p. 577](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n582/mode/1up), footnote 1. The initials are those of Wilhelm Ostwald, the editor.

[^304-30]: Type D. [*Zeitschrift* 1, p. 578](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n583/mode/1up), footnote 1.

[^304-31]: Type R and H. Planck, *Selbstbiographie*, p. 57; D. Hoffmann, “Planck, Max”, [*Neue Deutsche Biographie* 20](https://www.deutsche-biographie.de/gnd118594818.html) (2001).

[^305-1]: Type D. W. Ostwald, “Zur Theorie der Lösungen”, [*Zeitschrift für physikalische Chemie* 2](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n47/mode/1up) (1888), 36–37, p. 36; dated January 1888. For the measurements in Riga, see [p. 280](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n293/mode/1up).

[^305-2]: Type D. [*Zeitschrift* 2, p. 37](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n48/mode/1up). Ostwald cites his *Allgemeine Chemie* II, p. 723, for the gas formula (p. 36).

[^305-3]: Type D. W. Ostwald, “Über die Dissociationstheorie der Elektrolyte”, [*Zeitschrift* 2, p. 281](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n294/mode/1up); dated April 1888.

[^305-4]: Type D. [*Zeitschrift* 2, p. 278](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n291/mode/1up).

[^305-5]: Type D. [*Zeitschrift* 2, pp. 278–279](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n291/mode/1up). The mean, the departure and the recomputation are this book's.

[^305-6]: Type D. [*Zeitschrift* 2, pp. 279](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n292/mode/1up)–[280](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n293/mode/1up).

[^305-7]: Type D. [*Zeitschrift* 2, p. 280](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n293/mode/1up).

[^305-8]: Type D. [*Zeitschrift* 2, p. 280](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n293/mode/1up).

[^305-9]: Type D. [*Zeitschrift* 2, pp. 280](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n293/mode/1up)–[281](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n294/mode/1up).

[^305-10]: Type D. [*Zeitschrift* 2, p. 282](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n295/mode/1up). The spread and the division of the correction into two factors are this book's computation.

[^305-11]: Type D. M. Planck, “Das chemische Gleichgewicht in verdünnten Lösungen”, [*Annalen der Physik und Chemie* 34](https://archive.org/details/sim_annalen-der-physik_1888_34_5/page/n144/mode/1up) (1888), 139–154, pp. 143–144; dated February 1888 on p. 154. The letter $\alpha$ and the equation in it are this book's rewriting.

[^305-12]: Type D. [*Annalen* 34, pp. 146](https://archive.org/details/sim_annalen-der-physik_1888_34_5/page/n147/mode/1up)–[147](https://archive.org/details/sim_annalen-der-physik_1888_34_5/page/n148/mode/1up). Planck cites *Zeitschrift* 2, p. 36.

[^305-13]: Type D. [*Annalen* 34, p. 148](https://archive.org/details/sim_annalen-der-physik_1888_34_5/page/n149/mode/1up).

[^305-14]: Type D. E. Wiedemann, “Über die Hypothese der Dissociation der Salze in sehr verdünnten Lösungen”, [*Zeitschrift* 2, p. 241](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n254/mode/1up); dated Erlangen, March 1888.

[^305-15]: Type D. [*Zeitschrift* 2, pp. 241](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n254/mode/1up)–[242](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n255/mode/1up).

[^305-16]: Type D. M. Planck, “Über die Hypothese der Dissociation der Salze in sehr verdünnten Lösungen”, [*Zeitschrift* 2, p. 343](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n358/mode/1up); dated Kiel, April 1888. The clusters of $f$ molecules are this book's way of putting the argument, which Planck states with $n$ and $q$.

[^305-17]: Type D. W. Ostwald, “Bemerkungen zu dem vorstehenden Aufsatze”, [*Zeitschrift* 2, pp. 243](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n256/mode/1up)–[244](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n257/mode/1up); dated April 1888. The comparison of the two answers is this book's.

[^305-18]: Type D. [*Zeitschrift* 2, pp. 270](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n283/mode/1up)–[271](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n284/mode/1up).

[^305-19]: Type D. [*Zeitschrift* 2, pp. 271](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n284/mode/1up)–[272](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n285/mode/1up). Ostwald asks the reader to imagine the experiment carried out.

[^305-20]: Type D. S. Arrhenius, “Über den Gefrierpunkt verdünnter wässeriger Lösungen”, [*Zeitschrift* 2, p. 491](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n506/mode/1up) (1888), 491–505; dated Leipzig, June 1888. The comparison is on pp. 502–503, the sentence on the third on [p. 505](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n520/mode/1up). The plain averages are this book's.

[^305-21]: Type D. [*Zeitschrift* 2, p. 500](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n515/mode/1up) and [p. 503](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n518/mode/1up); the barium salts, p. 494; lithium chloride, [p. 496](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n511/mode/1up).

[^305-22]: Type D. [*Zeitschrift* 2, pp. 504](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n519/mode/1up)–[505](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n520/mode/1up). The acetic acid row is on [p. 495](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n510/mode/1up), the stated error on p. 493; the remark on what freezing points can test is this book's.

[^305-23]: Type D. J. H. van 't Hoff and L. Th. Reicher, “Über die Dissociationstheorie der Elektrolyte”, [*Zeitschrift* 2, pp. 777](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n808/mode/1up)–[778](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n809/mode/1up); dated Amsterdam, September 1888. They cite Ostwald, pp. 36 and 270, and Planck, *Annalen* 34, p. 147.

[^305-24]: Type D. [*Zeitschrift* 2, pp. 778](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n809/mode/1up)–[779](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n810/mode/1up). Five of the eight rows of the table are shown.

[^305-25]: Type D. [*Zeitschrift* 2, pp. 780](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n811/mode/1up)–[781](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n812/mode/1up). The constant computed from one row is this book's.

[^305-26]: Type D. [*Zeitschrift* 2, p. 496](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n511/mode/1up), table of sodium chloride. The quantity in the last row and the fits are this book's computation. This book has not read volumes 2 to 4 page by page, so a passage could have been missed.

[^306-1]: Type D. W. Nernst, “Zur Kinetik der in Lösung befindlichen Körper. I. Theorie der Diffusion”, [*Zeitschrift für physikalische Chemie* 2](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n628/mode/1up) (1888), 613–637; the place and date stand on [p. 637](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n652/mode/1up). The number, Heft 9, was given out on 11 September 1888 ([contents of the volume, p. VIII](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n7/mode/1up)).

[^306-2]: Birth, school and studies, type H: H.-G. Bartel, [*Neue Deutsche Biographie* 19](https://www.deutsche-biographie.de/gnd11858698X.html), which also gives the assistantship in Leipzig. Type D: W. Nernst, [doctoral dissertation, Würzburg 1887](https://archive.org/details/IA41549819_0210), pp. 3–4. Type R: W. Ostwald, *Lebenslinien* (Berlin: Klasing, 1926–1927), I, p. 256, written long after the events; text as transcribed at zeno.org.

[^306-3]: Type D. A. Fick, “Ueber Diffusion”, [*Annalen der Physik und Chemie* 94](https://archive.org/details/sim_annalen-der-physik_1855_94_1/page/n105/mode/1up) (1855), 59 ff., p. 66. The equations for the change in time that follow on that page are printed with a minus sign where conservation of salt requires plus.

[^306-4]: Type D. Nernst, [p. 613](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n628/mode/1up).

[^306-5]: Type D. S. Arrhenius, “Über die Gültigkeit des Beweises von Herrn Planck für das van't Hoffsche Gesetz”, [*Zeitschrift für physikalische Chemie* 9](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1892_9/page/n342/mode/1up) (1892), p. 331. The sentence in the text is a paraphrase.

[^306-6]: Type D. Nernst, [p. 614](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n629/mode/1up).

[^306-7]: Type D. Nernst, [p. 615](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n630/mode/1up), with the derivation of (30.303). The absence of a stated premise on the solvent is this book's finding.

[^306-8]: Type D. Nernst, p. 616. The pressure rests on gas densities as given in Ostwald's textbook of general chemistry.

[^306-9]: Type D. Nernst, p. 616 (0.0367) against pp. 622 and 624 (0.00367).

[^306-10]: Type D for the printed values: Nernst, p. 616, Tables 1 (measurements of Scheffer) and 2 (coefficients computed by Stefan from Graham's measurements). The recomputation is this book's. The tables give no uncertainty.

[^306-11]: Type D. Nernst, p. 618, equation (3), and pp. 625–626 for the factor and Kohlrausch's values.

[^306-12]: Type D. Nernst, p. 626.

[^306-13]: Type D. Nernst, [p. 620](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n635/mode/1up).

[^306-14]: Type D. Nernst, [pp. 619](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n634/mode/1up) and [620](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n635/mode/1up). The footnote on p. 619 refers to Ostwald, *Zeitschrift* 2, p. 271.

[^306-15]: Type D. Nernst, [p. 621](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n636/mode/1up), equations (5), (6) and (9); (10) with the factor for 18° is on p. 622.

[^306-16]: Type D. Nernst, pp. 626–628, Table 3. The observers measured; Nernst reduced and averaged; the theoretical column is Nernst's.

[^306-17]: Type D. Nernst, [p. 628](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n643/mode/1up).

[^306-18]: Type D. Nernst, [p. 629](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n644/mode/1up).

[^306-19]: Type D. The printed entries are on pp. 627–628. The recomputations are this book's; for lithium chloride the page does not decide whether the coefficient, the temperature or the reduced value is wrong.

[^306-20]: Type D. Nernst, [p. 629](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n644/mode/1up), against the table on p. 628 and the potassium hydroxide row of p. 627.

[^306-21]: Type D. Nernst, p. 629.

[^306-22]: Type D. Nernst, pp. 630–633, citing C. Marignac, *Annales de chimie et de physique* (5) 2 (1874), 546; Marignac's paper was not opened.

[^306-23]: Type D. Nernst, pp. 632–633, Tables 4 and 5: Marignac measured, Nernst computed the ratios of speeds.

[^306-24]: Type D. Nernst, pp. 634–635, [equation (16)](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n650/mode/1up). This book knows no earlier printing of the voltage between two solutions of one salt in this form; it has not searched all the literature.

[^306-25]: Type D. Nernst, [p. 635](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n650/mode/1up). The statement on the temperature is this book's finding.

[^306-26]: Type D. Nernst, [p. 636](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n651/mode/1up), citing Helmholtz, *Berliner Sitzungsberichte* 1882, p. 836, which was not opened.

[^306-27]: Type D. Nernst, [p. 635](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n650/mode/1up).

[^306-28]: Type D. Nernst, p. 634.

[^306-29]: Type D. Nernst, [p. 637](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n652/mode/1up).

[^306-30]: Type D. Nernst, [pp. 636](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n651/mode/1up)–[637](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n652/mode/1up).

[^306-31]: Type D. Nernst, [pp. 635](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n650/mode/1up)–636. The paragraph is a paraphrase.

[^307-1]: Type D. [*Sitzungsberichte der Königlich Preussischen Akademie der Wissenschaften*](https://archive.org/details/sitzungsberichte1889deut/page/n32/mode/1up) 1889, p. 13.

[^307-2]: Type D. W. Nernst, “Die elektromotorische Wirksamkeit der Jonen”, [*Zeitschrift für physikalische Chemie* 4](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1889_4/page/n142/mode/1up) (1889), 129–181, dateline p. 181; the header on p. 129 states that chapters 3, 5, 6 and 7 had been communicated in extract in the Academy's proceedings. The day of issue of the extract, 14 February, and of the journal number, 20 August, are read in the machine text of the contents leaves.

[^307-3]: Type D. W. Nernst, “Zur Theorie umkehrbarer galvanischer Elemente”, [*Sitzungsberichte*](https://archive.org/details/sitzungsberichte1889deut/page/n104/mode/1up) 1889, 83–95, p. 83.

[^307-4]: Type D. Nernst, [p. 147](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1889_4/page/n160/mode/1up).

[^307-5]: Type D. Nernst, pp. 147 and [148](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1889_4/page/n161/mode/1up). The remark on the two classes of electrode is on p. 148.

[^307-6]: Type D. Nernst, [p. 146](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1889_4/page/n159/mode/1up).

[^307-7]: Type D. Nernst, *Zeitschrift* 4, pp. 137–142; the value is in equations (2) and (3).

[^307-8]: Type D. Nernst, p. 139. The recomputation is this book's.

[^307-9]: Type D. Nernst, [p. 142](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1889_4/page/n155/mode/1up), Table I.

[^307-10]: Type D. Nernst, p. 142 (measurements), and pp. 145–146 for the transport numbers 0.505 and 0.346 used in the absolute prediction. The recomputation is this book's.

[^307-11]: Type D. Nernst, [p. 144](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1889_4/page/n157/mode/1up).

[^307-12]: Type D. Nernst, pp. 144–145; the sentence is paraphrased.

[^307-13]: Type D. Nernst, [p. 148](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1889_4/page/n161/mode/1up), equations (6) and (7). Here the integration constant is written $A$ and is then absorbed in $P$.

[^307-14]: Type D. Nernst, pp. 148–149, equation (8).

[^307-15]: Type D. Nernst, [p. 150](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1889_4/page/n163/mode/1up). The page remarks that the analogy between evaporation and dissolution had been surmised before.

[^307-16]: Type D. Nernst, [*Sitzungsberichte* p. 89](https://archive.org/details/sitzungsberichte1889deut/page/n110/mode/1up), which says “Wie ich mir von Hrn. Ostwald gütigst mitgetheilten, noch nicht publicirten Beobachtungen entnehme” (as I gather from observations kindly communicated by Mr. Ostwald and not yet published; this book's translation).

[^307-17]: Type D. Nernst, [p. 153](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1889_4/page/n166/mode/1up).

[^307-18]: Type D. Nernst, pp. [154](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1889_4/page/n167/mode/1up)–155, equations (9)–(11). The page remarks that no measurements of cells of the second kind were known to the author.

[^307-19]: Type D. Nernst, [p. 162](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1889_4/page/n175/mode/1up).

[^307-20]: Type D. Nernst, pp. 155–156.

[^307-21]: Type D. Nernst, [p. 165](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1889_4/page/n178/mode/1up), citing J. Miesler, *Wiener Sitzungsberichte* 95 and 96 (1887) and *Monatshefte* 8, 371 (1887), which were not opened.

[^307-22]: Type D. Nernst, [p. 161](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1889_4/page/n174/mode/1up), Table V; measurements by the author, conductivities from Kohlrausch. The column of deviations is this book's.

[^307-23]: Type D. H. v. Helmholtz, “Ueber galvanische Ströme, verursacht durch Concentrationsunterschiede; Folgerungen aus der mechanischen Wärmetheorie”, read in the collected reprint, [*Wissenschaftliche Abhandlungen* 1](https://archive.org/details/wissenschaftlic00helmgoog/page/n851/mode/1up), pp. 840 ff., with equation (5a) on p. 848. The reprint names Wiedemann's *Annalen* 3, 201–216, and the Academy's monthly report of 26 November 1877; neither original was opened. Nernst, pp. 129 and 162.

[^307-24]: Type D. Nernst, p. 162.

[^307-25]: Type D. Nernst, [p. 163](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1889_4/page/n176/mode/1up), equations (12)–(14). The value “0·02542·10⁻⁸” printed there for a cgs factor has an exponent of the wrong sign: the factor is about $2.5\cdot10^{6}$ in cgs units, or 0.0254 volt.

[^307-26]: Type D. Nernst, [p. 164](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1889_4/page/n177/mode/1up).

[^307-27]: Type D. Nernst, pp. 166–167, Table VI. One sentence on p. 167 prints KCl where HCl is meant.

[^307-28]: Type D. Nernst, [p. 167](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1889_4/page/n180/mode/1up). The footnote there says that the relation had been contained implicitly in the author's formulas of mixed diffusion.

[^307-29]: Type D. M. Planck, “Ueber die Potentialdifferenz zwischen zwei verdünnten Lösungen binärer Electrolyte”, [*Annalen der Physik und Chemie* 40](https://archive.org/details/sim_annalen-der-physik_1890_40_8/page/n0/mode/1up) (1890), 561–576, p. 561.

[^307-30]: Type D. Planck, [p. 575](https://archive.org/details/sim_annalen-der-physik_1890_40_8/page/n14/mode/1up), with the footnote on the reduction of the data. The recomputation is this book's.

[^307-31]: Type D. Nernst, pp. [168](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1889_4/page/n181/mode/1up)–169. The second part uses the ratio of the conductivities of the two acid solutions.

[^307-32]: Type D. Nernst, p. 168.

[^307-33]: Type D. Nernst, pp. [180](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1889_4/page/n193/mode/1up)–181. The sentence is paraphrased.

[^307-34]: Type D. Nernst, [p. 181](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1889_4/page/n194/mode/1up).

[^307-35]: Type D. Nernst, [*Sitzungsberichte* p. 84](https://archive.org/details/sitzungsberichte1889deut/page/n105/mode/1up), equation (1); paraphrased.

[^307-36]: Type D. Nernst, [p. 133](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1889_4/page/n146/mode/1up), citing Kohlrausch, *Annalen* 26, 214 (1885), and estimating the error as mostly below one unit of the last digit.

[^307-37]: Type D. Nernst, [p. 161](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1889_4/page/n174/mode/1up); paraphrased.

[^307-38]: Type D. Planck, [p. 575](https://archive.org/details/sim_annalen-der-physik_1890_40_8/page/n14/mode/1up).

[^307-39]: Type D. Planck, [p. 561](https://archive.org/details/sim_annalen-der-physik_1890_40_8/page/n0/mode/1up), heading: published in extract in the proceedings of the society, meeting of 18 April 1890. The issue date of the journal number of 1889 is read in the machine text of its contents leaf.

[^308-1]: Type D. S. Arrhenius, “Über die Reaktionsgeschwindigkeit bei der Inversion von Rohrzucker durch Säuren”, [*Zeitschrift für physikalische Chemie* 4](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1889_4/page/n261/mode/1up) (1889), 226–248, dated on p. 248 “Leipzig, zweites (physikalisch-)chemisches Laboratorium. Juli 1889”; the contents pages give the issue of the number as 20 August 1889. Nernst's paper begins on p. 129.

[^308-2]: Type D. [*Zeitschrift* 4, p. 226](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1889_4/page/n239/mode/1up).

[^308-3]: Type D. John J. Hood, “On the Influence of Heat on the Rate of Chemical Change”, [*Philosophical Magazine* (5) 20](https://archive.org/details/londonedinburg5201885lond/page/n336/mode/1up) (1885), 323–328; the number is that of October 1885. The author is given as “John J. Hood, D.Sc. (Lond.)”.

[^308-4]: Type D. [*Philosophical Magazine* (5) 20, p. 325](https://archive.org/details/londonedinburg5201885lond/page/n338/mode/1up).

[^308-5]: Type D. [*Philosophical Magazine* (5) 20, pp. 326–328](https://archive.org/details/londonedinburg5201885lond/page/n339/mode/1up): Table I for $a$ and $b$, p. 327 for the formula, p. 328 for the sentence quoted. The derivation of the rate constant from $y(a+t)=b$ is this book's.

[^308-6]: Type D. [*Zeitschrift* 4, p. 227](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1889_4/page/n240/mode/1up).

[^308-7]: Type D. [*Zeitschrift* 4, p. 227](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1889_4/page/n240/mode/1up), table 1.

[^308-8]: Type D. [*Zeitschrift* 4, pp. 227–230](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1889_4/page/n240/mode/1up). The other observers are as the paper cites them; their publications were not opened. The paper prints no uncertainty for these eight tables. For van 't Hoff's own temperatures see the table of the dibromosuccinic acid in §29.4.

[^308-9]: Type D. [*Zeitschrift* 4, p. 229](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1889_4/page/n242/mode/1up).

[^308-10]: Type D. [*Zeitschrift* 4, p. 228](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1889_4/page/n241/mode/1up).

[^308-11]: Type D. [*Zeitschrift* 4, pp. 229–230](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1889_4/page/n243/mode/1up). The fits with two constants and the quadratic terms are this book's.

[^308-12]: Type D. [*Zeitschrift* 4, pp. 231–232](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1889_4/page/n244/mode/1up). On p. 232 one clause says that internal friction falls with temperature and the next that it grows by 2 percent per degree.

[^308-13]: Type D. [*Zeitschrift* 4, p. 232](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1889_4/page/n245/mode/1up).

[^308-14]: Type D. [*Zeitschrift* 4, p. 233](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1889_4/page/n246/mode/1up).

[^308-15]: Type D. [*Zeitschrift* 4, p. 234](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1889_4/page/n247/mode/1up).

[^308-16]: Type D. [*Zeitschrift* 4, pp. 235–238](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1889_4/page/n249/mode/1up).

[^308-17]: Type D. [*Zeitschrift* 4, pp. 242–248](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1889_4/page/n255/mode/1up).

[^308-18]: Type D. S. Arrhenius, “Über die Gültigkeit des Beweises von Herrn Planck für das van't Hoffsche Gesetz”, [*Zeitschrift* 9](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1892_9/page/n341/mode/1up) (1892), 330–334, p. 330. The lecture is in [*Zeitschrift* 8](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1891_8/page/n654/mode/1up) (1891), 647–656; the remark of 1888 is cited as *Annalen* 34, p. 139, the paper of February 1888 in §30.5.

[^308-19]: Type D. [*Zeitschrift* 9, p. 331](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1892_9/page/n342/mode/1up). The circular was not opened; the dates are Arrhenius's.

[^308-20]: Type D. [*Zeitschrift* 9, p. 332](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1892_9/page/n343/mode/1up).

[^308-21]: Type D. [*Zeitschrift* 9, p. 333](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1892_9/page/n344/mode/1up), with a reference to Thomsen, *Thermochemische Untersuchungen* 3, p. 34 (1883), which was not opened.

[^308-22]: Type D. [*Zeitschrift* 9, p. 334](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1892_9/page/n345/mode/1up), dated “Stockholm, Februar 1892”.

[^308-23]: Type D. M. Planck, “Erwiderung auf einen von Herrn Arrhenius erhobenen Einwand”, [*Zeitschrift* 9, p. 636](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1892_9/page/n647/mode/1up).

[^308-24]: Type D. [*Zeitschrift* 9, pp. 636–637](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1892_9/page/n648/mode/1up), dated “Berlin, Mai 1892”.

[^308-25]: Type R. M. Planck, [*Wissenschaftliche Selbstbiographie*](https://archive.org/details/max-planck.-vortrage-reden-erinnerungen), in the reprint of 2001, p. 57.

[^308-26]: Type D. M. Planck, the lecture at Halle, [*Zeitschrift* 8, p. 656](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1891_8/page/n663/mode/1up).
