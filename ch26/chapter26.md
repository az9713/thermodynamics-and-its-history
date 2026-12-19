## Chapter 26. The continuity of gas and liquid

**Years.** 1861, 1869–1875, 1877, 1880, 1908 and 1910.

**Places.** Belfast, Bonn, Edinburgh, Heidelberg, Leiden, London, St Petersburg and Amsterdam.

**Persons.** Johannes Diderik van der Waals (1837–1923), Rudolf Clausius, James Clerk Maxwell and Dmitri Mendeleev. Thomas Andrews (1813–1885) and James Thomson (1822–1892) worked on the curves. Pieter Leonard Rijke supervised the Leiden dissertation. Heike Kamerlingh Onnes (1853–1926) led the later experiments on helium.[^260-1]

### The question

When can gas and liquid be joined by a continuous change, and what do molecular forces determine about this change?

The periodic table compared different substances. Thomas Andrews put one substance, carbonic acid, in a tube and looked for the surface between its gas and its liquid. The surface weakened, flattened and disappeared as he raised the temperature. He read his report to the Royal Society on Thursday 17 June 1869. The curves showed where a small change in pressure could still produce a large change in volume after the visible boundary had gone.[^260-2]

The chapter starts from those measurements and asks three questions about the curves. Clausius's virial theorem relates average kinetic energy to the forces at the vessel walls and between particles. Van der Waals gives separate terms for attraction and molecular size, and asks where a single temperature and pressure unite the roots of his equation. Maxwell determines the pressure at which the gas and liquid occupy the same vessel in equilibrium. The coexistence rule requires an equilibrium condition even when the equation of state is specified.[^260-3]

### Results used from earlier chapters

- §§14.2, 14.3, 14.6 and 14.7 give Regnault’s thermometry, vapour-pressure measurements and tests of Boyle–Mariotte.
- §§18.4, 18.6, 18.7 and 18.9 give throttling measurements, the absolute temperature scale and the energy and entropy balances used here.
- §§20.6, 20.7, 20.9, 22.1 and 22.8 give the kinetic pressure, mean free path and classical equilibrium results.
- §25.8 passes from differences between elements to the visible boundary between two phases of one substance.

### Results

| Result | Status | Episode |
|---|---|---|
| Mean kinetic energy equals the negative half of the mean force moment when the endpoint term vanishes. A vessel under uniform normal pressure contributes $3pV/2$ to that virial. | Exact mechanical identity with stated limiting and boundary conditions. | 26.2 |
| $(p+a/v^2)(v-b)=RT$ in modern molar notation. With constant $a,b>0$, its critical point has volume $3b$, pressure $a/(27b^2)$, and temperature $8a/(27Rb)$. | Model with dilute motivation. The critical constants follow exactly inside the model. | 26.4–26.5 |
| At two coexisting volumes $v_l,v_g$, $\int_{v_l}^{v_g}[p(v,T)-p_s]\,dv=0$. | Exact for the specified equilibrium of a pure substance and a consistent homogeneous free-energy model. Use of a particular cubic is an approximation. | 26.7 |

### Notation and units

| Symbol | Book meaning | Units and historical distinctions |
|---|---|---|
| $p,p_s,p_c$ | Absolute mechanical pressure, saturation pressure, critical pressure | Pa in converted results. An explicit $p_{\rm air}$ or $p_{\rm proxy}$ labels the Andrews comparison, in practical atmospheres. |
| $V,v,n,N$ | Vessel volume, molar volume $V/n$, amount in moles, molecule count | m³, m³/mol, mol, dimensionless count. In thesis quotations $v$ is the volume of a specified quantity in the author's units. |
| $T,t,\tau$ | Absolute temperature, Celsius reading, time | K, °C, s. The model replaces the historical $R(1+\alpha t)$ by the molar constant multiplying absolute $T$ after converting the scale and normalizing the amount. Clausius's time $t$ and Maxwell's energy $T$ appear only in old notation. |
| $K,I,\langle\cdot\rangle_\tau$ | Translational kinetic energy, $\sum_i m_i\lvert\mathbf r_i\rvert^2$, time average over an interval of length $\tau$ | J, kg·m², corresponding average unit. Keep the endpoint term before taking limits. |
| $\mathbf r_i,\mathbf F_i,r_{ij},\phi(r)$ | Molecular position, total force, pair separation, scalar attraction positive inward | m, N, m, N. For a central pair potential $u(r)$, positive $u'(r)$ draws a pair closer. |
| $R,a,b$ | Molar gas constant, attraction coefficient, covolume | J/(mol·K), Pa·m⁶/mol², m³/mol. Original Clausius, van der Waals, and Mendeleev letters retain their printed symbols in quotations. |
| $d,v_{\rm particle},B_2(T)$ | Hard-sphere contact diameter, one particle's physical volume, second virial coefficient | m, m³, m³/mol in the pressure expansion expressed in molar density. Label explicitly any per-particle form. |
| $f,\ g,\ v_l,\ v_g$ | Molar Helmholtz function, $f+pv$ at fixed applied $p$, coexisting liquid and gas volumes | J/mol, J/mol, m³/mol, m³/mol. Later phase equilibrium uses more than one independently varied amount. |
| $p_r,v_r,T_r$ | Critical-scaled pressure, molar volume and absolute temperature | Dimensionless. Write $Z=pv/(RT)$ when used. |

Historical numerical work retains metres or millimetres of mercury, Celsius readings and the authors' normalization of relative volumes. Modern comparison units are 101325 Pa per standard atmosphere, 273.15 K for 0°C, and about 133.322 Pa for 1 mm Hg. Gravitational kilograms per square metre are converted using $g_0=9.80665\,\mathrm{m\,s^{-2}}$. A litre is $10^{-3}\,\mathrm{m^3}$, a cubic centimetre $10^{-6}\,\mathrm{m^3}$.[^260-4]

## 26.1 Thursday 17 June 1869, London — the vanishing surface

### Situation

Thomas Andrews read his Bakerian Lecture three days after the Royal Society received it. In the Belfast apparatus that supplied his numbers, a screw drove water against two columns of mercury. On one side the mercury compressed carbonic acid, the contemporary name for carbon dioxide. On the other it compressed dry air. The two gases stayed in separate glass tubes and their temperatures could be held at different values. The two movable columns put the force of the common water on both specimens. The height of the mercury and the volume above it were open to view.[^261-1]

The work was already public in fragments. At the British Association in 1861 Andrews had reported that several gases had shown no visible liquefaction under his compression. In the 1863 edition of William Allen Miller's textbook a private letter from Andrews reported a different experiment on carbonic acid. When the sample was partly condensed and the bath was gradually heated, the dividing surface “became fainter, lost its curvature, and at last disappeared”. Little changes in pressure or temperature near this condition produced flickering striae in the tube. His letter supplied the observation. The lecture supplied the apparatus, numerical comparisons, and a way to test whether the loss of the dividing surface was a special property of the substance.[^261-1]

Andrews credited a maker in the city where he did the work. In the note to his pressure screw he wrote, “The first apparatus was constructed for me by Mr. J. Cumine, of Belfast”, then acknowledged Cumine's mechanical skill and suggestions. A single pressure screw had grown into two connected sides. Movable mercury made the gas chambers communicate mechanically without mixing their contents. Water jackets around the glass capillaries allowed him to alter the temperature of the carbonic acid while continuing to read the air comparator. Optical access distinguished an interface from a rapid change of density with no visible interface.[^261-2]


<figure id="fig26-1" class="fig gallery">
<a href="img/andrews-portrait.jpg"><img src="img/andrews-portrait.jpg" alt="Thomas Andrews with reproduced signature" width="1411" height="2402"></a>
<a href="img/andrews-apparatus.jpg"><img src="img/andrews-apparatus.jpg" alt="Bakerian Lecture Plate LXIII, comparative pressure apparatus" width="1575" height="2129"></a>
<figcaption><strong>Fig. 26.1.</strong> Thomas Andrews, from the frontispiece published in 1889 with a reproduction of his signature. The photographer is unlisted. <a href="https://archive.org/download/cu31924012212019/page/n7/mode/1up" style="display:inline">1889 frontispiece, IA direct n7</a>. <a href="https://catalogues.royalsociety.org/CalmView/Record.aspx?id=IM%2F000102&amp;src=CalmView.Catalog" style="display:inline">Royal Society IM/000102</a>. <a href="https://commons.wikimedia.org/wiki/File:Andrews_Thomas.jpg" style="display:inline">PDM derivative</a>. W. H. Wesley&#x27;s lithograph from the 1869 Bakerian Lecture. Fig. 6 shows the compound pressure apparatus. Andrews credited the Belfast maker J. Cumine for constructing the first apparatus and for his suggestions. The Notre Dame teaching copy reproduces the period print. <a href="https://www3.nd.edu/~powers/ame.20231/andrews1869.pdf#page=17" style="display:inline">1869 first print, Notre Dame PDF p. 17</a>.</figcaption>
</figure>
### Work

#### Relating the two readings

**The reference volume.** [Measured finding.] Andrews first attached a volume to the amount in each tube. He expanded the sample to one of two marks in a broader limb and allowed it to come to rest. Weighing the mercury that filled the tube to each mark supplied a capacity. He corrected mercury density for its temperature and the vessel for its small change of capacity. Pressure at the gas face came from the barometer minus the difference in mercury levels. For this reference measurement the gas was near ordinary pressure. Under the dilute comparison law for a fixed amount of gas, volume is proportional to the temperature factor and inversely proportional to pressure. Denote the capacity at a comparison mark by $C$, the pressure there in equivalent millimetres of mercury by $H$, the measured temperature in Celsius by $t$, and the historical expansion coefficient by $\alpha$. The reference volume $V_0$ for 0°C and 760 mm is determined by equating $HC/(1+\alpha t)$ to $760V_0$. Thus

$$
 V_0=C\,\frac{H}{760}\,\frac{1}{1+\alpha t}.
 \tag{26.1}
$$

Each mark gives its own $V_0$. Andrews used both. The reference measurements for his worked air sample give 0.3124 and 0.3122 cm³, with mean 0.3123 cm³. The carbonic-acid values are 0.3096 and 0.3094 cm³, with mean 0.3095 cm³. Compressing a sample to a shorter length puts its upper gas column in the calibrated capillary. The printed mean volume per millimetre is 0.00002477 cm³ for the air tube and 0.00003376 cm³ for the carbonic-acid tube. Andrews used the measured local capacity and a correction for the small closed tip. The difference between the two initial volume determinations demonstrates agreement in the calibration under those conditions. It cannot decide how much the capillary volume increases under the highest internal pressures.[^261-2][^261-3]

**Transfer of pressure.** [Reconstruction.] Let $p_{\rm air}$ and $p_{\rm proxy}$ be the pressures assigned to air and carbonic acid by the reduction. The bottom ends of the mercury columns are mechanically linked by the water. If the mercury surface on the carbonic-acid side stands higher, its gas pressure is lower by the weight per unit area of the excess mercury column. Include the differential capillary depression in the signed, net height difference $\Delta h$. For hydrostatic pressure, a column of height $\Delta h$ and cross-sectional area $A_{\rm tube}$ has weight $\rho_{\rm Hg}g A_{\rm tube}\Delta h$. Dividing by $A_{\rm tube}$ gives the pressure difference. With $\Delta h$ expressed as an equivalent height in mm at the reference conditions, the measured difference is expressed in the same units as the reference atmosphere:

$$
 p_{\rm proxy}=p_{\rm air}-\rho_{\rm Hg}g\Delta h,\qquad
 \frac{p_{\rm proxy}}{p_0}
 =\frac{p_{\rm air}}{p_0}-\frac{\Delta h}{760\ {\rm mm}},
 \qquad p_0=\rho_{\rm Hg}g(760\ {\rm mm}).
 \tag{26.2}
$$

For a fixed amount of air at the reading temperature $t_{\rm air}$, (26.1) gives the volume at one atmosphere as $V_{0,{\rm air}}(1+\alpha_{\rm air}t_{\rm air})$. Dividing it by the compressed air volume $V_{\rm air}$ gives an estimate of $p_{\rm air}/p_0$ as long as the comparison is made using Boyle–Mariotte's law. Andrews denoted the reciprocal of the resulting corrected pressure ratio by $\delta$. He divided the compressed carbonic-acid volume by its own one-atmosphere volume at its reading temperature $t_{\rm CO_2}$ to obtain $\epsilon$. His ordinate $l$ is the volume to which 17,000 reference volumes at 0°C and one atmosphere reduce. Substituting the definition of $\epsilon$ expresses the same ratio without mixing the two reference temperatures:

$$
\begin{aligned}
\frac{1}{\delta}
 &=\frac{V_{0,{\rm air}}(1+\alpha_{\rm air}t_{\rm air})}{V_{\rm air}}
 -\frac{\Delta h}{760\ {\rm mm}},\qquad
 \epsilon=\frac{V_{\rm CO_2}}{V_{0,{\rm CO_2}}(1+\alpha_{\rm CO_2}t_{\rm CO_2})},
 \\
&l=\frac{17000 V_{\rm CO_2}}{V_{0,{\rm CO_2}}}
 =17000(1+\alpha_{\rm CO_2}t_{\rm CO_2})\epsilon.
\end{aligned}
\tag{26.3}
$$

The paper uses $\alpha_{\rm air}=0.00366$ and $\alpha_{\rm CO_2}=0.0037$ per Celsius degree in its reference-volume work. In its numerical example Andrews prints the already rounded factors 1.0394 and 1.0489. Use these to reconstruct the arithmetic printed on pp. 580–581.[^261-3]

**One reduction.** [Measured finding.] The air length 272.9 mm at 10.76°C corresponds to 0.006757 cm³. The net mercury difference, after allowance for the unequal capillary depression, is 178 mm. The carbonic-acid length 124.6 mm at 13.22°C corresponds to 0.004211 cm³. The lengths become pressures and relative volumes by (26.3):

$$
 \begin{aligned}
 \frac{p_{\rm air}}{p_0}&=\frac{0.3123(1.0394)}{0.006757}
 \simeq48.03975,\\
 \frac{p_{\rm proxy}}{p_0}&=\frac{p_{\rm air}}{p_0}-\frac{178}{760}
 \simeq47.80554,\\
 \frac{1}{\epsilon}&=\frac{0.3095(1.0489)}{0.004211}
 \simeq77.09203,\qquad l=17000\,\frac{0.004211}{0.3095}\simeq231.3.
 \end{aligned}
 \tag{26.4}
$$

The printed result is about 47.8 atmospheres and a carbonic-acid volume about $1/77.09$ of its one-atmosphere volume at the same temperature. This example is separate from the first line of Table I. The first line has a pressure proxy of 47.50 and inverse volume fraction 76.16.[^261-3][^261-4]

**What the readings constrain.** [Measured uncertainty.] The cathetometer threshold stated by Andrews is less than 0.05 mm. Multiplying 0.05 mm by the mean capillary volume per millimetre gives a reading contribution of approximately $1.24\times10^{-6}$ cm³ on the air side and $1.69\times10^{-6}$ cm³ on the carbonic-acid side. These are only proxies for the local capacities. A bound on the air reading alone can be propagated through the reciprocal. Let $r=p_{\rm air}/p_0$, $\Delta V>0$ be a bound for the air-volume reading and set the reference numerator to its nominal value. The greater of the two deviations occurs at $V_{\rm air}-\Delta V$:

$$
 \frac{V_{0,{\rm air}}(1+\alpha_{\rm air}t_{\rm air})}{V_{\rm air}-\Delta V}-r
 =r\,\frac{\Delta V}{V_{\rm air}-\Delta V}
 \simeq 0.0088.
 \tag{26.5}
$$

This is in units of $p_0$. The reciprocal sensitivity to the observed reference-volume spread is a separate question. If the two measured reference air volumes bracket the relevant value, their half difference of 0.0001 cm³ would contribute about $48.04(0.0001/0.3123)=0.0154$ further units of $p_0$ with all other inputs fixed. Those are different contributions from the deviations of compressed air from Boyle–Mariotte's law and from the distension of the capillary under internal pressure. Andrews says explicitly that he had not used the compression of air to find the actual pressure under those corrections. He also reports small nonabsorbed gas residues in the carbonic-acid sample after purification. His results permit a traceable pressure proxy, but no justified combined uncertainty for the true pressure.[^261-2][^261-3][^261-8]


<figure id="fig26-2" class="fig gallery">
<a href="img/andrews-isotherms.jpg"><img src="img/andrews-isotherms.jpg" alt="Andrews&#x27;s CO₂ isotherms" width="1411" height="2402"></a>
<figcaption><strong>Fig. 26.2.</strong> Andrews&#x27;s original comparison, as reprinted in 1889. The reprint turns the diagram sideways compared with the 1869 first print, so the compressed-air comparator scale marked ATM runs up the displayed page. The dashed curves show the perfect-gas comparison. <a href="https://archive.org/download/cu31924012212019/page/n393/mode/1up" style="display:inline">1889 *Scientific Papers*, p. 308, direct n393</a>.</figcaption>
</figure>
#### What changed across the six isotherms

**The measurements.** [Measured finding.] The table transcribes the six principal series and the appendix. Pressure across the original graph is the corrected air compression $1/\delta$, in practical atmospheres, and volume up the graph is $l$. The dashed curves there give the perfect-gas comparison. Values of $t$ and $t'$ show that each isotherm groups readings within a small band about a stated temperature. The appendix of the article gives no scale ordinate. The published $l$ values are retained. Calculating $l$ from the rounded printed columns in (26.3) is a check on their consistency, rather than a second experiment.[^261-4]

