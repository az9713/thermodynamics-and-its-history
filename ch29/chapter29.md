## Chapter 29. Van 't Hoff: chemical dynamics and osmotic pressure

A chemical reaction can continue in both directions even when the measured composition stops changing. That observation brings the question of reversibility in Chapter 28 into the laboratory. Molecules of one kind turn into another, the reverse change proceeds beside it, and a measurement finds a composition that stays fixed while the temperature is fixed. Jacobus Henricus van 't Hoff, in Amsterdam, asked what follows from the two changes taken as rates, and what follows from the laws of heat alone.[^290-1]

> **Question.** Can the laws of heat tell us both where a reaction reaches equilibrium and how fast it gets there?

His book of 1884 sets two opposite rates against each other, states from the laws of heat how their ratio changes with temperature, and obtains from reversible paths the work that a change can give. It leaves out the proof of the temperature law. Memoirs presented in Stockholm in October 1885 print that proof. With an article printed in the Netherlands and a German paper of 1887, they give a dissolved substance a reversible path of its own: a wall that lets the solvent through and holds the rest. The pressure on that wall obeys, for dilute solutions, a law of the form known for gases. For many salts it is larger than the count of dissolved formula units predicts, and van 't Hoff writes the excess as a factor to be measured.[^290-2]


<figure id="fig29-1" class="fig drawn">
<a href="fig/timeline.svg"><img src="fig/timeline.svg" alt="Vertical timeline from Pfeffer’s book of 1877 to Arrhenius’s paper of 1889." width="600" height="950"></a>
<figcaption><strong>Fig. 29.1.</strong> Modern reconstruction. The dated works and acts of this chapter. Entries known only to the year stand beside the middle of that year. Positions are to scale in time; the labels are spread to stay legible. </figcaption>
</figure>

<figure id="fig29-2" class="fig gallery">
<a href="img/vanthoff-portrait-1899.jpg"><img src="img/vanthoff-portrait-1899.jpg" alt="Van ’t Hoff, heliogravure published in the Zeitschrift für physikalische Chemie in 1899." width="1221" height="2000"></a>
<figcaption><strong>Fig. 29.2.</strong> Van ’t Hoff, heliogravure published in the <em>Zeitschrift für physikalische Chemie</em> in 1899. <a href="https://commons.wikimedia.org/wiki/File:Jacobus_Henricus_van_%E2%80%99t_Hoff_01.jpg">Commons, File:Jacobus Henricus van ’t Hoff 01.jpg</a></figcaption>
</figure>

<figure id="fig29-3" class="fig gallery">
<a href="img/vanthoff-ostwald-1905.jpg"><img src="img/vanthoff-ostwald-1905.jpg" alt="Van ’t Hoff with Wilhelm Ostwald, photogravure published in the Zeitschrift für physikalische Chemie in 1905." width="1500" height="1154"></a>
<figcaption><strong>Fig. 29.3.</strong> Van ’t Hoff with Wilhelm Ostwald, photogravure published in the <em>Zeitschrift für physikalische Chemie</em> in 1905. <a href="https://commons.wikimedia.org/wiki/File:Van_%27t_Hoff_und_Ostwald_01.jpg">Commons, File:Van &#x27;t Hoff und Ostwald 01.jpg</a></figcaption>
</figure>

<figure id="fig29-4" class="fig gallery">
<a href="img/vanthoff-gentz-1905.jpg"><img src="img/vanthoff-gentz-1905.jpg" alt="Van ’t Hoff, drawing by Ismaël Gentz, April 1905." width="480" height="629"></a>
<figcaption><strong>Fig. 29.4.</strong> Van ’t Hoff, drawing by Ismaël Gentz, April 1905. <a href="https://commons.wikimedia.org/wiki/File:Van_%E2%80%99t_Hoff_Gentz.jpg">Commons, File:Van ’t Hoff Gentz.jpg</a></figcaption>
</figure>
### Starting quantities

Chapter 10 gives Avogadro's hypothesis, and Chapter 13 (§13.6) the law of ideal gases in Clapeyron's form $pv=R(267+t)$, with $R$ taken for the weight considered. Chapter 18 gives reversible heat, work and entropy. Chapter 27 gives the chemical potential, the condition of equilibrium among substances that can change into one another, and the electrical work of a cell. Van 't Hoff's own units are kilogram-calories, kilogram-force meters and a quantity of substance equal to its molecular weight in kilograms; each section states the conversion where it uses them.

| Symbol | Quantity | Meaning or units |
|---|---|---|
| $t$, $T$ | Time; absolute temperature | s or min; K. His Celsius temperature is written $\theta_C$. |
| $c_i$ | Concentration of substance $i$ | mol/m³ unless stated. |
| $\nu_i$, $\xi$ | Stoichiometric number, extent of reaction | $\nu_i>0$ for products of the chosen direction; $\xi$ in mol. |
| $n$ | Order of a rate law | Dimensionless. Amounts of substance are $n_i$, always with an index. |
| $k_+$, $k_-$ | Rate constants of the two directions | Units set by the order. His $k'$, $k''$. |
| $Q$ | Concentration quotient of any state | Product of $(c_i/c^\circ)^{\nu_i}$; dimensionless. |
| $K$ | Equilibrium constant | Value of $Q$ at equilibrium; $K_c$ or $K_p$ when the standard state matters. In §§29.2 to 29.4, $K$ without an index is also his ratio in his units. |
| $\mathcal K$ | His logarithmic constant of 1887 | $\sum_i \nu_i i_i\ln c_i$; the paper prints konst. |
| $\kappa_i$ | Exponents fitted in the Guldberg–Waage form | Dimensionless; he prints $k$. |
| $\mu_i$, $a_i$ | Chemical potential, activity | J/mol; dimensionless. |
| $U,H,S,F,G$ | Internal energy, enthalpy, entropy, Helmholtz and Gibbs energies | J, or J/mol where stated. |
| $q$ | Heat evolved by a change in a stated direction | His calories per molecular quantity in kilograms. |
| $W$ | Maximum work of a change, his work of affinity | Same units as stated at use; he prints $A$. |
| $T_{\rm tr}$ | Transition temperature | K; he prints $P$. |
| $\mathcal E$, $\mathsf F$ | Electromotive force, Faraday constant | V; C/mol. |
| $\Pi$, $V$ | Osmotic pressure; volume of solution | Pa; m³. He prints $P$, $V$. |
| $p$, $p^*$ | Vapor pressure of a solution and of the pure solvent | Pa. |
| $R$ | Gas constant | J/(mol K). His 845.05 kgf m per kilogram-molecule per degree is written $R_{\rm h}$. |
| $J$ | Heat units in one unit of work | He prints $A=1/423$ or $1/423.55$. |
| $i$ | Van 't Hoff's factor | $\Pi V/(n_2RT)$ with $n_2$ counted from the formula weight. An index on $i$ labels the substance. |
| $x$, $\bar V_1$ | Mole fraction of solute; partial molar volume of solvent | Dimensionless; m³/mol. |

In sections that count substances in a reaction, the running index is $j$, so that $i_j$ is the factor of substance $j$.

## 29.1 Amsterdam, to 1884. Following a reaction in time

### Situation

The laboratory to which the last chapter pointed is in Amsterdam. This chapter enters it at a change that is still on its way, followed sample by sample, before any composition at rest. The book that reports the work, *Études de dynamique chimique*, appeared in Amsterdam in 1884. Its dedication page reads “A la mémoire de mon élève Jan Jacob van Valkenburg, décédé le 4 Décembre 1883” (“To the memory of my pupil Jan Jacob van Valkenburg, who died on 4 December 1883”, this book's translation). The page gives the name, the relation and the date of death, and nothing further about the pupil.[^291-1]

Its author, Jacobus Henricus van 't Hoff, had been born in Rotterdam on 30 August 1852. He took a technologist's diploma at Delft in 1871, studied at Leiden, worked with Kekulé at Bonn and with Wurtz in Paris, and received a doctorate at Utrecht on 22 December 1874. A teaching post did not follow. His later biographer and pupil Ernst Cohen writes that the continued vain search for one was “eine bittere Erfahrung für ihn” (“a bitter experience for him”, this book's translation); in the meantime van 't Hoff gave private lessons. In March 1876 he obtained a post at the State Veterinary School in Utrecht to teach chemistry and physics.[^291-2]

The post became part of an attack. Van 't Hoff had published in 1874 and 1875 on the arrangement of atoms in space. In 1877 Hermann Kolbe, a professor at Leipzig and the editor of the *Journal für praktische Chemie*, wrote in his own journal: “Ein Dr. J. H. van't Hoff, an der Thierarzneischule zu Utrecht angestellt, findet, wie es scheint, an exakter chemischer Forschung keinen Geschmack” (“A Dr. J. H. van 't Hoff, employed at the Veterinary School in Utrecht, has, it seems, no taste for exact chemical research”, this book's translation). The same page says that he had found it more convenient to mount Pegasus. In the autumn of 1877 the Amsterdam Athenaeum became a university and van 't Hoff went there as lecturer; in 1878 he became professor of chemistry, mineralogy and geology.[^291-3]

The introduction to the *Études* states the problem that the laboratory work was meant to solve. A physical property can be compared between substances because it is a constant of the substance under stated conditions. For chemical behavior, van 't Hoff says, the available numbers were of another kind. He takes the Russian chemist Menschutkin's experiments on acids and alcohols heated at 155 °C, which give an “initial speed” and a “limit”. Both change with temperature and with volume in ways not then known, so that relations drawn from them can have only a relative value, however interesting. He does not deny their merit. The complaint is that they are not yet the characteristic constants against which a formula of constitution could be tested, and “C'est pourquoi j'ai tenté, par le présent travail, de contribuer à améliorer la situation dans la mesure de mes forces” (“That is why I have tried, by the present work, to help improve the situation as far as my powers allow”, this book's translation).[^291-4]

A rate constant of that kind has to be extracted from readings. The first part of the book does it for the simplest case, and the third part of the study of the course of change turns the argument round and asks what the course of a reaction can say about the number of molecules that take part in it.


<figure id="fig29-5" class="fig gallery">
<a href="img/etudes-1884-title.jpg"><img src="img/etudes-1884-title.jpg" alt="Title page of Études de dynamique chimique, Amsterdam, 1884." width="1017" height="1645"></a>
<figcaption><strong>Fig. 29.5.</strong> Title page of <em>Études de dynamique chimique</em>, Amsterdam, 1884. <a href="https://archive.org/details/etudesdedynamiqu00hoff/page/n8/mode/1up">Internet Archive, etudesdedynamiqu00hoff, page 9</a></figcaption>
</figure>
### Work

#### The equation to be tested

Van 't Hoff writes $C$ for the concentration, the quantity of substance in unit volume, and supposes for a change that a single molecule can undergo that the amount changing per unit time is proportional to the amount still able to change:

$$-\frac{dC}{dt}=kC, \tag{29.1}$$

with $k$ constant. He calls such a change *unimolecular*. The equation is a hypothesis. It has two consequences that measurements can test, and both follow by elementary calculus.[^291-5]

**The integrated form.** Let $C_0>0$ be the concentration at $t=0$. Multiply (29.1) by $e^{kt}$. Then $d(Ce^{kt})/dt=e^{kt}(dC/dt+kC)=0$, so $Ce^{kt}$ keeps its initial value $C_0$. Hence every solution is

$$C(t)=C_0e^{-kt},\qquad \ln\frac{C_0}{C(t)}=kt. \tag{29.2}$$

The quotient $(1/t)\ln(C_0/C)$ must come out the same at every time. Van 't Hoff tabulates it with common logarithms. This book writes that tabulated number $k_{10}$:

$$k_{10}=\frac1t\log_{10}\frac{C_0}{C(t)}=\frac{k}{\ln10}\approx\frac{k}{2.303}. \tag{29.3}$$

His footnote states the factor: the $k$ of the integrated equation on that page corresponds to $1/2.303$ of its first value.[^291-6]

**The volume.** By (29.2) the fraction $C(t)/C_0=e^{-kt}$ does not contain $C_0$. Dilute the solution and the same fraction changes in the same time. Van 't Hoff states this as his conclusion: “La quantité transformée est indépendante du volume occupé par ce qui se transforme” (“The quantity transformed is independent of the volume occupied by what is transforming”, this book's translation).[^291-6] The converse also holds, and it shows that the property singles out (29.1). Suppose a rate law $-dC/dt=f(C)$ leaves fractions independent of the starting concentration, so that the solution from $C_0$ is $C_0g(t)$ with one function $g$. Differentiating, $-dC/dt=-C_0g'(t)$, which is $\left(-g'(t)/g(t)\right)C$. The left side depends on the state $C$ only. At $t=0$, where $g=1$, it gives $f(C_0)=-g'(0)\,C_0$ for every $C_0$. So $f$ is proportional to $C$. This converse is this book's addition.

#### A titration that counts molecules

<figure id="fig29-6" class="fig gallery">
<a href="img/etudes-1884-fig-I-p15.jpg"><img src="img/etudes-1884-fig-I-p15.jpg" alt="Fig. I of the Études (p. 15): the apparatus for titrating dibromosuccinic acid at 100 °C." width="1017" height="1645"></a>
<figcaption><strong>Fig. 29.6.</strong> Fig. I of the <em>Études</em> (p. 15): the apparatus for titrating dibromosuccinic acid at 100 °C. <a href="https://archive.org/details/etudesdedynamiqu00hoff/page/n30/mode/1up">Internet Archive, etudesdedynamiqu00hoff, page 15</a></figcaption>
</figure>

The test case is dibromosuccinic acid in water, which on heating loses hydrogen bromide and leaves bromomaleic acid. Van 't Hoff writes

$$\mathrm{C_4H_4O_4Br_2=BrH+C_4H_3O_4Br}. \tag{29.4}$$

Bandrowski (printed “Brandowski” in the *Études*) and Petri had observed the change before him; a preliminary study showed him that it had the simplicity he wanted. The reason it can be followed with a burette is that it changes the amount of base the solution needs. A molecule of dibromosuccinic acid neutralizes two equivalents of base. After (29.4) there are two acids where there was one: hydrobromic acid takes one equivalent and bromomaleic acid two, three in all.[^291-7]

Let $c_0$ be the initial concentration, $x$ the fraction changed, and $Y$ the titre, the volume of standard baryta water needed for a sample of fixed volume. With $\alpha$ the constant that converts equivalents into volume of baryta,

$$Y=\alpha c_0\bigl[2(1-x)+3x\bigr]=\alpha c_0(2+x). \tag{29.5}$$

At the start $x=0$ and $Y_1=2\alpha c_0$. Divide (29.5) by this: $Y/Y_1=1+x/2$, so $x=2Y/Y_1-2$, and the unchanged fraction is

$$u=1-x=3-\frac{2Y}{Y_1}. \tag{29.6}$$

This is van 't Hoff's relation $C_n=C_1(3-2T_n/T_1)$, with $T$ for titre; this book writes $Y$ and keeps $T$ for temperature.

The end point is a check on (29.4). A solution of initial titre 10.835 gave 16.265 after three and a quarter hours at 100 °C and 16.3 after four. The mean of the two is 50.28 percent above the start, against 50 percent required. Van 't Hoff records that a closer study showed changes not expressed by the equation, which raised the titre regularly by a little more than half, and that he neglected the excess because it is small.[^291-7]

For the time course he used the vessel of his Fig. I. A flask held 300 cm³ of water at 100 °C. A small tube inside it, charged with 3.696 g of the acid, was crushed at a chosen moment, and shaking dissolved the acid at once. At measured intervals he blew liquid out through a side tube into a marked tube of 11¼ cm³ standing in ice water, which stopped the change, and then titrated it with baryta of strength 0.0894 normal.[^291-8]

**Measurement equation.** $k_{10}=(1/t)\log_{10}\left[Y_1/(3Y_1-2Y)\right]$, from (29.3) and (29.6).

**Data.** The book gives $Y_1=10.21$, marked “calculé”, and eighteen titres.

| $t$ / min | $Y$ | $u$ | $k_{10}$ recomputed / min⁻¹ | printed |
|---:|---:|---:|---:|---:|
| 2 | 10.53 | 0.9373 | 0.01406 | 0.0141 |
| 4 | 10.79 | 0.8864 | 0.01309 | 0.0131 |
| 6 | 11.05 | 0.8355 | 0.01301 | 0.0130 |
| 8 | 11.25 | 0.7963 | 0.01237 | 0.0124 |
| 10 | 11.55 | 0.7375 | 0.01322 | 0.0132 |
| 13 | 11.94 | 0.6611 | 0.01382 | 0.0138 |
| 16 | 12.29 | 0.5926 | 0.01420 | 0.0142 |
| 19 | 12.53 | 0.5455 | 0.01385 | 0.0138 |
| 22 | 12.84 | 0.4848 | 0.01429 | 0.0143 |
| 26 | 13.03 | 0.4476 | 0.01343 | 0.0134 |
| 30 | 13.30 | 0.3947 | 0.01346 | 0.0135 |
| 34 | 13.57 | 0.3418 | 0.01371 | 0.0137 |
| 39 | 13.71 | 0.3144 | 0.01289 | 0.0129 |
| 45 | 14.05 | 0.2478 | 0.01346 | 0.0135 |
| 52 | 14.32 | 0.1949 | 0.01366 | 0.0137 |
| 60 | 14.52 | 0.1557 | 0.01346 | 0.0135 |
| 71 | 14.69 | 0.1224 | 0.01285 | 0.0128 |
| 90 | 15.03 | 0.0558 | 0.01392 | 0.0139 |

**Inference.** While the unchanged fraction falls from 0.94 to 0.06, the quotient shows no steady rise or fall. Its mean is 0.01349 and it lies between 0.01237 and 0.01429. A second-order law does not do this. If the rate went as $C^2$, then $(1/u-1)/t$ would be the constant quantity; computed from the same titres it climbs from 0.033 at 2 minutes to 0.188 at 90. The data do not exclude an order a little above 1. For $-dC/dt=kC^n$ with $n\ne1$, integration gives $u^{1-n}=1+(n-1)bt$, where $b=kC_0^{\,n-1}$ is a rate in min⁻¹. With $n=1.05$ and $b=0.0318$ min⁻¹, the quotient $(1/t)\log_{10}(1/u)$ would fall only from 0.0138 at 2 minutes to 0.0129 at 90, inside the scatter of the eighteen values.

**Uncertainty.** The book states none. Differentiating (29.3) with (29.6) gives the effect of an error $\delta Y$:

$$\delta k_{10}=\frac{2\,\delta Y}{t\,u\,Y_1\ln10}. \tag{29.7}$$

An error of 0.01 in a titre moves the constant by 0.00045 at 2 minutes, by 0.00013 at 8 minutes and by 0.00007 in the middle of the run. The row at 8 minutes stands 0.0011 below the mean, which would take an error of about 0.08 in the titre. The scatter is therefore several times what a reading error in the last printed figure would give. The excess of the end point has a smaller effect: putting the final ratio at 1.5028 in place of 1.5 changes the first constant from 0.01406 to 0.01398 and the last from 0.01392 to 0.01349.

One number does not fit, by this book's arithmetic. A mass of 3.696 g of an acid of molecular weight 276, with two equivalents to the molecule, in 300 cm³ of water, gives in 11¼ cm³ a quantity that neutralizes 11.23 cm³ of 0.0894 normal baryta. The book prints 10.21, marked as calculated, about nine percent less. All eighteen printed constants follow from 10.21. Several measured titres lie below 11.23, and by (29.5) no titre of the changing solution can lie below its starting value.

#### Arsine: the number of molecules read from the course

In the third part of his study of the course of change van 't Hoff reverses the question. Let the rate be

$$-\frac{dC}{dt}=kC^n, \tag{29.8}$$

where, in his words, $n$ expresses the number of molecules, “il s'agit de déterminer cette grandeur par l'expérience” (“the task is to determine this quantity by experiment”, this book's translation).[^291-9]

**The integrated form for $n\ne1$.** For $C>0$,

$$\frac{d}{dt}C^{1-n}=(1-n)C^{-n}\frac{dC}{dt}=(n-1)k,$$

so

$$C^{1-n}-C_0^{1-n}=(n-1)kt. \tag{29.9}$$

Van 't Hoff writes the two cases as $\ln(1/C)$, or $1/C^{n-1}$, equal to $kt$ plus a constant, absorbing $n-1$ into his constant. The logarithmic case is the limit of the power: $(C^{1-n}-C_0^{1-n})/(n-1)$ tends to $\ln(C_0/C)$ as $n\to1$, by the derivative of $C_0^{1-n}$ and $C^{1-n}$ with respect to $n$. For $n>1$ and $k>0$ the right side of (29.9) grows without bound and $C$ stays positive.

The equation then written for arsine is $4\,\mathrm{AsH_3=As_4+6H_2}$. If four molecules had to meet, $n$ would be 4 and $u^{-3}-1$ would grow in proportion to the time. Arsine was held at constant volume, and the pressure was followed. The arsenic leaves the gas, so each arsine molecule that changes is replaced by one and a half molecules of hydrogen. With $P_1$ the initial pressure, $P=P_1\left[(1-x)+\tfrac32x\right]$, so

$$u=3-\frac{2P}{P_1}, \tag{29.10}$$

the same form as (29.6).[^291-10]

| $t$ / h | $P$ / mm | $(1/t)\log_{10}(1/u)$ | $(u^{-3}-1)/t$ |
|---:|---:|---:|---:|
| 0 | 784.84 | | |
| 3 | 878.5 | 0.03948 | 0.422 |
| 4 | 904.05 | 0.03931 | 0.491 |
| 5 | 928.02 | 0.03943 | 0.581 |
| 6 | 949.28 | 0.03931 | 0.683 |
| 7 | 969.08 | 0.03933 | 0.814 |
| 8 | 987.19 | 0.03935 | 0.975 |

The recomputed numbers agree with both printed columns. The third column varies by less than one part in two hundred. The fourth more than doubles. For phosphine, decomposing over 46.3 hours, the same two quantities are these.

| $t$ / h | $P$ / mm | $(1/t)\log_{10}(1/u)$ | $(u^{-3}-1)/t$ |
|---:|---:|---:|---:|
| 0 | 758.01 | | |
| 4 | 769.34 | 0.00330 | 0.024 |
| 9 | 781.46 | 0.00308 | 0.023 |
| 14 | 795.57 | 0.00324 | 0.026 |
| 24 | 819.16 | 0.00318 | 0.029 |
| 35.9 | 843.71 | 0.00310 | 0.032 |
| 46.3 | 865.22 | 0.00312 | 0.037 |

The third column lies between 0.00308 and 0.00330. The fourth rises from 0.024 at 4 hours to 0.037 at 46.3 hours. At 9 hours the book prints 0.024 in the last column, where the readings give 0.023. Van 't Hoff concluded that the change is unimolecular, that “chaque molécule d'hydrogène arsénié se décompose indépendamment de toute autre” (“each molecule of arsine decomposes independently of every other”, this book's translation), by $\mathrm{AsH_3=As+3H}$, and that the molecules of arsenic and of hydrogen form afterwards.[^291-11]

The measurement establishes that the pressure follows a first-order law under the conditions used. The step from there to what a single molecule does is a further inference, and the last part of this section shows that it can fail.

#### Changing the volume: Reicher and bromine

<figure id="fig29-7" class="fig gallery">
<a href="img/etudes-1884-fig-XVIII-p89.jpg"><img src="img/etudes-1884-fig-XVIII-p89.jpg" alt="Fig. XVIII of the Études (p. 89): the dilution apparatus for Reicher’s experiment." width="1017" height="1645"></a>
<figcaption><strong>Fig. 29.7.</strong> Fig. XVIII of the <em>Études</em> (p. 89): the dilution apparatus for Reicher’s experiment. <a href="https://archive.org/details/etudesdedynamiqu00hoff/page/n104/mode/1up">Internet Archive, etudesdedynamiqu00hoff, page 89</a></figcaption>
</figure>

A method that uses one run has a weakness that van 't Hoff names. If some disturbing influence acts on the course of the change, the shape of the curve no longer shows $n$. He proposed instead to change the volume by a large factor and compare the speeds. In one vessel before and after dilution, with the same $k$ in (29.8),

$$\frac{v_1}{v_2}=\left(\frac{C_1}{C_2}\right)^{n},\qquad
n=\frac{\ln(v_1/v_2)}{\ln(C_1/C_2)}, \tag{29.11}$$

where $v=-dC/dt$. Division removes $k$; taking logarithms gives the second form. Doubling the volume then cuts $v$ to a half, a quarter or an eighth as $n$ is 1, 2 or 3. The speed here is the fall of concentration per unit time. The number of moles changed per unit time is $Vv$ and carries one more factor of the volume.[^291-12]

Bromine added to fumaric acid in water gives dibromosuccinic acid, and the product then decomposes, which spoils the constant-volume method. “C'est M. Reicher qui, dans mon laboratoire, a fait usage” of the variable-volume method (“It is Mr. Reicher who, in my laboratory, made use” of it, this book's translation). The apparatus, Fig. XVIII, was filled completely with a solution holding 2.3 g of fumaric acid and the corresponding quantity of bromine per liter, so that no bromine could evaporate. A plunger cylinder displaced liquid through a tap; a measured portion was run into potassium iodide and titrated with thiosulfate, then called hyposulfite. The volume of titrant is proportional to the concentration of bromine, and the choice of unit cancels in (29.11). Water was then let in through the tap and the titrations repeated.[^291-13]

**Data.** Before dilution the titre was 8.88 at 0 minutes and 7.87 at 95. After dilution it was 3.81 at 0 and 3.51 at 132.

**Measurement equation.** Speeds are replaced by differences over each interval, $v_1=(8.88-7.87)/95=0.01063$ and $v_2=(3.81-3.51)/132=0.002273$, and concentrations by the means $8.375$ and $3.66$. Then (29.11) gives $n=1.864$. With the printed rounded speeds, 0.0106 and 0.00227, the result is 1.862. The book prints 1.87. Its footnote on the means shows a minus sign, $(8.88-7.87)/2$, where a mean needs a plus; with that subtraction carried through both means the result would be 1.27.[^291-14]

**What the finite intervals do.** Suppose the true order is 2 and write $C_a$, $C_b$ for the concentrations at the ends of an interval $\Delta t$. Equation (29.9) with $n=2$ reads $1/C_b-1/C_a=k\,\Delta t$, hence

$$\frac{C_a-C_b}{\Delta t}=kC_aC_b=k\left(\bar C^2-\frac{\delta^2}{4}\right),\qquad
\bar C=\frac{C_a+C_b}{2},\quad\delta=C_a-C_b. \tag{29.12}$$

The exact difference quotient is $k$ times the square of the geometric mean. Using the arithmetic mean $\bar C$ leaves the factor $f=1-\delta^2/4\bar C^2$, so the estimate is $2+\ln(f_1/f_2)/\ln(\bar C_1/\bar C_2)$. Here $f_1=0.9964$ and $f_2=0.9983$, and the estimate for a true second-order change with these initial titres, rate constant and times comes out 1.997. The shortcut is not what separates 1.86 from 2.

**Uncertainty.** The second difference is only 0.30. A change of 0.01 in it moves $n$ to 1.82 or 1.91; the same change in the first difference moves it to 1.85 or 1.88. Read the other way, if $n$ were exactly 2, the two runs would give constants $k$ that differ by about 12 percent, the diluted one the larger.

**Inference.** Van 't Hoff writes that a change of one, two or three molecules free of disturbance would give 1, 2 or 3; disturbances being expected here, values somewhat off the whole numbers will appear, and 1.87 permits the change to be regarded as bimolecular, as one might have expected.[^291-14] The data select 2 among the whole numbers. They rest on one pair of intervals.

#### Cyanic acid, and a doubt

Gaseous cyanic acid turns into a solid, cyamelide, on the walls of its vessel, and the solid speeds the change that makes it. Van 't Hoff says that the question of how many molecules of the acid act together had occupied him at various times over several years, and that more than 500 experiments were made towards it. He compared speeds at very different concentrations and tried to keep the state of the walls the same: first initial speeds in clean vessels, then speeds in different parts of one vessel already coated, then speeds in the same place. The pressure of the gas, reduced to 0 °C, served as the concentration.[^291-15]

Seven results are tabulated. Each uses two observations, $C$ at the beginning and end of an interval at high and at low concentration, and (29.11) with difference quotients and mean concentrations.

| No. | high: interval, $C$ | low: interval, $C$ | $n$ recomputed | printed |
|---:|---|---|---:|---:|
| 1 | 23 h, 188.84 → 153.46 | 20 h, 79.07 → 76.04 | 2.93 | 2.9 |
| 2 | 72 h, 126.44 → 117.66 | 48 h, 221.2 → 189.15 | 3.27 | 3.3 |
| 3 | 24 h, 356.72 → 320.68 and 24 h, 304.66 → 280.56 | 48 h, 160.34 → 152.33 | 2.87 | 2.9 |
| 4 | 23 h, 244.97 → 220.37 | 47 h, 111.03 → 105.3 | 2.83 | 2.8 |
| 5 | 24 h, 533.77 → 514.23 | 73 h, 261.31 → 253.96 | 2.94 | 2.9 |
| 6 | 48 h, 568.7 → 555.56 | 353 h, 283.36 → 271.47 | 2.97 | 3 |
| 7 | 17 h, 271.43 → 244.97 | 23½ h, 109.48 → 107.28 | 3.24 | 3.2 |

In No. 2 the higher concentration comes second: the gas was compressed by letting mercury into the vessel. In No. 3 the gas occupied one compartment, then both, then one again, and the two observations in the single compartment are averaged before comparison, as his footnote says. The fifth run had dry air added to lessen the influence of the walls, and in the sixth a circulation of town water also held the temperature of one compartment steady. All seven exponents follow from the printed pressures, and their mean is 3.01.[^291-16]

He calls it very probable that the polymerization is trimolecular, $3\,\mathrm{CNOH=C_3N_3O_3H_3}$. He then withholds certainty. All doubt would vanish from his mind, he writes, if his own researches on the wetting of walls had not shown him “combien est grande l'action perturbatrice d'une couche de cyamélide” (“how great is the disturbing action of a layer of cyamelide”, this book's translation) which, produced in the reaction, covers the apparatus.[^291-17]

A short modern calculation shows what such a layer can do to an exponent. Suppose the change happens on the wall, with area $A$ around a volume $V$ of gas, at a rate proportional to $C^m$ per unit area. Then $v=k_s(A/V)C^m$, and two vessels or two fillings give

$$\frac{\ln(v_1/v_2)}{\ln(C_1/C_2)}=m+\frac{\ln\left[(A_1/V_1)/(A_2/V_2)\right]}{\ln(C_1/C_2)}. \tag{29.13}$$

The measured exponent equals $m$ if the product $k_sA/V$ is the same in both observations. Equation (29.13) is written for the same $k_s$ in both. This is why the three groups of experiments were arranged to hold the walls alike, and why a deposit that keeps growing leaves a doubt. Equation (29.13) is an illustration; it is not a claim about the values of $m$ or $A$ in his vessels.

#### A mixture shows itself

The same curves can test purity. Suppose a sample is a mixture of two isomers that decompose independently, each by (29.1), with constants $k_1$ and $k_2$. An observer who does not know this measures $C=C_1+C_2$ and finds $-dC/dt=k_1C_1+k_2C_2$, which is not a constant times $C$ unless $k_1=k_2$. Van 't Hoff makes that exception in a footnote. He tried the method on dibromosuccinic acid, on its isomer isodibromosuccinic acid, and on a mixture of the two, this time in sealed tubes at 50 °C.[^291-18]

**Which way the constant drifts.** Set $w_i=C_i/C$, so that $w_1+w_2=1$, and define the instantaneous constant $k_{\rm app}=-d\ln C/dt=w_1k_1+w_2k_2$. Since $d\ln w_i/dt=d\ln C_i/dt-d\ln C/dt=k_{\rm app}-k_i$,

$$\frac{dk_{\rm app}}{dt}=\sum_iw_ik_i\,(k_{\rm app}-k_i)
=k_{\rm app}^2-\sum_iw_ik_i^2
=-\sum_iw_i\,(k_i-k_{\rm app})^2\le0. \tag{29.14}$$

The last step expands the square and uses $\sum_iw_i=1$. The inequality is strict when both components are present and $k_1\ne k_2$. The faster component is used up first, and the mixture drifts towards the slower one.

The tables do not list $k_{\rm app}$. They list the average from the start, $\bar k(t)=(1/t)\ln[C(0)/C(t)]=(1/t)\int_0^tk_{\rm app}\,ds$. Differentiating,

$$\frac{d\bar k}{dt}=\frac{k_{\rm app}(t)-\bar k(t)}{t}\le0, \tag{29.15}$$

because $\bar k(t)$ is the mean of values that were all at least as large as $k_{\rm app}(t)$. So the tabulated constant of a mixture must fall as well. The division by $\ln10$ changes no sign.

**Data.** The pure acid: initial titre 10.095, then 10.37 at 214 minutes and 10.57 at 380. The isomer reacts already at room temperature, so van 't Hoff gives two titres, 9.83 when the solution was made and 9.94 when timing began; its constant is $(1/t)\log_{10}[(3Y_1-2Y_2)/(3Y_1-2Y)]$ with $Y_1=9.83$, $Y_2=9.94$, which follows from (29.6) by dividing the unchanged fraction at time $t$ by that at the start. Its titres were 10.45, 11.11 and 11.93 at 60, 150 and 300 minutes. The mixture started at 9.87 and read 10.31, 10.76 and 11.23 at 60, 155 and 300 minutes.

| sample | constants $k_{10}$ recomputed / min⁻¹ | printed |
|---|---|---|
| dibromo | 0.000114, 0.000113 | 0.000114, 0.000113 |
| isodibromo | 0.00081, 0.00081, 0.00077 | 0.00081, 0.00081, 0.00077 |
| mixture | 0.00068, 0.00056, 0.00047 | 0.00068, 0.00056, 0.00047 |

**Inference.** The two pure samples hold their constants, the isomer changing about seven times as fast as the first acid. The mixture's constant falls by almost a third, the direction that (29.15) requires.[^291-19]

**The size does not agree.** The following is this book's calculation; van 't Hoff prints no share. It makes three assumptions: the mixture consists of the two acids, each changing by its own first-order law without affecting the other; each has in the mixture the constant it had alone, 0.0001133 and 0.00081; and 9.87 is the titre of the mixture before any change. Then $u=s\,10^{-0.0001133t}+(1-s)\,10^{-0.00081t}$, where $s$ is the share of the slow acid. The three rows require $s=0.185$, 0.33 and 0.43. A single sample has one share, so the three assumptions cannot all hold with these readings. With $s$ taken from the first row, the law predicts $\bar k_{10}=0.00067$ at 155 minutes and 0.00065 at 300, a titre near 11.66 where 11.23 was read. The print gives neither the proportion of the mixture nor repeated runs. The arithmetic does not say which assumption fails. The falling constant shows that the mixture does not follow one first-order law; it does not confirm the two-component law with the pure constants.

From these trials van 't Hoff draws a rule: “Toute comparaison de vitesses doit être précédée de la réalisation d'une marche de transformation normale” (“Every comparison of speeds must be preceded by the attainment of a normal course of change”, this book's translation). A constant that drifts is not yet a property of a substance.[^291-20]

#### What the order does not tell

Equations (29.9) and (29.11) determine an exponent in a rate law. The number of molecules that meet in one elementary step is a different quantity, and the following modern example separates them. Let the net change be $2A\to P$, carried out in two steps. First $A$ turns by itself into a short-lived form $I$, with constant $k_1$; then $I$ meets a second molecule of $A$ and gives $P$, with constant $k_2$. With $c_A$ and $c_I$ the concentrations of $A$ and $I$, and $c_I(0)=0$,

$$\frac{dc_A}{dt}=-k_1c_A-k_2c_Ac_I,\qquad\frac{dc_I}{dt}=k_1c_A-k_2c_Ac_I. \tag{29.16}$$

Put $z=c_I-k_1/k_2$. The second equation reads $dz/dt=-k_2c_A\,z$, so $z(t)=z(0)\exp\left(-k_2\int_0^tc_A\,ds\right)$ and

$$c_I(t)=\frac{k_1}{k_2}\left(1-e^{-k_2\int_0^tc_A\,ds}\right). \tag{29.17}$$

Substituting into the first equation,

$$-\frac{dc_A}{dt}=k_1c_A\left(2-e^{-k_2\int_0^tc_A\,ds}\right). \tag{29.18}$$

No approximation has been made. Suppose that $k_2c_A(0)$ is much larger than $k_1$. Then $k_2\int c_A\,ds$ becomes large while little of $A$ has changed, the bracket comes close to 2 and stays there, and the change follows $-dc_A/dt=2k_1c_A$. It is of first order, the volume test (29.11) gives $n=1$ if both vessels satisfy the same condition, and yet each product molecule is made from two molecules of $A$. The larger $k_2c_A(0)/k_1$ is, the smaller is the fraction changed before the first-order course sets in. A first-order course therefore does not show that the net equation involves one molecule. Arsine's first-order law excludes a meeting of four molecules as the step that sets the rate; it does not by itself show which steps follow. A wall can do the same, as (29.13) showed.

### Consequence

The *Études* turned a chemical change into a set of numbers read at stated times, and set tests on them. A constant computed from (29.3) must not drift; a change of volume must give the exponent through (29.11); a mixture betrays itself by a falling constant. The same book records where the tests stopped short: a titre excess that was neglected, a layer on the walls that held back a conclusion, secondary reactions that moved an exponent off a whole number.

Each of these runs follows a change in one direction, to an end where the starting substance is used up. Many changes do not end there. Van 't Hoff's introduction had already replaced the sign of equality by a double arrow for such cases. What is left when two opposite changes proceed together?[^291-21]

## 29.2 Amsterdam, 1884. Two changes at once

### Situation

A rate measured in one direction assumes that nothing undoes the change while it is counted. Many changes do not allow that. The double arrow enters the *Études* with the case in which hydrochloric acid and sodium nitrate give nitric acid and sodium chloride while the reverse change also proceeds. There he replaces a sign:[^292-1]

> “Je remplace donc, pour ces cas, dans l'équation chimique, le signe = qui, en réalité, n'exprime pas seulement l'égalité, mais montre aussi le sens de la transformation, par le signe $\rightleftarrows$. Celui-ci exprime clairement qu'un acte chimique s'accomplit en même temps dans deux sens opposés.”

(“So for these cases I replace in the chemical equation the sign $=$, which in reality does not only express the equality but also shows the direction of the transformation, by the sign $\rightleftarrows$. This states clearly that a chemical act takes place at the same time in two opposite directions.”, this book's translation.) The fact of equilibrium, he continues, had at first been seen only in exceptional cases and had since proved general: “Il paraît, en un mot, être l'expression générale de la fin de toute transformation chimique” (“In a word, it appears to be the general expression of the end of every chemical transformation”, this book's translation).[^292-1]

The example with which he opens the physical side of the question is older than his book. Chalk or limestone, heated in a closed space, gives off carbon dioxide and leaves lime:

$$\mathrm{CaCO_3}\rightleftarrows\mathrm{CaO}+\mathrm{CO_2}.$$

He credits Debray with the finding that “l'acide carbonique atteignait pour une température donnée, une tension maximum fixe” (“the carbon dioxide reached, at a given temperature, a fixed maximum pressure”, this book's translation). He compares this with a liquid evaporating in a closed vessel, and says that the same behavior had since been found wherever solids and gases exist together in chemical equilibrium. Such equilibria he calls heterogeneous.[^292-2]

The first part of the book's treatment of equilibrium takes the other kind, in which everything is in one gas or one solution. Its opening page rests on two earlier authors. One is Pfaundler, with whom van 't Hoff considers “l'équilibre comme le résultat de deux transformations contraires qui s'accomplissent avec une vitesse égale” (“equilibrium as the result of two opposite transformations which proceed at an equal speed”, this book's translation). The other is Horstmann, to whom he assigns the possibility of applying the principles of thermodynamics to chemical equilibrium. He names two advantages of bringing equilibrium in: thermodynamics can be applied to it, and its experiments are much less difficult than the study of rates, so that knowledge of equilibrium is much more complete.[^292-3] These are statements about whose results he uses. They record no meeting and no exchange of letters.

### Work

#### His equations for the brown gas

The example is the gas he calls *hypoazotique*, a mixture of dinitrogen tetroxide and nitrogen dioxide:

$$\mathrm{N_2O_4}\rightleftarrows 2\,\mathrm{NO_2}.$$

He first states a programme: for a homogeneous system “une étude de la vitesse seule des transformations contraires pourrait [...] déterminer le rapport des deux systèmes dans l'état d'équilibre” (“a study of the speed alone of the opposite transformations could [...] determine the ratio of the two systems in the state of equilibrium”, this book's translation). Then he writes the condition. Let $k'$ and $k''$ be the rate constants of the decomposition and of the recombination, and let $C'$ and $C''$ be the concentrations of the two systems, “$\mathrm{N_2O_4}$” and “$2\,\mathrm{NO_2}$”. He sets the primes below the line; they are raised here. Then[^292-4]

$$k'C'=k''C''^{2}.\tag{29.61}$$

The reason he gives is that in the state of equilibrium the speeds of the opposite reactions are equal, and that these speeds are given by the known laws[^292-5]

$$-\frac{dC'}{dt}=k'C',\qquad -\frac{dC''}{dt}=k''C''^{2}.\tag{29.62}$$

Each law describes one change taken alone. He generalizes to opposite changes in which $n'$ and $n''$ molecules take part,

$$k'C'^{\,n'}=k''C''^{\,n''},\qquad
\frac{C''^{\,n''}}{C'^{\,n'}}=\frac{k'}{k''}=K,\tag{29.63}$$

and calls $K$ the *constant of equilibrium*. A footnote says that “first” and “second” system are labels only: “n'indiquent pas qu'un des deux systèmes se distingue en quelque sorte dans l'équilibre” (“do not indicate that one of the two systems is in any way distinguished in the equilibrium”, this book's translation). Exchanging the labels turns $K$ into $1/K$.[^292-6]

He says that a similar relation had been obtained by Guldberg and Waage, by Pfaundler and by Horstmann, and he repeats it in order to add a restriction. By the results of his earlier pages, the law $-dC/dt=kC^n$ holds only at weak concentrations, which he calls “gaseous”. The conclusion drawn from it holds in those circumstances and no others: “C'est alors aussi que l'expérience justifie son application” (“It is also then that experiment justifies its application”, this book's translation). He adds that the reasoning runs both ways. A measured equilibrium gives the ratio $k'/k''$, and if $k'$ is known from a study of one change alone, the equilibrium gives $k''$.[^292-7]

#### What his concentrations count

The equations can be read correctly only with the unit. It is the molecular weight of each *system* in kilograms per cubic meter, 92 kg per $\mathrm m^3$ for both $\mathrm{N_2O_4}$ and $2\,\mathrm{NO_2}$. Since 92 kg of dinitrogen tetroxide is one kilomole, his $C'$ is the molar concentration of $\mathrm{N_2O_4}$ in kmol/$\mathrm m^3$, which is mol/L. But 92 kg of nitrogen dioxide is *two* kilomoles of $\mathrm{NO_2}$. His $C''$ counts pairs.[^292-8]

Write $c_1$ and $c_2$ for the molar concentrations of $\mathrm{N_2O_4}$ and $\mathrm{NO_2}$. Then

$$c_1=C',\qquad c_2=2C''.\tag{29.64}$$

One gap in (29.62) can now be closed. The two left sides refer to different substances, and equality of *speeds* needs a common count. In his units the count is already common: one unit of $C'$ lost by decomposition makes one unit of $C''$, and one unit of $C''$ lost by recombination makes one unit of $C'$. So (29.61) compares like with like. With molar concentrations of $\mathrm{NO_2}$ it takes a factor 2, as the next pages show.

#### The modern count: one reaction, one extent

Take a rigid vessel of volume $V$ at fixed temperature $T$. Label the substances by $j$. Let $\nu_j$ be the stoichiometric number of substance $j$ in a chosen forward direction, positive for a product and negative for a reactant. Here forward means decomposition, so $\nu_1=-1$ and $\nu_2=+2$. The *extent of reaction* $\xi$, in mol, is defined by

$$n_j(\xi)=n_{j0}+\nu_j\xi,\tag{29.65}$$

where $n_{j0}$ is the initial amount. One rate then serves all the substances: $dn_j/dt=\nu_j\,d\xi/dt$.

**Assumption 1 (paired mass action).** The forward and backward processes proceed independently of each other, at rates per unit volume

$$r_+=k_+c_1,\qquad r_-=k_-c_2^{2},\qquad
\frac1V\frac{d\xi}{dt}=r_+-r_-,\tag{29.66}$$

with constants that depend on temperature only. The units are $\mathrm{s^{-1}}$ for $k_+$ and $\mathrm{m^3\,mol^{-1}\,s^{-1}}$ for $k_-$. Then

$$\frac{dc_1}{dt}=-r_++r_-,\qquad \frac{dc_2}{dt}=2r_+-2r_-.\tag{29.67}$$

A chemist who follows $\mathrm{NO_2}$ alone and writes its loss by recombination as $k_2c_2^2$ has $k_2=2k_-$. The factor 2 is a matter of what is counted.

**Stationary composition.** With one reaction, $d\xi/dt=0$ is the same statement as $r_+=r_-$. No further assumption enters at this step. Therefore

$$\frac{c_2^{2}}{c_1}=\frac{k_+}{k_-}.\tag{29.68}$$

Compare with his $K=C''^2/C'$. By (29.64), $c_2^2/c_1=4C''^2/C'=4K$. The rate constants match this: the recombination rate is $r_-=k_-c_2^2=4k_-C''^2$, so $k''=4k_-$, while $k'=k_+$. Hence $k'/k''=k_+/(4k_-)$, which is $K$ again. His ratio and the molar ratio differ by the constant 4. A constant factor drops out of $d\ln K/dT$, so the law of temperature in §29.3 is the same for both. It does not drop out of the value of $K$, or of an individual rate constant.

**The quotient of an arbitrary state.** Fix a standard concentration $c^\circ$. It is a chosen unit, here 1 mol/L, which is 1000 mol/$\mathrm m^3$. For any composition define

$$Q_c=\prod_j\left(\frac{c_j}{c^\circ}\right)^{\nu_j}
=\frac{c_2^{2}}{c_1c^\circ}.\tag{29.69}$$

$Q_c$ describes the vessel as it is at this instant. It changes while the reaction runs. The *equilibrium constant* $K_c$ is the value that $Q_c$ has at equilibrium, at the given temperature. A *rate constant* is neither: it multiplies concentrations to give a speed. In this model (29.68) joins the three by

$$K_c=\frac{k_+}{k_-c^\circ},\qquad
\frac{r_+}{r_-}=\frac{k_+c_1}{k_-c_2^2}=\frac{K_c}{Q_c}.\tag{29.70}$$

So $Q_c<K_c$ gives a net decomposition and $Q_c>K_c$ a net recombination.

#### How the balance is reached

Equation (29.68) names a stationary composition. It does not yet show that a vessel goes there. Start with pure $\mathrm{N_2O_4}$ at concentration $c_0$ and write $y=\xi/V$, the concentration converted. Then $c_1=c_0-y$, $c_2=2y$, and (29.66) reads

$$\frac{dy}{dt}=k_+(c_0-y)-4k_-y^{2}.\tag{29.71}$$

The right side is a quadratic in $y$ with the two roots

$$y_{\rm e}=\frac{-k_++\lambda}{8k_-},\qquad
y_{\rm m}=\frac{-k_+-\lambda}{8k_-},\qquad
\lambda=\sqrt{k_+^{2}+16k_+k_-c_0}.\tag{29.72}$$

Here $\lambda>k_+$, so $y_{\rm e}>0>y_{\rm m}$. Only $y_{\rm e}$ is a possible state, and $y_{\rm e}<c_0$ because the right side of (29.71) is negative at $y=c_0$. Factor the quadratic and split the fraction:

$$\begin{aligned}
\frac{dy}{dt}&=-4k_-(y-y_{\rm e})(y-y_{\rm m}),\\
\frac{1}{(y-y_{\rm e})(y-y_{\rm m})}&=
\frac{1}{y_{\rm e}-y_{\rm m}}\left(\frac{1}{y-y_{\rm e}}-\frac{1}{y-y_{\rm m}}\right).
\end{aligned}\tag{29.73}$$

Note that $4k_-(y_{\rm e}-y_{\rm m})=\lambda$. Separate the variables in the first line, use the second, and integrate from $y=0$ at $t=0$, writing $w$ for the variable of integration:

$$\int_0^{y}\left(\frac{1}{w-y_{\rm e}}-\frac{1}{w-y_{\rm m}}\right)dw
=\ln\left|\frac{y-y_{\rm e}}{y-y_{\rm m}}\right|-\ln\left|\frac{y_{\rm e}}{y_{\rm m}}\right|
=-\lambda t.$$

Between $0$ and $y_{\rm e}$ the ratio $(y-y_{\rm e})/(y-y_{\rm m})$ keeps its negative sign, so the bars can be dropped. Taking exponentials and solving for $y$,

$$\frac{y-y_{\rm e}}{y-y_{\rm m}}=\frac{y_{\rm e}}{y_{\rm m}}\,e^{-\lambda t}\equiv s(t),\qquad
y(t)=\frac{y_{\rm e}-y_{\rm m}\,s(t)}{1-s(t)}.\tag{29.74}$$

As $t\to\infty$, $s\to0$ and $y\to y_{\rm e}$. Since $s$ is negative and rises to zero, $y$ rises to $y_{\rm e}$ without passing it. A numerical illustration, with constants chosen for arithmetic and not measured: $k_+=1\ \mathrm{s^{-1}}$, $k_-=1\ \mathrm{L\,mol^{-1}s^{-1}}$ and $c_0=1$ mol/L give $y_{\rm e}=0.3904$ mol/L and $\lambda=4.123\ \mathrm{s^{-1}}$. After 0.5 s, $y=0.3162$ mol/L, and after 1 s, $y=0.3803$ mol/L.

#### When equal sums do not mean equal pairs

Now let there be several reactions among the same substances. A stationary composition only requires that the *sum* of all gains of each substance equal the sum of its losses.

**Assumption 2 (detailed balance).** At equilibrium each elementary process is balanced by its own reverse: $r_{+,a}=r_{-,a}$ for each reaction $a$ separately. The index $a$ labels a reaction; it is not an activity.

This does not follow from stationarity. Take three isomers with steps $\mathrm A\rightleftarrows\mathrm B\rightleftarrows\mathrm C\rightleftarrows\mathrm A$, all first order, with each forward constant $2\ \mathrm{s^{-1}}$ and each backward constant $1\ \mathrm{s^{-1}}$. The equations are

$$\begin{aligned}
\dot c_A&=-3c_A+c_B+2c_C,\\
\dot c_B&=2c_A-3c_B+c_C,\\
\dot c_C&=c_A+2c_B-3c_C.
\end{aligned}\tag{29.75}$$

Equal concentrations make each right side zero. With a total of 1 mol/L each is 1/3 mol/L. Yet each step runs forward at 2/3 and backward at 1/3 mol $\mathrm{L^{-1}s^{-1}}$: matter circulates at a net 1/3 mol $\mathrm{L^{-1}s^{-1}}$ around the ring. The composition is stationary and no pair is balanced.

Under Assumption 2 such constants are impossible. If each pair balances at positive concentrations, then $c_B/c_A=k_{AB}/k_{BA}$, $c_C/c_B=k_{BC}/k_{CB}$ and $c_A/c_C=k_{CA}/k_{AC}$. The product of the three left sides is 1. Hence

$$k_{AB}k_{BC}k_{CA}=k_{BA}k_{CB}k_{AC}.\tag{29.76}$$

The ring above has 8 on one side and 1 on the other. It can be realized only if something outside drives it. Let the third step be $\mathrm C+\mathrm X\rightleftarrows\mathrm A+\mathrm Y$, with the amounts of X and Y held fixed by feeding X in and taking Y out, and let their fixed concentrations be absorbed into the two constants of that step. The stationary state then consumes X and produces Y without end. It is a steady state, and it is not an equilibrium: closing the taps changes it.

Thermodynamics shows why a closed ring cannot circulate, provided each step $a$ has constants that agree with its own equilibrium: $r_{+,a}/r_{-,a}=K_a/Q_a$, as in (29.70). The next pages prove that the energy $F$ of the vessel depends on the amounts only, with $dF/dn_j=\mu_j$, and that $\sum_j\nu_{ja}\mu_j=RT\ln(Q_a/K_a)$ for step $a$, where $\nu_{ja}$ is the stoichiometric number of substance $j$ in that step. Step $a$ changes $n_j$ at the rate $V\nu_{ja}(r_{+,a}-r_{-,a})$. Hence

$$\begin{aligned}
\frac{dF}{dt}&=V\sum_a(r_{+,a}-r_{-,a})\sum_j\nu_{ja}\mu_j\\
&=-VRT\sum_a(r_{+,a}-r_{-,a})\ln\frac{r_{+,a}}{r_{-,a}}.
\end{aligned}\tag{29.77}$$

At a stationary composition $F$ cannot change. Each term $(\alpha-\beta)\ln(\alpha/\beta)$ with positive $\alpha,\beta$ is zero or positive, and zero only for $\alpha=\beta$. A vanishing sum therefore forces every pair to balance. The premise, that each step's constants have the ratio its own equilibrium demands, carries the physical content of Assumption 2. Chapter 28, §28.2, met the same requirement in a gas, where Maxwell asked that as many pairs of molecules pass into new velocities as pass back.

#### The constant from the chemical potentials

The argument from rates needed the rate laws. A second argument needs none. It gives the form of the equilibrium condition from the properties of the substances, for a mixture of ideal gases.

**The gas model.** For $n_j$ moles of one ideal gas $j$, $p=n_jRT/V$ and the internal energy depends on temperature only, $U=n_j\,u_j(T)$ (Chapter 13, §13.6; Chapter 27, §27.7). From $dF=-S\,dT-p\,dV$ (equation (27.242)) the mixed derivatives give $(\partial S/\partial V)_T=(\partial p/\partial T)_V=n_jR/V$. Integrate over $V$ and require that twice the gas in twice the volume have twice the entropy:

$$S=n_j\left[s_j^\circ(T)-R\ln\frac{n_j}{Vc^\circ}\right],\tag{29.78}$$

where $s_j^\circ(T)$ is the molar entropy at the concentration $c^\circ$. **Assumption 3 (ideal mixture):** energies and entropies of the gases in one vessel add, each gas occupying the whole volume (Chapter 27, §27.7). Then

$$F(T,V,\{n_j\})=\sum_jn_j\left[u_j(T)-Ts_j^\circ(T)+RT\ln\frac{n_j}{Vc^\circ}\right].\tag{29.79}$$

The chemical potential in moles is the derivative with respect to one amount at fixed $T$, $V$ and the other amounts (equation (27.244), converted from Gibbs's kilograms by the molar mass). The logarithm contributes twice, once through its own argument, where $n_j\cdot RT/n_j=RT$:

$$\mu_j=\mu_j^\circ(T)+RT\ln\frac{c_j}{c^\circ},\qquad
\mu_j^\circ(T)=u_j(T)-Ts_j^\circ(T)+RT.\tag{29.80}$$

The *standard state* of $\mu_j^\circ$ is the pure gas $j$ at temperature $T$ and concentration $c^\circ$.

**The condition.** Let the rigid vessel stand in a bath at $T$, with no other work possible. The heat taken from the bath is $\Delta U$, and the second law requires $\Delta S-\Delta U/T\ge0$, that is $\Delta F\le0$, the fixed-volume counterpart of (27.254). Equilibrium is therefore the minimum of $F$ over the states the reaction can reach. Those states are (29.65), and

$$\frac{dF}{d\xi}=\sum_j\nu_j\mu_j=\sum_j\nu_j\mu_j^\circ+RT\ln Q_c.\tag{29.81}$$

At an interior minimum the derivative vanishes. So

$$Q_c=K_c(T),\qquad
\ln K_c(T)=-\frac{1}{RT}\sum_j\nu_j\mu_j^\circ(T).\tag{29.82}$$

The right side of the second equation holds no concentration. This proves that an ideal gas reaction has an equilibrium constant, whatever its rate laws. Comparison with (29.70) shows what the two arguments demand of each other: if paired mass action holds, the rate constants must satisfy $k_+/k_-=K_c(T)\,c^\circ$. Thermodynamics fixes that ratio and neither constant.

#### Is there a minimum, and only one?

Differentiate (29.81) once more. Each $\ln c_j$ changes with $\xi$ at the rate $\nu_j/n_j$, so

$$\frac{d^2F}{d\xi^2}=RT\sum_j\frac{\nu_j^{2}}{n_j}>0.\tag{29.83}$$

The function is strictly convex on the interval of extents where every amount is positive. The interval is bounded when the reaction has both a reactant and a product. At its lower end a product runs out; its term $\nu_j\ln c_j$ goes to $-\infty$, and so does $dF/d\xi$. At the upper end a reactant runs out; with $\nu_j<0$ the derivative goes to $+\infty$. A continuous derivative that rises strictly from $-\infty$ to $+\infty$ vanishes exactly once. $F$ itself stays finite at the ends, since $n\ln n\to0$. Hence, at fixed $T$ and $V$, if the initial amounts allow some extent at which every reacting substance is present, one reaction with both a reactant and a product among ideal gases has exactly one equilibrium composition. It is stable, and no reacting amount in it is zero. If no extent does so, as for $\mathrm A\rightleftarrows\mathrm B+\mathrm C$ with only B present, the reaction cannot run.

The speeds agree with this. From (29.81) and (29.82), $dF/d\xi=RT\ln(Q_c/K_c)$, and with (29.70) and (29.66)

$$\frac{dF}{dt}=\frac{dF}{d\xi}\frac{d\xi}{dt}
=-VRT\,(r_+-r_-)\ln\frac{r_+}{r_-}\le0.\tag{29.84}$$

The solution (29.74) therefore runs down the convex function and stops at its one minimum.

#### Concentrations or pressures

A gas analyst may prefer partial pressures $p_j=c_jRT$ and a standard pressure $p^\circ$. Put $c_j=p_j/RT$ into $Q_c$ and write $\Delta\nu=\sum_j\nu_j$, which is $+1$ here:

$$K_p=\prod_j\left(\frac{p_j}{p^\circ}\right)^{\nu_j}
=K_c\left(\frac{c^\circ RT}{p^\circ}\right)^{\Delta\nu}.\tag{29.85}$$

$K_p$ and $K_c$ describe the same composition and differ in value. They refer to different standard states, and their temperature derivatives differ, as §29.3 shows.

The size of the difference can be seen on two states that §29.3 uses. At atmospheric pressure the densities that van 't Hoff takes from Deville and Troost give the fraction of $\mathrm{N_2O_4}$ decomposed as 0.1996 at 26.7 °C and 0.9267 at 111.3 °C. With $p^\circ=10^5$ Pa, $c^\circ=1$ mol/L, his $T=273+\theta_C$, and $\theta_C$ the Celsius temperature:[^292-9]

| $\theta_C$ | his $K=C''^2/C'$ | $K_c=4K$ | $K_p$ | $c^\circ RT/p^\circ$ |
|---|---:|---:|---:|---:|
| 26.7 °C | 0.001688 | 0.006750 | 0.1682 | 24.92 |
| 111.3 °C | 0.1927 | 0.7709 | 24.63 | 31.95 |

The table is computed from the unrounded fractions $3.179/D-1$, where $D$ is the measured vapor density relative to air (equation (29.146) of §29.3).

Three numbers for one state of one gas are all correct. A value of an equilibrium constant without its reaction equation, unit and standard state cannot be used.

#### Debray's limestone again

The chemical potential also gives the law with which the episode began. The vessel holds two solids and a gas. Take each solid as a pure phase. The equilibrium condition (29.81) for $\mathrm{CaCO_3}\to\mathrm{CaO}+\mathrm{CO_2}$ is

$$\mu_{\rm CaO}(T,p)+\mu_{\rm CO_2}(T,p)=\mu_{\rm CaCO_3}(T,p).\tag{29.86}$$

A solid's potential changes with pressure by $\bar V\,dp$, where $\bar V$ is its molar volume. **Approximation:** neglect that change from $p^\circ$ to $p$. The error in $\ln p$ is of order $\bar V(p-p^\circ)/RT$. For values chosen for the estimate, $\bar V=4\times10^{-5}\ \mathrm{m^3/mol}$, $p-p^\circ=3\times10^{5}$ Pa and $T=1000$ K, it is $1.4\times10^{-3}$. With the gas form (29.80) written for pressures,

$$\ln\frac{p}{p^\circ}=-\frac{\mu^\circ_{\rm CaO}+\mu^\circ_{\rm CO_2}-\mu^\circ_{\rm CaCO_3}}{RT}.\tag{29.87}$$

The right side depends on $T$ only, which is Debray's finding as van 't Hoff reports it. The equation also shows that the amounts of chalk and lime have no influence on the pressure. Gibbs's count in Chapter 27, §27.6, gives the same: two independent components and three phases leave $2+2-3=1$ free variable, so the temperature fixes the pressure.

### Consequence

Van 't Hoff had joined the study of rates to the study of equilibrium by one ratio. The modern argument shows what each side supplies. Rate laws and balance give $K=k'/k''$, under assumptions about mechanism. Thermodynamics gives a constant of equilibrium without any mechanism, and then binds the ratio of the rate constants to it. In both arguments the number was fixed at one temperature. He then passes to thermodynamics and writes how that number changes when the temperature changes.[^292-10]

## 29.3 Amsterdam, 1884. The heat in the ratio

### Situation

<figure id="fig29-8" class="fig gallery">
<a href="img/etudes-1884-p115-equation.jpg"><img src="img/etudes-1884-p115-equation.jpg" alt="Page 115 of the Études, with the relation between the two rate constants and temperature." width="1017" height="1645"></a>
<figcaption><strong>Fig. 29.8.</strong> Page 115 of the <em>Études</em>, with the relation between the two rate constants and temperature. <a href="https://archive.org/details/etudesdedynamiqu00hoff/page/n130/mode/1up">Internet Archive, etudesdedynamiqu00hoff, page 115</a></figcaption>
</figure>

The *Études* uses the law of this section before it states it. In the part on the speed of changes, van 't Hoff asks how the rate constant depends on temperature. He takes the two opposite changes of the brown gas, with their constants $k'$ and $k''$, and writes: “Or, d'après les principes de thermodynamique, ces deux grandeurs $k'$ et $k''$ doivent satisfaire à la relation suivante” (“Now, by the principles of thermodynamics, these two quantities $k'$ and $k''$ must satisfy the following relation”, this book's translation):[^293-1]

$$\frac{d\ln k'}{dT}-\frac{d\ln k''}{dT}=\frac{q}{2T^{2}}.\tag{29.121}$$

Here $\ln$ is the natural logarithm, which he prints as $\log_n$, and $T$ is the absolute temperature. He says the relation holds in every chemical equilibrium and not in the chosen example alone. Twelve pages later, after introducing the constant $K=k'/k''$ of §29.2, he turns to “l'application de la thermodynamique” (“the application of thermodynamics”, this book's translation) to equilibrium: “J'ai réussi à lui donner la forme simple que voici” (“I have succeeded in giving it the simple form that follows”, this book's translation):[^293-2]

$$\frac{d\ln K}{dT}=\frac{q}{2T^{2}}.\tag{29.122}$$

The next page declines to prove it: “Le cadre dans lequel j'ai renfermé ce travail et qui le rapproche d'une esquisse ne permet pas d'entrer dans les détails de thermodynamique nécessaires à la démonstration de l'équation citée” (“The frame within which I have kept this work, and which brings it close to a sketch, does not permit entering into the details of thermodynamics necessary to the demonstration of the equation quoted”, this book's translation). He will keep to numerical applications and to what experiment can check. Two pages on he insists that the check is not of the equation, which “a été déduite d'une manière rigoureuse des principes de thermodynamique” (“has been deduced in a rigorous manner from the principles of thermodynamics”, this book's translation), but of the experimental data. A footnote limits the deduction to the perfect gas state, and carries it to dilute solutions on the ground that, so far as is known, the medium does not shift the equilibrium.[^293-3] The result and its range are stated, and the book leaves the proof out. Van 't Hoff printed a proof in 1886. This section follows that proof, then gives the modern one in two forms, and then does his arithmetic of 1884 again.

### Work

#### His quantities

The heat $q$ has a direction, a quantity and a condition. It is the heat *given out* when the second system turns into the first, here when $2\,\mathrm{NO_2}$ becomes $\mathrm{N_2O_4}$. It refers to one unit of the system, 92 kg. The change takes place at constant volume. His calories are kilogram-calories, and 92 kg is one kilomole of $\mathrm{N_2O_4}$, so his number is also the number of small calories per mole.[^293-4]

Association gives out heat, so decomposition takes it in, and $q>0$ is the heat of decomposition at constant volume. In modern notation it is the increase of internal energy $\Delta U$ of the forward change $\mathrm{N_2O_4}\to2\,\mathrm{NO_2}$.

The 2 in the denominator is the gas constant. The modern value, $R=8.31446$ J/(mol K), is 1.9872 small calories per mole and kelvin with 4.184 J to the calorie. His later Stockholm memoir uses the heat equivalent of 1/423.55 kilogram-calories per kilogram-force meter; in calories of that size the modern $R$ is 2.0018. His own product in that memoir, with his gas constant of 845.05 kilogram-force meters, is 1.995.[^293-4] The rounding to 2 differs from the modern value by about 0.6 percent in the first unit and 0.1 percent in the second. So (29.122) reads today

$$\frac{d\ln K_c}{dT}=\frac{\Delta U}{RT^{2}}.\tag{29.123}$$

His unit of concentration is one unit of each system, 92 kg, in one cubic meter, which is 1 mol/L of $\mathrm{N_2O_4}$ or 1 mol/L of pairs $2\,\mathrm{NO_2}$. So $C'=c_1$ and $c_2=2C''$, as in (29.64), and $K=C''^2/C'=c_2^2/(4c_1)$. With $c^\circ=1$ mol/L, his $K$ is one quarter of the molar $K_c$ of §29.2. A constant factor does not change the derivative.


<figure id="fig29-9" class="fig drawn">
<a href="fig/two-rates.svg"><img src="fig/two-rates.svg" alt="Two pairs of rate curves against temperature, one pair for each choice of a common factor h(T). The logarithm of their ratio is the same curve for both choices." width="600" height="650"></a>
<figcaption><strong>Fig. 29.9.</strong> Modern reconstruction with illustrative functions, not data. Two different common factors h(T) give different forward and backward rate constants and the same ratio K(T), here the N₂O₄ curve with q = 12,900 calories. </figcaption>
</figure>
#### When no heat passes

He first takes the case $q=0$. Then $K$ does not move with temperature, and he notes a reciprocity: “si le déplacement de l'équilibre n'influe pas sur la température, le changement de la température n'influera pas sur l'équilibre” (“if the displacement of the equilibrium has no influence on the temperature, the change of temperature will have no influence on the equilibrium”, this book's translation).[^293-5] His cases come from other investigators. In the formation of an ester from acetic acid and alcohol, the heat effect is slight, and Berthelot's limit is 65.2 percent converted at 10 °C and 66.5 percent at 220 °C. For nitric and hydrochloric acid sharing a base, Ostwald's ratio of the two systems is 0.963 at 0 °C and 0.99 at 100 °C. For two isomers that turn polarized light in opposite senses, an inactive mixture stays inactive on heating. For carbon monoxide with water he reports a heat effect that falls with rising temperature and vanishes toward 1700°, near which point the equilibrium should stop shifting; Horstmann places the stationary point at 2250°, and van 't Hoff suggests that the difficulty of measuring such temperatures may explain the gap. A zero of $q$ at one temperature makes the derivative vanish at that temperature only.[^293-5]

#### His proof, 1885

Van 't Hoff gave the proof in the memoir that he presented to the Royal Swedish Academy of Sciences on 14 October 1885, printed at Stockholm in 1886. Its introduction states the relation and adds: “La démonstration, théorique comme expérimentale, de la relation citée se trouve aussi dans les pages qui vont suivre” (“The demonstration, theoretical as well as experimental, of the relation quoted is also found in the pages that follow”, this book's translation). The theoretical part fills pages 19 and 20 and rests on a small cycle set up on pages 5 to 7.[^293-6] His units are the kilogram-force, the meter and the kilogram-calorie. The factor $J=1/423.55$, for which he prints $A$, turns work into heat. The gas constant for one molecular weight in kilograms is $R_{\rm h}=845.05$ kilogram-force meters per kelvin, his $R$; a unit of a system that holds $n'$ molecules has $n'$ times this. In this proof $Q$ is a heat, as on his page, and not the concentration quotient of §29.2.

**The small cycle.** Let a body in a cylinder, a gas for example, pass through four small steps. It expands by $dV$ at temperature $T$ and takes in the heat $Q=(\partial Q/\partial V)_T\,dV$. It expands further without heat until its temperature has fallen by $dT$. It is compressed at $T-dT$, taking in a heat $Q'<0$, and then without heat back to its first state. Let $W$ be the net external work. The first law gives $JW=Q+Q'$, and the second gives $Q/T+Q'/(T-dT)=0$. Remove $Q'$: $JW=Q\,dT/T$. The net work is also the area of the closed figure in the plane of pressure and volume, $(\partial P/\partial T)_V\,dT\,dV$. Equate the two and cancel $dT\,dV$:

$$J\left(\frac{\partial P}{\partial T}\right)_V=\frac1T\left(\frac{\partial Q}{\partial V}\right)_T.\tag{29.124}$$

§29.6 uses the same relation for a solution.

This is relation 5 of his memoir. With heat and work in one unit, and $dQ=T\,dS$ for a reversible step, it is the modern $(\partial S/\partial V)_T=(\partial P/\partial T)_V$.

**The heat of the change.** Page 19 takes $1-x$ units of the first system and $x$ units of the second, in equilibrium in the volume $V$ at temperature $T$, and applies (29.124) to this mixture. Here $(\partial Q/\partial V)_T$ is the heat taken in per unit increase of volume. The heat $q$ is what one unit of the first system takes in when it turns into the second with no external work; it is the heat given out by the reverse change. His key step reads: “Donc en diminuant $(\partial Q/\partial V)_T$ par le travail extérieur, exprimé en calories, qui a été effectué dans l'augmentation de volume citée, c'est-à-dire par $AP$ ($P$ étant la pression du mélange gazeux) on obtient la valeur $q$, ayant rapport à la quantité formée du second système pendant le changement de volume opéré” (“Thus, on diminishing $(\partial Q/\partial V)_T$ by the external work, expressed in calories, done in the stated increase of volume, that is by $AP$ ($P$ being the pressure of the gas mixture), one obtains the value $q$, referred to the quantity of the second system formed during the change of volume”, this book's translation).[^293-7] The quantity formed per unit increase of volume is $(\partial x/\partial V)_T$. So, with (29.124) in the second step,

$$q\left(\frac{\partial x}{\partial V}\right)_T=\left(\frac{\partial Q}{\partial V}\right)_T-JP
=J\left\{T\left(\frac{\partial P}{\partial T}\right)_V-P\right\}
=JT^{2}\left(\frac{\partial (P/T)}{\partial T}\right)_V.\tag{29.125}$$

The last step is the derivative of a quotient.

**The gas law.** Let $n'$ and $n''$ be the numbers of molecules in the two systems, here 1 and 2. He sets the primes below the line. The pressure obeys $PV=R_{\rm h}T\{n'(1-x)+n''x\}$, so $P/T=(R_{\rm h}/V)\{n'+x(n''-n')\}$. At fixed volume, then, $(\partial (P/T)/\partial T)_V=(R_{\rm h}/V)(n''-n')(\partial x/\partial T)_V$. Put this into (29.125):

$$q\left(\frac{\partial x}{\partial V}\right)_T=\frac{JR_{\rm h}T^{2}}{V}\,(n''-n')\left(\frac{\partial x}{\partial T}\right)_V.\tag{29.126}$$

**The law at constant temperature.** He removes $x$ with the law that he proved on pages 14 to 17, here for the two concentrations $x/V$ and $(1-x)/V$. He writes $l$ for the natural logarithm:

$$\left(\frac xV\right)^{n''}\!\Big/\left(\frac{1-x}{V}\right)^{n'}=K,\qquad
\ln K+(n''-n')\ln V=n''\ln x-n'\ln(1-x).\tag{29.127}$$

Write $\Lambda=n''/x+n'/(1-x)$, an abbreviation of this book. Differentiate first at fixed temperature, where $K$ is fixed, and then at fixed volume, where $K$ depends on $T$ alone:

$$\left(\frac{\partial x}{\partial V}\right)_T=\frac{n''-n'}{V\Lambda},\qquad
\left(\frac{\partial x}{\partial T}\right)_V=\frac1\Lambda\,\frac{d\ln K}{dT}.\tag{29.128}$$

Put both into (29.126) and cancel $(n''-n')/(V\Lambda)$:

$$\frac{d\ln K}{dT}=\frac{q}{JR_{\rm h}T^{2}}=\frac{q}{2T^{2}}.\tag{29.129}$$

The 2 stands for $JR_{\rm h}=845.05/423.55=1.995$. For limestone he lets $n'$ and $n''$ count the gas molecules only. For dissolved bodies he replaces them by $\Sigma a'i'$ and $\Sigma a''i''$, where $a$ counts the molecules of each body in the reaction and $i$ is its factor in the law of osmotic pressure (§29.8). Both cases get a remark and no separate calculation, on the ground that the two numbers drop out at the end.

**What the proof leaves open.** Set against the modern proof below, it has these gaps.

1. The work of the small cycle is taken as the area of a parallelogram. The terms of higher order are dropped without an estimate.
2. Page 19 supposes an equilibrium and reversible changes. It leaves implicit that $x$ then follows $V$ and $T$, so that pressure and heat depend on those two alone.
3. The difference $(\partial Q/\partial V)_T-JP$ is the change of internal energy with volume at fixed temperature. To equate it with $q(\partial x/\partial V)_T$ assumes that the energy depends on the volume only through $x$. This holds for ideal gases, and he does not state it. For solutions one also needs factors $i$ that do not change with temperature; otherwise (29.126) gains further terms.
4. The last step divides by $n''-n'$. When the two systems hold equal numbers of molecules, as in the ester case above, the composition does not move with the volume, and (29.126) reads $0=0$. The final formula contains neither number, but this derivation does not reach it in that case. The modern proof does.
5. One variable $x$ describes a mixture made up in the proportions of the reaction. An excess of one gas is not covered.

The law at constant temperature and the gas law are premises here. The conclusion is correct for ideal gases.

#### The modern proof at constant volume

**Assumptions.** Ideal gases and ideal mixture, a single reaction, and equilibrium states. The results of §29.2 then give $\mu_j=\mu_j^\circ(T)+RT\ln(c_j/c^\circ)$ and

$$\ln K_c(T)=-\frac{1}{RT}\sum_j\nu_j\mu_j^\circ(T).\tag{29.130}$$

Let $u_j$ and $s_j^\circ$ be the molar energy and entropy of the pure gas $j$ at temperature $T$ and the standard concentration $c^\circ$, and let $f_j=u_j-Ts_j^\circ$ be its molar Helmholtz energy in that state. By (29.80), $\mu_j^\circ=f_j+RT$. Write $\Delta F^\circ=\sum_j\nu_jf_j$, $\Delta U=\sum_j\nu_ju_j$ and $\Delta\nu=\sum_j\nu_j$. Then

$$\ln K_c=-\frac{\Delta F^\circ}{RT}-\Delta\nu.\tag{29.131}$$

The second term is a number without temperature: it is 1 here.

**The Gibbs–Helmholtz relation.** At fixed volume, $\partial F/\partial T=-S$ (equation (27.242)). Differentiate $F/T$:

$$\left(\frac{\partial (F/T)}{\partial T}\right)_V=\frac{1}{T}\left(\frac{\partial F}{\partial T}\right)_V-\frac{F}{T^{2}}
=-\frac{TS+F}{T^{2}}=-\frac{U}{T^{2}}.\tag{29.132}$$

This is Helmholtz's relation (27.423) rearranged. Each $f_j$ belongs to one mole in the fixed volume $1/c^\circ$, so (29.132) applies to each, and to their weighted sum: $d(\Delta F^\circ/T)/dT=-\Delta U/T^2$. Differentiating (29.131) gives (29.123). The energy of an ideal gas does not depend on its concentration, so $\Delta U$ needs no standard concentration attached to it. No assumption about heat capacities has been made.

#### The same law at constant pressure

A table of thermal data often gives heats at constant pressure. They belong with the other standard state. Put $c_j=p_j/RT$ into (29.80) and split the logarithm:

$$\mu_j=\left[\mu_j^\circ(T)+RT\ln\frac{p^\circ}{c^\circ RT}\right]+RT\ln\frac{p_j}{p^\circ}.$$

The bracket depends on $T$ only. It is the value of $\mu_j$ at $p_j=p^\circ$, and for a pure gas the chemical potential in moles is the molar Gibbs energy (equation (27.245)). Call it $g_j(T)$, with $s_j^p$ and $h_j=g_j+Ts_j^p$ the molar entropy and enthalpy of the pure gas at $p^\circ$. Then

$$\mu_j=g_j(T)+RT\ln\frac{p_j}{p^\circ}.\tag{29.133}$$

The condition $\sum_j\nu_j\mu_j=0$ then gives $\ln K_p=-\Delta G^\circ/RT$ with $\Delta G^\circ=\sum_j\nu_jg_j$. At fixed pressure $\partial G/\partial T=-S$ (equation (27.242)), and the steps of (29.132) give

$$\frac{d(G/T)}{dT}=-\frac{TS+G}{T^{2}}=-\frac{H}{T^{2}},\qquad
\frac{d\ln K_p}{dT}=\frac{\Delta H}{RT^{2}}.\tag{29.134}$$

For an ideal gas $h_j=u_j+p\bar V_j=u_j+RT$, where $\bar V_j$ is the molar volume, so $\Delta H=\Delta U+\Delta\nu RT$. The two laws agree. From (29.85), $\ln K_p=\ln K_c+\Delta\nu\ln(c^\circ RT/p^\circ)$. Differentiate and use (29.123):

$$\frac{d\ln K_p}{dT}=\frac{\Delta U}{RT^{2}}+\frac{\Delta\nu}{T}
=\frac{\Delta U+\Delta\nu RT}{RT^{2}}=\frac{\Delta H}{RT^{2}}.\tag{29.135}$$

So $K_c$, a concentration standard, goes with $\Delta U$; and $K_p$, a pressure standard, goes with $\Delta H$. The choice of quotient decides, not the way the experiment was run: densities measured at constant pressure can be turned into $K_c$. A mismatch of $\Delta H$ with $K_c$ makes an error of the fraction $\Delta\nu RT/\Delta U$, which for this gas near 300 K is about 4.7 percent.

#### A reversible cycle with selective pistons

His proof used work and heat on a cycle of small steps. A second cycle does the same for a finite difference of temperature and any heat capacities. It never divides by $n''-n'$, so it also serves when the two numbers of molecules are equal, and its box may hold any equilibrium composition. The following reconstruction is this book's. The pages of the *Études* describe no such apparatus. The memoir uses walls of this kind for the law at constant temperature (pp. 15–16), and not in its proof of the temperature law.

**The apparatus.** Here $\tau$ is a running absolute temperature. A box held at temperature $\tau$ contains $\mathrm{N_2O_4}$ and $\mathrm{NO_2}$ at equilibrium, with concentrations $c_{1{\rm e}}$ and $c_{2{\rm e}}$. Two cylinders with pistons are joined to it, each through a wall that passes one of the gases and stops the other. Such perfect walls are an idealization; they are what makes the transfer reversible. A second idealization is needed: the reaction runs only in the box. In the cylinders it is taken to be stopped, as for lack of a catalyst, so that each holds one pure gas at every temperature. There is one box for each temperature, holding the equilibrium mixture of that temperature. Each ends every use in the state in which it began. Outside the pistons is empty space, and each piston is linked to a store of work. State I is 1 mol of $\mathrm{N_2O_4}$ alone in its cylinder at concentration $c^\circ$. State II is 2 mol of $\mathrm{NO_2}$ alone in its cylinder at $c^\circ$. We pass from I to II at constant temperature $\tau$ in three strokes, and count work obtained as positive.

**Stroke 1.** With its wall closed, the $\mathrm{N_2O_4}$ is brought slowly from volume $1/c^\circ$ to volume $1/c_{1{\rm e}}$ (per mole):

$$W_1=\int_{1/c^\circ}^{1/c_{1{\rm e}}}\frac{R\tau}{V}\,dV=R\tau\ln\frac{c^\circ}{c_{1{\rm e}}}.\tag{29.136}$$

**Stroke 2.** Open both walls. Push the $\mathrm{N_2O_4}$ into the box at its equilibrium pressure $c_{1{\rm e}}R\tau$, and at the matching rate draw 2 mol of $\mathrm{NO_2}$ out at the pressure $c_{2{\rm e}}R\tau$. The box converts the one into the other and keeps its composition and volume. Pushing in costs pressure times volume, $R\tau$. Drawing out yields $2R\tau$. So

$$W_2=-R\tau+2R\tau=R\tau.\tag{29.137}$$

**Stroke 3.** Close the walls and bring the 2 mol of $\mathrm{NO_2}$ from $c_{2{\rm e}}$ to $c^\circ$:

$$W_3=2R\tau\ln\frac{c_{2{\rm e}}}{c^\circ}.\tag{29.138}$$

Add the three, and use $K_c=c_{2{\rm e}}^2/(c_{1{\rm e}}c^\circ)$:

$$W(\tau)=R\tau\left[1+\ln K_c(\tau)\right].\tag{29.139}$$

This is $-(F_{\rm II}-F_{\rm I})$ as (29.131) requires. Every stroke can be run backward with the signs of work and heat reversed. The box ends as it began, so by the first law the heat taken in during the three strokes, written $Q_{\rm in}$ (a heat, not the quotient $Q_c$), is

$$Q_{\rm in}(\tau)=\Delta U(\tau)+W(\tau),\qquad\Delta U=U_{\rm II}-U_{\rm I}.\tag{29.140}$$

**The cycle.** (a) Go from I to II at temperature $T_{\rm h}>T$. (b) With pistons held, cool the gas of state II to $T$; no work is done. (c) Go from II back to I at $T$. (d) With pistons held, warm the gas of state I to $T_{\rm h}$. The cooling and warming are made reversible by a series of baths, each barely hotter or colder than the gas. Let $C_{\rm I}$ and $C_{\rm II}$ be the heat capacities of the two states at fixed volume. Since $C=dU/d\tau$ for each,

$$C_{\rm II}-C_{\rm I}=\frac{d\,\Delta U}{d\tau}.\tag{29.141}$$

For a reversible cycle the sum of heat received divided by the temperature of reception is zero (Chapter 18):

$$\frac{Q_{\rm in}(T_{\rm h})}{T_{\rm h}}-\int_T^{T_{\rm h}}\frac{C_{\rm II}}{\tau}\,d\tau
-\frac{Q_{\rm in}(T)}{T}+\int_T^{T_{\rm h}}\frac{C_{\rm I}}{\tau}\,d\tau=0.\tag{29.142}$$

Write $[X]$ for $X(T_{\rm h})-X(T)$. By (29.141) the two integrals together are $\int(d\Delta U/d\tau)\,d\tau/\tau$, and integration by parts turns this into

$$\left[\frac{Q_{\rm in}}{\tau}\right]=\left[\frac{\Delta U}{\tau}\right]+\int_T^{T_{\rm h}}\frac{\Delta U}{\tau^{2}}\,d\tau.\tag{29.143}$$

By (29.140), $Q_{\rm in}/\tau=\Delta U/\tau+W/\tau$. The energy terms cancel:

$$\left[\frac{W}{\tau}\right]=\int_T^{T_{\rm h}}\frac{\Delta U(\tau)}{\tau^{2}}\,d\tau.\tag{29.144}$$

This holds for any finite difference of temperature and any heat capacities. Divide by $T_{\rm h}-T$ and let it go to zero: $d(W/T)/dT=\Delta U/T^2$. Since $W/T=R(1+\ln K_c)$, equation (29.123) follows.

**The short version and its gap.** One often treats such a cycle as a Carnot cycle: with $T_{\rm h}=T+dT$, the net work $W(T+dT)-W(T)$ equals $Q_{\rm in}\,dT/T$. That leaves out the legs (b) and (d), which exchange heat at temperatures between the two. Their effect is of second order. Heat $dQ$ exchanged at $\tau$ could be moved to or from $T$ by a reversible engine, and the work involved is the fraction $(\tau-T)/\tau$ of $dQ$, at most $dT/T$. For the two legs together, with net heat capacity $C_{\rm II}-C_{\rm I}$,

$$\left|\int_T^{T+dT}(C_{\rm II}-C_{\rm I})\,\frac{\tau-T}{\tau}\,d\tau\right|
\le\max|C_{\rm II}-C_{\rm I}|\,\frac{(dT)^{2}}{2T}.\tag{29.145}$$

Divided by $dT$ this vanishes with $dT$. So $dW/dT=Q_{\rm in}/T=(\Delta U+W)/T$, which is again $d(W/T)/dT=\Delta U/T^2$.

#### From a density to a fraction

<figure id="fig29-10" class="fig gallery">
<a href="img/deville-truchelut-1885.jpg"><img src="img/deville-truchelut-1885.jpg" alt="Henri Sainte-Claire Deville, engraving of 1885 after a portrait by Jean-Nicolas Truchelut. Van ’t Hoff uses the densities of Deville and Troost." width="1372" height="1979"></a>
<figcaption><strong>Fig. 29.10.</strong> Henri Sainte-Claire Deville, engraving of 1885 after a portrait by Jean-Nicolas Truchelut. Van ’t Hoff uses the densities of Deville and Troost. <a href="https://commons.wikimedia.org/wiki/File:Henri_%C3%89tienne_Sainte-Claire_Deville,_MTA_eml%C3%A9kbesz%C3%A9dek,_1885.jpg">Commons, File:Henri Étienne Sainte-Claire Deville, MTA emlékbeszédek, 1885.jpg</a></figcaption>
</figure>

Van 't Hoff's test needs two values of $K$. He takes the vapor densities of Deville and Troost, measured relative to air at atmospheric pressure.[^293-8] From here on, as for this reaction in his proof, $x$ is the fraction of the $\mathrm{N_2O_4}$ that is decomposed, and $D$ is the relative density. His formula is

$$x=\frac{3.179}{D}-1,\tag{29.146}$$

where 3.179 is the density that undecomposed $\mathrm{N_2O_4}$ would have. **Proof.** At equal temperature and pressure an ideal gas has a mass density proportional to its mean molar mass, $pM/RT$. So $D$ is that mean divided by the molar mass of air. Start with 1 mol of $\mathrm{N_2O_4}$ and let the fraction $x$ decompose. There remain $1-x$ mol of $\mathrm{N_2O_4}$ and $2x$ mol of $\mathrm{NO_2}$, $1+x$ mol in all, with the same total mass. The mean molar mass, and with it $D$, falls by the factor $1+x$. So $D=3.179/(1+x)$.

**The constant.** Start with $n_{10}$ units of 92 kg. The volume is $V=(1+x)n_{10}RT/p$, with $R$ in matching units. His concentrations are $C'=n_{10}(1-x)/V$ and, counting pairs, $C''=n_{10}x/V$. Then

$$K=\frac{C''^{2}}{C'}=\frac{n_{10}x^{2}}{(1-x)V}=\frac{p}{R}\cdot\frac{x^{2}}{T(1-x^{2})}.\tag{29.147}$$

Both measurements are at the same pressure, so $p/R$ drops out of the ratio of two constants. Integrating (29.122) with $q$ taken as constant gives

$$\ln\frac{K_2}{K_1}=\frac q2\left(\frac1{T_1}-\frac1{T_2}\right),\qquad
\frac{K_2}{K_1}=\frac{x_2^{2}}{T_2(1-x_2^{2})}:\frac{x_1^{2}}{T_1(1-x_1^{2})}.\tag{29.148}$$

Both relations stand on p. 132, with this table:[^293-9]

| $T$ | $D$ | $x$ | $q$ |
|---|---:|---:|---:|
| 273 + 26.7 | 2.65 | 0.1996 | 12900 |
| 273 + 111.3 | 1.65 | 0.9267 | |

The arithmetic repeats. The two values of $x^2/[T(1-x^2)]$ are $1.385\times10^{-4}$ and $1.581\times10^{-2}\ \mathrm{K^{-1}}$. Their ratio, computed like them from the unrounded fractions, is 114.2, with natural logarithm 4.738. The difference $1/299.7-1/384.3$ is $7.345\times10^{-4}\ \mathrm{K^{-1}}$. Twice the quotient is $q=12{,}901$. With the modern $R$ in place of 2 the same data give $\Delta U=53.6$ kJ/mol, or 12,818 calories of 4.184 J. In the calories of the heat equivalent 423.55 they give 12,912. Taking 273.15 for 273, with 2 retained, gives 12,912 as well.

#### The status of the number

As a measured finding the result has four parts.

- **Measurement equation:** (29.146) from density to fraction, then (29.147) and (29.148) from two fractions to $q$.
- **Data:** $D=2.65$ at 26.7 °C and $D=1.65$ at 111.3 °C, at atmospheric pressure, from Deville and Troost as van 't Hoff prints them.
- **Inference:** $q=12{,}900$ calories per 92 kg, which assumes ideal gases and one $q$ between the two temperatures.
- **Uncertainty:** the source gives none.

This book can say how far the rounding of the printed inputs alone moves $q$. A half unit in the last digit of $D$, $\pm0.005$, moves it between 12,836 and 12,965 for the lower temperature, and between 12,667 and 13,153 for the higher. Both together give 12,602 to 13,218. A half unit in the temperatures, $\pm0.05$ °C, gives 12,884 to 12,917. All four at once give 12,586 to 13,235. The high-temperature density dominates: there $x$ is near 1, $1-x^2$ is only 0.14, and the change of $D$ moves $x$ between 0.921 and 0.933. These intervals say nothing about errors of the densities themselves.

#### What two temperatures can tell

If $q$ varies with temperature, what has been found? Integrate the law with variable $\Delta U$ and substitute $w=1/T$, so that $dw=-dT/T^2$:

$$R\ln\frac{K_2}{K_1}=\int_{T_1}^{T_2}\frac{\Delta U}{T^{2}}\,dT=\int_{1/T_2}^{1/T_1}\Delta U\,dw.\tag{29.149}$$

Divided by $1/T_1-1/T_2$, the right side is the mean of $\Delta U$ with equal weight for equal intervals of $1/T$. Two points give that mean and nothing about the variation. For a heat that is linear in temperature, $\Delta U=a_0+a_1T$, the integral $\int(a_0+a_1T)\,dT/T^2$ equals $a_0(1/T_1-1/T_2)+a_1\ln(T_2/T_1)$. Hence

$$\overline{\Delta U}=a_0+a_1\bar T,\qquad
\bar T=\frac{\ln(T_2/T_1)}{1/T_1-1/T_2}.\tag{29.150}$$

For these two temperatures $\bar T=338.5$ K. The slope gives the heat at that temperature, if the dependence is linear.

The same two states give the mean heat in the other standard. With the $K_p$ values of the table in §29.2, taken before they are rounded to 0.1682 and 24.63, the two-point slope is $\overline{\Delta H}=56.45$ kJ/mol, against $\overline{\Delta U}=53.63$ kJ/mol from $K_c$. The difference, taken before rounding, is 2.81 kJ/mol; it is $R\bar T$. This must be so: here $\ln K_p$ and $\ln K_c$ differ by $\ln T$ and a constant, and $R\ln(T_2/T_1)$ divided by $1/T_1-1/T_2$ is $R\bar T$. It is a check on (29.135) as algebra. It is not a second measurement.

#### The calorimeter's figure, line by line

A second route does not use the law at all. Berthelot and Ogier had measured the heat taken up by the gas at atmospheric pressure between 27 and 150 °C: 12,620 calories for 92 kg. Van 't Hoff divides this into three parts, $a+b+c$. The letters are his; $c$ here is a heat, not a concentration.[^293-10]

The part $a$ raises the temperature. He evaluates it with 16.86, the heat capacity of 92 kg of the gas at high temperatures, “où la décomposition ne joue plus de rôle appréciable” (“where decomposition no longer plays an appreciable part”, this book's translation):

$$a=16.86\,(\theta_{C,2}-\theta_{C,1})=16.86\times123=2073.8.\tag{29.151}$$

Here $\theta_C$ is the Celsius temperature, which he writes $t$.

The part $b$ is the outward work that goes with the added molecules, $b=2T(x_2-x_1)$. The part $c=q(x_2-x_1)$ is the heat of decomposition at constant volume. His table gives $x_1=0.2015$ at 27 °C and $x_2=1$ at 150 °C, with $a$ printed as 2074, $b$ as 577 and $q$ as 12500. Hence

$$\begin{aligned}
c&=12620-2074-577=9969,\\
q&=\frac{9969}{1-0.2015}=12485,
\end{aligned}\tag{29.152}$$

which he rounds to 12,500. The value $x_1=0.2015$ belongs to 27 °C; the 0.1996 of the earlier table belongs to 26.7 °C. It comes from the density formula, so this route leans on the density measurements too.

**Why the three parts add.** **Modern derivation,** for ideal gases. At constant pressure the heat taken up is the change of enthalpy. Enthalpy depends on the state and not on the path, and that of an ideal gas does not depend on pressure. So take this path: at 27 °C decompose the remaining fraction $x_2-x_1$, then warm the pure $\mathrm{NO_2}$ to 150 °C. The first step takes $\Delta H=\Delta U+RT_1$ per unit decomposed, since one extra mole appears. The second takes the heat capacity of $\mathrm{NO_2}$ times the rise. With $R$ taken as 2,

$$12620=(x_2-x_1)\left[q(T_1)+2T_1\right]+16.86\,(\theta_{C,2}-\theta_{C,1}).\tag{29.153}$$

This is his $a+b+c$, on the further assumption that 16.86 holds for $\mathrm{NO_2}$ over the whole interval. The balance takes 16.86 as the heat capacity at constant pressure.

It also fixes the temperature in $b$: it is $T_1=300$ K. The page does not say what $T$ he used. The printed 577 corresponds to $T=361.3$ K, and the midpoint between 300 and 423 K, 361.5 K, gives $b=577.3$. The midpoint therefore reproduces his figure. A path that decomposes the gas at the midpoint would need the heat capacity of the partly decomposed gas below it, which the calculation does not contain. On the path that uses $a$ as printed, $b=479$ and $q=12{,}607$.

As a measured finding this figure also has four parts.

- **Measurement equation:** (29.153), with the printed choice of $T$ in $b$ giving (29.152).
- **Data:** 12,620 calories for 92 kg between 27 and 150 °C from Berthelot and Ogier, the heat capacity 16.86, and $x_1=0.2015$, all as van 't Hoff prints them.
- **Inference:** $q=12{,}500$ calories per 92 kg, which assumes ideal gases, complete decomposition at 150 °C and a constant heat capacity of $\mathrm{NO_2}$.
- **Uncertainty:** the source gives none.

#### The comparison

<figure id="fig29-11" class="fig drawn">
<a href="fig/n2o4.svg"><img src="fig/n2o4.svg" alt="ln K against 1000/T for dinitrogen tetroxide: two points from vapor densities, the line through them, and a slightly flatter line from calorimetry." width="600" height="500"></a>
<figcaption><strong>Fig. 29.11.</strong> Modern reconstruction. ln K (mol/L) from Deville and Troost’s densities 2.65 at 26.7 °C and 1.65 at 111.3 °C, with the slope −q/R and R = 2 cal/(mol K) as in the print. The line through both points gives q near 12,900 calories; Berthelot and Ogier’s heats give near 12,500. No uncertainties are known for either. </figcaption>
</figure>

Van 't Hoff closes: “Il y a une concordance très-satisfaisante entre la valeur de $q$ que produit l'équilibre (12900) et celle qui résulte des observations thermiques (12500)” (“There is a very satisfactory agreement between the value of $q$ that the equilibrium yields (12900) and that which results from the thermal observations (12500)”, this book's translation).[^293-11]

The difference of 400 is 3.2 percent of the calorimetric figure, or 3.1 percent of the other; from the unrounded values, 12,900.6 and 12,484.7, it is 3.3 percent. With $b$ taken at 300 K it falls to 2.3 percent. No uncertainty is stated on either side. The rounding interval of the densities, 12,602 to 13,218, does not reach 12,500, though it does contain 12,607. The two figures also refer to different things: one is a mean between 26.7 and 111.3 °C weighted as in (29.149), the other a heat assigned to a single temperature. The errors of the calorimetry are unknown here. The agreement shows that two kinds of measurement give the same heat to within a few percent. It cannot test the law more finely than that, and van 't Hoff did not offer it as a test of the law.

### Consequence

The derivative of $\ln K$ is now fixed by a heat that a calorimeter can measure. No rate law and no mechanism enter the proof. What this says about speeds is limited. Since $K=k'/k''$ in the model of §29.2, the law fixes only the difference in (29.121). Van 't Hoff saw the limit where he first used the law: “Cette équation n'établit pas la relation cherchée entre la température et la valeur de $k$” (“This equation does not establish the relation sought between temperature and the value of $k$”, this book's translation).[^293-1] What did he then say about each rate by itself?

## 29.4 Amsterdam and Leipzig, 1884–1889. What equilibrium leaves open, and what it decides

### Situation

<figure id="fig29-12" class="fig gallery">
<a href="img/thomsen-1884.jpg"><img src="img/thomsen-1884.jpg" alt="Julius Thomsen, wood engraving by Hans Peter Hansen, 1884." width="981" height="1143"></a>
<figcaption><strong>Fig. 29.12.</strong> Julius Thomsen, wood engraving by Hans Peter Hansen, 1884. <a href="https://commons.wikimedia.org/wiki/File:Julius_Thomsen_1884.png">Commons, File:Julius Thomsen 1884.png</a></figcaption>
</figure>

Van 't Hoff reached (29.121) in the middle of a study of speeds. The pages before it report how fast three reactions go at temperatures from 15 to 130 °C. The pages after it use $K$, the ratio of the two constants. Between them stands the question of what a law for the difference $d\ln k'/dT-d\ln k''/dT$ says about $k'$ or $k''$ alone.

His first answer is cautious in one half and confident in the other. The relation sought is not established, he writes, “mais elle montre que cette relation aura la forme suivante” (“but it shows that this relation will have the following form”, this book's translation), and the form is[^294-1]

$$\frac{d\log k}{dT}=\frac{A}{T^{2}}+B.\tag{29.181}$$

Twelve pages later, in a footnote to the law for $K$, the verb is weaker. The same substitution of $k'/k''$ for $K$ “rend problable” (so printed, for *probable*; “makes probable”, this book's translation) this form.[^294-1] Here $A$ and $B$ are two quantities fitted to each reaction. They have these meanings only in this section.

The second question belongs to $K$ itself. A law for its slope tells which way a balanced mixture moves when it is warmed or cooled. Chemists already had rules that claimed to tell which way a reaction goes from the heat alone. Van 't Hoff sets his consequence beside them and names their authors, Julius Thomsen and Marcellin Berthelot.

### Work

#### The premise that the deduction lacks

Write $k_+$ for his $k'$ and $k_-$ for his $k''$. With $q$ the heat given out when the second system turns into the first, the law of §29.3 reads

$$\frac{d\ln k_+}{dT}-\frac{d\ln k_-}{dT}=\frac{q(T)}{2T^{2}}.\tag{29.182}$$

The 2 is the gas constant in his calories per degree, and $q$ is the increase of energy of the forward change at constant volume, both as in §29.3.

**Statement.** Let $q(T)$ be a continuous function on an interval of temperatures that contains $T_0$. A pair of positive, differentiable functions $k_+,k_-$ satisfies (29.182) there if and only if there are a differentiable function $h(T)$ and a constant $\gamma$ with

$$\begin{aligned}
\ln k_-(T)&=h(T),\\
\ln k_+(T)&=h(T)+\gamma+\int_{T_0}^{T}\frac{q(\theta)}{2\theta^{2}}\,d\theta .
\end{aligned}\tag{29.183}$$

**Proof.** Suppose first that the pair has the form (29.183). Differentiate both lines. The derivative of the integral with respect to its upper limit is the integrand, and $\gamma$ is constant. So the difference of the two derivatives is $h'+q/2T^2-h'=q/2T^2$.

Now suppose that the pair satisfies (29.182). Define $h=\ln k_-$. This is possible because $k_-$ is positive. Define

$$D(T)=\ln k_+-\ln k_- -\int_{T_0}^{T}\frac{q(\theta)}{2\theta^{2}}\,d\theta .$$

By (29.182) its derivative is zero on the whole interval. A function with zero derivative on an interval is a constant, by the mean value theorem. Call it $\gamma$. This is (29.183). The proof is complete.

The constant $\gamma$ is fixed by one measured composition, since $\gamma=\ln K(T_0)$. The function $h$ is fixed by nothing in (29.182). Its value and its slope at each temperature can be chosen at will. In particular $h$ can be chosen so that both rates fall on heating, which no experiment on these pages shows but which the law permits. Take $q=12{,}900$, the value for nitrogen tetroxide in §29.3. At 300 K the right side of (29.182) is 0.0717 per kelvin. A choice with $h'=-0.2$ per kelvin gives $d\ln k_-/dT=-0.2$ and $d\ln k_+/dT=-0.128$. Both rates fall, and the equilibrium shifts exactly as before.

The reason is visible in the model of §29.2. Equilibrium is the composition at which the two speeds are equal. Multiply both speeds by the same factor $e^{h}$ and they are still equal at the same composition. The equilibrium constant cannot see that factor, at one temperature or as a function of temperature. The case $q=0$ shows the point without any algebra of derivatives. In §29.3 the esterification limit is nearly the same at 10 °C and at 220 °C. The law then says only that the two rates change in the same proportion between these temperatures. It does not say what that proportion is.

Svante Arrhenius put this objection in print in the fourth volume of the *Zeitschrift für physikalische Chemie* (1889), in a paper on the speed at which acids split cane sugar. He quotes van 't Hoff's sentence in German and the form (29.181), which he writes with the natural logarithm, with $A$ and $B$ as constants. Then he writes: “Es ist aber leicht einzusehen, dass $B$ eine beliebige Funktion von $F(T)$, von der Temperatur, sein könnte, und man aus (4) (3) bekommen würde, wenn $F(T)$ nur für die beiden zu reziproken Reaktionen gehörigen $k$ ($k'$ und $k''$) gleich wäre” (“But it is easy to see that $B$ could be an arbitrary function of $F(T)$, of the temperature, and one would obtain (3) from (4) if only $F(T)$ were the same for the two $k$, $k'$ and $k''$, that belong to reciprocal reactions”, this book's translation).[^294-2] His equation (3) is the law (29.182) and his equation (4) is (29.181). His $F(T)$ is our $h'(T)$, apart from the constants. He concluded that no definite solution comes out this way and that a new hypothesis is needed. That hypothesis, and the law of rates that carries his name, belong to Chapter 30.

#### What would have to be assumed

Van 't Hoff drew a second consequence from (29.181) that shows where an extra premise enters. For two opposite reactions, he predicts that “Les valeurs de $B$ seront égales” and that “Les valeurs de $A$ différeront de $q/4{,}6$” (“the values of $B$ will be equal; the values of $A$ will differ by $q/4.6$”, this book's translation).[^294-3]

The number 4.6 fixes a point of notation. The book prints (29.181) with $\log$ on pp. 115, 117 and 118 and with $\log_n$, the natural logarithm, in the footnote of p. 127. The divisor 4.6 belongs to the common logarithm, which the fitted formulas of p. 116 use, written $l$. Since $\ln u=2.3026\log_{10}u$, the gas constant 2 becomes $2\ln10=4.605$.

**Proof of the two predictions under their premise.** Assume that each direction obeys (29.181) with constant coefficients, $A',B'$ forward and $A'',B''$ back. Assume also that $q$ is constant. Multiply each equation by $\ln10$ to obtain derivatives of natural logarithms. Subtract and use (29.182):

$$\frac{(A'-A'')\ln10}{T^{2}}+(B'-B'')\ln10=\frac{q}{2T^{2}} .\tag{29.184}$$

Multiply by $T^2$. The result is $(A'-A'')\ln10-q/2+(B'-B'')\ln10\,T^2=0$. It holds at every temperature of an interval. A polynomial in $T$ that vanishes on an interval has all coefficients zero. Hence

$$B'=B'',\qquad A'-A''=\frac{q}{2\ln10}=\frac{q}{4.605}.\tag{29.185}$$

So both predictions follow, and they follow from the constancy of four coefficients. That constancy is the premise. It is a statement about rates, which the laws of heat do not supply. Van 't Hoff knew that the premise was weak. In a note on p. 117 he writes that $A$ and $B$ could be functions of $T$, and that for $A$ this is “même très-probable” (“even very probable”, this book's translation), because $A$ is tied to the heat $q$, which changes slightly with temperature.[^294-3] Once $A$ and $B$ may be any functions, (29.181) can represent every differentiable rate constant, and it states nothing.

#### What equilibrium does decide about rates

The law of the difference does settle one question, and van 't Hoff states it on p. 117: “L'influence de la température sur la vitesse de la transformation varie avec la réaction que l'on considère” (“The influence of temperature on the speed of the transformation varies with the reaction considered”, this book's translation).[^294-3]

**Proof, completing his two lines.** Suppose the contrary. Suppose that one function $\varphi(T)$ gives $d\ln k/dT=\varphi(T)$ for every reaction. Apply this to the two directions of any reversible reaction. The left side of (29.182) is then $\varphi-\varphi=0$. So $q=0$ for every reversible reaction at every temperature of the interval. But the dissociation of nitrogen tetroxide takes in heat, about 12,900 calories for the unit quantity. The assumption is false.

The argument uses only the existence of one reversible reaction with $q\ne0$. It does not say how large the variation from reaction to reaction is. A practical consequence follows for his own comparisons: two speeds measured at one temperature give a ratio that need not hold at another.

#### The three series

The data that (29.181) had to meet are three tables. For each he prints the observed constant and the constant calculated from a fitted formula. Each observed value is a mean, of six observations in the first and third table and of three to six in the second. L. C. Schwab made the measurements of the second and third series in van 't Hoff's laboratory; the pages of the first name no observer.[^294-4] The fitted formulas are, with $\theta_C$ the Celsius temperature and $T=\theta_C+273$,

$$\begin{aligned}
\log_{10}k&=0.0412\,\theta_C-6.02219,\\
\log_{10}k&=0.0404\,\theta_C-5.91554,\\
\log_{10}k&=11.695-\frac{10^{3.76125}}{T},
\end{aligned}\tag{29.186}$$

for dibromosuccinic acid in water, for sodium chloroacetate with caustic soda, and for chloroacetic acid in water. The first two put $A=0$ in (29.181). The third puts $B=0$, and its $A$ is $10^{3.76125}=5771$.

The four parts of a measured finding are these. **Measurement equation:** each constant $k$ is obtained from the titre of samples of the solution, by the methods of §29.1. **Data:** the observed columns below. **Inference:** the fitted formulas (29.186). **Uncertainty:** the source gives no spread, no repeated values and no error of temperature.

In the tables, “formula” is the value recomputed here from (29.186), and “difference” compares that value with the observation.

*Dibromosuccinic acid in water:*

| $\theta_C$, °C | observed $k$ | formula $k$ | difference |
|---:|---:|---:|---:|
| 101 | 0.0138 | 0.01377 | −0.2% |
| 89.4 | 0.00454 | 0.00458 | +0.9% |
| 80 | 0.002 | 0.00188 | −6.1% |
| 70.1 | 0.000734 | 0.000734 | +0.1% |
| 60.2 | 0.000284 | 0.000287 | +1.1% |
| 50 | 0.000108 | 0.000109 | +1.0% |
| 40 | 0.0000375 | 0.0000422 | +12.7% |
| 15 | 0.0000042 | 0.0000039 | −6.1% |

*Sodium chloroacetate with caustic soda:*

| $\theta_C$, °C | observed $k$ | formula $k$ | difference |
|---:|---:|---:|---:|
| 130 | 0.217 | 0.217 | 0.0% |
| 120 | 0.0857 | 0.0856 | −0.1% |
| 110 | 0.0305 | 0.0338 | +10.7% |
| 100 | 0.0128 | 0.0133 | +4.1% |
| 90 | 0.00499 | 0.00525 | +5.3% |
| 80 | 0.00198 | 0.00207 | +4.7% |
| 70 | 0.000822 | 0.000817 | −0.6% |

*Chloroacetic acid in water:*

| $\theta_C$, °C | observed $k$ | formula $k$ | difference |
|---:|---:|---:|---:|
| 130 | 0.00237 | 0.00237 | 0.0% |
| 120 | 0.00105 | 0.00102 | −2.4% |
| 110 | 0.000436 | 0.000424 | −2.8% |
| 100 | 0.000173 | 0.000167 | −3.4% |
| 90 | 0.0000603 | 0.0000627 | +3.9% |
| 80 | 0.0000222 | 0.0000222 | +0.1% |

The recomputation agrees with the printed calculated column to within 1.1 percent in every row but one. At 90 °C in the second table the book prints a calculated value of 0.0525. The formula gives 0.00525, ten times smaller, beside an observation of 0.00499. The printed figure has lost a zero.[^294-5] The first table also has a small inconsistency in its limits: the text confines the series to temperatures below 100 °C, and the first row is at 101 °C.[^294-4]

The largest differences from observation are 12.7, 10.7 and 3.9 percent. Van 't Hoff's judgment is measured: the comparison shows, “il me paraît” (“it seems to me”, this book's translation), that a first approximation is reached by (29.181).[^294-3]

#### How much the fits test

The printed constants can be reconstructed. In the second series the line with slope 0.0404 through the single observation at 130 °C has the intercept $-5.91554$, the printed number to its last digit. In the third series the line through the observations at 130 and 80 °C, drawn in $1/T$, gives 11.695 and 5771. In the first series the lines with slope 0.0412 through the rows at 101 and 70.1 °C give intercepts $-6.02132$ and $-6.02242$, on the two sides of the printed $-6.02219$. Van 't Hoff does not say how he found the constants; that two observations of each series determine them is this book's inference from the arithmetic. It matters for the test. A formula with two constants passes through two points by construction, and only the other rows can count against it.

Those other rows do discriminate between the two shapes used. Fit each series through two of its rows (101 and 70.1 °C in the first, 130 and 70 °C in the second, 130 and 80 °C in the third) with the other shape, $\log k$ linear in $1/T$ for the first two and in $\theta_C$ for the third. The largest differences from observation become 80, 35 and 17 percent, against 13, 11 and 4 percent. A least-squares fit to all rows, a modern procedure, gives the same verdict. The root-mean-square differences in $\ln k$ are 0.053 against 0.235 for the first series, 0.036 against 0.116 for the second, and 0.023 against 0.075 for the third, the smaller number being the shape he used.

So the rows prefer a different shape for different reactions. Without error estimates one cannot say how strongly. The size of one possible error can be computed: at the slopes of (29.186), an error of one degree in temperature changes $k$ by about 10 percent.[^294-5] That is as large as the worst differences in the second series. In the first two fits a rate constant grows by a factor of 2.6 and 2.5 for each 10 degrees; in the third the factor falls from 2.8 near 80 °C to 2.3 near 120 °C. The fits do not establish a law.

#### The principle of mobile equilibrium

From p. 161 the law for $K$ becomes a statement with no constants in it. Van 't Hoff sets it in italics: “Tout équilibre entre deux états différents de la matière (systèmes) se déplace, par un abaissement de la température, vers celui des deux systèmes dont la formation développe de la chaleur” (“Every equilibrium between two different states of matter (systems) is displaced, by a lowering of the temperature, toward that one of the two systems whose formation develops heat”, this book's translation). A footnote adds the one condition that was left unsaid, “la constance du volume qu'occupe la matière” (“the constancy of the volume that the matter occupies”, this book's translation).[^294-6] He calls it the *principe de l'équilibre mobile*.

**His argument for a homogeneous equilibrium.** He takes the two relations

$$K=\frac{C''^{\,n''}}{C'^{\,n'}},\qquad\frac{d\ln K}{dT}=\frac{q}{2T^{2}} .\tag{29.187}$$

Let $q$ be positive, so that the first system forms with evolution of heat. Then a lowering of temperature lowers $K$. The sum $C''+C'$, he says, “reste constant parce que le volume ne change pas” (“stays constant because the volume does not change”, this book's translation). So $C'$ must grow at the expense of $C''$. For negative $q$ the same words with the systems exchanged give growth of $C''$.[^294-7]

The step from the fall of $K$ to the growth of $C'$ uses the fact that $K$ rises when $C''$ rises and $C'$ falls. With $dC''=-dC'$ that is immediate:

$$d\ln K=\left(\frac{n''}{C''}+\frac{n'}{C'}\right)dC''.\tag{29.188}$$

The bracket is positive. The gap lies in the premise $C'+C''=$ constant. It holds in his units, where each concentration counts blocks of 92 kg of matter per cubic meter in either form, so that mass conservation makes their sum fixed. It does not hold in moles, since one mole of $\mathrm{N_2O_4}$ becomes two of $\mathrm{NO_2}$. It also needs the two-substance form of $K$. For a heterogeneous equilibrium with one gas, as for limestone, he sets $n'=0$, and the law gives $n''\,d\ln C''/dT=q/2T^2$ directly. For condensed systems, where one form replaces the other at a transition point, he lets the law of the transition stand in its place.[^294-7]

**Modern proof at constant volume.** Assume a closed vessel of fixed volume at temperature $T$, one reaction with extent $\xi$, and a Helmholtz energy $F(T,\xi)$ with continuous second derivatives. $F(T,\xi)$ is the energy of the mixture held at composition $\xi$, as if the reaction were frozen. Assume that the equilibrium $\xi_{\rm eq}(T)$ is stable in the sense of Chapter 26, §26.3: there $F_\xi=0$ and $F_{\xi\xi}>0$, where subscripts denote partial derivatives. Differentiate the identity $F_\xi(T,\xi_{\rm eq}(T))=0$ by the chain rule. The implicit function theorem guarantees that $\xi_{\rm eq}$ is differentiable because $F_{\xi\xi}\ne0$. Then

$$F_{\xi T}+F_{\xi\xi}\,\frac{d\xi_{\rm eq}}{dT}=0.\tag{29.189}$$

At fixed composition $F_T=-S$, by (27.242). Differentiate with respect to $\xi$ and exchange the order of the derivatives. This gives $F_{\xi T}=-S_\xi$. From $F=U-TS$ at fixed $T$ follows $F_\xi=U_\xi-TS_\xi$, so at equilibrium $S_\xi=U_\xi/T$. Insert both results into (29.189):

$$\frac{d\xi_{\rm eq}}{dT}=\frac{U_\xi}{T\,F_{\xi\xi}}.\tag{29.190}$$

Both $T$ and $F_{\xi\xi}$ are positive. The sign of the shift is the sign of $U_\xi$, the heat taken in per unit of forward change. Warming favors the direction that takes in heat, and cooling the direction that gives it out. This is van 't Hoff's principle, with his $q$ equal to $U_\xi$ for the unit quantity and the sign of “forming the first system” opposite to forward. No gas law entered.

For ideal gases the positivity of $F_{\xi\xi}$ need not be assumed. Equation (29.83) gives $F_{\xi\xi}=RT\sum_j\nu_j^2/n_j>0$.

**Modern proof at constant pressure.** The volume condition of his footnote can be replaced. Hold $p$ and $T$ fixed, take $G(T,p,\xi)$, and assume $G_\xi=0$ and $G_{\xi\xi}>0$ at equilibrium. The same four lines with $G_T=-S$ and $G=H-TS$ give

$$\frac{d\xi_{\rm eq}}{dT}=\frac{H_\xi}{T\,G_{\xi\xi}}.\tag{29.191}$$

The heat that decides is now the change of enthalpy, the heat of the reaction at constant pressure.

Here the positivity needs a proof even for ideal gases. The mixture has $G=\sum_jn_j[g_j(T)+RT\ln(pn_j/p^\circ N)]$, where $N=\sum n_j$ counts all molecules, inert gases included. The first derivative with respect to $n_j$ is $\mu_j=g_j+RT\ln(pn_j/p^\circ N)$, because the derivatives of the logarithms add to zero. The second derivative with respect to $n_j$ and $n_i$ is $RT(\delta_{ij}/n_j-1/N)$, with $\delta_{ij}$ equal to 1 when $i=j$ and 0 otherwise. With $n_j=n_{j0}+\nu_j\xi$,

$$G_{\xi\xi}=RT\left[\sum_j\frac{\nu_j^{2}}{n_j}-\frac{(\sum_j\nu_j)^{2}}{N}\right].\tag{29.192}$$

The second term is negative when the number of molecules changes, so the sign is not obvious. Write $\sum\nu_j=\sum(\nu_j/\sqrt{n_j})\sqrt{n_j}$ over the reacting substances. The Cauchy–Schwarz inequality gives

$$\begin{aligned}
\Big(\sum_j\nu_j\Big)^{2}&\le\sum_j\frac{\nu_j^{2}}{n_j}\;\sum_jn_j\\
&\le N\sum_j\frac{\nu_j^{2}}{n_j}.
\end{aligned}\tag{29.193}$$

Equality in the first step would need $\nu_j/n_j$ to be the same for all reacting substances. A reaction has a negative $\nu_j$ and a positive one, and the amounts are positive, so equality is impossible. Hence $G_{\xi\xi}>0$.

For $\mathrm{N_2O_4}\rightleftarrows2\,\mathrm{NO_2}$ both derivatives (29.190) and (29.191) are positive: heating decomposes the dimer in a closed flask and under a piston alike. Their values differ, because $H_\xi=U_\xi+RT$ and because $G_{\xi\xi}<F_{\xi\xi}$.

**Condensed states.** At a transition point there is no smooth $\xi_{\rm eq}(T)$: below the point one form is present, above it the other. Let $T_{\rm tr}$ be the transition temperature, $F_1$ and $F_2$ the Helmholtz energies of the unit quantity in the two forms, and $q=U_2-U_1>0$, so that form 1 is made from form 2 with evolution of heat. At $T_{\rm tr}$ the forms coexist at the pressure $p$, so their Gibbs energies $F+pV$ are equal, with $V$ the volume of the unit quantity. **Approximation:** neglect $p\,(V_1-V_2)$, the difference of the two $pV$ terms. Then $F_1=F_2$, that is $U_1-T_{\rm tr}S_1=U_2-T_{\rm tr}S_2$. Hence $S_1-S_2=-q/T_{\rm tr}$. Then

$$\frac{d(F_1-F_2)}{dT}=-(S_1-S_2)=\frac{q}{T_{\rm tr}}>0\quad\text{at }T_{\rm tr}.\tag{29.194}$$

Just below $T_{\rm tr}$ the difference $F_1-F_2$ is negative. Form 1 has the lower energy and is the stable one. Cooling through the point produces the form whose formation gives out heat, which is his statement for condensed systems.

**What the sign does along an interval.** By (29.190) the slope of $\xi_{\rm eq}$ has the sign of $U_\xi$ at each temperature. If that sign stays the same along one stable branch, $\xi_{\rm eq}$ is monotonic on the whole interval. If $q$ passes through zero, as for the reaction of carbon monoxide with water in §29.3, the composition has a turning point there.

#### Several reactions at once

The principle can be misread to say that each reaction in a mixture moves in the direction of its own heat. That is false, and the correct statement is weaker. Let there be several independent reactions with extents $\xi_a$. The indices $a$ and $b$ label reactions; they are not activities. Stability means that the matrix $M_{ab}=\partial^2F/\partial\xi_a\partial\xi_b$ is positive definite. The derivation of (29.189) applies to each reaction and gives

$$\sum_bM_{ab}\,\frac{d\xi_b}{dT}=\frac{U_a}{T},\qquad U_a=\frac{\partial U}{\partial\xi_a}.\tag{29.195}$$

Multiply by the inverse matrix, then take the sum with $U_a$:

$$\sum_aU_a\frac{d\xi_a}{dT}=\frac1T\sum_{a,b}U_a\,(M^{-1})_{ab}\,U_b\ge0.\tag{29.196}$$

The right side is not negative because the inverse of a positive definite matrix is positive definite. So the composition as a whole shifts, on heating, so as to take in heat. One reaction taken alone can go the other way. With the positive definite matrix $M_{11}=M_{22}=1$, $M_{12}=M_{21}=0.8$, and heats $U_1=0.1$, $U_2=1$ in arbitrary units, the solution is $T\,d\xi_1/dT=-1.94$ and $T\,d\xi_2/dT=2.56$. The first reaction takes in heat in its forward direction, yet recedes on heating. The sum in (29.196) is 2.36, positive as it must be.

#### The dispute with the rules of heat

Van 't Hoff next compares his principle with two statements about thermochemistry, which he quotes in French. For Thomsen in 1853: “Toute transformation simple ou complexe de nature purement chimique est accompagnée d'un dégagement de chaleur” (“every simple or complex transformation of a purely chemical kind is accompanied by an evolution of heat”). For Berthelot in 1867, as his *principe du travail maximum*: “Tout changement chimique, accompli sans l'intervention d'une énergie étrangère, tend vers la production des corps ou du système qui dégage le plus de chaleur” (“every chemical change accomplished without the intervention of an external energy tends to produce the bodies or the system that gives off the most heat”). Translations are this book's; the dates and the wording are those he prints.[^294-8] The word *work* in Berthelot's name of the rule means heat. It is not the work of the next section.

He then reports that the two authors parted ways. He quotes Thomsen in 1883: there are, as in every science, facts that do not agree with the laws found. Berthelot, he writes, holds to the first proposition and ascribes every change that absorbs heat to an external energy. This defense, he says, seems more likely to indispose minds than to win their conviction.[^294-8]

His own verdict is that the principle of mobile equilibrium contains no hypothesis and is a rigorous consequence of the laws of heat. It predicts that under ordinary conditions most equilibria lie on the side that evolves heat, and that “ceci me paraît être la partie incontestable du principe du travail maximum” (“this seems to me the incontestable part of the principle of maximum work”, this book's translation). At very high temperatures, he adds, the majority will lie on the other side, and one could then speak, in Berthelot's manner, of a principle of minimum work.[^294-9]

**A counterexample to the rule of heat.** Take pure $\mathrm{N_2O_4}$ at 26.7 °C and one atmosphere. The data of §29.3 give a fraction 0.1996 decomposed at equilibrium. Pure $\mathrm{N_2O_4}$ therefore decomposes by itself until about one molecule in five is split, and it takes in heat as it does so. No external energy acts beyond the heat of the surroundings at the same temperature.

The general statement follows from the form of $\mu_j$. Take any reaction among ideal gases and start with no product. As $\xi$ tends to zero from above, the term $\nu_j\ln n_j$ of each product tends to $-\infty$, while the terms of the reactants stay finite. So

$$\lim_{\xi\to0^+}\sum_j\nu_j\mu_j=-\infty .\tag{29.197}$$

The energy $F$ at fixed volume, or $G$ at fixed pressure, falls when the first trace of product forms. So thermodynamics favors the first step in the forward direction whether that step gives out heat or takes it in. Whether it takes place at a measurable speed is a question of rates, which (29.197) does not answer. For $\mathrm{N_2O_4}$ at 26.7 °C and one atmosphere the enthalpy of decomposition is about $+56$ kJ/mol, computed from his 12,900 calories. The change of $G$ per mole of reaction is $-61$ kJ at a decomposed fraction of $10^{-6}$, $-27$ kJ at $10^{-3}$, and zero at 0.1996.

#### What happens toward zero temperature

Van 't Hoff asks in which conditions Berthelot's rule becomes exact, and answers: at the absolute zero. Let the first system be the one that forms with evolution of heat, so that $q>0$. With constant $q$ the law integrates to[^294-9]

$$\ln K=-\frac{q}{2T}+\text{constant}.\tag{29.198}$$

As $T$ falls to zero, $K$ goes to zero, and the second system disappears. For readers who doubt the constancy of $q$, he adds that the derivative form leads to the same conclusion if $q$ is positive.

The second remark has a gap. A positive $q$ is not enough. Integrate (29.182) from $T$ up to a fixed $T_1$, writing $K$ for the ratio of the rate constants:

$$\ln K(T)=\ln K(T_1)-\int_T^{T_1}\frac{q(\theta)}{2\theta^{2}}\,d\theta .\tag{29.199}$$

**The condition that suffices.** Let $q(\theta)\ge q_0>0$ down to zero temperature. Then the integral is at least $(q_0/2)(1/T-1/T_1)$, which grows without bound. So $\ln K\to-\infty$ and $K\to0$. **Why some condition is needed.** Suppose instead $q=c\,\theta^2$ with $c>0$. Then $q$ is positive at every temperature above zero, yet the integral equals $c(T_1-T)/2$, which stays finite, and $K$ tends to a positive limit. So a positive $q$ does not by itself give $K\to0$. The condition $q\ge q_0$ is sufficient and not necessary. For $q=c\,\theta$, which vanishes at zero, the integral is $(c/2)\ln(T_1/T)$, and $K$ falls to zero as $(T/T_1)^{c/2}$. What the conclusion needs is that the integral of $q/2\theta^2$ grow without bound.

The step from zero temperature to ordinary temperature is weaker still. Modern notation writes $\ln K=\Delta S/R-\Delta H/RT$, with $\Delta S$ and $\Delta H$ taken as constants over an interval. For equal numbers of molecules on the two sides, the side that evolves heat predominates below $T^*=\Delta H/\Delta S$, when both are positive, and the other side above it. The principle does not say whether 273 K is below $T^*$. That depends on $\Delta S$. Van 't Hoff's expectation that ordinary temperatures are low rests on the cases known to him, such as water, whose vapor Deville found partly split near 1000°. It is an observation about the values of constants.[^294-9]

### Consequence

The laws of heat decide the difference between the temperature slopes of two opposite rate constants. They leave a common part of those slopes wholly free. They decide the direction in which a stable equilibrium moves with temperature. They do not decide, from the heat alone, the direction in which a reaction proceeds at a given temperature: pure nitrogen tetroxide takes in heat as it decomposes.

So a different quantity must give that direction. In (29.197) it was the slope of $F$ or $G$ along the reaction, which is the work that the reaction could give, with its sign reversed. In the last section of the book, headed *L'affinité*, van 't Hoff sets out to measure the affinity of a chemical change by that work. How much work can a chemical change give?

## 29.5 Amsterdam, 1884. The work of affinity

### Situation

The last section of the *Études de dynamique chimique*, headed *L'affinité*, takes up the question with which §29.4 ended. Its opening sentence promises the size of the affinities “sans faire usage d'hypothèses quelconques” (“without making use of any hypotheses”, this book's translation), either as forces, in kilograms or atmospheres, or as the work that the forces can do, in kilogram-meters or calories. It then states the result before any argument:[^295-1]

> “Le travail de l'affinité (A) est égal à la chaleur que produit la transformation (q), divisée par la température absolue du point de transition (P) et multipliée par la différence de celle-ci et de la température (T) dont il s'agit.”

(“The work of affinity equals the heat that the change produces, divided by the absolute temperature of the transition point and multiplied by the difference between that temperature and the one in question”, this book's translation.) This book writes $W$ for his $A$ and $T_{\rm tr}$ for his $P$:

$$W=q\,\frac{T_{\rm tr}-T}{T_{\rm tr}}. \tag{29.241}$$

The transition point is the temperature at which two condensed systems can stand side by side. Above it one replaces the other, and below it the reverse happens. Sulfur is his first example, rhombic below and monoclinic above, with a transition at 95.6 °C. A second is a salt exchange, potassium iodide and sodium chloride against potassium chloride and sodium iodide. His principle is that at the transition point the affinity, “c'est-à-dire la force qui produit la transformation” (“that is, the force that produces the change”, this book's translation), is nil, and that it changes sign on passing through that point.[^295-2]

Here $q$ is the heat given out when the second system turns into the first, the first being the one that forms with evolution of heat. The quantity of matter is the molecular quantity of the change in kilograms, and the heat unit is the kilogram calorie. $W$ is counted in the same direction as $q$. It is positive when the change from the second system into the first can lift a weight.

### Work

#### 1. Maximum work from the two laws

The statements of this subsection are modern, and they fix what the later ones have to agree with. Let a system pass from a state 2 to a state 1 while it exchanges heat with a single bath at temperature $T$. Let $Q$ be the heat it takes in and $W_{\rm out}$ all the work it does. Here $Q$ is a heat, not the concentration quotient of §29.2. The first law reads

$$U_1-U_2=Q-W_{\rm out}. \tag{29.242}$$

The second law, for one bath and end states at the bath's temperature, reads $Q\le T(S_1-S_2)$, with equality when every step is reversible. Eliminating $Q$ gives

$$W_{\rm out}\le (U_2-TS_2)-(U_1-TS_1)=F_2-F_1. \tag{29.243}$$

The work has a ceiling fixed by the two end states, and a reversible passage reaches it. At constant pressure $p$, the part $p(V_1-V_2)$ is spent on the surroundings, and the same steps give for the remaining work

$$W\le G_2-G_1. \tag{29.244}$$

This is why reversible work does not depend on the route. Take two reversible routes from 2 to 1 at one temperature. Run one forwards and the other backwards. The result is a cycle at one temperature that exchanges heat with one bath. If its net work were positive, it would turn heat from that bath into work without other change, which the second law forbids. Running it the opposite way excludes a negative value. So the two works are equal. The argument needs both routes to be reversible and to join the same states.

The ceiling also ties to the last section. There the slope of $F$ or $G$ along a reaction decided its direction, and (29.197) showed that among ideal gases thermodynamics favors the first trace of product, whatever the heat; it says nothing about the rate. The quantity $G_2-G_1$ is that slope, with its sign reversed, for two systems made of pure solids, whose composition does not change as the reaction goes on.

#### 2. The force, measured through water

Van 't Hoff begins with forces. In 1844 Eilhard Mitscherlich had asked with what affinity hydrated sodium sulfate holds its water of crystallization. He put the crystals in the vacuum above a mercury column, read the drop that their water vapor caused, compared it with that of pure water, and called the difference, 1½ lines of mercury, the affinity. Van 't Hoff accepts the measurement and rejects the size. The force with which the salt pulls on water is, he writes, several thousand times larger.[^295-3]

His way to it runs through a wall that passes water. Wilhelm Pfeffer's porous vessel, made impermeable to a dissolved substance “par un artifice spécial” (“by a special device”, this book's translation), stands in pure water. Water enters until the pressure built up inside stops it. That pressure, which van 't Hoff writes $D$, is for him the affinity of the solution for water.[^295-4] §29.6 describes the cell; there this pressure is the osmotic pressure $\Pi$. To get $D$ for substances that cannot be put into such a vessel, he connects it with the vapor tension. His Fig. XXVI is a closed trough holding water vapor above two compartments of water, $A$ and $B$, separated by a porous wall. A little salt is dissolved in $A$. Water now tends from $B$ to $A$ through the wall, and also from the vapor into $A$. He takes the attraction of the solution on a water molecule to be the same whether the molecule arrives as liquid or as vapor. Then the pressure that stops the liquid and the lowering of tension that stops the vapor are in the ratio of the volumes that a given mass of water takes in the two states. With $S$ the vapor tension in atmospheres (in subsections 2 to 6 and 14, $S$ is a tension and not an entropy), a liter of vapor weighs $0.000806\,S\,(273/T)$ kilograms, and a liter of water one kilogram. So he writes[^295-5]

$$-dS:dD=\frac{S}{4.55\,T}:1, \tag{29.245}$$

which integrates, with $D=0$ at the tension $S_e$ of pure water, to

$$D=4.55\,T\ln\frac{S_e}{S_z}=10.5\,T\log_{10}\frac{S_e}{S_z}, \tag{29.246}$$

where $S_z$ is the tension over the salt solution or hydrate. The step from the small change (29.245) to the finite one treats the vapor as ideal and the liquid volume as constant, and it applies the equality of the two attractions at every stage.

The modern proof puts the same two assumptions in the open. Let $V_1^*$ be the volume of a mole of liquid water, taken as constant, and $\Pi$ the pressure that stops water from entering. Equality of the chemical potential of water on the two sides of the wall, and between solution and vapor, gives

$$V_1^*\,\Pi=RT\ln\frac{S_e}{S_z}. \tag{29.247}$$

With $V_1^*=18.0$ cm³ and $R=82.06$ cm³ atm per mole and kelvin, $R/V_1^*=4.56$ atm per kelvin, which is his 4.55.

He tests (29.246) on Pfeffer's readings for 1 percent cane sugar, with the tension ratio taken from François-Marie Raoult's freezing point, 0.054 °C below that of water, through $S_e/S_z=1/(1-0.0096\,\Delta_{\rm f})$, with $\Delta_{\rm f}=0.054$ the number of degrees of that depression. His calculated pressures run from 0.668 to 0.737 atm between 6.8 and 36 °C, and the largest difference from the readings is 0.017 atm. No uncertainty is given for either input. This book's recomputation from the printed formula gives values 0.9 to 1.0 percent below his; the cause was not found.[^295-6]

Applied to hydrates, the same formula gives 604 atm for sodium sulfate at 9 °C from Mitscherlich's readings, and 1100 atm for copper sulfate pentahydrate at 50 °C from readings by Pareau.[^295-7]

#### 3. From force to work

The next step turns a force into work by multiplying by the volume it moves. Remove one molecule of water from the molecular quantity of blue vitriol, 249 kg of $\mathrm{CuSO_4\cdot5H_2O}$, and so 18 kg of water. Pareau's observations show the tension of the salt stays constant while that water comes off. If the dried salt is then put back into Pfeffer's apparatus, the water returns through the wall against 1100 atm all the way. One atmosphere is 10,333 kg on a square meter, and 18 kg of water fill 0.018 m³. So[^295-8]

$$W=1100\times10333\times\frac{18}{1000}=204{,}600\ \text{kilogram-meters}. \tag{29.248}$$

He prints $A$ for this work. He divides by 423, the work equivalent of the calorie that he uses here, and gets 484 calories. In general, with (29.246),

$$W=\frac{10333\times0.018}{423}\,D=2.0006\;T\ln\frac{S_e}{S_z}\simeq 2\,T\ln\frac{S_e}{S_z}. \tag{29.249}$$

The product $4.55\times10333\times0.018/423$ is 2.0006, so the “2” is the gas constant in calories, rounded.

#### 4. Two hydrates that exchange a molecule of water

Now two salts compete for the same water:

$$\mathrm{FeSO_4\!\cdot\!7H_2O}+\mathrm{MgSO_4\!\cdot\!6H_2O}\ \rightleftarrows\ \mathrm{FeSO_4\!\cdot\!6H_2O}+\mathrm{MgSO_4\!\cdot\!7H_2O}. \tag{29.250}$$

The left side is the first system, the one that forms with evolution of heat. Water passes from the magnesium salt to the ferrous salt only if the tension over the ferrous heptahydrate is the lower one. The force is the difference of the two forces with which the salts hold water. With $S'$ for the ferrous and $S''$ for the magnesium pair, the tension of pure water cancels:

$$D=4.55\,T\ln\frac{S''}{S'},\qquad W=2\,T\ln\frac{S''}{S'}. \tag{29.251}$$

He reproduces Wiedemann's tensions, with a note that later observations may change the data but not the principle that follows from them.[^295-9]

| Temperature, °C | $S'$, ferrous, mm | $S''$, magnesium, mm |
|---|---|---|
| 40.2 | 40.1 | 46.3 |
| 50.4 | 77 | 77 |
| 60 | 131.3 | 122.5 |

From these he calculates the force and the work:

| Temperature, °C | $D$, atm | $W$, kgm | $W$, cal |
|---|---|---|---|
| 40.2 | +205 | +38,130 | +90 |
| 50.4 | 0 | 0 | 0 |
| 60 | −105 | −19,530 | −46 |

The tensions are Wiedemann's, as van 't Hoff prints them. The force and the work are his. The measurement equation is that each tension is that of water vapor in equilibrium with the pair of hydrates. The inference is that 50.4 °C is a transition point, because there the tensions are equal and below and above it the water moves in opposite directions. No uncertainty is given for any tension. This book recomputes $D=204.9$ and $-105.1$ atm and $W=90.05$ and $-46.20$ cal at the two temperatures; his kilogram-meters follow from the rounded atmospheres.

#### 5. The temperature law

One step remains, to bring in the heat. Van 't Hoff takes the law for the vapor of a solid, in which $C$ is the concentration of the vapor at its maximum tension and the heat is that given out when the dry salt takes up 18 kg of water vapor, external work left aside:[^295-10]

$$\frac{d\ln C}{dT}=\frac{q}{2T^{2}}. \tag{29.252}$$

Write $q'$ for the ferrous salt and $q''$ for the magnesium salt:

$$\frac{d\ln C'}{dT}=\frac{q'}{2T^{2}},\qquad \frac{d\ln C''}{dT}=\frac{q''}{2T^{2}}. \tag{29.253}$$

The heat of the exchange (29.250), from right to left, is $q=q'-q''$, since the ferrous salt takes up the water and the magnesium salt releases it. Subtracting,

$$\frac{d\ln(C''/C')}{dT}=-\frac{q}{2T^{2}}. \tag{29.254}$$

This is the form he reaches. It can be integrated, he says, because the heat of a change between solids “varie très-peu avec la température” (“varies very little with temperature”, this book's translation). With $q$ constant,

$$\ln\frac{C''}{C'}=\frac{q}{2T}+\text{const}. \tag{29.255}$$

At $T_{\rm tr}$ the two concentrations are equal, so the constant is $-q/2T_{\rm tr}$ and

$$\ln\frac{C''}{C'}=\frac{q}{2T}\,\frac{T_{\rm tr}-T}{T_{\rm tr}}. \tag{29.256}$$

At one temperature the concentrations of an ideal vapor are in the ratio of its tensions. Putting (29.256) into $W=2T\ln(S''/S')$ cancels the $2T$ and leaves (29.241). The result holds for the exchange alone, and the properties of water have cancelled out of it.

In modern terms each tension obeys $d\ln S/dT=\Delta H/RT^2$, with $\Delta H$ the heat of vaporization from the hydrate, and subtracting the two gives the same equation. The assumptions are an ideal vapor, solid volumes that may be neglected, and a $q$ without temperature dependence.

#### 6. The piston route

Van 't Hoff does not leave the matter with forces. He asks for the work itself, done on a weight, and he claims that it is the same “quelque soit la manière d'utiliser la transformation pour le produire” (“whatever the manner of using the change to produce it”, this book's translation), provided the manner is reversible. The claim is stated and then illustrated. The general proof is the one in subsection 1.[^295-11]

The illustration takes 40.2 °C and a cylinder with a weighted piston. There are three strokes.

Stroke 1. The magnesium heptahydrate in the cylinder gives off 18 kg of water vapor at its tension $S''$. The piston rises against a load equal to $S''$. The work done is $S''V''$, with $V''$ the volume of the vapor.

Stroke 2. The salt is shut off. The vapor expands, the load being reduced so that it always equals the pressure, until the pressure is $S'$. For $n_1=1$ kilogram-molecule of ideal water vapor the work is

$$\int_{V''}^{V'}\frac{n_1RT}{V}\,dV=n_1RT\ln\frac{V'}{V''}=n_1RT\ln\frac{S''}{S'}. \tag{29.257}$$

Stroke 3. The magnesium hexahydrate that remains is replaced by the equivalent quantity of ferrous hexahydrate. The piston, loaded with $S'$, sinks until the 18 kg of water have been taken up. The work is $-S'V'$.

Because $S''V''=n_1RT=S'V'$ for the ideal vapor, the first and third strokes cancel, and

$$W=S''V''+n_1RT\ln\frac{S''}{S'}-S'V'=2\,T\ln\frac{S''}{S'}\ \text{cal}. \tag{29.258}$$

At 40.2 °C this is $2\times313.2\times\ln(46.3/40.1)=90.05$ cal, the figure of the table. The whole can be driven backwards with the same weights, which is what makes it reversible. Two things are left unsaid. The salts themselves change volume, and the liquid water never appears. The first omission is small. Take a change of solid volume as large as the 18 cm³ of the water itself: at 46 mm of mercury its pressure work is about 3 parts in $10^4$ of $W$. The constancy of each tension during a stroke requires that both hydrates of each pair stay present. Pareau observed a constant tension for copper sulfate; for the iron and magnesium salts it is assumed here.[^295-12]

#### 7. The thermal cycle

The piston route used a gas. The next argument uses none, and so it applies to any change between condensed systems that can be run reversibly. Below $T_{\rm tr}$ the second system turns into the first with evolution of $q$. The cycle is this.[^295-13]

1. At $T_{\rm tr}$, the first system is turned into the second; it takes in $q$.
2. The second system is cooled to $T$.
3. At $T$, the second system is turned back into the first reversibly; it does work $W$ and gives out $q-W$.
4. The first system is heated back to $T_{\rm tr}$.

Since every step can be run in reverse, he writes, “d'après la thermodynamique” (“according to thermodynamics”, this book's translation),

$$\frac{q}{q-W}=\frac{T_{\rm tr}}{T}, \tag{29.259}$$

from which $qT=T_{\rm tr}(q-W)$ and (29.241) follow. In the notation of Clausius's theorem, the sum of $dQ/T$ round a reversible cycle vanishes, which is the case of equality in (18.542):

$$\frac{q}{T_{\rm tr}}-\frac{q-W}{T}=0. \tag{29.260}$$

The first law has been used in the change at $T$, where the heat given out is the whole change of energy, $q$, less the work; the work $p\,(V_1-V_2)$ against the outer pressure is neglected here, as in §29.4. The cooling and heating legs cancel only if the two systems have equal heat capacities: then the heat given out on cooling is returned on heating at the same temperatures, and both the heat and the entropy of these legs cancel. He names this as the single supposition that does not always hold, that $q$ does not change with temperature, and says the difference in specific heats is small or nil in most cases.[^295-13]

The displayed formula on pages 179 and 195 has $T$ in the denominator where the algebra of (29.259) and the displays on pages 177, 192 and 196 have the transition temperature. The difference at 40.2 °C would be a factor of 1.033 and at 60 °C a factor of 0.971.[^295-14]

#### 8. The same result without constant heat

The modern form removes the assumption of constant $q$. At a fixed pressure $p$, let $q(T)$ be the heat of the change from 2 to 1 and $W(T)=G_2-G_1$. At $T_{\rm tr}$ the two systems coexist, so their Gibbs energies are equal and $W=0$. Since $G=H-TS$ and $(\partial G/\partial T)_p=-S$, one has $\partial(G/T)/\partial T=-H/T^2$ at fixed $p$, and $q=H_2-H_1$. Apply this to both states and subtract:

$$\frac{d}{dT}\left(\frac{W}{T}\right)=-\frac{q(T)}{T^{2}}. \tag{29.261}$$

Integrate from $T$ to $T_{\rm tr}$, where $W=0$:

$$W(T)=T\int_{T}^{T_{\rm tr}}\frac{q(\theta)}{\theta^{2}}\,d\theta. \tag{29.262}$$

The assumptions are that each system passes smoothly through the interval as a single phase, that the temperature dependence comes from the states at a fixed pressure or volume, and that $W$ vanishes at $T_{\rm tr}$. The same formulas hold for $W=F_2-F_1$, with each system at a fixed volume and $q=U_2-U_1$, from $\partial(F/T)/\partial T=-U/T^2$, the relation of (27.423). That difference vanishes at $T_{\rm tr}$ only if the two systems have equal volumes, or if $p\,(V_1-V_2)$ is neglected, the approximation of §29.4. A melting or a new crystal form inside the interval breaks the first. Expanding the derivative in (29.261) shows

$$\frac{dW}{dT}=\frac{W-q}{T}, \tag{29.263}$$

so at $T_{\rm tr}$ the slope is $-q/T_{\rm tr}$, which is (29.194) with the sign reversed.

**Constant heat.** For $q(\theta)=q$, the integral is $q\,(1/T-1/T_{\rm tr})$, and

$$W=q\left(1-\frac{T}{T_{\rm tr}}\right). \tag{29.264}$$

This is van 't Hoff's formula.

**Linear heat.** Let $q(\theta)=q_0+b\,(\theta-T_{\rm tr})$, with $q_0$ the heat at the transition. Then

$$\int_T^{T_{\rm tr}}\left(\frac{q_0-bT_{\rm tr}}{\theta^{2}}+\frac{b}{\theta}\right)d\theta=(q_0-bT_{\rm tr})\left(\frac1T-\frac1{T_{\rm tr}}\right)+b\ln\frac{T_{\rm tr}}{T}. \tag{29.265}$$

Multiplying by $T$ and collecting terms,

$$W=q_0\left(1-\frac{T}{T_{\rm tr}}\right)+bT\left[\ln\frac{T_{\rm tr}}{T}+1-\frac{T_{\rm tr}}{T}\right]. \tag{29.266}$$

Put $u=T_{\rm tr}/T-1$. The bracket is $\ln(1+u)-u\approx-u^2/2$, so the correction is about $-b\,(T_{\rm tr}-T)^2/2T$. It is of second order in the distance from the transition. That is why the straight line serves near $T_{\rm tr}$ and may fail far from it. Van 't Hoff says the same for fusion, where the heat capacities of solid and liquid differ more: the line represents the true state only near the transition.[^295-15]

#### 9. At zero temperature

At $T=0$, (29.241) gives $W=q$. The transition could then run in two ways, one giving $q$ as heat without work, the other giving $q$ as work without heat. So, he writes, the principle of maximum work is exact at absolute zero: the sign of the heat shows which way the change goes. As the temperature rises only part of the heat can be had as work, the signs still agree up to $T_{\rm tr}$, and there $W$ becomes zero and then takes the opposite sign. In Berthelot's terms one passes “du principe du travail maximum au principe du travail minimum” (“from the principle of maximum work to that of minimum work”, this book's translation).[^295-16]

The step to zero rests on taking $q$ constant over hundreds of degrees below the data, which he does not test. §29.4 showed what the heat must do near zero for such a limit to hold. With (29.262) and a $q(\theta)$ that tends to a definite value $q(0)$, $W$ tends to $q(0)$. That does not fix $q(0)$ from data near 300 K.

#### 10. The line and the point at 60 degrees

<figure id="fig29-13" class="fig gallery">
<a href="img/etudes-1884-fig-XXVII-p197.jpg"><img src="img/etudes-1884-fig-XXVII-p197.jpg" alt="Fig. XXVII of the Études (p. 197): the work of affinity against temperature, with the transition temperature P." width="1017" height="1645"></a>
<figcaption><strong>Fig. 29.13.</strong> Fig. XXVII of the <em>Études</em> (p. 197): the work of affinity against temperature, with the transition temperature P. <a href="https://archive.org/details/etudesdedynamiqu00hoff/page/n212/mode/1up">Internet Archive, etudesdedynamiqu00hoff, page 197</a></figcaption>
</figure>

His Fig. XXVII plots $W$ against $T$ as a straight line from $q$ on the vertical axis to the transition point on the temperature axis. For the sulfates he takes $q=2860$ and $T_{\rm tr}=273+50.4$. Page 197 gives 2860 as the heat given out and does not say how it was found. From the table's +90 at 40.2 °C, (29.241) gives $q=2854$, so this book reads the number as fixed by that row and not as a calorimeter result.[^295-17]

On this reading the agreement at 40.2 °C tests nothing. At 60 °C the line gives

$$W=2860\left(1-\frac{333}{323.4}\right)=-84.9\ \text{cal}, \tag{29.267}$$

against −46 from the tensions. The value −85 is this book's arithmetic; van 't Hoff does not print it on page 197 or with the table. The size of the disagreement can be stated in three ways. To give −46 at 60 °C, a constant $q$ would have to be about 1550, against 2850 at 40 °C. A straight line through both rows of the table crosses zero at 53.3 °C, not at 50.4. A tension shift of about 7 mm in the magnesium salt at 60 °C, or 8 mm in the iron salt, would give the line's value. A heat linear in temperature that fits both rows exactly would change from about 3500 at 40 °C to 900 at 60 °C, a change of 131 cal per degree for the molecular quantity.

Three causes can be listed: a heat that changes with temperature, errors in the tensions, and the later observations that van 't Hoff himself mentions on page 188. The tensions carry no stated uncertainty, and none of the three was established. The disagreement stays open.


<figure id="fig29-14" class="fig drawn">
<a href="fig/hydrate-work.svg"><img src="fig/hydrate-work.svg" alt="Work of the hydrate exchange against temperature, crossing zero at 50.4 degrees Celsius, from vapor tensions and from the straight-line formula." width="600" height="487"></a>
<figcaption><strong>Fig. 29.14.</strong> Modern reconstruction of van ’t Hoff’s numbers. Work 2T ln(S″/S′) from the tensions at 40.2, 50.4 and 60 °C, and the line q(1 − T/P) with q = 2860 and P = 323.4 K. The two agree in sign; at 60 °C they differ by about 39 calories. </figcaption>
</figure>
#### 11. Sulfur and pressure

Sulfur offers a third route to reversible work, by change of volume. Reicher, working in van 't Hoff's laboratory, had measured the transition with a large thermometer whose bulb held sulfur in a liquid. A change of form changes the volume, and the liquid rises or falls in the capillary. The readings, in millimeters:[^295-18]

| Temperature, °C | Reading at 5 min | Last reading | Time of last reading, min |
|---|---|---|---|
| 94.5 | 357 | 342¾ | 35 |
| 95.1 | 343½ | 333 | 65 |
| 95.6 | 368¾ | 366 | 110 |
| 96.1 | 342¾ | 361½ | 60 |

At 95.6 °C the column also read 364¾ at 20 minutes and 370¾ at 90 minutes.

The measurement equation is that a falling column means rhombic sulfur is forming and a rising one monoclinic. The data are the four series. The inference is that the transition lies between 95.1 and 96.1 °C, and that 95.6 °C is the transition: there he finds an “équilibre sensible” (“a perceptible equilibrium”, this book's translation). No uncertainty is given. By this book's reading the column at 95.6 is not still: its readings span 6 mm. It falls 4 mm from 5 to 20 minutes, reads 6 mm higher at 90 minutes, and falls 4¾ mm from 90 to 110 minutes; no reading is printed between 20 and 90 minutes. From the first reading to the last it falls only 2¾ mm in 105 minutes, about 0.03 mm a minute. That is about a seventh of the rate of fall at 95.1 and about a thirteenth of the rate of rise at 96.1. So the net drift is small, and the column wanders by several millimeters about it. The transition lies between a falling series at 95.1 and a rising one at 96.1, one degree apart.

Under pressure the transition moves. Reicher found that 12 atm, from carbonic acid in a closed apparatus, balance the tendency to change at 96.2 °C, so the transition rises by 0.6 °C. No uncertainty is given for this either. The work of the change can then be read off as work against the extra pressure. Let $\Delta V>0$ be the increase in volume from rhombic to monoclinic. Just above $T_{\rm tr}$, the tendency toward monoclinic has work $-W=q\,(T-T_{\rm tr})/T_{\rm tr}$, and equilibrium at an extra pressure $\Delta p$ needs this to equal $\Delta p\,\Delta V$. So[^295-19]

$$\frac{T-T_{\rm tr}}{\Delta p}=\frac{T_{\rm tr}\,\Delta V}{q}. \tag{29.268}$$

This is Clausius's relation between a transition temperature and pressure. Van 't Hoff shows that his line yields it, “identité parfaite” (“perfect identity”, this book's translation). Here the heat absorbed by the change toward the expanded form is $q$, and the approximation is that $\Delta V$ and $q$ are constant over 0.6 degrees.

#### 12. A transition temperature from the fusions

The same construction gives a transition temperature from melting data alone. Draw for each form of sulfur the work line of the solidification from the melt: it starts at the latent heat $q_f$ on the axis and reaches zero at the melting point $T_f$. The work of turning monoclinic into rhombic sulfur is the difference of the two lines, and the transition is where they cross. With subscripts $r$ and $m$ for the two forms, equal work means $q_{rf}(1-T/T_{rf})=q_{mf}(1-T/T_{mf})$, so[^295-20]

$$T_{\rm tr}=\frac{q_{rf}-q_{mf}}{\dfrac{q_{rf}}{T_{rf}}-\dfrac{q_{mf}}{T_{mf}}}. \tag{29.269}$$

He puts in Brodie's melting points, 114.5 and 120 °C, and the heat ratio $q_{rf}/q_{mf}=0.19/0.15$, and obtains 95.2 °C. Reicher measured 95.6. Page 160 gives the ratio of the latent heat of monoclinic sulfur to the heat of the change between the solid forms as 0.15 to 0.04, from earlier calorimetry. This book reads the 0.19 as their sum.[^295-21]

An earlier calculation in the same book gets 96.3 °C from the same heats, by treating a small curved triangle of the vapor curves as straight. Its relation is $(387.5-T_{\rm tr}):5.5=(0.15/393^2):(0.04/T_{\rm tr}^2)$. Of the agreement of that figure with Reicher's measurement he writes: “Cette coïncidence a été, pour moi, l'origine d'une amitié qui, j'espère, se prolongera longtemps” (“This coincidence was for me the origin of a friendship that will, I hope, last a long time”, this book's translation). The sentence does not name the friend; it follows directly on the result credited to Reicher.[^295-22]

The agreement needs a measure of how much it tests. This book's arithmetic changes the heat of the solid change, 0.04, by 0.01 either way and leaves the rest. In (29.269) that moves the result from 89.2 to 98.9 °C, and the earlier formula from 90.9 to 99.7 °C. A change of 0.005 gives 92.6 to 97.2 °C from (29.269). A difference of 0.4 °C between calculation and measurement is therefore far inside what the rounding of the heat could produce. This is a sensitivity, not an uncertainty: the pages give none.

#### 13. Electrical work

Van 't Hoff counts three ways in which the work has appeared: water passing through Pfeffer's apparatus, vapor pushing a piston, and the growth in volume of sulfur. A fourth form, in the same quantity, is electricity.[^295-23]

The argument is that a chemical change in a cell can drive a current, and that a current can drive the change backwards. In the limit the electromotive force is the same both ways, so the cell change is reversible and its work belongs to (29.241). He then repeats the cycle of subsection 7 with the work at $T$ done in a cell: $q$ is taken in at $T_{\rm tr}$, the work $W$ is electrical, and $q-W$ is given out at $T$. The print has $q/(W-q)=T_{\rm tr}/T$ at this point, which would give $W=q\,(T_{\rm tr}+T)/T_{\rm tr}$. It states the correct final formula, and (29.259) is what the cycle gives.[^295-24]

He states the result as one about the electromotive force: that which a change can produce is equal to the heat of the change divided by the absolute transition temperature and multiplied by the difference of that temperature and the one in question. The word “force” here means work per unit of chemical change. For this electrical work he prints $A$; this book keeps $W$. Before he knew better, he says, the work on electricity equated it with the heat, $W=q$, as in Thomsen and recently in Berthelot. That was a serious objection to his result, and it vanished when he found that Ferdinand Braun had shown, by theory and by experiment, that electromotive force and heat of reaction are not the same. He prints three cases:[^295-25]

| Change | Heat $q$ | Electromotive force, as work $W$ |
|---|---|---|
| $2\,\mathrm{Ag}+\mathrm{Cl_2}$ | 117,500 | 97,000 |
| $2\,\mathrm{Cu}+\mathrm{Cl_2}$ | 131,600 | 99,200 |
| $2\,\mathrm{Ag}+\mathrm{Br_2}$ | 90,800 | 85,000 |

The differences between the two columns are the point of the table. Van 't Hoff takes the values from Braun's paper.[^295-26]

The sign and size of the electrical work in modern terms are these. Let $z$ be the number of moles of electrons passed for the change from 2 to 1, $\mathsf F$ the charge of one mole of electrons, and $\mathcal E$ the reversible electromotive force, counted positive when the cell delivers work while the change runs in that direction. Then, at constant temperature and pressure,

$$W_{\rm el}=z\mathsf F\mathcal E=-\Delta G=G_2-G_1. \tag{29.270}$$

One volt per mole of electrons is 23,060 cal. The sign of $\mathcal E$ changes where $W$ changes sign, at the transition point. A cell with current actually flowing delivers less than (29.270), because of the heat in its resistance and the departure of its electrodes from equilibrium.

He then draws the temperature coefficient from the line:

$$\frac{dW}{dT}=-\frac{q}{T_{\rm tr}}. \tag{29.271}$$

Removing $T_{\rm tr}$ with (29.241) gives $q/T_{\rm tr}=(q-W)/T$, so

$$\frac{dW}{dT}=\frac{W-q}{T}. \tag{29.272}$$

In his symbols the print has $(q-A)/T$, which has the opposite sign to (29.271); this book reads the sign from the line. Equation (29.272) is the relation (29.263). In cell variables it is

$$q=-\Delta H=z\mathsf F\left(\mathcal E-T\frac{\partial\mathcal E}{\partial T}\right), \tag{29.273}$$

which is the first law with the reversible heat of (27.424), in the signs of this section. He credits this expression to Helmholtz and says that Czapski's experiments confirmed it. His footnote there cites the Berlin Academy's reports for 1882, pages 22 and 825. An earlier footnote on the electrical argument gives page 823, which falls in a mathematical paper by Kronecker; the paper meant begins at 825.[^295-27]

Helmholtz had stated on that page the requirement for a test. To check the theorems, he wrote, the chemical change must be usable for exactly measurable and reversible work “in mindestens zwei verschiedenen Weisen” (“in at least two different ways”, this book's translation). He named a change of concentration of a solution, by evaporation and condensation of vapor and also by electrolysis, as the case where such a test was possible first. Helmholtz's paper gave van 't Hoff a result to use. Van 't Hoff cites the paper; this is no evidence that the two met.[^295-28]

#### 14. Two predictions from electromotive force

The last pages run the argument the other way: a measured electromotive force predicts an equilibrium.[^295-29]

For $2\,\mathrm{Ag}+\mathrm{Cu_2Cl_2}\rightleftarrows2\,\mathrm{AgCl}+2\,\mathrm{Cu}$ the table gives $q=131{,}600-117{,}500=14{,}100$ for forming the left side and, at about 273 K, $W=99{,}200-97{,}000=2200$. Then (29.241) solved for the transition temperature gives

$$T_{\rm tr}=\frac{qT}{q-W}=\frac{14{,}100\times273}{14{,}100-2200}=323.5\ \text{K}. \tag{29.274}$$

He prints 324, or 51 °C. The inference assumes $q$ constant from 273 to 324 K. He adds that a small change in the experimental data would have a rather large influence on the result. By this book's arithmetic, changing $W$ by 1000 either way moves the predicted temperature from 51 °C to 25 or to 80 °C. No uncertainties of the electromotive forces are given, and the calculation is an example of method rather than a measurement of a transition.

The second case uses the bromine row. Silver bromide in a vacuum must give off bromine until the vapor reaches a definite tension, however small. The work of forming the bromide from liquid bromine is 85,000 cal per molecular quantity of $\mathrm{Br_2}$, and the same work is that of moving bromine vapor from the tension of liquid bromine to the tension over the bromide:

$$W=2\,T\ln\frac{S_{\mathrm{Br}}}{S_{\mathrm{BrAg}}}. \tag{29.275}$$

At the boiling point of bromine, $T=273+58.6$, with $S_{\rm Br}=760$ mm, he finds $S_{\rm BrAg}=1.7\times10^{-53}$ mm. This book's arithmetic reproduces the number. Its two premises are visible: a work measured at ordinary temperature is used at 58.6 °C, and the exponent is proportional to the absolute size of $W$.[^295-30]

### Consequence

The work of a change is its affinity, measured in calories, and it has one value however reversibly it is taken: as water through a wall, as vapor under a piston, as the swelling of sulfur, or as current from a cell. Near a transition point it equals the heat times the fractional distance in absolute temperature from that point. The derivation needs equal heat capacities or else the integral (29.262). The tests available in 1884 were partial: one row of the sulfate table fixes the line, the other disagrees with it, and the sulfur agreement is weak evidence.

Each route had a reversible path already in hand. The vapor of a hydrate can be led from one tension to another under a piston. A cell can be run either way. For a substance dissolved in water the 1884 pages move only the water, through Pfeffer's wall, while the dissolved substance stays on one side. In the section on affinity the wall gives a force, and work is computed only for hydrates at constant tension. No step there computes the work of changing the concentration of a dissolved substance. The work of a change was found by giving a vapor a reversible path. Can a dissolved substance be given one?

## 29.6 Leipzig, Stockholm and Amsterdam, 1877–1887. A wall that passes water

### Situation

<figure id="fig29-15" class="fig gallery">
<a href="img/pfeffer-hornung-1880s.jpg"><img src="img/pfeffer-hornung-1880s.jpg" alt="Carte de visite from the studio of W. Hornung, Tübingen. Wikimedia Commons identifies the sitter as Wilhelm Pfeffer." width="1273" height="2000"></a>
<figcaption><strong>Fig. 29.15.</strong> Carte de visite from the studio of W. Hornung, Tübingen. Wikimedia Commons identifies the sitter as Wilhelm Pfeffer. <a href="https://commons.wikimedia.org/wiki/File:W_Hornung_-_88074_Wilhelm_Pfeffer_(vor_1884).jpg">Commons, File:W Hornung - 88074 Wilhelm Pfeffer (vor 1884).jpg</a></figcaption>
</figure>

The last section ended with a question: can a dissolved substance be given a reversible path? A gas has such a path: a piston under which the gas expands or is compressed, with the outside pressure held a hair away from its own. Sugar in water has no surface on which a piston could press. Stirred into more water it dilutes, and nothing that was done can be recovered as work. To treat a solution as a gas is treated, one needs a piston that stops the dissolved substance and lets the water pass.

Such walls existed in the laboratory. In 1877 the botanist Pfeffer published at Leipzig his *Osmotische Untersuchungen*, a study for the mechanics of the plant cell. His cell was a porous clay vessel carrying on its inner face a precipitated film of copper ferrocyanide, closed by glass pieces that led to a mercury manometer with trapped air. Set in water or in a weak copper solution and filled with a sugar solution, it took in water until the compressed air held the water back. The liquid inside was not sugar in pure water: to keep the film whole, Pfeffer added 0.1 percent potassium ferrocyanide inside and 0.09 percent copper nitrate outside, chosen to balance each other. §29.7 gives his estimate of the error of a reading.[^296-1]

Van 't Hoff took these cells and made of them an instrument of argument. Three prints carry the argument. A set of memoirs, which §29.3 quotes, were presented to the Royal Swedish Academy of Sciences in October 1885 and printed at Stockholm with the date 1886. An article appeared in the *Archives néerlandaises*, in a fascicle whose wrapper is dated 1885. A German paper followed in 1887 in the first volume of the *Zeitschrift für physikalische Chemie*, with simpler drawings and a more compact order. This section follows the Stockholm print for what was first argued, says where the German paper is clearer, and makes no claim about which of the first two was read first.[^296-2]


<figure id="fig29-16" class="fig gallery">
<a href="img/pfeffer-1877-title.jpg"><img src="img/pfeffer-1877-title.jpg" alt="Title page of Pfeffer’s Osmotische Untersuchungen, Leipzig, 1877." width="855" height="1351"></a>
<figcaption><strong>Fig. 29.16.</strong> Title page of Pfeffer’s <em>Osmotische Untersuchungen</em>, Leipzig, 1877. <a href="https://archive.org/details/b28095649">Internet Archive, b28095649</a></figcaption>
</figure>
### Work

#### 1. Two theorems about reversible cycles

<figure id="fig29-17" class="fig gallery">
<a href="img/svenska-1886-memoir-title.jpg"><img src="img/svenska-1886-memoir-title.jpg" alt="Title leaf of van ’t Hoff’s Stockholm memoir, printed in 1886." width="948" height="1292"></a>
<figcaption><strong>Fig. 29.17.</strong> Title leaf of van ’t Hoff’s Stockholm memoir, printed in 1886. <a href="https://archive.org/details/svenskavetenskap21kung2/page/n532/mode/1up">Internet Archive, svenskavetenskap21kung2, page 533</a></figcaption>
</figure>

The Stockholm memoir begins with two consequences of the laws of heat. Let a body be led through a closed series of reversible changes. Write $\Sigma F$ for the total work it does on its surroundings. If the temperature never changes, the print concludes

$$\Sigma F=0. \tag{29.301}$$

“Dans un cycle de transformations réversibles effectué à température constante la somme des travaux extérieurs est zéro” (“in a cycle of reversible changes carried out at constant temperature, the sum of the external works is zero”, this book's translation). The proof is two lines. The first law gives $\Sigma Q=J\,\Sigma F$, where $\Sigma Q$ is the heat taken in (in this section $Q$ is a heat) and $J$ converts work into heat units. For a reversible cycle $\Sigma(Q/T)=0$. With one temperature the second statement gives $\Sigma Q=0$, and then the first gives (29.301). If the cycle takes heat $Q_1$ at $T_1$ and gives heat at a lower $T_2$, the same two laws give

$$J\,\Sigma F=Q_1\,\frac{T_1-T_2}{T_1}. \tag{29.302}$$

Chapter 17 shows that a reversible engine with one reservoir gives no work (17.50), and Chapter 18 sets out the law of the quotients $Q/T$. Van 't Hoff writes $A$ for $J$, the heat in calorie units equal to one kilogram-force meter; the German paper takes $A=1/423$, the second memoir $1/423.55$. Equations (29.301) and (29.302) are all the thermodynamics that the historical arguments below use. Everything else is a statement about what the wall does and how dilute solutions behave.[^296-3]

#### 2. The wall and the reversible change

<figure id="fig29-18" class="fig gallery">
<a href="img/pfeffer-1877-fig1-p5.jpg"><img src="img/pfeffer-1877-fig1-p5.jpg" alt="Fig. 1 of Pfeffer’s book of 1877 (p. 5), about half natural size: the clay cell (z), the glass pieces (v and t) and the manometer (m)." width="1150" height="1885"></a>
<figcaption><strong>Fig. 29.18.</strong> Fig. 1 of Pfeffer’s book of 1877 (p. 5), about half natural size: the clay cell (z), the glass pieces (v and t) and the manometer (m). <a href="https://archive.org/details/b28095649">Internet Archive, b28095649</a></figcaption>
</figure>

The memoir names the instrument: “une paroi que nous appellerons sémi-perméable parce qu'elle laisse passer le dissolvant, soit l'eau, tandis qu'elle s'oppose au passage des corps dissous” (“a wall that we shall call semipermeable because it lets the solvent, that is water, pass, while it opposes the passage of dissolved bodies”, this book's translation). It adds that this filtration “n'est pas seulement une fiction” (“is not only a fiction”, this book's translation), since living protoplasm offers such walls and Traube and Pfeffer had reproduced the property in precipitated films. It then describes Pfeffer's preparation with a porous pot of the kind used in galvanic batteries: copper sulfate inside, potassium ferrocyanide outside, the two meeting in the wall; the pot is then washed, filled with a solution of 1 percent sugar, closed, and placed in water. Water enters, sugar does not leave, and the closed vessel develops a pressure that “a été trouvée à 50,5 Mm. de mercure pour la solution indiquée à 6°,8” (“was found to be 50,5 Mm. of mercury for the solution indicated at 6°,8”, this book's translation).[^296-4]

The figure 50,5 Mm. is quoted here as printed. It is ten times smaller than the pressure in Pfeffer's table, and §29.7 settles the units when it compares sugar with a gas.

The German paper of 1887 describes the converse preparation, a cell filled with ferrocyanide and stood in copper sulfate. It names the walls “halbdurchlässige Wände” (“semipermeable walls”, this book's translation) and says at once that they will be used widely in what follows, “auch da, wo die praktische Verwirklichung vielleicht noch aussteht” (“even where their practical realization is perhaps still lacking”, this book's translation). The paper's first figure shows only such a vessel in water, pressed outward from within. The wall in the proofs is an ideal one. It is assumed to pass the solvent freely and to hold back the solute completely. No real film is shown to do this exactly, and a proof that uses the wall is a proof about what such a wall would imply.[^296-5]

**Definition.** Let a solution in a vessel with such a wall stand in pure solvent at pressure $p_0$ and temperature $T$. When no more solvent passes on balance, let the pressure in the solution be $p_{\rm sol}$. The *osmotic pressure* is

$$\Pi=p_{\rm sol}-p_0. \tag{29.303}$$

It is the excess pressure needed to stop the net passage of solvent. Van 't Hoff writes $P$ for it.

Now close the vessel by a piston. “Voilà donc un changement de concentration réversible que l'on peut effectuer avec un corps dissous comme avec un gaz” (“here then is a reversible change of concentration that one can carry out with a dissolved body as with a gas”, this book's translation). If the piston is loaded with more than $\Pi$, solvent is pressed out through the wall and the solution concentrates. If it is loaded with less, solvent enters and the solution dilutes. The 1887 paper states the condition: the processes are reversible “falls nur der Kolbendruck dem Gegendruck, d. i. also bei Lösungen dem osmotischen Druck, gleichkommt” (“provided only that the piston pressure equals the counter-pressure, that is, for solutions, the osmotic pressure”, this book's translation).[^296-6]

**Why “equal pressure” means a limit (modern argument of this book).** A piston whose load equals $\Pi$ does not move. Motion needs a difference, and the reversible change is what remains when the difference goes to zero. Take as an assumption that the rate at which solvent crosses the wall is proportional to the pressure difference, that the solution is kept uniform, and that no other friction acts. With $P_{\rm ext}$ the excess of the piston load over $p_0$ and $\Lambda>0$ a constant of the wall,

$$\frac{dV}{dt}=\Lambda\,\bigl(\Pi(V)-P_{\rm ext}\bigr). \tag{29.304}$$

Expand from $V_1$ to $V_2>V_1$ with a constant small difference $\varepsilon=\Pi(V)-P_{\rm ext}>0$, so that $P_{\rm ext}$ is adjusted continually. The work delivered to the load is

$$W_\varepsilon=\int_{V_1}^{V_2}\bigl(\Pi-\varepsilon\bigr)\,dV=\int_{V_1}^{V_2}\Pi\,dV-\varepsilon\,(V_2-V_1), \tag{29.305}$$

and the time taken is $(V_2-V_1)/(\Lambda\varepsilon)$. As $\varepsilon\to0$ the work tends to $\int\Pi\,dV$ and the time grows without bound. The return path has $P_{\rm ext}=\Pi+\varepsilon$ and needs $\int\Pi\,dV+\varepsilon(V_2-V_1)$. The net loss over the round trip is $2\varepsilon(V_2-V_1)$, which also tends to zero. This is the sense in which the wall gives a reversible path. It needs $\Lambda>0$; a wall that passes nothing gives no path at all.

#### 3. The law of Boyle and the work of dilution

For a gas, at constant temperature, pressure is proportional to concentration. The memoir asserts the same for a dilute solution and offers a reason first. If the dissolved bodies are diluted enough, “chacune des particules dissoutes exercera sur le dissolvant une attraction égale indépendant des autres” (“each of the dissolved particles will exert on the solvent an equal attraction, independent of the others”, this book's translation), so the total attraction measured by the osmotic pressure is proportional to the number of particles in unit volume. The 1887 paper offers the same conclusion from two pictures, impacts of solute molecules on the wall or their attraction of water, and uses only the independence of the particles. A picture of this kind is a reason to expect the law. It is not a derivation: it does not show that independent particles give a pressure in the liquid proportional to their number.[^296-7]

The experimental support is a table of Pfeffer's measurements on cane sugar between 13°,5 and 16°,1. The 1887 paper prints the lower temperature as 13°·2, and the two cite different pages of Pfeffer's book. The ratios below are recomputed.

| Concentration $C$, percent | 1 | 2 | 2.74 | 4 | 6 |
|---|---:|---:|---:|---:|---:|
| Pressure $P$, mm of mercury | 535 | 1016 | 1518 | 2082 | 3075 |
| $P/C$ as printed, and recomputed | 535 | 508 | 554 | 521 | 513 |

The largest ratio is 1.09 times the smallest, with no steady trend. The memoir calls the constancy satisfactory and adds de Vries's comparison of isotonic solutions made with plant cells. That comparison belongs to the next section's test of the constant.[^296-8]

Grant the law for a fixed quantity of solute: at fixed temperature $\Pi V=\Pi_1V_1$ for every volume $V$, with $\Pi_1$ the pressure at the initial volume $V_1$. Then the reversible work of dilution follows:

$$W=\int_{V_1}^{V_2}\Pi\,dV=\Pi_1V_1\int_{V_1}^{V_2}\frac{dV}{V}=\Pi_1V_1\ln\frac{V_2}{V_1}=\Pi_1V_1\ln\frac{c_{\rm in}}{c_{\rm fin}}, \tag{29.306}$$

where $V_2$ is the final volume and $c_{\rm in},c_{\rm fin}$ are the initial and final concentrations, inversely proportional to the volumes. Van 't Hoff prints $P\,l.\,(V_2/V_1)$, with $P$ the pressure when the quantity occupies one cubic meter, $P_vV=P$. The factor in front is therefore the same $\Pi_1V_1$. The symbol $l.$ is the natural logarithm. This expression is used again and again in the memoirs.[^296-9]

#### 4. The law of Gay-Lussac

That pressure grows with absolute temperature is not something one would expect of a solution in advance. The memoir says so, and says that it can be derived from thermodynamics. The derivation is a narrow Carnot cycle run with the piston and wall.

**The historical cycle.** Start at volume $V$, temperature $T$, pressure $P$, the point $a$ on a diagram of pressure against volume. (i) Expand by $dV$ at constant $T$ to $b$, taking in heat $q_{ab}$. (ii) Expand further without heat to $c$, so that the temperature falls to $T-dT$. (iii) Compress at $T-dT$ to $d$. (iv) Compress without heat back to $a$. All four steps are slow, so the cycle is reversible. Its net work is the area $abcd$. To lowest order the figure is a parallelogram, and its area equals the base $dV$ measured along the volume axis times the vertical distance $af$ between the two isothermals at volume $V$. Here $AB$ is the base, of length $dV$, and $af$ is the height:

$$\Sigma F=af\cdot AB=\left(\frac{\partial P}{\partial T}\right)_V dT\;dV. \tag{29.307}$$

The corrections are of third order in $dT$ and $dV$, because each differs from the parallelogram by a change of slope times a product of two small lengths. Apply (29.302) with $T_1-T_2=dT$ and $q_{ab}=(\partial Q/\partial V)_T\,dV$, which gives $J\,(\partial P/\partial T)_V\,dT\,dV=(\partial Q/\partial V)_T\,dV\,dT/T$. After cancelling the common factor $dT\,dV$,

$$J\left(\frac{\partial P}{\partial T}\right)_V=\frac1T\left(\frac{\partial Q}{\partial V}\right)_T. \tag{29.308}$$

This is the memoir's equation (5), which §29.3 derives as (29.124). The Dutch article prints $P$ where $Q$ must stand on the right side.[^296-10]

**The premise that closes the argument.** So far nothing is special to dilute solutions. The next sentence supplies it. If the solution is so dilute that the dissolved particles do not act on one another, “le travail intérieur qui accompagne la dilution, dont il s'agit ici, devient négligeable aussi” (“the internal work that accompanies the dilution in question becomes negligible too”, this book's translation). All the heat taken in during the isothermal stroke then reappears as external work:

$$\left(\frac{\partial Q}{\partial V}\right)_T=J\,P. \tag{29.309}$$

The 1887 paper gives the reason in one clause: internal work is not done, “da es sich um eine so grosse Verdünnung handelt, dass die gelösten Moleküle keine Wirkung aufeinander ausüben” (“since the dilution is so great that the dissolved molecules exert no action on one another”, this book's translation). Combining (29.308) and (29.309),

$$\left(\frac{\partial P}{\partial T}\right)_V=\frac{P}{T},\qquad\text{so that at fixed }V,\quad \frac{P}{T}=\text{constant}. \tag{29.310}$$

The integration is $d\ln P=d\ln T$ along the line of constant volume.[^296-11]

**The gap.** The absence of internal work is a premise about the solution, not a theorem. It is the counterpart for solutions of the property that Joule's experiments suggested for gases, and it is taken here from the independence of the particles. The cycle proves that *if* dilution is accompanied by no internal work, *then* the pressure is proportional to $T$. It does not prove the premise.

**Modern proof with its assumptions.** The vessel is open to the solvent, so its contents are not a closed system. Let $n_2$ moles of solute be held in a volume $V$ of solution bounded by the ideal wall, the outer solvent staying at $p_0$ and $T$. Let $F$ be the Helmholtz energy of the contents, $n_1$ the amount of solvent inside, and $\mu_1^*(T,p_0)$ the chemical potential of the pure solvent. Define

$$\Omega=F+p_0V-n_1\,\mu_1^*(T,p_0). \tag{29.311}$$

At equilibrium the pressure inside is $p_0+\Pi$ and the solvent inside has chemical potential $\mu_1^*$. Since $dF=-S\,dT-(p_0+\Pi)\,dV+\mu_1^*\,dn_1$ and $d\mu_1^*=-S_1^*\,dT$ at fixed $p_0$, where $S_1^*$ is the molar entropy of pure solvent,

$$d\Omega=-(S-n_1S_1^*)\,dT-\Pi\,dV\equiv-S'\,dT-\Pi\,dV. \tag{29.312}$$

The terms in $dn_1$ cancel. Equality of the mixed second derivatives of $\Omega$ gives

$$\left(\frac{\partial S'}{\partial V}\right)_T=\left(\frac{\partial \Pi}{\partial T}\right)_V. \tag{29.313}$$

In a reversible isothermal stroke the heat taken in by the vessel and the solvent that crosses the wall together is $T\,dS'$, so (29.313) is (29.308) in units with $J=1$. Put $E'=\Omega+TS'$, the energy account of the same contents, with the solvent that enters charged at its pure enthalpy. Then

$$\left(\frac{\partial E'}{\partial V}\right)_T=T\left(\frac{\partial \Pi}{\partial T}\right)_V-\Pi. \tag{29.314}$$

The premise “no internal work of dilution” is exactly $(\partial E'/\partial V)_T=0$, and (29.314) then gives (29.310). The assumptions are: equilibrium; an ideal wall; a fixed amount of solute; differentiability of $\Omega$. No assumption about particles enters (29.314). The integral of (29.310) at each fixed concentration is

$$\Pi=T\,\phi\!\left(\frac{n_2}{V}\right), \tag{29.315}$$

with $\phi$ an unknown function. Joined with Boyle's law, $\phi(c_2)=\beta\,c_2$, this gives $\Pi=\beta\,c_2T$ for $c_2=n_2/V$. The constant $\beta$ may depend on the solute and on the solvent. Nothing so far fixes it.

#### 5. The test against Pfeffer's temperatures

<figure id="fig29-19" class="fig gallery">
<a href="img/pfeffer-1877-fig5-p22.jpg"><img src="img/pfeffer-1877-fig5-p22.jpg" alt="Fig. 5 of Pfeffer’s book of 1877 (p. 22): the glass vessel of liquid with the closed cell, its manometer and two thermometers." width="938" height="1536"></a>
<figcaption><strong>Fig. 29.19.</strong> Fig. 5 of Pfeffer’s book of 1877 (p. 22): the glass vessel of liquid with the closed cell, its manometer and two thermometers. <a href="https://archive.org/details/b28095649">Internet Archive, b28095649</a></figcaption>
</figure>

The memoir then compares (29.310) with experiment. Pfeffer had found without exception that the pressure rose with temperature, though, as van 't Hoff says, the experiments were not careful enough to fix the amount. He computes for each pair of runs the number $\theta_0$ (he writes $a$) in

$$\frac{P_1}{P_2}=\frac{\theta_0+\theta_{C1}}{\theta_0+\theta_{C2}},\qquad\text{so}\qquad \theta_0=\frac{P_1\theta_{C2}-P_2\theta_{C1}}{P_2-P_1}, \tag{29.316}$$

where $\theta_{C1},\theta_{C2}$ are the Celsius temperatures of the two runs. The law of Gay-Lussac requires $\theta_0=273$.

| Solution | $\theta_{C1}$ | $P_1$ (mm) | $\theta_{C2}$ | $P_2$ (mm) | $\theta_0$ printed | $\theta_0$ recomputed |
|---|---:|---:|---:|---:|---:|---:|
| cane sugar | 14.15 | 510 | 32 | 544 | 254 | 253.6 |
| cane sugar | 15.5 | 520.5 | 36 | 567 | 214 | 214.0 |
| sodium tartrate | 13.3 | 1431.6 | 36.6 | 1564 | 239 | 238.6 |
| sodium tartrate | 13.3 | 908 | 37.3 | 983 | 278 | 277.3 |

The print gives the means 234 for sugar, 259 for tartrate and 247 overall. The last entry is printed 278; the figures give 277.3. Pfeffer's summary table prints 14.2° where the memoir has 14°,15, and 52.0 cm at 15.5° where it has 520,5 mm. The memoir went back to the single runs in Pfeffer's appendix, which it cites. There 14°,15 and 51.0 cm are the means of runs at 13.5° (51.1 cm) and 14.8° (50.9 cm), and 15°,5 and 52.05 cm are the means of runs at 15.9° (52.1 cm) and 15.1° (52.0 cm). The summary table rounds them. The memoir calls the agreement of the mean, 247, with 273 “une coïncidence satisfaisante” (“a satisfactory coincidence”, this book's translation). The spread of $\theta_0$, from 214 to 278, is large. The data agree in order of magnitude with 273 and could not by themselves establish the law.[^296-12]

The 1887 paper turns the test around and predicts the colder reading from the warmer by $P_1=P_2\,(273+\theta_{C1})/(273+\theta_{C2})$. It prints 512, 529, 1443 and 907 mm against observed 510, 520.5, 1431.6 and 908 mm. The third prediction computes to 1446 mm with the printed temperature of 36°·6; 1443 mm is what the figures give for 37°·3, the temperature of the fourth run. With either number the difference from the observation is below 1.1 percent.[^296-13]

The 1887 paper keeps Soret's observation, already in the Stockholm memoir (p. 11), that a salt solution held warm at the top and cool at the bottom of a tube becomes more dilute where it is warm. It computes the warm concentration by setting the osmotic pressure $\propto cT$ equal at both ends. For copper sulfate that holds 17.332 percent at 20°, it prints a prediction of 14.3 percent at 80° (the figures give 14.39) against 14.03 found; for 29.867 percent it predicts 24.8 against 23.871. The paper adds that Soret's older experiments gave less favorable results, which in its view should not count for much because the observations are difficult. The arithmetic is $c_{80}=c_{20}\times293/353$. A tube with a temperature difference across it, however, is not in equilibrium: heat flows through it. No law used so far says that the osmotic pressure must be equal at both ends. This is an analogy with a gas, and it lies outside the proof.[^296-14]

#### 6. A dissolved gas. The first argument

The temperature law leaves the constant $\beta$ free. A gas that dissolves offers a way to fix it, because the same molecules can be had in two states. The first Stockholm memoir takes oxygen. Two vessels $A$ and $B$ hold oxygen gas above its saturated solution, at one temperature. A wall that passes oxygen only separates gas from solution; walls that pass water only separate the solution from pure water outside. Pistons on both sides let oxygen be taken out of solution in $A$, expanded as gas, and put into solution in $B$, then returned. Let $C'$ be the concentration in the gas and $C''$ in the saturated solution. The memoir writes the work of the solution with a factor $i$, to be found, so that $\Pi V=iRT$ for one molecular quantity, and finds from (29.301) that

$$RT\ln\frac{C'_A}{C'_B}+iRT\ln\frac{C''_B}{C''_A}=0,\qquad\text{hence}\qquad \frac{C'}{C''^{\,i}}=\text{constant}. \tag{29.317}$$

Where the print sets this last formula it places the two-stroke mark, its sign for the solution, in the numerator and raises the one-stroke mark, its sign for the gas, to the power $i$. That is the reverse of its own sentence, “le rapport entre la concentration du gaz et celle de la solution aqueuse munie de l'exponent $i$ est constante” (“the ratio between the concentration of the gas and that of the aqueous solution carrying the exponent $i$ is constant”, this book's translation). Equation (29.317) follows the sentence.

For a gas that obeys Henry's law, the dissolved concentration is proportional to the gas concentration: $C'/C''$ is constant. Comparison of the two statements gives $i=1$. The argument assumes that the solution obeys $\Pi V=iRT$ with the same constant $R$ as the gas. What it determines is the number $i$, not whether $R$ belongs there.[^296-15]

#### 7. The second argument: equality without assuming the constant

The second memoir does better. Its letters differ from those used elsewhere in this chapter: here $P$ is the pressure of the gas and $p$ the osmotic pressure of the solution, each when one molecular quantity of oxygen, 32 kg, occupies one cubic meter; $c$ is the gas concentration and $C$ the dissolved concentration. Boyle's law for both then gives pressures $Pc$ and $pC$. Two cylinders I and II are built alike. Each has two pistons and two walls: one passing oxygen but not water between gas and solution, one passing water but not oxygen between solution and pure water outside. Cylinder I holds gas at $c_i$ with its saturated solution at $C_i$; cylinder II holds $c_{ii}$ and $C_{ii}$. All four operations are reversible and at one temperature.[^296-16]

1. In II, raise both pistons so that 32 kg of oxygen leave the solution and become gas, with both concentrations unchanged. The gas piston moves through volume $1/c_{ii}$ against pressure $Pc_{ii}$ and delivers $P$. The solution piston moves through $1/C_{ii}$ with pressure $pC_{ii}$ and takes back $p$. The work is $P-p$.
2. Expand this gas from concentration $c_{ii}$ to $c_i$. By (29.306) the work is $P\ln(c_{ii}/c_i)$.
3. In I, lower both pistons and put the oxygen into solution. The work is $p-P$.
4. Bring the dissolved oxygen from concentration $C_i$ back to $C_{ii}$ with a piston and a water-passing wall. The work is $p\ln(C_i/C_{ii})$.

The state is restored, so by (29.301) the four works add to zero. The first and third cancel, and

$$P\ln\frac{c_{ii}}{c_i}+p\ln\frac{C_i}{C_{ii}}=0, \tag{29.318}$$

which the print writes as $c_{ii}^P/C_{ii}^p=c_i^P/C_i^p$, and hence $c^P/C^p=\text{constant}$. Now use Henry's law, $c/C=\text{constant}$. Choose two states with $c_{ii}/c_i=C_{ii}/C_i=r\neq1$. Then (29.318) reads $(P-p)\ln r=0$, so

$$P=p. \tag{29.319}$$

At equal concentration and temperature, the osmotic pressure of the dissolved gas equals the pressure of the gas. No value of a constant was assumed for the solution. The premises are: Boyle's law for gas and solution; Henry's law; two ideal walls; reversibility; and equation (29.301). The memoir draws the consequence that a gas which does not follow Henry's law, such as hydrogen chloride in water, has in solution an osmotic pressure different from its pressure as a gas, and suggests that the two departures have one origin.[^296-17]

#### 8. The 1887 version: six strokes

<figure id="fig29-20" class="fig gallery">
<a href="img/zpc-1887-p489-two-cylinders.jpg"><img src="img/zpc-1887-p489-two-cylinders.jpg" alt="Page 489 of the paper of 1887, with Fig. 4: the reversible cycle with two cylinders and semipermeable walls." width="788" height="1136"></a>
<figcaption><strong>Fig. 29.20.</strong> Page 489 of the paper of 1887, with Fig. 4: the reversible cycle with two cylinders and semipermeable walls. <a href="https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n494/mode/1up">Internet Archive, sim_zeitschrift_physikalische_chemie_1887_1, page 489</a></figcaption>
</figure>

The German paper gives the same proof as a single cycle of six works and a small change of volume. Its figure shows two double cylinders side by side; its letters are $v$ and $V$ for the volume that the unit weight of the gas and of the solute occupy on the left, $v+dv$ and $V+dV$ on the right, with $P$ for the gas and $p$ for the solution when the unit weight occupies unit volume. Henry's law says $v:V=(v+dv):(V+dV)$, which gives

$$\frac{dv}{v}=\frac{dV}{V}. \tag{29.320}$$

The print numbers the six works 1 to 6; call them $W_1$ to $W_6$. Pistons 1 and 2 on the left set the unit weight free from solution as gas. The gas is expanded from $v$ to $v+dv$, work $W_3$. Pistons 4 and 5 on the right put it into solution. The solution is compressed from $V+dV$ to $V$, work $W_6$. The sum is zero:

$$W_1+W_2+W_3+W_4+W_5+W_6=0. \tag{29.321}$$

Boyle's law gives $W_2=(P/v)\,v=P$ and $W_4=-P$, so these two cancel; likewise $W_1=-p$ and $W_5=+p$. There remains $W_3+W_6=0$, with $W_3=(P/v)\,dv$ and $W_6=-(p/V)\,dV$ to first order, and therefore

$$\frac{P}{v}\,dv=\frac{p}{V}\,dV. \tag{29.322}$$

With (29.320) this gives $P=p$, “was zu beweisen war” (“which was to be proved”, this book's translation). The first-order works can be replaced by the exact logarithms $P\ln\bigl((v+dv)/v\bigr)$ and $p\ln\bigl((V+dV)/V\bigr)$, and the two logarithms are equal by Henry's law, so nothing is lost. Where the print says that the expansion gives the gas the concentration found in the “linken” (“left”, this book's translation) vessel, the right vessel is meant.[^296-18]

The paper states the result carefully: if Henry's law holds, the osmotic pressure in solution equals the pressure as a gas, “wenigstens bei derselben Temperatur und Konzentration” (“at least at the same temperature and concentration”, this book's translation). It then extends Avogadro's rule, which Chapter 10 follows from its start: equal volumes of the most different solutions, at the same osmotic pressure and temperature, contain equal numbers of molecules. The extension from dissolved gases to all dilute solutes is a further step, which the Henry cycle cannot take for sugar, a substance with no vapor that can be measured in equilibrium with its solution.[^296-19]


<figure id="fig29-21" class="fig drawn">
<a href="fig/two-cylinders.svg"><img src="fig/two-cylinders.svg" alt="Scheme of the reversible cycle with two cylinders, and a pressure–volume plot in which the gas work and the solution work are two equal areas." width="600" height="800"></a>
<figcaption><strong>Fig. 29.21.</strong> Modern reconstruction of the two-cylinder cycle. Gas and solution at two concentrations in Henry’s ratio. Releasing and redissolving at fixed concentration cancel; the gas expansion and the removal of water must then give equal work, so pressure times volume is the same for the gas and for the dissolved gas, and both lie on one curve. Illustrative values: expansion factor 2, solution volume 2.5 times the gas volume. </figcaption>
</figure>
#### 9. The modern derivation from the solvent

**Assumptions.** (A1) Equilibrium at uniform temperature $T$, with the solution uniform. (A2) An ideal wall, passing solvent (component 1) and no solute (component 2). (A3) No external field, and surface effects neglected. (A4) The solution has a Gibbs energy with continuous second derivatives in $p$ and in the amounts.

**The condition of equilibrium.** Let $dn_1$ moles of solvent pass from the outer liquid into the solution, with the pressures on the two sides held by their pistons. The total Gibbs energy of the two sides changes by $\bigl(\mu_1^{\rm sol}-\mu_1^*\bigr)\,dn_1$. It must not decrease for either sign of $dn_1$, so the two potentials are equal. As in Chapter 27 for substances that can cross between phases, with $x$ the mole fraction of the solute,

$$\mu_1\bigl(T,p_0+\Pi,x\bigr)=\mu_1^*\bigl(T,p_0\bigr). \tag{29.323}$$

Only the potential of the substance that can cross appears. The solute, held by the wall, has no such condition.

**The pressure dependence.** From $dG=-S\,dT+V\,dp+\mu_1\,dn_1+\mu_2\,dn_2$, equality of mixed derivatives gives

$$\left(\frac{\partial\mu_1}{\partial p}\right)_{T,x}=\left(\frac{\partial V}{\partial n_1}\right)_{T,p,n_2}=\bar V_1, \tag{29.324}$$

the partial molar volume of the solvent. Define the solvent activity $a_1$ by $\mu_1(T,p_0,x)=\mu_1^*(T,p_0)+RT\ln a_1$. Integrate (29.324) from $p_0$ to $p_0+\Pi$ and use (29.323):

$$RT\ln a_1+\int_0^{\Pi}\bar V_1(T,p_0+u,x)\,du=0. \tag{29.325}$$

This relation is exact under A1 to A4. It contains no assumption of dilution. Since $a_1<1$ for a solution and $\bar V_1>0$, $\Pi$ is positive. If $\bar V_1$ is taken independent of pressure,

$$\Pi=-\frac{RT}{\bar V_1}\ln a_1. \tag{29.326}$$

**The ideal solution.** Suppose further that $a_1=1-x$ at all compositions of interest. Then

$$\Pi=-\frac{RT}{\bar V_1}\ln(1-x)=\frac{RT}{\bar V_1}\left(x+\frac{x^2}{2}+\frac{x^3}{3}+\cdots\right). \tag{29.327}$$

The logarithm is what the isothermal argument does not show: the straight proportionality to $x$ is its first term.

**The general dilute solution.** The activity of the solvent cannot be chosen freely, because the Gibbs–Duhem relation of Chapter 27 ties it to that of the solute. At fixed $T$ and $p$,

$$(1-x)\,d\ln a_1+x\,d\ln a_2=0. \tag{29.328}$$

Suppose (A5) that the solute activity near $x=0$ has the form $a_2=k_{\rm H}\,x\,e^{f(x)}$ with $k_{\rm H}$ a constant, $f(0)=0$ and $f$ twice continuously differentiable. Then $d\ln a_2=(1/x+f'(x))\,dx$, and (29.328) gives

$$d\ln a_1=-\frac{dx}{1-x}-\frac{x\,f'(x)}{1-x}\,dx. \tag{29.329}$$

Integrating from $0$, where $a_1=1$, and expanding $f'(x)=f'(0)+O(x)$ and $1/(1-x)=1+x+O(x^2)$,

$$\ln a_1=\ln(1-x)-\int_0^x\frac{y\,f'(y)}{1-y}\,dy=-x-\bigl(1+f'(0)\bigr)\frac{x^2}{2}+O(x^3). \tag{29.330}$$

With (29.326),

$$\Pi=\frac{RT}{\bar V_1}\left[x+\bigl(1+f'(0)\bigr)\frac{x^2}{2}+O(x^3)\right]. \tag{29.331}$$

The leading term has the constant $R$ of the gas law and no factor that depends on the solute. Its origin is A5: the solute activity is proportional to $x$ at high dilution.

**From mole fraction to concentration.** For one mole of solution in total, $V=(1-x)\bar V_1+x\bar V_2$, so $c_2=x/V$. Let $V_1^*$ be the molar volume of the pure solvent and $\bar V_2^\infty$ the partial molar volume of the solute at infinite dilution, and put $\rho=\bar V_2^\infty/V_1^*$. Then $\bar V_1=V_1^*+O(x^2)$, since the partial volumes obey the same Gibbs–Duhem relation, and $c_2=(x/V_1^*)\,[1+(1-\rho)x+O(x^2)]$. Dividing (29.331) by $c_2RT$,

$$\frac{\Pi}{c_2RT}=1+\left(\rho+\frac{f'(0)-1}{2}\right)x+O(x^2)\;\longrightarrow\;1. \tag{29.332}$$

This is van 't Hoff's law as a limit, with its error of order $x$ stated. Equation (29.332) is this book's derivation.

**The size of the neglected terms.** For 1 g of cane sugar in 100 g of water, with molar masses 342.3 and 18.015 g/mol, $x=5.3\times10^{-4}$. If one assumes $\rho=12$, a sugar molecule taking about twelve times the volume of a water molecule, and $f'(0)=0$, the correction in (29.332) is 0.6 percent. The dependence of $\bar V_1$ on pressure changes (29.326) by about $\tfrac12\kappa_T\Pi$, with $\kappa_T\approx4.5\times10^{-10}\ {\rm Pa^{-1}}$ the compressibility of water: at $\Pi$ near 0.67 atm this is $2\times10^{-5}$. Both are smaller than the differences between Pfeffer's cells.[^296-20]

**Where Henry's law went.** For a volatile solute in equilibrium with its gas, $\mu_2$ in solution equals $\mu_2$ in the gas, $\mu_2^\circ+RT\ln(p/p^\circ)$. If $p=k_{\rm P}x$ with a constant $k_{\rm P}$, then $\mu_2={\rm const}+RT\ln x$ and A5 holds with $f=0$, with the same $R$ as in the gas. The Henry cycle of 1885 and 1887 is this statement read through pistons. For a solute with no measurable vapor, A5 is an independent premise, to be tested.

**Where the two temperature premises meet.** Differentiate $\Pi/T=-R\ln a_1/\bar V_1$ at fixed $x$. The thermodynamic relation $(\partial\ln a_1/\partial T)_{p,x}=-(\bar H_1-H_1^*)/(RT^2)$, with $\bar H_1$ the partial molar enthalpy of the solvent and $H_1^*$ that of the pure liquid, gives

$$\left(\frac{\partial(\Pi/T)}{\partial T}\right)_x=\frac{\bar H_1-H_1^*}{T^2\,\bar V_1}-\frac{\Pi}{T}\,\alpha_1,\qquad \alpha_1=\left(\frac{\partial\ln\bar V_1}{\partial T}\right)_p. \tag{29.333}$$

The first term vanishes when dilution takes no heat, which is the modern form of the premise of no internal work. Under A5 it is of order $x^2$, one order smaller than $\Pi$. The second term is the thermal expansion of the solvent. It appears because (29.333) holds the composition fixed, while van 't Hoff's cycle holds the volume of solution fixed for a fixed amount of solute. As the solvent expands, some of it must leave through the wall, $c_2$ stays fixed and $x$ changes. At leading order $\Pi=c_2RT$ at fixed $c_2$ is exactly proportional to $T$, while $\Pi=RTx/V_1^*$ at fixed $x$ is not.

#### 10. What is and is not established

The wall gives a reversible path (29.304), (29.305). The law of Boyle gives the work of dilution (29.306). The cycle gives the temperature law on the premise of no internal work (29.308)–(29.310), and the modern identity (29.314) shows that premise to be the only addition needed. None of this fixes the constant for a given solute. The Henry cycle fixes it for a dissolved gas: it is the gas constant. The solvent derivation fixes it for every solute whose activity is proportional to its mole fraction at high dilution, and says that the law is a limit with a correction of order $x$. Whether sugar is such a solute, and whether its osmotic pressure has the value that the gas law gives, is a question for measurement.

### Consequence

A film of copper ferrocyanide, made for the study of plant cells, gave the dissolved state a piston. With it the memoirs carried into solutions the two tools that the earlier sections used for chemical change: the reversible isothermal work and the cycle between two temperatures. What the arguments share is the wall, not any picture of molecules. They assume that such a wall can be had, that dilution of a dilute solution takes no internal work, and, for the gas, that Henry's law holds.

The pressures agree in form and, for a dissolved gas, in value. What is the value for sugar?

## 29.7 Amsterdam, 1885–1887. One constant for gases and sugar

### Situation

The wall of §29.6 gives two results that do not depend on the chemistry of the dissolved body. Provided that no internal work is done when the solution is diluted, the pressure on the wall at fixed volume is proportional to the absolute temperature. And for a dissolved gas that obeys Henry's law it equals the gas pressure at equal concentration. Neither result says what the pressure of a sugar solution is. Sugar has no vapor that could be measured against its solution. The value of the constant for a body that does not evaporate has to come from experiment.

Van 't Hoff had three kinds of experiment in other people's print. Pfeffer had measured the pressure of sugar solutions behind a membrane (1877). Raoult had measured how a dissolved body lowers the vapor pressure and the freezing point of a solvent. Hugo de Vries had compared solutions by their action on living plant cells. With two of the three, a document shows a personal tie. De Vries was van 't Hoff's colleague in Amsterdam. In a lecture given in Berlin in December 1893, van 't Hoff recalled that he came out of the laboratory with his question, met de Vries and his wife, and that de Vries, who was then busy with osmotic experiments, “machte mich mit Pfeffer's Bestimmungen bekannt” (“made me acquainted with Pfeffer's determinations”, this book's translation). Of Raoult he said in 1902 that he had not been personally acquainted with him and had “only occasionally corresponded with him”. That statement gives no date for a letter. No tie with Pfeffer was found. What van 't Hoff did with the published numbers was to convert, to average, and to compare.[^297-1]

The comparisons stand in the three printings of §29.6. The volume of the *Archives néerlandaises* has 1886 on its title page. The German paper is dated Amsterdam, September 1887, and was issued on 21 October 1887.[^297-2] Raoult's notes on vapor pressures were read on 6 December 1886 and 23 May 1887, after the Stockholm memoirs were presented on 14 October 1885 and after the year 1885 that the wrapper of the *Archives* issue carries. The French texts do not use them; the German paper does.

### Work

#### 1. The constant from a gas

The amount of substance in these texts is Horstmann's *Kilogrammmolekül*: the molecular weight in kilograms. For hydrogen it is 2 kg. A pressure is counted in kilogram-force per square meter, so that a pressure times a volume is a work in kilogram-force meters. For one kilogram-molecule of an ideal gas,

$$\Pi V=R_{\rm h}T. \tag{29.361}$$

Here $\Pi$ stands for the gas pressure and, further down, for the osmotic pressure; van 't Hoff prints $P$ for both. One atmosphere is 10333 kgf/m², the zero of the Celsius scale is $T=273$, and a density $\rho$ of hydrogen in kg/m³ (numerically equal to grams per liter) gives the volume of 2 kg:

$$V=\frac{2}{\rho},\qquad R_{\rm h}=\frac{10333\,(2/\rho)}{273}. \tag{29.362}$$

The German paper prints the inputs in one line: “$P=10333,\ V=2/0{\cdot}08956,\ T=273,\ R=845{\cdot}05$”. The texts print two densities. The French article and the first Stockholm memoir give 0.08958 where they calibrate; the German paper and the second Stockholm memoir use 0.08956. Only 0.08958 reproduces all the quoted digits:

$$\rho=0.08958:\ R_{\rm h}=845.0506;\qquad \rho=0.08956:\ R_{\rm h}=845.24. \tag{29.363}$$

This book therefore reads 845.05 as computed from 0.08958.[^297-3] The two densities differ by 2 parts in 9000, or 0.022 percent. The difference does not touch any comparison below. No source for either density is named in the passages cited here, and no uncertainty is given for it. This step is a conversion of a known gas law into a unit of amount; it is not a measurement by van 't Hoff.

In modern units, with $1\,{\rm kgf}=9.80665$ N, and with the kilogram-molecule equal to 1000 mol,

$$R=\frac{845.05\times 9.80665}{1000}=8.2871096\ {\rm J}\,{\rm mol}^{-1}{\rm K}^{-1}, \tag{29.364}$$

which is 0.3 percent below the present value 8.3145.[^297-4] The difference from a modern constant is not an uncertainty of his number.

Van 't Hoff also writes the law in heat units. With $J$ the number of kilocalories in one kgf m (he prints $A$),

$$JR_{\rm h}=\frac{845.05}{423}=1.997754,\qquad \frac{845.05}{423.55}=1.995160,\qquad J\,\Pi V\simeq 2T. \tag{29.365}$$

The first value of $J$ is used in the German paper, the second in the French texts. The German paper says of $AR=2$: “genau genommen etwa ein Tausendstel weniger” (“strictly about one thousandth less”, this book's translation). The computed shortfall is 0.11 percent.[^297-5]

For a dissolved body the law is written with a factor:

$$\Pi V=i\,R_{\rm h}T. \tag{29.366}$$

Already the first printings have it. They describe $i$ as “une valeur peu différente de l'unité et dépendant du cas que l'on considère” (“a value little different from unity and depending on the case considered”, this book's translation).[^297-6] For each substance, $i$ is to be found. The rest of this section concerns substances for which it comes out near 1.

#### 2. What Pfeffer measured

<figure id="fig29-22" class="fig gallery">
<a href="img/pfeffer-1877-sugar-table-tab12.jpg"><img src="img/pfeffer-1877-sugar-table-tab12.jpg" alt="Pfeffer’s Table 12 (p. 85), trials with a 1 percent cane sugar solution. The pencil notes are a later reader’s." width="813" height="1331"></a>
<figcaption><strong>Fig. 29.22.</strong> Pfeffer’s Table 12 (p. 85), trials with a 1 percent cane sugar solution. The pencil notes are a later reader’s. <a href="https://archive.org/details/b28095649">Internet Archive, b28095649</a></figcaption>
</figure>

**Apparatus and measurement equation.** The cell is that of §29.6, with mercury in the manometer shutting off a volume of air. Pfeffer reduced the trapped air volume $v$ at filling to the reference state, then used Boyle's law on the final volume $V_{\rm f}$:

$$v^0=v\,\frac{h_{\rm b}\pm h_{\rm d}-h_{\rm c}}{1+\alpha\theta_C},\qquad D=\frac{v^0}{V_{\rm f}}\,(1\pm\alpha\theta_C'),\qquad O=D-S. \tag{29.367}$$

Here $h_{\rm b}$ is the barometer height, $h_{\rm d}$ the difference of the mercury levels, $h_{\rm c}$ the capillary depression, $\theta_C$ and $\theta_C'$ the Celsius temperatures at the two readings, $\alpha$ the expansion coefficient of air, $S$ the sum of the barometer, level and capillary terms and the head of the outer liquid at the end, and $O$ the osmotic head in centimeters of mercury.[^297-7]

**Data.** The table of 1 percent cane sugar has three cells, called a, b and c. Its Celsius temperatures and heads are:

| Cell | $\theta_C$ | Head, cm Hg |
|---|---:|---:|
| a | 14.2 | 51.0 |
| a | 32.0 | 54.4 |
| b | 6.8 | 50.5 |
| b | 13.7 | 52.5 |
| b | 22.0 | 54.8 |
| c | 15.5 | 52.0 |
| c | 36.0 | 56.7 |

The entries at 14.2, 13.7 and 15.5 degrees are Pfeffer's means of two or three runs.[^297-8]

**What was in the cell.** §29.6 gives the two salts that Pfeffer added to keep the membrane whole. He tested a 1 percent sugar solution with and without these additions and found 49.8 and 48.9 cm.[^297-9]

**Inference.** Pfeffer drew no law of temperature from the table. He wrote that the head “steigt … ein wenig mit der Temperatur” (“rises … a little with temperature”, this book's translation).[^297-8] Within each cell the ratio of the two extreme heads is 1.067 (a), 1.085 (b) and 1.090 (c), while the ratios of the absolute temperatures are 1.062, 1.054 and 1.071. The excess of the pressure ratio over the temperature ratio is 0.4, 2.9 and 1.8 percent. Repeat runs in one cell near one temperature differ by up to 1.1 percent, so the table shows an excess over proportionality to $T$ in cells b and c that is larger than that spread, and none in cell a. §29.6 gives van 't Hoff's test of these runs against the law of temperature.

**Uncertainty.** Pfeffer gave one. Reading, temperature changes and the setting of the mercury together were at most 0.4 mm of thread, which at an excess pressure of one atmosphere makes “einen Fehler von etwa 3 Millim.” (“an error of about 3 mm”, this book's translation), and nearly 8 mm at four atmospheres. For heads of 505 to 567 mm, 3 mm is 0.6 to 0.5 percent. This bound covers reading and temperature. It does not cover differences between cells. Three runs in one cell near 14 to 15 degrees gave 53.8, 53.2 and 53.5 cm, a standard error of the mean of 0.17 cm (a modern estimate from the reported values). Another cell gave 47.2 cm for a 1 percent solution. The ratio 53.5 to 47.2 is 1.13 and the difference is 63 mm, about twenty times the stated reading bound. Pfeffer warned that results from different cells are comparable only among themselves unless they are reduced to a common unit.[^297-10]

#### 3. What van 't Hoff did with the sugar numbers

He divided each head by 76 to get atmospheres, put the seven rows in order of temperature, and merged the three cells into one column. Beside it he set a computed column: the pressure that a gas would have at the same molecular concentration. He took the solution of one part of sugar to 100 parts of water, so that 1 g of sugar lies in about 100.6 cm³ of solution. With 342 for the molecular weight of cane sugar, the gas must contain $2/342$ g of hydrogen in 100.6 cm³:

$$\begin{aligned}\frac{2/342}{0.1006\ {\rm l}}&=0.0581\ {\rm g/l},\qquad \frac{0.0581}{0.08956}=0.649\ {\rm atm\ at\ }0^\circ,\\ \Pi_{\rm gas}&=0.649\,(1+0.00367\,\theta_C)\ {\rm atm}.\end{aligned} \tag{29.368}$$

The printed table, with the relative difference computed for this book:

$$r=\frac{\Pi_{\rm Pfeffer}-\Pi_{\rm gas}}{\Pi_{\rm gas}}. \tag{29.369}$$

| $\theta_C$ | Pfeffer/76, atm | Gas column, atm | $r$ |
|---:|---:|---:|---:|
| 6.8 | 0.664 | 0.665 | −0.2 % |
| 13.7 | 0.691 | 0.681 | +1.5 % |
| 14.2 | 0.671 | 0.682 | −1.6 % |
| 15.5 | 0.684 | 0.686 | −0.3 % |
| 22 | 0.721 | 0.701 | +2.9 % |
| 32 | 0.716 | 0.725 | −1.2 % |
| 36 | 0.746 | 0.735 | +1.5 % |

The printed gas entries at 13.7 and 14.2 degrees are one unit in the last digit off the arithmetic, which gives 0.6816 and 0.6828.[^297-11] His verdict follows the table: “Der direkt ermittelte osmotische Druck einer Zuckerlösung ist also bei derselben Temperatur vollkommen der Spannkraft eines Gases gleich, das ebensoviele Moleküle enthält als Zuckermoleküle im selben Volum der Lösung vorhanden sind.” (“The directly determined osmotic pressure of a sugar solution is thus, at the same temperature, completely equal to the pressure of a gas that contains as many molecules as there are sugar molecules in the same volume of the solution”, this book's translation.)

**The first row.** §29.6 quotes 50,5 mm of mercury from the Stockholm memoir. The German paper also says in its description of the experiments that the pressure at 6.8 degrees was 50.5 mm of mercury, about one fifteenth of an atmosphere. The table needs 505 mm, since $505/760=0.664$ and $50.5/760=0.066$. Pfeffer's table prints 50.5 *centimeters*, which is 505 mm. This book reads 505 mm throughout and regards the millimeter figure as a slip of units.[^297-12]

**What “1 per cent” meant.** Pfeffer reckons a solution made “nach Gewichtsprocenten” (“by weight per cent”, this book's translation) with its content in units of weight of the solution. This book reads this as grams of sugar per 100 g of solution, not per 100 g of water. It is an inference from one passage; no recipe for the sugar series that settles it was found. If the reading is right, 100 g of solution holds 99 g of water, and 1 g of sugar lies in about 99.6 cm³ instead of 100.6. The gas column then rises by the factor

$$\frac{100.6}{99.6}=1.0100, \tag{29.370}$$

that is, by 1.0 percent. The seven differences become −1.1, +0.5, −2.6, −1.3, +1.8, −2.2 and +0.5 percent, in the order of the table. Each keeps its sign. The range moves from −1.6 to +2.9 percent to −2.6 to +1.8 percent, and the mean from +0.4 to −0.6 percent.[^297-13]

**What the table supports.** For these seven runs, the measured pressure and the gas value differ by −1.6 to +2.9 percent. The agreement is not an uncertainty; it is a difference between a measurement and a computation. The differences lie inside the 13 percent between two of Pfeffer's cells, so the table by itself cannot test the constant to better than that spread unless one assumes that the three cells used behave alike. Van 't Hoff gives no uncertainty for either column.


<figure id="fig29-23" class="fig drawn">
<a href="fig/pfeffer-sugar.svg"><img src="fig/pfeffer-sugar.svg" alt="Pfeffer’s seven osmotic pressures of 1 percent cane sugar solution against temperature, beside the gas-law line." width="600" height="487"></a>
<figcaption><strong>Fig. 29.23.</strong> Modern reconstruction. Pfeffer’s seven readings (cm of mercury divided by 76) and the gas-law line for the same number of molecules, computed from 1 g sugar in 100.6 cm³ and hydrogen at 0.08956 g per liter. No uncertainties are known. </figcaption>
</figure>
#### 4. The table of $i$ in the French texts

The French article of the *Archives néerlandaises* does the same comparison in the form of $i$. It takes the specific weight of the solution as 1, so that 101 kg of solution occupies 0.101 m³ and one kilogram-molecule of sugar (342 kg) lies in $V=342\times101/1000=34.54$ m³. With $p$ here the head in millimeters of mercury, not a vapor pressure, the pressure in kgf/m² is $13.6\,p$. Then from (29.366)

$$i=\frac{\Pi V}{845\,T}=\frac{0.556\,p}{273+\theta_C}. \tag{29.371}$$

The seven printed pairs $(\theta_C,p)$ and values of $i$ are (6.8, 505, 1), (13.7, 525, 1.01), (14.2, 510, 0.99), (15.5, 520, 1), (22, 548, 1.03), (32, 544, 0.99) and (36, 567, 1.02). The second row does not reproduce: $0.556\times525/286.7=1.018$, which rounds to 1.02.[^297-14] The text concludes: “Il en résulte que pour le sucre de canne la valeur de $i$ est égale à l'unité.” (“It follows that for cane sugar the value of $i$ is equal to unity”, this book's translation.)[^297-14]

Note the two volumes. The French calculation uses 34.54 m³ and the German one $342\times100.6/1000=34.41$ m³. They differ by 0.4 percent, because one assumes unit specific weight and the other takes the measured volume of the solution. Neither text states an uncertainty.

Pfeffer measured heads of mercury in three cells. Van 't Hoff changed units, assumed a density, chose a molecular weight, and computed a ratio. The conclusion $i=1$ for sugar belongs to him.

#### 5. From sugar to other substances

<figure id="fig29-24" class="fig gallery">
<a href="img/devries-schwartze-portrait.jpg"><img src="img/devries-schwartze-portrait.jpg" alt="Hugo de Vries, oil painting by Thérèse Schwartze. The second year in the painted inscription, 1918, is not a year of death." width="1829" height="1590"></a>
<figcaption><strong>Fig. 29.24.</strong> Hugo de Vries, oil painting by Thérèse Schwartze. The second year in the painted inscription, 1918, is not a year of death. <a href="https://commons.wikimedia.org/wiki/File:Hugo_de_Vries_(1848-1935),_by_Th%C3%A9r%C3%A8se_Schwartze_(1851-1918).jpg">Commons, File:Hugo de Vries (1848-1935), by Thérèse Schwartze (1851-1918).jpg</a></figcaption>
</figure>

**Apparatus and measurement equation.** De Vries used living cells as the indicator. Strips of tissue lay in graded solutions, and under the microscope he scored plasmolysis, the pulling away of the cell contents from the wall. He found the limit concentration for a substance and, in the same plant, for potassium nitrate. He then defined

$$c_{\rm iso}=3\times\frac{C_{\rm KNO_3}}{C_{\rm substance}}. \tag{29.372}$$

The number 3 is a convention: “Wir setzen also die Anziehung eines Molecüles Kalisalpeters zum Wasser in verdünnter Lösung = 3” (“We therefore set the attraction of one molecule of saltpeter for water in dilute solution equal to 3”, this book's translation). No pressure is measured; the numbers are ratios.[^297-15]

**Data.** For cane sugar three runs gave the ratios 0.591, 0.595 and 0.619, mean 0.602, hence a coefficient 1.81. A second method, watching protoplasts grow or shrink on transfer from nitrate to sugar, gave 1.95. De Vries took the mean, 1.88. His summary table also gives invert sugar 1.88, malic acid 1.98, tartaric and citric acid 2.02, magnesium malate 1.88 and magnesium sulfate 1.96.[^297-16]

**Inference.** At a single temperature, two isotonic solutions have equal osmotic pressure in the ideal reading, so $i_1C_1=i_2C_2$. Taking cane sugar as $i=1$,

$$i_{\rm substance}=\frac{c_{\rm iso}({\rm substance})}{c_{\rm iso}({\rm sucrose})}. \tag{29.373}$$

The French article states the rule with 2: cane sugar's pressure “a été exprimée par 2” (“has been expressed by 2”, this book's translation), and $i$ is half the isotonic coefficient.[^297-17] The value 2 is de Vries's rounded value for this group of bodies; his measured mean for sugar is 1.88. The two divisors differ at the level of several percent:

| Substance | $c_{\rm iso}/1.88$ | $c_{\rm iso}/2$ |
|---|---:|---:|
| invert sugar, Mg malate | 1.000 | 0.940 |
| malic acid | 1.053 | 0.990 |
| tartaric, citric acid | 1.074 | 1.010 |
| magnesium sulfate | 1.043 | 0.980 |

The same article's own table, four pages later, does not follow the stated rule. It gives $i$ from the isotonic coefficient as 1 for cane sugar, invert sugar and magnesium malate, 1.05 for malic acid, 1.07 for tartaric and citric acid, and 1.04 for magnesium sulfate. These are the quotients by 1.88, not by 2. Its second column, from the freezing point, gives for the same seven bodies 1, 1.04, 1.04, 1, 1.05, 1.04 and 1.04 in the order cane sugar, invert sugar, magnesium malate, malic, tartaric, citric and magnesium sulfate.[^297-18] So the text says one half and the numbers are formed with the measured sugar value.

**Uncertainty.** De Vries gives one for cane sugar. He writes that observation errors of at least half the difference of his two numbers are possible, and adds: “Thatsächlich halte ich die möglichen Beobachtungsfehler hier für noch etwas grösser.” (“In fact I hold the possible observation errors here to be somewhat larger still”, this book's translation.) Half the difference of 1.81 and 1.95 is 0.07. The scatter of the three plasmolytic runs alone gives a standard error of 0.03 in the coefficient (a modern estimate from the reported values); it does not include the difference between the methods. No error figure for the other substances was found.

In the German paper van 't Hoff gives no numbers. He writes that the relation can be extended from cane sugar to other dissolved bodies, “die, nach de Vries' physiologischen Untersuchungen bei gleichem Molekülgehalt der Lösungen denselben osmotischen Druck zeigen” (“which, according to de Vries' physiological investigations, show the same osmotic pressure at equal molecular content of the solutions”, this book's translation).[^297-19] The list is invert sugar, malic, tartaric and citric acid, and magnesium malate and sulfate. In the plasmolytic values the claim holds within about 7 percent against the measured sugar value, or about 6 percent against the rounded value 2. De Vries's table has a second column, from tissue tension, with sugar 1.84, magnesium malate 1.63 and magnesium sulfate 1.78. There the two magnesium salts lie 11 and 3 percent below sugar.

#### 6. The vapor pressure: the historical cycles

**A general step.** The German paper first states that solutions of one solvent that are isotonic have the same maximum vapor pressure. It gives a cycle at constant temperature. Take a little solvent from one solution into the other as vapor, by piston and cylinder. If the vapor pressures are equal, this transfer needs no net work. Return the solvent through a wall that passes it alone. The total work of a reversible isothermal cycle is zero, so the return must also need no work, which requires equal osmotic pressures. With $\Delta V$ the volume of solvent moved,

$$W=(\Pi_1-\Pi_2)\,\Delta V=0\quad\Longrightarrow\quad \Pi_1=\Pi_2. \tag{29.374}$$

**The gap.** The printed argument begins from equal vapor pressure and concludes isotony. The statement it announces runs the other way. The converse follows from the same cycle run backwards: equal osmotic pressures make the membrane stroke work-free, so the vapor compression must cost nothing, which in an ideal vapor means equal vapor pressures.[^297-20] The argument also assumes that the solute does not evaporate.

**The first route (1885 and 1886).** The French article takes a solution of 1 part of solute to 100 parts of water. It removes 18 kg of water (one kilogram-molecule) as vapor, compresses it until it condenses, and returns it through the wall. Let $\delta$ be the relative lowering of the vapor pressure. Removal and condensation cancel except for the compression from the vapor pressure $p_{\rm v}=p^*(1-\delta)$ of the solution to $p^*$. In the ideal vapor the work is

$$R_{\rm h}T\ln\frac{1}{1-\delta}\simeq R_{\rm h}T\,\delta. \tag{29.375}$$

The approximation is used because $\delta$ hardly exceeds 0.006; at that value the error is 0.30 percent. The return through the wall delivers the volume of water times the pressure. With $\sigma$ the specific weight of water, taken equal to that of the solution, and $M$ the molecular weight of the solute,

$$\frac{18}{1000\,\sigma}\,\Pi,\qquad \Pi=\frac{iR_{\rm h}T}{V},\qquad V=\frac{0.101\,M}{\sigma}. \tag{29.376}$$

The product is $iR_{\rm h}T/(5.6\,M)$, since $101/18=5.6$. Equating the two works gives

$$i=5.6\,M\,\delta. \tag{29.377}$$

For sugar with $i=1$ and $M=342$ this predicts $\delta=1/(5.6\times342)=0.000522$. The table of vapor results that follows in the article lists salts and no sugar. The salts belong to §29.8.[^297-21]

**The second route (1887).** The German paper turns the cycle around. It takes a very large quantity of a solution with $P_{\rm s}$ parts of solute per 100 parts of solvent. (He prints $P$; the subscript keeps it apart from a pressure.)

Stroke 1. With piston and wall, remove at temperature $T$ the amount of solvent that holds one kilogram-molecule, $M$ kg, of solute. The solution is so large that its concentration does not change. The work is the product $J\Pi V\simeq 2T$ in heat units:

$$W_1=2T. \tag{29.378}$$

Stroke 2. The removed solvent weighs $100M/P_{\rm s}$ kg, or $100M/(P_{\rm s}M_1)$ kilogram-molecules, with $M_1$ the molecular weight of the solvent *in the vapor*. Return it as vapor: evaporate it at its own pressure, expand to the pressure of the solution, and condense it in contact with the solution. In this stroke each kilogram-molecule delivers the work $2T\delta$ (the paper calls it an expenditure). So

$$W_2=2T\delta\cdot\frac{100M}{P_{\rm s}M_1}=\frac{200\,T K_{\rm R}}{M_1},\qquad K_{\rm R}=\frac{M\delta}{P_{\rm s}}. \tag{29.379}$$

Here $K_{\rm R}$ is Raoult's molecular lowering of the vapor pressure; he writes it $K$. It is not an equilibrium constant.

Stroke 3. The cycle is reversible at one temperature, so the two works balance:

$$100\,K_{\rm R}=M_1. \tag{29.380}$$

The paper states that this embraces Raoult's results: the molecular lowering does not depend on the dissolved body or on the temperature, and it is proportional to the solvent's molecular weight and amounts to “etwa ein Hundertstel davon” (“about one hundredth of it”, this book's translation).[^297-22] The assumptions are these: a very dilute solution; an ideal vapor; a liquid volume small beside the vapor volume; a lowering small enough to replace $-\ln(1-\delta)$ by $\delta$; and a solute with $i=1$. The value of $AR$ cancels between the two works.

#### 7. The vapor pressure from the chemical potential

This derivation is modern. It starts from §29.6: at temperature $T$, with the pure solvent at pressure $p_0$, the balancing pressure $\Pi$ satisfies

$$RT\ln a_1(T,p_0)+\int_0^{\Pi}\bar V_1(T,p_0+u)\,du=0,\qquad \Pi V=n_2RT\,[1+O(x)], \tag{29.381}$$

where $a_1$ is the solvent activity, $\bar V_1$ its partial molar volume, $x$ the solute mole fraction, and $n_1,n_2$ the amounts of solvent and solute. Let the solute not evaporate, and let $p_v$ and $p^*$ be the vapor pressures over solution and pure solvent.

Line 1. Solvent equilibrium gives $\mu_1^{\rm sol}(p_v)=\mu^{\rm vap}(p_v)$ and $\mu_1^*(p^*)=\mu^{\rm vap}(p^*)$, all at $T$.
Line 2. For an ideal vapor,
$$\mu^{\rm vap}(p_v)-\mu^{\rm vap}(p^*)=RT\ln\frac{p_v}{p^*}. \tag{29.382}$$
Line 3. Choose $p_0=p^*$. Then $\mu_1^{\rm sol}(p_v)=\mu_1^*(p^*)+RT\ln a_1-\int_{p_v}^{p^*}\bar V_1\,dp$. Subtracting $\mu_1^*(p^*)$ and using (29.382),
$$RT\ln\frac{p_v}{p^*}=RT\ln a_1-\int_{p_v}^{p^*}\bar V_1\,dp. \tag{29.383}$$
Line 4. The integral is about $\bar V_1(p^*-p_v)$. Compared with $RT\ln a_1\approx -RT\,\delta$ it has the size $p^*\bar V_1/RT$, the liquid molar volume divided by the vapor molar volume. Neglect it (approximation 1). Then $p_v/p^*=a_1$.
Line 5. From (29.381), with $\bar V_1$ constant at its pure value $V_1$ (approximation 2), $-\ln(p_v/p^*)=\Pi V_1/RT$.
Line 6. For a dilute solution $\Pi V=n_2RT$ with $V\simeq n_1V_1$ (approximation 3). Hence
$$-\ln(1-\delta)=\frac{n_2}{n_1},\qquad \delta\simeq\frac{n_2}{n_1}. \tag{29.384}$$
The second relation is approximation 4. An ideal mixture gives $\delta=n_2/(n_1+n_2)$ exactly. At $\delta=0.043$ the numbers $\delta$ and $-\ln(1-\delta)$ differ by 2.2 percent.
Line 7. With $P_{\rm s}$ grams of solute per 100 g of solvent, $n_2/n_1=(P_{\rm s}/M)/(100/M_1)$. Therefore $K_{\rm R}=M\delta/P_{\rm s}=M_1/100$, which is (29.380).

The modern route shows where the vapor's molecular weight enters. The relations (29.382) to (29.384) count one kilogram-molecule of solvent as it exists in the vapor, and $n_1$ is the number of those units in the liquid sample. $M_1$ is therefore fixed by the vapor. A solvent whose vapor molecules are associated must be counted with the associated weight.

#### 8. What Raoult measured for vapor

<figure id="fig29-25" class="fig gallery">
<a href="img/raoult-zpc-1898.jpg"><img src="img/raoult-zpc-1898.jpg" alt="François-Marie Raoult, heliogravure published in the Zeitschrift für physikalische Chemie in 1898." width="859" height="1400"></a>
<figcaption><strong>Fig. 29.25.</strong> François-Marie Raoult, heliogravure published in the <em>Zeitschrift für physikalische Chemie</em> in 1898. <a href="https://commons.wikimedia.org/wiki/File:Francois_Marie_Raoult_01.jpg">Commons, File:Francois Marie Raoult 01.jpg</a></figcaption>
</figure>

**Apparatus and measurement equation.** Raoult used Dalton's method. Barometer tubes about 1 m long held mercury with pure ether, or a solution, above it. A cathetometer read the heights; the liquid column was added to the mercury pressure; the concentration was corrected for solvent lost to vapor. Pressures were read “à 1/10 de millimètre près” (“to within a tenth of a millimeter”, this book's translation). For other solvents the tubes stood in a stirred water bath set so that the pure solvent gave about 400 mm. With $f$ and $f'$ the pressures of solvent and solution and $P_{\rm s}$ the grams of solute per 100 g of solvent,

$$K_{\rm R}=\frac{f-f'}{fP_{\rm s}}\,M. \tag{29.385}$$

**Data for ether.** In December 1886 he reported 13 dissolved bodies with $K_{\rm R}$ from 0.67 to 0.74, mean 0.71, values he calls “très voisines de la moyenne 0,71” (“very close to the mean 0.71”, this book's translation).

**Data for twelve solvents.** In May 1887 he reported $K_{\rm R}$ for twelve solvents, with the molecular weight $M_1$ of the solvent. He measured at 4 to 5 molecules of solute to 100 of solvent, because proportionality to concentration “est rarement rigoureuse” (“is rarely exact”, this book's translation) and more dilute solutions did not give exact enough readings. Raoult printed the ratio $K_{\rm R}/M_1$ himself, with the mean 0.0105. The German paper reprints only his $K_{\rm R}$ column:[^297-23]

| Solvent | $M_1$ | $K_{\rm R}$ | $K_{\rm R}/M_1$ (computed) |
|---|---:|---:|---:|
| water | 18 | 0.185 | 0.0103 |
| phosphorus trichloride | 137.5 | 1.49 | 0.0108 |
| carbon disulfide | 76 | 0.80 | 0.0105 |
| carbon tetrachloride | 154 | 1.62 | 0.0105 |
| chloroform | 119.5 | 1.30 | 0.0109 |
| amylene | 70 | 0.74 | 0.0106 |
| benzene | 78 | 0.83 | 0.0106 |
| methyl iodide | 142 | 1.49 | 0.0105 |
| ethyl bromide | 109 | 1.18 | 0.0108 |
| ether | 74 | 0.71 | 0.0096 |
| acetone | 58 | 0.59 | 0.0102 |
| methanol | 32 | 0.33 | 0.0103 |

For water the five bodies cane sugar, glucose, tartaric acid, citric acid and urea gave nearly the same lowering, $K_{\rm R}=0.185$. The prediction for $i=1$ is $18/100=0.180$; the difference is 3 percent. Raoult set mineral substances aside here.

**Inference.** The mean of $K_{\rm R}/M_1$ is 0.01047, about 5 percent above the 0.0100 of (29.380). The finite concentration does not explain this: an ideal solution of 4 to 5 molecules to 100 has a lowering per molecule of $1/(100+n)$, 0.0096 to 0.0095, which lies 8 to 9 percent below the mean. This comparison is this book's; it assumes that the ratio was computed at the stated concentration, and it identifies no cause.

**Uncertainty.** Raoult gives the reading of 0.1 mm for the ether work. He gives no uncertainty for $K_{\rm R}$ or for $K_{\rm R}/M_1$. The range 0.67 to 0.74 is a range across different bodies, not a repetition of one measurement. Van 't Hoff gives none.

#### 9. The freezing point: the historical cycles

**The general step.** Take a little solvent from one solution as ice and melt it into another, at the common freezing point, and return it through the wall. The transfer as ice needs no work, so the return must need none, and (29.374) follows. Solutions that freeze at the same temperature are isotonic at that temperature. Both the French article and the German paper give this cycle.[^297-24]

The French article turns it into a rule. It defines the molecular lowering $t_{\rm R}=M\Delta_{\rm f}$, where $\Delta_{\rm f}$ is the depression of a solution of 1 part to 100. If lowering is proportional to concentration, $t_{\rm R}$ is proportional to the osmotic pressure at fixed molecular content, hence to $i$. Cane sugar has $t_{\rm R}=18.5$ and was found to have $i=1$, so that

$$i=\frac{t_{\rm R}}{18.5}. \tag{29.386}$$

This rule calibrates the freezing point on sugar. It does not derive 18.5.

**The derivation of the number (1885).** The second Stockholm memoir runs a second cycle. A solution of 1 part of solute to 100 of a solvent freezes at $T-\Delta_{\rm f}$, the pure solvent at $T$, with latent heat $\ell_{\rm f}$ calories per kilogram (he prints $W$; here $W$ is a work).

Stroke 1. With a piston and a wall immersed in the solvent, remove 1 kg of solvent from a large amount of solution at $T$. With $\sigma$ the specific gravity of the solvent and $J=1/423.55$, the work in calories is $J\Pi/(1000\sigma)$.
Stroke 2. Freeze this kilogram at $T$, taking out $\ell_{\rm f}$ calories. Cool the ice and the solution by $\Delta_{\rm f}$. Let the ice melt in the solution at $T-\Delta_{\rm f}$, supplying the heat. Warm back by $\Delta_{\rm f}$.

The net effect is that $\ell_{\rm f}$ calories have been raised from $T-\Delta_{\rm f}$ to $T$, which in a reversible cycle costs $\ell_{\rm f}\Delta_{\rm f}/T$. Hence

$$\frac{J\Pi}{1000\,\sigma}=\ell_{\rm f}\,\frac{\Delta_{\rm f}}{T}. \tag{29.387}$$

A footnote states the neglect: “On a négligé en admettant cette conclusion une différence dans les chaleurs spécifiques, simplification qui est justifiée par la petitesse de $\Delta$ pour les solutions dont il s'agit” (“In admitting this conclusion one has neglected a difference in the specific heats, a simplification justified by the smallness of $\Delta$ for the solutions concerned”, this book's translation).[^297-25]

Line 3. Raoult's molecular lowering is $t_{\rm R}=M\Delta_{\rm f}$ for the molecular weight $M$:

$$t_{\rm R}=M\,\Delta_{\rm f}. \tag{29.388}$$

Line 4. A 1 to 100 solution holds 1 g of solute in $101/\sigma$ cm³. If the solute behaves as a gas at the same concentration, hydrogen calibration with the density 0.08956 gives

$$\Pi=\frac{2}{M}\times\frac{1000\times 10333\,\sigma\,T}{101\times 0.08956\times 273}. \tag{29.389}$$

Line 5. Put (29.388) and (29.389) into (29.387). The factors $\sigma$ cancel. The result is $2\times10333\,JT^2=101\times0.08956\times273\,\ell_{\rm f}t_{\rm R}$, so that

$$t_{\rm R}=0.01976\,\frac{T^2}{\ell_{\rm f}}. \tag{29.390}$$

The last line on the page prints $T/W$. The line before it and the table on the next page show that $T^2$ is meant.[^297-26]

**The 1887 form.** The German paper uses $100M/P_{\rm s}$ kg of solvent, the amount that holds one kilogram-molecule of solute, with latent heat $\ell_{\rm f}$ per kg. Removing it costs $2T$ calories. Freezing it gives $100M\ell_{\rm f}/P_{\rm s}$ calories, which are raised through $\Delta_{\rm f}$ and cost $100M\ell_{\rm f}\Delta_{\rm f}/(P_{\rm s}T)$. With $t_{\rm R}=M\Delta_{\rm f}/P_{\rm s}$ this is $100\ell_{\rm f}t_{\rm R}/T$, and the balance is

$$\frac{100\,\ell_{\rm f} t_{\rm R}}{T}=2T,\qquad t_{\rm R}=0.02\,\frac{T^2}{\ell_{\rm f}}. \tag{29.391}$$

The difference from (29.390) is the rounding of $AR$ to 2 and the change of the concentration definition.

#### 10. The freezing constant by two modern routes

**From the chemical potential.** Let pure solid solvent separate. At a temperature $T$ below the freezing point $T_f$ of the pure solvent,

$$\mu_1^{\rm s}(T)=\mu_1^*(T)+RT\ln a_1. \tag{29.392}$$

Set $\Delta_{\rm fus}G=\mu_1^*-\mu_1^{\rm s}$, so $\ln a_1=-\Delta_{\rm fus}G/RT$. Since $\Delta_{\rm fus}G(T_f)=0$ and, by Gibbs–Helmholtz (Chapter 27), $d(\Delta_{\rm fus}G/T)/dT=-\Delta_{\rm fus}H/T^2$, integration from $T_f$ gives

$$\ln a_1=-\int_T^{T_f}\frac{\Delta_{\rm fus}H(T')}{RT'^2}\,dT'. \tag{29.393}$$

Approximation 1: $\Delta_{\rm fus}H$ constant, which takes the heat capacities of solid and liquid as equal. With the depression $\Delta_{\rm f}=T_f-T$,

$$\ln a_1=-\frac{\Delta_{\rm fus}H\,\Delta_{\rm f}}{R\,T\,T_f}. \tag{29.394}$$

The leading correction for unequal capacities is of the order of $\Delta C_p\Delta_{\rm f}^2/(2RT_f^2)$. Approximation 2: $T\simeq T_f$ in the denominator, which is an error of 0.7 percent for a depression of 2 K below 273. Approximation 3: a dilute solution with $-\ln a_1=n_2/n_1$, neglecting the change of $a_1$ between $T_f$ and $T$. Then

$$\Delta_{\rm f}=\frac{RT_f^2}{\Delta_{\rm fus}H}\,\frac{n_2}{n_1}. \tag{29.395}$$

**From Clausius–Clapeyron.** Along a line where a vapor and a condensed phase coexist, $\mu_{\rm v}(T,p)=\mu_{\rm c}(T,p)$. Differentiate along the line, using $d\mu=-s\,dT+v\,dp$ for each phase:

$$-s_{\rm v}\,dT+v_{\rm v}\,dp=-s_{\rm c}\,dT+v_{\rm c}\,dp\quad\Longrightarrow\quad\frac{dp}{dT}=\frac{s_{\rm v}-s_{\rm c}}{v_{\rm v}-v_{\rm c}}=\frac{L}{T\,(v_{\rm v}-v_{\rm c})}. \tag{29.396}$$

Here $L$ is the molar heat of the transition. Neglect the condensed volume and take $v_{\rm v}=RT/p$:

$$\frac{d\ln p}{dT}=\frac{L}{RT^2}. \tag{29.397}$$

Apply this to the pure liquid, with $p^*$ and $L_{\rm vap}$, and to the pure solid, with $p_{\rm s}$ and $L_{\rm sub}=L_{\rm vap}+\Delta_{\rm fus}H$. At $T_f$ the two curves meet: $p^*(T_f)=p_{\rm s}(T_f)$. The solution has vapor pressure $a_1p^*(T)$ by line 4 of subsection 7 above. It freezes where its curve meets the ice curve, $a_1p^*(T)=p_{\rm s}(T)$. So

$$\ln a_1=\ln p_{\rm s}(T)-\ln p^*(T)=-\int_T^{T_f}\frac{L_{\rm sub}-L_{\rm vap}}{RT'^2}\,dT'=-\frac{\Delta_{\rm fus}H\,\Delta_{\rm f}}{RTT_f}, \tag{29.398}$$

which is (29.394). The second route uses an ideal vapor; the first does not need a vapor at all.

**Link with the pressure.** At $T_f$, (29.381) with $\bar V_1=V_1$ gives $\Pi V_1=-RT_f\ln a_1$, so that with (29.394)

$$\Pi V_1=\Delta_{\rm fus}H\,\frac{\Delta_{\rm f}}{T_f}. \tag{29.399}$$

Per kilogram of solvent, with $V_1$ replaced by $1/(1000\sigma)$ m³ and $\Delta_{\rm fus}H$ by $\ell_{\rm f}/J$, this is (29.387). The 1885 memoir's relation is the dilute limit of the modern one.

**Units.** Let $\Delta_{\rm fus}H=M_1\ell_{\rm f}$ per kilogram-molecule, with $\ell_{\rm f}$ in calories per gram, and $R\simeq2$ calories per degree. With $n_2/n_1=P_{\rm s}M_1/(100M)$, (29.395) gives $\Delta_{\rm f}=2T_f^2P_{\rm s}M_1/(100M\,M_1\ell_{\rm f})$. Hence

$$t_{\rm R}=\frac{M\Delta_{\rm f}}{P_{\rm s}}=\frac{0.02\,T_f^2}{\ell_{\rm f}}. \tag{29.400}$$

The solvent's molecular weight cancels. The freezing point needs a heat per gram and no molecular weight of the liquid solvent. The vapor pressure is different: its ratio depends on $M_1$. From (29.380) and (29.400),

$$\frac{t_{\rm R}}{K_{\rm R}}=\frac{2T_f^2}{M_1\ell_{\rm f}}. \tag{29.401}$$

For water this is $2\times273^2/(18\times79)=104.8$. Raoult's measured 18.5 and 0.185 give 100, a figure he states himself. Finally, one kilogram of solvent holds ten times the solute of 100 g, so $t_{\rm R}$ is ten times the modern cryoscopic constant: 18.5 corresponds to 1.85 K kg mol⁻¹.[^297-27]

#### 11. What Raoult measured for freezing, and who averaged

**Apparatus and measurement equation.** About 120 cm³ of liquid stood in a test tube, was stirred, was supercooled a little and was seeded with solid. The highest steady reading of the rising thermometer was the freezing point; the lowering is the difference from the pure solvent, measured in the same way. With $A_{\rm R}$ the lowering caused by 1 g of substance in 100 g of solvent, Raoult formed the molecular lowering $MA_{\rm R}$.

**Data.** For water, organic substances that are not salts all give about 18.5. For the other solvents he stated round normal values: 39 for acetic acid, 28 for formic acid, 49 for benzene, 72 for nitrobenzene. For formic acid his nine normal entries have the mean 27.74, and for nitrobenzene his thirteen have the mean 70.68.[^297-28]

**Who averaged.** The column of observed values joins Raoult's figures and van 't Hoff's averages. The value for water, 18.5, is Raoult's. For acetic acid the Stockholm memoir reports that Raoult admits 39 and then states its own number: “La valeur moyenne, évaluée d'après les données de M. Raoult, revient à 38,6” (“The mean value, evaluated from Raoult's data, comes to 38.6”, this book's translation). In the same way it sets the mean 27.7 beside Raoult's 29 for formic acid, and the mean 70.7 beside his 73 for nitrobenzene. The figures 39, 29 and 73, like the 50 for benzene below, are those that Raoult tabulates as the “abaissement moléculaire maximum” (“maximum molecular lowering”, this book's translation); his normal means, quoted above, are 39, 28, 72 and 49. For benzene the memoir gives 50 as the value that Raoult admits and adds that “cette valeur est aussi la moyenne des données obtenues” (“this value is also the mean of the data obtained”, this book's translation). The German paper prints 38.6, 27.7, 50 and 70.7 under the heading of values obtained by Raoult, without saying that van 't Hoff had formed averages. The averages 27.7 and 70.7 reproduce; those for acetic acid and benzene were not recomputed here.

**Where the heats came from.** The heats of fusion $\ell_{\rm f}$ were not measured by van 't Hoff or Raoult. The notes credit acetic and formic acid to both Berthelot and Pettersson, and benzene and nitrobenzene to Pettersson. These sources were not opened for this book. No source is named for 79 calories per gram of water.[^297-29]

**The two tables.** The Stockholm table uses (29.390), the German one (29.391). The inputs differ in the last digit. $\theta_C$ is the Celsius freezing point, so that $T=273+\theta_C$. The computed values are from the stated inputs:

| Solvent | Stockholm $\theta_C$, $\ell_{\rm f}$ | Stockholm $t_{\rm R}$ printed; computed | German $\theta_C$, $\ell_{\rm f}$ | German $t_{\rm R}$ printed; computed | Mean observed | German printed minus observed |
|---|---|---:|---|---:|---:|---:|
| water | 0, 79 | 18.7; 18.64 | 0, 79 | 18.9; 18.87 | 18.5 | +2.2 % |
| acetic acid | 16.75, 43.2 | 38.3; 38.40 | 16.7, 43.2 | 38.8; 38.85 | 38.6 | +0.5 % |
| formic acid | 8.52, 55.6 | 28.1; 28.17 | 8.5, 55.6 | 28.4; 28.50 | 27.7 | +2.5 % |
| benzene | 4.96, 29.09 | 52.5; 52.48 | 4.9, 29.1 | 53; 53.08 | 50 | +6.0 % |
| nitrobenzene | 5.28, 22.3 | 68.6; 68.62 | 5.3, 22.3 | 69.5; 69.46 | 70.7 | −1.7 % |

**Inference.** The calculation has no constant fitted to these solutions. The agreement holds with a condition: Raoult's “abnormal” bodies, such as alcohols and acids in some solvents, lie near half the normal values and are not in the averages. **Uncertainty.** Neither printing gives an uncertainty for $\ell_{\rm f}$, $T$ or the means. Raoult states that the lowering can be found to 1/200 of a degree (“à 1/200 de degré près”, “to within 1/200 of a degree”, this book's translation). That is a precision of reading; it is not an uncertainty of $t_{\rm R}$.[^297-30]

#### 12. A value sent in advance

A test of (29.390) with a new number is in the second Stockholm memoir. Raoult had measured lowerings in ethylene dibromide, whose latent heat was not known. Five of seven dissolved bodies gave values close together: carbon disulfide 116.6, chloroform 118.4, benzene 119.2, ether 117.5, arsenic chloride 118.1, printed mean 117.9 (the five values as printed average 117.96). With the freezing point $7.92^\circ$, so $T=280.92$,

$$\ell_{\rm f}=\frac{0.01976\times280.92^2}{117.9}=13.23\ {\rm cal/g}, \tag{29.402}$$

printed 13.2. Van 't Hoff then wrote: “j'ai prié M. Pettersson de vouloir bien déterminer la chaleur latente de congélation du bibromure d'éthylène en lui communiquant la valeur que j'attendais” (“I asked Mr Pettersson to be good enough to determine the latent heat of fusion of ethylene dibromide, telling him the value that I expected”, this book's translation). O. Pettersson, professor at the university of Stockholm, replied on 29 June 1885, on a sample purified by freezing, that the heat given out on solidification did not quite reach 13.2 but lay so close that one could hardly expect better from such a substance. Three experiments gave 13.05, 12.88 and 12.89.[^297-31]

**Measurement equation and uncertainty.** The method and the equation of Pettersson's measurement are not given on the page, and no publication of it was searched for. The three values have mean 12.94 and a standard error of the mean of 0.055 (a modern estimate from the reported values). The mean lies 0.26 below the predicted 13.2, which is 2 percent.

**Inference and limits.** This is the one number in these comparisons that was stated before it was measured. The test was not blind: Pettersson knew the expected value. The letter is known here only from the printed extract. The German paper repeats the result, saying that the expected figure was found, “im Mittel 12·94” (“on average 12.94”, this book's translation); there the predicted value is printed as 13, not 13.2.

### Consequence

For cane sugar three kinds of data give $i$ near 1: the pressures of Pfeffer's cells (within −1.6 to +2.9 percent of the gas value, or $i$ from 0.99 to 1.03 in the French table), the vapor pressure in water (0.185 against 0.180) and the freezing point (18.5 against 18.7 or 18.9). The same calculation fits the freezing points of five solvents within 6 percent with no fitted constant. A single predicted heat of fusion was confirmed to 2 percent.

These comparisons do not all have the same weight. The sugar pressures inherit a 13 percent difference between two cells. The observed values for three of the other solvents are averages that van 't Hoff formed, and all of them rest on a selection of bodies that Raoult called normal. The isotonic ratios rest on living cells and a chosen reference. The constant $R_{\rm h}$ comes from a gas and was then applied to solutions; it was not fitted to the solutions.

The same data raise the next question. In water, Raoult calls 37 the normal molecular lowering, found for the salts of the alkali and alkaline-earth metals and for strong acids and bases, and calls 18.5 “anormal”, the value of organic bodies among others.[^297-32] Van 't Hoff takes 18.5 as the value that the gas analogy predicts. Then the salts are the ones that need explaining, with $i$ near 2 and more. Van 't Hoff had also noted in the Stockholm memoir that Raoult proposed a method of molecular weights on the coincidence of 18.5, “appliquant ainsi la loi d'Avogadro, étendue sur les solutions, que nous exposons ici” (“applying thereby the law of Avogadro, extended to solutions, which we set out here”, this book's translation). §29.8 takes up the factor $i$ and the salts.

## 29.8 Amsterdam, 1885–1888. The factor $i$

### Situation

<figure id="fig29-26" class="fig gallery">
<a href="img/arrhenius-1909.jpg"><img src="img/arrhenius-1909.jpg" alt="Svante Arrhenius, photogravure published in the Zeitschrift für physikalische Chemie in 1909." width="1017" height="1600"></a>
<figcaption><strong>Fig. 29.26.</strong> Svante Arrhenius, photogravure published in the <em>Zeitschrift für physikalische Chemie</em> in 1909. <a href="https://commons.wikimedia.org/wiki/File:Svante_Arrhenius_01.jpg">Commons, File:Svante Arrhenius 01.jpg</a></figcaption>
</figure>

§29.7 ended with the salts: their molecular lowering in water is near 37, twice the 18.5 of organic bodies. A salt therefore presses on the wall as if it consisted of about two dissolved particles for each formula unit counted by weight.

Van 't Hoff kept the form of the law and wrote it with a factor,

$$\Pi V=iRT, \tag{29.421}$$

for one molecular quantity of dissolved substance. The Stockholm memoir and the French article already print it; §29.7 quotes the article's description of $i$.[^298-1] The same memoir already carries $i$ into the law of chemical equilibrium and sets that law against published measurements. The factor is defined by a measurement. With $n_2$ the number of moles of solute computed from the weighed mass and the chosen formula weight, and $V$ the volume of the solution,

$$i=\frac{\Pi V}{n_2RT}. \tag{29.422}$$

Nothing in (29.422) says what a molecule does in water. A value of 2 is a statement about a pressure.

Arrhenius, at that time personally unknown to him according to a later memorial lecture, reviewed the *Études* of 1884. That lecture gives one sentence of the review in English: “An enormous perspective has been opened up for future investigation.”[^298-2] Arrhenius had also written on the galvanic conductivity of electrolytes, and van 't Hoff read those memoirs. The third of the Stockholm memoirs, on the electrical conditions of equilibrium, begins: “C'est la lecture de deux mémoires importants de M. Svante Arrhenius sur la conductibilité galvanique des électrolytes qui m'a conduit à la recherche des relations que doivent présenter les phénomènes d'équilibre chimique avec les grandeurs fondamentales dans l'électricité, la conductibilité, la force électromotrice et l'intensité” (“It is the reading of two important memoirs by Mr Svante Arrhenius on the galvanic conductivity of electrolytes that led me to look for the relations that the phenomena of chemical equilibrium must have with the fundamental magnitudes in electricity, the conductivity, the electromotive force and the intensity”, this book's translation).[^298-3] This shows that he read the memoirs. It shows no letter and no meeting.

The German paper of 1887 is the print that mentions a letter from Arrhenius. It takes up the behavior of salts in its tenth section. It first recalls the gas case: where the vapor of ammonium chloride had given too large a pressure for Avogadro's law, the cause was later found to be a splitting into hydrogen chloride and ammonia. In solutions the same thing is to be suspected. Yet, it says, the departures there are far more numerous and concern bodies “deren Spaltung in gewöhnlicher Weise nur schwer anzunehmen ist” (“whose splitting in the usual way is hard to assume”, this book's translation), among them most salts and the strong acids and bases.[^298-4] Then comes this sentence:

> “Demnach erscheint es gewagt, ein Avogadrosches Gesetz für Lösungen derart in den Vordergrund zu stellen, wie hier geschah, und ich würde mich dazu auch nicht entschlossen haben, hätte nicht Arrhenius mich brieflich auf die Wahrscheinlichkeit hingewiesen, dass es sich bei Salzen und dergleichen um eine Spaltung in Jonen handelt.”

(“Accordingly it appears bold to put an Avogadro's law for solutions so much in the foreground as has been done here, and I would also not have decided to do it, had Arrhenius not pointed out to me by letter the likelihood that with salts and the like what occurs is a splitting into ions”, this book's translation.) The paper continues that the solutions that obey Avogadro's law are, as far as examined, non-conductors, which points to their not being split into ions, and that a further experimental test remains for the others, “da bei Arrhenius' Annahme die Abweichung von Avogadros Satz aus der Leitungsfähigkeit berechenbar ist” (“since on Arrhenius's assumption the departure from Avogadro's law can be calculated from the conductivity”, this book's translation).[^298-5]

What this supports is narrow. A letter from Arrhenius reached van 't Hoff before the paper was closed. It pointed out a likelihood. Van 't Hoff says that it decided how prominently he would set out the law. The sentence gives no date, no wording of the letter and no proof of the ion hypothesis, and it leaves the test open. It does not say that the letter gave him the factor $i$. That factor stands in the Stockholm and French texts, and the Stockholm memoir, as printed, also has the law of equilibrium weighted by $i$ and six of the seven comparisons that the German paper prints (subsections 2 and 6).

The order of print is as follows. The German paper was issued on 21 October 1887 in the ninth number of the new *Zeitschrift für physikalische Chemie*, which van 't Hoff edited with Ostwald. Arrhenius's paper on the dissociation of substances dissolved in water stands on p. 631 of the combined eleventh and twelfth number, issued on 27 December 1887, 67 days later. Those two issue dates do not order the discovery: the *Zeitschrift* text of Arrhenius's paper is itself marked as taken from the proceedings of the Stockholm Academy of 8 June and 9 November 1887.[^298-6] Arrhenius opens with the work that van 't Hoff presented to the Swedish Academy on 14 October 1885 (“am 14. Oktober 1885 vorgelegten Arbeit”) and quotes its law: the pressure that a gas has at a given temperature, when a given number of molecules is spread through a given volume, equals the osmotic pressure exerted under the same conditions by “der Mehrzahl der Körper” (“the majority of bodies”, this book's translation) dissolved in any liquid. The difficulty that remained, he writes, was that a very large number of aqueous solutions examined were exceptions and exerted a much larger pressure. A gas with such a departure is explained by dissociation, and “Derselbe Ausweg lässt sich natürlich für die Erklärung der Ausnahmen vom van't Hoffschen Gesetze anwenden” (“the same way out can of course be used to explain the exceptions from van 't Hoff's law”, this book's translation).[^298-6] Chapter 30 examines that proposal and its test.

### Work

<figure id="fig29-27" class="fig gallery">
<a href="img/zpc-1887-p501-arrhenius.jpg"><img src="img/zpc-1887-p501-arrhenius.jpg" alt="Page 501 of the paper of 1887, where van ’t Hoff writes that Arrhenius had pointed out to him by letter the likelihood that salts and the like split into ions." width="785" height="1131"></a>
<figcaption><strong>Fig. 29.27.</strong> Page 501 of the paper of 1887, where van ’t Hoff writes that Arrhenius had pointed out to him by letter the likelihood that salts and the like split into ions. <a href="https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n506/mode/1up">Internet Archive, sim_zeitschrift_physikalische_chemie_1887_1, page 501</a></figcaption>
</figure>

#### 1. Four ways to find $i$

The 1885 memoir and the French article offer four routes to the factor (Stockholm pp. 21–24), which follow the ways by which the law was reached. The first is a gas. For a substance that obeys Henry's law a cycle with two cylinders, of the kind of §29.6, forces $i=1$. The memoir sets beside this the freezing points of hydrogen sulfide, ammonia and sulfur dioxide, which give 1.04, 1.03 and 1.03. It then notes that for bodies that do not obey Henry's law, such as hydrogen chloride and hydrogen bromide, the freezing points give 1.98 and 2.03.[^298-7]

The second is the lowering of the vapor pressure. With $\delta$ the relative lowering for one part of solute to 100 of water (the memoir prints $\Delta$) and $M$ the molecular weight, §29.7 gave $i=5.6\,M\,\delta$, equation (29.377). The third is the comparison of isotonic solutions: $i$ is half of de Vries's isotonic coefficient, which is fixed at 2 for cane sugar, so that two isotonic solutions at one temperature satisfy $i_1c_1=i_2c_2$. The values that the memoir then tabulates from the isotonic coefficients are nevertheless formed with the measured coefficient of cane sugar, 1.88, as in the French article (§29.7). The fourth is the freezing point, with $t_{\rm R}$ the molecular lowering and $i=t_{\rm R}/18.5$, as in (29.386). The table below takes its vapor values from Raoult's vapor pressures (and, for the two heavy-metal sulfates, from Helmholtz and Moser, which the memoir marks) and its freezing values from the freezing points. The eight rows are taken from the nineteen of the memoir. The column for $M$ and the recomputed column are this book's; the recomputation uses the printed constant 5.6 of (29.377).[^298-8]

| Substance | $M$ | $\delta$ (printed) | $i$ by vapor (printed) | recomputed | $i$ by freezing (printed) |
|---|---:|---:|---:|---:|---:|
| NaCl | 58.5 | 0.00604 | 1.98 | 1.98 | 1.89 |
| KCl | 74.5 | 0.0045 | 1.88 | 1.88 | 1.82 |
| NH₄Cl | 53.5 | 0.00565 | 1.7 | 1.69 | 1.88 |
| KI | 166 | 0.00225 | 2.09 | 2.09 | 1.9 |
| NaNO₃ | 85 | 0.0038 | 1.81 | 1.81 | 1.82 |
| K₂SO₄ | 174 | 0.00201 | 1.97 | 1.96 | 2.11 |
| ZnSO₄ | 161.5 | 0.00125 | 1.12 | 1.13 | 0.98 |
| CuSO₄ | 159.5 | 0.00114 | 1.02 | 1.02 | 0.98 |

**Data and inference.** The data are vapor pressure and freezing point of dilute aqueous solutions, both taken over from other authors. The inference is $i$ through the two formulas. **Uncertainty.** The memoir gives none, and none is assigned here. The two routes disagree by up to 14 percent, in this table as in the memoir's nineteen rows (ZnSO₄, 1.12 against 0.98). For sodium chloride the isotonic comparisons give two further values, 1.6 and 1.76, the second marked as from Donders and Hamburger, against 1.89 by freezing. The smaller isotonic value is 15 percent below the freezing value. For potassium sulfate the value from Donders and Hamburger, 2.73, is 29 percent above the freezing value, 2.11. The memoir's own judgment is that the values from different ways agree in general and that “les déviations semblent rentrer dans les erreurs d'observation possibles” (“the departures seem to lie within the possible errors of observation”, this book's translation). It gives the freezing route first place for its accuracy and the number of substances.[^298-9] The German paper restricts itself to that route. Since cane sugar obeys Avogadro's law “ganz scharf” (“quite sharply”, this book's translation) and lowers the freezing point by 18.5, it takes for any other body $i=t_{\rm R}/18.5$.[^298-10]

Not every value in the memoir's summary table of $i$ was measured. The memoir says that some were “déterminées par analogie” (“determined by analogy”, this book's translation). Barium bicarbonate is given 2.66 because barium formate has 2.65 and barium acetate 2.66; magnesium bicarbonate 2.64 from magnesium acetate; calcium bicarbonate 2.56 from barium's 2.66 less a difference of 0.1 seen between chlorides and oxides of calcium and barium; calcium sulfate from magnesium sulfate; mercuric sulfate 0.98 from zinc and copper sulfate.[^298-11] The seven comparisons at the end of this section use several of these.

#### 2. Why the factor changes the equilibrium law

In §29.6 the wall gave a dissolved substance a piston, and in §29.2 the law of mass action held a place without a proof for solutions. The Stockholm memoir already joins the two. Its introduction announces that the law of Guldberg and Waage, for dissolved systems, must take the form $C''^{\,\Sigma a''i''}/C'^{\,\Sigma a'i'}=K$ (p. 4), the heading of its fifth section prints the same expression (p. 14), and pp. 15–17 derive it from a cycle of six reversible strokes at one temperature, with a figure.[^298-12] Here one prime and two primes, as in §29.3, distinguish the two sides of the reaction, $C$ is a concentration, $a$ a molecular number and $K$ a constant at the given temperature. The German paper of 1887 runs the same cycle in its ninth section and brings in $i$ in its tenth. The argument is that of a cycle at one temperature with all operations reversible, so that its total work is zero.

**The memoir's form (1885).** The memoir works with finite changes of concentration. With $P'$ and $P''$ the pressures of the two systems at unit concentration, the condition that the two changes of concentration have zero total work gives ${C''_A}^{P''}/{C'_A}^{P'}={C''_B}^{P''}/{C'_B}^{P'}$ for two vessels $A$ and $B$, so that the quotient is a constant (p. 16). The memoir then puts $P'=RT\,\Sigma a'i'$ and $P''=RT\,\Sigma a''i''$ (p. 17). In these pages each system has one concentration. Page 28 states that a perfectly analogous cycle gives the form with a separate concentration for each of four bodies, $C_3^{a_3i_3}C_4^{a_4i_4}/(C_1^{a_1i_1}C_2^{a_2i_2})=K$, and does not print that cycle. The account that follows is of the German form of 1887, with infinitesimal changes and a cylinder for each body.

**The arrangement.** Van 't Hoff writes an equilibrium between two sets of bodies with molecular numbers $a$, and takes two vessels $A$ and $B$ holding it at the same temperature, at different concentrations. In this book's signs, $\nu_j$ is positive for a body of the second set and negative for one of the first, so that $|\nu_j|$ is his $a$. Each body has a cylinder with a piston, joined to the vessel by a wall that passes that body alone. For a solution the cylinder is itself made of a wall that passes solvent only, and it stands in the solvent. Vessel $B$ differs from $A$ by small increases of each partial pressure. The pressure on the piston of body $j$ is the osmotic pressure $\Pi_j$, and by (29.421)

$$\Pi_j=i_jc_jRT,\qquad V_j=\frac{|\nu_j|}{c_j}. \tag{29.423}$$

The paper prints the figure with six numbered arrows. Work delivered by the system is counted positive here, and $W_1$ to $W_6$ are the works of the six strokes.[^298-13]

1. The first set is pushed into vessel $A$, each body through its own wall at its concentration in $A$.
2. The second set is drawn out of $A$ in the matching quantity, at its concentrations in $A$.
3. Each body of the second set is brought from its concentration in $A$ to its concentration in $B$ by moving its piston.
4. The second set is pushed into vessel $B$.
5. The first set is drawn out of $B$.
6. Each body of the first set is brought from its concentration in $B$ back to its concentration in $A$.

The chemical change inside the vessels takes place at equilibrium, at constant composition of the vessel, and delivers no work beyond that of the pistons. The bodies are returned to their starting states. Hence

$$W_1+W_2+W_3+W_4+W_5+W_6=0. \tag{29.424}$$

**Strokes 1 and 5.** A push in or a draw out at constant concentration moves the piston through the whole volume $V_j$ against constant pressure, so its work is $\Pi_jV_j=|\nu_j|i_jRT$, spent in stroke 1 and delivered in stroke 5. If $i_j$ does not depend on concentration, the value in $A$ equals the value in $B$ and

$$W_1+W_5=0,\qquad W_2+W_4=0. \tag{29.425}$$

**Strokes 3 and 6.** At constant $i_j$ a change of volume gives, with $dV_j/V_j=-dc_j/c_j$,

$$\int\Pi_j\,dV_j=-|\nu_j|i_jRT\int\frac{dc_j}{c_j}. \tag{29.426}$$

The paper writes the small change as a work $2a\,T\,dP/P$ in heat units, with $2$ for the gas constant in those units. One gap concerns the sign of stroke 6: on p. 500 it gives the works of strokes 3 and 6 as two positive sums and subtracts them only in the combined equation; on p. 502 it restates the work of stroke 6 with the minus. After (29.425), the zero sum leaves $W_3+W_6=0$. Summed over all bodies and written with the sign of $\nu_j$, this is

$$\sum_j\nu_ji_j\,\frac{dc_j}{c_j}=0. \tag{29.427}$$

The paper prints it as $\Sigma\left(a_{,,}i_{,,}\,dP_{,,}/P_{,,}-a_{,}i_{,}\,dP_{,}/P_{,}\right)=0$, with one comma below for the first set and two for the second.

**Integration.** Because the small change from $A$ to $B$ is one of the changes that keep equilibrium at fixed $T$, (29.427) holds along the whole family of equilibria. With all $i_j$ constant it integrates to

$$\sum_j\nu_ji_j\ln\Pi_j={\rm constant}. \tag{29.428}$$

With $\Pi_j$ proportional to $c_j$ at fixed $T$, the constant absorbs $i_jRT$, and

$$\sum_j\nu_ji_j\ln\frac{c_j}{c^\circ}={\cal K}(T). \tag{29.429}$$

The paper's formula is $\Sigma(a_{,,}i_{,,}lC_{,,}-a_{,}i_{,}lC_{,})={\rm konst.}$, and it calls it the Guldberg–Waage formula in its new form, “welche von der früheren einfach durch Hinzukommen der $i$-Werte sich unterscheidet” (“which differs from the earlier one simply by the addition of the $i$ values”, this book's translation). With every $i_j=1$ it is the Guldberg–Waage formula taken under logarithms, which the paper states as the result of its ninth section.[^298-14]

**What the argument assumes.** The gaps are five. First, a selective wall exists for each body of the reaction, and its pressure on that wall depends on that body's concentration alone. The paper does not discuss this for mixtures. Second, the pressure of each body is proportional to its concentration. The paper says so: its development keeps at first the laws of Boyle and Gay-Lussac for solutions, and it puts $P$ proportional to the concentration. That needs $i_j$ independent of $c_j$ over the whole range from $A$ to $B$, a premise it states and does not test. Third, $\Pi_jV_j$ is then independent of concentration, on which (29.425) rests. Fourth, the change of composition inside each vessel is one that keeps the equilibrium, so that no work is lost there. Fifth, the values $i_j$ are those measured on the single substance alone in water (mostly from its freezing point) and are carried into the mixture of a chemical equilibrium. The paper does not test whether the presence of the other bodies changes them. A sixth point concerns solids: an undissolved body stays saturated, so its concentration is constant and can be moved into ${\cal K}$. The paper states this when it applies the formula.[^298-15]

#### 3. A variable $i$

Suppose that $i_j$ depends on $c_j$, as a measured pressure may. Then (29.425) fails: with the same quantity $|\nu_j|$ drawn in and out at the two concentrations, the two strokes of one body of the first set give

$$W_1+W_5=|\nu_j|RT\,[i_j(c_{jB})-i_j(c_{jA})]. \tag{29.430}$$

The cycle itself does not fail. Its three strokes for one body add to a single expression. For a body of the second set, strokes 2, 3 and 4 give

$$\bigl[\Pi V\bigr]_A+\int_A^B\Pi\,dV-\bigl[\Pi V\bigr]_B=-\int_A^BV\,d\Pi, \tag{29.431}$$

by integration by parts, and no assumption about $i$ has been used. The strokes 6, 1 and 5 of the first set give the same integral with the opposite sign. With $V_j=|\nu_j|/c_j$, the whole cycle is one equation,

$$\sum_j\nu_j\int_A^B\frac{d\Pi_j}{c_j}=0. \tag{29.432}$$

Now put $\Pi_j=i_j(c_j)\,c_jRT$. Since $d(i c)/c=i\,d\ln c+di$,

$$\sum_j\nu_j\left[i_j(c_j)+\int^{c_j}i_j\,d\ln c_j\right]={\rm constant}. \tag{29.433}$$

For constant $i_j$ the bracket is $i_j\ln c_j$ plus a number, and (29.429) returns. For variable $i_j$ it is not $i_j\ln c_j$. The difference is what the usual rule $d(i\ln c)=i\,d\ln c+\ln c\,di$ shows. The cycle contains $i\,d\ln c+di$. Replacing $i$ by a measured value at each concentration and keeping the form $\nu_ji_j\ln c_j$ therefore puts $\ln c_j\,di_j$ where the cycle has $di_j$, an error of $(\ln c_j-1)\,di_j$ for each body. A table of single values of $i$ therefore belongs to one concentration range.

#### 4. The modern form

The law (29.429) was obtained through walls and pistons. Its modern form is a statement about chemical potentials, and it shows which assumption about the solution replaces the walls.

**Assumptions.** One solute, dilute, in a solvent of molar volume $\bar V_1$ independent of pressure, at fixed temperature and at the outer pressure $p_0$. From (29.323) and (29.325), equilibrium of the solvent across the wall gives $\mu_1(T,p_0,x)=\mu_1^*(T,p_0)-\bar V_1\Pi$. At fixed $T$ and $p_0$ the Gibbs–Duhem relation reads $n_1\,d\mu_1+n_2\,d\mu_2=0$. Hence

$$d\mu_2=\frac{n_1\bar V_1}{n_2}\,d\Pi=\frac{d\Pi}{c_2}\,[1+O(x)], \tag{29.434}$$

where $c_2=n_2/V$ and the bracket records that the volume $V$ of the solution differs from $n_1\bar V_1$ by a relative amount of order $x$. The relation used in (29.432) is therefore the Gibbs–Duhem relation for one solute. Writing $\mu_j=\mu_j^\circ+RT\ln a^{\rm act}_j$, with $a^{\rm act}_j$ the dimensionless activity, (29.434) gives at leading order in $x$

$$d\ln a^{\rm act}_j=i_j\,d\ln c_j+di_j. \tag{29.435}$$

For constant $i_j$ this integrates to $a^{\rm act}_j\propto c_j^{\,i_j}$. The statement “the solute has the factor $i$” is, in this form, the statement “its activity is proportional to the $i$-th power of its concentration”. For variable $i$ the activity is

$$\ln a^{\rm act}_j(c)=\ln a^{\rm act}_j(c_0)+i_j(c)-i_j(c_0)+\int_{c_0}^{c}i_j\,d\ln c. \tag{29.436}$$

**The condition of equilibrium.** Chapter 27 gives, for a reaction that can proceed in either direction, $\sum_j\nu_j\mu_j=0$, hence

$$\prod_j\bigl(a^{\rm act}_j\bigr)^{\nu_j}=\exp\left(-\sum_j\frac{\nu_j\mu_j^\circ}{RT}\right)=K(T). \tag{29.437}$$

A pure solid has a fixed activity at the given $T$ and pressure, which is why it drops out. The added assumption that makes (29.437) with (29.435) into van 't Hoff's law is **independence**: in the mixture each activity depends on the concentration of its own substance only. It is an added assumption, not tested in the paper. Equation (29.437) replaces (29.429) wherever that independence fails, and it has no constant exponents $i_j$ in it. What a measurement of $i$ on a single salt supplies is the activity of that salt alone in water, not its activity next to a second salt.

#### 5. A model of the factor, and why it is only that

One way to get a factor above 1 is to suppose that a fraction $\alpha$ of the formula units is split into $g$ particles. Of $n_2$ units, $n_2(1-\alpha)$ remain whole and $n_2\alpha g$ particles come from the split ones, so that the number of particles is $n_2[1+(g-1)\alpha]$ and

$$i=1+(g-1)\,\alpha,\qquad 0\le\alpha\le1. \tag{29.438}$$

This is a model. It assumes that the particles act independently and that no further change of particle number occurs, and it fixes $g$ from a supposed formula of the split. Its test belongs to Chapter 30. Two consequences are already visible. The model allows $i$ only between 1 and $g$; a value below 1, such as copper sulfate's 0.98 by freezing, lies outside it. And $\alpha$ varying with concentration makes $i$ vary with concentration, which contradicts the constant $i_j$ of (29.429).

#### 6. The comparisons with measurements

The equilibrium law meets published measurements in both prints. The Stockholm memoir goes through them on pp. 29–35 and counts twelve cases (p. 35). The last section of the German paper prints seven numbered comparisons. Six of the seven stand in the memoir: the first on pp. 29–30, the second on p. 31, the third on pp. 31–32, the fourth on pp. 32–33, the fifth on pp. 34–35 and the seventh on p. 35. The sixth, on a double sulfate, is not among the memoir's cases.[^298-16] The paper claims for the new form that the coefficients “von vornherein vollkommen bestimmt sind” (“are completely determined from the outset”, this book's translation), so that they can be tested at once, whereas the general form $\Sigma\kappa\,lC={\rm K}$ of Guldberg and Waage leaves each exponent $\kappa$ (the paper prints $k$) to be fitted from the equilibrium itself. Both prints report that Lemoine had gone back to fitted exponents.[^298-17] Below, the numbers are those of the German paper, $c$ is the concentration of the body named and $\Sigma$-forms are read as in (29.429). No comparison carries a printed uncertainty, and none is added here.

**1. Barium carbonate and alkali sulfates** (Guldberg and Waage). For $\mathrm{BaCO_3+K_2SO_4\rightleftarrows BaSO_4+K_2CO_3}$, with both barium salts undissolved, the potassium values $i=2.11$ for the sulfate and 2.26 for the carbonate give

$$\ln c_{\rm K_2SO_4}-1.07\ln c_{\rm K_2CO_3}={\rm constant}, \tag{29.439}$$

and the sodium values 1.91 and 2.18 give a coefficient 1.14. Guldberg and Waage found the unit coefficient, and the paper calls the two results almost the same. The computed coefficients are 1.071 and 1.141.

The memoir prints more for the potassium salts than the paper does: nine runs of Guldberg and Waage, with $Q$ and $Q_1$ the quantities of potassium carbonate and sulfate put in with one quantity of barium sulfate, and $x$ the part converted. Here $Q$ is not the concentration quotient. The memoir judges the weighted quotient closer to the data.[^298-18]

| $Q$ | $Q_1$ | $x$ | $(Q-x)/(Q_1+x)$ | $(Q-x)^{1.07}/(Q_1+x)$ |
|---:|---:|---:|---:|---:|
| 3.5 | 0 | 0.719 | 3.87 | 4.16 |
| 2.5 | 0 | 0.5 | 4 | 4.2 |
| 2 | 0 | 0.395 | 4.07 | 4.2 |
| 1 | 0 | 0.176 | 4.68 | 4.62 |
| 2 | 0.25 | 0.2 | 4 | 4.17 |
| 2.5 | 0.25 | 0.3 | 4 | 4.23 |
| 3 | 0.25 | 0.408 | 3.94 | 4.21 |
| 3.8 | 0.25 | 0.593 | 3.8 | 4.13 |
| 2 | 0.5 | 0 | 4 | 4.2 |

Recomputed from the first three columns, the largest quotient is 1.23 times the smallest without the factor and 1.12 times with it. The run with $Q=1$ supplies most of both spreads; without it the ratios are 1.07 and 1.02.

**2. and 5. Calcium, barium and magnesium carbonate in carbonic acid.** For $\mathrm{CaCO_3+H_2CO_3\rightleftarrows Ca(HCO_3)_2}$, with $i=1$ for carbonic acid and 2.56 for the bicarbonate, (29.429) gives

$$\frac{1}{2.56}\ln c_{\rm H_2CO_3}-\ln c_{\rm Ca(HCO_3)_2}={\rm constant}. \tag{29.440}$$

The coefficient 0.3906 is printed as 0.39; Schloesing had found 0.37866. For barium, 0.376 against a found 0.38045. For magnesium, 0.379 against 0.37. With every $i=1$ the coefficient is 1 in all three; the memoir prints this as the result of Guldberg and Waage's theory, $x=k\gamma$, with $x$ the pressure of carbonic acid, $\gamma$ the dissolved carbonate and $k$ a constant.[^298-19]

**3. Thomsen: sulfuric acid and sodium nitrate.** For $\mathrm{Na_2SO_4+HNO_3\rightleftarrows NaHSO_4+NaNO_3}$ the printed values are 1.91, 1.94, 1.88 and 1.82. Divided by 1.82, the coefficients are 1.05, 1.07, 1.03 and 1 (the print has 1.06 for the second). For $\mathrm{Na_2SO_4+2HNO_3\rightleftarrows H_2SO_4+2NaNO_3}$ the values give, with 2.06 for sulfuric acid and divided by 1.91, coefficients 1, 2.03, 1.08 and 1.91 (the print has 1.07 for the third). Guldberg and Waage's integers are 1, 1, 1, 1 and 1, 2, 1, 2. The paper calls this nearly the same result, and the factor changes each coefficient by at most about 8 percent.

**4. Ostwald: zinc sulfide and acids.** For $\mathrm{ZnS+2HCl\rightleftarrows H_2S+ZnCl_2}$ take $V$ as the volume that holds a fixed amount of acid and $x$ as the fraction converted. Then $c_{\rm HCl}\propto(1-x)/V$ and $c_{\rm H_2S}=c_{\rm ZnCl_2}\propto x/V$. With $i=1.98$, 1.04 and 2.53, the law reads

$$2(1.98)\ln\frac{1-x}{V}-(1.04+2.53)\ln\frac{x}{V}={\rm constant}. \tag{29.441}$$

Divide by $-3.57$ and set $r=3.96/3.57=1.11$; the powers of $V$ combine to

$$\frac{x\,V^{\,r-1}}{(1-x)^{r}}={\rm constant}. \tag{29.442}$$

The table takes the four printed conversions. The third column is the weighted function, computed here; the paper and the memoir print 0.043, 0.0428, 0.0418 and 0.0413. The last column is the law with every $i=1$, which for this reaction is $x/(1-x)={\rm constant}$ (the memoir writes $x={\rm constant}$).

| $V$ | $x$ | $xV^{0.11}/(1-x)^{1.11}$, computed here | $x/(1-x)$ |
|---:|---:|---:|---:|
| 1 | 0.0411 | 0.0431 | 0.0429 |
| 2 | 0.038 | 0.0428 | 0.0395 |
| 4 | 0.0345 | 0.0418 | 0.0357 |
| 8 | 0.0317 | 0.0413 | 0.0327 |

The weighted function changes by 4 percent from first to last; the unweighted one changes by 31 percent.

For sulfuric acid the reaction is $\mathrm{ZnS+H_2SO_4\rightleftarrows H_2S+ZnSO_4}$, with one dissolved body on the left and two on the right. With every $i=1$ the law is $c_{\rm H_2S}\,c_{\rm ZnSO_4}/c_{\rm H_2SO_4}={\rm constant}$, that is $x/\sqrt{(1-x)V}={\rm constant}$, and the converted fraction should grow nearly as $\sqrt V$. With $i=2.06$ for the acid, 1.04 for hydrogen sulfide and 0.98 for zinc sulfate, the exponents of the two sides nearly balance, 2.06 against 2.02, and the law is $xV^{0.02}/(1-x)^{1.02}={\rm constant}$: the fraction should hardly depend on $V$. The memoir prints both functions beside the measured conversions.[^298-20] The German paper prints the conversions alone and says that they are nearly constant.[^298-21]

| $V$ | $x$ | $x/\sqrt{(1-x)V}$, printed | recomputed | $xV^{0.02}/(1-x)^{1.02}$, printed | recomputed |
|---:|---:|---:|---:|---:|---:|
| 2 | 0.0238 | 0.0196 | 0.0170 | 0.0247 | 0.0247 |
| 4 | 0.0237 | 0.012 | 0.0120 | 0.025 | 0.0250 |
| 8 | 0.024 | 0.00858 | 0.00859 | 0.0256 | 0.0256 |
| 16 | 0.0241 | 0.0061 | 0.0061 | 0.0262 | 0.0261 |

Recomputed, the unweighted function falls by a factor of 2.8 from $V=2$ to $V=16$. The weighted one rises by 6 percent. The measured $x$ themselves differ by less than 2 percent. The first printed value of the unweighted function, 0.0196, does not follow from its own formula, which gives 0.0170.

The memoir adds a case that the German paper does not print: Ostwald's measurements on calcium oxalate with nitric, hydrochloric and sulfuric acid (pp. 33–34). There it writes the law as $xV^{C}/(1-x)^{1+C}={\rm constant}$, with a number $C$ (not a concentration) fixed by the values of $i$: $+0.18$, $+0.06$ and $-0.1$. The measured conversions at the two ends of each series are 0.0833 and 0.0512 ($V=0.2$ and 8), 0.0517 and 0.049 ($V=0.2$ and 8), and 0.035 and 0.0457 ($V=2$ and 16). The sign of $C$ agrees with the direction of the change in all three. The memoir calls this “un rapprochement assez frappant, quoique de nature qualitative seulement” (“a rather striking agreement, although only of a qualitative kind”, this book's translation).[^298-22]

**6. The double sulfate of copper and ammonium** (Engel). With solid double salt present and $i=0.98$ for copper sulfate and 2 for ammonium sulfate,

$$0.49\ln c_{\rm CuSO_4}+\ln c_{\rm (NH_4)_2SO_4}={\rm constant}. \tag{29.443}$$

The found coefficient is 0.438; with every $i=1$ it would be 1. The value for copper sulfate is in the memoir's table of freezing values. The value 2 for ammonium sulfate is in none of the memoir's tables of $i$ (pp. 25–27), the German paper gives no source for it, and none was found.[^298-23]

**7. Basic mercuric sulfate** (Le Chatelier). For $\mathrm{Hg_3SO_6+2H_2SO_4\rightleftarrows 3HgSO_4+2H_2O}$, with the basic salt undissolved,

$$\frac{2(2.06)}{3(0.98)}\ln c_{\rm H_2SO_4}-\ln c_{\rm HgSO_4}={\rm constant}, \tag{29.444}$$

a coefficient 1.40 against a found 1.58. With every $i=1$ the coefficient is $2/3$; the memoir prints 0.67 beside its own 1.4.[^298-24]

| Case | With $i$ | With every $i=1$ | Found | With $i$ against found | Values of $i$ by analogy or unlisted |
|---|---:|---:|---:|---:|---|
| 2 Ca | 0.391 | 1 | 0.37866 | +3 % | calcium bicarbonate |
| 2 Ba | 0.376 | 1 | 0.38045 | −1 % | barium bicarbonate |
| 5 Mg | 0.379 | 1 | 0.37 | +2 % | magnesium bicarbonate |
| 6 | 0.49 | 1 | 0.438 | +12 % | ammonium sulfate (unlisted) |
| 7 | 1.401 | 0.667 | 1.58 | −11 % | mercuric sulfate |

The paper concludes that “Im allgemeinen ist also auf eine sehr befriedigende Übereinstimmung hinzuweisen” (“in general, then, a very satisfactory agreement can be noted”, this book's translation); the memoir had already found “partout concordance satisfaisante” (“everywhere a satisfactory agreement”, this book's translation).[^298-25] In the five comparisons of the table the weighted coefficient lies within 12 percent of the found one. The coefficient with every $i=1$ is 2.3 to 2.7 times the found one in the first four and 0.42 times it in the last. In the barium sulfate and Thomsen cases the two laws differ by at most 14 percent in a coefficient. Each of the five comparisons of the table depends on at least one value of $i$ that the memoir obtained by analogy or does not list. The two zinc sulfide series use no value from the memoir's list of analogies, and in both the weighted function changes by at most 6 percent along the series, while the unweighted one changes by 31 percent in one series and by a factor of 2.8 in the other.


<figure id="fig29-28" class="fig drawn">
<a href="fig/seven-comparisons.svg"><img src="fig/seven-comparisons.svg" alt="Coefficients computed from the i values for six of the seven comparisons, beside the coefficients found or, in cases 1 and 3, the coefficient of Guldberg and Waage’s formula, and the near-constant quantities of Ostwald’s zinc sulfide runs." width="600" height="925"></a>
<figcaption><strong>Fig. 29.28.</strong> Modern reconstruction of the seven comparisons of 1887 (pp. 505–508). Above: coefficient computed from the i values beside the one found. Cases 1 and 3 compare with the coefficient of Guldberg and Waage’s formula, not with a measurement. Below: case 4, where the test is that a quantity stays constant on dilution. </figcaption>
</figure>
### Consequence

The factor enters three things at once: the pressure law (29.421), the equilibrium law (29.429) and the reading of conductivity that the German paper proposed as the test. It is a measured number with a limit: it holds over the range where it is constant, for one substance alone, unless independence holds. Two of the three, the pressure law and the equilibrium law, stand in the memoir presented in October 1885. The 1887 sentence states that a letter pointed to ions. It does not establish ions. Arrhenius's paper, issued in December from Stockholm proceedings of June and November, proposes that the exceptions are dissociated.

The next dated documents are from the following year. Arrhenius carried out freezing-point measurements “im Anfang des Jahres 1888” (“at the beginning of 1888”, this book's translation) in the chemical laboratory of the University of Amsterdam, with bodies that van 't Hoff chose for him with particular regard to their purity. In print he thanked van 't Hoff for the friendly way in which he had helped him “sowohl in praktischen wie in theoretischen Fragen” (“in practical as well as theoretical questions”, this book's translation). His account says that a comparison of conductivity with freezing point, made in an earlier paper over 90 cases, agreed well in most and failed in a few, and that the new measurements were chosen to examine those.[^298-26] A paper by van 't Hoff and L. Th. Reicher, dated “Amsterdam, September 1888”, begins from the salts, acids and bases whose osmotic pressure exceeds the expected value, reports that Arrhenius had tried to explain this by a partial splitting into ions, and tests a dilution law that Ostwald and Planck had drawn from that theory.[^298-27]

Two questions remain open at the end of this chapter. Why does $i$ exceed one? Chapter 30 takes up the proposal of ions and the measurements that test it. And what fixes a rate? The equilibrium law (29.437), like the balance of §29.2 and the freedom of a common function in §29.4, fixes a quotient of activities. It says nothing about how fast either change runs.

## Symbols used in individual sections

A letter can change its meaning from one section to another.

### §29.1

| Symbols | Meaning in this section |
|---|---|
| $C$, $C_0$, $C_a$, $C_b$, $C_i$, $\bar C$ | Concentrations; $\bar C$ is the mean of the two ends of an interval. |
| $k_{10}$, $k_{\rm app}$, $\bar k$ | Constant with common logarithms; instantaneous and averaged constant of a mixture. |
| $x$, $u$, $Y$, $Y_1$, $Y_2$, $\alpha$ | Fraction changed; unchanged fraction; titre; titres at chosen times; baryta per equivalent. |
| $n$, $v$, $V$, $P$, $P_1$, $\delta$, $f$, $g$, $d$ | Order; speed; volume; pressure; initial pressure; error or difference; correction factor or rate function; time function; differential. |
| $m$, $A$, $k_s$ | Order on a wall; wall area (also the substance $A$ of the two-step example); surface rate constant. |
| $b$ | $kC_0^{\,n-1}$, a rate, in the trial of the order 1.05. |
| $s$, $w_i$ | Share of the slow acid, also an integration variable; mass share of component $i$. |
| $c_A$, $c_I$, $z$, $I$, $P$ | Concentrations of $A$ and of the intermediate $I$; a shifted concentration; the intermediate; the product. |

### §29.2

| Symbols | Meaning in this section |
|---|---|
| $C'$, $C''$, $n'$, $n''$, $k'$, $k''$ | His concentrations of the two systems, numbers of molecules and rate constants. |
| $r_+$, $r_-$, $a$, $\lambda$ | Rates per volume; index of a reaction step (not an activity); $\sqrt{k_+^2+16k_+k_-c_0}$. |
| $y$, $y_{\rm e}$, $y_{\rm m}$, $s$, $w$ | Concentration converted and the two roots; a function of time; integration variable. |
| $\theta_C$, $\alpha$, $\beta$, $X$, $Y$ | Celsius temperature; two positive numbers; two driving substances. |
| $u_j$, $s_j^\circ$, $j$, $d$ | Molar energy and entropy of gas $j$; substance index; differential. |
| $D$ | Vapor density relative to air. |

### §29.3

| Symbols | Meaning in this section |
|---|---|
| $C'$, $C''$, $c_1$, $c_2$, $D$, $M$, $x$ | His and molar concentrations; vapor density relative to air; molar mass; fraction of N₂O₄ decomposed, in the 1885 proof the units of the second system. |
| $J$, $A$, $R_{\rm h}$, $Q$, $Q'$, $Q_{\rm in}$, $P$, $l$ | In the 1885 proof: his $A$ and $R$; heats (not the concentration quotient); heat taken in; pressure; his natural logarithm. |
| $n'$, $n''$, $\Lambda$, $\Sigma a'i'$, $\Sigma a''i''$ | Numbers of molecules; $n''/x+n'/(1-x)$; weighted numbers for dissolved bodies. |
| $\tau$, $W$, $C_{\rm I}$, $C_{\rm II}$, $X$, $h$ | Running temperature; work of the strokes; heat capacities of the two states; any quantity in $[X]$. |
| $u_j$, $s_j^\circ$, $s_j^p$, $f_j$, $g_j$, $h_j$, $j$ | Molar energy, entropies, Helmholtz energy, Gibbs energy and enthalpy of gas $j$. |
| $\theta_C$, $a$, $b$, $c$, $a_0$, $a_1$, $w$, $d$ | Celsius temperature; his three parts of a heat; two constants of an example; $1/T$; differential. |

### §29.4

| Symbols | Meaning in this section |
|---|---|
| $A$, $B$, $A'$, $A''$, $B'$, $B''$ | The two fitted quantities of $d\log k/dT$, forward and back. Local to this section. |
| $\gamma$, $h$, $D$, $\theta$, $\varphi$ | Integration constant; arbitrary common function; difference used in the proof; integration temperature; one assumed common slope. |
| $l$, $u$, $d$, $\theta_C$ | His common logarithm; any positive number; differential; Celsius temperature. |
| $C'$, $C''$, $n'$, $n''$ | His concentrations and numbers of molecules of the two systems. |
| $N$, $\delta_{ij}$, $j$ | Number of all molecules; 1 if $i=j$ and 0 otherwise; substance index. |
| $g_j$, $V_1$, $V_2$ | Molar Gibbs energy of the pure gas $j$ at $p^\circ$, as in §29.3; volumes of the unit quantity in the two forms at a transition. |
| $a$, $b$, $M_{ab}$, $U_a$ | Reaction indices (not activities); matrix of second derivatives of $F$; $\partial U/\partial\xi_a$. |

### §29.5

| Symbols | Meaning in this section |
|---|---|
| $D$, $S$, $S_e$, $S_z$, $S'$, $S''$ | His letter for the osmotic pressure $\Pi$; vapor tensions (in subsections 1 and 8, $S$ is entropy). |
| $A$, $B$ | The two water compartments of his trough; $A$ is also his letter for the work $W$ in the quoted sentence. |
| $C$, $C'$, $C''$, $q'$, $q''$ | Vapor concentrations and heats of the two hydrates. |
| $Q$, $W_{\rm out}$, $W_{\rm el}$, $z$ | Heat taken in; all the work done; electrical work; moles of electrons. |
| $P$ | His letter for $T_{\rm tr}$. |
| $b$, $u$, $\theta$, $d$ | Slope of a linear heat; $T_{\rm tr}/T-1$; integration temperature; differential. |
| $r$, $m$ | Indices for rhombic and monoclinic sulfur. |
| $\Delta_{\rm f}$, $V_1^*$, $n_1$ | Depression of the freezing point; volume of a mole of liquid water; kilogram-molecules of water vapor. |

### §29.6

| Symbols | Meaning in this section |
|---|---|
| $\Sigma F$, $\Sigma Q$, $Q_1$, $q_{ab}$, $A$ | Total work of a cycle; heat taken in (not the concentration quotient); heat of one stroke; his letter for $J$. |
| $a$, $b$, $c$, $d$, $AB$, $af$ | Points and lengths of the diagram of the narrow cycle. |
| $A$, $B$, $C'$, $C''$, $c$, $C$, $C_i$, $r$ | Two vessels; concentrations of gas and solution; the common ratio of two concentrations. $C$ is also the concentration in percent in Pfeffer's table. |
| $P$, $p$, $v$, $V$, $l$ | His pressures of solution or gas; volumes per unit weight; his natural logarithm. |
| $p_{\rm sol}$, $P_{\rm ext}$, $\Lambda$, $\varepsilon$, $c_{\rm in}$, $c_{\rm fin}$ | Pressure in the solution; excess load; constant of the wall; pressure difference; initial and final concentrations. |
| $\Omega$, $S'$, $E'$, $\beta$, $\phi$ | Potential and entropy of the open contents; its energy account; a constant; an unknown function. |
| $V_1$, $V_2$, $\Pi_1$, $V_1^*$ | Initial and final volumes of the solution and pressure at $V_1$ (subsection 3); in subsection 9, $V_1^*$ is the molar volume of the pure solvent and $\bar V_1$, $\bar V_2$ are partial molar volumes. |
| $k_{\rm P}$ | Constant of Henry's law for a vapor pressure. |
| $\theta_0$, $\theta_{C1}$, $\theta_{C2}$ | His constant 273 as fitted; Celsius temperatures of two runs. |
| $W_1$ to $W_6$ | The six works of the paper's cycle. |
| $f$, $y$, $k_{\rm H}$, $\rho$, $\alpha_1$, $\kappa_T$, $u$, $d$ | Correction function of the solute; integration variable; Henry constant; volume ratio; expansion coefficient of the solvent; compressibility; integration variable; differential. |

### §29.7

| Symbols | Meaning in this section |
|---|---|
| $J$, $\rho$, $A$, $R_{\rm h}$, $\sigma$ | Heat units per work; density of hydrogen; his sign for $J$; his gas constant; specific gravity. |
| $\theta_C$, $\alpha$, $h_{\rm b}$, $h_{\rm d}$, $h_{\rm c}$, $v$, $v^0$, $V_{\rm f}$, $D$, $S$, $O$ | Pfeffer's reduction: temperatures, expansion coefficient of air, barometer, level and capillary terms, air volumes, final-to-filling ratio, sum of corrections, osmotic head. |
| $r$, $p$, $c_{\rm iso}$, $C_{\rm KNO_3}$ | Relative difference; head in millimeters in the table of $i$; isotonic coefficient; limit concentration. |
| $\delta$, $M$, $M_1$, $P_{\rm s}$, $K_{\rm R}$, $f$, $f'$ | Relative lowering of vapor pressure; molecular weights of solute and solvent; grams of solute per 100 g; Raoult's molecular lowering; two vapor pressures. |
| $a_1$, $n_1$, $n_2$, $u$, $\bar V_1$, $V_1$, $p_0$, $p_{\rm v}$, $p_{\rm s}$, $p^*$ | Solvent activity; amounts; integration variable; partial and pure molar volume; pressures. |
| $\Delta_{\rm f}$, $t_{\rm R}$, $\ell_{\rm f}$, $A_{\rm R}$, $T_f$, $T'$, $d$ | Freezing depression; molecular lowering; heat of fusion per mass; lowering per gram; freezing point of the solvent; integration variable; differential. |
| $s$, $v_{\rm v}$, $v_{\rm c}$, $s_{\rm v}$, $s_{\rm c}$, $L$, $C_p$ | Molar entropy and volume of the two phases; molar heat of a transition; heat capacity. |

### §29.8

| Symbols | Meaning in this section |
|---|---|
| $i$, $i_j$, $i_1$, $i_2$ | Van 't Hoff's factor: $\Pi V/(n_2RT)$; subscript for a body of a reaction or a solution. |
| $\Pi$, $\Pi_j$, $V$, $V_j$, $R$, $T$ | Osmotic pressure; volume of solution or of cylinder; gas constant; absolute temperature. |
| $n_1$, $n_2$ | Amounts of solvent and of solute (computed from mass and formula weight). |
| $\delta$ | Relative lowering of vapor pressure, 1 part of solute to 100 of water (the memoir prints $\Delta$). |
| $M$ | Molecular weight (the memoir prints $m$). |
| $t_{\rm R}$ | Raoult's molecular lowering of the freezing point. It refers to 1 g per 100 g, times $M$. |
| $c$, $c_j$, $c_{jA}$, $c_{jB}$, $c_1$, $c_2$, $c^\circ$, $c_0$ | Concentrations; values in vessels $A$, $B$; standard and reference concentration. $c_2=n_2/V$ in subsection 4. Only ratios enter logarithms. |
| $a$, $\nu_j$, $j$ | Molecular number; signed stoichiometric number; index of a body. |
| $C'$, $C''$, $C_1$ to $C_4$, $a'$, $a''$, $P'$, $P''$, $K$ | The memoir's concentrations, molecular numbers, pressures at unit concentration and equilibrium constant. His units (kg, m³); $K$ depends on the reaction. |
| $A$, $B$ | Two vessels (also the two ends of an integral). |
| ${\cal K}(T)$, $K(T)$ | Constant of the logarithmic law (29.429); equilibrium constant in activities. |
| $p_0$, $x$ (subsection 4), $\bar V_1$, $\mu_1$, $\mu_1^*$, $\mu_2$, $\mu_j$, $\mu_j^\circ$, $a^{\rm act}_j$ | Outer pressure; mole fraction of solute; molar volume of solvent; chemical potentials; activity. |
| $\alpha$, $g$ | Split fraction and number of particles per split unit (model). |
| $\kappa$, $\Sigma\kappa\,lC={\rm K}$, $l$ | Fitted exponents of Guldberg and Waage; natural logarithm in the print. |
| $Q$, $Q_1$, $x$ (case 1) | Quantities of potassium carbonate and sulfate put in; part converted. Counted per molecular quantity of barium sulfate. |
| $x$, $V$ (case 4) | Fraction of acid converted; volume that holds a fixed amount of acid. $x$ has four uses in this section: subsection 4, case 1, case 4, and cases 2 and 5. $V$ in liters. |
| $r$, $C$ (case 4) | Ratio of exponents; the memoir's number in $xV^{C}/(1-x)^{1+C}$. |
| $x$, $\gamma$, $k$ (cases 2, 5) | Pressure of carbonic acid; dissolved carbonate; constant. Units as printed. |
| $P_{,}$, $P_{,,}$, $C_{,}$, $C_{,,}$, $a_{,}$, $a_{,,}$, $i_{,}$, $i_{,,}$ | The 1887 paper's pressures, concentrations, molecular numbers and factors of the two systems. His units. |
| $d$ | Differential. |
| $W_1$ to $W_6$ | Works of the six strokes of the cycle of 1887. |

## Not found

- **Heat of a hydrate.** The computed and the printed values of the work for the salt hydrate differ more at the high temperature than at the low one. The cause remains open.
- **Original records of the heats.** The run records of Deville and Troost, the thermal data of Berthelot and Ogier, and Wiedemann's two versions of the hydrate measurements were not reopened. Their numbers are used as van 't Hoff prints them.
- **Dates attributed to others.** The dates for Thomsen and Berthelot are those that van 't Hoff quotes.
- **Repeated readings.** No raw replicate readings were found for the 1884 measurements used for the heats and the hydrate.
- **Uncertainties.** No uncertainty from van 't Hoff was found for the comparisons of the pressure of sugar, the vapor pressure and the freezing point. None was found from Raoult for the molecular lowering or its means, and none from de Vries apart from a remark on sugar. None is printed for any value of the factor $i$.
- **Sources behind the heats of fusion.** Berthelot's and Pettersson's measurements of the heats of fusion and the source of the value 79 calories per gram for water were not opened. Pettersson's own publication of the heat of fusion of ethylene dibromide was not searched for.
- **Means not recomputed.** The mean lowerings used for acetic acid and benzene were not recomputed from Raoult's tables, and Raoult's notes in volumes 94 to 101 of the *Comptes rendus* and his memoir in volume (5) 28 of the *Annales de chimie et de physique* were not read.
- **The meaning of "1 per cent".** No recipe was found that fixes how Pfeffer prepared a 1 percent sugar solution.
- **Printed values that do not follow.** No printed correction was found for the density of hydrogen (0.08956 against 0.08958), for the figure 846.05, or for the table entry 1.01 for sugar.
- **Arrhenius's letter.** The sentence of 1887 that reports it gives no date and none of its wording, and the original was not opened. A date and a sentence reported in a later study were not checked at first hand and are not used here.
- **Order of two publications.** The circulation days of the Dutch article and of the Stockholm memoir were not found, so no order of priority between them is claimed.

## Problems

Each problem states its data and assumptions. All numerical data are chosen for the exercises. They are not measurements and are not claims about the past. Unless a problem says otherwise, $R=8.31446\,\mathrm{J/(mol\,K)}$, temperatures are absolute, and $c^\circ=1\,\mathrm{mol/L}$.

**Problem 29.1. Reaction order (§29.1).** A substance disappears from a solution at constant temperature and volume. The concentrations are 0.1000, 0.0800, 0.066667 and 0.0500 mol/L at 0, 10, 20 and 40 min. A second vessel, at the same temperature, starts at 0.0500 mol/L and holds 0.033333 mol/L after 40 min. Assume one rate law $-dC/dt=kC^n$ for both vessels, with no other disturbance. (a) Form $(1/t)\ln(C_0/C)$ and $(1/C-1/C_0)/t$ for the first vessel. Which is constant? (b) Estimate $n$ from the two vessels, taking the speed as the difference quotient over 0 to 40 min and the concentration as the arithmetic mean of the end values. (c) Repeat with the geometric mean, and explain the result with (29.12). (d) Find the time for half of the substance to disappear in each vessel.

**Problem 29.2. Paired rates and equilibrium (§29.2).** A solution reacts as $\mathrm A\rightleftarrows2\,\mathrm B$. The forward rate per unit volume is $k_+c_{\rm A}$ with $k_+=0.200\,\mathrm{s^{-1}}$. The backward rate per unit volume, counted as A formed, is $k_-c_{\rm B}^2$ with $k_-=0.400\,\mathrm{L\,mol^{-1}\,s^{-1}}$. At $t=0$ there is 1.000 mol/L of A and no B. The volume is constant. (a) Find the equilibrium composition and $K_c=c_{\rm B}^2/(c_{\rm A}c^\circ)$. (b) Find the constant $K$ and the backward rate constant $k''$ for a count in which the second system is measured in pairs, $C''=c_{\rm B}/2$. (c) Solve for the concentration converted, $y(t)$, and evaluate the composition at 1 s. (d) Assume now that the same value of $K_c$ holds for an ideal gas at 300 K. Find $K_p$ with $p^\circ=10^5\,\mathrm{Pa}$.

**Problem 29.3. The temperature derivative (§29.3).** For an ideal-gas reaction $\mathrm A\rightleftarrows2\,\mathrm B$, $K_c=4.00\times10^{-3}$ at 300 K and $7.00\times10^{-2}$ at 350 K. Assume that the energy of reaction $\Delta U$ does not depend on temperature between these values. (a) Find $\Delta U$ and state the sign of the heat given out, $q$, when 2B returns to A. (b) Find $K_p$ at both temperatures with $p^\circ=10^5\,\mathrm{Pa}$. (c) Apply $d\ln K_p/dT=\Delta H/(RT^2)$ to the two values as though $\Delta H$ were constant. Show what temperature the result belongs to, and find the error of using $\Delta H$ where $\Delta U$ is meant. (d) Predict $K_c$ at 325 K.

**Problem 29.4. One rate measurement at each temperature (§29.4).** For $\mathrm A\rightleftarrows2\,\mathrm B$ in solution, with the rate laws of Problem 29.2, $K_c=4.00\times10^{-3}$ at 300 K. The heat $q$ given out when 2B returns to A is 50.0 kJ/mol and constant. Starting from 1.000 mol/L of A, the time $1/\lambda$, with $\lambda=\sqrt{k_+^2+16k_+k_-c_0}$, is measured as 1.581 s at 300 K and 0.2125 s at 350 K. (a) Find $K_c$ at 350 K, and then $k_+$ and $k_-$ at both temperatures. (b) Suppose each constant has the form $\log_{10}k=\text{const}-A/T$, that is, (29.181) with $B=0$. Find $A'$ for $k_+$ and $A''$ for $k_-$, and compare $A'-A''$ with $q/(R\ln10)$. (c) Predict $1/\lambda$ at 325 K from this form. (d) Predict it again from the other form, with $\log_{10}k$ linear in the temperature. What do the equilibrium data say about the choice?

**Problem 29.5. A transition temperature from two cell voltages (§29.5).** A substance has two crystal forms. The change from the form stable at high temperature into the other can be run in a reversible cell that passes $z=2$ moles of electrons per mole of substance, with $\mathsf F=96485$ C/mol. Its electromotive force $\mathcal E$ is 1.2625 mV at 300 K and 0.6396 mV at 310 K. (a) Assume that the heat $q$ given out by the change is constant. Find the transition temperature $T_{\rm tr}$ and $q$. (b) A calorimeter shows instead that $q(\theta)=q_0+b\,(\theta-T_{\rm tr})$ with $b=10.0$ J/K. Find $T_{\rm tr}$ and $q_0$. (c) Predict $W$ and $\mathcal E$ at 330 K from (b), compare with the prediction from (a), and say which change can then deliver work.

**Problem 29.6. Osmotic pressure from the chemical potential (§29.6).** A solution holds 0.500 mol of a solute that cannot pass a wall in 1000 g of water at 298.15 K. The molar mass of water is 18.015 g/mol. Assume an ideal mixture, solvent activity $a_1=1-x$ with $x$ the mole fraction of solute, and partial molar volumes $\bar V_1=18.07$ cm³/mol for water and $\bar V_2=210$ cm³/mol for the solute, both independent of pressure. Take 1 atm $=101325$ Pa. (a) Start from the equality of the chemical potential of water on the two sides and find the osmotic pressure $\Pi$. (b) Compare it with $RTx/\bar V_1$ and with $c_2RT$, where $c_2$ is the amount of solute per volume of solution. (c) Explain the difference from $c_2RT$ to first order in $x$. (d) Estimate the effect of the compressibility of water, $\kappa_T=4.5\times10^{-10}\,\mathrm{Pa^{-1}}$.

**Problem 29.7. Freezing-point depression (§29.7).** A solvent of molar mass $M_1=100$ g/mol freezes at 300 K and takes up 150 J on melting each gram. The solute does not enter the solid. (a) Derive the depression $\Delta_{\rm f}$ per mole of solute in 1 kg of solvent for a dilute solution, and the molecular lowering $t_{\rm R}$, the depression for 1 g of solute in 100 g of solvent multiplied by the molar mass. (b) When 2.00 g of a substance in 100 g of solvent lowers the freezing point by 0.90 K, find its molar mass. (c) Assume an ideal mixture and a heat of melting independent of temperature. Find the exact depression for that molar mass and the error of the dilute formula. (d) Compare with the form that van 't Hoff printed in 1887, $t_{\rm R}=0.02\,T^2/W$, with $W$ in calories per gram and 4.184 J per calorie. (e) A salt of formula mass 111 g/mol lowers the freezing point by 0.80 K at 1.00 g in 100 g. Find the factor $i$.

**Problem 29.8. A factor that varies (§29.8).** In a dilute solution the reaction $\mathrm A\rightleftarrows2\,\mathrm B$ is at equilibrium at fixed temperature. Concentrations are in mol/L, so $c_j$ in a logarithm means $c_j/c^\circ$. Each substance has the osmotic law $\Pi_j=i_j(c_j)\,c_jRT$ and acts independently. Take $i_{\rm A}=1$ and $i_{\rm B}=1.8-2c_{\rm B}$ for $c_{\rm B}$ up to 0.1 mol/L. One equilibrium has $c_{\rm A}=0.010$ and $c_{\rm B}=0.020$. (a) Use (29.433) to find $c_{\rm A}$ in the equilibrium with $c_{\rm B}=0.050$. (b) Compare with the result of putting the local values of $i$ into the form $\sum_j\nu_ji_j\ln c_j=\text{constant}$. (c) Compare with the constant value $i_{\rm B}=i_{\rm B}(0.020)$, and with every $i_j=1$. (d) Find the exponent $d\ln a^{\rm act}_{\rm B}/d\ln c_{\rm B}$ at the two concentrations.

## Solutions

**Solution 29.1.** (a) The logarithmic quotient is $\ln1.25/10=0.02231$, $\ln1.5/20=0.02027$ and $\ln2/40=0.01733\,\mathrm{min^{-1}}$. It falls. The other quotient is $(12.5-10)/10=0.25$, $(15-10)/20=0.25$ and $(20-10)/40=0.25\,\mathrm{L\,mol^{-1}\,min^{-1}}$. It is constant, so the first vessel follows a second-order law with $k=0.25$.

(b) The law in part (a) gives a final concentration of 1/30 mol/L in the second vessel, shown as 0.033333 mol/L. Keeping the fraction through the calculation, the speeds are $v_1=(0.1000-0.0500)/40=0.00125$ and $v_2=(0.0500-1/30)/40=0.00041667\,\mathrm{mol\,L^{-1}\,min^{-1}}$. The mean concentrations are 0.075 and 0.041667 mol/L. Then $n=\ln(v_1/v_2)/\ln(\bar C_1/\bar C_2)=\ln3/\ln1.8=1.869$.

(c) The reason is (29.12). Integrate $-dC/dt=kC^2$ from $C_a$ to $C_b$ over $\Delta t$: $1/C_b-1/C_a=k\,\Delta t$. Multiply by $C_aC_b$ to get $C_a-C_b=kC_aC_b\,\Delta t$. So the difference quotient equals $k$ times the square of the geometric mean $\sqrt{C_aC_b}$, with no approximation. The geometric means are 0.070711 and 0.040825, their ratio is $\sqrt3$, and $n=\ln3/\ln\sqrt3=2$. The estimate 1.869 in (b) comes from the large change within each interval.

(d) From $1/C-1/C_0=kt$ with $C=C_0/2$, $t=1/(kC_0)$: 40 min for $C_0=0.100$ and 80 min for $C_0=0.050$ mol/L.

**Solution 29.2.** (a) Let $y$ be the concentration of A converted. Then $c_{\rm A}=1-y$, $c_{\rm B}=2y$, and $dy/dt=k_+(1-y)-4k_-y^2$. At equilibrium $1.6y^2+0.2y-0.2=0$. The roots are $(-k_+\pm\lambda)/(8k_-)$ with $\lambda=\sqrt{k_+^2+16k_+k_-c_0}=1.14891\,\mathrm{s^{-1}}$, namely $y_{\rm e}=0.296535$ and $y_{\rm m}=-0.421535$ mol/L. Only $y_{\rm e}$ is possible. So $c_{\rm A}=0.703465$ and $c_{\rm B}=0.59307$ mol/L, and $K_c=0.59307^2/0.703465=0.500=k_+/(k_-c^\circ)$.

(b) With $C'=c_{\rm A}$ and $C''=c_{\rm B}/2=y_{\rm e}$, $K=C''^2/C'=0.125=K_c/4$. The backward rate is $k_-c_{\rm B}^2=4k_-C''^2$, so $k''=4k_-=1.6\,\mathrm{L\,mol^{-1}\,s^{-1}}$, and $k_+/k''=0.125$.

(c) The rate is $dy/dt=-4k_-(y-y_{\rm e})(y-y_{\rm m})$. Partial fractions give
$$\frac{1}{(y-y_{\rm e})(y-y_{\rm m})}=\frac{1}{y_{\rm e}-y_{\rm m}}\left(\frac1{y-y_{\rm e}}-\frac1{y-y_{\rm m}}\right).$$
Since $4k_-(y_{\rm e}-y_{\rm m})=\lambda$, integration from $y(0)=0$ gives $(y-y_{\rm e})/(y-y_{\rm m})=(y_{\rm e}/y_{\rm m})e^{-\lambda t}\equiv s$. Solving for $y$ gives $y=(y_{\rm e}-y_{\rm m}s)/(1-s)$. At 1 s, $y=0.16561$ mol/L, so $c_{\rm A}=0.83439$ and $c_{\rm B}=0.33122$ mol/L. That is 55.8 percent of the final conversion.

(d) Here $\Delta\nu=+1$ and $K_p=K_c(c^\circ RT/p^\circ)$. With $c^\circ=1000$ mol/m³ the factor is $8.31446\times300\times1000/10^5=24.943$, so $K_p=0.500\times24.943=12.47$.

**Solution 29.3.** (a) Integrate $d\ln K_c/dT=\Delta U/(RT^2)$ with constant $\Delta U$: $\ln(K_2/K_1)=(\Delta U/R)(1/T_1-1/T_2)$. Here $\ln17.5=2.8622$ and $1/300-1/350=4.7619\times10^{-4}\,\mathrm{K^{-1}}$. So $\Delta U=8.31446\times2.8622/(4.7619\times10^{-4})=49{,}975$ J/mol, which is 11,944 calories of 4.184 J. The forward change A to 2B takes up heat. The return therefore gives out heat, and $q>0$.

(b) $K_p=K_cc^\circ RT/p^\circ$ gives $K_{p1}=0.099774$ and $K_{p2}=2.0370$.

(c) $\ln(K_{p2}/K_{p1})=3.01635$, and $R$ times this over $1/T_1-1/T_2$ is 52,667 J/mol. Since $\Delta H=\Delta U+RT$ for $\Delta\nu=1$, the integral of $\Delta H/(RT^2)$ is
$$R\ln\frac{K_{p2}}{K_{p1}}=\Delta U\left(\frac1{T_1}-\frac1{T_2}\right)+R\ln\frac{T_2}{T_1}.$$
The result is therefore $\Delta U+R\bar T$, with $\bar T=\ln(T_2/T_1)/(1/T_1-1/T_2)=323.72$ K. It is the enthalpy at $\bar T$, and $R\bar T=2{,}692$ J/mol. Using it for $\Delta U$ overstates $\Delta U$ by 5.4 percent.

(d) $K_c(325)=K_1\exp[(\Delta U/R)(1/300-1/325)]=0.01868$.

**Solution 29.4.** (a) Integrate $d\ln K_c/dT=q/(RT^2)$: $K_c(350)=4.00\times10^{-3}\exp[(q/R)(1/300-1/350)]=0.07010$. Equilibrium requires $k_-=k_+/(K_cc^\circ)$. Then $\lambda=k_+\sqrt{1+16c_0/(K_cc^\circ)}$, so one measured time gives $k_+$. At 300 K the square root is 63.253, so $k_+=1/(1.581\times63.253)=0.0100\,\mathrm{s^{-1}}$ and $k_-=2.50\,\mathrm{L\,mol^{-1}\,s^{-1}}$. At 350 K the root is 15.141, so $k_+=0.3108\,\mathrm{s^{-1}}$ and $k_-=4.434\,\mathrm{L\,mol^{-1}\,s^{-1}}$. Equilibrium data alone would leave a common factor of the two constants free. The measured time fixes it.

(b) $A=\log_{10}[k(350)/k(300)]/(1/300-1/350)$ gives $A'=3134$ K and $A''=523$ K. Their difference, taken before rounding, is 2612 K, and $q/(R\ln10)=2612$ K. The agreement must occur, because $k_-$ was computed from $k_+$ and $K_c$. It tests nothing.

(c) $\log_{10}k_+(325)=\log_{10}k_+(300)+A'(1/300-1/325)$ gives $k_+=0.06363\,\mathrm{s^{-1}}$. With $K_c(325)=0.01869$ the time is $1/\lambda=0.537$ s.

(d) With $\log_{10}k$ linear in $T$, the value at the midpoint is the geometric mean $k_+(325)=\sqrt{k_+(300)\,k_+(350)}=0.05575\,\mathrm{s^{-1}}$, and $1/\lambda=0.613$ s. The two predictions differ by a factor 1.14. $K_c(325)$ is the same in both predictions, so the equilibrium data do not fix $k_+(325)$. They do decide one point. With constant $q\ne0$, $\ln K_c$ is linear in $1/T$ and not in $T$. So both directions can have the form with $B=0$, and they cannot both have $\log_{10}k$ linear in $T$. For the one constant $k_+$, a third rate measurement decides.

**Solution 29.5.** (a) With constant $q$, $W=z\mathsf F\mathcal E=q\,(1-T/T_{\rm tr})$, a straight line in $T$. The two works are $W(300)=243.62$ J and $W(310)=123.42$ J. The slope is $-12.020$ J/K. The line vanishes at $T_{\rm tr}=310+123.42/12.020=320.27$ K, and $q=12.020\,T_{\rm tr}=3850$ J.

(b) By (29.266),
$$W(T)=q_0\left(1-\frac{T}{T_{\rm tr}}\right)+bT\left[\ln\frac{T_{\rm tr}}{T}+1-\frac{T_{\rm tr}}{T}\right].$$
Write $\beta(T,T_{\rm tr})$ for the second term. For a trial $T_{\rm tr}$ each measured work gives $q_0=[W-\beta]/(1-T/T_{\rm tr})$. Solve for the $T_{\rm tr}$ at which the two values of $q_0$ agree, by halving an interval between 315 and 325 K. The result is $T_{\rm tr}=320.00$ K and $q_0=4000$ J. As a check, at 300 K the second term is $-6.38$ J and the first is $4000\times20/320=250.00$ J, with sum 243.62 J.

(c) At 330 K, $W=-126.6$ J and $\mathcal E=W/(z\mathsf F)=-0.656$ mV. The constant-heat line gives $-117.0$ J, which is 9.6 J too small in size. Both are negative, so at 330 K the reverse change, from the low-temperature form to the high-temperature form, delivers the work. The heat found in (a), 3850 J, is the value of $q(\theta)$ at 305 K, the middle of the measured range, and not the heat at the transition.

**Solution 29.6.** (a) The water on both sides must have the same chemical potential:
$$\mu_1^*(T,p_0)=\mu_1^*(T,p_0+\Pi)+RT\ln a_1.$$
For a constant $\bar V_1$, $\mu_1^*(T,p_0+\Pi)=\mu_1^*(T,p_0)+\bar V_1\Pi$. So $\Pi=-(RT/\bar V_1)\ln(1-x)$. The amount of water is $1000/18.015=55.509$ mol, so $x=0.500/56.009=0.0089271$ and $-\ln(1-x)=0.0089672$. Then $\Pi=1.2302\times10^6$ Pa, or 12.14 atm.

(b) $RTx/\bar V_1=1.2247\times10^6$ Pa. The volume of solution is $55.509\times18.07+0.500\times210=1108.05$ cm³, so $c_2=451.24$ mol/m³ and $c_2RT=1.1186\times10^6$ Pa. The ratio $\Pi/(c_2RT)$ is 1.0997.

(c) Write $\rho=\bar V_2/\bar V_1=11.62$. Per mole of solution, $V=(1-x)\bar V_1+x\bar V_2=\bar V_1[1+(\rho-1)x]$, so $c_2=x/V=(x/\bar V_1)[1-(\rho-1)x+O(x^2)]$. Also $\Pi=(RT/\bar V_1)x[1+x/2+O(x^2)]$. The ratio is $\Pi/(c_2RT)=1+(\rho-\tfrac12)x+O(x^2)=1.0993$. Most of the excess comes from the volume of the solute molecules.

(d) If $\bar V_1$ changes with pressure as $\bar V_1(p_0)[1-\kappa_Tu]$, the integral over the excess pressure $u$ becomes $\bar V_1\Pi(1-\kappa_T\Pi/2)$. The relative effect on $\Pi$ is $\kappa_T\Pi/2=2.8\times10^{-4}$, far smaller than the 10 percent of (c).

**Solution 29.7.** (a) At the freezing point of the solution the solvent has the same chemical potential in the solid and in the liquid. Write $\Delta\mu^*(T)$ for the chemical potential of the pure liquid less that of the pure solid. It vanishes at $T_{\rm f}$, so there $\Delta_{\rm fus}H=T_{\rm f}\Delta_{\rm fus}S$, with $\Delta_{\rm fus}H=150\times100=15{,}000$ J/mol. Since $d\Delta\mu^*/dT=-\Delta_{\rm fus}S$, the slope at $T_{\rm f}$ is $-\Delta_{\rm fus}H/T_{\rm f}$. In the solution the liquid potential is lower by $-RT\ln(1-x)$, nearly $RTx$. Balance at $T=T_{\rm f}-\Delta_{\rm f}$ is $\Delta\mu^*(T)+RT\ln(1-x)=0$, which to first order reads $(\Delta_{\rm fus}H/T_{\rm f})\Delta_{\rm f}=RT_{\rm f}x$. For $m$ moles of solute in 1 kg of solvent, $x\simeq mM_1/1000$, with $M_1$ in g/mol. Since $\Delta_{\rm fus}H=150M_1$,
$$\Delta_{\rm f}=\frac{RT_{\rm f}^2}{1000\times150}\,m=K_{\rm f}m,\qquad K_{\rm f}=4.989\ \mathrm{K\,kg/mol}.$$
One gram in 100 g of solvent is $10/M_2$ mol per kg, so $t_{\rm R}=M_2\Delta_{\rm f}=10K_{\rm f}=49.89$.

(b) Two grams in 100 g give $\Delta_{\rm f}=2.00\,t_{\rm R}/M_2$, so $M_2=49.88676\times2.00/0.90\approx110.86$ g/mol.

(c) The amounts per 100 g are $n_2=2.00/110.86=0.018041$ mol and $n_1=1$ mol, so $x=0.017721$. With constant $\Delta_{\rm fus}H$, the relation $d(\Delta\mu^*/T)/dT=-\Delta_{\rm fus}H/T^2$ and $\Delta\mu^*(T_{\rm f})=0$ give $\Delta\mu^*(T)/T=\Delta_{\rm fus}H(1/T-1/T_{\rm f})$. Exact balance then reads $\ln(1-x)=-(\Delta_{\rm fus}H/R)(1/T-1/T_{\rm f})$. Solving for $T$ gives the depression $T_{\rm f}-T=0.88933$ K. The dilute formula gave 0.90 K for this substance, so it is 1.2 percent too large.

(d) $W=150/4.184=35.851$ cal/g, so $0.02\,T^2/W=0.02\times90000/35.851=50.21$. The difference from 49.89 is 0.6 percent and comes from rounding $R$, 1.987 cal/(mol K), to 2.

(e) The ideal value for formula mass 111 is $\Delta_{\rm f}=1.00\times t_{\rm R}/111=0.449$ K. The observed 0.80 K gives $i=0.80\times111/49.89=1.78$.

**Solution 29.8.** (a) Here $\nu_{\rm A}=-1$ and $\nu_{\rm B}=2$. The bracket of (29.433) is $i_j(c_j)+\int i_j\,d\ln c_j$. For A it is $1+\ln c_{\rm A}$. For B it is $(1.8-2c_{\rm B})+(1.8\ln c_{\rm B}-2c_{\rm B})$, which is $1.8\ln c_{\rm B}-4c_{\rm B}$ plus a constant. The equilibrium condition is therefore
$$\ln c_{\rm A}-2\,(1.8\ln c_{\rm B}-4c_{\rm B})=\text{constant}.$$
From the first state, $\ln(c_{\rm A}'/0.010)=2\,[1.8\ln2.5-4\times0.030]=3.059$, so $c_{\rm A}'=0.213$ mol/L.

(b) The local values are $i_{\rm B}=1.76$ and 1.70. The form $2i_{\rm B}\ln c_{\rm B}-\ln c_{\rm A}=\text{constant}$, with these values, gives $c_{\rm A}'=0.3605$ mol/L. This is 1.69 times the result of (a). The error comes from the term $(\ln c-1)\,di$ for B: the form has $\ln c\,di$ where the cycle has $di$. It depends on the unit of concentration, which a law of equilibrium cannot.

(c) With $i_{\rm B}=1.76$ fixed, $c_{\rm A}'=0.010\times2.5^{3.52}=0.2516$ mol/L, 1.18 times the result of (a). With every $i_j=1$, $c_{\rm A}'=0.010\times2.5^2=0.0625$ mol/L.

(d) By (29.435), $d\ln a^{\rm act}_{\rm B}=i\,d\ln c_{\rm B}+di_{\rm B}$, so the exponent is $i_{\rm B}+c_{\rm B}\,di_{\rm B}/dc_{\rm B}=1.8-4c_{\rm B}$. It is 1.72 at 0.020 mol/L and 1.60 at 0.050 mol/L. In neither case is it the measured $i_{\rm B}$.

[^290-1]: Type D. J. H. van 't Hoff, [*Études de dynamique chimique*](https://archive.org/details/etudesdedynamiqu00hoff) (Amsterdam: Frederik Muller, 1884), pp. 5 and 124–127.

[^290-2]: Type D. *Études*, pp. 115, 128 and 177–203. J. H. van 't Hoff, [*Lois de l'équilibre chimique dans l'état dilué, gazeux ou dissous*](https://archive.org/details/svenskavetenskap21kung2/page/n532/mode/1up), Kongl. Svenska Vetenskaps-Akademiens Handlingar 21, no. 17 (presented 14 October 1885, Stockholm 1886); [the article in the *Archives néerlandaises* 20](https://archive.org/details/archivesneerland2018baum/page/n272/mode/1up) (fascicle wrapper 1885, volume title 1886); [*Zeitschrift für physikalische Chemie* 1](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n486/mode/1up) (1887), pp. 481–508.

[^291-1]: Type D. J. H. van 't Hoff, *Études de dynamique chimique* (Amsterdam: Frederik Muller, 1884), [title page](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=9) and [dedication](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=11).

[^291-2]: Type H. E. Cohen, *Jacobus Henricus van 't Hoff* (Leipzig: Engelmann, 1899). Cohen's dedication of the book calls van 't Hoff his teacher. From the book: birth, p. 2; diploma, p. 7; doctorate and search for a post, p. 23, with the quotation; Utrecht appointment, p. 24. J. Walker, “Van 't Hoff Memorial Lecture” (delivered 22 May 1913), in Chemical Society, *Memorial Lectures Delivered before the Chemical Society 1901–1913* (1914): Leiden, Bonn, Paris and Utrecht, p. 257; Utrecht appointment, p. 263. Walker calls the Utrecht post an assistantship and Cohen a docentship.

[^291-3]: Type D for Kolbe's words: “Zeichen der Zeit. II”, *Journal für praktische Chemie* (2) 15 (1877), p. 474. Type H for the Amsterdam posts: Cohen, p. 25, and Walker, p. 264. Cohen dates the university to 16 October 1877 and puts the professorship barely a year after the lecturership. Walker dates the lecturership to September 1877 and the professorship to June 1878, “at the age of twenty-six”; a man born on 30 August 1852 was twenty-five in June 1878. The publications of 1874 and 1875 are the Dutch pamphlet dated 5 September 1874 and *La chimie dans l'espace* (1875): type H, Cohen, pp. 14 and 16. Cohen, p. 17, calls Kolbe a professor at Leipzig. Type D for the editorship: the [title page of volume 15](https://archive.org/details/sim_journal-fuer-praktische-chemie-1834_1877_15) of the new series reads “herausgegeben und redigirt von Hermann Kolbe” (“published and edited by Hermann Kolbe”, this book's translation).

[^291-4]: Type D. *Études*, [p. 3](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=19).

[^291-5]: Type D. *Études*, [p. 13](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=29). He writes a partial derivative, which becomes an ordinary one at constant volume (p. 17).

[^291-6]: Type D. *Études*, [p. 17 and footnote](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=33). The conclusion on volume is on the same page.

[^291-7]: Type D. *Études*, [p. 14](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=30). The page cites *Berichte* 12, 344, and *Annalen* 195, 62, for Petri. The first is E. Bandrowski, “Ueber das Verhalten der Dibrombernsteinsäure gegen Wasser”, *Berichte der deutschen chemischen Gesellschaft* 12 (1879), 344–346, on the behavior of dibromosuccinic acid with water (author and title from the publisher's record, doi 10.1002/cber.18790120197). Neither article was opened for this book.

[^291-8]: Type D. *Études*, [p. 15, Fig. I](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=31). The table of titres is on [p. 16](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=32).

[^291-9]: Type D. *Études*, [p. 83](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=99). The two integrated forms are on [p. 84](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=100).

[^291-10]: Type D. *Études*, [pp. 84–85](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=100). The apparatus was the same for the two hydrides, with one heated by boiling diphenylamine (310 °C) and the other by boiling sulfur (440 °C).

[^291-11]: Type D. *Études*, [pp. 85–86](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=101).

[^291-12]: Type D. *Études*, [pp. 87–88](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=103).

[^291-13]: Type D. *Études*, [pp. 88–89, Fig. XVIII](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=104).

[^291-14]: Type D. *Études*, [pp. 89–90](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=105). The recomputations, the finite-interval correction and the sensitivities are this book's.

[^291-15]: Type D. *Études*, [pp. 90–91](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=106).

[^291-16]: Type D. *Études*, [p. 92 (table)](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=108), [pp. 93–94, Fig. XIX](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=109). The recomputed exponents are this book's.

[^291-17]: Type D. *Études*, [pp. 94–95](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=110).

[^291-18]: Type D. *Études*, [pp. 95–96](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=111).

[^291-19]: Type D. *Études*, [pp. 96–97](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=112). The shares, the prediction and the comparison of sizes are this book's.

[^291-20]: Type D. *Études*, [p. 97](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=113).

[^291-21]: Type D. *Études*, [p. 5](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=21).

[^292-1]: Type D. J. H. van 't Hoff, *Études de dynamique chimique* (Amsterdam: Frederik Muller, 1884), [p. 5](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=21). The page prints “exeptionnels” for *exceptionnels* in the sentence on the first cases seen.

[^292-2]: Type D. *Études*, [p. 5](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=21). Debray's own publication is not cited on this page and was not opened for this book.

[^292-3]: Type D. *Études*, [p. 124](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=140) and, for the end of the last sentence, [p. 125](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=141).

[^292-4]: Type D. *Études*, [p. 125](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=141). The words left out in the quotation are “dans le cas de l'homogénéité” (“in the homogeneous case”, this book's translation).

[^292-5]: Type D. *Études*, [pp. 125–126](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=141).

[^292-6]: Type D. *Études*, [p. 126](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=142) and [p. 127, note 2](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=143). The exchange of $K$ for $1/K$ is read from the definition.

[^292-7]: Type D. *Études*, [pp. 126–127](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=142). The page prints “a été obtenue M.M. Guldberg et Waage, par M. Pfaundler et par M. Horstmann”, without the first *par*. For the weak concentrations he refers to his p. 24.

[^292-8]: Type D. *Études*, [p. 125](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=141), where the unit is given as “92 K°. par M³” with a reference to [p. 23](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=39). The statement about pairs is this book's reading of that unit.

[^292-9]: Type D for the densities, as printed in *Études*, [p. 132](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=148), and for the atmospheric pressure, [p. 131](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=147). The pressure is taken here as 101,325 Pa. The table is this book's calculation.

[^292-10]: Type D. *Études*, [p. 127](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=143).

[^293-1]: Type D. J. H. van 't Hoff, *Études de dynamique chimique* (Amsterdam: Frederik Muller, 1884), [p. 115](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=131). He sets the primes of the two constants below the line; they are raised here.

[^293-2]: Type D. *Études*, [p. 127](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=143).

[^293-3]: Type D. *Études*, [p. 128](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=144), [p. 130 with note 3](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=146) and [p. 131](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=147). The footnote cites Berthelot, *Mécanique chimique*, II, 77–79.

[^293-4]: Type D. The definition of $q$ and of the unit: *Études*, [p. 115](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=131) and [p. 131](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=147). The heat equivalent: van 't Hoff, *Lois de l'équilibre chimique dans l'état dilué, gazeux ou dissous*, Kongl. Svenska Vetenskaps-Akademiens Handlingar 21, no. 17 (Stockholm, 1886), [p. 53](https://archive.org/download/svenskavetenskap21kung2/svenskavetenskap21kung2.pdf#page=585), presented 14 October 1885. It prints $AR=(1/423.55)\times846.05=1.995$. The product with 846.05 is 1.998; 1.995 follows from 845.05, which the same memoir prints on [p. 14](https://archive.org/download/svenskavetenskap21kung2/svenskavetenskap21kung2.pdf#page=546) and [p. 20](https://archive.org/download/svenskavetenskap21kung2/svenskavetenskap21kung2.pdf#page=552), so 846.05 is a misprint. The memoir's [p. 3](https://archive.org/download/svenskavetenskap21kung2/svenskavetenskap21kung2.pdf#page=535) also names the concentrations of this reaction as the quantities of $2\,\mathrm{NO_2}$ and of $\mathrm{N_2O_4}$ in unit volume. The values of $R$ in calories are this book's arithmetic.

[^293-5]: Type D. *Études*, [p. 128](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=144), [p. 129](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=145) and [p. 130](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=146). The data of Berthelot, Ostwald and Horstmann are as he reports and cites them; their publications were not opened for this book.

[^293-6]: Type D. *Lois de l'équilibre chimique*, [p. 4 with note 1](https://archive.org/download/svenskavetenskap21kung2/svenskavetenskap21kung2.pdf#page=536), [p. 5](https://archive.org/download/svenskavetenskap21kung2/svenskavetenskap21kung2.pdf#page=537), [p. 6](https://archive.org/download/svenskavetenskap21kung2/svenskavetenskap21kung2.pdf#page=538) and [p. 7](https://archive.org/download/svenskavetenskap21kung2/svenskavetenskap21kung2.pdf#page=539).

[^293-7]: Type D. *Lois de l'équilibre chimique*, [p. 19](https://archive.org/download/svenskavetenskap21kung2/svenskavetenskap21kung2.pdf#page=551) and [p. 20](https://archive.org/download/svenskavetenskap21kung2/svenskavetenskap21kung2.pdf#page=552); the law at constant temperature, [pp. 14–17](https://archive.org/download/svenskavetenskap21kung2/svenskavetenskap21kung2.pdf#page=546). The arrangement of the steps, the abbreviation $\Lambda$ and the list of gaps are this book's.

[^293-8]: Type D. *Études*, [p. 131](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=147), which cites Deville and Troost as *C. r.* LXIV, 237. Their paper was not opened for this book.

[^293-9]: Type D. *Études*, [p. 132](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=148). The recomputation, the other values of $R$ and the rounding intervals are this book's.

[^293-10]: Type D. *Études*, [p. 133](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=149), which cites Berthelot and Ogier as *S. C.* XXXVII, 435. Their paper was not opened for this book. The analysis of the temperature in $b$ is this book's.

[^293-11]: Type D. *Études*, [p. 134](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=150).

[^294-1]: Type D. J. H. van 't Hoff, *Études de dynamique chimique* (Amsterdam: Frederik Muller, 1884), [p. 115](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=131) and [note 1 of p. 127](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=143).

[^294-2]: Type D. Svante Arrhenius, “Über die Reaktionsgeschwindigkeit bei der Inversion von Rohrzucker durch Säuren”, *Zeitschrift für physikalische Chemie* 4 (1889), 226–248, [p. 231](https://zenodo.org/records/1749766/files/article.pdf#page=6). The paper is signed at Leipzig, July 1889. The two primes of his $k$ are printed below the line.

[^294-3]: Type D. *Études*, [p. 116](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=132), [p. 117 with note 1](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=133) and [p. 118](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=134). The proofs of the two predictions and of the statement on p. 117 are written out by this book.

[^294-4]: Type D. *Études*, [pp. 112–114](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=128). Page 112 gives the limit of 100 °C and the row at 101 °C. Page 113 names Schwab for the two series on that page and the next. Arrhenius, [p. 229](https://zenodo.org/records/1749766/files/article.pdf#page=4), ascribes all three series to Schwab. The initials are those of the [list of abbreviations of the *Études*](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=28), which cites his work as *Bijdrage tot de kennis der estervorming*.

[^294-5]: Type D for the printed values: *Études*, [p. 113](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=129). Arrhenius's table of the same series, in units $10^4$ times smaller, gives 52.5 as van 't Hoff's calculated value at 90 °C, [p. 229](https://zenodo.org/records/1749766/files/article.pdf#page=4). The recomputed columns, the reconstruction of the constants, the comparison of shapes and the effect of one degree are this book's arithmetic.

[^294-6]: Type D. *Études*, [p. 161 with note 2](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=177) and [p. 162](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=178).

[^294-7]: Type D. *Études*, [pp. 162–164](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=178) and [p. 168](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=184). The unit of 92 kg is on [p. 115](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=131). The modern proofs are not claims about the past.

[^294-8]: Type D. *Études*, [p. 171](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=187) and [p. 172](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=188). Van 't Hoff cites Thomsen in *Poggendorff's Annalen* and his *Thermochemische Untersuchungen* III, 523, and Berthelot in *Comptes rendus* 71, 303, and *Essai de mécanique chimique* II, 417. These works were not opened for this book.

[^294-9]: Type D. *Études*, [p. 170](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=186), [p. 173](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=189) and [p. 174](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=190). The analysis of the condition at zero temperature and of $T^*$ is not a claim about the past.

[^295-1]: Type D. J. H. van 't Hoff, *Études de dynamique chimique* (Amsterdam: Frederik Muller, 1884), [p. 177](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=193). Pages of the *Études* are cited below by number.

[^295-2]: Type D. *Études*, [p. 178](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=194).

[^295-3]: Type D. *Études*, [pp. 179–180](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=195). Van 't Hoff quotes Mitscherlich, *Lehrbuch der Chemie*, 4th ed., 565. That book was not opened.

[^295-4]: Type D. *Études*, [pp. 180–181](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=196). He cites Pfeffer, *Osmotische Untersuchungen* (Leipzig, 1877).

[^295-5]: Type D. *Études*, [pp. 182–183](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=198). The modern proof is not a claim about the past.

[^295-6]: Type D. *Études*, [pp. 183–184](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=199). He cites Guldberg for the tension ratio and Raoult, *Comptes rendus* 94, 1517, for the freezing point; neither was opened for this section. The recomputation is this book's.

[^295-7]: Type D. *Études*, [p. 185](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=201).

[^295-8]: Type D. *Études*, [p. 186](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=202) and [p. 187](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=203). The product 2.0006 is this book's arithmetic.

[^295-9]: Type D. *Études*, [pp. 187–190](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=203). He cites Wiedemann in the *Journal für praktische Chemie* 9, 338, 345 and 350, and, for later observations, *Annalen der Physik* 17, 561. Neither was opened for this book.

[^295-10]: Type D. *Études*, [pp. 190–192](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=206). The modern derivation is this book's.

[^295-11]: Type D. *Études*, [p. 193](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=209). The print says “à moins que”, which reads “unless”; the sense requires “provided that”, and this book reads it so.

[^295-12]: Type D. *Études*, [pp. 193–194](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=209). The estimate of the neglected volume is this book's.

[^295-13]: Type D. *Études*, [pp. 194–195](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=210).

[^295-14]: Type D. *Études*, [p. 179](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=195) and [p. 195](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=211), against [p. 192](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=208) and [p. 196](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=212).

[^295-15]: Type D for his remark: *Études*, [p. 200](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=216). The integrals are not a claim about the past.

[^295-16]: Type D. *Études*, [pp. 196–197](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=212).

[^295-17]: Type D. *Études*, [p. 197](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=213). The reading of 2860 and the comparison at 60 °C are this book's.

[^295-18]: Type D. *Études*, [pp. 146–148](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=162). The table here gives the first and last readings; the print gives the others. Reicher's own publication, cited there as “D. R. 57”, was not opened.

[^295-19]: Type D. *Études*, [pp. 198–199](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=214). He writes the relation with 10,333 kg per atmosphere and 424 kgm per calorie. The derivation through $W$ is this book's.

[^295-20]: Type D. *Études*, [p. 201](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=217) and [p. 202](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=218).

[^295-21]: Type D. *Études*, [p. 202](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=218) and [p. 160](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=176), which cites Brodie and, for the heats, Berthelot's *Mécanique chimique* and a second source. Neither was opened.

[^295-22]: Type D. *Études*, [pp. 159–161](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=175). The sensitivity figures are this book's.

[^295-23]: Type D. *Études*, [p. 203](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=219). There the water passes from the iron heptahydrate to the magnesium hexahydrate, the opposite direction to the one used for the figures on pages 187 to 194.

[^295-24]: Type D. *Études*, [p. 204](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=220).

[^295-25]: Type D. *Études*, [pp. 205–206](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=221). He cites Thomsen, *Thermochemische Untersuchungen* III, 479; Berthelot, *S. C.* 38, 100; Braun, *Annalen der Physik* 5, 182; 16, 561; 17, 593; and for the table 17, 633. None of these was opened.

[^295-26]: Type D. *Études*, [p. 206](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=222). Braun's paper was not opened for this book.

[^295-27]: Type D. *Études*, [p. 207](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=223) (pages 22 and 825; Czapski, *Annalen der Physik* 21, 209, not opened) and [p. 203](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=219) (page 823). H. von Helmholtz, “Zur Thermodynamik chemischer Vorgänge. Zweiter Beitrag”, *Sitzungsberichte der Königlich Preussischen Akademie der Wissenschaften zu Berlin*, 1882, [p. 825](https://archive.org/download/sitzungsberichte1882deutsch/sitzungsberichte1882deutsch.pdf#page=273); Kronecker's paper is at [p. 823](https://archive.org/download/sitzungsberichte1882deutsch/sitzungsberichte1882deutsch.pdf#page=271). The paper of 2 February is the one of §27.8.

[^295-28]: Type D. Helmholtz, “Zweiter Beitrag”, [p. 825](https://archive.org/download/sitzungsberichte1882deutsch/sitzungsberichte1882deutsch.pdf#page=273).

[^295-29]: Type D. *Études*, [pp. 207–208](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=223).

[^295-30]: Type D. *Études*, [pp. 208–209](https://archive.org/download/etudesdedynamiqu00hoff/etudesdedynamiqu00hoff.pdf#page=224). This book's arithmetic reproduces the number; no uncertainty is given for the electromotive force.

[^296-1]: Type D. W. Pfeffer, [*Osmotische Untersuchungen. Studien zur Zellmechanik*](https://archive.org/details/b28095649) (Leipzig, 1877), pp. 23–27 (cell, filling, the added salts and the error of reading) and p. 110.

[^296-2]: Type D. J. H. van 't Hoff, *Lois de l'équilibre chimique dans l'état dilué, gazeux ou dissous*, Kongl. Svenska Vetenskaps-Akademiens Handlingar 21, no. 17 (presented 14 October 1885; Stockholm, 1886), [title page](https://archive.org/details/svenskavetenskap21kung2/page/n532/mode/1up); the article in the [*Archives néerlandaises* 20](https://archive.org/details/archivesneerland2018baum/page/n272/mode/1up), pp. 239–302; “Die Rolle des osmotischen Druckes in der Analogie zwischen Lösungen und Gasen”, [*Zeitschrift für physikalische Chemie* 1](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n486/mode/1up) (1887), pp. 481–508. The days on which copies of the first two prints circulated were not found.

[^296-3]: Type D. Stockholm memoirs, [p. 6](https://archive.org/details/svenskavetenskap21kung2/page/n537/mode/1up), equations (1) to (4). The sentence quoted follows equation (3). The two values of $A$: German paper, pp. 491–492; Stockholm memoirs, p. 46.

[^296-4]: Type D. Stockholm memoirs, [p. 7](https://archive.org/details/svenskavetenskap21kung2/page/n538/mode/1up) and [p. 8](https://archive.org/details/svenskavetenskap21kung2/page/n539/mode/1up). The footnote on p. 7 gives Pfeffer's book, Leipzig 1877. The corresponding passage of the Dutch article is at [p. 246](https://archive.org/details/archivesneerland2018baum/page/n279/mode/1up).

[^296-5]: Type D. German paper, [p. 481](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n486/mode/1up), Fig. 1, and [p. 482](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n487/mode/1up), Fig. 2.

[^296-6]: Type D. Stockholm memoirs, [p. 8](https://archive.org/details/svenskavetenskap21kung2/page/n539/mode/1up), with a drawing of cylinder and piston; German paper, [p. 483](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n488/mode/1up).

[^296-7]: Type D. Stockholm memoirs, p. 8; German paper, [p. 485](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n490/mode/1up). The German paper defines “ideale Lösungen” (“ideal solutions”, this book's translation) on p. 483 as those so dilute that the mutual action of the dissolved molecules, and the space they take, can be neglected.

[^296-8]: Type D. Stockholm memoirs, [p. 9](https://archive.org/details/svenskavetenskap21kung2/page/n540/mode/1up), after the footnote on p. 8 that cites Pfeffer p. 81; German paper, [p. 484](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n489/mode/1up), which cites p. 71. The quotients 2082/4 = 520.5 and 3075/6 = 512.5 round to the printed 521 and 513.

[^296-9]: Type D. Stockholm memoirs, [p. 10](https://archive.org/details/svenskavetenskap21kung2/page/n541/mode/1up).

[^296-10]: Type D. Stockholm memoirs, pp. 6–7 (cycle and equation (5)) and p. 10 (its use for the solution); the Dutch article, [p. 246](https://archive.org/details/archivesneerland2018baum/page/n279/mode/1up). The statement on the size of the neglected terms is this book's.

[^296-11]: Type D. Stockholm memoirs, pp. 10–11; German paper, [pp. 485–486](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n490/mode/1up), Fig. 3.

[^296-12]: Type D for the printed values. Stockholm memoirs, [p. 11](https://archive.org/details/svenskavetenskap21kung2/page/n542/mode/1up); Pfeffer, p. 85, Table 12, and the single runs on p. 114. The recomputation and the comparison of the figures are Type H.

[^296-13]: Type D. German paper, [p. 487](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n492/mode/1up). The recomputation is Type H.

[^296-14]: Type D. German paper, [pp. 487–488](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n492/mode/1up), citing Soret, *Archives des sciences physiques et naturelles* (3) 2, 48, and *Annales de chimie et de physique* (5) 22, 293. Soret's papers were not opened for this book. The remark on equilibrium is this book's.

[^296-15]: Type D. Stockholm memoirs, [p. 21](https://archive.org/details/svenskavetenskap21kung2/page/n552/mode/1up) and [p. 22](https://archive.org/details/svenskavetenskap21kung2/page/n553/mode/1up); the pattern of the cycle is on [p. 15](https://archive.org/details/svenskavetenskap21kung2/page/n546/mode/1up).

[^296-16]: Type D. Stockholm memoirs, *Une propriété générale de la matière diluée*, [pp. 44–45](https://archive.org/details/svenskavetenskap21kung2/page/n575/mode/1up), with the drawing of the two cylinders.

[^296-17]: Type D. The same memoir, [pp. 45–46](https://archive.org/details/svenskavetenskap21kung2/page/n576/mode/1up). The step with $r\neq1$ spells out the print's appeal to Henry's law.

[^296-18]: Type D. German paper, [pp. 488–490](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n493/mode/1up), Fig. 4. The exact logarithms are this book's.

[^296-19]: Type D. German paper, pp. 489 and [490](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n495/mode/1up).

[^296-20]: Type H. The value of $\rho$ is an assumption made for the estimate and is not a measurement. The compressibility of water is a standard modern value. The differences between Pfeffer's cells are on pp. 81 and 110 of his book.

[^297-1]: Type R for the two ties, Type D for the publications. E. Cohen, [*Jacobus Henricus van 't Hoff*](https://archive.org/details/jacobushenricus00cohegoog) (Leipzig, 1899), pp. 29–30, quoting van 't Hoff, “Wie die Theorie der Lösungen entstand”, a lecture of December 1893; J. H. van 't Hoff, “Raoult Memorial Lecture” (1902), in Chemical Society, [*Memorial Lectures Delivered before the Chemical Society 1901–1913*](https://archive.org/details/memoriallectures0002vari), p. 57. The publications used are W. Pfeffer, [*Osmotische Untersuchungen. Studien zur Zellmechanik*](https://archive.org/details/b28095649) (Leipzig, 1877); H. de Vries, [“Eine Methode zur Analyse der Turgorkraft”](https://archive.org/details/jahrbcherfrw14stra), *Jahrbücher für wissenschaftliche Botanik* 14 (year 1884 from the library record), from p. 427; F.-M. Raoult, [“Loi générale de congélation des dissolvants”](https://archive.org/details/s696id13665450), *Annales de chimie et de physique* (6) 2 (year 1884 from the library record), from p. 66. That no tie with Pfeffer was found is this book's statement about its own search.

[^297-2]: Type D. [*Kongl. Svenska Vetenskaps-Akademiens Handlingar* 21, no. 17](https://archive.org/details/svenskavetenskap21kung2/page/n532/mode/1up), title leaf; [*Archives néerlandaises* 20](https://archive.org/details/archivesneerland2018baum/page/n272/mode/1up), pp. 239–302; [*Zeitschrift für physikalische Chemie* 1](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n486/mode/1up), pp. 481–508, with the dateline on p. 508 and the issue date in the contents. The wrapper with 1885 and the volume title with 1886 are at [leaf n202](https://archive.org/details/archivesneerland2018baum/page/n202/mode/1up) and [leaf n4](https://archive.org/details/archivesneerland2018baum/page/n4/mode/1up).

[^297-3]: Type D. [*Zeitschrift* 1, p. 491](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n496/mode/1up); 0.08958 on [*Archives* 20, p. 256](https://archive.org/details/archivesneerland2018baum/page/n289/mode/1up) and [Stockholm p. 13](https://archive.org/details/svenskavetenskap21kung2/page/n544/mode/1up). The choice of density that reproduces 845.05 is this book's arithmetic. The misprint 846.05 on Stockholm p. 53 is treated in §29.3. The same page takes the unit from a proposal of Horstmann, citing *Berichte* 14, 1243, which was not opened for this book. The inference of this book is Type H.

[^297-4]: Not a claim about the past. Conversion by [NIST Special Publication 811, Appendix B.9](https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9).

[^297-5]: Type D. [*Zeitschrift* 1, pp. 491–492](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n496/mode/1up); [Stockholm p. 20](https://archive.org/details/svenskavetenskap21kung2/page/n551/mode/1up) and [*Archives* 20, pp. 242 and 267](https://archive.org/details/archivesneerland2018baum/page/n275/mode/1up) use 1/423.55.

[^297-6]: Type D. [*Archives* 20, p. 257](https://archive.org/details/archivesneerland2018baum/page/n290/mode/1up); [Stockholm p. 14](https://archive.org/details/svenskavetenskap21kung2/page/n545/mode/1up).

[^297-7]: Type D. [Pfeffer, pp. 23–24](https://archive.org/download/b28095649/b28095649.pdf#page=35) and Fig. 1, p. 5. Pfeffer's formulas are written here in this book's letters; the last term $S$ collects the barometer, level, capillary and outer-liquid terms of his $O=D-(b'\pm d'-c+e)$.

[^297-8]: Type D. [Pfeffer, p. 85, Table 12](https://archive.org/download/b28095649/b28095649.pdf#page=97), headed “Versuche mit 1procentiger Rohrzuckerlösung” (“experiments with 1 per cent cane sugar solution”, this book's translation); the separate runs are on [p. 114](https://archive.org/download/b28095649/b28095649.pdf#page=126). Handwritten figures in the margins of this scanned copy are a reader's additions and are not used.

[^297-9]: Type D. [Pfeffer, pp. 25–27](https://archive.org/download/b28095649/b28095649.pdf#page=37) and p. 110. The two heads are on p. 27.

[^297-10]: Type D. [Pfeffer, p. 25](https://archive.org/download/b28095649/b28095649.pdf#page=37) (error bound); [p. 80](https://archive.org/download/b28095649/b28095649.pdf#page=92) (“nur unter sich vergleichbar”), [p. 81](https://archive.org/download/b28095649/b28095649.pdf#page=93) and p. 110 (the two cells, at 13.6 to 16.1 degrees). Table 9 also gives a printed relative value 2.65 for 2.74 percent sugar that does not follow from its own head of 151.8 cm (2.84 follows); these concentration rows are not used in the comparison of 1887. The [Stockholm memoir, p. 9](https://archive.org/details/svenskavetenskap21kung2/page/n540/mode/1up), uses them for the proportionality of pressure to concentration.

[^297-11]: Type D. [*Zeitschrift* 1, p. 493](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n498/mode/1up). The difference column is this book's.

[^297-12]: Type D. The reading 50.5 mm is on [*Zeitschrift* 1, p. 482](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n487/mode/1up) and in the introductory passages of the two French texts ([*Archives* p. 247](https://archive.org/details/archivesneerland2018baum/page/n280/mode/1up), [Stockholm p. 8](https://archive.org/details/svenskavetenskap21kung2/page/n539/mode/1up)); 505 mm is on [*Archives* p. 272](https://archive.org/details/archivesneerland2018baum/page/n305/mode/1up) and [Stockholm p. 23](https://archive.org/details/svenskavetenskap21kung2/page/n554/mode/1up). Pfeffer's table gives 50.5 cm.

[^297-13]: Type D. [Pfeffer, pp. 26–27](https://archive.org/download/b28095649/b28095649.pdf#page=38): a solution “nach Gewichtsprocenten hergestellte” (“made by weight per cent”) with its content “in der Gewichtseinheit” (“in the unit of weight”, both this book's translation). The reading as per 100 g of solution and the computation of 1.0 percent are this book's. The inference of this book is Type H.

[^297-14]: Type D. [*Archives* 20, pp. 272–273](https://archive.org/details/archivesneerland2018baum/page/n305/mode/1up). The page prints 1,01 for 13.7 degrees.

[^297-15]: Type D. [De Vries, p. 431](https://archive.org/download/jahrbcherfrw14stra/jahrbcherfrw14stra.pdf#page=447).

[^297-16]: Type D. [De Vries, p. 453](https://archive.org/download/jahrbcherfrw14stra/jahrbcherfrw14stra.pdf#page=469) (three runs), [p. 479](https://archive.org/download/jahrbcherfrw14stra/jahrbcherfrw14stra.pdf#page=495) (second method and the error remark), [pp. 512–513](https://archive.org/download/jahrbcherfrw14stra/jahrbcherfrw14stra.pdf#page=528) (summary table; the formulas of cane and invert sugar are exchanged on p. 512).

[^297-17]: Type D. [*Archives* 20, p. 273](https://archive.org/details/archivesneerland2018baum/page/n306/mode/1up), which also names Donders and Hamburger as determiners of isotonic coefficients. Their publications were not opened.

[^297-18]: Type D. [*Archives* 20, p. 277](https://archive.org/details/archivesneerland2018baum/page/n310/mode/1up). Some other rows of this table use values of Donders and Hamburger.

[^297-19]: Type D. [*Zeitschrift* 1, p. 493](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n498/mode/1up), with the footnote “Eine Methode zur Messung der Turgorkraft, 512”; the printed title of de Vries's article has “Analyse”.

[^297-20]: Type D. [*Zeitschrift* 1, pp. 493–494](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n498/mode/1up). The completion of the converse is this book's. The inference of this book is Type H.

[^297-21]: Type D. [*Archives* 20, pp. 270–271](https://archive.org/details/archivesneerland2018baum/page/n303/mode/1up). The same cycle is in [Stockholm p. 22](https://archive.org/details/svenskavetenskap21kung2/page/n553/mode/1up). The page takes “le poids spécifique de l'eau” for that of the solution as well.

[^297-22]: Type D. [*Zeitschrift* 1, pp. 494–495](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n499/mode/1up).

[^297-23]: Type D. Raoult, [*Comptes rendus* 103, pp. 1125–1127](https://archive.org/details/comptes-rendus-hebdomadaires-academie-des-sciences_1886-12-06_103_23) (session of 6 December 1886) and [*Comptes rendus* 104, pp. 1430–1433](https://archive.org/details/comptes-rendus-hebdomadaires-academie-des-sciences_1887-05-21_104_21) (session of 23 May 1887); [*Zeitschrift* 1, p. 495](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n500/mode/1up). The German paper prints “Brommethyl” (methyl bromide) with the weight 109, which is that of Raoult's ethyl bromide, and its footnote on p. 494 gives volume XLIV for CIV.

[^297-24]: Type D. [*Archives* 20, pp. 273–274](https://archive.org/details/archivesneerland2018baum/page/n306/mode/1up); [*Zeitschrift* 1, p. 496](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n501/mode/1up).

[^297-25]: Type D. [Stockholm pp. 46–47](https://archive.org/details/svenskavetenskap21kung2/page/n577/mode/1up).

[^297-26]: Type D. [Stockholm p. 47](https://archive.org/details/svenskavetenskap21kung2/page/n578/mode/1up).

[^297-27]: Not a claim about the past for the units. The figure “égal à 100” for the ratio is Raoult's, [*Comptes rendus* 104, p. 1432](https://archive.org/details/comptes-rendus-hebdomadaires-academie-des-sciences_1887-05-21_104_21) (Type D).

[^297-28]: Type D. Raoult, *Annales* (6) 2, [p. 66](https://archive.org/details/s696id13665450) (definition), pp. 74 and 78–79 (formic acid and nitrobenzene tables), pp. 84–91 (normal values; the maximum molecular lowerings are tabulated on p. 91). The apparatus description, p. 93, stands in the next memoir of the same volume, Raoult, “Recherches sur le partage des acides et des bases par la méthode de congélation des dissolvants”.

[^297-29]: Type D. [Stockholm p. 48](https://archive.org/details/svenskavetenskap21kung2/page/n579/mode/1up) and [*Zeitschrift* 1, p. 497](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n502/mode/1up), with the footnotes to Berthelot, *Essai de mécanique chimique*, and Pettersson, *Journal für praktische Chemie* (2) 24, 129. Both printings cite volume “(6) XI” of the *Annales* for Raoult; the tables with these counts are in volume (6) 2.

[^297-30]: Type D. Raoult, *Annales* (6) 2, p. 68. Stockholm prints the freezing points 16.75, 8.52, 4.96 and 5.28 degrees; the German paper prints 16.7, 8.5, 4.9 and 5.3.

[^297-31]: Type D. [Stockholm pp. 48–49](https://archive.org/details/svenskavetenskap21kung2/page/n579/mode/1up). The quoted German of the reply reads “die Wärmequantität, welche beim Erstarren abgegeben wurde, obgleich nicht ganz die Zahl 13,2 erreichend, ist jedoch so naheliegend, dass Sie es kaum besser von einer solchen Substanz wie diesem Bromid erwarten können” (“the quantity of heat given out on solidification, although not quite reaching the number 13.2, is yet so close that you can hardly expect better from such a substance as this bromide”, this book's translation).

[^297-32]: Type D. Raoult, *Annales* (6) 2, p. 86: “l'abaissement moléculaire anormal 18,5” (“the abnormal molecular lowering 18.5”, this book's translation). The Stockholm sentence quoted at the end of the section is on [p. 48](https://archive.org/details/svenskavetenskap21kung2/page/n579/mode/1up) (Type D).

[^298-1]: Type D. J. H. van 't Hoff, [*Lois de l'équilibre chimique dans l'état dilué, gazeux ou dissous*](https://archive.org/details/svenskavetenskap21kung2/page/n545/mode/1up), Kongl. Svenska Vetenskaps-Akademiens Handlingar 21, no. 17 (presented 14 October 1885, Stockholm 1886), p. 14; [*Archives néerlandaises* 20](https://archive.org/details/archivesneerland2018baum/page/n290/mode/1up) (wrapper 1885, volume title 1886), p. 257.

[^298-2]: Type H. J. Walker, “Van't Hoff Memorial Lecture”, delivered 22 May 1913, in *Memorial Lectures Delivered before the Chemical Society 1901–1913* (London, 1914), [p. 266](https://archive.org/details/memoriallectures0002vari/page/n302/mode/1up). The words quoted are Walker's English; the review and its date were not opened.

[^298-3]: Type D. [Stockholm p. 50](https://archive.org/details/svenskavetenskap21kung2/page/n581/mode/1up); the footnote gives Arrhenius's memoirs as *Bihang till Kongl. Svenska Vetenskaps-Akademiens Handlingar* 8, nos. 13–14.

[^298-4]: Type D. J. H. van 't Hoff, “Die Rolle des osmotischen Druckes in der Analogie zwischen Lösungen und Gasen”, [*Zeitschrift für physikalische Chemie* 1](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n505/mode/1up) (1887), pp. 481–508, here pp. 500–501.

[^298-5]: Type D. [*Zeitschrift* 1, p. 501](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n506/mode/1up). The print spells the word “Jonen”.

[^298-6]: Type D. S. Arrhenius, “Über die Dissociation der in Wasser gelösten Stoffe”, [*Zeitschrift* 1, p. 631](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n636/mode/1up), with its header note on the Stockholm proceedings; [contents of volume 1](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n5/mode/1up) for the issue dates. The editorship is on the title page of volume 1.

[^298-7]: Type D. [Stockholm p. 25](https://archive.org/details/svenskavetenskap21kung2/page/n556/mode/1up).

[^298-8]: Type D for the printed values: [Stockholm pp. 25–26](https://archive.org/details/svenskavetenskap21kung2/page/n556/mode/1up), which names Raoult (*Comptes rendus* 87, p. 167) and, for the marked values, Wüllner and Helmholtz and Moser. The recomputed column is this book's.

[^298-9]: Type D. [Stockholm p. 26](https://archive.org/details/svenskavetenskap21kung2/page/n557/mode/1up).

[^298-10]: Type D. [*Zeitschrift* 1, pp. 502–503](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n507/mode/1up).

[^298-11]: Type D. [Stockholm p. 27](https://archive.org/details/svenskavetenskap21kung2/page/n558/mode/1up).

[^298-12]: Type D. Stockholm memoirs, [p. 4](https://archive.org/details/svenskavetenskap21kung2/page/n535/mode/1up), [p. 14](https://archive.org/details/svenskavetenskap21kung2/page/n545/mode/1up), [pp. 15–17](https://archive.org/details/svenskavetenskap21kung2/page/n546/mode/1up) and [p. 28](https://archive.org/details/svenskavetenskap21kung2/page/n559/mode/1up).

[^298-13]: Type D. [*Zeitschrift* 1, pp. 498–499](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n503/mode/1up), fig. 5. The statement of the arrangement in this book's signs is this book's.

[^298-14]: Type D. [*Zeitschrift* 1, pp. 500](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n505/mode/1up) and [502](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n507/mode/1up). The completion by integration along the family of equilibria is this book's wording of the paper's “Nach Integration”.

[^298-15]: Type D. [*Zeitschrift* 1, p. 505](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n510/mode/1up). The list of assumptions is this book's analysis.

[^298-16]: Type D. [Stockholm pp. 29–35](https://archive.org/details/svenskavetenskap21kung2/page/n560/mode/1up), read against [*Zeitschrift* 1, pp. 505–508](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n510/mode/1up). The French article was not compared for this point.

[^298-17]: Type D. [*Zeitschrift* 1, pp. 503–504](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n508/mode/1up); [Stockholm p. 29](https://archive.org/details/svenskavetenskap21kung2/page/n560/mode/1up).

[^298-18]: Type D. [Stockholm p. 30](https://archive.org/details/svenskavetenskap21kung2/page/n561/mode/1up). The ratios of largest to smallest quotient are this book's.

[^298-19]: Type D. [*Zeitschrift* 1, pp. 505–508](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n510/mode/1up), cases 1, 2 and 5; Stockholm [p. 31](https://archive.org/details/svenskavetenskap21kung2/page/n562/mode/1up) and [pp. 34–35](https://archive.org/details/svenskavetenskap21kung2/page/n565/mode/1up). The experimental authors are as the paper names them; their publications were not opened.

[^298-20]: Type D. [Stockholm pp. 32–33](https://archive.org/details/svenskavetenskap21kung2/page/n563/mode/1up). The recomputed columns are this book's.

[^298-21]: Type D. [*Zeitschrift* 1, pp. 506–507](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n511/mode/1up), cases 3 and 4; [Stockholm pp. 31–33](https://archive.org/details/svenskavetenskap21kung2/page/n562/mode/1up). The column $x/(1-x)$ and the spreads are this book's.

[^298-22]: Type D. [Stockholm pp. 33–34](https://archive.org/details/svenskavetenskap21kung2/page/n564/mode/1up).

[^298-23]: Type D. [*Zeitschrift* 1, p. 508](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n513/mode/1up); the summary table is [Stockholm p. 27](https://archive.org/details/svenskavetenskap21kung2/page/n558/mode/1up). The other tables of $i$ are on pp. 25–26. The paper cites Engel, *Comptes rendus* 102, p. 113, for the double salt. That the value 2 is in none of the memoir's tables is this book's observation.

[^298-24]: Type D. [Stockholm p. 35](https://archive.org/details/svenskavetenskap21kung2/page/n566/mode/1up).

[^298-25]: Type D. [*Zeitschrift* 1, p. 508](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n513/mode/1up). The memoir's sentence is on [p. 35](https://archive.org/details/svenskavetenskap21kung2/page/n566/mode/1up). The percentages, the ratios and the value for $i=1$ in case 6 are this book's; the values for $i=1$ in cases 2, 5 and 7 follow from what the memoir prints.

[^298-26]: Type D. S. Arrhenius, “Über den Gefrierpunkt verdünnter wässeriger Lösungen”, [*Zeitschrift* 2](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n506/mode/1up) (1888), pp. 491–492.

[^298-27]: Type D. J. H. van 't Hoff and L. Th. Reicher, “Über die Dissociationstheorie der Elektrolyte”, [*Zeitschrift* 2](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2/page/n808/mode/1up) (1888), pp. 777–781.
