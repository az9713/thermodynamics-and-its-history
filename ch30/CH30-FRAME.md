# Chapter 30 writing frame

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

### Notes of the chapter head

[^300-1]: Type D. J. H. van 't Hoff, “Die Rolle des osmotischen Druckes in der Analogie zwischen Lösungen und Gasen”, [*Zeitschrift für physikalische Chemie* 1](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n506/mode/1up) (1887), 481–508, pp. 501–503. The print gives no date for the letter.

[^300-2]: Type D. S. Arrhenius, “Über die Dissociation der in Wasser gelösten Stoffe”, *Zeitschrift für physikalische Chemie* 1 (1887), 631–648, from communications to the Swedish Academy of 8 June and 9 November 1887; the table is on pp. 634–636. It lists 90 substances, 86 of them with both values.

[^300-3]: Type D. M. Planck, “Über die molekulare Konstitution verdünnter Lösungen”, *Zeitschrift für physikalische Chemie* 1 (1887), 577–582, October 1887. The longer memoir of July 1887 names Arrhenius (*Annalen der Physik und Chemie* 32, p. 503, note 3); see §30.4.

# Part 2. Writing and assembly instructions

The reader does not see this part.

| Section | Title | Equation range | Constraint and join |
|---|---|---|---|
| 30.1 | Stockholm and Uppsala, 1883–1884. The part that conducts | (30.1)–(30.60) | Picks up the letter of §29.8 and goes back to the thesis. Defines ion, electrolyte, conductivity, transport number. Ends with no absolute fraction. |
| 30.2 | Würzburg, Graz and Stockholm, 1886–1887. Two ways to count | (30.61)–(30.120) | The count and its premises. Ends before the table. |
| 30.3 | Stockholm, June to November 1887. Ninety substances | (30.121)–(30.180) | The table and the additive properties. Ends with what fixes $\alpha$. |
| 30.4 | Kiel, 1887. Molecules counted by entropy | (30.181)–(30.240) | The count without electricity. Ends with the law of mass action in solution. |
| 30.5 | Leipzig and Amsterdam, 1888. The dilution law | (30.241)–(30.300) | The split as an equilibrium; strong electrolytes. Ends with ions in motion. |
| 30.6 | Leipzig, July 1888. Two ions that must travel together | (30.301)–(30.360) | Diffusion and junction. Ends with the electrodes. |
| 30.7 | Berlin and Leipzig, 1889. A cell made of one salt | (30.361)–(30.420) | Voltage as free energy. Ends with time. |
| 30.8 | Leipzig, 1889, and Berlin, 1892. What fixes a rate, and what a proof is worth | (30.421)–(30.480) | The rate formula; the exchange of 1892; the question of Chapter 31. |

## Shared results with fixed tags

The section named first proves the result and prints it in this form. The other sections cite the tag.

| Tag | Result | Premises |
|---|---|---|
| (30.1) | $\kappa=\mathsf F\,(z_+u_+c_++z_-u_-c_-)$ | speed proportional to field; ions independent |
| (30.2) | $t_\pm=z_\pm u_\pm c_\pm/(z_+u_+c_++z_-u_-c_-)$ | as (30.1) |
| (30.3) | $\Lambda=\alpha\,\mathsf F\,(\nu_+z_+u_++\nu_-z_-u_-)$ | as (30.1); one salt; only split units conduct |
| (30.61) | $i=1+(g-1)\alpha$ | one kind of split, no association; equals (29.438) |
| (30.62) | $\alpha=\Lambda/\Lambda_0$ | (30.3) and mobilities that do not change with dilution (A6) |
| (30.63) | $\mu_j=\mu_j^\circ+RT\ln(c_j/c^\circ)$ | ideal dilute solution (A1) |
| (30.64) | $\mu_w=\mu_w^*-RT\sum_jn_j/n_w$ | (30.63), Gibbs–Duhem, first order in the solute |
| (30.65) | $T_0-T=K_f\,i\,m$, $K_f=RT_0^2M_w/L$ | (30.64); pure ice (A4); constant $L$, small lowering (A5) |
| (30.66) | $\Pi=i\,cRT$ | (30.64); solvent volume independent of pressure |
| (30.181) | $\sum_j\nu_j\,\partial\Phi/\partial n_j=0$, $\Phi=S-(U+pV)/T$ | fixed $T$, $p$; a reversible reaction |
| (30.189) | $U=n_wu_w+\sum_jn_ju_j$ and the same form for $V$, with $u_j$ functions of $T$, $p$ only | Planck's premise of dilution |
| (30.241) | $K=\nu_+^{\nu_+}\nu_-^{\nu_-}\,\dfrac{\alpha^{g}(c/c^\circ)^{g-1}}{1-\alpha}$ | A1; no intermediate ion (A2); ions of water neglected (A3) |
| (30.242) | $\dfrac{\alpha^2c}{(1-\alpha)c^\circ}=K$ | (30.241) with $\nu_+=\nu_-=1$ |
| (30.243) | $\alpha\simeq\sqrt{Kc^\circ/c}$ | (30.242) with $\alpha\ll1$ |
| (30.306) | $J_\pm=-D_\pm\bigl(\nabla c_\pm\pm z_\pm c_\pm\,\mathsf F\nabla\varphi/RT\bigr)$ | A1; one friction for both forces; no flow of water |
| (30.307) | $D_\pm=RTu_\pm/(z_\pm\mathsf F)$ | the same friction |
| (30.312) | $\nabla\varphi=-\dfrac{RT}{\mathsf F}\,\dfrac{D_+-D_-}{z_+D_++z_-D_-}\,\nabla\ln c$ | (30.306), neutrality, no current, full split |
| (30.313) | $J=-D\nabla c$, $D=\dfrac{D_+D_-(z_++z_-)}{z_+D_++z_-D_-}$ | as (30.312) |
| (30.318) | $\varphi_{\rm II}-\varphi_{\rm I}=\dfrac{RT}{\mathsf F}\Bigl(\dfrac{t_+}{z_+}-\dfrac{t_-}{z_-}\Bigr)\ln\dfrac{c_{\rm I}}{c_{\rm II}}$ | as (30.312); constant $D_\pm$; one salt |
| (30.368) | $\mathcal E=t_+\,\dfrac{g}{\nu_+z_+}\,\dfrac{RT}{\mathsf F}\ln\dfrac{c_{\rm I}}{c_{\rm II}}$ | electrodes reversible to the anion; (30.318); full split. With electrodes reversible to the cation, $t_-$ and $\nu_-z_-$ |
| (30.421) | $k(T_2)=k(T_1)\exp\bigl[A(T_2-T_1)/(T_1T_2)\bigr]$ | regularity of 1889; no proof |
| (30.422) | $E_a=RT^2\,d\ln k/dT$ | definition; $A=E_a/R$ if $E_a$ is constant |

The labels A1 to A6 are those of REPORT 34.1 and are for the writers. REPORT 34.3, part E.1, uses the same labels with other meanings. In the text, name each premise in words.

Every episode has its own numbered notes, beginning with its opening evidence. Declare a local use of a symbol in the paragraph and in the final symbol table. Eight worked exercises, one a section, are listed in `CH30-PLAN.md`, section 8.