| Series | $1/\delta$ | Air °C | $1/\epsilon$ | CO₂ °C | $l$ |
|---|---:|---:|---:|---:|---:|
| I | 47.50 | 10.75 | 76.16 | 13.18 | 234.1 |
| I | 48.75 | 10.86 | 80.43 | 13.18 | 221.7 |
| I | 48.89 | 10.86 | 80.96 | 13.09 | 220.3 |
| I | 49.00 | 10.86 | 105.9 | 13.09 | 168.2 |
| I | 49.08 | 10.86 | 142.0 | 13.09 | 125.5 |
| I | 49.15 | 10.86 | 192.3 | 13.09 | 92.7 |
| I | 49.28 | 10.86 | 268.8 | 13.09 | 66.3 |
| I | 49.45 | 10.86 | 342.8 | 13.09 | 52.0 |
| I | 49.63 | 10.86 | 384.9 | 13.09 | 46.3 |
| I | 50.15 | 10.86 | 462.9 | 13.09 | 38.5 |
| I | 50.38 | 10.86 | 471.5 | 13.09 | 37.8 |
| I | 54.56 | 10.86 | 480.4 | 13.09 | 37.1 |
| I | 75.61 | 10.86 | 500.7 | 13.09 | 35.6 |
| I | 90.43 | 10.86 | 510.7 | 13.09 | 34.9 |
| II | 48.76 | 8.63 | 67.25 | 21.46 | 272.9 |
| II | 60.05 | 8.70 | 114.7 | 21.46 | 160.0 |
| II | 60.29 | 8.70 | 174.8 | 21.46 | 105.0 |
| II | 60.55 | 8.70 | 240.5 | 21.46 | 76.3 |
| II | 61.00 | 8.70 | 367.7 | 21.46 | 49.9 |
| II | 62.21 | 8.70 | 440.0 | 21.46 | 41.7 |
| II | 62.50 | 8.70 | 443.3 | 21.46 | 41.4 |
| III | 54.79 | 11.59 | 80.55 | 31.17 | 235.4 |
| III | 55.96 | 11.59 | 83.39 | 31.22 | 227.4 |
| III | 57.18 | 11.58 | 86.58 | 31.15 | 219.0 |
| III | 58.46 | 11.55 | 90.04 | 31.19 | 210.6 |
| III | 59.77 | 11.41 | 93.86 | 31.18 | 202.0 |
| III | 61.18 | 11.40 | 98.07 | 31.20 | 193.3 |
| III | 62.67 | 11.44 | 103.1 | 31.19 | 183.9 |
| III | 64.27 | 11.76 | 109.6 | 31.13 | 173.0 |
| III | 65.90 | 11.73 | 116.2 | 31.19 | 163.2 |
| III | 67.60 | 11.63 | 124.4 | 31.15 | 152.4 |
| III | 69.39 | 11.55 | 134.5 | 31.03 | 140.9 |
| III | 71.25 | 11.40 | 147.8 | 31.06 | 128.2 |
| III | 73.26 | 11.45 | 169.0 | 31.09 | 112.2 |
| III | 73.83 | 13.00 | 174.4 | 31.08 | 108.7 |
| III | 75.40 | 11.62 | 311.1 | 31.06 | 60.9 |
| III | 77.64 | 11.65 | 369.1 | 31.06 | 51.3 |
| III | 79.92 | 11.16 | 383.0 | 31.10 | 49.4 |
| III | 82.44 | 11.23 | 395.7 | 31.07 | 47.9 |
| III | 85.19 | 11.45 | 405.5 | 31.05 | 46.7 |
| IV | 57.38 | 12.10 | 85.90 | 32.50 | 221.7 |
| IV | 71.52 | 12.15 | 140.3 | 32.34 | 135.6 |
| IV | 73.60 | 12.30 | 156.0 | 32.45 | 122.0 |
| IV | 74.02 | 12.30 | 159.9 | 32.46 | 119.1 |
| IV | 76.25 | 12.40 | 191.7 | 32.38 | 99.3 |
| IV | 78.52 | 12.50 | 311.8 | 32.48 | 61.1 |
| IV | 79.77 | 12.35 | 351.3 | 32.54 | 54.2 |
| IV | 84.90 | 12.35 | 387.8 | 32.75 | 49.1 |
| V | 56.90 | 15.68 | 82.72 | 35.49 | 232.5 |
| V | 59.34 | 15.70 | 88.94 | 35.54 | 216.2 |
| V | 62.15 | 15.66 | 96.41 | 35.52 | 199.5 |
| V | 65.23 | 15.66 | 106.0 | 35.51 | 181.4 |
| V | 68.66 | 15.75 | 118.4 | 35.47 | 162.4 |
| V | 72.45 | 15.79 | 135.1 | 35.48 | 142.3 |
| V | 76.58 | 15.52 | 161.2 | 35.55 | 119.3 |
| V | 81.28 | 15.61 | 228.0 | 35.55 | 84.4 |
| V | 86.60 | 15.67 | 351.9 | 35.48 | 54.6 |
| V | 89.52 | 15.67 | 373.7 | 35.50 | 51.5 |
| V | 92.64 | 15.64 | 387.9 | 35.61 | 49.6 |
| V | 99.57 | 15.61 | 411.0 | 35.55 | 46.8 |
| V | 107.6 | 15.47 | 430.2 | 35.53 | 44.7 |
| VI | 62.60 | 15.67 | 86.45 | 47.95 | 231.5 |
| VI | 68.46 | 15.79 | 99.39 | 48.05 | 201.4 |
| VI | 75.58 | 15.87 | 117.8 | 48.12 | 170.0 |
| VI | 84.35 | 15.91 | 146.8 | 48.25 | 136.5 |
| VI | 95.19 | 15.83 | 198.5 | 48.13 | 100.8 |
| VI | 109.4 | 16.23 | 298.4 | 48.25 | 67.2 |
| Appendix | 48.15 | 12.42 | 75.00 | 15.76 | — |
| Appendix | 53.04 | 11.13 | 92.53 | 16.45 | — |
| Appendix | 47.45 | 11.50 | 64.14 | 31.91 | — |
| Appendix | 71.75 | 13.10 | 148.5 | 31.65 | — |
| Appendix | 73.88 | 13.20 | 170.5 | 31.71 | — |
| Appendix | 73.92 | 13.20 | 157.9 | 33.15 | — |
| Appendix | 73.77 | 12.74 | 152.3 | 33.58 | — |
| Appendix | 73.89 | 13.14 | 144.5 | 35.00 | — |
| Appendix | 73.89 | 13.21 | 140.0 | 36.03 | — |
| Appendix | 76.05 | 13.27 | 153.4 | 36.05 | — |
| Appendix | 78.35 | 13.38 | 171.1 | 36.11 | — |
| Appendix | 80.74 | 13.40 | 197.8 | 36.22 | — |
| Appendix | 83.31 | 13.45 | 251.4 | 36.20 | — |
| Appendix | 86.01 | 13.50 | 323.6 | 36.08 | — |
| Appendix | 88.92 | 13.53 | 358.1 | 36.18 | — |
| Appendix | 92.06 | 13.55 | 377.8 | 36.22 | — |

At about 13.1°C, from printed readings 48.89 to 49.15, the volume ordinate falls from 220.3 to 92.7. The paper describes this as the first two-thirds of condensation, during which the slight pressure rise was attributable in part to air that remained in the sample. Complete absorption of the air by the liquid was reported only at about 50.4 practical atmospheres. The volume is that of the whole carbonic-acid sample, including both phases when the interface is present. A line drawn through those measurements therefore compares overall volumes at different phase fractions. It cannot be the compression curve of a single homogeneous phase. On p. 582 an apparent “no change of volume” occurs in the sentence whose physical argument and figure concern the nearly constant *pressure* during a volume decrease. The measured readings make the substantive distinction clear.[^261-4]

In Table I, (26.3) recomputes ordinates of 220.15 and 168.30 for the rows at 48.89 and 49.00, against the published 220.3 and 168.2. These are the two discrepancies larger than 0.1 when the printed temperatures and reciprocals are used. The underlying reduction sheets would be needed to decide between rounding during reduction and transcription in the original table. Their sizes do not affect identification of the substantial volume decrease.[^261-4]

At about 31.1°C the volume decreases from 108.7 to 60.9 between two measurements at 73.83 and 75.40 on the same pressure scale. The temperatures in the two rows are 31.08°C and 31.06°C. The change is nearly 44 percent of the former volume. In the vicinity of these readings Andrews could find no surface separating gas from liquid. The steep curve was continuous to the resolution of the apparatus and the observed undulations were transient. He reported a threshold of 30.92°C from three optical trials. That value converts to 87.656°F, which rounds to the printed 87.7°F. He describes close agreement after converting the readings of a thermometer with an arbitrary scale to degrees for comparison with the others. If 30.92°C was rounded to the nearest hundredth, rounding contributes at most 0.005°C. The three individual readings, thermometer uncertainty and absolute calibration of the critical pressure remain unavailable. At 32.5°C, 35.5°C and 48.1°C the change is less concentrated in a narrow pressure interval. At the highest of these temperatures a tube burst before an isotherm could be carried farther.[^261-4][^261-8]

The contrast prompted Andrews to sketch a path. Heat the gas to 50°C or higher, compress it to 150 practical atmospheres, then cool it under pressure to ordinary temperature. He describes bringing it to a state that shows the character of the liquid upon release of pressure, without crossing an observable gas–liquid boundary on the path used to reach it. The numbers belong to his illustrative path. The six tables supply the measured isotherms, not a table of pressure and volume along that path.[^261-5]


<figure id="fig26-3" class="fig drawn">
<a href="fig/andrews-pressure-proxy.png"><img src="fig/andrews-pressure-proxy.png" alt="The 67 readings in Andrews&#x27;s six main series, plotted in order using the published pressure proxy and volume ordinate. The lines join the tabulated points. The chapter table also reproduces the 16 appendix readings, for which Andrews did not print this ordinate."></a>
<figcaption><strong>Fig. 26.3.</strong> The 67 readings in Andrews&#x27;s six main series, plotted in order using the published pressure proxy and volume ordinate. The lines join the tabulated points. The chapter table also reproduces the 16 appendix readings, for which Andrews did not print this ordinate.</figcaption>
</figure>
#### The other approach, from a liquid

Andrews had started with gas. Dmitri Mendeleev's Heidelberg work, signed January 1861, started with liquid retained in a closed glass tube. Both experiments depended on the careful location of a meniscus. In Mendeleev's case the mass of the vapour above the liquid would make a density estimate from total mass alone too large. A curved meniscus also changes the volume inferred from the lowest point of the liquid surface. The experiment required both corrections as the liquid expanded above its ordinary boiling point.[^261-6]

**A liquid volume at 130.8°C.** [Measured finding.] For water in one glass tube the 11.46 mm calibration mark represents 1.8493 cm³. The reading 21.43 mm lies 9.97 mm above it. The local rate printed for the tube between marks is 0.01183 cm³/mm. At the lower tip of the meniscus let the circular cross-section have radius $r=0.1942$ cm. Its height is $h_{\rm m}=0.143$ cm. Model the curved volume by subtracting half an ellipsoid from a cylinder of height $h_{\rm m}$. The half ellipsoid is $2\pi r^2 h_{\rm m}/3$, so the remaining volume is $\pi r^2 h_{\rm m}/3$. The working number confirms this geometry even though the printed expression appears to have dropped the exponent on $r$. The thermal expansion of the glass since the 15.2°C calibration makes its heated capacity larger. To compare with volume at the standard pressure used in the reduction, Mendeleev also undoes the estimated compression of the liquid. His resulting arithmetic is

$$
 \begin{aligned}
 \Delta V_{\rm m}
 &=\frac{\pi(0.1942)^2(0.143)}3\simeq0.00564759\ {\rm cm^3},\\
 V_{\rm raw}
 &=1.8493+9.97(0.01183)+\Delta V_{\rm m}
 \simeq 1.97289269\ {\rm cm^3},\\
 V_{\rm red}
 &=V_{\rm raw}\,[1+0.0000277(130.8-15.2)]
            [1+1.74(0.00004)]
 \simeq 1.9793\ {\rm cm^3}.
 \end{aligned}
 \tag{26.6}
$$

In (26.6), 1.74 atm is the difference between the saturated vapour pressure of 2.74 atm and the normalization pressure of 1 atm, and 0.00004 per atmosphere is Mendeleev’s compressibility value. The calculation carries the raw volume without intermediate rounding. To obtain the density, divide the total mass $M$ less the estimated vapour mass $M_{\rm vap}$ by the reduced liquid volume. Mendeleev took the vapour correction from its approximate gas-law density, saturation pressure and the volume above the meniscus. His two ether trials at 99.3°C and 99.90°C give

$$
 \rho_1=\frac{1.6364-0.0011}{2.6873}\simeq0.60853\ {\rm g/cm^3},
 \qquad
 \rho_2=\frac{1.0813-0.0156}{1.7523}\simeq0.60817\ {\rm g/cm^3}.
 \tag{26.7}
$$

These round to 0.6085 and 0.6082, with a calculated difference of about 0.00036 g/cm³. Separately Mendeleev reports a maximum difference of 0.0006 between repeated volume determinations and estimates an overall volume error of up to 0.0020 in the units of his comparison. Unaccounted dilation of the glass by pressure would bias the reduced volumes downward.[^261-6][^261-8]

Mendeleev called the limiting temperature the *absolute Siedetemperatur* (“absolute boiling temperature”). The definition brought together vanishing cohesion, expressed by his capillary measure $a^2$, vanishing latent heat of vaporization, and loss of the liquid condition as he described it. His p. 11 gives about 190°C for ether on Wolff's work. That is distinct from the observed volumes through 157°C and from Andrews's procedure of watching an interface of carbonic acid fade under changed temperature and pressure. Mendeleev's earliest conditions and numerical estimates belong to his liquid experiment and the extrapolations he made from it.[^261-7]


<figure id="fig26-4" class="fig gallery">
<a href="img/mendeleev-1861-p11.jpg"><img src="img/mendeleev-1861-p11.jpg" alt="Absolute boiling condition and Heidelberg dateline" width="2838" height="4624"></a>
<figcaption><strong>Fig. 26.4.</strong> Mendeleev&#x27;s 1861 definition of absolute boiling temperature and his Heidelberg dateline. He relates the limiting temperature to vanishing cohesion and latent heat. The next article begins below his signature. <a href="https://archive.org/download/annalenderchemi26liebgoog/page/n22/mode/1up" style="display:inline">Original *Annalen der Chemie und Pharmacie* 119 p. 11, direct n22</a>.</figcaption>
</figure>
### Consequence

The apparatus made an ordinary condensation distinguishable from the sharp compression of a sample without a visible division. Along a path through the higher-temperature region, Andrews could pass into what his tests identified as liquid without creating a surface on the way. A separate question remained under both sets of readings. The same wall supported the pressure whether the tube held rarefied gas or dense liquid. A mechanical argument had to account for what the molecules were doing against that wall and for the forces they exerted on one another. Clausius would begin with a time average.

## 26.2 Monday 13 June 1870, Bonn — the virial

### Situation

The Royal Society had heard Andrews in June 1869. A year later Rudolf Clausius presented “Ueber einen auf die Wärme anwendbaren mechanischen Satz” (“On a mechanical theorem applicable to heat”) to the Lower Rhenish Society for Natural Science and Medicine. His earlier theory related the temperature of a gas to the motion of its molecules. The new paper asked what remained true of that motion if the molecules pushed and pulled on one another. Clausius had come to Bonn after chairs in Zürich and Würzburg. That career had put both heat converted into work and motion inside bodies among the problems he brought to the society.[^262-1]

Clausius began with what he called *stationäre Bewegung* (“stationary motion”), a motion taking place within a bounded region and with bounded speeds. A planet on a closed orbit or an elastic body swinging repeatedly made the long-time argument easy to visualize. Molecules in a vessel did not have to repeat an orbit. The word “stationary” in his paper therefore includes irregular motion and defines the boundedness relevant to a time average. On the next page he names the negative half of the mean moment of the forces the *Virial*, after the Latin *vis*, force. His statement is “Die mittlere lebendige Kraft des Systems ist gleich seinem Virial” (“The mean kinetic energy of the system equals its virial”). The older term *lebendige Kraft* in this sentence has already been given the factor of one-half by his explicit equation.[^262-2]

### Work

#### The force moment and its endpoint term

**The quantity differentiated.** [Definition and exact identity.] Consider $N$ point masses of fixed positive masses $m_i$. Use an inertial frame, and let $\mathbf r_i(s)$ denote position at time $s$. For the derivation take the trajectories twice differentiable on a window $0\le s\le\tau$, with integrable force moments. Newton's law gives $\mathbf F_i=m_i\ddot{\mathbf r}_i$ for the total force. Write $K=\frac12\sum_i m_i|\dot{\mathbf r}_i|^2$ and form the quadratic moment of the positions about the origin:

$$
 I(s)=\sum_{i=1}^N m_i\,\mathbf r_i(s)\cdot\mathbf r_i(s).
 \tag{26.61}
$$

The derivative of the dot product has two equal terms. Taking that derivative and then differentiating the result yields

$$
 \dot I(s)=2\sum_i m_i\,\mathbf r_i\cdot\dot{\mathbf r}_i,
 \tag{26.62}
$$

$$
 \begin{aligned}
 \ddot I(s)
 &=2\sum_i m_i\,\dot{\mathbf r}_i\cdot\dot{\mathbf r}_i
   +2\sum_i m_i\,\mathbf r_i\cdot\ddot{\mathbf r}_i\\
 &=4K(s)+2\sum_i\mathbf r_i(s)\cdot\mathbf F_i(s).
 \end{aligned}
 \tag{26.63}
$$

Define the finite-window average $\langle X\rangle_\tau=\tau^{-1}\int_0^\tau X(s)\,ds$. Integrating the left side of (26.63) gives $\dot I(\tau)-\dot I(0)$, and both terms on the right can be divided by $4\tau$. The full finite-time statement is

$$
 \langle K\rangle_\tau
 =-\frac12\left\langle\sum_i\mathbf r_i\cdot\mathbf F_i\right\rangle_\tau
   +\frac{\dot I(\tau)-\dot I(0)}{4\tau}.
 \tag{26.64}
$$

The first term is Clausius's virial in the sign convention he gives in 1870. The units of both terms are energy, because force times distance is an energy and $\dot I/\tau$ has the dimensions of mass times squared velocity. Clausius takes one Cartesian coordinate at a time on pp. 129–130 and sums afterwards. Equations (26.61)–(26.64) are his product-rule argument in vector notation.[^262-3]

**When the endpoint term vanishes.** [Exact conditions.] For a common period $P$, positions and velocities at the ends of a complete period coincide. By (26.62), $\dot I(\tau)-\dot I(0)=0$ for every window of length an integer number of periods. Now suppose that, for all times in a growing sequence of windows, $|\mathbf r_i|\le L_i$ and $|\dot{\mathbf r}_i|\le U_i$ for finite constants $L_i,U_i$. Cauchy–Schwarz in (26.62) bounds each endpoint by $2\sum_i m_i L_iU_i$. The triangle inequality gives

$$
 \left|\frac{\dot I(\tau)-\dot I(0)}{4\tau}\right|
 \le \frac{\sum_i m_iL_iU_i}{\tau}.
 \tag{26.65}
$$

The difference between the kinetic average and the virial tends to zero as $\tau$ increases. If either average approaches a finite limit, (26.64) shows that the other approaches the same limit. Bounded motion alone does not assure convergence of either average. It controls their difference. There is no claim here that a single instantaneous sample of molecules supplies the long-time average.[^262-3][^262-4]

**Check with an incomplete period.** [Constructed example.] Take a particle of mass $m$ in one dimension with $x(s)=A\cos(\omega s)$ and force $-m\omega^2x$. The constant $C_{\rm osc}=mA^2\omega^2$ has dimensions of energy. Then $K=C_{\rm osc}\sin^2(\omega s)/2$ and $-xF/2=C_{\rm osc}\cos^2(\omega s)/2$. Over one full period the means of both squared trigonometric functions are one-half and each energy equals $C_{\rm osc}/4$. Take instead the window $\tau=\pi/(4\omega)$ starting at $s=0$. Integration of $\cos(2\omega s)$ gives $\sin(2\omega\tau)/(2\omega\tau)$ after division by $\tau$. Thus

$$
 \begin{aligned}
 \langle K\rangle_\tau&=C_{\rm osc}\left(\frac14-\frac{1}{2\pi}\right),\\
 -\frac12\langle xF\rangle_\tau&=C_{\rm osc}\left(\frac14+\frac{1}{2\pi}\right),\\
 \frac{\dot I(\tau)-\dot I(0)}{4\tau}
 &=\frac{-mA^2\omega}{4\tau}
 =-\frac{C_{\rm osc}}{\pi}.
 \end{aligned}
 \tag{26.66}
$$

Their unequal values on the shorter window agree with (26.64). The correction retains the effect of starting at the turning point. No molecular hypothesis enters the example.[^262-4]


<figure id="fig26-5" class="fig gallery">
<a href="img/clausius-1870-p128.jpg"><img src="img/clausius-1870-p128.jpg" alt="Pressure virial and combined expression" width="1986" height="3068"></a>
<figcaption><strong>Fig. 26.5.</strong> Clausius&#x27;s 1870 expression for kinetic energy as the sum of the internal virial and the wall contribution. He states the conditions for his molecular sampling argument independently of the mechanical identity. <a href="https://archive.org/details/sim_annalen-der-physik_1870_141_9" style="display:inline">Original *Annalen* 141 p. 128</a>.</figcaption>
</figure>
#### Internal pairs and external pressure

**Pair signs.** [Exact for central reciprocal forces.] Put $\mathbf d_{ij}=\mathbf r_j-\mathbf r_i$, $r_{ij}=|\mathbf d_{ij}|>0$, and let $\phi(r_{ij})$ denote the strength of attraction, positive when the force on particle $i$ points toward particle $j$. For a central pair force the two forces are

$$
 \mathbf F_{ij}=\phi(r_{ij})\frac{\mathbf d_{ij}}{r_{ij}},
 \qquad
 \mathbf F_{ji}=-\phi(r_{ij})\frac{\mathbf d_{ij}}{r_{ij}}.
 \tag{26.67}
$$

The two contributions to the moment for that unordered pair combine to give

$$
 \begin{aligned}
 \mathbf r_i\cdot\mathbf F_{ij}+\mathbf r_j\cdot\mathbf F_{ji}
 &=\frac{\phi(r_{ij})}{r_{ij}}(\mathbf r_i-\mathbf r_j)\cdot\mathbf d_{ij}\\
 &=-r_{ij}\phi(r_{ij}).
 \end{aligned}
 \tag{26.68}
$$

Every unordered pair contributes once. The internal term in the virial is therefore $+\frac12\langle\sum_{i<j}r_{ij}\phi(r_{ij})\rangle_\tau$. Two forces count as one pair, and the factor one-half comes from the definition in (26.64). A common shift of the position origin cancels between the equal and opposite forces in (26.68).

If the pair force is conservative with potential $u(r_{ij})$, differentiating the separation with respect to $\mathbf r_i$ gives $(\mathbf r_i-\mathbf r_j)/r_{ij}$. Therefore $-\nabla_{\mathbf r_i}u=+u'(r_{ij})\mathbf d_{ij}/r_{ij}$. The sign convention gives $\phi=u'$. An attractive potential with negative well that rises to zero at large separation has positive $u'$ along that branch. A repulsion that falls with distance has negative $u'$.[^262-5]

**Work and the energy identity.** [Exact for conservative interactions.] The infinitesimal work of the same pair in a displacement of the two particles is

$$
 \begin{aligned}
 \mathbf F_{ij}\cdot d\mathbf r_i+\mathbf F_{ji}\cdot d\mathbf r_j
 &=-\frac{\phi(r_{ij})}{r_{ij}}\,
   \mathbf d_{ij}\cdot d\mathbf d_{ij}\\
 &=-\phi(r_{ij})\,dr_{ij}=-du(r_{ij}).
 \end{aligned}
 \tag{26.69}
$$

The second equality follows by differentiating $\mathbf d_{ij}\cdot\mathbf d_{ij}=r_{ij}^2$. Clausius put the potential-like quantity whose differential is the negative of work under the name *Ergal*. On p. 126 the printed differential in the prose reads $X\,dx+X\,dy+Z\,dz$. His definitions on p. 125 call the $y$-component $Y$, which the dot product requires in the middle term. Dependence on position alone does not guarantee a potential for arbitrary forces. In the conservative case, sum (26.69) and any conservative external contributions with potential $U_{\rm ext}$. Since Newton's law dotted with $d\mathbf r_i$ gives $d(m_i|\dot{\mathbf r}_i|^2/2)=\mathbf F_i\cdot d\mathbf r_i$, summing gives

$$
 d\left(K+\sum_{i<j}u(r_{ij})+U_{\rm ext}\right)=0.
 \tag{26.70}
$$

This is conservation along a trajectory under the specified forces. The virial identity requires Newton's law and boundedness or the finite endpoint term, even when there is no such potential energy function. It compares averages of force moments and energies, rather than calculating the total energy of a conservative trajectory.[^262-5]

**The action of the walls.** [Exact continuum identity under uniform normal pressure.] Clausius gives the wall term on p. 128. To derive it, let a closed piecewise smooth boundary $\partial\Omega$ enclose volume $V$. At each surface element $dA$ let $\mathbf n$ be outward normal. In a pressure equilibrium with spatially uniform $p$ and no tangential traction, the wall's force on the gas has density $-p\mathbf n$ per unit area. In the virial sum the force moment is the surface integral of $\mathbf r$ dotted into that density. Applying the divergence theorem gives

$$
 \begin{aligned}
 \int_{\partial\Omega}\mathbf r\cdot(-p\mathbf n)\,dA
 &=-p\int_{\partial\Omega}\mathbf r\cdot\mathbf n\,dA\\
 &=-p\int_{\Omega}(\partial_x x+\partial_y y+\partial_z z)\,dV
 =-3pV.
 \end{aligned}
 \tag{26.71}
$$

The sign is inward for the wall on the gas. The negative half in (26.64) makes its virial contribution $+3pV/2$. In a rectangular vessel of side lengths $L_x,L_y,L_z$ with origin at one corner, the near faces contribute nothing to the corresponding normal moments. On the far face normal to $x$, $\mathbf r\cdot\mathbf n=L_x$ and the area is $L_yL_z$. Its contribution before multiplication by $-p$ is $V$. The other two far faces give another $2V$. The same result holds for a smooth curved container by (26.71). Uniform pressure and vanishing tangential traction are assumptions of the reduction. If pressure or tangential traction varies over the wall, the integral of the force moment remains the quantity that enters, and need not be $-3pV$.[^262-6]

The microscopic wall force is impulsive if the wall is idealized as perfectly hard. One can first use a steep smooth wall potential for the differentiable derivation. In the impulse limit the formula can be integrated in its momentum form, since $\mathbf r_i$ is continuous through a reflection and $m_i\dot{\mathbf r}_i$ has a jump equal to the wall impulse. Integrating $\mathbf r_i\cdot m_i\,d\dot{\mathbf r}_i$ through the short collision then gives the moment of the impulse at the limiting contact position. At fixed volume the time-averaged force moment in equilibrium is represented by the macroscopic traction in (26.71). This explains where the measured pressure enters. Any replacement of the measured volume or of the surface pressure by an effective parameter is an additional model for the gas, not a change in the mechanical identity.[^262-4][^262-6]

**Pressure relation.** [Exact with the named averaging and stress conditions.] The long-time internal and external terms now give

$$
 \begin{aligned}
 \langle K\rangle
 &=\frac32pV+\frac12
   \left\langle\sum_{i<j}r_{ij}\phi(r_{ij})\right\rangle,\\
 p&=\frac{2\langle K\rangle}{3V}
   -\frac{1}{3V}\left\langle\sum_{i<j}r_{ij}\phi(r_{ij})\right\rangle.
 \end{aligned}
 \tag{26.72}
$$

Additive pair forces and an isotropic, uniform pressure on the stationary vessel boundary are the conditions for this form. The reduction is a scalar sum over three directions, not a claim that the momentum flux is necessarily isotropic in every driven flow. Positive attraction makes a positive contribution to the mean internal virial, hence a negative contribution to the pressure at fixed kinetic energy and volume. Negative $\phi$ for a repulsive force reverses the correction. If interactions are negligible and $M=\sum_i m_i$, use the mass-weighted mean squared speed $c_{\rm rms}^2=\langle\sum_i m_i|\dot{\mathbf r}_i|^2\rangle/M$ to obtain $pV=M c_{\rm rms}^2/3$. Under the classical translational equilibrium result used earlier, $\langle K\rangle=3nRT/2$, this reduces to $pV=nRT$. Both deductions identify which additional physical premise takes the place of the remaining internal sum.[^262-1][^262-6]

**From a time mean to a prediction.** [Historical argument.] At the end of his discussion of gases Clausius says that the particles are under essentially similar circumstances and all phases of the motion occur simultaneously. That is a reason to estimate the time average with a sum across molecules observed together. It does not follow from Newton's equations by (26.64), and the pair sum is sensitive to short separations. If the particles cluster, nominally similar particles can be strongly correlated. They can have very different distributions of distances in gas, liquid, and a specimen containing both. To calculate $p$ from (26.72) one must supply a distribution or controlled approximation for the pair moment in those states. A claim about the forces and a claim about the distribution of separations both enter that estimate.[^262-6]

### Consequence

The wall term applied on every side of Andrews's comparison apparatus. Clausius's exact result narrowed the problem to the internal moment, and a gas with a disappearing surface posed a particularly sharp test of any approximation to it. The investigator who drew the missing middle of the curve had another way into the same problem. James Thomson asked what continuation the measured volumes would admit if a liquid or a vapour could be kept homogeneous beyond the point where an interface ordinarily formed.

## 26.3 Edinburgh and St Petersburg, 1870–1871. The missing segment of the curve

### Situation

The pressure term in Clausius’s theorem had the same definition whether the vessel held vapour or liquid. In Andrews’s tables the relation between pressure and volume still changed enormously when liquid appeared. On his diagram a portion of the low-temperature curve gave a large interval of volume at nearly one pressure. The temptation was to read that portion as the response of a homogeneous substance. The liquid seen in the tube was already evidence against that reading.

James Thomson had worked on the effect of pressure on the freezing point before he became Andrews’s colleague at Queen’s College, Belfast. In August 1870 he published an account of Andrews’s results, with a drawing of the apparatus and a reproduction of the measured curves. On 2 June 1871 Andrews returned to the continuity of gaseous and liquid states in a Royal Institution discourse. That August in Edinburgh Thomson proposed what the contemporary report called “curved reflex junctions”. These were continuations of the curves into a region that Andrews had not traced with a single phase. James asked what a single phase would do if it could persist there.[^263-1]

Mendeleev approached the problem from the opposite end. In November 1870 he dated a reply from St Petersburg. He quoted Andrews’s temperature near 30.9 °C, discussed the pressure near 74 atmospheres, and credited the value of starting with a gas. He defended his own earlier route from a heated liquid. His objection concerned what the passage meant. He was unwilling to insert a distinct intermediate kind of matter between the gas and liquid. He also wanted to know whether strong cooling could yield liquids in cases where high pressures had failed.[^263-2]

### Work


<figure id="fig26-6" class="fig gallery">
<a href="img/thomson-portrait.jpg"><img src="img/thomson-portrait.jpg" alt="James Thomson, engineer, with reproduced signature" width="2248" height="3698"></a>
<a href="img/thomson-models.jpg"><img src="img/thomson-models.jpg" alt="James Thomson&#x27;s two surfaces described as 1862 and 1869" width="1144" height="1966"></a>
<figcaption><strong>Fig. 26.6.</strong> James Thomson, the engineer and elder brother of William Thomson, with a reproduced signature. The photographer of this frontispiece is unlisted. <a href="https://archive.org/download/collectedpapersi00thomrich/page/n7/mode/1up" style="display:inline">1912 frontispiece, direct n7</a>. <a href="https://commons.wikimedia.org/wiki/File:JamesThomson(1822-1892).JPG" style="display:inline">PDM derivative</a>. James Thomson&#x27;s two model surfaces as illustrated in the 1912 collected papers. The dates 1862 and 1869 identify the constructions. <a href="https://archive.org/download/collectedpapersi00thomrich/page/n389/mode/1up" style="display:inline">1912 *Collected Papers*, p. 277, direct n389</a>.</figcaption>
</figure>
#### Two directions to read a figure

Thomson’s Royal Society paper gives a drawing with pressure horizontally and volume vertically, as did Andrews’s 1869 first print. The 1912 edition reproduces the drawing shown here. Two dotted paths extend the measured curves at 13.1 °C and 21.5 °C. The vertical segment comes from Andrews’s transition between gas and liquid. On the dotted curve the single gas or liquid can extend beyond its ordinary limit of appearance before reaching the reflex. The central part changes in the opposite direction. Thomson also explains how to cut a wooden surface with the isotherms as templates. The construction keeps the curves from different temperatures in one object.[^263-3]

In the usual modern diagram with pressure plotted vertically, a homogeneous isotherm that contracts under increased pressure has negative slope. This description uses the derivative along the branch. At fixed absolute temperature $T$, the fractional volume response to applied pressure defines the isothermal compressibility $\kappa_T$. For a one-to-one differentiable part of the curve with nonzero slope,

$$\kappa_T=-\frac1v\left(\frac{\partial v}{\partial p}\right)_T
=-\frac{1}{v(\partial p/\partial v)_T} .\tag{26.121}$$

The minus sign assigns positive compressibility to ordinary contraction. A dotted part with increasing pressure as volume increases would have negative compressibility if realized as a homogeneous branch. Changing the orientation of the axes changes which derivative one reads from the diagram, while the sign on an invertible segment is unchanged.


<figure id="fig26-7" class="fig gallery">
<a href="img/thomson-reflex-curve.jpg"><img src="img/thomson-reflex-curve.jpg" alt="James Thomson&#x27;s reflex continuation" width="1144" height="1966"></a>
<figcaption><strong>Fig. 26.7.</strong> Thomson&#x27;s reflex continuation in the 1912 reprint. The middle branch represents a hypothetical homogeneous continuation of the measured branches. <a href="https://archive.org/download/collectedpapersi00thomrich/page/n393/mode/1up" style="display:inline">1912 *Collected Papers*, p. 281, direct n393</a>.</figcaption>
</figure>
#### The test at a prescribed pressure

**Exact local test for the model.** Take one mole in thermal contact with a bath at $T>0$, working against a constant load $p_0$ with only pressure work. Let $u$ and $s$ be its molar energy and entropy and $f=u-Ts$. For two endpoints at the bath temperature, the first law gives heat received $\Delta u+p_0\Delta v$. The bath loses that heat and the ideal work store carries no entropy. The total entropy change is

$$\Delta S_{\rm total}=\Delta s-\frac{\Delta u+p_0\Delta v}{T}
=-\frac{\Delta(f+p_0v)}{T}.\tag{26.121a}$$

Equilibrium maximizes total entropy among the admissible states of the composite system, locally for the stability test and globally for the equilibrium comparison. Thus with the specified constraints it minimizes $g(v)=f(v,T)+p_0v$. At fixed temperature $f_v=-p(v,T)$ follows from $du=T\,ds-p\,dv$, as shown in (26.362). Differentiating gives

$$g'(v)=p_0-p(v,T),\qquad g''(v)=-\left(\frac{\partial p}{\partial v}\right)_T .\tag{26.122}$$

An equilibrium homogeneous volume in the interior first requires $p(v,T)=p_0$. At such a volume a positive $g''$ makes small displacements raise $g$, since Taylor’s formula gives a leading increase of $g''(v)(\Delta v)^2/2$. A negative $g''$ instead gives a decrease for both signs of a sufficiently small nonzero $\Delta v$. The latter stationary point is unstable under volume perturbations. At zero second derivative this quadratic test is inconclusive. The test concerns local stability along the volume variable, and leaves open which state gives the lowest value of $g$.

There can be two locally stable homogeneous volumes at the same pressure. If their values of $g$ differ, the higher one can survive small perturbations while a finite change can lower $g$. This is the sense of a metastable branch here. For two macroscopic phases with negligible interface contribution let $x$ be the fraction of the amount in the gas, with $0\le x\le1$. Let $v_l$ and $v_g$ be the homogeneous liquid and gas volumes per mole at the common pressure. The total volume and the function $g$ are additive under that assumption, so the mixed state per mole satisfies

$$v=(1-x)v_l+xv_g,\qquad g_{\rm mix}=(1-x)g(v_l)+xg(v_g).\tag{26.123}$$

The mixture can change volume by varying $x$ while leaving the component volumes fixed. If both homogeneous phases are to persist at equilibrium and the fraction is free to vary, the coefficient of $x$ in this last expression must vanish. Otherwise changing $x$ would lower $g$ until one of the phases disappeared. Thus a constant-pressure mixture segment and a hypothetical homogeneous reflex have different origins. Local stability of the end branches alone cannot select the common pressure. That selection will require the value of $g$ at both volumes.

#### An extrapolation from the liquid

**Conditional reconstruction.** In his reply Mendeleev reprinted reasoning from his 1860 Russian work. He took a numerical capillary cohesion quantity, called $a^2$ in his paper, to decrease linearly with the Celsius reading $t$. If $a^2=A-Bt$ with $B>0$, its extrapolated zero is $t=A/B$. For water his quoted fit was $15.33-0.0282t$, on readings between 8 °C and 80 °C. He also gave Brunner’s fit for ether, $5.35-0.0280t$. Substitution yields

$$t_{\rm water}=\frac{15.33}{0.0282}\simeq543.62\ ^\circ\mathrm C,
\qquad t_{\rm ether}=\frac{5.35}{0.0280}\simeq191.07\ ^\circ\mathrm C .\tag{26.124}$$

The water zero is more than six times the length of the fitted interval above its upper end. The ether result has the scale of the earlier printed estimate near 190 °C. Silicon tetrachloride offers a comparison within Mendeleev’s own discussion. The linear extrapolation put its zero near 212 °C, while an approach involving the heated sealed tube put the estimate between 235 and 240 °C. It is a difference of 23–28 °C between the stated methods. The coefficient $a^2$ belongs to a capillary argument. It carries neither the units nor the definition of the pressure parameter that appears in the next episode.[^263-4]

Within the linear hypothesis one can compute the effects of the last printed digits. For water, if $A$ and $B$ were rounded to the nearest shown decimal, their half-steps would be $0.005$ and $0.00005$. The possible ratios increase with $A$ and decrease with $B$, giving

$$\frac{15.325}{0.02825}\le t_{\rm water}\le
\frac{15.335}{0.02815}.\tag{26.125}$$

Those endpoints are about 542.48 °C and 544.76 °C. The printed calculation gives 543 °C. The bound explains how digits alone can matter even before asking whether the same line can continue for several hundred degrees. The original fitted residuals, the covariance of the fit parameters and a justified error estimate for extending that capillary law were unavailable. The difference of methods for the silicon compound is direct evidence of the larger interpretive problem.


<figure id="fig26-8" class="fig gallery">
<a href="img/mendeleev-1870-p622.jpg"><img src="img/mendeleev-1870-p622.jpg" alt="Mendeleev&#x27;s reply to Andrews and the silicon chloride comparison" width="1986" height="3124"></a>
<figcaption><strong>Fig. 26.8.</strong> Mendeleev&#x27;s 1870 reply to Andrews. The text distinguishes a sealed-tube temperature range from his earlier estimate for silicon chloride. <a href="https://archive.org/details/sim_annalen-der-physik_1870_141_12/page/n141/mode/1up" style="display:inline">Original *Annalen der Physik* 141 p. 622, n141</a>.</figcaption>
</figure>
### Consequence

Thomson had another way to display Andrews’s conclusion. His Edinburgh account considers the saturation line in pressure and temperature ending at one point. Start below that temperature on the gas side. Choose a pressure below the whole part of the coexistence curve encountered while heating to a temperature above the endpoint. Compress at that higher temperature. Choose the new pressure above the saturation line over the temperatures traversed while cooling back down, and cool on the dense side. The path never crosses the gas–liquid saturation line. It has to stay in the single-fluid region and avoid boundaries involving a solid. A continuous path and a sharp two-phase boundary below the endpoint can therefore occur in the same picture.[^263-5]

The drawing made the distinction precise enough to raise a sharper question. What could give one homogeneous pressure law a descending part, a rising part and then a descending part again? At Leiden, van der Waals was preparing an answer in which the molecules occupy space and attract each other.

## 26.4 Leiden, 14 June 1873. Attraction and the space occupied by molecules

### Situation

The title page of Johannes Diderik van der Waals’s thesis advertised a public defence at three in the afternoon on Saturday 14 June 1873. He had qualified as a schoolteacher while studying mathematics and physics and took a teaching post in Deventer in 1865. Restrictions on university examinations had delayed his route to a doctorate. At Leiden he studied with Pieter Leonard Rijke. “RIJKE, Hooggeachte Promotor! wiens onderwijs liefde voor de Physica in mij wist te wekken”, he wrote in the preface, thanking the teacher whose instruction had awakened his love of physics. Leiden’s record gives the same day as the advertised defence for his doctorate.[^264-1]

He started his preface from the pressure attributed to molecular attraction in Laplace’s capillary theory. He had seen no route to measuring its size directly. A shape like Thomson’s reflex would give attraction another consequence to examine. Van der Waals opened the thesis with Clausius’s mechanical theorem, and then asked how a molecule bounded by others, and a molecule next to a surface, would enter its sum of forces.[^264-2]


<figure id="fig26-9" class="fig gallery">
<a href="img/leiden-academiegebouw.jpg"><img src="img/leiden-academiegebouw.jpg" alt="Academiegebouw on the Rapenburg, Leiden" width="1400" height="1027"></a>
<a href="img/waals-1873-title.jpg"><img src="img/waals-1873-title.jpg" alt="Van der Waals&#x27;s thesis title with printed date and time" width="878" height="1510"></a>
<a href="img/waals-young.png"><img src="img/waals-young.png" alt="Younger van der Waals" width="200" height="302"></a>
<figcaption><strong>Fig. 26.9.</strong> Anonymous lithograph of the Academiegebouw on the Rapenburg, Leiden, circa 1865–1875. <a href="https://id.rijksmuseum.nl/200336854" style="display:inline">Rijksmuseum RP-F-F01127-CD</a>. <a href="https://iiif.micr.io/yEnaE/full/1400,/0/default.jpg" style="display:inline">image</a>. The Leiden thesis title page advertises the defense on 14 June 1873 at 3 p.m. The university&#x27;s record separately attests the doctorate. <a href="https://www.e-rara.ch/zut/download/pdf/24374531#page=6" style="display:inline">ETH Rar 24694, e-rara PDF p. 6</a>. <a href="https://doi.org/10.3931/e-rara-85734" style="display:inline">rights</a>. A portrait of the younger van der Waals, by an unknown photographer. The catalogue&#x27;s approximate date and description of his age disagree. <a href="https://commons.wikimedia.org/wiki/File:Heike_Kamerlingh_Onnes_-_10_-_Johannes_Diderik_van_der_Waals_(1837-1923),_around_35_years_old.png" style="display:inline">Commons</a>.</figcaption>
</figure>
### Work

#### The pressure suggested by the missing neighbours

**Exact mechanical identity with time-average assumptions.** Let $\mathbf r_i$ and $\mathbf r_j$ be two molecular positions, $r_{ij}=|\mathbf r_i-\mathbf r_j|$, and let $\phi(r)>0$ denote an inward force magnitude. The force on particle $i$ from $j$ is $-\phi(r_{ij})(\mathbf r_i-\mathbf r_j)/r_{ij}$. The force on $j$ from $i$ has the opposite sign. Their joint force moment is therefore

$$\begin{aligned}
\mathbf r_i\!\cdot\!\mathbf F_{ij}+\mathbf r_j\!\cdot\!\mathbf F_{ji}
&=(\mathbf r_i-\mathbf r_j)\cdot\mathbf F_{ij}\\
&=-r_{ij}\phi(r_{ij}).
\end{aligned}\tag{26.181}$$

The pair sum is over unordered pairs, one contribution per pair. Under the uniform wall-pressure hypothesis and vanishing endpoint term of the preceding argument, a point-particle description of the wall force gives

$$\langle K\rangle
=\tfrac32 pV+\tfrac12\left\langle\sum_{i<j}r_{ij}\phi(r_{ij})\right\rangle .\tag{26.182}$$

The sign has a measurable consequence under stated conditions. At fixed $K$ and $V$, an inward contribution reduces the external pressure needed for the same force balance. In his equation (9) van der Waals uses $N$ for the normal pressure, $v$ for the whole volume of a specified quantity of fluid, and $f\rho$ for the force times separation. These letters are distinct from this chapter’s use of $N$ for number of molecules and $v$ for volume per mole.[^264-3]

**Historical model.** Van der Waals treats the bulk attraction near a molecule as cancelling in opposite directions on average. A molecule near a flat surface has fewer neighbours on the outer side. The net inward force acts in a layer whose thickness is set by the assumed short range of attraction. Counting neighbours gives a force per boundary-layer molecule proportional to the bulk number density if its distribution is held fixed. Counting the affected molecules per unit area adds another factor of density. For a fixed amount this is a pressure proportional to the inverse square of volume. Equation (13) writes the result as an additive pressure at the boundary. The replacement of the actual surface force by this mean count is a separate premise of the argument, and the resulting coefficient can change if the neighbour distribution changes.[^264-4]

#### The finite volume correction

Van der Waals took the contact diameter $d$ and the total physical particle volume $b_1=N\pi d^3/6$. In his use of Clausius’s path estimate the reference path is $\ell_1=3V/(4\pi Nd^2)$ for $N$ molecules in volume $V$. The relative length lost in the two central encounters of his argument is $d/\ell_1=8b_1/V$. For a collision point sampled uniformly over the facing hemisphere, let $\theta$ be the angle between the axis of approach and the outward normal at contact. The projected distance is $d\cos\theta$, and the fractional area of the ring from $\theta$ to $\theta+d\theta$ is $\sin\theta\,d\theta$. Its integral over a hemisphere is one. The mean axial loss is therefore

$$d\int_0^{\pi/2}\cos\theta\sin\theta\,d\theta=\frac d2,\qquad
\frac{\ell_3}{\ell_1}=1-\frac{4b_1}{V}.\tag{26.182a}$$

Here $\ell_3$ is the adjusted path in the thesis. Equal area on the hemisphere and equal area in the projected disk are different sampling rules. Dilute straight-line collision flux has the disk-area measure. Van der Waals also warned that his construction must be abandoned below $8b_1$ because the two central encounters used to obtain the correction are no longer available in his argument.[^264-5]

The thesis next assumes that the effective pressure sum varies inversely with the free path. With $b=4b_1$ this multiplies the old pressure sum by $V/(V-b)$. In his equation (13) the kinetic energy was $3/2$ times that old sum times $V$. In equation (β) the same expression is $K=3(N'+N'_1)(V-b)/2$, with $N'+N'_1$ the new pressure sum in his notation. Setting that sum to $p+a/V^2$ gives his equation (γ), $(p+a/V^2)(V-b)=2K/3$. These steps give a historical model of the wall pressure and the inward force. Equation (δ) expresses it as follows, with the author’s $R$ applying to a specified quantity and $t$ measured from the freezing point of water.

$$\left(p+\frac{a}{v^2}\right)(v-b)=R(1+\alpha t).\tag{26.183}$$

<figure id="fig26-10" class="fig gallery">
<a href="img/waals-1873-equation.jpg"><img src="img/waals-1873-equation.jpg" alt="Thesis Eq. (δ)" width="910" height="1518"></a>
<figcaption><strong>Fig. 26.10.</strong> Van der Waals&#x27;s equation (δ) on printed p. 56. The right-hand side contains his coefficient R multiplying the temperature factor (1 + αt). <a href="https://www.e-rara.ch/zut/download/pdf/24374531#page=69" style="display:inline">ETH Rar 24694, e-rara PDF p. 69</a>.</figcaption>
</figure>

Here the approximation from collisions is in $b$ and the mean force argument is in $a$. The right side uses a translational kinetic energy proportional to $1+\alpha t$ and independent of volume at the same temperature. In the units of the original model, putting $T=t+1/\alpha$ gives $R(1+\alpha t)=R\alpha T$. If the chosen amount is $n$ moles, write $V=nv$, $b_{\rm total}=nb$ and $a_{\rm total}=n^2a$ for the same pressure correction. Substituting those relations into the total-volume product and dividing by $n$ yields the molar form $(p+a/v^2)(v-b)=RT$ with the modern coefficient, after matching the temperature scale and units. Its status is a homogeneous equation of state under the stated approximations.[^264-6]

#### Why a dilute gas of hard spheres gives four

**Modern calculation at low density.** Consider a classical equilibrium fluid of number density $\varrho=N/V$ with a short-ranged central pair potential $u(r)$. Put $\beta=1/(k_{\rm B}T)$. At leading order in density the relative probability for two specified particles at separation $r$ is multiplied by $e^{-\beta u(r)}$. The dilute approximation uses a density low enough that the probability of a third particle in the interaction region tends to zero. Write $G_\varrho(r)$ for the bulk pair distribution relative to the ideal-gas pair density. Assume $G_\varrho(r)\to e^{-\beta u(r)}$ as density tends to zero at fixed positive temperature. For smooth potentials also assume that $|r^3u'(r)G_\varrho(r)|$ has a density-independent integrable bound at sufficiently low densities. This permits replacing the pair distribution under the force integral by its low-density limit. The pressure correction has order $\varrho^2$ because it counts unordered pairs. The bulk description uses a thermodynamic limit with negligible boundary fraction.

For a differentiable potential the signed inward force is $u'(r)$. The number of unordered pairs with separation in a shell of thickness $dr$ is $\tfrac12 N\varrho G_\varrho(r)4\pi r^2dr$ in the bulk approximation. Inserting that count in (26.182), dividing by $3V/2$ and using classical translational kinetic energy $\langle K\rangle=3Nk_{\rm B}T/2$ gives

$$p=\varrho k_{\rm B}T-\frac{2\pi}{3}\varrho^2\int_0^\infty r^3u'(r)G_\varrho(r)\,dr .\tag{26.184}$$

The common kinetic term enters from the three translational quadratic degrees of freedom. At low density substitute the two-particle weight in the integrand. If $F(r)=e^{-\beta u(r)}-1$, then $F'(r)=-\beta u'(r)e^{-\beta u(r)}$. With $r^3F(r)$ vanishing at zero and infinity, integration by parts gives $\int r^3F'(r)dr=-3\int r^2F(r)dr$. The leading coefficient of $\varrho^2$ in $p/(k_{\rm B}T)$ is consequently

$$-2\pi\int_0^\infty r^2F(r)\,dr
=\frac12\int_{\mathbb R^3}\bigl(1-e^{-\beta u(|\mathbf r|)}\bigr)\,d^3\mathbf r .\tag{26.185}$$

This expression evaluates the coefficient even for hard spheres by taking the limit of short-ranged increasingly steep smooth repulsions, with an integrable bound on the integrand. For a sphere of diameter $d$ the centre of the second sphere is excluded from a ball of radius $d$. The Boltzmann factor is zero inside and one outside. The integral is half the forbidden centre volume, because the factor for unordered pairs has already supplied the half. Writing $N_{\rm A}$ for the number of particles per mole, the molar coefficient is

$$B_2(T)=N_{\rm A}\frac{2\pi d^3}{3}
=4N_{\rm A}\frac{\pi d^3}{6}=4N_{\rm A}v_{\rm particle} .\tag{26.186}$$

To see the unit conversion, $\varrho=N_{\rm A}/v$ and $k_{\rm B}T=(RT)/N_{\rm A}$. Thus the coefficient per particle times $N_{\rm A}$ is the coefficient multiplying $1/v^2$ in $p/(RT)$. Taking the forbidden ball’s full volume would double the answer. A single sphere’s physical volume is only one eighth of that ball.

Now put a weak attractive tail $u_{\rm att}(r)\le0$ outside the hard contact. If $|\beta u_{\rm att}|$ is small over its support, expanding the exponential gives $1-e^{-\beta u_{\rm att}}=\beta u_{\rm att}+O((\beta u_{\rm att})^2)$. This changes the leading molar coefficient by $\tfrac12 N_{\rm A}\beta\int_{r>d} u_{\rm att}(r)\,d^3\mathbf r$ to first order in the tail. With

$$a=-\tfrac12N_{\rm A}^2\int_{r>d}u_{\rm att}(r)\,d^3\mathbf r,\qquad
B_2(T)\simeq b-\frac{a}{RT},\tag{26.187}$$

the leading pressure correction is $(RTb-a)/v^2$. The definition makes $a$ positive for this attractive tail and gives units of energy times volume per mole squared. The factor $b$ in (26.187) is the positive value in (26.186). The same leading correction comes from expanding $RT/(v-b)-a/v^2$ for $b/v\ll1$. The higher powers in that expansion are additional predictions of the interpolation. They did not follow from the two-particle calculation, which never counted a three-particle contribution. Van der Waals’s own range warning about $b$ matters when the model is applied to a dense liquid.[^264-7]

### Consequence

The derivations reach the same fourfold volume in two ways with different assumptions. In the thesis, the corrected pressure and volume give a single curve of pressure against volume. The pair calculation establishes why that correction has the right leading hard-sphere coefficient, and shows which part of the attractive argument survives at low density. Its derivation cannot certify the fitted coefficients deep into the curve. Van der Waals could nevertheless examine the entire curve of his chosen equation and ask whether it produced the critical point that Andrews had seen. For that comparison he could compute a volume and pressure as well as a temperature.

## 26.5 Leiden and Belfast, 1873. An isotherm with three roots

### Situation

Van der Waals had an equation and two very different pressure records. Regnault's compressions supplied an estimate of the constants at moderate pressures. Andrews had followed the same substance much farther into compression, using the readings of air in the other tube to estimate the pressure. To compare the equation with Andrews, van der Waals had to change units, then decide which of the recorded volumes belonged to homogeneous carbon dioxide.[^265-1]

The first worked plot stands beside two copied figures. Van der Waals says that he took figures 7 and 8 from Maxwell’s *Theory of Heat*. He credits James Thomson for continuing the experimentally accessible curve into the part where a homogeneous volume was absent. Figure 6 was his own attempt to calculate such a curve. The three drawings now let him compare a conjectured shape, a calculated one and the measured volumes from which the comparison began.[^265-2]

### Work


<figure id="fig26-11" class="fig gallery">
<a href="img/waals-1873-plate.jpg"><img src="img/waals-1873-plate.jpg" alt="Foldout with eight figures" width="3150" height="1510"></a>
<figcaption><strong>Fig. 26.11.</strong> The foldout plate in the 1873 thesis. Fig. 6 gives van der Waals&#x27;s own construction. Figs. 7 and 8 reproduce figures via Maxwell. <a href="https://www.e-rara.ch/zut/download/pdf/24374531#page=150" style="display:inline">ETH Rar 24694, e-rara PDF p. 150</a>.</figcaption>
</figure>
#### What the constants predict if they are fixed

**Exact within the homogeneous model.** Take $a,b>0$ constant, with $v>b$. Write $C=RT$ in the modern molar form, or let $C$ denote the temperature-dependent right-hand side in the thesis’s fixed-quantity units. The equation of state is $p=C/(v-b)-a/v^2$. Multiplying by $v^2(v-b)$ and dividing by $p>0$ gives

$$v^3-\left(b+\frac Cp\right)v^2+\frac ap v-\frac{ab}{p}=0 .\tag{26.241}$$

If the critical intersection is a triple root at $x$, compare the coefficients with $(v-x)^3=v^3-3xv^2+3x^2v-x^3$. They give

$$3x=b+C/p,\qquad 3x^2=a/p,\qquad x^3=ab/p .\tag{26.242}$$

Substitute the second relation into the third to obtain $x^3=3bx^2$. Since the volume is positive, $x=3b$. Then $a/p=27b^2$, and $C/p=8b$. In the modern molar units the result is $v_c=3b$, $p_c=a/(27b^2)$ and $T_c=8a/(27Rb)$. Substitution into (26.241) recovers $(v-3b)^3$, so these values also suffice for the triple root. Van der Waals used this coefficient comparison in the thesis.[^265-3]

The same critical values can be found directly from the graph. The first and second derivative vanish when

$$-\frac{C}{(v-b)^2}+\frac{2a}{v^3}=0,\qquad
\frac{2C}{(v-b)^3}-\frac{6a}{v^4}=0 .\tag{26.243}$$

Solving each for $C$ and equating them gives $2v=3(v-b)$, hence $v=3b$. The third derivative there is $-a/(81b^5)$, so the graph has a stationary inflection. The ratio at the inflection is

$$\frac{p_cv_c}{RT_c}=\frac{(a/27b^2)(3b)}{8a/(27b)}=\frac38 .\tag{26.244}$$

For the two turning points below the critical temperature, set the first derivative to zero and rewrite it as $C=2a(v-b)^2/v^3$. The derivative of the right-hand side is $2a(v-b)(3b-v)/v^4$. Thus it increases on $(b,3b)$ and decreases on $(3b,\infty)$, tending to zero at each outer end. Its maximum is $8a/(27b)$. Any $C$ between zero and that maximum crosses this graph exactly twice. On the original pressure curve, the derivative is negative near $b$, positive between those turning volumes and negative at large volume. The turning volumes delimit the homogeneous instability. Section 26.3’s test shows why these limits differ from the two equilibrium volumes of a separated liquid and gas.

#### Putting numbers on the curve

**Historical fit and reconstruction.** For carbon dioxide p. 74 gives $a=0.0115$ and $b=0.003$ on the scale expressed with a metre of mercury. A standard atmosphere corresponds to 0.76 m of mercury in this convention. Van der Waals uses the reference gas volume at one atmosphere and 0 °C as the new unit, larger by $1/0.76$ in the reference approximation. Write $p_{\rm old}=0.76p$ and $v_{\rm old}=v/0.76$ for the numerical values before the change. In the pressure sum, divide by $0.76$ to find $a_{\rm new}=0.76a_{\rm old}=0.00874$. In the volume difference, multiply by $0.76$ to find $b_{\rm new}=0.76b_{\rm old}=0.00228$. The product of the pressure and volume conversion factors is one. Page 76 gives $b=0.0023$ and prints the relation

$$\left(p+\frac{0.00874}{v^2}\right)(v-0.0023)=1.00646(1+\alpha t).\tag{26.245}$$

In those units the normalization at $p=1,v=1,t=0$ is $(1+a)(1-b)$. With the displayed constants it gives 1.006419898. Retaining $b=0.00228$ gives 1.0064400728. Both are close to the printed coefficient but neither reproduces it at the last place. The page does not give the original unrounded coefficients. The comparisons below distinguish the printed equation from the reconstruction using the rounded fit.[^265-4]

The quotient of the thermal term by the corrected pressure gives $v-b$. Thus each pressure and volume, when the fluid is homogeneous, yields a separate value of $b$ at his chosen $a$.

$$b=v-\frac{C}{p+a/v^2}.\tag{26.246}$$

At 13.1 °C the table gives $b=0.00242$ for $v=0.013764$ and $0.001663$ for the initial liquid entry $v=0.0022647$. The last liquid entry gives $b=0.001565$. The values fall by about one third between the first vapour entry and the last liquid entry. Van der Waals discusses the decline of $b$ for small volumes. He excluded the mixture from this computation because its observed volume is shared by two phases. His p. 81 cites a vapour volume of 0.012333 from the table, but the last vapour entry at 13.1 °C on p. 77 reads 0.012933. The liquid figure 0.0022647 agrees. Without a row-by-row record of his corrections to the air manometer, we cannot independently reconstruct each fitted $b$ from his data.[^265-5]

His detailed example at 13.2 °C takes a compression ratio of 76.16 on the same-temperature basis. Using $\alpha=0.00368$ as in the calculation gives $v=(1+0.00368\times13.2)/76.16\simeq0.0137681$. With $a=0.00874$, the rounded $b=0.0023$ and $C=(1+a)(1-b)(1+0.00368\times13.2)$, the thermal term is about 92.02 atm and the attraction term 46.11 atm. Their difference is 45.91 atm. The book prints 91.9 and 46 atm for the two terms and 45.9 atm for the pressure. An agreement in the difference can conceal larger changes in its component terms. At fixed $a$, a small volume error changes $a/v^2$ by first-order relative amount $-2\Delta v/v$, and a shift of $b$ changes the thermal term at fixed $C$ by approximately $C\Delta b/(v-b)^2$. Near the small liquid volumes the second denominator becomes particularly consequential.[^265-6]

#### The critical comparison

**Measured threshold and model outputs.** Inserting the rounded $a,b$ into the critical equations gives $v_c=0.0069$ and $p_c\simeq61.192$ atmospheres. To reproduce the Celsius estimate, set $C=(1+a)(1-b)(1+\alpha t)$. With $\alpha=0.00366$ the calculated temperature is

$$t_c=\frac{8a/[27b(1+a)(1-b)]-1}{\alpha}\simeq32.44\ ^\circ\mathrm C .\tag{26.247}$$

The thesis reports 32.5 °C. Andrews’s experimental threshold was 30.92 °C from three trials. The individual readings are unavailable. The same thesis converts Andrews’s approximate $1/169$ of the one-atmosphere volume at 31.1 °C to a 0 °C reference only after multiplying by $1+31.1\alpha$. This gives $0.0065907$ and a corresponding $b$ of about 0.002197 if one identifies that volume with $3b$. The pressure comparison is poorer. Van der Waals reads a compression of the reference air to $1/73$, translates it to about 70 atmospheres and compares it with his 61. Both the estimate of 70 and the correction for the presence of air are parts of his account of the experiment. He considered dissolved air a possible contributor, while judging its quantity too small to explain the whole difference.[^265-7]

### Consequence

Van der Waals returned near the end of the thesis to a case the cubic had left undecided. At a given temperature below the critical point a pressure line can cut the curve three times. He needed “waar die lijn door de isotherme zal moeten getrokken worden”, where that line should be drawn through the isotherm. At 0 °C the maximum of his calculated curve was 43 atmospheres, against Regnault’s reported saturation pressure of 36. At −25.5 °C the comparison was 34 against 17. These pairs provide a direct test of any proposal to use the maximum as the saturation pressure. They left the line to be determined.[^265-8]

In Belfast the calculation meant a different use for the very curves that Andrews and Thomson had been drawing. The first readers had to see whether its pressure and its volume were the same quantities that their apparatus and the ideal-gas law supplied. They could discuss the roots together while still disagreeing about the mechanical assumptions beneath them.

## 26.6 Belfast and St Petersburg, 1874. What the vessel measures

### Situation

On Thursday 5 February 1874 Thomas Andrews wrote from Queen’s College, Belfast, to James Thomson. The *Glasgow Herald* had brought him an account of Thomson’s Watt lecture at Greenock. The experiments had worked. Bottomley had shown the liquefaction of carbon dioxide to his natural philosophy class. Cumine had an order from Edinburgh for two copies of Andrews’s compression apparatus and Andrews expected him to fill another from Thomson’s brother. At the foot of the letter came news of a quite different piece of work. “Bessy and I are hard at work on Diderik van der Waals!”[^266-1]

By 15 April Andrews and Thomson had an experimental disagreement to settle. Which had the higher vapour pressure at the same temperature, solid acetic acid or liquid acetic acid? Among Regnault’s observations Andrews found support for his own answer, the solid, in one preparation. After distillation the result favoured Thomson’s answer, the liquid. Regnault had detected a little acetone after distillation and blamed impurities for the discrepancy. Andrews proposed a fresh test and asked Thomson for the apparatus. On the following day he wrote again. “I am deep in the Dutch paper,” he told Thomson, and a little later, “But I miss you sadly”.[^266-2]

The British Association met in Belfast from Wednesday 19 to Wednesday 26 August. Maxwell attended. At Belfast Andrews told Maxwell and others about a mixture of carbon dioxide and nitrogen. The meeting provides a likely occasion for the exchange. The surviving account gives us neither a day nor a particular session. Maxwell would write back to Andrews about what the volume of a vessel containing both gases could tell them.[^266-3]

Even comparing two pure gases required some care. The coefficient on the right of the Dutch equation belonged to a specified charge of fluid. How much hydrogen should one put in a second vessel to have the same coefficient as for a given weight of carbon dioxide?


<figure id="fig26-12" class="fig gallery">
<a href="img/andrews-to-thomson-1874.jpg"><img src="img/andrews-to-thomson-1874.jpg" alt="5 February letter, including the postscript on the Dutch thesis" width="2288" height="3938"></a>
<figcaption><strong>Fig. 26.12.</strong> Andrews&#x27;s letter of 5 February 1874 as printed in Thomson&#x27;s collected papers. The postscript documents his reading of the Dutch work. <a href="https://archive.org/download/collectedpapersi00thomrich/page/n76/mode/1up" style="display:inline">1912 *Collected Papers*, p. lxxi, direct n76</a>.</figcaption>
</figure>
### Work

#### A constant for a specified number of molecules

Goloushkin’s history places Mendeleev’s presentation of the gas laws before the Russian Chemical Society on 12 September and the Physical Society on 17 September 1874, Old Style. Those dates convert to Thursday 24 and Tuesday 29 September in the calendar used in Belfast. Mendeleev’s own later list gives 7 September for the physical entry, which would convert to 19 September on the same reckoning. The original protocols remain unavailable for comparison. A later transcription of the physicists’ record preserves the equation we can reconstruct from the three laws Mendeleev invoked.[^266-4]

**Reconstruction under the perfect-gas assumptions.** For one charge of gas, Boyle–Mariotte gives the same product $PV$ at all pressures at a given temperature. At one fixed pressure write the Gay-Lussac expansion law as $V(t)=V(0)(1+t/C)$, with a common $C$ near 273 and $t$ in Celsius degrees. Then $PV/(C+t)=PV(0)/C$ at that pressure. By Boyle–Mariotte we may change the pressure independently at each temperature. The quotient therefore depends only on the gas and how much of it we took.

Double the charge at the same pressure and temperature by putting two equal samples together. Additivity doubles $V$. More generally Avogadro’s hypothesis makes the number of molecules per unit volume common to all gases under these conditions. If $M_i$ is the mass of sample $i$ and $A_i$ its molecular weight on a scale with the hydrogen atom set to unity, the mass of one molecule is proportional to $A_i$. Dividing mass by mass per molecule thus gives

$$\frac{V_i}{V_j}=\frac{N_i}{N_j}=\frac{M_i/A_i}{M_j/A_j} .\tag{26.301}$$

The required weight of hydrogen is the weight of carbon dioxide multiplied by the ratio of their molecular weights. Dividing $PV/(C+t)$ by $M/A$ now removes both the size of the charge and the choice of gas. In the notation of the Physical Society transcription this reads

$$APV=KM(C+T) .\tag{26.302}$$

Here $T$ is the Celsius reading and $K$ is the common coefficient. The transcription gives $K$ near 62 with $P$ in metres of mercury at 0 °C, $V$ in litres and $M$ in kilograms. For comparison in modern units, count $M/A$ numerically in kilogram-molecules, each equivalent to $10^3$ moles, keeping the historical molecular weights. One metre of mercury corresponds to about $10^3\times133.322$ Pa. A litre is $10^{-3}$ m³, the product Pa m³ is a joule and the degree increment is one kelvin. The coefficient per mole becomes

$$R_{74}\simeq\frac{62(10^3)(133.322)(10^{-3})}{10^3}
\simeq8.266\ \mathrm{J\,mol^{-1}K^{-1}} .\tag{26.303}$$

The extra digits show the conversion of a rounded number. In the modern ideal law $pV=nRT$, $T$ is absolute, with 273.15 K at 0 °C. In the thesis the product on the right was $R_{\rm thesis}(1+\alpha t)=(\alpha R_{\rm thesis})(t+1/\alpha)$. It is the slope $\alpha R_{\rm thesis}$ divided by the number of moles that we can compare with (26.303), after conversion of pressure and volume. Any experimental error in $\alpha$ also affects the inferred offset $1/\alpha$.

#### Reading the coefficient on the other side

In the first part of Mendeleev’s *On the Elasticity of Gases*, published in 1875, §20 puts the coefficient on the side containing the volume. The table below his equation gives a way of checking which quotient he calculated. With his $C_0$ and $K_0$ the equation and its solution take these forms.[^266-5]

$$K_0 A_iPV=M(C_0+T),\qquad K_0=\frac{M(C_0+T)}{A_iPV} .\tag{26.304}$$

**Calculation from the printed row.** For hydrogen the table gives $A_i=2$, $P=0.76$, $V=1$, $T=0$, $M=89.578$ and $C_0=273.15$. Thus

$$K_0=\frac{89.578(273.15)}{2(0.76)(1)}=16097.520\ldots,\tag{26.305}$$

which rounds to the printed 16098. Hold the first four entries fixed. If the last two inputs were rounded to the nearest displayed place, replacing them together by their lower or upper limits, $89.578\pm0.0005$ and $273.15\pm0.005$, bounds the quotient between 16097.13 and 16097.91, rounded outwards. The final integer could change. The row alone gives no means of assigning an instrumental uncertainty to the mass.

The carbon dioxide row supplies the other weight we need. It gives $A_i=44$. The answer for equal numbers of molecules is therefore $2/44=1/22$ as much hydrogen by mass. A change of gas at the same printed pressure, volume and temperature already shows a departure from the simplest law. The table gives $C_0=269.5$ for carbon dioxide, against 273.15 for hydrogen.

**Conditional unit reconstruction.** With the same temperature offset and identical units the two coefficients would be reciprocals. The reproduced fragment lacks the full passage on units. Suppose the mass is in milligrams for a litre of gas, with pressure again in metres of mercury. Then the numerical mass in milligrams is $10^6$ times the mass in kilograms. In the units of (26.302) the corresponding coefficient is $10^6/16098\simeq62.12$. Repeating (26.303) gives about $8.282\ \mathrm{J\,mol^{-1}K^{-1}}$. This checks a possible reading of the table. Its hydrogen row cannot establish a universal value.

A later statement supplies the units directly. In the second instalment of a letter in *Nature*, printed on 5 April 1877, Mendeleev wrote[^266-6]

$$apv=845(273+t)m .\tag{26.306}$$

He says “molecular weight” immediately before the equation and calls $a$ the “atomic weight” immediately after it. The step (26.301) requires a molecule as the counting unit. In the hydrogen row the choice between 2 and 1 would change the result by a factor of two. Here $v$ means the whole volume in cubic metres, $m$ is in kilograms, $t$ is Celsius and the pressure unit is the weight of a kilogram per square metre. Taking one kilogram-force as 9.80665 N gives

$$R_{77}\simeq\frac{845(9.80665)}{10^3}
\simeq8.287\ \mathrm{J\,mol^{-1}K^{-1}} .\tag{26.307}$$

Mendeleev called this “only a first approximation”. He wanted the next terms to tell one gas from another as the pressure changed.

There was already a use for the common coefficient in a question about equilibrium. August Horstmann’s 1873 paper on dissociation, received on 11 October of that year, considers a solid yielding another solid and a gas. He calls $u$ “das Volum eines Moleculargewichtes”, the volume of one molecular weight, and writes $up=RT$, with $T$ absolute and $R$ referred to that molecular volume. This earlier use rules out exclusive priority for Mendeleev. Mendeleev’s table brings out a different virtue of the normalization. Once the amount is fixed by the molecule count, departures from a common value become comparisons between experiments.[^266-7]

#### Maxwell keeps the walls in place

On Thursday 15 October 1874 *Nature* carried Maxwell’s review of the Dutch thesis. The agreement with Regnault and Andrews impressed him. He judged the treatment of attraction broadly satisfactory, allowing that the full calculation from a force law remained to be made. It was in the account of repulsion that he found a departure from Clausius. In the mechanical theorem $p$ meant the pressure exerted by the sides of the vessel and $V$ the volume of that vessel. “Neither of these quantities is subject to correction.”[^266-8]

**Mechanical identity.** Return to (26.182) for stationary motion with central pair forces. From here on $K$ again denotes translational kinetic energy. Use one centre per molecule for the comparison, and write $\langle K\rangle$ for its time average over the system. Multiply the equation by $2/3$ and solve for the wall term.

$$pV=\frac{2\langle K\rangle}{3}
-\frac13\left\langle\sum_{i<j} r_{ij}\phi(r_{ij})\right\rangle .\tag{26.308}$$

Every term has units of energy. A positive inward force lowers $pV$ at fixed kinetic energy. A repulsive encounter has the opposite sign. For an instantaneous collision the time integral of the force uses its impulse. Van der Waals had used $V-b$ in place of $V$ in arriving at his equation. Maxwell wanted to compute the impulse contribution in the pair sum, keeping the measured volume throughout. Maxwell’s more general pair sum allowed forces within a molecule as well. He warned against assuming a universal relation between kinetic energy and temperature on the evidence for dilute gases, then provisionally kept that relation for the comparison.

**Comparison of two approximations.** Discard attraction and use identical impenetrable spheres. Let $\rho$ be the mean mass density of the gas and $\sigma$ the density of the material of a sphere. If its mass is $m$, the ratio is $\eta=\rho/\sigma=(Nm/V)/(m/v_{\rm particle})=Nv_{\rm particle}/V$. In terms of this occupied fraction, Maxwell’s printed expression for repulsion takes the following form if we read his logarithm as natural.

$$\frac{pV}{2\langle K\rangle/3}
=1-2\log(1-8\eta+17\eta^2+\cdots) .\tag{26.309}$$

For small $x$, integrating $1/(1+x)=1-x+x^2/(1+x)$ from zero to $x$ gives $\log(1+x)=x-x^2/2+O(x^3)$. Put $x=-8\eta+17\eta^2+O(\eta^3)$. The quadratic coefficient in the logarithm is $17-64/2=-15$. Hence Maxwell’s factor becomes

$$1+16\eta+30\eta^2+O(\eta^3) .\tag{26.310}$$

In the thesis model with attraction removed the corresponding product is $p(V-4Nv_{\rm particle})=2\langle K\rangle/3$. Division and geometric expansion give

$$\frac{pV}{2\langle K\rangle/3}
=\frac1{1-4\eta}=1+4\eta+16\eta^2+O(\eta^3) .\tag{26.311}$$

Both tend to unity as the gas becomes dilute. They already differ in the first derivative there. The excluded-pair calculation in (26.186) gives the slope 4 in this variable. It leaves the quadratic term undetermined. Maxwell’s review supplies no intermediate steps for the logarithm that would let us locate the source of the difference. He credited van der Waals with “the suggestions which led me to examine the theory of virial more carefully”.[^266-9]


<figure id="fig26-13" class="fig gallery">
<a href="img/maxwell-1874-p480.jpg"><img src="img/maxwell-1874-p480.jpg" alt="Maxwell on actual wall pressure and the virial" width="870" height="1254"></a>
<a href="img/maxwell-to-andrews-1874.jpg"><img src="img/maxwell-to-andrews-1874.jpg" alt="The Belfast mixture conversation in Maxwell&#x27;s letter" width="1411" height="2402"></a>
<figcaption><strong>Fig. 26.13.</strong> Maxwell&#x27;s review of van der Waals, dated 15 October 1874, distinguishes the measured pressure and volume from a correction introduced in a model. <a href="https://archive.org/details/paper-doi-10_1038_010477a0" style="display:inline">Original *Nature* 10 p. 480, IA article p. 4</a>. Maxwell&#x27;s recollection of the Belfast mixture conversation in a letter to Andrews. The 1889 editors assign the letter to November 1874. <a href="https://archive.org/download/cu31924012212019/page/n63/mode/1up" style="display:inline">1889 Andrews memoir, p. liv, direct n63</a>.</figcaption>
</figure>
### Consequence

“What you told us at Belfast about the properties of a mixture of carbonic acid and nitrogen has been often in my thoughts,” Maxwell wrote to Andrews in a letter the editors date to November 1874. He proposed a comparison with “Dalton’s law of evaporation”.

Let the mass of carbon dioxide be $m_c$. Take a temperature where liquid and vapour can coexist, and suppose the saturated vapour density $\rho_*$ is independent of the nitrogen present. All the carbon dioxide can then evaporate if the vessel has room for that mass at saturation. At the limiting volume the last drop disappears. In symbols the condition for complete evaporation at equilibrium is

$$V\ge\frac{m_c}{\rho_*},\qquad\text{or equivalently}\qquad
\frac{m_c}{V}\le\rho_* .\tag{26.312}$$

Remove the nitrogen while keeping $m_c$, $V$ and temperature fixed. Neither side of the inequality changes. If a mixture initially all gas now gave a drop of liquid carbon dioxide, the assumed independence would fail. Maxwell asked Andrews to let him know when the experiments were published in full. He said the numbers could distinguish competing explanations. The letter gives the proposed test and leaves its outcome open.[^266-10]

In the same letter he reported making “a clay model of a fancy surface” joining the solid, liquid and gaseous states. To build even a carbon dioxide surface to scale he still wanted specific heats and latent heats.[^266-10]

There was one question he could answer with a single isotherm. Start with pure carbon dioxide. Choose a trial pressure that cuts the loop of §26.5 three times and mark the outer two intersections. From the smaller volume to the larger, how much work does the calculated curve give compared with a horizontal line at that pressure? Maxwell would use the difference to select the saturation pressure.

## 26.7 London, 18 February 1875. Maxwell chooses a pressure

### Situation

The homogeneous equation had supplied the missing branch of Thomson’s drawing and then produced one more unknown. It had given a range of pressures for which there were three roots. For a liquid and a gas left together in a vessel, the constant pressure took just one value. Van der Waals left that value undetermined by his equation.

On Thursday 18 February 1875 Maxwell lectured on molecular dynamics to the Chemical Society. The first of two *Nature* installments, on 4 March, reproduced his drawing. He plotted volume along the page and pressure upwards, with the lettering running from A at the large-volume end towards G at the small-volume end. Andrews’s diagram had used the opposite orientation of the axes. Maxwell used the curve to distinguish the homogeneous states from the states made up of two separate parts with different densities. His line between them was horizontal.[^267-1]

### Work


<figure id="fig26-14" class="fig gallery">
<a href="img/maxwell-1875-equal-areas.jpg"><img src="img/maxwell-1875-equal-areas.jpg" alt="Original isotherm and coexistence chord with lettered points" width="791" height="1140"></a>
<figcaption><strong>Fig. 26.14.</strong> Maxwell&#x27;s lettered isotherm diagram in the first printed installment of his 1875 lecture. His equal-area prescription is printed on the next page. <a href="https://archive.org/details/paper-doi-10_1038_011357a0" style="display:inline">Original *Nature* 11 p. 358, IA article p. 2</a>.</figcaption>
</figure>
#### The cycle on the page

The homogeneous curve from the gas volume B to the liquid volume F passes through the local maximum C, an intermediate crossing D and the local minimum E. The liquid can approach E if protected against bubble formation. The vapour might likewise approach C if condensation is withheld. Maxwell calls the intermediate states between C and E “essentially unstable” and says they cannot be realized. The solid horizontal line from B to F represents the separate gas and liquid in equilibrium.[^267-2]

**Historical argument.** Use one mole and write $v_l<v_g$ for the endpoint volumes F and B. If a quasistatic homogeneous compression along the curve were possible, the work done by the system would be the integral of its pressure from $v_g$ to $v_l$. The return expansion along the mixture line at the saturation pressure $p_s$ would deliver $p_s(v_g-v_l)$. Adding these gives

$$W_{\rm cycle}=\int_{v_g}^{v_l}p(v,T)\,dv+p_s(v_g-v_l)
=-\int_{v_l}^{v_g}[p(v,T)-p_s]\,dv .\tag{26.361}$$

Maxwell reasons that at uniform temperature a reversible cycle cannot deliver a net conversion of heat to work. On the drawing the vanishing integral means that the line “cuts off equal areas from the curve above and below”. The objection is visible on the same page. The proposed compression traverses the unstable portion Maxwell has just ruled out physically. The work expression has a well-defined mathematical value for the assumed function $p(v,T)$; identifying it with a realizable reversible cycle would require an additional premise. The equilibrium argument can proceed by comparing the two end states directly.[^267-2]

#### The free energies at the two ends

**Exact within the thermodynamic model.** For a simple compressible pure substance with fixed amount, the energy differential for a reversible change is $dU=T\,dS-p\,dV$. Take one mole and write $f=u-Ts$ with $u$ and $s$ the molar energy and entropy. The product rule gives

$$df=d u-T\,ds-s\,dT=-p\,dv-s\,dT,
\qquad \left(\frac{\partial f}{\partial v}\right)_T=-p .\tag{26.362}$$

Use this derivative on the physical homogeneous branches. Their smooth continuation in the model defines a free-energy function between them by the same derivative. At a given $T$ and applied pressure $p_s$, comparison of allowable homogeneous volumes is by $g=f+p_sv$. An interior minimizer is stationary. If both $v_l$ and $v_g$ are minimizers, then

$$f_v(v_l,T)=f_v(v_g,T)=-p_s,\qquad
p(v_l,T)=p(v_g,T)=p_s .\tag{26.363}$$

Stationarity only checks the slopes. If the amount in each phase may vary, the two minima must also have the same value by (26.123). Subtract the first value of $g$ from the second and use (26.362) to write the difference of $f$ as an integral. This gives

$$\begin{aligned}
0&=f(v_g,T)-f(v_l,T)+p_s(v_g-v_l)\\
 &=-\int_{v_l}^{v_g}[p(v,T)-p_s]\,dv .
\end{aligned}\tag{26.364}$$

The line of slope $-p_s$ through the two points on $f$ is a common tangent. For coexistence it must also support the homogeneous free energy globally. Indeed, from $g(v)\ge g(v_l)$ for every accessible $v$ we obtain $f(v)\ge f(v_l)-p_s(v-v_l)$. A line touching two merely stationary points could lie above another allowed state. Such a line would fail the minimum test even if the integral between its points vanished.

For an average volume $v$ between the endpoints, the gas mole fraction required by additivity is

$$x=\frac{v-v_l}{v_g-v_l}.\tag{26.365}$$

With an interface whose contribution is negligible per mole, this mixture has free energy $(1-x)f(v_l)+xf(v_g)$, exactly the value of the supporting line. Every weighted average of homogeneous states lies at or above that line because each constituent does. Thus, for this range of volumes and these candidate phases, the line gives the equilibrium free energy and its constant pressure follows from its slope. Integrating the model’s derivative between the endpoints is enough to compare energies. There is no need to compress a homogeneous sample through the unstable volumes.[^267-3]

#### The area as a function of pressure

**Worked model calculation.** Set $v_r=v/v_c$, $p_r=p/p_c$ and $T_r=T/T_c$, with the constants from (26.242). Substitution into the van der Waals expression and division by $p_c$ gives $p_r=8T_r/(3v_r-1)-3/v_r^2$. Details of the scaling are taken up in the next episode. Choose $T_r=0.9$. A primitive of the pressure with respect to $v_r$ is

$$H(v_r)=\frac{8T_r}{3}\log(3v_r-1)+\frac{3}{v_r}.\tag{26.366}$$

Its derivative equals $p_r$. For every pressure between the two turning pressures, use the smallest and largest roots $v_{r,l}(P)$ and $v_{r,g}(P)$ of $p_r(v_r)=P$. The signed excess area is

$$J(P)=H(v_{r,g}(P))-H(v_{r,l}(P))-P[v_{r,g}(P)-v_{r,l}(P)].\tag{26.367}$$

Differentiating with respect to the common pressure cancels the endpoint derivatives, because $H'=P$ at both endpoints. It leaves $J'(P)=-(v_{r,g}-v_{r,l})<0$. The smaller turning volume is about 0.71859719 at pressure 0.41984347, and the larger is about 1.52850496 at pressure 0.72401320. They bound the permissible three-root pressures. At $P=0.64$ the signed area is $+0.01240233$. At $P=0.65$ it is $-0.00520474$. Continuity and strict decrease therefore give one saturation pressure inside this bracket. Numerically, solving the three-root equation and bisecting that pressure bracket gives

| Quantity | Reduced value |
|---|---:|
| Saturation pressure | 0.64699835 |
| Liquid volume | 0.60340190 |
| Middle volume | 1.09052663 |
| Gas volume | 2.34884238 |
| Area of each lobe | 0.06175265 |

The middle volume is between the two turning volumes, where the pressure derivative is positive. The outer roots have negative pressure slope and therefore positive curvature of $f+p_sv$. In this model the function grows without bound as $v_r$ tends to $1/3$ from above, because $-H$ contains $-(8T_r/3)\log(3v_r-1)$. It also grows without bound at large $v_r$ for positive $p_r$, since the applied-pressure term grows linearly and $H$ grows only logarithmically. There are just three stationary points, so the two equal outer minima are global. The dimensionless areas in the table become work per mole upon multiplication by $p_cv_c$. These numerical values follow from the chosen van der Waals model and are absent from Maxwell’s lecture.


<figure id="fig26-15" class="fig drawn">
<a href="fig/maxwell-coexistence.png"><img src="fig/maxwell-coexistence.png" alt="Reduced van der Waals isotherm at a reduced temperature of 0.9. The coexistence pressure is 0.64699835 on the reduced scale. The signed regions above and below the line have equal magnitude, 0.06175265. The two diamonds mark the spinodals, the turning points of the homogeneous curve."></a>
<figcaption><strong>Fig. 26.15.</strong> Reduced van der Waals isotherm at a reduced temperature of 0.9. The coexistence pressure is 0.64699835 on the reduced scale. The signed regions above and below the line have equal magnitude, 0.06175265. The two diamonds mark the spinodals, the turning points of the homogeneous curve.</figcaption>
</figure>
### Consequence

Maxwell attributed the critical-point finding to Andrews and named van der Waals’s equation while assessing what a theory of molecules still had to explain. In the same discussion he directed the reader to Gibbs’s geometry for the properties of substances. The second installment, published a week later, returned to the molecules and to the problem of their specific heats. The two lines of work could already be pursued separately. A laboratory could use the location of the coexistence line to search for a phase without first deciding every detail of the molecular mechanics.[^267-4]

When the substance had yet to be turned into a visible liquid, even an approximate scale for that search would matter. The next test would begin with a gas whose critical curve had never been seen.

## 26.8 Amsterdam, 1880, and Leiden, 10 July 1908. Corresponding states and the first liquid helium

### Situation

Van der Waals took his Amsterdam appointment in 1877. In 1880 he returned to the two volumes his model gave for a saturated liquid and its vapour. In his paper for the Royal Academy, he credited Maxwell and Clausius with the pressure construction. He also recorded why he had held back a calculation of the whole boundary. He trusted the equation at volumes greater than $2b$, so he could use it with greater confidence on the liquid side near the critical point than farther down. Could he still compare the boundaries of different substances without calculating each from scratch? He proposed an isotherm with the pressure, volume and absolute temperature all expressed in fractions of their critical values. In that equation, he wrote, “het specifieke, is weggevallen”, the features peculiar to the individual substance have dropped out.[^268-1]

### Work

#### One reduced curve for the model

**Exact within the fixed-coefficient model.** Use absolute temperature and molar volume. Set $p=p_cp_r,\ v=v_cv_r,\ T=T_cT_r$, with $p_c=a/(27b^2),\ v_c=3b,\ RT_c=8a/(27b)$. The cubic equation of state in its factored form then reads

$$
\left(\frac{a}{27b^2}p_r+\frac{a}{9b^2v_r^2}\right)b(3v_r-1)
=\frac{8a}{27b}T_r .\tag{26.421}
$$

Cancel the common pressure–volume scale $a/(27b)$ to obtain the dimensionless equation

$$
\left(p_r+\frac{3}{v_r^2}\right)(3v_r-1)=8T_r,
\qquad
p_r(v_r,T_r)=\frac{8T_r}{3v_r-1}-\frac{3}{v_r^2},
\qquad v_r>\tfrac13 .\tag{26.422}
$$

The three critical scales still belong to the individual substance. Once used as units they give the same $p_r$ at the same $v_r,T_r$ for every member of this model. At $v_r=T_r=1$, the right-hand pressure is $4-3=1$, and both volume derivatives of the reduced pressure vanish. The reduced form uses a pressure times a volume on either side of (26.421), in J/mol. Each term of (26.422) is dimensionless.[^268-2]

The previous section’s equal-area condition survives this change of units. Let $p_{s,r}=p_s/p_c$, $v_{l,r}=v_l/v_c$ and $v_{g,r}=v_g/v_c$. Substitute $dv=v_c\,dv_r$ and divide by $p_cv_c>0$. For a pair of stable coexisting phases the condition becomes

$$
\begin{aligned}
p_r(v_{l,r},T_r)&=p_r(v_{g,r},T_r)=p_{s,r},\\
0&=\int_{v_{l,r}}^{v_{g,r}}\!\big[p_r(v_r,T_r)-p_{s,r}\big]\,dv_r\\
&=\frac{8T_r}{3}\ln\!\left(\frac{3v_{g,r}-1}{3v_{l,r}-1}\right)
+\frac{3}{v_{g,r}}-\frac{3}{v_{l,r}}-p_{s,r}(v_{g,r}-v_{l,r}) .
\end{aligned}\tag{26.423}
$$

The endpoint pressure equations and this integral contain only reduced quantities. With the same stability criterion, solving them at a given $T_r$ gives the same $p_{s,r},v_{l,r},v_{g,r}$ for both substances. Van der Waals wrote the argument in terms of a single reduced vapour-pressure function and a boundary with two volume branches. It lets an investigator use measured parts of one fluid's boundary to estimate where to look in another. The practical test is how well the data fit the common curve.[^268-3]

#### The experiment chooses which comparison to trust

Heike Kamerlingh Onnes had a hydrogen liquefier at Leiden and needed to determine whether a related process would give enough cooling to liquefy helium. His report names van der Waals’s theory as the reason to begin with “the determination of its isotherms”, especially at temperatures attainable with liquid hydrogen. He reported that the isotherms obtained in 1907 first indicated a helium critical temperature of about 5–6 K. The lowest curves, however, pointed to a lower value than the higher curves. These were extrapolations from compression data, with a possible failure of corresponding states precisely where the experiment needed it most. At the design stage he considered 5 and 7 atmospheres as estimates of helium's critical pressure. The compressor's 100 atmosphere ceiling then represented roughly 14 to 20 of those estimated critical pressures. This informed the choice of apparatus. The pressure in its coil would not itself be a measurement of the critical pressure.[^268-4]

The liquid hydrogen brought the compressed helium to about 15 K. Onnes needed further cooling from the helium itself. Consider a steady single stream through the valve with no accumulation in it. Per mole, the inlet does work $p_1v_1$ on the stream and the stream must do work $p_2v_2$ at the outlet. If heat exchange, shaft work and changes in bulk kinetic and potential energy are negligible, the energy balance is $u_2-u_1=p_1v_1-p_2v_2$. Hence the molar enthalpy $h=u+pv$ is equal at the two ends. For a smooth single-phase equilibrium branch of fixed composition, $dh=T\,ds+v\,dp$. From $dg=-s\,dT+v\,dp$ comes $ds=(C_p/T)dT-(\partial v/\partial T)_p\,dp$, with $C_p=T(\partial s/\partial T)_p$. Thus $dh=C_p\,dT+[v-T(\partial v/\partial T)_p]dp$. Setting $dh=0$ and taking finite $C_p>0$ gives the local test.

$$
\left(\frac{\partial T}{\partial p}\right)_h
=\frac{T(\partial v/\partial T)_p-v}{C_p} .\tag{26.424}
$$

The numerator has units of molar volume and the ratio units K/Pa. For a stable gas with a positive ratio, a pressure drop cools it. The ideal gas gives $T(\partial v/\partial T)_p=v$ and zero cooling in this limit. In the Leiden cycle the returning gas cooled the incoming compressed gas through the walls of the regenerator. This allowed the small temperature drops to build on one another. Onnes judged the measured isotherms and the available hydrogen temperature together. He credited Dewar for the hydrogen liquefaction, the silvered vacuum glasses and the cold charcoal method used to remove other gases. He also credited the chemists who had collaborated on preparing the helium with G. J. Flim, whom he called “chief of the technical department of the cryogenic laboratory”.[^268-5]

<figure id="fig26-16" class="fig gallery">
<a href="img/onnes-1908-apparatus.jpg"><img src="img/onnes-1908-apparatus.jpg" alt="Leiden helium apparatus, plate I in English Proceedings" width="988" height="1540"></a>
<figcaption><strong>Fig. 26.16.</strong> Plate I in Kamerlingh Onnes&#x27;s 1908 report shows the helium apparatus at Leiden. <a href="https://upload.wikimedia.org/wikipedia/commons/e/ec/Proceedings_of_the_section_of_sciences_%28IA_proceedingsofsec111koni%29.pdf#page=209" style="display:inline">Proceedings XI, PDF p. 209</a>.</figcaption>
</figure>

On Friday 10 July the Leiden group started preparing liquid hydrogen at 5:45 a.m. Twenty litres were ready at 1:30 p.m. During the evening run the thermometer beneath the expansion valve settled to a reading below 5 K while the liquid was still difficult to see. The report says that its first appearance escaped observation. By 7:30 p.m. a surface reflecting light from below was clearly visible where the two wires of the thermoelement crossed it. Kuenen arrived at this point. Onnes compared the appearance with the meniscus of carbonic acid in a Cagniard de la Tour tube.[^268-6]

<figure id="fig26-17" class="fig gallery">
<a href="img/onnes-and-van-der-waals.jpg"><img src="img/onnes-and-van-der-waals.jpg" alt="Onnes seated left, van der Waals standing at the helium apparatus" width="691" height="980"></a>
<figcaption><strong>Fig. 26.17.</strong> Kamerlingh Onnes, seated, and van der Waals beside the helium apparatus. Leiden Lab Archive 095 dates this photograph to 1911, Commons to 1908, and the Linda Hall Library to 1909. Onnes&#x27;s written report dates the experiment. <a href="https://commons.wikimedia.org/wiki/File:Heike_Kamerlingh_Onnes_and_Johannes_Diderik_van_der_Waals.jpg" style="display:inline">Commons</a>. <a href="https://www.lorentz.leidenuniv.nl/history/KOL_archive/photographs/pages/page_98.html" style="display:inline">Leiden Lab Archive 095</a>. <a href="https://www.lindahall.org/about/news/scientist-of-the-day/heike-kamerlingh-onnes/" style="display:inline">Linda Hall Library</a>.</figcaption>
</figure>

The report distinguishes several quantities. When the level had already fallen, an observed 60 cm³ remained in the vessel, with considerably more already drawn off. Gas evaporated from that sample was separately collected, and density and spectroscopy were among the checks on its identity. Onnes reported a boiling-point reading of about 4.3 on his constant-volume helium thermometer. At fixed amount and bulb volume the ideal gas relation would give $T/T_{\rm ref}=p_{\rm bulb}/p_{\rm ref}$ for a calibrated pressure reference. For a nonideal gas the right-hand side must be multiplied by $Z_{\rm ref}/Z$, where $Z=p_{\rm bulb}v/(RT)$. He allowed a correction of a few tenths in going to the absolute scale and gave roughly 4.5 K as a possibility. From the liquid data he inferred a larger $b$ and conjectured a critical pressure of 2 or 3 atmospheres in place of his higher design estimates. The numbers describe different inferences from the original experiment.[^268-7]

### Consequence

In his Nobel lecture of 12 December 1910, van der Waals recalled that Clausius's 1857 treatment of heat as motion had suggested to him that the same molecules should remain in motion as the gas was compressed and even when it became liquid. The lecture also returned to the quantitative reservation that mattered in 1880. Of the equation with constant $a$ and $b$, he wrote that he had “never expected this equation” to agree numerically with experiment in that form. He pointed to the changing effective $b$ in his 1873 comparison with Andrews. The helium experiment gave the method a use commensurate with that reservation. A common curve helped decide which isotherms to measure and how to cool the gas. The separate liquid surface and the analysis of the recovered gas established what the apparatus had made.[^268-8]

Andrews could pass from gas to liquid continuously by going round the end of the coexistence line. Onnes entered coexistence and recognized the liquid by the boundary already present when he saw it. In both cases the substance stayed the same. At a fixed temperature the two volumes of a pure substance can coexist when the phases share a pressure and the same molar $f+p_sv$. A mixture allows the amounts of its constituents to vary independently. The next chapter asks which further conditions follow from being able to move each constituent from one phase to another.

## Symbols used in individual sections

| Section | Symbols | Meaning |
|---|---|---|
| 26.1 | $A,C,H,M,h,l,\alpha,\delta,\epsilon,\rho$ | Area, comparison capacity, reference pressure, specimen mass, level difference, graph ordinate, expansion coefficient, compressed-volume ratios and densities. |
| 26.2 | $i,j,m,s,x,y,z,X,Y,Z,P,L,U,A,\omega,C,F,u,M,c$ | Particle indices, mass, time, Cartesian coordinates and force components, period, bounds on position and speed, oscillator amplitude, frequency, energy coefficient, force and pair potential, total mass and mass-weighted speed. $A$ also denotes area and $U$ external potential energy in the force derivation. |
| 26.3 | $p_0,\kappa_T,x,A,B,a^2,S,u,s$ | Applied pressure, compressibility, gas mole fraction, intercept, slope parameter and capillary quantity in Mendeleev’s fit, total entropy, and molar energy and entropy. |
| 26.4 | $i,j,m,C,F,u,G,\ell,\theta,\alpha,\beta,\gamma,\delta,\rho,\varrho,k_{\rm B},N_{\rm A}$ | Pair indices, mass, historical thermal coefficient, Boltzmann-factor difference, pair energy, pair distribution, free path, angle of contact, historical expansion coefficient and equation labels, historical distance, bulk number density, Boltzmann constant and Avogadro constant. |
| 26.5 | $C,x,\alpha$ | Temperature-dependent numerator in the pressure model, repeated root and historical expansion coefficient. |
| 26.6 | $A,B,C,M,P,u,w,i,m,x,\alpha,\eta,\rho,\sigma$ | Constants, molecular weight, mass and amounts in the historical notation, pressure and volume, index, expansion variable and coefficient, packing fraction, gas mass density and density of the sphere material. |
| 26.7 | $U,S,u,s,W,x,H,J,P$ | Energy and entropy, their molar forms, cycle work, gas mole fraction, primitive of the reduced pressure, signed excess area and trial reduced pressure. |
| 26.8 | $u,s,h,C_p,Z,\rho$ | Molar energy, entropy, enthalpy, isobaric heat capacity, compression factor and density. |
| Solutions | $x,C,I,K,p,v,\tau$ | Mixture fraction, thermal numerator, moment of inertia, kinetic energy, pressure, volume and averaging time. |

The symbols $\pi$, $\Delta$, $\partial$ and $e$ denote the circle constant, a finite difference, a partial derivative and the base of the natural logarithm. $O$ denotes a bounded-order remainder and $o$ a remainder of smaller order in the stated limit.

## Not found

- Andrews gave a critical temperature from three trials. The original individual results and a modern absolute-pressure calibration of the entire air-comparator series were unavailable.
- The date of the Belfast mixture conversation within the 1874 meeting and the exact day of Maxwell’s letter remain unresolved. The original print of Thomson’s dotted diagram and its 1912 reprint agree on the two labelled isotherms.
- Van der Waals did not supply all the individual corrections used in his fitted table. A few numbers in the thesis disagree at the precision displayed. The separately printed 1874 Russian meeting records and the complete 1875 book of Mendeleev were unavailable for direct comparison.
- The three catalogue datings of the photograph with Kamerlingh Onnes and van der Waals disagree. The identification of liquid helium is based on the printed experiment and its recorded time.

## Problems

1. Andrews measured a height difference of 178 mm of mercury. Convert it to a fraction of a standard atmosphere using a 760 mm reference. What pressure results when this correction is subtracted from an air-comparator estimate of 48.04 atmospheres, and what material hypothesis still enters the use of that result?
2. If the endpoint derivative of the moment of inertia changes by $8\,\mathrm{kg\,m^2/s}$ over a time interval of 2 s, calculate the finite-time correction to the kinetic energy in the virial identity. For what intervals does it vanish exactly in periodic motion?
3. A model has homogeneous volumes 1 and 3 in equilibrium at the same pressure. Find the mole fraction of gas at average volume 1.6. A third stationary volume has a positive slope of pressure with volume. What does this say about its local stability?
4. Double the contact diameter of a hard sphere at the same temperature. Find the factor by which the dilute molar second virial coefficient changes and the ratio of that coefficient to the total hard volume of one mole of the new spheres.
5. Change the fixed model constants from $a,b$ to $2a,b/2$. Use the triple-root formulas to find the ratios of critical volume, pressure, temperature and critical compression factor to their original values.
6. A gas constant is given per kilogram-molecule with pressure in kilograms-force per square metre and volume in cubic metres. What factors convert its energy units to joules and its amount units to moles? Apply them to 845 in those units.
7. At $T_r=0.9$ the signed area is positive at 0.64 and negative at 0.65. Derive its derivative with respect to pressure. Which direction must the equilibrium pressure lie from 0.64? Could there be a second pressure of equal areas in the three-root interval?
8. At critical-scaled temperature 1 and volume 1, calculate the reduced pressure and its first derivative with respect to reduced volume. What assumptions about universality would be tested by extrapolating this reduced equation to helium?

## Solutions

1. The correction is $178/760=89/380$ atmosphere, about 0.23421. Subtracting from 48.04 gives about 47.81 atmospheres. Its use as an estimate of the carbon dioxide pressure still depends on the relation used to infer the air pressure from its compression.
2. The correction is the change in $I'$ divided by $4\tau$, hence $8/(4\times2)=1$ J, with positive sign for the stated rise of $I'$. It vanishes over any integer number of periods, or whenever the two endpoint values of $I'$ coincide.
3. Equation (26.365) gives $x=(1.6-1)/(3-1)=0.3$. With the pressure held fixed the positive slope gives negative curvature of $f+pv$ at the middle stationary volume. A sufficiently small volume change lowers the function there.
4. The excluded volume is proportional to the cube of the diameter, so the coefficient rises by a factor of eight. Both before and after the change it is four times the physical volume of one mole of the model particles.
5. The volume ratio is $1/2$. The pressure ratio is $2/(1/2)^2=8$ and the absolute temperature ratio is $2/(1/2)=4$. The critical compression factor stays at $3/8$, so its ratio to its old value is one.
6. A kilogram-force metre is 9.80665 J, and one kilogram-molecule is 1000 mol. Thus $845\times9.80665/1000\simeq8.287$ J/(mol K). The extra digit in the conversion describes the arithmetic applied to the printed input.
7. Endpoint terms cancel when differentiating (26.367) because both endpoint pressures equal the trial pressure. The derivative is $-(v_{r,g}-v_{r,l})$, strictly negative for distinct endpoints. The pressure is above 0.64 and below 0.65. On the open interval of three distinct roots strict decrease precludes a second zero.
8. At $T_r=v_r=1$, $p_r=8/(3-1)-3=1$. The volume derivative there is $-24/4+6=0$. Predicting helium’s behaviour from the same reduced curve would require a common reduced equation of state with the same dimensionless coefficients. An experimental comparison requires independent critical scales and an account of where the classical model departs from the gas and liquid observations.

[^260-1]: Type D and Type H. Van der Waals, Leiden dissertation (1873), title and preface pp. V–VI. Andrews, 1869 Bakerian Lecture pp. 575–590. James Thomson, *Nature* 2 (1870) pp. 278–281 and *Collected Papers in Physics and Engineering* (1912) pp. lxxi–lxxiii and 276–325. Kamerlingh Onnes, *Proceedings of the Royal Academy* XI (1908) pp. 168–185. Life dates are documented in the relevant episode notes.

[^260-2]: Type D. Thomas Andrews, “The Bakerian Lecture.—On the Continuity of the Gaseous and Liquid States of Matter”, *Philosophical Transactions* 159 (1869), [pp. 575–576, 583–584](https://www3.nd.edu/~powers/ame.20231/andrews1869.pdf), original journal scanned at Notre Dame. His first published account describes the disappearance and the steep but continuous 31.1°C readings.

[^260-3]: Type D. Rudolf Clausius, “Ueber einen auf die Wärme anwendbaren mechanischen Satz”, *Annalen der Physik und Chemie* 141 (1870), pp. 124–130. Van der Waals, [*Over de continuiteit van den gas- en vloeistoftoestand*](https://www.lorentz.leidenuniv.nl/IL-publications/dissertations/sources/vanderWaals_1873.pdf) (1873), pp. 56, 84–86 and 121–122. Maxwell, “On the Dynamical Evidence of the Molecular Constitution of Bodies”, *Nature* 11 (1875), pp. 357–359 and 374–377. The three expressions in the table use this book's notation.

[^260-4]: Not a claim about the past. Conversions use modern laboratory reference units. The standard atmosphere and conventional mercury column are reference conversions, and the latter does not calibrate Andrews's empirical compressed-air comparator.

[^261-1]: Type D. Thomas Andrews, “The Bakerian Lecture.—On the Continuity of the Gaseous and Liquid States of Matter”, *Philosophical Transactions of the Royal Society of London* 159 (1869), [pp. 575–576](https://www3.nd.edu/~powers/ame.20231/andrews1869.pdf#page=1), original print on images. The head gives the receipt and reading dates. The quoted words are Andrews's letter to Dr Miller as reprinted on p. 576 and are retrospective for the experiment. The letter was published in Miller's *Chemical Physics*, 3rd ed. (1863), p. 328, according to Andrews.

[^261-2]: Type D. Andrews, [pp. 576–579 and plate LXIII](https://www3.nd.edu/~powers/ame.20231/andrews1869.pdf#page=2), original print. The apparatus, last records of purity, calibration and pressure limitations are on these pages. The direct credit to J. Cumine is the note on p. 578.

[^261-3]: Type D. Andrews, [pp. 579–581](https://www3.nd.edu/~powers/ame.20231/andrews1869.pdf#page=5), images. The two mark results, thermal factors, compressed volumes and mercury correction are on p. 580. The values in (26.4) use rounded working inputs, as printed. The reduction equivalences and uncertainty propagation are this book's reconstructions.

[^261-4]: Type D. Andrews, [pp. 581–586 and 590](https://www3.nd.edu/~powers/ame.20231/andrews1869.pdf#page=7), original print images. Table I and mixture discussion pp. 581–582, Table II p. 582, original graph and critical threshold p. 583, Table III p. 584, Tables IV–VI pp. 585–586, appendix p. 590. Temperatures are recorded as printed; the experiment's air table heading is $t$ and carbonic-acid heading $t'$. Half-unit rounding of the published decimal does not measure instrument uncertainty.

[^261-5]: Type D. Andrews, [pp. 586–589](https://www3.nd.edu/~powers/ame.20231/andrews1869.pdf#page=12), images. The high-temperature path is given as an example. Andrews ends with a distinction between gas and vapour based on whether the temperature exceeds the critical point. This book uses the historically named substance and modern chemical identification where the context requires it.

[^261-6]: Type D. D. Mendelejeff, “Ueber die Ausdehnung der Flüssigkeiten beim Erwärmen über ihren Siedepunkt”, *Annalen der Chemie und Pharmacie* 119 (1861), [pp. 2–8](https://archive.org/download/annalenderchemi26liebgoog/page/n13/mode/1up), images of first print. Calibration and meniscus are on pp. 5–6, vapour reduction and density agreement on pp. 7–8. Quotations and the thermal/compression values are read in the original. The derivatives, reciprocal uncertainty bound and working examples are computations by this book.

[^261-7]: Type D. Mendelejeff, [pp. 9–11](https://archive.org/download/annalenderchemi26liebgoog/page/n20/mode/1up), original images. The phrase and Heidelberg dateline are on p. 11. Translation by this book. The absolute boiling concept does not warrant quoting an extrapolated temperature as a direct measurement of the critical point.

[^261-8]: Not a claim about the past. The rounded-pressure calculations treat the reference numerator and nominal comparison factors as exact within the modeled contributions. The observed spreads and input resolution come from the historical papers. The volume loss near 31.1°C is $(108.7-60.9)/108.7$.

[^262-1]: Type D and Type H. Rudolf Clausius, “Ueber einen auf die Wärme anwendbaren mechanischen Satz”, *Annalen der Physik und Chemie* 141 (1870), [pp. 124–130](https://archive.org/details/sim_annalen-der-physik_1870_141_9), original images. The head on p. 124 gives 13 June 1870 and says the author communicated the paper. It refers to his earlier treatment in *Annalen* 116, p. 73. The sequence of his chairs and his earlier heat and gas arguments are documented in Chapters 14 and 20. Translations from the German by this book.

[^262-2]: Type D. Clausius, pp. 124–125, [original image p. 125](https://archive.org/download/sim_annalen-der-physik_1870_141_9/page/leaf142_w1200.jpg). His examples and conditions introduce the proof; the theorem sentence and the definition of the mean force moment are on p. 125.

[^262-3]: Type D. Clausius, pp. 129–130, [original p. 129](https://archive.org/download/sim_annalen-der-physik_1870_141_9/page/leaf146_w1200.jpg) and [p. 130](https://archive.org/download/sim_annalen-der-physik_1870_141_9/page/leaf147_w1200.jpg). The original starts from the product-rule identity for $x^2$ and distinguishes the periodic and bounded irregular cases.

[^262-4]: Not a claim about the past. The finite-window limiting conditions, oscillator, and impulse interpretation are the book's modern formulations. The oscillator keeps the endpoint term instead of imposing stationarity for every finite time window.

[^262-5]: Type D. Clausius, [p. 126](https://archive.org/download/sim_annalen-der-physik_1870_141_9/page/leaf143_w1200.jpg) and [p. 127](https://archive.org/download/sim_annalen-der-physik_1870_141_9/page/leaf144_w1200.jpg), first-print images. The printed $X\,dy$ occurs on p. 126 under the work expression. The chapter gives the dot product in the convention of his force components on p. 125. His sign of the central force and the term *Ergal* are on pp. 126–127.

[^262-6]: Type D. Clausius, [p. 128](https://archive.org/download/sim_annalen-der-physik_1870_141_9/page/leaf145_w1200.jpg) image, external term and the separate appeal to simultaneous phases under similar circumstances. The explicit wall integral is the book's derivation of Clausius's pressure term. Van der Waals later derives the same term in the thesis, pp. 9–10, with his own notation. The pressure decomposition uses the gas and wall for the boundary descriptions given in the text.

[^263-1]: Type D. James Thomson, [“The Continuity of the Gaseous and Liquid States of Matter”](https://archive.org/details/paper-doi-10_1038_002278a0), *Nature* 2, 4 August 1870, pp. 278–281, first-print images. For Andrews’s 2 June 1871 discourse, see the [contemporary report](https://www.nature.com/articles/004186a0), pp. 186–188. The [Edinburgh proceedings report](https://dbc.wroc.pl/Content/3106/PDF/3173.pdf#page=11), *Nature* 4, 10 August 1871, p. 291, gives the words quoted here under Thursday 3 August. For Thomson’s earlier freezing result see chapter 16 and Andrews’s acknowledgment on p. 589 of the original Bakerian lecture.

[^263-2]: Type D for the published response to Andrews, and R for the account of his earlier work. D. Mendelejeff, “Ueber die absolute Siedetemperatur der Flüssigkeiten”, *Annalen der Physik und Chemie* 141 (1870), [pp. 618–626](https://archive.org/details/sim_annalen-der-physik_1870_141_12/page/n137/mode/1up), images. The dateline is on p. 626. His pressure value summarizes Andrews’s work and supplies no independent pressure measurement. His treatment of cooling and of an intermediate condition occurs on pp. 623–626.

[^263-3]: Type D. James Thomson, “Considerations on the Abrupt Change at Boiling or Condensing in Reference to the Continuity of the Fluid State of Matter”, *Proc. R. Soc.* 20 (1871–1872), pp. 1–8, first-print images [p. 4](https://archive.org/download/proceedingso20187172roya/page/n21/mode/1up) for the figure and [p. 7](https://archive.org/download/proceedingso20187172roya/page/n24/mode/1up) for the unstable part. Reprinted in *Collected Papers in Physics and Engineering* (1912), [p. 281](https://archive.org/details/collectedpapersi00thomrich/page/n393/mode/1up) for the curve and [p. 282](https://archive.org/details/collectedpapersi00thomrich/page/n394/mode/1up) for the model. The bracket about Maxwell is editorial in the 1912 edition. Equations (26.121)–(26.123) are modern reconstruction.

[^263-4]: Type D for the measurements and calculations as given on [pp. 620–622](https://archive.org/details/sim_annalen-der-physik_1870_141_12/page/n139/mode/1up) of Mendeleev (1870), also R for the earlier Russian account embedded there. The first Russian version was not compared directly. The last-digit calculation in (26.125) is this book’s.

[^263-5]: Type D in reprint. James Thomson, “Speculations on the Continuity of the Fluid State of Matter”, Edinburgh, 1871, in *Collected Papers* (1912), [p. 287](https://archive.org/details/collectedpapersi00thomrich/page/n399/mode/1up). Thomson’s lettering identifies the endpoint as E and the triple point as T. The accompanying prose follows the geometry in contemporary pressure and temperature notation. The first printing in the Association report was not compared directly.

[^264-1]: Type D. Van der Waals, *Over de continuiteit van den gas- en vloeistoftoestand* (Leiden, 1873), [title page](https://www.lorentz.leidenuniv.nl/IL-publications/dissertations/sources/vanderWaals_1873.pdf#page=7) and [preface p. VI](https://www.lorentz.leidenuniv.nl/IL-publications/dissertations/sources/vanderWaals_1873.pdf#page=10), images. Translation by this book. Type H for the teaching route and admission history, [A. J. Kox’s biography](https://www.dbnl.org/tekst/kox_001vans01_01/kox_001vans01_01_0014.php). The date of attainment is in the [Leiden doctorate record](https://www.lorentz.leidenuniv.nl/history/explosion/HAL_tree.html).

[^264-2]: Type D. Van der Waals, [preface pp. V–VI](https://www.lorentz.leidenuniv.nl/IL-publications/dissertations/sources/vanderWaals_1873.pdf#page=9) and [p. 3](https://www.lorentz.leidenuniv.nl/IL-publications/dissertations/sources/vanderWaals_1873.pdf#page=15). He calls his research “het gevolg van den wensch om een grootheid te kennen”, the result of the wish to know a quantity, which he then identifies as the molecular pressure in Laplace’s theory. The early pages directly cite Clausius 1870. James Thomson is credited on p. 81.

[^264-3]: Type D. Thesis [pp. 9–10](https://www.lorentz.leidenuniv.nl/IL-publications/dissertations/sources/vanderWaals_1873.pdf#page=21), image, original eqs. (9) and (10). Equations (26.181)–(26.182) use the book's sign and pair conventions.

[^264-4]: Type D. Thesis [pp. 12–16](https://www.lorentz.leidenuniv.nl/IL-publications/dissertations/sources/vanderWaals_1873.pdf#page=24), eq. (13), and [pp. 54–55](https://www.lorentz.leidenuniv.nl/IL-publications/dissertations/sources/vanderWaals_1873.pdf#page=66), layer and density argument, images. Equation (13) is followed by a warning about the use of point molecules.

[^264-5]: Type D. Thesis [pp. 51–53](https://www.lorentz.leidenuniv.nl/IL-publications/dissertations/sources/vanderWaals_1873.pdf#page=63), images. The hemisphere, free-path estimates and volume restriction occur on consecutive pages. The projected-flux comparison is a modern qualification.

[^264-6]: Type D. Thesis [pp. 52, 55–56](https://www.lorentz.leidenuniv.nl/IL-publications/dissertations/sources/vanderWaals_1873.pdf#page=67), images. The printed (δ) is on p. 56. The unit normalization is by this book. Mendeleev’s different normalization for an ideal gas appears in §26.6.

[^264-7]: Not a claim about the past. Equations (26.184)–(26.187) are the modern dilute comparison and require the statistical and size limits stated in the text. The thesis warning is in the source given in note 5.

[^265-1]: Type D. Van der Waals, thesis [pp. 74–77](https://www.lorentz.leidenuniv.nl/IL-publications/dissertations/sources/vanderWaals_1873.pdf#page=86), images. P. 75 discusses the correction for the compressed-air comparator. It gives no row-by-row conversion. Andrews's definition and observations appear in his original Bakerian lecture, pp. 578–582.

[^265-2]: Type D. Thesis [p. 81](https://www.lorentz.leidenuniv.nl/IL-publications/dissertations/sources/vanderWaals_1873.pdf#page=93) and [foldout](https://www.lorentz.leidenuniv.nl/IL-publications/dissertations/sources/vanderWaals_1873.pdf#page=149), images. Van der Waals refers to Maxwell p. 125 and gives the reference to Thomson’s British Association report in a footnote.

[^265-3]: Type D. Thesis [pp. 84–85](https://www.lorentz.leidenuniv.nl/IL-publications/dissertations/sources/vanderWaals_1873.pdf#page=96), triple root and its consequences. The separate derivative proof and turning-point analysis use this book’s notation.

[^265-4]: Type D. Thesis [pp. 74–76](https://www.lorentz.leidenuniv.nl/IL-publications/dissertations/sources/vanderWaals_1873.pdf#page=86), images, especially p. 76 for the new volume unit and equation. The conversion treats 0.76 as the numerical factor the thesis uses. The recalculated coefficients follow from that printed normalization.

[^265-5]: Type D. Thesis [pp. 76–78](https://www.lorentz.leidenuniv.nl/IL-publications/dissertations/sources/vanderWaals_1873.pdf#page=88), table and analysis, and [p. 81](https://www.lorentz.leidenuniv.nl/IL-publications/dissertations/sources/vanderWaals_1873.pdf#page=93), comparison with the figure. The two readings are preserved as printed.

[^265-6]: Type D. Thesis [pp. 78–79](https://www.lorentz.leidenuniv.nl/IL-publications/dissertations/sources/vanderWaals_1873.pdf#page=90), images. The recomputation uses the displayed constants and carries extra digits to show the size of the numerical differences. At fixed $C$, the approximate change of the thermal term applies for $|\Delta b|\ll v-b$.

[^265-7]: Type D. Thesis [p. 86](https://www.lorentz.leidenuniv.nl/IL-publications/dissertations/sources/vanderWaals_1873.pdf#page=98) and Andrews, Bakerian lecture [pp. 583–584](https://www3.nd.edu/~powers/ame.20231/andrews1869.pdf#page=9), images. The original $1/169$ is a volume ratio at the temperature of Andrews’s example. The pressure estimates are on the scales specified by van der Waals.

[^265-8]: Type D. Thesis [pp. 121–122](https://www.lorentz.leidenuniv.nl/IL-publications/dissertations/sources/vanderWaals_1873.pdf#page=133), images. The quote translation follows the text of §75. The two comparisons are those in p. 121.

[^266-1]: Type D. Andrews to James Thomson, 5 February 1874, printed by J. Larmor and J. T. Bottomley, eds., *Collected Papers in Physics and Engineering by James Thomson* (Cambridge, 1912), biographical sketch [p. lxxi](https://upload.wikimedia.org/wikipedia/commons/f/f4/Collected_papers_in_physics_and_engineering_%28IA_collectedpapersi00thomrich%29.pdf#page=77). The letter names Bessy without stating her relationship to Andrews. Type H for the editors’ account of the Greenock lecture on the same page. 26:L-C26-51.

[^266-2]: Type D. Andrews to James Thomson, 15 and 16 April 1874, same edition, [pp. lxxii–lxxiii](https://upload.wikimedia.org/wikipedia/commons/f/f4/Collected_papers_in_physics_and_engineering_%28IA_collectedpapersi00thomrich%29.pdf#page=78). “Let me have the apparatus” is from the first letter. Andrews gives Regnault’s results at second hand. 26:L-C26-52.

[^266-3]: Types D and H. [*Nature* 10, p. 308, 20 August 1874](https://archive.org/details/paper-doi-10_1038_010308a0), opening, and [3 September, p. 361](https://doi.org/10.1038/010361a0), publisher’s extract on the close. Campbell and Garnett, [*The Life of James Clerk Maxwell*](https://jimonlight.com/wp-content/uploads/2010/06/maxbio.pdf#page=194), original p. 372, p. 182 of the electronic edition, on the meeting. For Maxwell’s account of Belfast see the letter cited below. 26:L-C26-50.

[^266-4]: Type D through a later transcription, [editorial note 78 to Mendeleev’s list of writings](https://ru.wikisource.org/wiki/Список_моих_сочинений_%28Менделеев%29), for the physical communication and its equation. Type R for Mendeleev’s own entry 78 in the list, which gives 7 September and a different or incomplete page number. Type H for the chronology and locators, V. N. Goloushkin, [*Uspekhi fizicheskikh nauk* 45 (1951), pp. 617–619, 621](https://ufn.ru/ufn51/ufn51_12/Russian/r5112_c.pdf#page=2), refs. 3–4. Goloushkin gives 12 and 17 September and distinguishes the separately paginated chemistry and physics sections of the joint journal, vol. 6, no. 7, section I, pp. 208 and 121 respectively. The first-print minutes have not been examined. 26:L-C26-35.

[^266-5]: Type D. D. I. Mendeleev, *Объ упругости газовъ*, part I (St Petersburg, 1875), ch. II, [§20, original equation and table reproduced as figs. 14–15](https://premisrecerca.uvic.cat/sites/default/files/webform/tr_constants_uvic.pdf#page=21), p. 22 of the reproduction. Type H. [Goloushkin, pp. 618–619, 621](https://ufn.ru/ufn51/ufn51_12/Russian/r5112_c.pdf#page=3), refs. 9–10, identifies §20 with the 1875 volume. The reproduction’s caption dates it to 1874. Original folio number and full unit definitions remain unchecked. 26:L-C26-36.

[^266-6]: Type D. D. de Mendeleef, “Mendeleef’s Researches on Mariotte’s Law”, *Nature* 15, [22 March 1877, pp. 455–457](https://archive.org/details/paper-doi-10_1038_015455b0), and [5 April, pp. 498–500](https://dbc.wroc.pl/Content/14890/PDF/16745.pdf#page=15), especially p. 499, right column, for the equation, units and qualification. 26:L-C26-39.

[^266-7]: Type D. A. Horstmann, “Theorie der Dissociation”, *Justus Liebig’s Annalen der Chemie und Pharmacie* 170 (1873), pp. 192–210, receipt on p. 192, temperature and dissociation case on [pp. 198–199](https://archive.org/details/justusliebigsan01unkngoog/page/n615/mode/1up). The words and gas law are on p. 199. 26:L-C26-37.

[^266-8]: Type D. J. Clerk-Maxwell, “Van der Waals on the Continuity of the Gaseous and Liquid States”, [*Nature* 10, 15 October 1874, pp. 477–480](https://archive.org/details/paper-doi-10_1038_010477a0), p. 479 for the pair sum and the kinetic assumption, p. 480 for the wall argument. 26:L-E26-12, 26:L-E26-14.

[^266-9]: Type D. Same review, p. 480, left column for the logarithm, right for the acknowledgment. Equations (26.310)–(26.311) compare the printed forms under the sphere interpretation. 26:L-E26-13, 26:L-E26-14.

[^266-10]: Type D. Maxwell to Andrews, extract in P. G. Tait and A. Crum Brown, eds., *The Scientific Papers of the Late Thomas Andrews* (1889), Memoir [pp. liv–lv](https://archive.org/details/cu31924012212019/page/n63/mode/1up), p. liv for the mixture and p. lv for the model. Type H for the editors’ dating of the letter to November 1874. The extract gives no exact day. 26:L-C26-50.

[^267-1]: Type D. J. Clerk-Maxwell, “On the Dynamical Evidence of the Molecular Constitution of Bodies”, *Nature* 11 (4 March 1875), [pp. 357–359](https://archive.org/details/paper-doi-10_1038_011357a0), first-print images. The lecture date is on p. 357. The figure is on p. 358.

[^267-2]: Type D. Maxwell, pp. 358–359, curve, paths and labels. P. 359 identifies C to E as unstable and presents the hypothetical isothermal work argument. The sign of (26.361) uses the directions specified in this episode.

[^267-3]: Not a claim about the past. Equations (26.362)–(26.367) present the free-energy argument and a numerical application under the stated assumptions. The two-phase additivity argument ignores interfacial work per mole, as is appropriate for the bulk thermodynamic limit with phase domains of macroscopic size.

[^267-4]: Type D. Maxwell, p. 359, final paragraphs on Andrews, van der Waals and Gibbs, and [second installment](https://archive.org/details/paper-doi-10_1038_011374a0), pp. 374–377 (11 March 1875), especially pp. 375–376 for specific heats. Gibbs's mathematical treatment begins in chapter 27.

[^268-1]: Type D. J. D. van der Waals, *Onderzoekingen omtrent de overeenstemmende eigenschappen der normale verzadigden-damp- en vloeistoflijnen voor de verschillende stoffen en omtrent een wijziging in den vorm dier lijnen bij mengsels*, *Verhandelingen der Koninklijke Akademie van Wetenschappen* 20 (1880), [pp. 1, 3–4](https://dwc.knaw.nl/pub/bronnen/Johannes_Diderik_van_der_Waals-Onderzoekingen_omtrent_de_overeenstemmende_eigenschappen_der_toestands-vergelijkingen_der_verschillende_stoffen.pdf#page=10), Huygens Institute digitization (PDF pp. 8, 10–11). P. 1 credits Maxwell in 1875 and Clausius in 1879. P. 3 gives the model qualification. P. 4 supplies the Dutch phrase. Type H for the Amsterdam appointment, [Historical account of the University of Amsterdam](https://staff.fnwi.uva.nl/j.deboer/master/websites/history.php).

[^268-2]: Type D. Van der Waals (1880), [pp. 3–4](https://dwc.knaw.nl/pub/bronnen/Johannes_Diderik_van_der_Waals-Onderzoekingen_omtrent_de_overeenstemmende_eigenschappen_der_toestands-vergelijkingen_der_verschillende_stoffen.pdf#page=10), §3, Eq. (2). His $t$ in the unreduced equation is Celsius; his reduction uses absolute temperature. Equations (26.421)–(26.422) use modern molar notation.

[^268-3]: Type D. Van der Waals (1880), [pp. 4–6](https://dwc.knaw.nl/pub/bronnen/Johannes_Diderik_van_der_Waals-Onderzoekingen_omtrent_de_overeenstemmende_eigenschappen_der_toestands-vergelijkingen_der_verschillende_stoffen.pdf#page=11), §§4–5, pressure relation and two saturation volume branches. The reduced equation and the application of the equal-area rule are in the paper. The notation and stability framing here follow sections 26.5 and 26.7.

[^268-4]: Type D. H. Kamerlingh Onnes, “The liquefaction of helium”, Physical Laboratory at Leiden Communication No. 108, English proceedings translation in *Proceedings of the Royal Academy of Sciences at Amsterdam* 11 (1908), [p. 168, §1](https://upload.wikimedia.org/wikipedia/commons/e/ec/Proceedings_of_the_section_of_sciences_%28IA_proceedingsofsec111koni%29.pdf#page=192), [pp. 170–171](https://upload.wikimedia.org/wikipedia/commons/e/ec/Proceedings_of_the_section_of_sciences_%28IA_proceedingsofsec111koni%29.pdf#page=194) and [p. 173](https://upload.wikimedia.org/wikipedia/commons/e/ec/Proceedings_of_the_section_of_sciences_%28IA_proceedingsofsec111koni%29.pdf#page=197). The English quotation is from the contemporary translation. The 100 atmospheres relate to the compressor/coil; the two critical-pressure estimates are conditional on different values of $b$.

[^268-5]: Type D. Onnes, [pp. 169–170](https://upload.wikimedia.org/wikipedia/commons/e/ec/Proceedings_of_the_section_of_sciences_%28IA_proceedingsofsec111koni%29.pdf#page=193), [pp. 175–178](https://upload.wikimedia.org/wikipedia/commons/e/ec/Proceedings_of_the_section_of_sciences_%28IA_proceedingsofsec111koni%29.pdf#page=199) and [Plate I](https://upload.wikimedia.org/wikipedia/commons/e/ec/Proceedings_of_the_section_of_sciences_%28IA_proceedingsofsec111koni%29.pdf#page=209). Page 175 names Dewar’s contributions. Page 178 names the chemists who collaborated with Flim and acknowledges their share in preparing the helium. Equation (26.424) is a modern derivation of the gas-phase temperature derivative. A positive derivative at one point is only a local result.

[^268-6]: Type D. Onnes, [pp. 179–181](https://upload.wikimedia.org/wikipedia/commons/e/ec/Proceedings_of_the_section_of_sciences_%28IA_proceedingsofsec111koni%29.pdf#page=203), §4, for times, illumination, the appearance and Kuenen. Type H for the date assigned to the joint photograph by the [Leiden laboratory archive](https://www.lorentz.leidenuniv.nl/history/KOL_archive/photographs/pages/page_98.html). The [Commons description](https://commons.wikimedia.org/wiki/File:Heike_Kamerlingh_Onnes_and_Johannes_Diderik_van_der_Waals.jpg) dates it 1908, and a [Linda Hall Library caption](https://www.lindahall.org/about/news/scientist-of-the-day/heike-kamerlingh-onnes/) dates it 1909. The independently dated identification of liquid helium comes from the written report.

[^268-7]: Type D. Onnes, [pp. 181–184](https://upload.wikimedia.org/wikipedia/commons/e/ec/Proceedings_of_the_section_of_sciences_%28IA_proceedingsofsec111koni%29.pdf#page=205), §§4–6. P. 181 reports the volume remaining and the recovered gas, pp. 182–183 discuss checks on composition and thermometry, and p. 184 distinguishes the instrument reading from the inferred absolute temperature. The equation with $Z$ shows the dependence on the thermometer gas's equation of state in a uniform fixed-volume bulb. It does not reproduce his proposed 1908 correction.

[^268-8]: Type R. Van der Waals, “The equation of state for gases and liquids,” [Nobel lecture, 12 December 1910, pp. 254–257](https://www.nobelprize.org/uploads/2018/06/waals-lecture.pdf#page=1), English edition. The quote on fixed coefficients is on [p. 256](https://www.nobelprize.org/uploads/2018/06/waals-lecture.pdf#page=3). Type D. The declining estimates of $b$ appear in the [1873 thesis, p. 77](https://www.lorentz.leidenuniv.nl/IL-publications/dissertations/sources/vanderWaals_1873.pdf#page=89).
