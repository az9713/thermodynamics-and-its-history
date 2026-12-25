## Chapter 36. Light quanta and the failure of equipartition

In Bern on 17 March 1905, Albert Einstein signed a paper whose title signalled a tentative proposal, “Über einen die Erzeugung und Verwandlung des Lichtes betreffenden heuristischen Gesichtspunkt”, in this book's translation “On a heuristic point of view concerning the production and transformation of light”. Its first sentence names a difference between two parts of physics: “Zwischen den theoretischen Vorstellungen, welche sich die Physiker über die Gase und andere ponderable Körper gebildet haben, und der Maxwellschen Theorie der elektromagnetischen Prozesse im sogenannten leeren Raume besteht ein tiefgreifender formaler Unterschied.” In this book's translation: “Between the theoretical ideas that physicists have formed about gases and other ponderable bodies, and Maxwell's theory of electromagnetic processes in so-called empty space, there is a far-reaching formal difference.”[^360-1] A gas has a finite number of atoms. The field in an empty box needs a value at each point.

Seven weeks later, on 6 May 1905, Lord Rayleigh signed a letter to *Nature* on the same box. If each vibration of the ether receives the share of energy that a law of mechanics gives to it, the total energy of the radiation “would be infinite”. Near its end the letter says: “we must admit the failure of the law of equipartition in these extreme cases”.[^360-2] Neither text names the author of the other.

> **Question.** Giving every radiation mode the same positive mean energy makes the total infinite. Which assumption fails, and what does the measured spectrum tell us about light?

Chapter 35 left one question open: is a space full of radiation a system to which the laws of statistical mechanics apply? This chapter follows the answers. Rayleigh holds that the law of equal shares fails here. James Hopwood Jeans holds that the law is true and that the radiation never reaches its share. Max Planck sets a finite element of action against both. Einstein takes the measured law as given and asks what its entropy means.

The answers have different reach. Within the range of Wien's formula, Einstein finds that the entropy of radiation depends on the volume as if the energy consisted of independent parts of the size $h\nu$. The words “as if” belong to the result. In 1906 energies in whole multiples of $h\nu$, with equal weights, are shown to be sufficient for Planck's law. In 1908 Hendrik Antoon Lorentz accepts Planck's theory. In 1909 Planck's law gives a fluctuation with two terms, one like that of particles and one like that of waves. At Salzburg, in September of that year, Planck and Einstein agree that quanta are needed. They do not agree on the place where they are needed.

The chapter begins with the first two numbered sections of Einstein's paper, follows the letters in *Nature* and Planck's answer to Jeans, and then returns to the same paper of March 1905. Its last section treats a mirror that moves in a box of radiation.

### Starting quantities

Chapter 33 gives the relation between a resonator and the field (33.421), Wien's law (33.241) and the entropy that belongs to it (33.430). Chapter 34 gives the count of lattice points (34.2), Planck's count (34.241), Planck's law (34.242) and the values of $h$ and $k$ (34.361). Chapter 35 gives the canonical law (35.61) and the spread of the energy (35.121).

A letter that a section uses in another sense is listed after the last section.

| Symbol | Quantity | Meaning, and the letters of the prints |
|---|---|---|
| $\nu$, $\lambda$ | Frequency; wavelength | $\nu$ counts whole periods in one second. Rayleigh's $f$ is $\nu$. In Jeans's postscript (p. 97) $k$ is $2\pi\nu$, and a “degree of freedom” is one square of the energy, with $\tfrac12kT$: a mode has two. |
| $u_\nu$ | Energy of radiation in the unit of volume, for the unit of frequency, both polarizations | Einstein: $\rho_\nu$, $\rho$; in 1909 also $\varrho$. |
| $c$ | Speed of light | Einstein 1905 and 1906: $L$. In § 9 of 1905 $L$ is also a quantity of absorbed light. Jeans: $V$. |
| $T$ | Absolute temperature | Rayleigh and Jeans also: $\theta$. |
| $R$, $N$, $k$ | Gas constant for one gram-molecule; molecules in one gram-molecule; $k=R/N$ | Einstein writes $R/N$ in 1905 and 1906. Jeans's $R$ is $k$. In Chapter 34 $N$ is a number of resonators; not here. In Chapter 35 $k=2\kappa$. |
| $h$ | Planck's constant of action | $h=R\beta/N$ with the $\beta$ of 1905. Not the $h$ of Chapter 35. |
| $\alpha,\ \beta$ | Constants in Einstein's form of Planck's law, $\alpha\nu^3/(e^{\beta\nu/T}-1)$ | $\alpha=8\pi h/c^3$, $\beta=h/k$. Not the $\alpha$, $\beta$ of Chapters 33 to 35. Lorentz's $\alpha$ is $3k/2$. |
| $E$, $U$ | Energy of the radiation in a stated band and volume; mean energy of one resonator or one mode | Einstein 1905: $E$ and $\bar E_\nu$; 1909: $\eta_0$ for $E$. |
| $S$, $\varphi$ | Entropy; entropy of radiation per volume and frequency | $\varphi$ as in the print of 1905. |
| $V$, $V_0$ | Part of a volume; whole volume | Einstein: $v$, $v_0$; in January 1909 $v$ is the part and $V$ the rest. |
| $W$ | Probability, or a number of equally weighted cases; the text says which | In 1909 Einstein defines it as a fraction of time. |
| $\mathcal N(\nu)$, $\ell$ | Number of modes of a cube with frequency up to $\nu$; its side | Rayleigh, Jeans: side $l$. |
| $Z$ | Number of modes in a band, $Z=8\pi\nu^2V\,d\nu/c^3$ | Modern letter. |
| $\bar n$ | Mean number of quanta in one mode, $1/(e^{h\nu/kT}-1)$ | Modern letter. |
| $\varepsilon$ | Element of energy, $h\nu$ | In the prints $\varepsilon$ is also the charge of the electron (1905, § 8; 1909, § 10) and the deviation of the energy (1909). |
| $\Delta E$ | Deviation of the energy from its mean | January 1909: $\varepsilon$. |
| $\Pi$, $P$, $P'$ | Stopping potential; work at the surface for one electron; the same for one gram-equivalent | As in the print of 1905. Lenard's letters are different. |
| $F$ | Charge of one gram-equivalent | Einstein 1905: $E$; 1906: $A$. |
| $\Gamma$, $A$, $w$ | Friction of the mirror; its area; its speed | Prints of 1909: $P$, $f$, $v$. |
| $\Delta$ | Momentum that the mirror receives in the time $\tau$ | In January 1909 the print calls it a change of speed; at Salzburg a momentum. |
| $\ln$ | Natural logarithm | Einstein: lg. |

Five words need care. A **mode** is one independent standing vibration of the field in a box. **Equipartition** is the law that each square in the energy has the same mean, $\tfrac12kT$; a mode has two squares. The **range of Wien's formula** is $h\nu\gg kT$, that is small $\bar n$. An **energy quantum** is a portion $h\nu$; whether it belongs to the light or only to its emission and absorption is the dispute of this chapter. **Sufficient** means that a premise leads to the result; it does not mean that no other premise does.

## 36.1 Bern, 17 March 1905. No definite share

### Situation

<figure id="fig36-1" class="fig gallery">
<a href="img/bern-general-view-photochrom.jpg"><img src="img/bern-general-view-photochrom.jpg" alt="Bern, photochrom of the 1890s." width="1500" height="1140"></a>
<figcaption><strong>Fig. 36.1.</strong> Bern, photochrom of the 1890s. <a href="https://www.loc.gov/pictures/item/2001701107/">Library of Congress</a></figcaption>
</figure>

On 17 March 1905 Albert Einstein put the place and the date, Bern, under a paper of seventeen printed pages. The *Annalen der Physik* received it on 18 March and issued it in a number dated 9 June.[^361-1] In a later recollection Einstein wrote that the post at the Swiss Patent Office in Bern had freed him from worry about a living in the years 1902 to 1909.[^361-2] The title speaks of a “heuristic point of view” on the production and transformation of light. After the introduction, the first numbered section, § 1, states a difficulty in the theory of black radiation: “Über eine die Theorie der „schwarzen Strahlung“ betreffende Schwierigkeit.” In this book's translation: on a difficulty concerning the theory of “black radiation”.[^361-3]

The argument of § 1 uses three things that were in print when Einstein wrote. Planck had related the mean energy of a small oscillator, a resonator, to the radiation around it; this is (33.421). Planck had also given a formula for the spectrum of black radiation, (34.242), which the paper calls the formula that satisfies all experience so far.[^361-13] And the kinetic theory of gases assigned to each molecule a mean energy of motion proportional to the absolute temperature. Chapter 35 ended by asking whether a space full of radiation is a system of the kind to which such statistical laws apply. Einstein's § 1 applies the law of gases to a resonator, applies Planck's relation to the same resonator, and reads off what the radiation must be.

> **Question.** If a resonator shares energy with gas molecules as they share it among themselves, and if the same resonator is in balance with the radiation, how much energy does the radiation hold?

### Work


<figure id="fig36-2" class="fig gallery">
<a href="img/annalen-1905-p132-einstein.jpg"><img src="img/annalen-1905-p132-einstein.jpg" alt="The first page of Einstein&#x27;s paper on the production and transformation of light (Annalen der Physik, 1905)." width="923" height="1500"></a>
<figcaption><strong>Fig. 36.2.</strong> The first page of Einstein's paper on the production and transformation of light (<em>Annalen der Physik</em>, 1905). <a href="https://archive.org/details/sim_annalen-der-physik_1905_17_1/page/n143">Internet Archive</a></figcaption>
</figure>
#### 1. The result, and its premises

Let $u_\nu\,d\nu$ be the energy of radiation in the unit of volume with frequencies between $\nu$ and $\nu+d\nu$. Let $T$ be the absolute temperature, $c$ the speed of light, and $k$ the gas constant $R$ divided by the number $N$ of molecules in one gram-molecule. Then

$$
\begin{gathered}
u_\nu=\frac{8\pi\nu^2}{c^3}\,kT,\\
\int_0^\infty u_\nu\,d\nu=\infty .
\end{gathered}\tag{36.1}
$$

*Premises.* (i) At every frequency there are resonators, electrons bound by forces proportional to their displacement. (ii) Each linear vibration of a resonator has the mean energy $kT$ that the classical law of equal shares gives to it in contact with a gas. It keeps this mean although the resonator also sends out and takes up radiation. (iii) The relation (33.421) between a resonator and the field holds, which rests on Maxwell's equations, on damping by radiation alone, and on a disordered field. (iv) The radiation is in equilibrium at every frequency. (v) The total is the sum over all frequencies, with no upper limit.

The first line is a spectrum that grows as the square of the frequency. The second line says that no finite energy fills a cavity at a temperature above zero. If a cavity at a temperature above zero holds a finite energy, and the calculation is right, then one of the premises is false. The section states what each premise is, proves what can be proved, and does not decide which premise fails.

#### 2. The box

The paper starts inside classical physics and says so: “Wir stellen uns zunächst auf den Standpunkt der Maxwellschen Theorie und Elektronentheorie und betrachten folgenden Fall.” That is, we first take the standpoint of Maxwell's theory and of the theory of electrons and consider the following case.[^361-4]

The case is a space closed by perfectly reflecting walls. In it are gas molecules and free electrons, which move freely and act on one another with conservative forces when they come very close, so that they collide as molecules do in the kinetic theory.[^361-4] A number of further electrons are bound to points of the space that are far from one another, by forces directed to those points and proportional to the displacement. The bound electrons also collide with the free particles. “Wir nennen die an Raumpunkte geketteten Elektronen „Resonatoren“; sie senden elektromagnetische Wellen bestimmter Periode aus und absorbieren solche.” We call the electrons chained to points of space “resonators”; they send out and absorb electromagnetic waves of a definite period.[^361-5]

A footnote says what the collisions assume: that in temperature equilibrium the mean kinetic energies of gas molecules and electrons are equal to one another. With this assumption, the note adds, Drude derived the ratio of the thermal to the electrical conductivity of metals.[^361-6]

The radiation that stands in equilibrium in this box should, on the view of the time about the origin of light, be identical with black radiation, “wenigstens wenn Resonatoren aller in Betracht zu ziehenden Frequenzen als vorhanden angesehen werden”, at least if resonators of all frequencies that come into question are taken to be present.[^361-5] This condition is premise (i). It returns at the end of the argument.

Each resonator now has two partners. The gas hits it, and the radiation drives it. The paper treats the two one after the other.

#### 3. The first balance: collisions

The radiation is set aside for the moment: “Wir sehen vorläufig von der von den Resonatoren emittierten und absorbierten Strahlung ab”.[^361-5] For the collisions alone, the paper says, the kinetic theory requires that the mean kinetic energy of a resonator electron equal the mean kinetic energy of the translation of a gas molecule. The motion of the electron is split into three vibrations along perpendicular lines, and for each the mean energy is

$$\bar E=\frac{R}{N}\,T .\tag{36.2}$$

Here $R$ is the absolute gas constant, $N$ the number of “actual molecules” in one gram-equivalent, and $T$ the absolute temperature.[^361-7] The paper writes no $k$. In this book's letters $\bar E=kT$.

The one step between the gas and (36.2) is stated in a sentence: because the time means of the kinetic and the potential energy of the resonator are equal, $\bar E$ is two thirds of the kinetic energy of a free monatomic molecule.[^361-7] A free molecule has the mean kinetic energy $\tfrac32kT$. One third of it, $\tfrac12kT$, belongs to each direction. A vibration along one line has this kinetic energy and an equal potential energy, $kT$ in the sum.

*Proof of the equality* (this book's). For a free vibration $x=A\cos\omega t$ of a mass $m$ with the restoring force $-m\omega^2x$, the two energies are $\tfrac12mA^2\omega^2\sin^2\omega t$ and $\tfrac12mA^2\omega^2\cos^2\omega t$. Over one period $\sin^2$ and $\cos^2$ both have the mean $\tfrac12$. Hence

$$
\begin{gathered}
\overline{\tfrac12m\dot x^2}=\overline{\tfrac12m\omega^2x^2}\\
=\tfrac14mA^2\omega^2 .
\end{gathered}\tag{36.3}
$$

The free vibration is a premise here. Part 6 proves the same equality in a model of a vibration that is hit and weakly damped. ∎

In the language of Chapter 35 the result is two lines long. If the resonator is a system in the canonical state (35.61), with the modulus $\Theta=kT$ as §35.7 identifies it, its energy is $p^2/2m+\tfrac12m\omega^2q^2$, and each of the two squares has the Gaussian mean

$$
\begin{gathered}
\Big\langle\frac{p^2}{2m}\Big\rangle=\Big\langle\tfrac12m\omega^2q^2\Big\rangle\\
=\tfrac12kT .
\end{gathered}\tag{36.4}
$$

This is a modern proof, and its premise is the canonical state. It does not show that a resonator that radiates is in that state.

The paper then turns the balance into a condition. If some cause, here the radiation, gave a resonator a time mean of energy larger or smaller than $\bar E$, the collisions would carry energy to the gas or take energy from it, on the average not zero. “Es ist also in dem von uns betrachteten Falle dynamisches Gleichgewicht nur dann möglich, wenn jeder Resonator die mittlere Energie $\bar E$ besitzt.” So in the case considered, dynamical equilibrium is possible only if each resonator has the mean energy $\bar E$.[^361-8]

#### 4. The second balance: radiation

“A similar consideration” follows for the exchange between the resonators and the radiation in the space.[^361-9] For this exchange the paper does not calculate. It takes the condition from Planck, who had derived it, as the print says, “unter der Voraussetzung, daß die Strahlung als ein denkbar ungeordnetster Prozeß betrachtet werden kann”, on the assumption that the radiation can be regarded as a process of the greatest conceivable disorder.[^361-9] In the letters of the print,

$$\bar E_\nu=\frac{L^3}{8\pi\nu^2}\,\varrho_\nu .\tag{36.5}$$

$\bar E_\nu$ is the mean energy of a resonator of natural frequency $\nu$, for one component of its vibration; $L$ is the speed of light; $\varrho_\nu\,d\nu$ is the energy in the unit of volume of the radiation between $\nu$ and $\nu+d\nu$. With $L=c$ and $\varrho_\nu=u_\nu$, (36.5) is (33.421) solved for the energy of the resonator. The footnote cites Planck's paper of 1900.[^361-9] The relation and its proof are in §33.8; the two polarizations of the field are inside its factor $8\pi$.

A second footnote says what disorder means.[^361-10] Expand the $z$ component of the electric force at a point, over a time from 0 to $\mathsf T$ that is very long against the periods in question, in a Fourier series $Z=\sum_\nu A_\nu\sin(2\pi\nu t/\mathsf T+\alpha_\nu)$. (The print writes $T$ for this long time; it is not the temperature.) Make the expansion again and again from starting times chosen at random. The amplitudes $A_\nu$ and the phases $\alpha_\nu$ then take various values with a probability density $f$. The radiation is as disordered as can be conceived if the density splits into one factor for each quantity:

$$
\begin{aligned}
&f(A_1,A_2,\dots,\alpha_1,\alpha_2,\dots)\\
&\quad=F_1(A_1)F_2(A_2)\cdots\\
&\qquad\times f_1(\alpha_1)f_2(\alpha_2)\cdots .
\end{aligned}\tag{36.6}
$$

In words, each amplitude and each phase is independent of all the others. The sentence that explains this has a misprint: it says that the value of one of the quantities $A$ or $\alpha$ is independent of the values of the other quantities “$A$ bez. $x$”, where $\alpha$ is meant.[^361-10] The statement (36.6) is an assumption about the field. It is not derived in the paper. The model of §33.8, part 3, uses a narrower form of it, fixed amplitudes and phases chosen independently and uniformly, and proves (36.5) from that.

#### 5. The two balances together

If the radiation energy of frequency $\nu$, the print says, is to be neither diminished nor increased steadily on the whole, then both conditions must hold for the same resonator:[^361-11]

$$
\begin{gathered}
\frac{R}{N}T=\bar E=\bar E_\nu=\frac{L^3}{8\pi\nu^2}\varrho_\nu,\\
\varrho_\nu=\frac{R}{N}\frac{8\pi\nu^2}{L^3}T .
\end{gathered}
$$

This is the first line of (36.1). Then the print draws the consequence:[^361-11]

> “Diese als Bedingung des dynamischen Gleichgewichtes gefundene Beziehung entbehrt nicht nur der Übereinstimmung mit der Erfahrung, sondern sie besagt auch, daß in unserem Bilde von einer bestimmten Energieverteilung zwischen Äther und Materie nicht die Rede sein kann.”

In this book's translation: this relation, found as the condition of dynamical equilibrium, not only fails to agree with experience, it also says that in our picture there can be no question of a definite distribution of energy between ether and matter. The wider the range of frequencies of the resonators is chosen, the paper continues, the greater the radiation energy of the space, and in the limit the integral over $\nu^2$ is infinite.[^361-11]

*Proof of the second line of (36.1).* Fix a temperature $T>0$ and let the resonators reach up to the frequency $\nu_m$. By the first line,

$$\int_0^{\nu_m}u_\nu\,d\nu=\frac{8\pi kT}{3c^3}\,\nu_m^3 .\tag{36.7}$$

Given any number $M$, the right side exceeds $M$ as soon as $\nu_m^3>3c^3M/8\pi kT$. So the integral has no finite limit as $\nu_m\to\infty$. ∎

The order of the limits matters. The temperature and the equilibrium come first, at a fixed $\nu_m$; then $\nu_m$ grows.

The sentence on ether and matter says more than that a number is infinite, and this book's step makes it explicit. Give the closed box a fixed total energy $W$ and the volume $V$. Let the mean energy of all matter in it, molecules, electrons and resonators, be $gkT$, where the number $g$ may grow with $\nu_m$ as resonators are added. For $n'$ monatomic molecules and nothing else, $g=\tfrac32n'$. Suppose that $g/\nu_m^3\to0$; this is sufficient for what follows, and it holds, for example, if the number of resonators grows more slowly than $\nu_m^3$. In equilibrium, under the premises of (36.1),

$$
\begin{gathered}
W=gkT+\frac{8\pi V\nu_m^3}{3c^3}\,kT,\\
\frac{\text{energy of matter}}{W}\\
=\frac{g}{g+8\pi V\nu_m^3/3c^3}.
\end{gathered}\tag{36.8}
$$

As $\nu_m$ grows with $W$ fixed, the temperature $T=W/k(g+8\pi V\nu_m^3/3c^3)$ goes to zero, and the share of matter goes to zero. That is a sense in which no definite division of the energy exists: each finite range of frequencies gives a division, and these divisions tend to the one in which the radiation has the whole.

A measure of the size, in this book's numbers. Take a gas at 0 °C and 1 atmosphere, with $2.75\cdot10^{19}$ molecules in 1 cm³ (the printed $N$ of § 2 divided by 22400 cm³). By (36.7) the radiation up to the frequency $\nu_m$ holds as much as the motion of translation of these molecules when $8\pi\nu_m^3/3c^3=\tfrac32n$, that is at $\nu_m=5.1\cdot10^{16}$ per second, a wavelength of $5.9\cdot10^{-7}$ cm, or 6 nm.

At 300 degrees absolute the comparison with the measured law is as follows, with the constants (34.361) and $c=3\cdot10^{10}$ cm/s. By (36.7) the radiation at wavelengths longer than 0.5 µ, a green light, would hold 2.71 erg in each cm³. Planck's formula (34.242), integrated over all frequencies, gives $5.72\cdot10^{-5}$ erg in each cm³. The ratio is about 47 000. At 0.5 µ the quantity $h\nu/kT$ is 97. The two spectra agree to 1 percent where $h\nu/kT$ is below 0.020, at this temperature at wavelengths longer than 0.24 cm.


<figure id="fig36-3" class="fig drawn">
<a href="fig/two-laws.svg"><img src="fig/two-laws.svg" alt="Density of radiation per frequency against frequency at 300 degrees, both on logarithmic scales. The line of equal shares rises without end; the curve of Planck&#x27;s law follows it at low frequencies, has a top near 2 times 10 to the 13 per second and falls steeply." width="600" height="575"></a>
<figcaption><strong>Fig. 36.3.</strong> Modern reconstruction. The density per frequency at 300 degrees absolute: the classical law (36.1) and Planck's law. </figcaption>
</figure>
#### 6. The gap, and this book's step

The print gets two conditions from one resonator by looking at each exchange with the other switched off. In the stationary state of the whole box this is not automatic. A resonator could take energy from the gas and hand it on to the radiation at a constant rate; then its mean energy would be constant, and neither exchange would vanish. What forbids this is a statement about the radiation: if the radiation of frequency $\nu$ exchanges energy with nothing but the resonators of that frequency, a steady flow into it cannot go on in a stationary state. The print's condition that the radiation energy be neither diminished nor increased is this statement. The following model turns it into a proof, within the premises of the model.

*Premises of the model* (this book's, modern). (a) The resonator is a linear oscillator of mass $m$ and frequency $\nu=\omega/2\pi$. (b) The gas acts on it by a friction $-m\gamma_g\dot x$ and a random force $F_g$; the radiation acts by a damping and a random force $F_r$. The damping by radiation is taken as a friction $-m\gamma_r\dot x$, as in (33.422) for weak damping. (c) $\gamma_g>0$ and $\gamma_r>0$. (d) The two forces are stationary, have mean zero and are independent of each other. The damping is weak, $\gamma_g+\gamma_r\ll\omega$. A weakly damped resonator answers strongly to a narrow band of frequencies around $\omega$. The model takes the values that the spectrum of each force and its friction have in that band, and uses them as constants at all frequencies. Each force is therefore replaced by one with the correlation $\langle F(t)F(t-s)\rangle=C(s)$, even in $s$ and confined to times short against $1/\omega$ and $1/(\gamma_g+\gamma_r)$, with $\int_{-\infty}^\infty C\,ds=2D_g$ for the gas and $2D_r$ for the radiation. Here $D_g$ and $D_r$ give the strength of the true forces near $\omega$. The true radiation field is not such a force at all frequencies, since its spectrum vanishes at frequency zero. The results below are proved for the model, in the limit of zero correlation time. That they hold for the true forces to leading order in $(\gamma_g+\gamma_r)/\omega$ is assumed here, not proved. (e) The motion is stationary, with finite mean squares. The equation of motion is

$$
\begin{gathered}
m\ddot x+m(\gamma_g+\gamma_r)\dot x+m\omega^2x\\
=F_g+F_r .
\end{gathered}\tag{36.9}
$$

*Proof.* Put $F=F_g+F_r$, $D=D_g+D_r$, $\Gamma=\gamma_g+\gamma_r$ and $v=\dot x$. The solution is a response to past forces, $v(t)=\int_0^\infty G(s)F(t-s)\,ds/m$, where $G(s)$ is the velocity after a unit push, so $G(0)=1$; the displacement after a unit push starts from zero. The correlation of force and velocity is therefore $\langle Fv\rangle=\int_0^\infty G(s)C(s)\,ds/m$. Since $C$ is even and narrow, half of its integral lies at $s>0$, and $\langle Fv\rangle\to D/m$. The same argument with the displacement gives $\langle Fx\rangle\to0$.

Stationarity now gives two identities. First, $\langle xv\rangle$ is half the time derivative of $\langle x^2\rangle$, hence zero, and its own derivative vanishes: $0=\langle v^2\rangle+\langle x(F/m-\Gamma v-\omega^2x)\rangle=\langle v^2\rangle-\omega^2\langle x^2\rangle$. So kinetic and potential energy have equal means, and the mean energy is $U=m\langle v^2\rangle$. Second, the mean energy is constant: $0=\langle Fv\rangle-m\Gamma\langle v^2\rangle=D/m-\Gamma U$. Hence $U=D/m\Gamma$.

Now apply this to each partner alone, which fixes $D_g$ and $D_r$. With the gas alone the resonator has the energy of (36.2), so $D_g=m\gamma_gkT$. With the field alone it has the value $U_f=c^3u_\nu/8\pi\nu^2$ of Planck's relation (36.5), so $D_r=m\gamma_rU_f$. With both,

$$U=\frac{\gamma_g\,kT+\gamma_r\,U_f}{\gamma_g+\gamma_r}.\tag{36.10}$$

The mean energy of the resonator is a weighted mean of the two values. The power that flows from the gas into the resonator is $\langle F_gv\rangle-m\gamma_g\langle v^2\rangle=\gamma_g(kT-U)$, and in the steady state the resonator passes it on to the radiation:

$$
\begin{gathered}
P_{\text{gas}\to\text{field}}\\
=\frac{\gamma_g\gamma_r}{\gamma_g+\gamma_r}\,\big(kT-U_f\big).
\end{gathered}\tag{36.11}
$$

By the premise that the radiation at $\nu$ has no other partner, a stationary radiation requires $P=0$; with more than one resonator of this frequency each term has the sign of $kT-U_f$, so each must vanish. Since both couplings are positive, $U_f=kT$, and then by (36.10) $U=kT$. In the model, both conditions of the print follow from one. ∎

In the model the weights in (36.10) drop out of the final state. However weak the coupling of a resonator to the gas, the steady state has $U_f=kT$. The size of $\gamma_g$ and $\gamma_r$ decides how long the box takes to reach that state, which the steady equations do not contain. §36.3 takes up a view in which the time is the whole point.

The gap is narrower now but not closed. Premise (d) puts simpler forces in place of the true ones. Premise (ii) of (36.1) is still the law of equal shares, taken from the theory of gases. And the premise that the radiation at $\nu$ exchanges energy with resonators alone is a choice of model: free electrons that collide also send out radiation. A treatment that includes them has to count the vibrations of the field itself, without resonators. §36.2 does that count.

#### 7. The same law read backward

<figure id="fig36-4" class="fig gallery">
<a href="img/annalen-1905-p136-einstein.jpg"><img src="img/annalen-1905-p136-einstein.jpg" alt="The total has no limit; below it the constants alpha and beta as printed (p. 136)." width="923" height="1500"></a>
<figcaption><strong>Fig. 36.4.</strong> The total has no limit; below it the constants $\alpha$ and $\beta$ as printed (p. 136). <a href="https://archive.org/details/sim_annalen-der-physik_1905_17_1/page/n147">Internet Archive</a></figcaption>
</figure>

Einstein's § 2 draws a second consequence from the first line of (36.1). Its opening sentence is: “Wir wollen im folgenden zeigen, daß die von Hrn. Planck gegebene Bestimmung der Elementarquanta von der von ihm aufgestellten Theorie der „schwarzen Strahlung“ bis zu einem gewissen Grade unabhängig ist.” That is, the determination of the elementary quanta given by Planck is, to a certain degree, independent of the theory of black radiation that Planck set up.[^361-12] The elementary quanta are those of matter and electricity: the mass of a single atom and the elementary electric charge.

The argument takes Planck's formula as the one that fits all experience so far, in the letters of the print[^361-13]

$$
\begin{gathered}
\varrho_\nu=\frac{\alpha\nu^3}{e^{\beta\nu/T}-1},\\
\alpha=6{,}10\cdot10^{-56},\\
\beta=4{,}866\cdot10^{-11}.
\end{gathered}
$$

(The $\alpha$ and $\beta$ are constants of this formula, not those of Chapters 33 to 35; in this book's terms $\alpha=8\pi h/c^3$ and $\beta=h/k$, identifications that the paper does not make.) For large $T/\nu$, that is for long waves and high densities of radiation, the exponential is nearly $1+\beta\nu/T$, and the formula goes over into

$$\varrho_\nu=\frac{\alpha}{\beta}\,\nu^2T .\tag{36.12}$$

This has the form of (36.1). Equating the coefficients gives, with the print's result,[^361-14]

$$
\begin{gathered}
N=\frac{\beta}{\alpha}\,\frac{8\pi R}{L^3}\\
=6{,}17\cdot10^{23},
\end{gathered}\tag{36.13}
$$

so that an atom of hydrogen weighs $1/N$ gram, $1{,}62\cdot10^{-24}$ g. “Dies ist genau der von Hrn. Planck gefundene Wert”, this is exactly the value found by Planck, and it agrees satisfactorily with values found in other ways.[^361-14] In this book's letters the coefficient is $\alpha/\beta=8\pi k/c^3$: $h$ cancels, and the long waves alone fix $k=R/N$.

The number can be checked, and the check finds a misprint. The paper prints no values of $R$ and $L$. With $R=8{.}31\cdot10^7$ erg per degree and $L=3\cdot10^{10}$ cm/s, this book's values, the printed $\alpha$ with the exponent $-56$ gives $N=6.17\cdot10^{22}$, ten times too small. The exponent $-57$ gives $6.17\cdot10^{23}$. The formula $\alpha=8\pi h/c^3$ with (34.361) also gives $6.10\cdot10^{-57}$. So the printed exponent is wrong and the printed $N$ is right. The page does not show whether the slip is the author's or the typesetter's.

As a measurement the step has four items. The measurement equation is (36.13). The data are $\alpha$ and $\beta$, from Planck's fit of measurements of black radiation (§34.7), with $R$ from gases. The inference is that the long-wave law of the measured formula is the classical one, and that its coefficient is $8\pi R/NL^3$. The paper gives no uncertainty for $\alpha$, $\beta$ or $N$. What the step does not use is Planck's count of energy elements, (34.241). It does use Planck's formula and constants, and this is the limit that the words “to a certain degree” state.

The paper's conclusion from the two sections is this: the greater the energy density and the wavelength of a radiation, the more useful the theoretical foundations that were used prove to be; “für kleine Wellenlängen und kleine Strahlungsdichten aber versagen dieselben vollständig”, for short waves and low densities they fail completely.[^361-15]

### Consequence

What § 1 establishes is conditional. If resonators of every frequency take the classical mean energy $kT$ and are in balance with a disordered field by (33.421), then the field has the spectrum $u_\nu=8\pi\nu^2kT/c^3$ and no finite total energy. The paper counts no vibrations of the field in the box, and it names neither Rayleigh nor Jeans, whose letters on the same subject appeared in 1905 after Einstein's paper had been received.[^361-16] It does not say which premise of its own argument is false. It does say where its foundations are useful, at long waves, and where they fail, at short ones.

Historians have judged the paper as a whole. John D. Norton, writing in 2006, holds that it is the earliest paper of the new century that argues without ambiguity that classical physics cannot treat the phenomena of heat radiation adequately, and places its center in a later section, § 6.[^361-18] Historians differ on how strong the argument of that center is; §36.4 comes to it.

The next move of the paper is to stop using a picture of how radiation is produced: “Im folgenden soll die „schwarze Strahlung“ im Anschluß an die Erfahrung ohne Zugrundelegung eines Bildes über die Erzeugung und Ausbreitung der Strahlung betrachtet werden.” In what follows black radiation is to be considered in connection with experience, without any picture of its production and propagation as a basis.[^361-15] That move starts from Wien's formula and leads to the volume dependence of the entropy; §36.4 follows it.

The difficulty of § 1 has a second form, without any resonator. On 6 May 1905, before the number with Einstein's paper was issued, Lord Rayleigh signed a letter to *Nature* which says that if the law of equal shares holds for the vibrations of the ether, the total energy of the radiation “would be infinite”.[^361-17] Does a count of the vibrations of the field in a box lead to the same law, and with what number in front?

## 36.2 London and Terling Place, 13 April to 13 July 1905. The factor 8

### Situation

<figure id="fig36-5" class="fig gallery">
<a href="img/london-parliament-photochrom.jpg"><img src="img/london-parliament-photochrom.jpg" alt="London, where Nature was published: the Houses of Parliament. Photochrom of the 1890s." width="1500" height="1104"></a>
<figcaption><strong>Fig. 36.5.</strong> London, where <em>Nature</em> was published: the Houses of Parliament. Photochrom of the 1890s. <a href="https://www.loc.gov/pictures/item/2002696921/">Library of Congress</a></figcaption>
</figure>

On 13 April 1905 *Nature* printed a short letter from Lord Rayleigh under the title “The Dynamical Theory of Gases.” It began with a book: “In Mr. Jean's valuable work upon this subject he attacks the celebrated difficulty of reconciling the ‘law of equipartition of energy’ with what is known respecting the specific heats of gases.” (The print spells the name *Jean's*.) According to the letter, Jeans showed that for a gas whose molecules radiate into empty space, the energy of vibration can stay small against the energy of translation and rotation. Rayleigh had “speculated in this direction” too, but saw the difficulty return for a gas inside a perfectly reflecting enclosure, because then nothing carries energy away:[^362-1]

> “There is then nothing of the nature of dissipation; and, indeed, the only effect of the appeal to the æther is to bring in an infinitude of new modes of vibration, each of which, according to the law, should have its full share of the total energy.”

The *æther* is the medium that was then supposed to carry light. The same letter added that the energy of its vibrations, “corresponding to a given volume and temperature, is not infinite or even proportional to the temperature. For some reason the higher modes fail to assert themselves.” A footnote referred to the note of June 1900, in which Rayleigh had counted the slow modes and obtained a law $T\lambda^{-4}$ without its constant (§34.1).[^362-1]

James Hopwood Jeans, born in 1877, had worked on *The Dynamical Theory of Gases* in the rest that tuberculosis forced on its author in 1902 and 1903, according to a biography.[^362-2] Jeans answered in the number of 27 April; §36.3 follows that answer.[^362-3] This section follows the question of the letter of 13 April: how much energy the ether must hold if the law is applied to it.

> **Question.** How many vibrations can the ether in a box carry, and how much energy does the law of equal shares give to them?


<figure id="fig36-6" class="fig gallery">
<a href="img/nature-1905-p559-rayleigh.jpg"><img src="img/nature-1905-p559-rayleigh.jpg" alt="Rayleigh reopens the question of equipartition (Nature, 13 April 1905)." width="1329" height="1337"></a>
<figcaption><strong>Fig. 36.6.</strong> Rayleigh reopens the question of equipartition (<em>Nature</em>, 13 April 1905). <a href="https://archive.org/details/sim_nature-uk_1905-04-13_71_1850/page/n6">Internet Archive</a></figcaption>
</figure>
### Work

#### 1. The result, and its premises

Take a cube of side $\ell$ and volume $V=\ell^3$ with perfectly conducting walls. A *mode* is one independent standing vibration of the electromagnetic field in it. Let $\mathcal N(\nu)$ be the number of modes with frequency at most $\nu$. Then

$$
\begin{gathered}
\mathcal N(\nu)=\frac{8\pi V\nu^3}{3c^3}+O(\nu^2),\\
d\mathcal N=\frac{8\pi V\nu^2}{c^3}\,d\nu .
\end{gathered}\tag{36.61}
$$

*Premises.* The walls are perfect conductors. Inside is empty space, where Maxwell's equations hold. The field is smooth up to the walls. Two directions of polarization are counted as two modes; part 5 proves how many modes each triple of whole numbers carries. The symbol $O(\nu^2)$ stands for an error that is at most a constant times $\nu^2$ for large $\nu$. The second form is for a band of width $d\nu$ that is narrow against $\nu$ and still holds many modes; the sufficient condition is $c/\ell\ll d\nu\ll\nu$, which needs a wavelength short against the side.

Each mode is one oscillator, with a kinetic square and a potential square. If each mode has the mean energy of the law of equal shares, $kT$, the energy per unit volume and unit frequency is $u_\nu=8\pi\nu^2kT/c^3$. This is (36.1) again, now with no resonator in the derivation. Its integral over all frequencies has no finite value.

#### 2. The string, as Rayleigh counted it

<figure id="fig36-7" class="fig gallery">
<a href="img/nature-1905-p54-rayleigh.jpg"><img src="img/nature-1905-p54-rayleigh.jpg" alt="Rayleigh counts the modes (Nature, 18 May 1905, p. 54)." width="482" height="1500"></a>
<figcaption><strong>Fig. 36.7.</strong> Rayleigh counts the modes (<em>Nature</em>, 18 May 1905, p. 54). <a href="https://archive.org/details/sim_nature-uk_1905-05-18_72_1855/page/n5">Internet Archive</a></figcaption>
</figure>

The letter that carries the count was signed on 6 May 1905 and appeared on 18 May. It opens: “I am glad to have elicited the very clear statement of his view which Mr. Jeans gives in NATURE of April 27.” Two things, it says, follow at once if the law holds: “The energy in any particular mode must be proportional to $\theta$, the absolute temperature. And the number of modes corresponding to any finite space occupied by the radiation, is infinite.” That alone, the print says, shows that the law “cannot apply in its integrity”. Rayleigh then followed the consequences further, with an extension of the note of 1900 “designed to determine the coefficient as well as the law of radiation”.[^362-4]

The warm-up is a stretched string. Rayleigh writes $\theta$ for $T$, $f$ for the frequency, $a$ for the speed of the waves, and $\xi$ for “the number of subdivisions”, that is, the number of half waves along the string. Then $f=a\xi/2l$, where $l$ is the length. One step of $\xi$ moves $f$ by $a/2l$, so the number of modes in the interval $df$ is $2l\,df/a$. With $e$ for the kinetic energy of one mode, the kinetic energy in the interval is[^362-5]

$$
\begin{gathered}
\frac{2le}{a}\,df=\frac{2le}{\lambda^2}\,d\lambda ,\\
\text{or per unit length }\ \frac{2e}{\lambda^2}\,d\lambda .
\end{gathered}\tag{36.62}
$$

The second form uses $\lambda=a/f$. Here the two intervals are positive widths. As frequency rises, wavelength falls, so the signed derivative is negative and the count uses its magnitude. The potential energy of a mode is on average equal to the kinetic energy, and a string has two planes of vibration. Each of these doubles the result, and the print ends with $8e\lambda^{-2}d\lambda$. The count is correct. On the string $\xi$ runs over the positive whole numbers, one for each shape $\sin(\xi\pi x/l)$.

#### 3. The cube, and the factor 8

For the cube the print writes $f=(a/2l)\sqrt{\xi^2+\eta^2+\zeta^2}$, “where $\xi,\eta,\zeta$ may assume any integral values”. The triples are points of a cubic lattice with one point per unit of volume. With $R^2=\xi^2+\eta^2+\zeta^2$, the number of points between $R$ and $R+dR$ is “equal to the included volume”, $4\pi R^2dR$. Here $R$ is a distance in the lattice and a pure number. Since $R=2lf/a$, the number of points in $df$ is $4\pi(2l/a)^3f^2df$, and in terms of the wavelength[^362-6]

$$
\begin{gathered}
\text{points}=4\pi\cdot 8l^3\lambda^{-4}d\lambda ,\\
\text{kinetic energy per volume}\\
=32\pi e\lambda^{-4}d\lambda ,\\
\text{total energy per volume}\\
=128\,\pi\, e\,\lambda^{-4}d\lambda .
\end{gathered}\tag{36.63}
$$

The last line is Rayleigh's (9), p. 55. The factor 4 from the second line to the third is the one of the string: potential energy, and two planes of vibration. Apart from the constant, the print says, this is the formula of 1900, which Rubens and Kurlbaum soon confirmed; and it compares it with Planck's law, which for long waves gives $8\pi k\theta\lambda^{-4}d\lambda$, the print's (11).

Which constant is $e$? The kinetic energy of one mode under the law of equal shares is $\tfrac12k\theta$. The letter fixes it from the gas, as one third of the mean kinetic energy of a gas molecule. With the virial equation for one cubic centimeter at 0 °C and one atmosphere, $e=1.013\cdot10^6\,\theta/(2\cdot273\,N)$, where $N$ is the number of molecules in that cubic centimeter. (This $N$ is Rayleigh's, not the number per gram-molecule.) Since the print also quotes Planck's $k=1.013\cdot10^6/(273N)$, this $e$ is $\tfrac12k\theta$. Then (36.63) is $64\pi k\theta\lambda^{-4}d\lambda$, against $8\pi k\theta\lambda^{-4}d\lambda$:

$$
\begin{gathered}
128\,\pi e\,\lambda^{-4}\\
=8\cdot\bigl(8\pi k\theta\,\lambda^{-4}\bigr),\\
e=\tfrac12 k\theta .
\end{gathered}\tag{36.64}
$$

The letter states the factor without finding its source:[^362-7]

> “This result is eight times as large as that found by Planck. If we retain the estimate of radiation used in his calculations, we should deduce a value of $N$ eight times as great as his, and probably greater than can be accepted.”

What size is that? Planck's value for the number of molecules in 1 cm³ at 0 °C and one atmosphere is $2.76\cdot10^{19}$ (34.429). Eight times that is $2.2\cdot10^{20}$, a figure of this book.

Rayleigh also said why the two results could not be compared on the spot: “not having succeeded in following Planck's reasoning I am unable to undertake it.” If Planck's formula could be established, it would have the greater value, since it applies at all wavelengths. But the simple count appeared to Rayleigh “a necessary consequence of the law of equipartition as laid down by Boltzmann and Maxwell”, and the difficulty was to understand how another process, also resting on Boltzmann's ideas, could give a different result.[^362-7]


<figure id="fig36-8" class="fig drawn">
<a href="fig/eight-octants.svg"><img src="fig/eight-octants.svg" alt="A sphere in the space of three whole numbers with one eighth of its surface shaded. One point lies in the shaded part; seven squares are its mirror images in the other seven parts." width="600" height="612"></a>
<figcaption><strong>Fig. 36.8.</strong> Modern reconstruction. Changing the signs of the three numbers gives eight points and one standing-wave pattern of the cube, which has two directions of polarization; only one octant of the lattice counts. </figcaption>
</figure>
#### 4. “The total energy would be infinite”

<figure id="fig36-9" class="fig gallery">
<a href="img/nature-1905-p55-rayleigh.jpg"><img src="img/nature-1905-p55-rayleigh.jpg" alt="“Eight times as large as that found by Planck” (Nature, 18 May 1905, p. 55). A letter of another author below it is blanked." width="977" height="1500"></a>
<figcaption><strong>Fig. 36.9.</strong> “Eight times as large as that found by Planck” (<em>Nature</em>, 18 May 1905, p. 55). A letter of another author below it is blanked. <a href="https://archive.org/details/sim_nature-uk_1905-05-18_72_1855/page/n6">Internet Archive</a></figcaption>
</figure>

Then comes the consequence that does not depend on the constant:[^362-8]

> “According to (15), if it were applicable to all wave-lengths, the total energy of radiation at a given temperature would be infinite, and this is an inevitable consequence of applying the law of equipartition to a uniform structureless medium.”

(The print's (15) is (36.63) with $e$ written out.) The words “uniform structureless” name the premise that fails in a gas of balls. There, the letter says, energy would be converted into ever finer vibrations, but an atomic structure sets a smallest part; a structureless medium has none. Rayleigh then asked whether the law could be saved by supposing that equal shares take a long time to be established, and rejected that escape, for the ether, with an aperture and a thermopile (§36.3). For the specific heats of gases the same letter accepts the appeal to a long time. Jeans's answer speaks of millions of years (§36.3). Even if minutes were substituted for years, Rayleigh wrote, “we must admit, I think, that the law of equipartition is reconciled with all that is absolutely proved by our experiments upon specific heat”.[^362-4] The conclusion is in the letter signed 6 May:[^362-8]

> “It seems to me that we must admit the failure of the law of equipartition in these extreme cases. If this is so, it is obviously of great importance to ascertain the reason.”

The sentence says *failure*, and it is limited to *these extreme cases*. The letter does not say that it has found the step which fails. It recalls a doubt of 1900, about “the way in which great potential energy is dealt with in the general theory leading to the law of equipartition”.[^362-8]

#### 5. The modes of a conducting cube

Neither letter says what the walls do to the field. The count of the two polarizations depends on it. The argument of this part and the next is modern, and it is this book's.

In Gaussian units, Maxwell's equations in empty space are $\nabla\times\mathbf E=-\frac1c\,\partial\mathbf B/\partial t$, $\nabla\times\mathbf B=\frac1c\,\partial\mathbf E/\partial t$, $\nabla\cdot\mathbf E=0$ and $\nabla\cdot\mathbf B=0$. A perfectly conducting wall allows no electric field along itself: the tangential part of $\mathbf E$ is zero there. Take the cube $0\le x,y,z\le\ell$, three whole numbers $n_1,n_2,n_3\ge0$, and $k_i=\pi n_i/\ell$, with $\kappa^2=k_1^2+k_2^2+k_3^2$. Let $\mathbf a=(a_1,a_2,a_3)$ be constants and

$$
\begin{gathered}
\mathbf u=\bigl(\\
a_1\cos k_1x\,\sin k_2y\,\sin k_3z,\\
a_2\sin k_1x\,\cos k_2y\,\sin k_3z,\\
a_3\sin k_1x\,\sin k_2y\,\cos k_3z\bigr).
\end{gathered}\tag{36.65}
$$

The tangential components of $\mathbf u$ vanish on all six faces. Differentiation gives $\nabla\cdot\mathbf u=-(\mathbf k\cdot\mathbf a)\sin k_1x\,\sin k_2y\,\sin k_3z$ and $\nabla^2\mathbf u=-\kappa^2\mathbf u$. So let $\mathbf k\cdot\mathbf a=0$, and put $\mathbf E=-\dot p\,\mathbf u/c$ and $\mathbf B=p\,\nabla\times\mathbf u$ with a function $p(t)$. The first equation and the two divergence equations hold at once. The second equation asks that $p\,\nabla\times(\nabla\times\mathbf u)=-\ddot p\,\mathbf u/c^2$, and $\nabla\times(\nabla\times\mathbf u)=\kappa^2\mathbf u$ when $\nabla\cdot\mathbf u=0$. So $\ddot p=-c^2\kappa^2p$: a harmonic oscillation with angular frequency $\omega=c\kappa$, that is, with

$$
\nu=\frac{c}{2\ell}\sqrt{n_1^2+n_2^2+n_3^2}.\tag{36.66}
$$

This is Rayleigh's formula for the cube.

**Are these all the fields?** A smooth component $E_x$ with the wall conditions can be expanded in the products $\cos\sin\sin$ of (36.65), by the theorem on multiple Fourier series, used here as known (§34.1 used the cosine series in the same way); and so for $E_y$ and $E_z$. Project each component of the wave equation $\ddot{\mathbf E}=c^2\nabla^2\mathbf E$ on its products, and the equation $\nabla\cdot\mathbf E=0$ on the products $\sin k_1x\,\sin k_2y\,\sin k_3z$. The boundary terms vanish. For $E_x$ in the wave equation: on the faces $y=0,\ell$ and $z=0,\ell$ both $E_x$ and the product are zero. On the faces $x=0,\ell$ the derivative of the product along $x$ is zero. There $E_y$ and $E_z$ are zero at all points of the face, so their derivatives along the face vanish, and $\nabla\cdot\mathbf E=0$ gives $\partial E_x/\partial x=0$. The same holds for the other two components. In the divergence equation the product of sines is zero on all six faces, and integration by parts moves the derivatives onto it. If all three $n_i$ are positive, what remains is $-\tfrac18V\,\mathbf k\cdot\mathbf a$, where $\mathbf a$ now stands for the three coefficients of the field. If one $n_i$ is zero, the product of sines is zero everywhere and gives no condition. So each coefficient obeys the oscillator equation above, and the three coefficients of one $\mathbf n$ obey $\mathbf k\cdot\mathbf a=0$ (with one $n_i$ zero only one coefficient is left, and its field has zero divergence with no condition, as shown next). A field that does not change with time is not among these vibrations: wherever $\mathbf u$ does not vanish, $\kappa>0$.

**How many vibrations has one triple?** If all three $n_i$ are positive, $\mathbf k\cdot\mathbf a=0$ leaves a plane of vectors $\mathbf a$, two independent ones: the two polarizations. If exactly one is zero, say $n_1=0$, then $\mathbf u=(a_1\sin k_2y\,\sin k_3z,0,0)$ and the divergence vanishes by itself, because $\sin k_1x=0$: one vibration. If two or three are zero, each component of $\mathbf u$ contains a sine of zero: none. And what of negative numbers? Replacing $n_i$ by $-n_i$ changes the sign of some of the sines, which the constants $a$ absorb. The field is the same field. A triple and its mirror images give the same standing waves.

This is the point at which Rayleigh's factor enters. The count of the letter is over all eight sign choices of $(\xi,\eta,\zeta)$, and it gives each standing wave about eight times.

**Each mode is an oscillator.** Take two vibrations $\mathbf u$, $\mathbf u'$ with different triples, or with one triple and $\mathbf a\cdot\mathbf a'=0$. The integrals of products of sines and cosines show that $\int\mathbf u\cdot\mathbf u'\,dV=0$. For one vibration with positive $n_i$, each squared sine or cosine has the mean $\frac12$ over the cube, so $\int\mathbf u^2dV=a^2V/8$ and $\int(\nabla\times\mathbf u)^2dV=|\mathbf k\times\mathbf a|^2V/8$. Since $|\mathbf k\times\mathbf a|^2=\kappa^2a^2-(\mathbf k\cdot\mathbf a)^2=\kappa^2a^2$, the second integral is $\kappa^2$ times the first; a short check shows the same with one $n_i=0$, and for two vibrations of one triple the cross terms vanish with $\mathbf a\cdot\mathbf a'$. Choose the constants so that $\int\mathbf u_m^2dV=4\pi c^2$ for each vibration $m$. Then the field energy is

$$
\begin{gathered}
\frac1{8\pi}\int(E^2+B^2)\,dV\\
=\sum_m\tfrac12\bigl(\dot p_m^2+\omega_m^2p_m^2\bigr).
\end{gathered}\tag{36.67}
$$

The radiation in the cube is a set of independent oscillators, one for each mode, and each has two squares. Rayleigh wrote the same as “the whole energy is the double of the kinetic energy”.

#### 6. Counting the triples

Put $R=2\ell\nu/c$. A mode has frequency at most $\nu$ exactly when $|\mathbf n|\le R$. Let $P(R)$ be the number of triples of positive whole numbers with $|\mathbf n|\le R$, and $Q(R)$ the number of pairs of positive whole numbers with $m_1^2+m_2^2\le R^2$. There are three ways to choose the number that is zero, so

$$
\mathcal N=2P(R)+3Q(R).\tag{36.68}
$$

By (34.2), $\frac\pi6(R-\sqrt3)^3\le P(R)\le\frac\pi6R^3$ for $R\ge\sqrt3$. The unit squares $(m_1-1,m_1]\times(m_2-1,m_2]$ of the counted pairs do not overlap and lie in a quarter of the disc of radius $R$, so $Q(R)\le\pi R^2/4$. The upper bound of $\mathcal N$ is $\frac\pi3R^3+\frac{3\pi}{4}R^2$. For the lower one, drop $Q$ and use $(R-\sqrt3)^3=R^3-3\sqrt3R^2+9R-3\sqrt3\ge R^3-3\sqrt3R^2$. Together, for $R\ge\sqrt3$,

$$
\begin{gathered}
-\sqrt3\,\pi R^2\le\mathcal N-\frac{\pi}{3}R^3\\
\le\frac{3\pi}{4}R^2 .
\end{gathered}\tag{36.69}
$$

Since $\pi R^3/3=8\pi V\nu^3/(3c^3)$, this is the first line of (36.61). For the second, subtract the counts at $\nu$ and $\nu+d\nu$. The main terms differ by $8\pi V\nu^2d\nu/c^3$, up to a relative error of the order of $d\nu/\nu$; the two errors of (36.69) are of the order of $(\ell\nu/c)^2$, and against the main difference they are of the order of $c/(\ell\,d\nu)$. Both are small if $c/\ell\ll d\nu\ll\nu$. ∎

For small radius the count can be made by hand. For $R=3$, seven triples have all numbers positive and four pairs have each number positive, which gives $2\cdot7+3\cdot4=26$ modes against $\pi R^3/3=28.3$. For $R=10$ there are 1027 modes against 1047.2; for $R=50$, 130 751 against 130 899.7; at $R=200$ the ratio is 0.99989. For a cube of 1 cm side, $R=10$ means waves down to $\lambda=2\,\ell/10=0.2$ cm.

A remark without proof of the rest: the leading parts of order $R^2$ cancel between the two kinds of triples. $P$ falls short of $\pi R^3/6$ by about $3\pi R^2/8$, $Q$ is about $\pi R^2/4$, and $2(\pi R^3/6-3\pi R^2/8)+3\pi R^2/4=\pi R^3/3$.

Later knowledge, stated without proof: for a cavity of any shape with sufficiently regular conducting walls the leading term is the same. Weyl published two papers on the question in 1912.[^362-9]

#### 7. Equal shares

Now add one premise: the radiation is a system to which the canonical law (35.61) applies, with the modulus $\Theta=kT$. This is the question left open at the end of Chapter 35. Take any finite set of modes. By (36.67) its energy is a sum of squares, two for each mode, and the canonical density is a product of Gaussian factors. Each square then has the mean $\tfrac12kT$, as in (28.423) for a fixed total energy, and each mode has the mean energy $kT$. The number of modes in the band, from (36.61), gives $u_\nu\,d\nu=kT\,d\mathcal N/V$:

$$
\begin{gathered}
u_\nu=\frac{8\pi\nu^2}{c^3}\,kT,\\
u_\lambda=\frac{8\pi kT}{\lambda^4}.
\end{gathered}\tag{36.70}
$$

The first line is (36.1); the second follows with $u_\lambda\,d\lambda=u_\nu\,|d\nu|$ and $\nu=c/\lambda$. Premises for the density: the side is long against the wavelength. No resonator and no property of the walls, beyond conduction, has entered.

The infinite total does not need the second line. Every mode has a mean energy of $kT>0$, and there are infinitely many modes. The energy of the modes with frequency up to $\nu$ is $\mathcal N(\nu)\,kT$, which grows as $\nu^3$ without bound. Treating all modes at once, and not a finite set, is a further step; Lorentz stated in 1908 what the limit gives, without proving the passage to it; §36.7 computes it in (36.363).

#### 8. 7 June and 7 July: the factor found


<figure id="fig36-10" class="fig gallery">
<a href="img/cambridge-trinity-photochrom.jpg"><img src="img/cambridge-trinity-photochrom.jpg" alt="Great Court of Trinity College, Cambridge; Jeans is named as a Fellow of the college in 1905. Photochrom of about 1890 to 1900." width="1500" height="1097"></a>
<figcaption><strong>Fig. 36.10.</strong> Great Court of Trinity College, Cambridge; Jeans is named as a Fellow of the college in 1905. Photochrom of about 1890 to 1900. <a href="https://www.loc.gov/pictures/item/2002696464/">Library of Congress</a></figcaption>
</figure>
Rayleigh had not seen why the factor 8 was there. Jeans answered on 20 May, in a letter printed on 1 June, with the same power $\theta\lambda^{-4}d\lambda$ for the slow vibrations, but with no coefficient and no count.[^362-10] The count came in the *Philosophical Magazine* for July. Its author, named there as a Fellow of Trinity College, says in a footnote that the paper was written in March and was sent to the journal immediately after the appearance of Rayleigh's first letter; the postscript is dated 7 June. The main text already counts the vibrations of a cube with positive whole numbers. A biography has Jeans as professor at Princeton from 1905.[^362-11][^362-2]

The postscript counts *degrees of freedom*: each square of the energy is one, with the mean $\tfrac12RT$, where Jeans's $R$ is Boltzmann's constant $k$ (not the lattice radius $R$ of part 6), and a mode has two. For angular frequencies below $k=2\pi\nu$, the number of squares in a cube of edge $l$ is printed as $\frac23l^3k^3/\pi^2V^2$, with $V$ the speed of light. The power of $V$ must be 3, as the formula for the energy on the next page shows. With $V^3$ the number is $2\mathcal N$ by (36.61). Then the energy per cubic centimeter in the wavelengths from $\lambda$ to $\lambda+d\lambda$ is “8πRTλ⁻⁴dλ”, the second line of (36.70). The postscript then says:[^362-11]

> “This is one-eighth of the amount found by Lord Rayleigh (‘Nature,’ May 16th), but agrees exactly with that given by Planck (Drude's Annalen, iv. p. 553) for large values of λ. It seems to me that Lord Rayleigh has introduced an unnecessary factor 8 by counting negative as well as positive values of his integers ξ, η, ζ.”

(The paper gives the date of Rayleigh's letter as May 16th, here and on p. 91; the number of *Nature* is of 18 May.) The diagnosis agrees with part 5: not the polarizations, which were counted rightly, but the signs of the integers.


<figure id="fig36-11" class="fig gallery">
<a href="img/nature-1905-p243-rayleigh.jpg"><img src="img/nature-1905-p243-rayleigh.jpg" alt="“I hasten to admit the justice of this correction” (Nature, 13 July 1905, pp. 243 to 244)." width="1600" height="547"></a>
<figcaption><strong>Fig. 36.11.</strong> “I hasten to admit the justice of this correction” (<em>Nature</em>, 13 July 1905, pp. 243 to 244). <a href="https://archive.org/details/sim_nature-uk_1905-07-13_72_1863/page/n2">Internet Archive</a></figcaption>
</figure>
On 7 July Rayleigh wrote from Terling Place, Witham, and the letter appeared on 13 July. It recalls the earlier calculation and names Jeans's:[^362-12]

> “I hasten to admit the justice of this correction. But while the precise agreement of results in the case of very long waves is satisfactory so far as it goes, it does not satisfy the wish expressed in my former letter for a comparison of processes. In the application to waves that are not long, there must be some limitation on the principle of equi-partition. Is there any affinity in this respect between the ideas of Prof. Planck and those of Mr. Jeans?”

### Consequence

By July the two men agreed on the number. The energy of the slow modes of a box is $8\pi kT\lambda^{-4}d\lambda$, which is Planck's law at long wavelength. They had reached it in public, each in print and each naming the other, and the disagreement about the factor 8 was closed in two months from Rayleigh's first count. In the pages read here no statement of the cause of the factor is earlier than 7 June.

They did not agree on what the number means. Rayleigh held that the law of equal shares fails for the short waves and that the reason was still to be found. The letter of 7 July says “some limitation”, not that the law is false. The letter does not adopt Planck's theory; it asks whether Planck's ideas and those of Jeans have something in common.

Two routes of 1905 now led to the same law. Einstein's paper, signed on 17 March and issued on 9 June, takes resonators and the relation (33.421) (§36.1). These letters count the vibrations of the space. The paper and the letters do not cite each other in the pages read, and this book draws no order of priority from their dates. Another route is that of Lorentz. In 1908 Lorentz recalled a calculation made some years before: for long waves, the emission and absorption of a thin metal plate by its free electrons give the same formula.[^362-13] In the same lecture Lorentz derived it by the method of Gibbs, which ends in (36.362).

Jeans, however, held that the law is true. Then the reason why no infinite total is seen must lie in the time that the box needs to reach it. How long is that time?

## 36.3 London, 27 April 1905, to Munich, Easter 1906. Slow exchange and h = 0

### Situation

<figure id="fig36-12" class="fig gallery">
<a href="img/nature-1905-p607-jeans.jpg"><img src="img/nature-1905-p607-jeans.jpg" alt="Jeans answers: millions of years would hardly suffice (Nature, 27 April 1905)." width="1600" height="1320"></a>
<figcaption><strong>Fig. 36.12.</strong> Jeans answers: millions of years would hardly suffice (<em>Nature</em>, 27 April 1905). <a href="https://archive.org/details/sim_nature-uk_1905-04-27_71_1852/page/n6">Internet Archive</a></figcaption>
</figure>

On 27 April 1905 *Nature*, printed in London, carried J. H. Jeans's answer to Rayleigh's first letter. It did not deny that the law of equal shares, applied to a gas in a perfectly reflecting box, gives the whole energy to the ether in the end. It denied that the end is ever seen:[^363-1]

> “the transition from the ratio (2) to the ratio (1) is very slow—if my calculations are accurate, millions of years would hardly suffice for any perceptible change—so that, although (1) may be the true final ratio, it is quite impossible to obtain experimental evidence of it.”

Here (1) is the ratio $5:\infty$ of the energy of five ordinary degrees of freedom of the molecules to all the rest, and (2) is the observed $5:0$. The argument keeps the law of equal shares and gives up something else: that the matter and the radiation in the box have reached equilibrium. The conclusion that the ether takes the whole energy in the end was not new in 1905. Jeans's own paper of 1901, quoted in the July paper, had drawn from Boltzmann's theorem, applied to gas and ether together, the conclusion that no steady state is possible “until all the energy of the gas has been dissipated by radiation into the æther”, and had left open whether that application is legitimate.[^363-4] Rayleigh, in the number of 13 April, wrote of the view that the ether only brings in new modes, each with a claim to its share: “I believe that this view of the matter was somewhere expressed, or hinted, by Maxwell.”[^363-15] In the next twelve months the question drew a chain of letters from Rayleigh and Jeans, a paper by Jeans in the *Philosophical Magazine*, two papers at the Royal Society, and a reply in a book by Max Planck.

> **Question.** Can the law of equal shares be true and the infinite total still never be seen?


<figure id="fig36-13" class="fig gallery">
<a href="img/jeans-laszlo-1924.jpg"><img src="img/jeans-laszlo-1924.jpg" alt="James Jeans, painted by Philip de László in 1924, after the chapter years." width="710" height="1000"></a>
<figcaption><strong>Fig. 36.13.</strong> James Jeans, painted by Philip de László in 1924, after the chapter years. <a href="https://commons.wikimedia.org/wiki/File:Philip_Alexius_de_L%C3%A1szl%C3%B3_(1869%E2%80%931937)_-_James_Jeans_(1877%E2%80%931946)_-_RS.9543_-_Royal_Society.jpg">Wikimedia Commons</a></figcaption>
</figure>
### Work

#### 1. What a smooth push gives a fast vibration

The model and the proofs of this part are this book's, in modern form; Jeans stated the result (part 2). The argument for slowness rests on a fact about oscillators. A vibration that is pushed by a force which changes slowly compared with its period takes almost nothing from it. The fact can be stated exactly for one oscillator of mass $m$ and angular frequency $\omega$, at rest before the force $F(t)$ acts. After the force has ended, or died away, its energy is

$$
\begin{gathered}
\mathcal E=\frac1{2m}\\
\times\left|\int_{-\infty}^{\infty}F(t)\,e^{-i\omega t}\,dt\right|^2 .
\end{gathered}\tag{36.121}
$$

*Premises.* The oscillator is linear and obeys $m(\ddot x+\omega^2x)=F(t)$. It is at rest before the force acts. The force is a given function: the motion of the oscillator does not change it. The integral of $|F|$ over all times is finite.

*Proof.* Put $z=\dot x+i\omega x$. Then $\dot z-i\omega z=\ddot x+\omega^2x=F/m$. So $(ze^{-i\omega t})'=Fe^{-i\omega t}/m$, and integrating from the time of rest gives $ze^{-i\omega t}=\frac1m\int F e^{-i\omega s}ds$. The energy is $\frac12m(\dot x^2+\omega^2x^2)=\frac12m|z|^2$. ∎

The energy at the end is thus the square of one Fourier component of the force. A force that is smooth has small components at high frequency. Take a single encounter that lasts about a time $\tau$, $F(t)=F_0/(1+t^2/\tau^2)$. Then the component is $\pi F_0\tau\,e^{-\omega\tau}$, and

$$
\mathcal E=\frac{(\pi F_0\tau)^2}{2m}\,e^{-2\omega\tau}.\tag{36.122}
$$

*Proof of the integral.* The integrand $\tau^2e^{-i\omega t}/\bigl((t-i\tau)(t+i\tau)\bigr)$ is analytic in the lower half plane except at $t=-i\tau$, and there $e^{-i\omega t}$ becomes small far down. Closing the path below the real axis, clockwise, gives $-2\pi i$ times the residue $\tau^2e^{-\omega\tau}/(-2i\tau)$, that is $\pi\tau e^{-\omega\tau}$. ∎

The exponential does not belong to this one shape. It is enough that $F$ is analytic in a strip $|\operatorname{Im}t|<\sigma$ around the real axis, that the integral of $|F|$ along each line $\operatorname{Im}t=-\sigma'$ with $\sigma'<\sigma$ is a finite number $M(\sigma')$, which may grow without bound as $\sigma'$ approaches $\sigma$, and that $F$ tends to zero at both ends of the strip, uniformly. Then the path can be moved down to that line, and

$$
\begin{gathered}
\left|\int F(t)\,e^{-i\omega t}dt\right|\\
\le M(\sigma')\,e^{-\omega\sigma'} .
\end{gathered}\tag{36.123}
$$

The premise is analyticity, and without it the result fails. Let the force be switched on at once and then die away, $F=F_0e^{-t/\tau}$ for $t>0$ and zero before. The component is $F_0\tau/(1+i\omega\tau)$, so

$$
\mathcal E=\frac{F_0^2\tau^2}{2m\,(1+\omega^2\tau^2)},\tag{36.124}
$$

which falls only as $1/\omega^2$. At $\omega\tau=10$ the smooth pulse (36.122) has the factor $\pi^2e^{-20}=2.03\cdot10^{-8}$ and the force with a jump has $1/101=9.9\cdot10^{-3}$, about half a million times more. So the exponential smallness in the slowness argument needs a force between matter and ether that is analytic in a strip. The absence of jumps and corners is not enough: the force $F_0(1-t^2/\tau^2)^2$ for $|t|<\tau$, zero outside, has neither, and the peaks of its energy fall only as $1/\omega^6$. This is a premise about the collision.


<figure id="fig36-14" class="fig drawn">
<a href="fig/smooth-and-jump.svg"><img src="fig/smooth-and-jump.svg" alt="Final energy of an oscillator against omega tau on a logarithmic scale. The line for the smooth force falls straight and steeply; the curve for the force with a jump falls slowly. At 10 they stand at 2.0 times 10 to the minus 8 and 9.9 times 10 to the minus 3." width="600" height="575"></a>
<figcaption><strong>Fig. 36.14.</strong> Modern reconstruction. The energy given to an oscillator at rest by a smooth push and by a push that starts with a jump, both of duration about $\tau$. </figcaption>
</figure>
#### 2. Jeans's argument

<figure id="fig36-15" class="fig gallery">
<a href="img/philmag-1905-p91-jeans.jpg"><img src="img/philmag-1905-p91-jeans.jpg" alt="Jeans on the partition of energy between matter and aether (1905)." width="870" height="1500"></a>
<figcaption><strong>Fig. 36.15.</strong> Jeans on the partition of energy between matter and aether (1905). <a href="https://archive.org/details/londonedinburghd610190lon/page/n102">Internet Archive</a></figcaption>
</figure>

Jeans used the general form of this statement. The paper read to the Royal Society on 8 June 1905 states it as a principle: a vibration is hardly changed by an external agency unless the agency changes much in a time comparable with the period.[^363-2]

> “If the time of change in the external agency is $n$ times the period of the vibration, where $n$ is large, then the ultimate change in the energy of the vibration vanishes to the same order as $e^{-n}$, a quantity which soon becomes negligible as $n$ increases.”

For the proof the paper refers to chapter 9 of Jeans's book of 1904; the part of that chapter from § 236 on treats the slow exchange between the motion of gas molecules and their internal vibrations, not the ether.[^363-14] The letter of 20 May had written the transfer to a vibration per collision as a multiple of the square of the integral $\int f(t)e^{ipt}dt$, where $p$ is the vibration's frequency and $f$ a force between matter and ether. The square is that of (36.121). The letter added: “I rely entirely on the largeness of $p$, because calculation shows this to be adequate.” In the model of part 1 the exponent for the energy is $-2\omega\tau=-4\pi n$ with $n=\tau/T_p$ periods; “the same order” is a statement about the exponential form, and the constant in the exponent depends on the shape of the force.[^363-3]

How large is the effect for visible light? Jeans's value for the mean duration of a collision in air at 15 °C is of the order of $10^{-13}$ s.[^363-4] For light of $\lambda=0.5\ \mu$ and $\tau=10^{-13}$ s, $\omega\tau=377$, and the factor in (36.122) is $e^{-754}=3.5\cdot10^{-328}$. The pulse and its strength are this book's choice; the number shows the size of an exponent, not a measured rate. The letters themselves give no rate in years for visible light, only the words quoted above.

The paper in the *Philosophical Magazine* draws the consequence in three stages. In a box with perfectly reflecting walls, first, the gas reaches Maxwell's law in “a small fraction of a second”. Second, it exchanges energy with the slow vibrations of the ether, in a time that “must be measured in minutes, days, or centuries, according to the linear scale of the system”. Third comes a transfer to the fast vibrations, in a time that “must be measured in millions or billions of years unless the gas is very hot”. In the end the energy “accumulates in the æther”.[^363-4]


<figure id="fig36-16" class="fig gallery">
<a href="img/philmag-1905-p97-jeans.jpg"><img src="img/philmag-1905-p97-jeans.jpg" alt="The course of events in stages (Philosophical Magazine, 1905, p. 97)." width="870" height="1500"></a>
<figcaption><strong>Fig. 36.16.</strong> The course of events in stages (<em>Philosophical Magazine</em>, 1905, p. 97). <a href="https://archive.org/details/londonedinburghd610190lon/page/n108">Internet Archive</a></figcaption>
</figure>
In the second stage the ether holds little. The paper takes the vibrations with a period of at least $10^{-14}$ s, in a cube of side $l$ of air at 15 °C with $4\cdot10^{19}l^3$ molecules. Its count of positive triples, with four coordinates for each, is the $2\mathcal N$ of (36.61): $16\pi\cdot10^{12}l^3/81$ squares. Against the $3N=12\cdot10^{19}l^3$ translational squares of the molecules the ratio is $4\pi/(243\cdot10^7)=5.17\cdot10^{-9}$, printed “5×10⁻⁹ roughly”. The energy of the ether is then, in Jeans's words, “almost inappreciable”.[^363-4] The postscript of 7 June takes $R=9.3\cdot10^{-17}$ in C.G.S. units for the constant. That value is reproduced by the number of molecules $4\cdot10^{19}$ used here, $1.013\cdot10^6/(273\cdot4\cdot10^{19})=9.28\cdot10^{-17}$ (this book's recomputation), and it is 0.67 of the constant $k$ now accepted.

#### 3. Rayleigh's two objections

Rayleigh had weighed this escape in the letter signed 6 May, before the paper of Jeans appeared. If the energy of radiation increases slowly without limit, then:[^363-5]

> “If a small aperture is suddenly made, the escaping radiation depends at first upon how long the enclosure has been complete. In this case we lose the advantage formerly available of dividing the modes into two sharply separated groups.”

For the radiation that leaves a small hole, the letter says, the vibrations of intermediate length cannot be neglected, and the kind of radiation that escapes must depend on the size of the hole. The second objection was the thermopile. Red light that falls on its blackened face is absorbed, and the instrument rapidly shows a rise of temperature; vibrational energy is readily turned into the motion of molecules. “Why, then, does the thermopile not itself shine in the dark?”


<figure id="fig36-17" class="fig gallery">
<a href="img/nature-1905-p101-jeans.jpg"><img src="img/nature-1905-p101-jeans.jpg" alt="Jeans on the slow transfer of energy (Nature, 1 June 1905)." width="938" height="1500"></a>
<figcaption><strong>Fig. 36.17.</strong> Jeans on the slow transfer of energy (<em>Nature</em>, 1 June 1905). <a href="https://archive.org/details/sim_nature-uk_1905-06-01_72_1857/page/n4">Internet Archive</a></figcaption>
</figure>
Jeans answered on 20 May. To the second objection: the transfer per collision is the square of an integral that is small either because the force is small or because the frequency is large, and only the second is relied on. An iron mass at 600 °C has atomic motions rapid enough to excite red vibrations, but a thermopile face of lampblack at 600 °C may not, “on account of the lower elasticity of the material”, and then does not emit red radiation. To the first objection Jeans gave no answer in the letter, for lack of space, and referred to a paper on Bartoli's proof of Stefan's law.[^363-3] §36.7 meets the question of soot again, with (36.365).

The Royal Society paper has an answer of a kind to the leaking box. A real wall lets energy out. Let $E$ be the energy of the ether vibrations of frequency $p$ per unit volume inside, $E_0$ the value outside, $k$ the rate of the leak, $A$ a constant and $\theta$ a short time during which the matter changes little. The paper assumes[^363-6]

$$
\begin{gathered}
\frac{dE}{dt}=Ae^{-p\theta}\\
-k(E-E_0),\\
E=\Bigl(E_0+\frac{A}{k}e^{-p\theta}\Bigr)\\
\times\bigl(1-e^{-kt}\bigr).
\end{gathered}\tag{36.125}
$$

The solution starts from zero, and for large $t$ it tends to $E_0+Ak^{-1}e^{-p\theta}$. At high frequency the second term is negligible, and the box ends with the surroundings' value. (The paper's $k$, $\theta$ and $p$ are its own letters; this $k$ is not Boltzmann's constant.)

The same paper states the price plainly. The “radiation corresponding to a given temperature” is then “not an exact conception”, since it depends on the shape and size of the enclosure and on the time since the system was closed. After an infinite time the radiation corresponding to any temperature is infinite, which is reconciled with the finite energy in the box only “by the temperature vanishing”.[^363-7] A second paper, received on 11 October and read on 16 November, says of the law $8\pi RT\lambda^{-4}d\lambda$ that it “cannot be the true law of partition of the radiant energy which actually occurs in nature”, and draws the inference that in natural radiation a state of equilibrium does not obtain.[^363-8] By then the author was also professor of applied mathematics at Princeton.

#### 4. “The true value of h is h = 0”

<figure id="fig36-18" class="fig gallery">
<a href="img/nature-1905-p293-jeans.jpg"><img src="img/nature-1905-p293-jeans.jpg" alt="“A Comparison between Two Theories of Radiation” (Nature, 27 July 1905)." width="552" height="1500"></a>
<figcaption><strong>Fig. 36.18.</strong> “A Comparison between Two Theories of Radiation” (<em>Nature</em>, 27 July 1905). <a href="https://archive.org/details/sim_nature-uk_1905-07-27_72_1865/page/n4">Internet Archive</a></figcaption>
</figure>

Rayleigh's letters of May and July had asked for a comparison of Planck's theory with the count of modes. Jeans gave one in the number of 27 July, “with the greatest hesitation” toward “so distinguished a physicist”.[^363-9] The letter first objects to Planck's probability $W$: “The function W, as at present defined, seems to me to have no meaning.” Then it takes Planck's entropy of resonators and writes the result as a relation between temperature and mean energy,

$$
\begin{gathered}
\frac1T=\frac k\varepsilon\,\ln\Bigl(1+\frac\varepsilon U\Bigr),\\
\frac1T=\frac kU\quad(\varepsilon\to0).
\end{gathered}\tag{36.126}
$$

The first line is the print's (1) with natural logarithm; solved for $U$ it is $U=\varepsilon/(e^{\varepsilon/kT}-1)$, Planck's mean energy (34.252). The second is the print's (2), the law of equal shares. The letter also joins the second line to Planck's relation (33.421) and obtains $8\pi kT\lambda^{-4}d\lambda$, the law counted from the modes, now by way of resonators.[^363-9] The letter calls $\varepsilon$ “a sort of indivisible atom of energy, introduced to simplify the calculations”, and holds that one may legitimately remove it by passing to the limit. Planck instead sets $\varepsilon=h\nu$ with a fixed $h$. In Jeans's reading statistical mechanics “gives us the further information that the true value of h is h=0”. The letter admits the consequence:[^363-9]

> “Of course, I am aware that Planck's law is in good agreement with experiment if h is given a value different from zero, while my own law, obtained by putting h=0, cannot possibly agree with experiment. This does not alter my belief that the value h=0 is the only value which it is possible to take, my view being that the supposition that the energy of the ether is in equilibrium with that of matter is utterly erroneous in the case of ether vibrations of short wave-length under experimental conditions.”

The passage does not say that Planck's formula fails to describe the measurements. It holds that what the experiments measure is not an equilibrium, and that the law of equilibrium is the other one.

**What the limit does, and in which order.** Put $x=h\nu/kT$. Planck's mean energy is $U=kT\,x/(e^x-1)$, and for $x>0$

$$
\begin{gathered}
1-\frac x2\le\frac{U}{kT}\\
=\frac{x}{e^x-1}\le1 .
\end{gathered}\tag{36.127}
$$

(The right side holds since $e^x-1\ge x$; the left side since for $x<2$, $e^x-1=x+x^2/2+x^3/6+\dots\le x/(1-x/2)$, and it is trivial for $x\ge2$.) So at fixed $\nu$ and $T$, as $h\to0$, $U\to kT$: each mode returns to the equal share. In the other order, at fixed $h>0$ and $T$, as $\nu\to\infty$, $U/kT\to0$. The two limits do not commute:

$$
\begin{gathered}
\lim_{\nu\to\infty}\lim_{h\to0}\frac{U}{kT}=1,\\
\lim_{h\to0}\lim_{\nu\to\infty}\frac{U}{kT}=0 .
\end{gathered}\tag{36.128}
$$

For every $h>0$, however small, there are modes with $h\nu\gg kT$ that keep almost none of the classical share. The total shows what depends on them. Integrating Planck's law (34.242) over all frequencies, with $\int_0^\infty x^3dx/(e^x-1)=\pi^4/15$, gives

$$
\int_0^\infty u_\nu\,d\nu=\frac{8\pi^5k^4T^4}{15\,c^3h^3}.\tag{36.129}
$$

(The integral is $6\sum_{n\ge1}n^{-4}=\pi^4/15$, used as known.) The total is finite for every $h>0$ and grows as $h^{-3}$: one tenth of $h$ gives a thousand times the energy. At $h=0$ no finite total is left. Jeans's $h=0$ is therefore not a small correction to Planck's law that would leave its totals nearly unchanged.

#### 5. What the two views need, and Planck's answer

Jeans holds two things at once: the law of equal shares, and that the box, under experimental conditions, is not in equilibrium. If there is no equilibrium, the spectrum depends on how long the box has been closed, as Rayleigh noted on 6 May, and on its shape and size, as Jeans wrote. Then the observed spectrum is no universal function of wavelength and temperature, and Kirchhoff's argument, which rests on equilibrium, does not apply to it (§33.1).


<figure id="fig36-19" class="fig gallery">
<a href="img/planck-1906-p179.jpg"><img src="img/planck-1906-p179.jpg" alt="“Noch eine offene Frage”: the meaning of h in electrodynamics (Planck, 1906, p. 179)." width="1500" height="1086"></a>
<figcaption><strong>Fig. 36.19.</strong> “Noch eine offene Frage”: the meaning of h in electrodynamics (Planck, 1906, p. 179). <a href="https://archive.org/details/uberdietheoewarm00planrich/page/n194">Internet Archive</a></figcaption>
</figure>
Planck made this the reply, in the lectures on heat radiation whose preface is dated “München, Ostern 1906”.[^363-10] The pages state the law of equal shares first, $u=8\pi\nu^2kT/c^3$, and say that it agrees with the resonator theory only for long waves or high temperatures. Applied without restriction it would make a stationary distribution impossible. Jeans's way out, as Planck describes it with a citation of the two Royal Society papers, is that no truly stable state exists and that all the energy passes, in the course of time, into ever higher frequencies, until the temperature of the matter is zero. Planck does not accept it:[^363-11]

> “Einer solchen Annahme kann ich mich aber nicht anschließen.”

In this book's translation: but I cannot agree to such an assumption. The grounds are two. All the thermodynamic consequences drawn so far in the theory of heat radiation, Kirchhoff's law among them, rest on the existence of an absolute state of equilibrium, “und ihnen allen würde der Boden entzogen, wenn man jene Annahme fallen ließe” (in this book's translation: and the ground would be cut from under all of them if that assumption were dropped). And, the pages add, no consequence of the proposition that such a final state exists has been found to contradict experience, while the simple fact that radiation can warm a body without compensation would be hard to reconcile with the second law from Jeans's standpoint.[^363-12]

Which premise then fails? For Planck, one premise of the theorem of equal shares: that the probability of a state is proportional to the size of the small region in which it lies, however small the region is taken. For the stationary radiation this is not so:[^363-12]

> “die Elementargebiete dürfen nicht beliebig klein genommen werden, sondern ihre Größe ist eine endliche, durch den Wert des elementaren Wirkungsquantums $h$ bestimmte.”

In this book's translation: the elementary regions must not be taken arbitrarily small; their size is finite and is fixed by the value of the elementary quantum of action $h$. The pages add that only if $h$ could be taken infinitely small would one arrive at the law of equal division, and that then Planck's formula passes into the Rayleigh law. That is the limit (36.127), taken in the order of the first line of (36.128). Planck names it in print “Rayleighschen Strahlungsgesetz”.

Planck's answer does not say why the elementary regions have a finite size. The pages end with a sentence on that gap:[^363-13]

> “Natürlich muß dem Wirkungselement $h$ auch eine direkte elektrodynamische Bedeutung zukommen; aber welcher Art diese ist, bleibt zunächst noch eine offene Frage.”

In this book's translation: of course the element of action $h$ must also have a direct meaning in electrodynamics; but what kind of meaning this is remains for the present an open question.

### Consequence

By Easter 1906 there were four answers in print to the infinite total. Rayleigh held that the law of equal shares fails in these extreme cases. Jeans held that it is true, that under experimental conditions the short waves of the ether are not in equilibrium with matter, and that $h=0$. Planck held that equilibrium exists and that $h$ is finite, with a meaning still to be found. The fourth had been signed on 17 March 1905, four weeks before Rayleigh's first letter appeared, by Einstein in Bern, whose paper takes the law of experiment as given and asks what its entropy says about light (§36.4).

> **Question.** If the element of action has a meaning in electrodynamics, what is it, and what does the measured law say about the radiation itself?

## 36.4 Bern, 17 March 1905. The volume in the entropy

### Situation

The paper that Albert Einstein signed in Bern on 17 March 1905 has nine numbered parts. Its §§ 1 and 2 are the subject of §36.1: equal shares of energy give radiation an infinite total, and the measured law agrees with the classical one where the density of radiation and the wavelength are large. The *Annalen der Physik* received the paper on 18 March and issued it on 9 June 1905, 84 days after the signature. Between those two days *Nature* issued letters of Rayleigh and of Jeans on the same difficulty, on 13 April, 27 April, 18 May and 1 June (§36.2 and §36.3).[^364-1]

The introduction of the paper starts from a difference. A body is described by the positions and speeds of a very large but finite number of atoms and electrons, and the electromagnetic state of a space by continuous functions. Einstein does not set the wave theory aside. For the purely optical phenomena, the paper says, it has proved excellent[^364-2]

> “und wird wohl nie durch eine andere Theorie ersetzt werden.”

In this book's translation: and will probably never be replaced by another theory. Optical observations, the text goes on, concern means over time and not values at an instant, and it is conceivable that the continuous theory leads into conflict with experience where light is produced or transformed. Then the introduction states an assumption:[^364-3]

> “Nach der hier ins Auge zu fassenden Annahme ist bei Ausbreitung eines von einem Punkte ausgehenden Lichtstrahles die Energie nicht kontinuierlich auf größer und größer werdende Räume verteilt, sondern es besteht dieselbe aus einer endlichen Zahl von in Raumpunkten lokalisierten Energiequanten, welche sich bewegen, ohne sich zu teilen und nur als Ganze absorbiert und erzeugt werden können.”

In this book's translation: by the assumption to be considered here, when a ray of light spreads from a point, its energy is not distributed continuously over larger and larger spaces; it consists of a finite number of energy quanta, localized at points of space, which move without dividing and can be absorbed and produced only as wholes.

This assumption says more than the argument of the present section reaches. It names points of space, motion without division, and absorption and production in wholes. The argument of §§ 3 to 6 reaches a statement about one thermodynamic quantity, the entropy, and how it depends on the volume.

At the end of § 2 the paper had concluded that the theoretical foundations used so far serve well for large densities and long waves and fail completely for short waves and small densities. It then announces a change of method: black radiation is to be treated[^364-4]

> “im Anschluß an die Erfahrung ohne Zugrundelegung eines Bildes über die Erzeugung und Ausbreitung der Strahlung”

that is, in connection with experience and without any picture of how radiation is produced or propagated.

> **Question.** If the measured law is taken as given, what does its entropy say about light?

### Work

#### 1. The result, and its premises

The result concerns radiation of one narrow band of frequencies, shut in by reflecting walls. Let the band lie between $\nu$ and $\nu+d\nu$, let the radiation in it have the energy $E$, and let $V_0$ be a volume and $V$ a part of it. Compare two states of equilibrium of the band: the energy $E$ spread through $V_0$, with entropy $S_0$, and the same energy $E$ spread through $V$, with entropy $S$. Then

$$
\begin{gathered}
S-S_0=\frac{E}{\beta\nu}\ln\frac{V}{V_0}\\
=k\,\frac{E}{h\nu}\ln\frac{V}{V_0}.
\end{gathered}\tag{36.181}
$$

Here $\beta$ is the constant in the exponent of Wien's formula, $k$ is the gas constant for one molecule, and $h$ is Planck's constant. The print writes $v$ and $v_0$ for the volumes, lg for the logarithm (the equations show that it is the natural one), $R/N$ for $k$, and gives only the first of the two forms. The second form is this book's identification: with $h=R\beta/N$ one has $\beta=h/k$. With $h=6.55\times10^{-27}$ erg s and $k=1.346\times10^{-16}$ erg per degree of (34.361), $h/k=4.866\times10^{-11}$ s degree, which is the $\beta$ that the paper quotes from Planck.[^364-5]

*Premises.* (i) The observable properties of the radiation are fixed by the density $u_\nu$ at each frequency. (ii) The entropy is a sum over frequencies and over the parts of the volume. (iii) The density and the temperature lie in the range of Wien's formula, in $V_0$ and in $V$. (iv) The energy $E$, the frequency and the width of the band are the same in the two states. (v) $V$ is large against the cube of the wavelength, so that an entropy per unit volume has a meaning. (vi) Black radiation has the largest entropy for its energy, its entropy changes by $dE/T$ on reversible heating, and $\varphi$ is zero where $u_\nu$ is zero.

Two of these premises limit the use of (36.181) more than their short form shows. By (iv) the passage from $V_0$ to $V$ is no compression by moving walls: a mirror that moves shifts the frequency of what it reflects, and the band would not stay at $\nu$. The two states are two equilibria that are compared, and nothing is said about a process that leads from one to the other. By (iii) the formula cannot be pushed to small $V$. At fixed energy the density in $V$ is $V_0/V$ times the density in $V_0$. In the terms of Planck's law, the mean number $\bar n$ of quanta in one vibration of the field grows in the same ratio. If $\bar n=0.001$ in $V_0$, then in a part of $V_0/10\,000$ it is 10, far outside Wien's range, where $\bar n$ is small against 1.

#### 2. The entropy of radiation as a sum over frequencies

The argument of § 3 of the paper is not presented as new:[^364-6]

> “Die folgende Betrachtung ist in einer berühmten Arbeit des Hrn. W. Wien enthalten und soll hier nur der Vollständigkeit halber Platz finden.”

In this book's translation: the following consideration is contained in a famous work of Mr. W. Wien and is given a place here only for completeness. The page names no title of that work.

Let $\varphi(u_\nu,\nu)\,d\nu$ be the entropy that the band from $\nu$ to $\nu+d\nu$ has in one unit of volume. Radiations of different frequency can be separated from one another without work and without heat, and so the entropy of radiation in the volume $V$ is

$$
S=V\int_0^\infty\varphi(u_\nu,\nu)\,d\nu.\tag{36.182}
$$

The print writes $\varrho$ for the density $u_\nu$. To the premise that the density fixes all observable properties the print adds a footnote that calls it arbitrary: one will naturally keep this simplest assumption until experiment forces one to leave it.[^364-7]

Black radiation is the state of largest entropy for a given energy. In the print's words, $\delta\int\varphi\,d\nu=0$ whenever $\delta\int u_\nu\,d\nu=0$, and so $\int(\partial\varphi/\partial u_\nu-\lambda)\,\delta u_\nu\,d\nu=0$ for each choice of the variation $\delta u_\nu$, where $\lambda$ does not depend on $\nu$. Hence $\partial\varphi/\partial u_\nu$ is the same at all frequencies. The letter $\lambda$ is here a multiplier and no wavelength.

*The same step in modern form.* Premises: $u_\nu>0$; $\varphi$ has a derivative in $u_\nu$ that is continuous in both variables; the integrals converge and may be differentiated under the integral sign. Take two frequencies $\nu_1$ and $\nu_2$, and let $\delta u_\nu$ be a small positive amount on a narrow interval around $\nu_1$, the same amount taken away on an interval of equal width around $\nu_2$, and zero elsewhere. The total energy does not change. The entropy changes, to first order, by the amount of energy moved times the difference between the mean values of $\partial\varphi/\partial u_\nu$ on the two intervals. At a maximum this cannot be positive, and the variation with the opposite sign shows that it cannot be negative. As the intervals shrink, $\partial\varphi/\partial u_\nu$ takes the same value at $\nu_1$ and at $\nu_2$. ∎

Now heat black radiation of unit volume by a small amount, reversibly. The entropy changes by $dS=\int(\partial\varphi/\partial u_\nu)\,du_\nu\,d\nu$. The common value of the derivative comes out of the integral, and what remains is the change $dE$ of the energy. Since $dE$ is the heat supplied, $dS=dE/T$. So

$$
\frac{\partial\varphi}{\partial u_\nu}=\frac1T.\tag{36.183}
$$

The paper calls this the law of black radiation. It works in both directions. A function $\varphi$ gives the radiation law, and a radiation law gives $\varphi$ by one integration, with the condition that $\varphi$ is zero where $u_\nu$ is zero.[^364-8]

#### 3. The entropy in the range of Wien's formula

The paper now takes its law from experiment. Planck's formula stands in § 2 as the one that fits the observations so far; § 4 takes its limit for large $\nu/T$, the formula that Wilhelm Wien had proposed for the whole spectrum, (33.241):[^364-9]

$$
u_\nu=\alpha\nu^3e^{-\beta\nu/T}.\tag{36.184}
$$

The limit of its validity is stated on the same page:[^364-10]

> “Dasselbe wurde aber für große Werte von $\nu/T$ sehr vollkommen durch das Experiment bestätigt. Wir legen diese Formel unseren Rechnungen zugrunde, behalten aber im Sinne, daß unsere Resultate nur innerhalb gewisser Grenzen gelten.”

In this book's translation: the formula has been confirmed very completely by experiment for large values of $\nu/T$; we base our calculations on it, but keep in mind that our results hold only within certain limits.

Solve (36.184) for $1/T$ and integrate (36.183) from zero density. The integral stays inside Wien's range, since at a fixed frequency a smaller density is a smaller $\bar n$. Because $u_\nu\ln u_\nu$ tends to zero with $u_\nu$,

$$
\begin{gathered}
\frac1T=-\frac{1}{\beta\nu}\ln\frac{u_\nu}{\alpha\nu^3},\\
\varphi=-\frac{u_\nu}{\beta\nu}\\
\times\left(\ln\frac{u_\nu}{\alpha\nu^3}-1\right).
\end{gathered}\tag{36.185}
$$

Differentiating the second expression returns the first, and inserting (36.184) into the first returns $1/T$. Now let the energy $E$ in the band fill the volume $V$, so that $u_\nu=E/(V\,d\nu)$. The entropy of the band is $V\varphi\,d\nu$:

$$
\begin{gathered}
S=-\frac{E}{\beta\nu}\\
\times\left(\ln\frac{E}{V\alpha\nu^3\,d\nu}-1\right).
\end{gathered}\tag{36.186}
$$

The volume stands inside the logarithm and nowhere else. Write (36.186) for $V$ and for $V_0$ and subtract: the terms with $E$, $\nu$ and $d\nu$ cancel, and what is left is (36.181). ∎

**The same entropy in Chapter 33.** This comparison is this book's; the paper does not make it on these pages. In 1899 Planck had given a resonator of frequency $\nu$ the entropy (33.430), $-(U/a\nu)\ln(U/eb\nu)$, and Wien's law followed with the constants $a$ and $b$ in (33.433). Comparing (33.433) with (36.184) gives $a=\beta$ and $b=\alpha c^3/8\pi=h$. The band in the volume $V$ has $Z=8\pi\nu^2V\,d\nu/c^3$ vibrations (36.61). Give each the energy $U=E/Z$ and add the $Z$ entropies of (33.430): since $Zeh\nu=e\,\alpha\nu^3V\,d\nu$, the sum is (36.186), term for term. So the entropy from which (36.181) follows was in print in 1899. What the paper of 1905 adds is the question how it depends on the volume, and the reading of that dependence.

The paper states at once what the form of (36.181) resembles:[^364-11]

> “Diese Gleichung zeigt, daß die Entropie einer monochromatischen Strahlung von genügend kleiner Dichte nach dem gleichen Gesetze mit dem Volumen variiert wie die Entropie eines idealen Gases oder die einer verdünnten Lösung.”

In this book's translation: this equation shows that the entropy of monochromatic radiation of sufficiently small density varies with the volume by the same law as the entropy of an ideal gas or of a dilute solution. To interpret the resemblance, the paper calls on a principle that it credits to Boltzmann: the entropy of a system is a function of the probability of its state.

#### 4. Boltzmann's principle as the paper builds it

Section 5 of the paper remarks that in molecular theory the word “probability” is often used in a sense that is not that of the calculus of probability, with cases of equal probability laid down by hypothesis. Einstein announces a separate work to show that the so-called statistical probability is enough for thermal processes. Here only the general form is given.[^364-12] The premise is stated as a condition:[^364-13]

> “Wenn es einen Sinn hat, von der Wahrscheinlichkeit eines Zustandes eines Systems zu reden, wenn ferner jede Entropiezunahme als ein Übergang zu einem wahrscheinlicheren Zustande aufgefaßt werden kann, so ist die Entropie $S_1$ eines Systems eine Funktion der Wahrscheinlichkeit $W_1$ seines momentanen Zustandes.”

In this book's translation: if it makes sense to speak of the probability of a state of a system, and if further each increase of entropy can be understood as a passage to a more probable state, then the entropy $S_1$ of a system is a function of the probability $W_1$ of its state at the moment.

Take two systems that do not act on each other, with $S_1=\varphi_1(W_1)$ and $S_2=\varphi_2(W_2)$. Taken as one system they have $S=S_1+S_2=\varphi(W)$. Their states are independent events, so $W=W_1W_2$. (The letter $\varphi$ now names a function of a probability, as in the print, and no longer the entropy density of (36.182).) The print concludes that each of the three functions is $C\ln W$ plus a constant of its own, with one constant $C$, which is $k$ (below):

$$
\begin{gathered}
\varphi(W_1W_2)\\
=\varphi_1(W_1)+\varphi_2(W_2)\\
\Longrightarrow\quad S-S_0=C\ln W .
\end{gathered}\tag{36.187}
$$

Here $W$ is the relative probability of a state of entropy $S$, compared with an initial state of entropy $S_0$. The value $C=R/N=k$ is not derived in this paper; it is taken from the kinetic theory of gases.[^364-14]

*The gap, and the modern proof.* The functional equation alone does not force a logarithm: there are very irregular functions that satisfy it too. A condition of regularity is needed, and the print does not say which property of $\varphi$ it uses. Its own premise supplies one. Read it as saying that a state of larger entropy is a more probable state; then $\varphi$ never falls as $W$ grows. Assume this, assume that the three functions are defined for $0<W\le1$, and assume that the equation holds for every pair $W_1$, $W_2$ in that range. Setting $W_2=1$ gives $\varphi(x)=\varphi_1(x)+\varphi_2(1)$, and setting $W_1=1$ gives $\varphi(y)=\varphi_1(1)+\varphi_2(y)$. Hence

$$
\begin{gathered}
\varphi(xy)=\varphi(x)+\varphi(y)-K,\\
K=\varphi_1(1)+\varphi_2(1).
\end{gathered}
$$

Put $g(t)=\varphi(e^{-t})-K$ for $t\ge0$. Then $g(s+t)=g(s)+g(t)$. From this, $g(mt)=m\,g(t)$ for whole $m$, and so $g(r)=r\,g(1)$ for each rational $r\ge0$. Because $\varphi$ never falls, $g$ never rises. A real $t$ lies between rationals $r'<t<r''$ as close as one likes, and $g(t)$ lies between $r''g(1)$ and $r'g(1)$; so $g(t)=t\,g(1)$. Therefore $\varphi(W)=K-g(1)\ln W$, a constant plus $C\ln W$ with $C=-g(1)\ge0$, and $\varphi_1$, $\varphi_2$ differ from $\varphi$ by constants. ∎

#### 5. Independent points

The paper then treats a case in which $W$ can be computed. In the volume $V_0$ there are $n$ movable points, for example molecules; other points of any kind may be present too. Nothing is assumed about the law by which the $n$ points move, except that with respect to this motion no part of the space and no direction is distinguished from the others. Their number is so small that an action of the points on one another can be neglected. The question is how probable it is that at a moment picked at random all $n$ points, which move independently of one another, are by chance in the part $V$.[^364-15]

*Premises, in the form that the proof uses.* At the moment picked, the chance that a given point is in a part of $V_0$ is the share of the volume that the part takes; and the positions of the $n$ points are independent events. The first is what “no part is distinguished” says for one point. The second is a premise of its own. The absence of forces between the points is a reason to assume it and is not a proof of it: points without forces can still have correlated positions, for instance if they were set out in pairs and move side by side.

The chance for one point is $V/V_0$, and by independence the chance for all is the product:

$$
\begin{gathered}
W=\left(\frac{V}{V_0}\right)^{n},\\
S-S_0=kn\ln\frac{V}{V_0}.
\end{gathered}\tag{36.188}
$$

The second formula is (36.187) applied to the first. ∎

From it the work done on expansion follows, and with it the gas law $pV=nkT$ and the law of the osmotic pressure of the same form; the print shows this in a footnote. It adds that one[^364-16]

> “keine Voraussetzung über das Gesetz zu machen braucht, nachdem sich die Moleküle bewegen”

that is, one need make no assumption about the law by which the molecules move.

#### 6. The comparison

<figure id="fig36-20" class="fig gallery">
<a href="img/annalen-1905-p143-einstein.jpg"><img src="img/annalen-1905-p143-einstein.jpg" alt="Monochromatic radiation of low density, in the range of Wien&#x27;s formula, behaves in its thermodynamics “so, wie wenn” it consisted of independent quanta (p. 143)." width="927" height="1500"></a>
<figcaption><strong>Fig. 36.20.</strong> Monochromatic radiation of low density, in the range of Wien's formula, behaves in its thermodynamics “so, wie wenn” it consisted of independent quanta (p. 143). <a href="https://archive.org/details/sim_annalen-der-physik_1905_17_1/page/n154">Internet Archive</a></figcaption>
</figure>

Section 6 writes (36.181), in the print's letters, as

$$
S-S_0=\frac RN\ln\left[\left(\frac{V}{V_0}\right)^{\frac NR\frac{E}{\beta\nu}}\right]
$$

and sets it beside $S-S_0=(R/N)\ln W$. The conclusion is stated for radiation of frequency $\nu$ and energy $E$, shut into $V_0$ by reflecting walls: the probability that at a moment picked at random the whole energy of the radiation is in the part $V$ is[^364-17]

$$
W=\left(\frac{V}{V_0}\right)^{E/h\nu}.\tag{36.189}
$$

In the print the exponent is $(N/R)(E/\beta\nu)$. Put beside (36.188), this is the law of $n$ points with $n=E/h\nu$. The paper draws the consequence in one sentence:[^364-18]

> “Monochromatische Strahlung von geringer Dichte (innerhalb des Gültigkeitsbereiches der Wienschen Strahlungsformel) verhält sich in wärmetheoretischer Beziehung so, wie wenn sie aus voneinander unabhängigen Energiequanten von der Größe $R\beta\nu/N$ bestünde.”

In this book's translation: monochromatic radiation of small density (within the range of validity of Wien's radiation formula) behaves, as far as the theory of heat is concerned, as if it consisted of mutually independent energy quanta of the size $R\beta\nu/N$.

The sentence has three limits in it. It concerns small density, inside Wien's range. It concerns behavior in the theory of heat. And it says “as if”.

#### 7. What the comparison proves, and what it does not

**What is proved**, under the premises (i) to (vi): the number $(S-S_0)/k$, as a function of $V/V_0$, is the same as the logarithm of the probability that $E/h\nu$ independent points, each placed by chance in $V_0$, are all found in $V$.

**What is not proved** is listed here, with the premise that each step would need.

*The reading of $W$.* The principle (36.187) was built for a state of a system that has a probability. For radiation the paper does not construct the states or count them. It takes the entropy from the measured law and reads $e^{(S-S_0)/k}$ as the probability that the energy in $V_0$ gathers by itself in $V$. That reading is the premise.

*A whole number.* Points can be counted; $E/h\nu$ need not be a whole number.

*Points.* The comparison runs from points to the function of the volume. The paper does not show the reverse, that whatever has this function consists of independent points. One sharp statement can be made about the reverse, and it is this book's. Let $n$ be a whole number, let $n$ interchangeable points have a density $p(x_1,\dots,x_n)$ on $V_0$ that does not change when two of them are exchanged, and let the probability that all lie in a set $A$ be $(|A|/V_0)^n$ for every measurable set $A$, however small and of whatever shape, $|A|$ being its volume. Then $p=V_0^{-n}$: the points are independent and uniform. *Proof.* Put $q=p-V_0^{-n}$, and take $n$ disjoint sets $A_1,\dots,A_n$. For a choice $I$ among the indices let $G(I)$ be the integral of $q$ over the case that all points lie in the union of the chosen sets; $G(I)=0$ by assumption. Form $\sum_I(-1)^{n-|I|}G(I)$, where $|I|$ is the number of chosen indices. A term in which the points use fewer than all $n$ sets cancels out. What remains is the sum over the $n!$ ways of putting one point in each set, and by the symmetry of $q$ this is $n!$ times the integral of $q$ over $A_1\times\dots\times A_n$. So that integral is zero for all disjoint sets. The products of disjoint sets generate all measurable sets of $V_0^n$ apart from coinciding positions, which have volume zero; hence $q=0$ almost everywhere. ∎ The assumption of this statement is far stronger than what (36.181) gives. Formula (36.181) holds for parts that are large against the wavelength and in which the density stays in Wien's range.

*What a quantum would be.* The central sentence gives the size of a quantum as an energy, $h\nu$. It gives no extent in space and no place, and nothing about the motion of one quantum. The introduction of the paper does speak of points of space; § 6 does not derive them.

#### 8. The part of the volume from the count of modes

This subsection is this book's proof, in modern form, of (36.189) as a statement about quanta, with its premises stated.

*Premises.* The band is made of $Z$ vibrations of the field, all of the frequency $\nu$ to the accuracy that matters. A state of the field is given by the number of quanta $h\nu$ in each vibration, and in thermal equilibrium all states with the same total number are equally probable: each has the weight $e^{-h\nu/kT}$ to the power of that number. The part $V$ has $Z_1=ZV/V_0$ vibrations of its own and the rest of the volume has the other $Z-Z_1$, and the two groups are independent. This third premise is the one that stands behind the additivity of the entropy. It is an approximation for parts large against the wavelength.

The number of ways to put $q$ quanta into $M$ vibrations is $\binom{M+q-1}{q}$, by the count (34.241). Given that the total is $n$, the probability that the second group holds none is the number of states of the first group with $n$ quanta, divided by the number of states of the whole with $n$ quanta:

$$
\begin{gathered}
P=\binom{Z_1+n-1}{n}\\
\Big/\binom{Z+n-1}{n}\\
=\prod_{j=0}^{n-1}\frac{Z_1+j}{Z+j}.
\end{gathered}\tag{36.190}
$$

Each factor is at least $Z_1/Z$ and at most $(Z_1+n)/(Z+n)$. Hence

$$
\begin{gathered}
\ln\frac{V}{V_0}\;\le\;\frac{\ln P}{n}\\
\le\;\ln\frac{Z_1+n}{Z+n}.
\end{gathered}\tag{36.191}
$$

Let $\bar n=n/Z$, the mean number of quanta in a vibration, tend to zero while $V/V_0$ is held fixed. The right side tends to the left side, whatever the size of $Z$. So $(\ln P)/n\to\ln(V/V_0)$: in the limit of Wien's range the logarithm of the probability, and with it the entropy, is that of $n$ independent points. ∎

The limit of the probability itself is a different matter. For fixed $n$ and $Z\to\infty$, (36.190) tends to $(V/V_0)^n$. If $n$ and $Z$ grow together it need not. With $n=1000$, $Z=10^6$ and half the volume, $\bar n=0.001$, the ratio $(\ln P)/(n\ln\frac12)$ is 0.99928, while $P$ itself is 1.65 times $(1/2)^{1000}$. The entropy is fixed by $\ln P$, and there the error is of the relative order of $\bar n$.

For two quanta and half of 10 vibrations, (36.190) gives $3/11$, against $1/4$ for two independent points: the quanta are found together more often than points would be. The same premises give the distribution of the total number $n$ in the band. Its generating function is $\bigl((1-x)/(1-xz)\bigr)^Z$ with $x=e^{-h\nu/kT}$. If $x\to0$ and $Z\to\infty$ with $Z\bar n=m$ held fixed, it tends to $e^{m(z-1)}$: the number of quanta follows Poisson's law.

#### 9. Where the law of points ends

Planck's law shows how far the agreement goes. Take as a premise, as the balance of ray and resonator in Chapter 33 suggests, that a band of $Z$ vibrations has the entropy of $Z$ resonators in balance with it, $S=kZ\,g(\bar n)$ with $g(x)=(1+x)\ln(1+x)-x\ln x$ (34.301), and $\bar n=E/(Zh\nu)$. In the thermal state $\bar n=1/(e^{h\nu/kT}-1)$, by (34.242). Now let the volume of the band change at fixed energy. Then $Z$ is proportional to $V$, and $g(\bar n)-\bar n\,g'(\bar n)=\ln(1+\bar n)$. So

$$
\begin{gathered}
\left(\frac{\partial S}{\partial V}\right)_E\\
=\frac{kZ}{V}\ln(1+\bar n)\\
=k\,\frac{E}{h\nu V}\;\frac{\ln(1+\bar n)}{\bar n}.
\end{gathered}\tag{36.192}
$$

The factor in front of the last fraction is the slope that (36.181) gives. So the fraction is the ratio of the true slope to the slope of independent points:

| $\bar n$ | $h\nu/kT$ | $\ln(1+\bar n)/\bar n$ |
|---|---|---|
| 0.01 | 4.62 | 0.995 |
| 0.1 | 2.40 | 0.953 |
| 1 | 0.693 | 0.693 |
| 10 | 0.095 | 0.240 |

The fraction is a slope at one volume. It is not a new exponent in (36.181), because $\bar n$ changes as the volume changes. For an energy that gives $\bar n=1$ in $V_0$, the difference $S-S_0$ divided by $nk\ln(V/V_0)$, with $n=E/h\nu$, is 0.62 for half the volume and 0.55 for a quarter. The radiation behaves as independent quanta behave only where $\bar n$ is small.


<figure id="fig36-21" class="fig drawn">
<a href="fig/volume-slope.svg"><img src="fig/volume-slope.svg" alt="A rising curve of ln(1 + n)/n against h nu/kT, with four marked points from 0.240 to 0.995. It approaches the line 1 of independent points at large h nu/kT." width="600" height="550"></a>
<figcaption><strong>Fig. 36.21.</strong> Modern reconstruction. The slope of the entropy with the volume, as a share of the slope for independent points, from Planck's law. </figcaption>
</figure>
#### 10. The size of a quantum, and of the mean quantum

With the values (34.361), light of the wavelength $0.5\,\mu$ has $h\nu=3.93\times10^{-12}$ erg, and 1 erg of it is $2.54\times10^{11}$ quanta. These numbers are this book's.

The paper compares the mean size of the quanta of black radiation with the mean energy of motion of a molecule at the same temperature. With Wien's formula taken over all frequencies, the energy divided by the number of quanta is[^364-19]

$$
\begin{gathered}
\frac{\int_0^\infty\alpha\nu^3e^{-\beta\nu/T}\,d\nu}
{\int_0^\infty(h\nu)^{-1}\alpha\nu^3e^{-\beta\nu/T}\,d\nu}\\
=3kT,
\end{gathered}\tag{36.193}
$$

against $\tfrac32kT$ for the molecule. The two integrals are $6\alpha(T/\beta)^4$ and $2\alpha(T/\beta)^3/h$. The computation uses Wien's formula also at low frequencies, where the paper has said that it is not exact. With Planck's formula the mean is $2.70\,kT$; this is this book's value.

### Consequence

The argument ends with a question, and the paper states it as a question:[^364-20]

> “Wenn sich nun monochromatische Strahlung (von hinreichend kleiner Dichte) bezüglich der Abhängigkeit der Entropie vom Volumen wie ein diskontinuierliches Medium verhält, welches aus Energiequanten von der Größe $R\beta\nu/N$ besteht, so liegt es nahe, zu untersuchen, ob auch die Gesetze der Erzeugung und Verwandlung des Lichtes so beschaffen sind, wie wenn das Licht aus derartigen Energiequanten bestünde.”

In this book's translation: if now monochromatic radiation (of sufficiently small density), as regards the dependence of the entropy on the volume, behaves like a discontinuous medium that consists of energy quanta of the size $R\beta\nu/N$, then it is natural to examine whether the laws of production and transformation of light are also such as if light consisted of such energy quanta.

The words “so liegt es nahe” mark the place where a result on entropy ends and a hypothesis about single acts of emission and absorption begins. The hypothesis is not deduced from the result. It can be tested only by what it says about those acts.

Historians differ on the strength of the argument. John D. Norton (2006) takes § 6 to be the center of the paper and reads its argument as a strong inductive one for light quanta at high frequencies; the cautious wording of § 6 Norton takes to be, presumably, temporary, since the introduction asserts the quanta outright; a footnote of Norton's adds that the caution may also reflect that the inference is inductive, so that a system not made of independent quanta could possibly, though not likely, show the same dependence of the entropy on the volume.[^364-21] Enric Pérez and Antonio Gil, in a preprint of 2026, argue that the reasoning is ambiguous: it can be read as a statement about a fluctuation or as a comparison between equilibrium states, and they report no consensus on whether it is valid.[^364-22] The two readings that they separate are the premise named under “The reading of $W$” above.

Later in the chapter, Planck's law gives a fluctuation of the energy with two terms (36.421). The first of them is the one that independent quanta would give, and it is the one that remains in Wien's range.

In the rest of the paper, signed on the same 17 March, Einstein takes the question to three kinds of experiment: light that excites other light, light that sets electrons free from a metal, and ultraviolet light that ionizes a gas. What must be seen in each of them, if light is exchanged in portions $h\nu$?

## 36.5 Kiel 1902 and Bern 1905. One quantum, one electron

### Situation

<figure id="fig36-22" class="fig gallery">
<a href="img/kiel-university-photochrom.jpg"><img src="img/kiel-university-photochrom.jpg" alt="The University of Kiel, where Lenard held a chair. Photochrom of about 1890 to 1906." width="1500" height="1097"></a>
<figcaption><strong>Fig. 36.22.</strong> The University of Kiel, where Lenard held a chair. Photochrom of about 1890 to 1906. <a href="https://www.loc.gov/pictures/item/2017660079/">Library of Congress</a></figcaption>
</figure>

The argument of §36.4 ends in a sentence about radiation enclosed in a box: in the range of Wien's formula, monochromatic radiation of low density behaves, as regards its thermodynamics, as if it consisted of independent quanta of size $h\nu$. That is the content of (36.181) and of the sentence that Einstein draws from it. The sentence says nothing yet about what happens when light meets matter. Einstein takes that step as a further supposition. If light of this kind behaves as if it consisted of such portions, one may ask whether light is also produced and transformed in such portions, and then look at experiments in which it is produced or transformed. Sections 7, 8 and 9 of the paper do this for three cases: light that makes a body emit other light, light that drives electrons out of a solid, and ultraviolet light that ionizes a gas.[^365-1]

The second case had been studied in detail by Philipp Lenard, professor in Kiel since 1898. Lenard's paper “Ueber die lichtelektrische Wirkung” fills pages 149 to 198 of volume 8 of the *Annalen der Physik*. It is signed “Kiel, Mitte März 1902.” and was received on 17 March 1902.[^365-2] A warning about one word is needed before any of it is quoted. When Lenard writes of “Quanten”, the meaning is quanta of negative electricity, the particles that carry charge out of the illuminated plate. In this section those particles are called electrons, as Einstein calls them in 1905. Lenard's quantum is a portion of charge. It is not a portion of light.

> **Question.** If light gives up and takes up energy only in portions $h\nu$, what must an experiment find when light excites other light, when it sets electrons free from a metal, and when it ionizes a gas?


<figure id="fig36-23" class="fig gallery">
<a href="img/annalen-1902-p149-lenard.jpg"><img src="img/annalen-1902-p149-lenard.jpg" alt="Lenard on the photoelectric effect (Annalen der Physik, 1902)." width="886" height="1500"></a>
<figcaption><strong>Fig. 36.23.</strong> Lenard on the photoelectric effect (<em>Annalen der Physik</em>, 1902). <a href="https://archive.org/details/sim_annalen-der-physik_1902_8_1/page/n158">Internet Archive</a></figcaption>
</figure>
### Work

#### 1. What Lenard measured

A plate $U$ in an evacuated vessel is lit by the light of an arc lamp or of a spark. Facing it stands a second electrode $E$. A potential difference $X$ is set between the two, and an electrometer records the charge that passes. Negative values of $X$ mean that the field between the plates holds back the electrons that leave $U$.

The quantity that such an apparatus can measure is a velocity component, and it measures it through work. Let an electron of mass $\mu$ and charge of magnitude $\varepsilon$ leave a plane plate with velocity component $v$ perpendicular to the plate, and let the field between two plane parallel plates be uniform and perpendicular to them. The field does not change the components of the velocity parallel to the plates. It takes from the perpendicular motion the work $\varepsilon P$ when the electron has passed the potential difference $P$ against the field. The electron is brought to rest in the perpendicular direction, and turns back, exactly when

$$\tfrac12\,\mu v^{2}=\varepsilon P.\tag{36.241}$$

Lenard uses this relation to name velocities by voltages: the velocity “$P$ Volt” is $\sqrt{2\cdot10^{8}\,P\,\varepsilon/\mu}$ centimeters per second, where $\varepsilon/\mu$ is the ratio of charge to mass in electromagnetic c.g.s. units and the factor $10^{8}$ converts volts to those units.[^365-3] Two letters need care, because Einstein will use them differently. Lenard's $P$ is a potential difference. Einstein's $P$, below, is a quantity of work.

The observed quantity is the charge per second as a function of $X$, divided by its value when a strong field draws all electrons away. Call this ratio $U(X)$, as Lenard does. Here are some lines of Lenard's Tables VIII and IX, taken with a carbon arc and with a zinc arc on a plate covered with soot.[^365-4]

| $X$ in volts, carbon arc | $U$ | $X$ in volts, zinc arc | $U$ |
|---|---|---|---|
| $+\infty$ | $+1{,}00$ | $+\infty$ | $+1{,}00$ |
| $-0{,}90$ | $+0{,}00913$ | $-0{,}60$ | $+0{,}0153$ |
| $-1{,}10$ | $+0{,}000189$ | $-0{,}825$ | $+0{,}00172$ |
| $-1{,}20$ | $-0{,}00138$ | $-0{,}91$ | $-0{,}000136$ |
| $-2{,}50$ | $-0{,}00609$ | $-2{,}5$ | $-0{,}00463$ |

A linear interpolation between neighboring lines (this book's) puts the change of sign near $-1.11$ volts for the carbon arc and near $-0.90$ volts for the zinc arc. These voltages are not the largest velocities. The curve becomes negative, so that charge flows the wrong way, and Lenard explains why: part of the light is reflected from the plate, falls on the second electrode, and drives electrons out of that one too.

The correction for reflected light is short, and it can be derived here in full. Let $Y(X)$ be what would be observed if no light were reflected. Lenard assumes that the reflected light produces at the other electrode the same effect in the reverse direction, weaker by a factor $\alpha$. A field that holds back the electrons of one plate drives on those of the other, so the reverse effect at potential $X$ is $\alpha$ times the direct effect at $-X$. Writing this for $X$ and for $-X$ gives

$$
\begin{gathered}
U(X)=Y(X)\\
-\alpha\,Y(-X),\\
U(-X)=Y(-X)\\
-\alpha\,Y(X).
\end{gathered}\tag{36.242}
$$

Multiply the second equation by $\alpha$ and add it to the first. The two terms in $Y(-X)$ cancel and the result is $U(X)+\alpha U(-X)=(1-\alpha^{2})\,Y(X)$, so that for $\alpha<1$

$$
\begin{gathered}
Y(X)\\
=\frac{U(X)+\alpha\,U(-X)}{1-\alpha^{2}}.
\end{gathered}\tag{36.243}
$$

For a very strong retarding field $Y(-\infty)=0$ and $Y(+\infty)=1$, so (36.242) gives $U(-\infty)=-\alpha$. If the curve has reached these limits at $-2.5$ and $+2.5$ volts (this book's premise), the last line of each table measures $\alpha$: $0.00609$ for soot in the light of the carbon arc and $0.00463$ in the light of the zinc arc.[^365-5] If either limit is not yet reached there, the number in the last line, $-U(-2.5)=\alpha\,Y(+2.5)-Y(-2.5)$, is smaller than $\alpha$ and gives only a lower bound. The premise of (36.243) is that the second electrode responds like the first one. It is an assumption about the apparatus, and it is the reason why the small tail of the curve carries less weight than its main part.

With this correction Lenard reads off the distribution of velocities. A definite largest velocity cannot be given, Lenard writes, but velocities above “2 Volt” hardly appear in any noticeable number in these experiments, while smaller velocities are found in very rapidly increasing proportion.[^365-6] Lenard's Table XVIII sorts the electrons released by the carbon arc from soot (C), platinum (Pt) and aluminum (Al) into classes of velocity, in units of $10^{7}$ cm/sec.[^365-7]

| class, $10^{7}$ cm/sec | C | Pt | Al |
|---|---|---|---|
| 12 to 8 | 0,000 | 0,000 | 0,004 |
| 8 to 4 | 0,049 | 0,155 | 0,151 |
| 4 to 0 | 0,67 | 0,65 | 0,49 |
| set free only with an accelerating force | 0,28 | 0,21 | 0,35 |
| total as printed | 1,00 | 1,00 | 1,00 |

The printed columns add to $0.999$, $1.015$ and $0.995$ (this book's addition). With $\varepsilon/\mu\approx10^{7}$, the value Lenard uses, the limits 4, 8 and 12 in (36.241) correspond to about $0.8$, $3.2$ and $7.2$ volts (this book's conversion).

#### 2. The finding about intensity

The result on which the later argument turns is in paragraph 25 of Lenard's paper, headed “Die Anfangsgeschwindigkeiten sind unabhängig von der Lichtintensität”, that is, the initial velocities are independent of the intensity of the light.[^365-8] It can be set out in four parts.

*The measurement equation.* The voltage at which the electrometer stays at rest although light falls on the plate is read off; it is the point where the charge leaving $U$ is balanced by the charge arriving. Its value depends only on the shape of the curve $U(X)$. If all velocities grew with the intensity, this point would move.

*The data.* Table X varies the intensity of the carbon arc by changing its current and its distance. The charge per second with a strong field, which serves as the measure of intensity, runs from $2.76\cdot10^{-10}$ down to $0.041\cdot10^{-10}$ coulomb per second, a ratio of 67; Lenard says about 70 to 1. The zero point goes from $-1.07$ to $-1.06$ volts and, in Lenard's words, is “nicht um 1 Proc. geändert”, not changed by 1 percent. With aluminum plates the intensity was varied about 1000 to 1 with no noticeable change. Lenard adds that the share of electrons with velocity above $1.06$ volts, only $0.0057$ of the total, is not raised by 5 percent when the intensity is multiplied by seventy.[^365-9]

*The inference.* The distribution of velocities does not depend on the intensity of the light within the range tested.

*The uncertainty.* The measure of intensity is itself the electron current, so the test presumes that the current grows with the light. The zero point is one point of the curve, and the tail above it is small. On the pages read for this book there is no measured frequency of the light: the sources are named by their kind, carbon arc, zinc arc, zinc spark. Lenard also reports that different kinds of light give different velocities; the zinc arc releases fewer fast electrons from soot than the carbon arc does.[^365-10] This is a dependence on the light, but not a measured dependence on $\nu$.

#### 3. Lenard's own reading

Lenard draws a conclusion from the independence, and it is the opposite of the one Einstein will draw. On page 150, in the introduction that sums up the paper:

> “Es sind aber die Grössen der Anfangsgeschwindigkeiten unabhängig von der Intensität des Lichtes (25), und dies letztere Resultat legt die Vorstellung nahe, dass das Licht bei dem Vorgange der Ausstrahlung nur eine auslösende Rolle spiele für Bewegungen, welche dann dauernd in voller Geschwindigkeit innerhalb der Körperatome vorhanden sein müssten (28).”

In this book's translation: the sizes of the initial velocities are independent of the intensity of the light, and this latter result suggests that in the process of emission the light plays only a releasing role for motions which must then be present within the atoms of the body, permanently and at full speed.[^365-11]

The reasoning is given in paragraph 28. If the light set a part of the atom swinging by resonance until an electron flew off, the excess energy of the electron would be gathered in the last half or whole swing. A stronger wave exerts a stronger force, so that excess, Lenard argues, “müsste also mit der Lichtintensität steigen”, would have to grow with the intensity. Since it does not, a simple resonance does not suffice. There remain, Lenard writes, more complicated conditions of motion inside the body, and besides them “die bis auf weiteres näher scheinende Vorstellung”, the idea that for the present seems closer to hand, that the velocities do not come from the energy of the light at all.[^365-12] In a wave theory the force of the wave grows as the square root of its intensity, so a 67-fold intensity means a force about 8 times as large. That factor is this book's illustration of the premise, and what it does to the velocity depends on the model of the atom.

Paragraph 28 gives a second reason, from the size of the velocities. Velocities of “3 Volt”, which Lenard names for aluminum, contradict the assumption that they come from half a light oscillation, or from several, of ordinary intensity, because “Spannungsdifferenzen von 3 Volt kommen in solchem Licht nicht vor”, potential differences of 3 volts do not occur in such light (this book's translation).[^365-12] Lenard adds that the velocity component normal to the plate was not found clearly changed when the component of the light's electric force in that direction was reduced to zero. Pages 169 and 170 are the pages that Einstein cites in 1905 for the difficulties of the continuous picture (part 6).

Lenard's reading is a coherent answer to the data. It explains why intensity does not matter: the speed is decided inside the atom before the light arrives. What it does not give by itself is a rule for how the speed depends on the light that releases it.

#### 4. The premises of the three cases

Einstein's three sections rest on premises that can be stated in three lines.

1. Light of frequency $\nu$ gives up and takes up energy only in portions $h\nu$. (The paper writes $(R/N)\beta\nu$ for this portion; see §36.4.)
2. One portion is taken up by one electron or one molecule, and it acts without regard to the other portions.
3. In each such act energy is conserved.

The first premise is not a theorem of §36.4. The result (36.181) is a statement about the entropy of radiation in a box, in the range of Wien's formula. To pass from it to single acts of emission and absorption is a new supposition, and the paper presents its three sections as places where the supposition meets experience.

#### 5. Light that excites light

<figure id="fig36-24" class="fig gallery">
<a href="img/annalen-1905-p144-einstein.jpg"><img src="img/annalen-1905-p144-einstein.jpg" alt="Einstein applies the quanta to Stokes&#x27;s rule (p. 144)." width="942" height="1500"></a>
<figcaption><strong>Fig. 36.24.</strong> Einstein applies the quanta to Stokes's rule (p. 144). <a href="https://archive.org/details/sim_annalen-der-physik_1905_17_1/page/n155">Internet Archive</a></figcaption>
</figure>

A body is lit with light of one frequency $\nu_1$ and shines with light of another frequency $\nu_2$. Suppose both kinds consist of portions. By the second premise one absorbed quantum gives rise, at least when the exciting quanta are sparse, to an emitted quantum of frequency $\nu_2$, and possibly at the same time to further quanta of frequencies $\nu_3$, $\nu_4$ and so on, and to energy of other kinds, such as heat $Q$. Unless the body contributes energy of its own, the third premise reads

$$
\begin{gathered}
h\nu_1=h\nu_2+h\nu_3+h\nu_4\\
+\dots+Q.
\end{gathered}\tag{36.244}
$$

Every term on the right is zero or positive. Hence $h\nu_2\le h\nu_1$, that is,

$$\nu_2\le\nu_1.\tag{36.245}$$

This is the rule that carries the name of Stokes, that the excited light has no higher frequency than the exciting light. Einstein writes: “Dies ist die bekannte Stokessche Regel.” The rule was known before the paper; what the paper offers here is a derivation of it from the premises.[^365-13] The print says at this place that the “Bezeichnung” (designation) must hold, where “Beziehung” (relation) is meant.[^365-14]

The same premises give a second consequence, which Einstein stresses. With weak exciting light the amount of light produced must be proportional to the exciting intensity, since each exciting quantum causes its own elementary process, independently of the others. In particular there is no lower limit of intensity below which the light could not excite.

The derivation also shows where the rule may fail, and Einstein names two places. The first: if so many quanta are being transformed at once in a unit of volume that one emitted quantum can draw energy from several exciting ones. With $n$ exciting quanta the balance (36.244) has $nh\nu_1$ on the left, and the same step gives only

$$h\nu_2\le n\,h\nu_1.\tag{36.246}$$

The second: if the light does not have the energetic character of black radiation in the range of Wien's formula, for instance if the exciting light comes from a body so hot that Wien's formula fails at the wavelength in question. Einstein leaves open that such light, even when very dilute, may behave differently.[^365-15]

Why the first exception needs intense light can be made precise (modern). Let quanta arrive at a given absorbing center at random, independently of each other, at a mean rate $r$, and let the center hold the energy of the first one for a time $\tau$. The arrivals then form a Poisson process, and the probability that at least one further quantum arrives within $\tau$ is

$$1-e^{-r\tau}\le r\tau ,\tag{36.247}$$

the inequality following from $e^{-x}\ge 1-x$. The rate of first absorptions is proportional to $r$, so the rate of acts that use two quanta is at most $r\cdot r\tau$. When $r\tau\ll1$ it is close to $r^2\tau$: it then grows with the square of the intensity and is small against the one-quantum rate. This is a consequence of the model of random independent arrivals; the paper states the exception without it.

#### 6. Light that drives electrons out of a solid

Section 8 opens with the difficulty that the usual picture meets. The assumption that the energy of light is spread continuously over the space it passes through runs into especially great difficulties, Einstein writes, when one tries to explain the photoelectric phenomena, and these difficulties are set out “in einer bahnbrechenden Arbeit von Hrn. Lenard”, in a pioneering paper by Mr. Lenard.[^365-16] The quanta of light enter the surface layer of the body, and their energy turns at least in part into kinetic energy of electrons. The simplest picture, the paper says, is that a light quantum gives its whole energy to a single electron; “wir wollen annehmen, daß dies vorkomme”, let us assume that this happens. It is not excluded that electrons take up only a part.

Now count the energy of one electron. It starts inside the body and receives $h\nu$. Its own energy before that, the thermal motion inside the body, is neglected; this is this book's premise, and the paper of 1906 sets that energy aside in a footnote (§36.6). On its way to the surface it may lose some energy, $L\ge0$. To get out it must do a certain work, $W$. The paper speaks of a work $P$, characteristic of the body, that each electron has to do; here $P$ is taken to be the least such work (this book's reading). Its kinetic energy outside is $h\nu-L-W$ with $W\ge P$, and therefore never more than

$$K_{\max}=h\nu-P.\tag{36.248}$$

This value is reached by an electron that starts at the surface, loses nothing and needs the least work. For the largest velocity component perpendicular to the plate, such an electron must also move in that direction.

Let the body now be charged to a positive potential $\Pi$ relative to conductors at potential zero that surround it. An electron that leaves with perpendicular kinetic energy $K$ must climb this potential difference. In the plane case of part 1 it reaches the other conductor only if $K>\varepsilon\Pi$. The body loses no charge at all exactly when no electron passes, that is, when

$$\varepsilon\Pi\ge K_{\max}.\tag{36.249}$$

The smallest potential that just stops every electron is therefore given by

$$\varepsilon\,\Pi=h\nu-P.\tag{36.250}$$

The premises are these. One quantum goes to one electron, and at the surface it goes over whole. The electron has no energy of its own that counts before it takes up the quantum. $P$ is the least work needed to get out. The electrodes are such that only the perpendicular motion matters. $\Pi$ is the whole potential difference that the electron passes, including any difference between the two surfaces themselves. And no electron takes up two quanta, which is the condition of part 5 again. No property of the wave enters, and in particular no intensity.

Einstein prefers the formula per gram-equivalent of electricity. Multiply (36.250) by the number $N$ of molecules in a gram-molecule, write $F=N\varepsilon$ for the charge of one gram-equivalent, which the paper calls $E$, and $P'=NP$. Since $Nh\nu=R\beta\nu$,

$$\Pi\,F=R\beta\nu-P'.\tag{36.251}$$

With $F=9.6\cdot10^{3}$ in electromagnetic c.g.s. units, “so ist $\Pi\,.\,10^{-8}$ das Potential in Volts”, $\Pi\cdot10^{-8}$ is the potential in volts that the body takes on when lit in a vacuum.[^365-17]

#### 7. The straight line

Solve (36.250) for the potential:

$$\Pi=\frac{h}{\varepsilon}\,\nu-\frac{P}{\varepsilon}.\tag{36.252}$$

Plotted against the frequency of the exciting light, the stopping potential is a straight line. Its slope $h/\varepsilon$ contains nothing that belongs to the substance. Its intercept does. For two metals with works $P_1$ and $P_2$ the difference $\Pi_1-\Pi_2=(P_2-P_1)/\varepsilon$ does not depend on $\nu$, so the two lines are parallel. A line cuts the axis at

$$\nu_0=\frac{P}{h},\tag{36.253}$$

and light of lower frequency sets no electron free by this mechanism, however intense it is, as long as one electron takes one quantum. Einstein states the first part of this: “Ist die abgeleitete Formel richtig, so muß $\Pi$, als Funktion der Frequenz des erregenden Lichtes in kartesischen Koordinaten dargestellt, eine Gerade sein, deren Neigung von der Natur der untersuchten Substanz unabhängig ist.”[^365-18] In this book's translation: if the formula derived is right, $\Pi$, shown in Cartesian coordinates as a function of the frequency of the exciting light, must be a straight line whose slope does not depend on the nature of the substance examined.

This is a prediction of 1905. The paper brings no measurement that tests it. With the constants printed in the paper, the slope $R\beta/F$ is $4.21\cdot10^{-15}$ volt seconds. The value of $h/e$ fixed today is $4.136\cdot10^{-15}$ volt seconds, which is smaller by a factor $1.018$ (later knowledge).

One point about the intercept is better understood now (later knowledge). The voltage that the experimenter applies is not the potential difference $\Pi$ between the points just outside the two surfaces. Two different metals in contact acquire a potential difference of their own, equal to the difference of their works $\Phi$ per electron divided by the charge $e$. Let $\Phi_e$ belong to the lit plate and $\Phi_c$ to the collecting electrode. The electron climbs $e\Pi=eV+\Phi_c-\Phi_e$, where $V$ is the applied retarding voltage, and (36.250) with $P=\Phi_e$ gives

$$eV=h\nu-\Phi_c.\tag{36.254}$$

The work of the emitting metal has dropped out, and the measured intercept belongs to the collector. The slope is untouched. The relation (36.254) presumes that the applied voltage is measured between the two metals by a circuit joining them, and it neglects the thermal spread of the electrons inside the metal, which at room temperature blurs the cut by amounts of the order of $kT$, about $0.03$ electron volt.


<figure id="fig36-25" class="fig drawn">
<a href="fig/two-metals.svg"><img src="fig/two-metals.svg" alt="Two parallel straight lines of stopping potential against frequency. Each crosses zero at its own threshold; below it the line is dotted." width="600" height="600"></a>
<figcaption><strong>Fig. 36.25.</strong> Modern reconstruction of the prediction of 1905, not of a measurement. Two metals with assumed works of 1 and 2 electron volts: one slope, two thresholds $\nu_1$ and $\nu_2$. </figcaption>
</figure>
#### 8. The one number

The paper gives one numerical check. “Um zunächst zu sehen, ob die abgeleitete Beziehung der Größenordnung nach mit der Erfahrung übereinstimmt”, to see first whether the relation agrees with experience in order of magnitude, Einstein sets $P'=0$, takes $\nu=1.03\cdot10^{15}$, “corresponding to the limit of the solar spectrum toward the ultraviolet”, and $\beta=4.866\cdot10^{-11}$. “Wir erhalten $\Pi\,.\,10^{7}=4{,}3$ Volt, welches Resultat der Größenordnung nach mit den Resultaten von Hrn. Lenard übereinstimmt.” The result, 4,3 volts, agrees in order of magnitude with Lenard's results.[^365-19]

The printed $10^{7}$ is a slip for $10^{-8}$. The arithmetic (this book's), with $R=8.31\cdot10^{7}$, is

$$
\begin{gathered}
\Pi\cdot10^{-8}\\
=\frac{\begin{gathered}8.31\cdot10^{7}\times4.866\cdot10^{-11}\\ \times1.03\cdot10^{15}\end{gathered}}{9.6\cdot10^{3}}\times10^{-8}\\
=4.34\ \text{volts}.
\end{gathered}
$$

How close is this to the experiments? Since $P'$ has been set to zero, $4.34$ volts is the largest stopping potential that light of this frequency can give; a real metal gives less. Lenard's zero points lie near 1 volt, and on the curve for the carbon arc velocities above “2 Volt” hardly appear; for aluminum Lenard names velocities of “3 Volt”.[^365-12] The computed bound is therefore about 4 times the first figure, 2 times the second and $1.4$ times the third, which is agreement in the power of ten and no more. Lenard's Table XVIII has a small share, $0.004$ for aluminum, in the class from $3.2$ to $7.2$ volts, and the table does not say whether any of those electrons exceed $4.34$ volts. Moreover the frequency in (36.251) is not one that Lenard measured. The comparison tests an order of magnitude. It does not test the straight line.

#### 9. Intensity and number

The formula (36.250) contains no intensity. If each quantum acts on its own, the light's intensity can only decide how many quanta arrive. Let light of frequency $\nu$ deliver the power $J_a$ to the plate, and let a fraction $\eta$ of the quanta release an electron, $\eta$ being a property of the surface and of $\nu$ and not of the intensity. Then the number of electrons leaving per second is

$$n_e=\eta\,\frac{J_a}{h\nu}.\tag{36.255}$$

Doubling the intensity doubles the number of electrons and leaves the distribution of their velocities where it was. In Einstein's words, the velocity distribution, “d. h. die Qualität der erzeugten Kathodenstrahlung”, that is, the quality of the cathode radiation produced, will be independent of the intensity, while the number of electrons leaving the body will be proportional to it, other things equal.[^365-20] The sentence that precedes this is careful: “Mit den von Hrn. Lenard beobachteten Eigenschaften der lichtelektrischen Wirkung steht unsere Auffassung, soweit ich sehe, nicht im Widerspruch.” Our view is, as far as I see, not in contradiction with the properties of the effect observed by Mr. Lenard.

The agreement is with a finding already known, so it is an explanation and not a prediction. The two readings can be laid side by side.

| Question | Lenard 1902 | Einstein 1905 |
|---|---|---|
| Where does the electron's energy come from? | for the present, the nearer idea: motions already present in the atom | one quantum of the light |
| What does the intensity decide? | how many electrons are released | how many quanta, hence how many electrons |
| Why are the velocities independent of intensity? | the light only releases | each electron receives one quantum |
| What fixes the largest velocity? | the motions in the atom | the frequency, through (36.248) |

The data of 1902 are compatible with both columns. The row that separates them is the last one, and it is there that an experiment with light of measured frequencies could separate them.

The paper also covers the case that the quantum is not given whole. If only the energy principle is kept, (36.251) weakens to an inequality,

$$\Pi F+P'\le R\beta\nu.\tag{36.256}$$

Then $\Pi$ can be smaller than the line but not larger, so a measured point above the line would contradict the premises, while points below it would not.

#### 10. The reverse process

The paper turns the argument around. When electrons strike a body and make it shine (cathode luminescence), one electron's kinetic energy is the source and one quantum of light the product, so that

$$\Pi F+P'\ge R\beta\nu ,\tag{36.257}$$

where $\Pi$ is now the voltage through which the electrons have been accelerated. For the substances that Lenard had studied, Einstein notes, $\Pi F$ (the print has “PE”, a slip for “$\Pi E$”) is always much larger than $R\beta\nu$, since the voltage needed to produce just visible light amounts in some cases to several hundred and in others to thousands of volts; so the energy of one electron is used to make many quanta.[^365-21] The table that the paper cites runs from 300 volts to about 6000 volts.[^365-22] For visible light of $6\cdot10^{14}$ vibrations a second the right side of (36.257) corresponds to about $2.5$ volts, so even the smallest threshold is about 120 times as large (this book's numbers). The inequality is satisfied with a wide margin, and for that reason it tests little.

#### 11. Ionization of a gas

<figure id="fig36-26" class="fig gallery">
<a href="img/annalen-1905-p148-einstein.jpg"><img src="img/annalen-1905-p148-einstein.jpg" alt="The last page, signed at Bern on 17 March 1905." width="979" height="1500"></a>
<figcaption><strong>Fig. 36.26.</strong> The last page, signed at Bern on 17 March 1905. <a href="https://archive.org/details/sim_annalen-der-physik_1905_17_1/page/n159">Internet Archive</a></figcaption>
</figure>

In section 9 the premise is that each absorbed quantum of ultraviolet light ionizes one molecule. Let $J$ be the work needed, counted per gram-equivalent. A quantum can ionize only if it holds at least that much, so that

$$R\beta\nu\ge J.\tag{36.258}$$

According to measurements of Lenard, writes Einstein, the longest wavelength that still acts on air is about $1.9\cdot10^{-5}$ cm. This gives $R\beta\nu=6.4\cdot10^{12}$ erg, or $6.65$ volts (the second figure is this book's). So $J$ is at most $6.4\cdot10^{12}$. Einstein obtains a second upper limit from the voltages at which dilute gases become ionized. According to J. Stark, the smallest measured for air, at platinum anodes, is about 10 volts, which gives for $J$ the upper limit $9.6\cdot10^{12}$, “welche nahezu gleich der eben gefundenen ist”, nearly equal to the one just found. A footnote adds that inside the gas the ionization voltage for negative ions is five times larger.[^365-23]

It is worth seeing exactly what this comparison shows. Both numbers are upper limits on $J$. Any value of $J$ up to $6.4\cdot10^{12}$ satisfies both at once, and two upper limits that differ by a factor $1.50$ cannot confirm or refute each other (this book's remark). The sharp test is the one that the paper proposes next and says it holds to be of great importance. Let $A$ be the amount of light absorbed, in ergs, and $j$ the number of gram-molecules ionized. If each absorbed quantum ionizes one molecule, then $A/h\nu$ molecules are ionized, and dividing by $N$,

$$j=\frac{A}{R\beta\nu}.\tag{36.259}$$

The relation must hold, the paper says, for every gas that at that frequency has no noticeable absorption without ionization. It contains no work $J$ and no adjustable constant. It was proposed, not tested, in the paper, which ends here, signed “Bern, den 17. März 1905.” and received on 18 March.[^365-24]

### Consequence

The three sections turn one premise into three kinds of relation. For excited light it yields the known rule of Stokes and its exceptions. For electrons it yields a formula with no intensity in it, which agrees with what Lenard had found about intensity and with the size of the velocities in order of magnitude, and it yields a straight line, stated as a prediction and not drawn from data. For gases it yields a count, one molecule per quantum, offered as a test. None of these establishes that light in free space consists of quanta. Each concerns the act in which light is absorbed or emitted, and a theory could put the portions into the matter and leave the light a wave.

The paper of 1905 did not remove Lenard's reading, in which the light only releases motions that are already there. Einstein and Lenard exchanged letters. On 16 November 1905 Einstein thanked Lenard for a paper, studied, Einstein wrote, “mit demselben Gefühl der Bewunderung”, with the same feeling of admiration as the earlier works. On 5 June 1909 (one historian gives 5 May) Lenard wrote from Heidelberg that the letter of 1905 still lay on Lenard's desk, and, about their “verschiedenen Auffassungen über die lichtelektrischen Geschwindigkeiten”, their different views of the photoelectric velocities: “Ich glaube nämlich, wir haben beide in gewissem Sinne recht”, I believe that we are both right in a certain sense.[^365-25] One later fact, from outside the time of this section, is documented: Lenard, in the words of the biography on the Nobel Prize site, “became a convinced member of Hitler's National Socialist Party and maintained unreserved adherence to it”.[^365-26]

The same relation appears in other experiments. Johannes Stark, whose figure for air the paper had used, applied the elementary relation between energy and frequency to the light of fast-moving atoms in discharge tubes, and in a footnote of 1907 says to have found afterwards that Einstein had applied a similar line of thought to the photoelectric rays. In 1908 Stark wrote: “Durch die vorliegenden Beobachtungen scheint eine erste direkte experimentelle Bestätigung der Lichtquantenhypothese gewonnen zu sein.” A first direct experimental confirmation of the hypothesis of light quanta seems to have been gained by the present observations (this book's translation). In the same paper Stark credits the hypothesis to Planck, adds that Einstein had early pointed out its theoretical and experimental importance in several papers, and holds that one need not postulate a discontinuous structure for the radiant energy that streams through the ether.[^365-27] That is a reading of the portions as a property of the emitting matter, the reading that the three sections of 1905 cannot by themselves exclude. In a paper printed on 1 September 1909, before the meeting at Salzburg, Stark took the further step for X rays and came, as the paper says, by another way to the same conclusion as Einstein: if energy passes to single electrons by the quantum law, the radiation itself is made of separate quanta. The paper then sets this hypothesis, in which each quantum travels in one direction, beside that of waves in the ether, proposes a test and leaves the decision to experiment.[^365-28]

The premises of part 4 leave one matter open. They use the portion $h\nu$ that the radiation law supplies, while the theory from which Planck's constant came had treated the energy of the resonator, not of the light. The next section returns to that theory a year later, in March 1906, and asks what it must assume.

## 36.6 Bern, March 1906. Whole multiples

### Situation

<figure id="fig36-27" class="fig gallery">
<a href="img/annalen-1906-p199-einstein.jpg"><img src="img/annalen-1906-p199-einstein.jpg" alt="Einstein returns to Planck&#x27;s theory (Annalen der Physik, 1906)." width="887" height="1500"></a>
<figcaption><strong>Fig. 36.27.</strong> Einstein returns to Planck's theory (<em>Annalen der Physik</em>, 1906). <a href="https://archive.org/details/sim_annalen-der-physik_1906_20/page/n204">Internet Archive</a></figcaption>
</figure>

A year after the paper of 17 March 1905, Albert Einstein sent the *Annalen der Physik* eight pages “on the theory of the production and absorption of light”. They are signed “Bern, März 1906.” and were received on 13 March.[^366-1] The first paragraph looks back. Maxwell's theory together with electron theory, it says, leads to results that contradict the experience of black radiation, and on a way set out there its author was led to the view that light of frequency $\nu$ can be absorbed and emitted “lediglich in Quanten von der Energie $(R/N)\beta\nu$”, solely in quanta of this energy. The relation, the paragraph adds, was developed for the range in which Wien's radiation formula holds.[^366-1] Here $R$ is the gas constant, $N$ the number of molecules in a gram-molecule, and $\beta$ the constant in the exponent of Wien's or Planck's formula; in this book's letters $(R/N)\beta\nu=h\nu$.

The second paragraph reports a change of view about Planck. “Damals schien es mir, als ob die Plancksche Theorie der Strahlung in gewisser Beziehung ein Gegenstück bildete zu meiner Arbeit.” At that time it seemed to me that Planck's theory of radiation was in a certain respect a counterpart to my own work. New considerations showed, the paragraph goes on, that the foundation of Planck's theory differs from the one that Maxwell's theory and electron theory would give, and differs exactly in this: that Planck's theory implicitly makes use of the light quantum hypothesis.[^366-1]

Planck had reached the law (34.242) in December 1900 by counting the ways to share $P$ equal elements $h\nu$ among $N$ resonators, (34.241). The size of the element was laid down there, not derived, and the relation (33.421) between resonator and field was taken from a theory in which the energy of a resonator varies continuously (§34.5).

> **Question.** What does Planck's theory assume about the energy of a resonator?

### Work

#### 1. The result, and its premises

Take $n$ resonators of one frequency $\nu$, and write $\varepsilon=h\nu$ and $U$ for the mean energy of one of them. Let $S$ be their entropy and $T$ the absolute temperature. Then

$$
U=\frac{\varepsilon}{e^{\varepsilon/kT}-1}\tag{36.301}
$$

in the limit of many resonators.

*Premises.* (i) The energy of each resonator is one of $0,\varepsilon,2\varepsilon,\dots$ (ii) At a given total energy, each list of the $n$ energies that adds to that total has the same weight. (iii) The entropy is $k$ times the logarithm of the total weight, up to an additive constant, and $1/T=dS/dH$, where $H=nU$ is the total energy. (iv) $n\to\infty$ with $U$ fixed.

These premises are sufficient for (36.301). Part 5 shows that (i) alone is not, and part 6 asks in what sense (i) is also necessary. With (33.421), $u_\nu=8\pi\nu^2U/c^3$, (36.301) is Planck's law; that relation is a fifth premise, and part 7 turns to it.

#### 2. The arrangement

Section 1 of the paper sets three formulas side by side.[^366-2] The paper's (1) is the law of equal shares, $\varrho_\nu=(R/N)(8\pi\nu^2/L^3)T$, which is (36.1) and which experience contradicts. Its (2) is Planck's formula $\varrho_\nu=\alpha\nu^3/(e^{\beta\nu/T}-1)$. Its (3) is Planck's relation $\bar E_\nu=(L^3/8\pi\nu^2)\varrho_\nu$, which is (33.421) in the letters of §36.1. $L$ is the speed of light and $\bar E_\nu$ the mean energy of a resonator. “Woher kommt es”, the paper asks, that Planck did not arrive at (1) but at (2)?

Since (3) turns a mean energy into a spectrum, the problem is to find $\bar E_\nu$ as a function of $T$, and that is solved if one can calculate the entropy of a large number of equal resonators in dynamical equilibrium that act on one another.[^366-2] The resonators are pictured as ions that oscillate along a line about a position of rest. For the entropy their charge plays no part; they are mass points, and the state of each is fixed by its deviation $x$ and its velocity $\xi=dx/dt$. A few freely moving molecules, in an arbitrarily small number, carry energy from one resonator to another by their collisions. They are left out of the count of the entropy.[^366-3]

The paper notes that the Maxwell–Boltzmann distribution would give $\bar E_\nu$ at once, and with it the invalid formula (1). To come to the way that Planck took, it goes through the entropy.[^366-3]

#### 3. The entropy of the resonators

The tool is a formula from Einstein's own paper of 1903, one of those treated in Chapter 35. For a system with state variables $p_1,\dots,p_n$, energy $H$ and mean energy $\bar H$ at temperature $T$,[^366-3]

$$S=\frac{\bar H}{T}+\frac{R}{N}\lg\int e^{-\frac{N}{RT}H}\,dp_1\dots dp_n .$$

The paper's $\lg$ is the natural logarithm, and $R/N$ is this book's $k$. When the system consists of very many molecular structures, the print says, and in that case alone the formula has a meaning and holds, the integral is carried by states whose energy is very near the mean, and, up to negligible terms,[^366-3]

$$S=\frac{R}{N}\lg\int_H^{H+\Delta H}dp_1\dots dp_n ,$$

where $\Delta H$ is small but large enough that $(R/N)\lg\Delta H$ can be neglected.

For resonators the variables are the pairs $x_\alpha,\xi_\alpha$. The energy of one is $E_\alpha=\tfrac12m\xi_\alpha^2+\tfrac12m\omega^2x_\alpha^2$, a homogeneous quadratic function, with $\omega=2\pi\nu$. The states with energy below $E$ fill an ellipse with the half-axes $\sqrt{2E/m\omega^2}$ and $\sqrt{2E/m}$. Its area is

$$
\int_{E_\alpha\le E}dx_\alpha\,d\xi_\alpha=\frac{2\pi E}{m\omega},\tag{36.302}
$$

linear in $E$. So the area between $E_\alpha$ and $E_\alpha+dE_\alpha$ is a constant times $dE_\alpha$, and the entropy becomes, in the paper's (5) and (5a),[^366-4]

$$S=\frac{R}{N}\lg W,\qquad W=\int_H^{H+\Delta H}dE_1\dots dE_n .$$

Each resonator now appears through its energy alone, and every interval of energy of the same length has the same weight. That weight comes from the area in the plane of $x$ and $\xi$.

#### 4. Continuous energies give equal shares again

“Würde man $S$ nach dieser Formel berechnen, so würde man wieder zu der ungültigen Strahlungsformel (1) gelangen.” Calculating $S$ by this formula would lead back to the invalid formula (1).[^366-4] The paper does not print the calculation. Here is a modern one.

*Proof* (this book's). Let $V_n(H)$ be the volume of the region $E_\alpha\ge0$, $E_1+\dots+E_n\le H$. For $n=1$ it is $H$. If $V_{n-1}(H)=H^{n-1}/(n-1)!$, then

$$V_n(H)=\int_0^H V_{n-1}(H-E)\,dE=\frac{H^n}{n!},$$

so this holds for every $n$. The shell between $H$ and $H+\Delta H$ has the volume

$$
W=\frac{H^{n-1}}{(n-1)!}\,\Delta H\tag{36.303}
$$

to first order in $\Delta H$. Hence $S=(n-1)k\ln H$ plus terms that do not depend on $H$. From $1/T=\partial S/\partial H=(n-1)k/H$,

$$
\begin{gathered}
U=\frac{H}{n}=\frac{n-1}{n}\,kT\\
\longrightarrow\ kT\quad(n\to\infty).
\end{gathered}\tag{36.304}
$$

With (33.421) this is (36.1). ∎

The small deficit, the factor $(n-1)/n$, belongs to the shell formula; the canonical integral, the first formula of part 3 (the print's (4)), gives $\bar H=nkT$ for every $n$.

*From the print's (4) to the shell* (this book's proof for resonators). The print passes from the first formula of part 3 to the second with the words that one easily sees it. For $n$ resonators the two can be compared exactly. In the variables $E_\alpha$, and up to constant factors that are the same in both, the integral in (4) is $(kT)^n$ and $\bar H=nkT$, so

$$\frac{S_{(4)}}{k}=n+n\ln kT .$$

The shell at $H=nkT$ has, by (36.303),

$$
\begin{aligned}
\frac{S_{\rm shell}}{k}&=(n-1)\ln(nkT)\\
&\quad-\ln(n-1)!+\ln\Delta H .
\end{aligned}
$$

Stirling's formula, $\ln m!=m\ln m-m+O(\ln m)$, gives $S_{\rm shell}/k=n+n\ln kT+O(\ln n)$ for fixed $T$ and $\Delta H$. The two entropies differ by a term of order $\ln n$, so per resonator the difference is of order $(\ln n)/n$ and tends to zero. ∎

#### 5. Whole multiples

Then comes the turn.[^366-4]

> “Zur Planckschen Formel aber gelangt man, indem man voraussetzt, daß die Energie $E_\alpha$ eines Resonators nicht jeden beliebigen Wert annehmen kann, sondern nur Werte, welche ganzzahlige Vielfache von $\varepsilon$ sind, wobei $\varepsilon=\frac RN\beta\nu$.”

In this book's translation: but one arrives at Planck's formula by assuming that the energy $E_\alpha$ of a resonator cannot take any value whatever, but only values that are whole multiples of $\varepsilon$, where $\varepsilon=(R/N)\beta\nu$. If one puts $\Delta H=\varepsilon$, the print continues, one sees at once from (5a) that $W$ now becomes, up to a factor without importance, exactly the quantity that Planck called the number of complexions.[^366-4]

One step here needs to be stated. The integral in (5a) is over continuous energies. With energies that can be whole multiples of $\varepsilon$ and nothing else, the integral is replaced by a sum, and each list $(m_1,\dots,m_n)$ of whole numbers with $m_1+\dots+m_n=P$, where $H=P\varepsilon$, is counted once. This is premise (ii). It does not follow from (36.302): the area in the plane of $x$ and $\xi$ gave equal weights to intervals of continuous energy, and nothing in it says what weight a single value has when the values between are removed. Equal weight of the lists is a new premise. Under it,

$$
W=\frac{(n+P-1)!}{P!\,(n-1)!},\tag{36.305}
$$

which is Planck's (34.241). The print's factor “without importance” can be named. If each allowed list is given the volume $\varepsilon^n$ of a cube of side $\varepsilon$, then $W$ is $\varepsilon^n$ times (36.305). The factor does not depend on $H$, so it does not change $dS/dH$. Giving each list that volume is the new rule; it is not what the integral (5a) over the shell computes, which is (36.303).

Planck's talk counted distributions of $P$ equal elements among numbered resonators and took each to be equally probable; here each allowed list of energies has equal weight. The count is the same.

The temperature follows without Stirling's formula. Adding one element changes $\ln W$ by $\ln[(n+P)/(P+1)]$, which is (34.253). As $n\to\infty$ with $P/n=U/\varepsilon$ fixed, this tends to $\ln(1+\varepsilon/U)$. The energy added is $\varepsilon$, so

$$
\frac1T=\frac{k}{\varepsilon}\,\ln\Big(1+\frac{\varepsilon}{U}\Big),\tag{36.306}
$$

and solving for $U$ gives (36.301). ∎

*What one resonator does* (this book's). Under premise (ii) the chance that the first resonator has $j$ elements is the number of lists of the other $n-1$ that hold $P-j$, divided by $W$. The ratio of the chances of $j+1$ and $j$ is $(P-j)/(n+P-j-2)$. Put $\bar m=P/n$. In the limit the ratio is $q=\bar m/(1+\bar m)$, the chance of none is $(n-1)/(n+P-1)\to1-q$, and

$$
\begin{gathered}
p_j=(1-q)\,q^j,\\
q=e^{-\varepsilon/kT}.
\end{gathered}\tag{36.307}
$$

The second equality is (36.301) read for $\bar m=U/\varepsilon$. So equal weights for the lists give one resonator the canonical weights $e^{-j\varepsilon/kT}$ on the values $j\varepsilon$.

For three resonators and four elements there are 15 lists. In 5 of them the first resonator has no element, in 4 it has one, in 3 two, in 2 three, in 1 all four. Three resonators are far from the limit: (36.307) at $\bar m=4/3$ gives the chance of none as $3/7$, against $1/3$.

At a short wavelength the law says that most resonators are at rest. Where $h\nu/kT=5$, $U=0.0339\,kT$, and by (36.307) 99.3 percent of the resonators have no energy; the element is 147 times the mean energy. The paper says the same of the range of Wien's formula: there $\bar E_\nu/\varepsilon=e^{-\beta\nu/T}$, the mean is far smaller than $\varepsilon$, and so “nur wenigen Resonatoren” have an energy different from zero.[^366-5]

*The multiples alone are not enough* (this book's). Keep the values $j\varepsilon$ and give the value $j\varepsilon$ of one resonator the weight $w_j$. In the canonical law the chance of $j$ is proportional to $w_je^{-jx}$, with $x=\varepsilon/kT$. Three choices give

$$
\begin{gathered}
w_j=1:\\
U=\frac{\varepsilon}{e^{x}-1},\\
w_j=j+1:\\
U=\frac{2\varepsilon}{e^{x}-1},\\
w_j=1/j!:\\
U=\varepsilon e^{-x}.
\end{gathered}\tag{36.308}
$$

The second is twice Planck's mean. The third is the mean that leads to Wien's formula. It is the count for elements that carry numbers, with the total divided by the $P!$ orders of the numbers. So two assumptions carry Planck's law: the values are whole multiples, and each value has the same weight.


<figure id="fig36-28" class="fig drawn">
<a href="fig/whole-multiples.svg"><img src="fig/whole-multiples.svg" alt="Two panels, for h nu equal to kT and to 5 kT. A dashed curve falls over all energies; bars stand at whole multiples of one element. The mean at the bars is 0.58 kT above and 0.034 kT below; the classical mean is kT in both." width="600" height="700"></a>
<figcaption><strong>Fig. 36.28.</strong> Modern reconstruction. The weights of one resonator (36.307) at whole multiples of $\varepsilon=h\nu$, beside the continuous exponential of the classical law. Vertical lines mark the two means. </figcaption>
</figure>
#### 6. Sufficient, and in what sense necessary

After the count the paper draws its conclusion: “Wir müssen daher folgenden Satz als der Planckschen Theorie der Strahlung zugrunde liegend ansehen”, we must therefore regard the following sentence as the basis of Planck's theory of radiation.[^366-6]

> “Die Energie eines Elementarresonators kann nur Werte annehmen, die ganzzahlige Vielfache von $(R/N)\beta\nu$ sind; die Energie eines Resonators ändert sich durch Absorption und Emission sprungweise, und zwar um ein ganzzahliges Vielfache von $(R/N)\beta\nu$.”

In this book's translation: the energy of an elementary resonator can take only values that are whole multiples of $(R/N)\beta\nu$; the energy of a resonator changes by absorption and emission in jumps, namely by a whole multiple of $(R/N)\beta\nu$.

The argument before the word “müssen” runs in one direction. It shows that the restriction, with the equal weights, leads to Planck's formula. It does not show that no other assumption leads there. For that one has to say what the other assumptions are allowed to be. The following theorem takes a wide class of assumptions that keep the canonical law.

*Theorem* (modern). Suppose that the states of one resonator have a weight $\mu$, a positive measure on the energies $E\ge E_{\min}$ that does not depend on the temperature; that at temperature $T$ the chance of an energy is proportional to $e^{-E/kT}d\mu(E)$; that $Z(s)=\int e^{-sE}d\mu(E)$ is finite for every $s>0$; and that the mean energy is $E_0+\varepsilon/(e^{\varepsilon s}-1)$, with $s=1/kT$ and a constant $E_0$, for every $s>0$. Then $\mu$ consists of equal weights at the energies $E_0+n\varepsilon$, $n=0,1,2,\dots$, and of nothing else.

*Proof.* For $s>0$ the integral may be differentiated under the sign, because $\mu$ lives on energies bounded below and $Z$ is finite also at $s/2$; the mean energy is $-d\ln Z/ds$. Integrating $-d\ln Z/ds=E_0+\varepsilon/(e^{\varepsilon s}-1)$ gives $\ln Z=-E_0s-\ln(1-e^{-\varepsilon s})+\ln C$ with a constant $C>0$. So

$$
\begin{aligned}
Z(s)&=C\,\frac{e^{-E_0s}}{1-e^{-\varepsilon s}}\\
&=C\sum_{n=0}^\infty e^{-s(E_0+n\varepsilon)} .
\end{aligned}\tag{36.309}
$$

The right side is the transform of the measure $C\sum_n\delta(E-E_0-n\varepsilon)$. It remains to show that two positive measures $\mu_1$, $\mu_2$ on energies bounded below with the same finite transform are equal. Shift the energies so that $E\ge0$, measure them in a fixed unit so that $E$ is a number, and map them by $t=e^{-E}$ into the interval $(0,1]$. Fix $s_0>0$ and let $\lambda_i$ be the image of the finite measure $e^{-s_0E}d\mu_i$. Then for $n=0,1,2,\dots$

$$
\begin{gathered}
\int t^n\,d\lambda_i(t)\\
=Z_i(s_0+n),
\end{gathered}\tag{36.310}
$$

so $\lambda_1$ and $\lambda_2$ give the same integral to every polynomial. Polynomials approximate every continuous function on $[0,1]$ uniformly (Weierstrass), so they give the same integral to every continuous function, and are equal. Hence $\mu_1=\mu_2$. ∎

So, among weights that do not depend on $T$ and are used in the canonical law, the discrete ladder is the one that gives Planck's mean energy at all temperatures. (The temperatures of an interval would suffice, since $Z$ is analytic in $s$; the step is not spelled out here.) The theorem says nothing about theories in which the weight depends on $T$, or in which the canonical law fails. It also needs the whole temperature law, which a finite set of measurements does not give. As a matter of later knowledge, Poincaré took up the question of necessity in 1911; Chapter 39 treats it.

#### 7. The second assumption

The restriction, the paper goes on, involves a second assumption, because it contradicts the theory from which (3) was derived.[^366-7] If the energy of a resonator changes in jumps, the usual theory of electricity cannot be used to find its mean energy in a space of radiation, since that theory knows no distinguished values of the energy. Planck's theory therefore rests on the following:[^366-7]

> “Obwohl die Maxwellsche Theorie auf Elementarresonatoren nicht anwendbar ist, so ist doch die *mittlere* Energie eines in einem Strahlungsraume befindlichen Elementarresonators gleich derjenigen, welche man mittels der Maxwellschen Theorie der Elektrizität berechnet.”

In this book's translation: although Maxwell's theory is not applicable to elementary resonators, the *mean* energy of an elementary resonator in a space of radiation is nevertheless equal to the one that is calculated by means of Maxwell's theory of electricity.

This would be plausible without more, the paper says, if $\varepsilon$ were small against $\bar E_\nu$ in all observed parts of the spectrum, and it is not: in Wien's range the element exceeds the mean energy many times.[^366-5] The balance of the two couplings in §36.1, (36.10), was proved in a model of a resonator whose energy takes all values and obeys an equation of motion. A resonator that jumps has no such equation here. The paper keeps the relation as a postulate. It does not remove the contradiction.

Its verdict is not that Planck's theory is false:[^366-7]

> “Die vorstehenden Überlegungen widerlegen nach meiner Meinung durchaus nicht die Plancksche Theorie der Strahlung; sie scheinen mir vielmehr zu zeigen, daß Hr. Planck in seiner Strahlungstheorie ein neues hypothetisches Element — die Lichtquantenhypothese — in die Physik eingeführt hat.”

In this book's translation: the foregoing considerations do not, in my opinion, at all refute Planck's theory of radiation; they seem to me rather to show that Planck introduced into physics, in this theory of radiation, a new hypothetical element, the hypothesis of light quanta. What the paper means by that word it says on its first page: light of frequency $\nu$ can be absorbed and emitted only in such quanta; for Planck's resonators this is the condition just stated. That definition speaks of absorption and emission. It does not say how light is made up on its way through empty space.

#### 8. A prediction about two metals

Section 2 draws a consequence that can be measured. The metals, ordered by their sensitivity to the photoelectric effect, form Volta's series of contact potentials, the more electropositive the more sensitive.[^366-8] The paper assumes that the forces that make the contact potential sit at the surface between metal and gas, not between metal and metal. If $V_1$ and $V_2$ are the potential differences of two metals against the gas, then in contact the two metals show the Volta difference $V_1-V_2$ between the points of the gas next to them.[^366-9] The formula below writes $V_{12}$ for $V_2-V_1$, the same difference with the opposite sign. To take the unit of negative electricity out of a metal into the gas costs a work equal to $V$.

With the light quantum hypothesis a light can then remove an electron, of charge $\varepsilon$, only if its “Lichtquant” is at least $V\varepsilon$: $V\varepsilon\le(R/N)\beta\nu$, or $V\le(R/A)\beta\nu$, where $A$ is the charge of one gram-molecule of a univalent ion.[^366-10] (On these pages $\varepsilon$ is a charge, not the energy element.) The paper adds an assumption that it calls very plausible: that some of the absorbing electrons can leave as soon as the quantum exceeds $V\varepsilon$. A footnote sets the thermal energy of the electrons aside. Then $V=(R/A)\beta\nu$ with $\nu$ the lowest frequency that acts, and for two metals[^366-11]

$$
\begin{gathered}
V_{12}=\frac{R}{A}\beta\,(\nu_2-\nu_1),\\
V_{12}=4{,}2\cdot10^{-15}\\
\times(\nu_2-\nu_1)\ \text{volt}.
\end{gathered}\tag{36.311}
$$

*Premises.* The forces of the contact potential are at the surface between metal and gas; thermoelectric forces are neglected; an electron takes the energy of one quantum; the lowest active frequency is the one at which the quantum equals the work; the thermal energy of the electrons is neglected.

The paper prints no values of $R$, $\beta$ and $A$ here. With $R=8{.}31\cdot10^7$, this book's value, and $\beta=4{.}866\cdot10^{-11}$ and $A=9{.}6\cdot10^3$ from the paper of 1905, the factor is $4.21\cdot10^{-15}$ volt second, so the print rounds it. A difference of one volt corresponds to a difference of $2.4\cdot10^{14}$ per second between the two thresholds. The present value of $h/e$, a later number, is $4.14\cdot10^{-15}$ volt second, 1.8 percent smaller.

The paper gives no data and makes no test. It states what would follow for the order of the metals, and then: “Es wäre von hohem Interesse zu wissen, ob die Formel auch in quantitativer Beziehung als Ausdruck der Tatsachen zu betrachten ist.” It would be of high interest to know whether the formula is also to be regarded, quantitatively, as an expression of the facts.[^366-11]

### Consequence

The paper of 1906 adds two things to that of 1905. It places the quantum inside Planck's theory, as a condition on the energies of resonators, and it draws from the hypothesis one more measurable relation. It shows the condition, with equal weights, to be sufficient for Planck's law. It leaves standing the contradiction that it names, between that condition and the relation (33.421) by which the resonators are tied to the field. The use of the same mean energy for the vibrations of atoms in a solid belongs to Chapter 38.

A letter of July 1907 shows where Planck then stood. To Einstein, on 6 July 1907, in words known to this book at second hand, Planck wrote:[^366-12]

> “Ich suche die Bedeutung des elementaren Wirkungsquantums nicht im Vakuum, sondern an der Stelle der Absorption u. Emission, und nehme an, dass die Vorgänge im Vakuum durch die Maxwell'schen Gleichungen *genau* dargestellt werden.”

In this book's translation: I look for the meaning of the elementary quantum of action not in the vacuum but at the place of absorption and emission, and assume that the processes in the vacuum are represented exactly by Maxwell's equations. In a second printing the passage goes on: “Wenigstens sehe ich noch keinen zwingenden Grund, von dieser Annahme, die mir einstweilen die einfachste scheint … abzugehen.” At least I see as yet no compelling reason to give up this assumption, which for the time being seems to me the simplest (this book's translation).[^366-12]

The letter and the paper of 1906 agree that a quantum appears at absorption and emission. They differ about the space between: the paper of 1905 had supposed quanta there too, and Planck assumes that Maxwell's equations hold there exactly. Two years later they speak in one room (§36.9). Before that, Lorentz tries the other way: with general mechanics, and without any element, what law must the radiation obey?

## 36.7 Rome, 8 April, to Leiden, 19 July 1908. The only tenable theory

### Situation

<figure id="fig36-29" class="fig gallery">
<a href="img/rome-forum-photochrom.jpg"><img src="img/rome-forum-photochrom.jpg" alt="Rome, where Lorentz spoke in April 1908: the Forum, not the hall of the congress. Photochrom of the 1890s." width="1500" height="1105"></a>
<figcaption><strong>Fig. 36.29.</strong> Rome, where Lorentz spoke in April 1908: the Forum, not the hall of the congress. Photochrom of the 1890s. <a href="https://www.loc.gov/pictures/item/2001700944/">Library of Congress</a></figcaption>
</figure>

On 8 April 1908 Hendrik Antoon Lorentz addressed the Fourth International Congress of Mathematicians in Rome. Lorentz, born at Arnhem on 18 July 1853, had held a chair of theoretical physics at Leiden since 1878.[^367-1] The subject in Rome was the partition of energy between ponderable matter and the ether, as far as it is brought about by the emission and absorption of heat radiation and light. The lecture was printed at Rome in 1908 and, with an added note, in the proceedings of the congress, dated 1909.[^367-2]

The field had two laws. Planck's formula fit the measurements and rested on elements of energy. The law of equal shares, $8\pi kT\lambda^{-4}$, followed from the count of modes, (36.70); it agreed with experiment at long waves only, and gave no finite total. Jeans held that it is nevertheless the true law of equilibrium, and that no experiment on short waves has reached equilibrium (§36.3). Jeans had already applied statistical mechanics to matter and ether together. Matter contains electrons, which emit and absorb, and one might hope that a closer account of them would change the result. Does the law still follow when molecules, electrons and ether are treated as one system, with the electron theory written out?

> **Question.** Does the law of Rayleigh and Jeans follow also from the electron theory in its general form, and what decides against it?


<figure id="fig36-30" class="fig gallery">
<a href="img/lorentz-1898.jpg"><img src="img/lorentz-1898.jpg" alt="Hendrik Antoon Lorentz, from a book of 1898." width="670" height="958"></a>
<figcaption><strong>Fig. 36.30.</strong> Hendrik Antoon Lorentz, from a book of 1898. <a href="https://commons.wikimedia.org/wiki/File:Hendrik_Lorentz_-_Onze_Hoogleeraren_(1898).jpg">Wikimedia Commons</a></figcaption>
</figure>
### Work

#### 1. One system of electrons, matter and ether

Lorentz places a body $M$ in a box with perfectly reflecting walls, filled with ether that also penetrates the body. The box has edges that the print calls $f$, $g$, $h$; here they are $\ell_1,\ell_2,\ell_3$, since $h$ is in use. The coordinates of the whole are of three kinds: those of the uncharged particles, those of the electrons, and those of the field. For the field, the part of the electric displacement that has no sources is expanded in the standing waves of the box, as in (36.65): products $\cos\sin\sin$ with three positive integers $u,v,w$, and two directions of the amplitude for each triple. So each triple carries two coordinates, which the print calls $q_3$ and $q_3'$. The wavelength of the pair is[^367-3]

$$
\lambda=\frac{2}{\sqrt{u^2/\ell_1^2+v^2/\ell_2^2+w^2/\ell_3^2}} .
$$

The electric energy is $U=U_0+\frac1{16}\ell_1\ell_2\ell_3\sum q_3^2$, where $U_0$ does not contain any $q_3$. The kinetic part of the Lagrange function, which includes the magnetic energy, contains a square $\dot q_3^{\,2}$ for each field coordinate, but also products of $\dot q_3$ with the velocities of the electrons. The equations then take Hamilton's form.[^367-4]

The method is that of J. W. Gibbs. Instead of one system one considers many copies of it, spread over the states with a density proportional to $e^{-E/\Theta}$, where $E$ is the energy and $\Theta$ a constant called the modulus. This spread, the *canonical ensemble*, does not change as each copy moves. For a body with very many particles, Lorentz argues, the averages over the ensemble are what one measures on one body.[^367-5]

#### 2. The mean of one squared term

Everything rests on one property of the canonical ensemble. Let a coordinate or momentum $q$ run over all real numbers, and let the energy be $E=aq^2+E'$, where $a>0$ and neither $a$ nor $E'$ contains $q$. Suppose that the integral of $e^{-E/\Theta}$ over all variables is finite. Then the mean of the term is

$$
\overline{aq^2}=\frac\Theta2 .\tag{36.361}
$$

The print states this with the words “on démontre” (one proves). The proof is short; it is this book's step. In the mean, numerator and denominator are integrals over all variables; do the integral over $q$ first. Since $E'$ does not contain $q$, the factor $e^{-E'/\Theta}$ stands outside it. Integration by parts, with the boundary term zero, gives

$$
\begin{aligned}
&\int_{-\infty}^{\infty}aq^2e^{-aq^2/\Theta}dq\\
&\quad=\Bigl[-\frac\Theta2\,qe^{-aq^2/\Theta}\Bigr]_{-\infty}^{\infty}\\
&\qquad+\frac\Theta2\int_{-\infty}^{\infty}e^{-aq^2/\Theta}dq .
\end{aligned}
$$

So the integral over $q$ with the term $aq^2$ is $\Theta/2$ times the integral without it, for every value of the other variables, and the same holds after integrating over them. ∎

Apply this first to a molecule. Each of the three momenta of its center of mass enters the energy in one square, so the mean kinetic energy is $\frac32\Theta$. Lorentz writes that energy as $\alpha T$, with a universal constant $\alpha$, so $\Theta=\frac23\alpha T$. With the Boltzmann constant, $\alpha=\frac32k$ and $\Theta=kT$.

Apply it second to the field. A coordinate $q_3$ stands in the energy only in the one term $\frac1{16}\ell_1\ell_2\ell_3q_3^2$: the coefficients of the products of velocities depend on where the electrons are, not on $q_3$. So the electric energy of each field coordinate has the mean $\Theta/2=\alpha T/3$, whatever the electrons and molecules do.

#### 3. The law

Take the box large compared with the wavelengths in question. The number of triples with wavelength between $\lambda$ and $\lambda+d\lambda$ is $4\pi\ell_1\ell_2\ell_3\lambda^{-4}d\lambda$. With two coordinates each and the mean $\alpha T/3$, the electric energy in this band, per unit volume, is $8\pi\alpha T\,d\lambda/3\lambda^4$. Lorentz then uses that in the ether around the body the magnetic energy is equal to the electric, and doubles:[^367-6]

$$
\begin{gathered}
F(\lambda,T)=\frac{16\pi\alpha T}{3\lambda^4}\\
=\frac{8\pi kT}{\lambda^4}.
\end{gathered}\tag{36.362}
$$

The first form is the print's (16). The second is the law of §36.2. For long waves, Lorentz's own earlier calculation with the free electrons in a thin metal plate had given the same formula (§36.2).[^367-22]

*Premises.* The canonical ensemble describes the single body and its ether. The system can be given Hamilton's form. The box is large compared with the wavelength. The magnetic energy of the free ether equals its electric energy; this step is needed because the magnetic terms mix the velocities of field and electrons, so that (36.361) was applied to the electric terms only.

Lorentz points to a gain. Kirchhoff's function $F$ does not depend on the body, and here one sees why:[^367-7]

> “c'est l'énergie d'agitation des particules constituantes, représentée par $\alpha T$, qui détermine l'intensité du rayonnement dans l'éther.”

In this book's translation: it is the energy of agitation of the constituent particles, represented by $\alpha T$, that fixes the intensity of the radiation in the ether.

#### 4. The gap: infinitely many coordinates

The box has infinitely many field coordinates, and the canonical ensemble is defined for a finite number. Lorentz says so, and replaces the real system by a fictitious one with $n$ coordinates, of which the real one is to be the limit. Constraints imagined in the ether forbid all waves shorter than some length $\lambda_0$, much as a mechanism might stop a string from giving its overtones above a certain one.[^367-8] The passage to the limit is not proved. One can compute what the fictitious systems give as $\lambda_0$ shrinks (this book's statement).

By (36.61), with $\nu=c/\lambda_0$, the number of field modes with wavelength at least $\lambda_0$ in the volume $V$ is $\mathcal N=8\pi V/3\lambda_0^3$, up to terms of lower order. At a fixed temperature their energy is $\mathcal NkT$: it has no limit as $\lambda_0\to0$. Suppose instead that the total energy $E$ is fixed, and, to have a definite case, that each field mode is an oscillator with two squared terms, as in (36.67), and that the matter has its energy in $s$ squared terms. Then by (36.361) every squared term has the same mean, and

$$
\begin{gathered}
kT=\frac{E}{s/2+\mathcal N},\\
\mathcal N=\frac{8\pi V}{3\lambda_0^3}.
\end{gathered}\tag{36.363}
$$

As $\lambda_0\to0$, $kT\to0$. The energy of the waves longer than any fixed $\lambda_1$ is $8\pi VkT/3\lambda_1^3$, and it goes to zero with $kT$, while the energy of the field, $\mathcal NkT$, tends to the whole of $E$. These are limits of the mean values of the finite systems. No ensemble for the infinite system has been defined. Lorentz states the same conclusion in words: beginning with a body of finite energy, the energy would pass entirely into the ether, in excessively short waves, and the part above any fixed wavelength would tend to zero.[^367-9]

Then comes the verdict. When Jeans published the theory, Lorentz writes, the author had hoped that a closer look would show the theorem of equipartition to be inapplicable to the ether, so that the function $F$ would have a true maximum.[^367-10]

> “Les considérations précédentes me semblent prouver qu'il n'en est rien, et qu'on ne pourra échapper aux conclusions de JEANS à moins qu'on ne modifie profondément les hypothèses fondamentales de la théorie.”

In this book's translation: the preceding considerations seem to me to prove that nothing of the kind holds, and that one cannot escape Jeans's conclusions unless one changes the fundamental hypotheses of the theory deeply.

#### 5. The maximum declared illusory

The measured curve has a maximum, and (36.362) has none. Jeans's explanation, Lorentz says, “et c'est bien la seule qu'on puisse donner” (in this book's translation: and it is surely the only one that can be given), is that the maximum was illusory: the experimenters had not made a body that was black for short waves.[^367-11] Kirchhoff's law gives only the ratio of emission to absorption. If a body absorbs short waves weakly, it emits them weakly.

The lecture shows with one example that emission can fall off quickly. Let an electron on a line be repelled from a fixed point by a force inversely proportional to the cube of the distance. Its distance is then $x=\sqrt{a^2+b^2t^2}$ with constants $a,b$, and its acceleration $a^2b^2/x^3$. The radiation of angular frequency $\omega$ (the print writes $n$) is governed by the Fourier component of the acceleration, and Lorentz gives the value toward which the integral tends at large $\omega$:[^367-12]

$$
\begin{gathered}
\int_0^\infty\frac{\cos\omega t\,dt}{(a^2+b^2t^2)^{3/2}}\\
\approx\;\sqrt{\frac{\pi\omega}{2a^3b^3}}\;e^{-\omega a/b}.
\end{gathered}\tag{36.364}
$$

In this book's terms the integral is $\omega K_1(\omega a/b)/ab^2$, where $K_1$ is the modified Bessel function of the second kind; its known form at large argument gives the right side. The exponential has the source met in (36.123): the force is analytic in a strip around the real time axis, here of half width $a/b$, and the Fourier components of such a force fall exponentially. Lorentz presumes that other laws of force behave alike. Then the body of Lummer and Pringsheim might have been black for long waves and have emitted far less than a black body at the shortest ones, and the exchange of energy with the ether at those waves would be extremely slow.[^367-11]

The lecture does not decide. Planck's theory, it says, “est la seule qui nous ait donné une formule conforme aux résultats des expériences” (in this book's translation: is the only one that has given us a formula in agreement with the results of experiment), but it could be adopted only by recasting the fundamental ideas on electromagnetic phenomena. Jeans's theory obliges one to ascribe to a chance, for the moment inexplicable, the agreement of the observations with the laws of Boltzmann and Wien. New measurements might decide.[^367-13]

#### 6. The answer from Breslau

<figure id="fig36-31" class="fig gallery">
<a href="img/breslau-university-photochrom.jpg"><img src="img/breslau-university-photochrom.jpg" alt="The University of Breslau, not its physics institute. Photochrom of the 1890s." width="1500" height="1099"></a>
<figcaption><strong>Fig. 36.31.</strong> The University of Breslau, not its physics institute. Photochrom of the 1890s. <a href="https://www.loc.gov/pictures/item/2002720686/">Library of Congress</a></figcaption>
</figure>

Through Wilhelm Wien the lecture came to the knowledge of Otto Lummer and Ernst Pringsheim in Breslau, whose measurements were in question. They wrote an answer in May. The formula is there called that of Jeans and Lorentz; Rayleigh is not named. The verdict is in one sentence:[^367-14]

> “Wenn man die Jeans-Lorentzsche Formel betrachtet, so sieht man auf den ersten Blick, daß sie zu ganz unmöglichen, nicht nur mit den Resultaten aller Strahlungsbeobachtungen, sondern auch mit der alltäglichen Erfahrung in krassem Widerspruch stehenden Konsequenzen führt.”

In this book's translation: if one looks at the Jeans-Lorentz formula, one sees at first glance that it leads to quite impossible consequences, in crass contradiction not only with the results of all observations of radiation but also with everyday experience.

The everyday experience is the glare of molten steel, against which workers in steelworks wear dark glasses. Steel melts at about 1600 to 1700 degrees absolute, and a black body at that temperature gives at least as much visible light as the steel. The formula is proportional to $T$ at every wavelength. So a black body at 300 degrees, the temperature of a room, would have at least one part in $1700/300$ of that visible brightness; the print says the “6ten Teil”, the sixth part, and the quotient is 5.67. Soot and platinum black would then shine brightly in a dark room. From their own measurement that a black body at 2000 degrees gives about 50 Hefner candles per square centimeter, the authors say that soot and platinum black would have to send out about 7 candles per square centimeter at room temperature. The proportion $50\cdot300/2000$ gives 7.5.[^367-14]

A second argument uses the bolometer. In one of their arrangements the black radiation of room temperature at 15 µ gave a deflection of 11 scale divisions. In the same arrangement, at temperatures not too high, the visible part of the spectrum gave no measurable deflection, although the eye saw a clear brightness. So an eye as sensitive at 15 µ as it is at 0.5 µ would see bright light at 15 µ in the radiation of a room. The formula makes the radiation per unit wavelength at 0.5 µ greater than at 15 µ by the factor $(15/0.5)^4=30^4$, printed as 800 000; the exact power is 810 000.[^367-15]

The last point answers Lorentz's defense, that the authors' black body was not black at short waves. Sunlight sent into it came back to less than one part in a hundred thousand, so its absorption for visible rays is not less than 0.99999. The print gives no uncertainty. How this very small reflection changes with the temperature of the body they call a task that seems hopeless with present means.[^367-15] The soot of this argument is the lampblack of Jeans's letter of 20 May 1905, which had held that a thermopile face of lampblack at 600 °C need not emit red light (§36.3).

#### 7. The test as a proof

The argument of Breslau can be put in four steps.

(a) By (36.362) the black-body function $B(\lambda,T)$ of equal shares is proportional to $T$ at each wavelength.

(b) By Kirchhoff's law a body at temperature $T_0$ emits at each wavelength $A(\lambda,T_0)\,B(\lambda,T_0)$, where $A$ is the fraction of the incident radiation that it absorbs.

(c) So compared with a black body at another temperature $T_1$, its emission $e$ is

$$
\begin{gathered}
\frac{e(\lambda,T_0)}{B(\lambda,T_1)}\\
=A(\lambda,T_0)\,\frac{T_0}{T_1}.
\end{gathered}\tag{36.365}
$$

Only the absorption of the cold body enters. For soot, with $A$ near 1, a body at 300 degrees would emit at each visible wavelength near $300/1700=0.18$ of what a black body emits at 1700.

(d) It does not. A room with soot in it is dark.

*Premises.* Kirchhoff's law holds at the visible wavelengths with the function of equal shares. The absorption $A$ is the one observed with the body cold; that soot absorbs visible light almost wholly is common observation. The measured value 0.99999 belongs to another body, the black body of the Breslau experiments, and serves against Lorentz's defense. The first premise is what an escape of Jeans's kind denies: if matter and ether are not in equilibrium at visible wavelengths, the function of equal shares need not govern what a body emits. So (36.365), taken alone, decides against equal shares in equilibrium. Whether slow exchange can carry the explanation is the next question (part 8).

The size of the gap can be stated with the constants (34.361) and $c=3\cdot10^{10}$ cm/s. At 0.5 µ, $h\nu/kT$ is 97 at 300 degrees and 17.2 at 1700. Planck's formula gives for the ratio of the two black-body values about $e^{-80}$, that is $2\cdot10^{-35}$ (with the constants of today $5\cdot10^{-35}$, as in the figure), where equal shares give 0.18.


<figure id="fig36-32" class="fig drawn">
<a href="fig/two-temperatures.svg"><img src="fig/two-temperatures.svg" alt="Density of radiation per wavelength against wavelength on logarithmic scales, at 300 and 1700 degrees. The dashed lines of equal shares fall straight and lie a fixed factor apart. The solid curves of Planck&#x27;s law follow them at long waves and drop steeply at short waves, the colder one first, before the visible band." width="600" height="625"></a>
<figcaption><strong>Fig. 36.32.</strong> Modern reconstruction with the constants of today. With equal shares a body at 300 degrees would give, at 0.5 µm, 0.18 of the density at 1700 degrees; Planck's law gives about $5\cdot10^{-35}$ (the text finds $2\cdot10^{-35}$ with the constants of (34.361)). </figcaption>
</figure>
#### 8. Leiden, 19 July

<figure id="fig36-33" class="fig gallery">
<a href="img/leiden-townhall-photochrom.jpg"><img src="img/leiden-townhall-photochrom.jpg" alt="Leiden, where Lorentz dated his note of July 1908: the town hall, not the university. Photochrom of the 1890s." width="1500" height="1079"></a>
<figcaption><strong>Fig. 36.33.</strong> Leiden, where Lorentz dated his note of July 1908: the town hall, not the university. Photochrom of the 1890s. <a href="https://www.loc.gov/pictures/item/2001699511/">Library of Congress</a></figcaption>
</figure>

On 17 May Wien had written to Lorentz. “Ich fürchte daher,” Wien wrote, as quoted by the historian A. J. Kox, “dass ein längeres Sträuben und Festhalten an zu einfachen Vorstellungen hemmend auf den Fortschritt der Wissenschaft wirken kann.” (in this book's translation: I fear therefore that a longer resistance and holding to too simple ideas may act as a check on the progress of science.) Lorentz answered on 6 June. As the historian reports the letter, Lorentz there admits the mistake, thanks Wien, and is convinced that the bodies of the experiments are close enough to black to disprove the law of equal shares.[^367-16] The public answer was signed in Leiden on 19 July. It begins:[^367-17]

> “Die Herren Lummer und Pringsheim haben vollkommen recht in den Bemerkungen, zu welchen mein auf dem Mathematikerkongreß in Rom gehaltener Vortrag sie veranlaßt hat; in meiner Besprechung der Jeansschen Strahlungsformel hatte ich übersehen, daß man die Abweichung derselben von der Erfahrung nicht durch die Annahme eines (was die kürzeren Wellen betrifft) sehr langsamen Energieaustausches erklären kann, ohne mit bekannten Tatsachen in Widerspruch zu geraten.”

In this book's translation: Messrs. Lummer and Pringsheim are entirely right in the remarks to which my lecture at the mathematical congress in Rome has led them; in my discussion of Jeans's radiation formula I had overlooked that its deviation from experience cannot be explained by the assumption of a very slow exchange of energy (as regards the shorter waves) without falling into contradiction with known facts.

The next sentence sets a limit: Lorentz had not gone so far as to declare for Jeans against Planck, but had thought it right to abstain. The note thanks Wien, who had pointed out the error by letter. Then it restates the purpose of the lecture, to show that the accepted principles of electron theory lead to Jeans's formula, and draws the conclusion:[^367-17]

> “Jetzt, da es mir klar geworden ist, auf wie beträchtliche Schwierigkeiten man auf diesem Wege stößt, kann ich nur schließen, daß eine Ableitung der Strahlungsgesetze aus der Elektronentheorie schwerlich ohne tiefgehende Änderung ihrer Grundlagen möglich sein wird, und muß ich die Plancksche Theorie als die einzig haltbare betrachten.”

In this book's translation: now that it has become clear to me how considerable are the difficulties met on this path, I can only conclude that a derivation of the radiation laws from electron theory will hardly be possible without a deep change of its foundations, and I must regard Planck's theory as the only tenable one.

What was accepted is stated in the next lines. The exchange of energy between matter and ether must go through Planck's resonators, or similar particles, “die sich aus irgendeinem Grunde der Anwendung der Gibbsschen Sätze entziehen” (in this book's translation: which for some reason withdraw from the application of Gibbs's theorems). A footnote points to the page of Planck's lectures on the finite elementary regions (§36.3). Nothing is said of quanta in the free radiation.[^367-18]

The note says that it speaks “mit großer Reserve” (in this book's translation: with great reserve), and it names a difficulty. Metals contain free electrons, which account well for the absorption of long waves, as the measurements of Hagen and Rubens show, and so also for their emission. Lorentz sees no reason why statistical mechanics should fail for them. But then the resonators would lead to one state of equilibrium and the free electrons to another. One may suppose that for short waves they exchange energy very slowly and the resonators much faster, so that what is observed follows Planck. But left to itself for long enough the system would then still move, however slowly, toward the end state of Jeans. And why the free electrons should fall so far into the background at faster vibrations remained to be explained.[^367-18]

The same correction went into the printed lecture as an added note, and it gives the reason why slow exchange does not help. The body of Lummer and Pringsheim emitted at short waves far less than (36.362) requires. If (36.362) were the law of a black body, then by Kirchhoff's law the absorbing power of their body would have to fall short of unity “à un degré qu'il est impossible d'admettre” (in this book's translation: to a degree that it is impossible to admit); a footnote cites the direct measurements, by which it differs extremely little from unity.[^367-19] The lecture had itself said that weak emission and absorption mean a slow approach to equilibrium.[^367-11] So the slowness needed a weak absorption, and the absorption was measured to be nearly complete. The premise is Kirchhoff's law at those wavelengths.

The note then adds an example. It takes polished silver at 15 °C, which reflects about 90 percent of yellow light, and so absorbs one tenth. Compare its emission $E_1$ with that of a black body at 1200 °C, $E_2$. By (36.362) a black body at 15 °C emits $288/1473$ of $E_2$, so[^367-19]

$$
\begin{gathered}
E_1=\frac1{10}\cdot\frac{288}{1473}\,E_2\\
=\frac{E_2}{51.1}\\
(\text{printed: }E_1=E_2/50).
\end{gathered}\tag{36.366}
$$

A black body at 1200 °C glows brightly, and a fiftieth of that should be visible in the dark. A silver plate at 15 °C is not. Except for very long waves, the note concludes, bodies emit much less light in proportion to their absorption than Jeans's theory requires.


<figure id="fig36-34" class="fig gallery">
<a href="img/physz-1908-p562-lorentz.jpg"><img src="img/physz-1908-p562-lorentz.jpg" alt="Lorentz concedes: only Planck&#x27;s theory is tenable (Physikalische Zeitschrift, 1908)." width="785" height="1097"></a>
<figcaption><strong>Fig. 36.34.</strong> Lorentz concedes: only Planck's theory is tenable (<em>Physikalische Zeitschrift</em>, 1908). <a href="https://ilorentz.org/IL-publications/sources/Lorentz_PZ_1908.pdf">ilorentz.org</a></figcaption>
</figure>
#### 9. The spring of 1909

On 13 April 1909 Einstein wrote to Lorentz, in a letter that the same historian quotes. “Ich muss Ihnen meine Bewunderung ausdrücken über die Schönheit Ihrer Ableitung des Jeans'schen Gesetzes.” (in this book's translation: I must express to you my admiration for the beauty of your derivation of Jeans's law.) The admiration was for a derivation of a law that Einstein did not hold to be true. On 6 May Lorentz wrote to Einstein of being hardly able to join the view that light quanta keep an individuality while they travel, as if one had to do with point-like amounts of energy, or amounts concentrated in very small spaces.[^367-20] Planck's theory, then, was the only tenable one for Lorentz, and the independent quanta of light were not part of it.

### Consequence

General mechanics, applied to electrons, matter and ether together, gives equal shares. The measured spectrum does not follow from it, and the failure cannot be put down to waiting too short a time: the measured absorption of the Breslau body closes that way out, so long as Kirchhoff's law holds. Lorentz's conclusion was that a foundation must change. On 12 April 1909 Lorentz wrote to Wien:[^367-21]

> “Ich zweifle jetzt gar nicht mehr daran, dass man nur mit Planck's Hypothese der Energieelemente (die man übrigens noch in verschiedener Weise auffassen kann) zu der richtigen Strahlungsformel gelangt.”

In this book's translation: I no longer doubt at all that one reaches the correct radiation formula only with Planck's hypothesis of energy elements (which, by the way, can still be understood in different ways). In January a paper from Bern had already asked in print where the change must be made (§36.8).

> **Question.** If only the energy elements give the right formula, where are they: in the resonators that emit and absorb, or in the radiation itself?

## 36.8 Bern, January 1909. Two terms

### Situation

<figure id="fig36-35" class="fig gallery">
<a href="img/physz-1909-p185-einstein.jpg"><img src="img/physz-1909-p185-einstein.jpg" alt="Einstein answers Lorentz, Jeans and Ritz (March 1909)." width="997" height="1500"></a>
<figcaption><strong>Fig. 36.35.</strong> Einstein answers Lorentz, Jeans and Ritz (March 1909). <a href="https://archive.org/details/per_physikalische-zeitschrift_physikalische-zeitschrift_1909-03-15_6/page/n0">Internet Archive</a></figcaption>
</figure>

On 23 January 1909 the *Physikalische Zeitschrift* received a paper from Bern with the title “Zum gegenwärtigen Stand des Strahlungsproblems” (On the present state of the radiation problem). The author was Albert Einstein, and the issue of 15 March printed it. It opens by naming three recent statements of opinion in the same journal, by H. A. Lorentz, J. H. Jeans and W. Ritz, and offers its own, although the author has not reached a final result.[^368-1]

The author then worked at the Patent Office, where the post lasted until October 1909, and had held the right to teach at a university for less than a year. The road to that right had a setback. An application of 17 June 1907 for the right to teach at the University of Bern came without the thesis that the rules asked for, and on 28 October 1907 the faculty put it off until one was handed in. A trial lecture followed on 27 February 1908, and the right to teach was granted on 28 February. In the spring of 1908 J. Laub spent some weeks in Bern, and two joint papers of Einstein and Laub are dated there on 29 April and 7 May.[^368-2]

By January 1909 Lorentz had derived the law of equal shares from very general mechanics in Rome, and in a note in the same journal, dated 19 July 1908, had accepted Planck's formula (§36.7). Jeans held that the formula of equal shares is the true law of equilibrium (§36.3). The paper of 1909 agrees with Lorentz that the present theory leads of necessity to this law, and holds against Jeans that the law does not agree with the facts. It states first that electromagnetic theory and statistical mechanics together give

$$
u_\nu=\frac{8\pi\nu^2}{c^3}\,kT,
$$

which is (36.1), and names it as the law that Jeans and Lorentz had also found. It then states that experience forces a choice: give up the relation between resonator and field, or the equal shares of statistical mechanics, or both. Among the reasons are three questions about daily life. Why do solids give visible light only above a fairly sharp temperature? Why does it not swarm with ultraviolet rays everywhere, if bodies at ordinary temperature make them all the time? How can sensitive photographic plates be kept in their cassettes for a long time?[^368-3]

Planck's formula fits the measurements. So the paper asks a different question from that of 1905. It does not ask which theory gives the formula. It asks what the formula, taken as a fact, says about the radiation itself. The tool is the relation between entropy and probability, used backward.

> **Question.** If Planck's law is exact, how much does the energy in a small part of a space of radiation go up and down, and what kind of radiation fluctuates in that way?

### Work

#### 1. The result

<figure id="fig36-36" class="fig gallery">
<a href="img/physz-1909-p189-einstein.jpg"><img src="img/physz-1909-p189-einstein.jpg" alt="The fluctuation of the energy has two terms (1909, p. 189)." width="1052" height="1500"></a>
<figcaption><strong>Fig. 36.36.</strong> The fluctuation of the energy has two terms (1909, p. 189). <a href="https://archive.org/details/per_physikalische-zeitschrift_physikalische-zeitschrift_1909-03-15_6/page/n4">Internet Archive</a></figcaption>
</figure>

Take a space of volume $V_0$ with diffusely and perfectly reflecting walls, filled with thermal radiation at temperature $T$. Look at a part of volume $V$ that is open to the rest, and only at the radiation with frequencies between $\nu$ and $\nu+d\nu$. Let $E$ be the energy of this radiation inside $V$ at one moment, $\bar E=u_\nu V\,d\nu$ its mean, and $\Delta E=E-\bar E$ the deviation. The result is

$$
\begin{gathered}
\langle(\Delta E)^2\rangle\\
=\Big[h\nu\,u_\nu+\frac{c^3u_\nu^2}{8\pi\nu^2}\Big]V\,d\nu .
\end{gathered}\tag{36.421}
$$

Here $\langle\ \rangle$ is the mean over a long time, $h$ is Planck's constant and $c$ the speed of light.

*Premises.* (i) The spectrum is Planck's law (34.242). (ii) The radiation in $V$ has an entropy of its own, the same function of its energy and volume as for a space in equilibrium, and the entropy of the whole is the sum of this and the entropy of the rest. (iii) The probability of a value of $E$ is proportional to $e^{S/k}$, where $S$ is that total entropy. (iv) $V$ is small against $V_0$. (v) $V$ is large against the cube of the wavelength, and the expansion may stop at the second order. To these the book adds two that the print does not state. First, the deviation is small against the mean energy; a large $V$ alone does not give this, since a part that holds less than one quantum on the average has deviations larger than its mean, however many cubes of the wavelength it contains. Second, the band $d\nu$ is narrow against $\nu$ and wide enough for $V^{1/3}d\nu/c$ to be large, so that the part holds many independent vibrations.

The print writes the result as follows, with $\eta_0$ for $\bar E$, $v$ for the volume of the part and $\overline{\varepsilon^2}$ for the mean square of the deviation:[^368-4]

$$
\overline{\varepsilon^2}=\frac{R}{Nk}\left\{\nu h\,\eta_0+\frac{c^3}{8\pi\nu^2 d\nu}\cdot\frac{\eta_0^2}{v}\right\}.
$$

$R$ is the gas constant and $N$ the number of molecules in a gram-molecule. The paper does not assume at this point that $R/N$ is the $k$ of Planck's formula. It then sets $R/(Nk)=1$ “mit Planck” (with Planck), and the two forms agree.[^368-4]

#### 2. Probability as a share of time

The relation $S=\frac RN\ln W$ was not new. What the paper asks first is what $W$ means. It states that neither Boltzmann nor Planck had given a definition of $W$: they set $W$ equal to a number of complexions. The paper's definition is a share of time. Let a closed system of fixed energy have the distinguishable states $A_1,\ldots,A_l$. Watch it for a very long time $\Theta$, and let $\tau_n$ be the total time spent in $A_n$. Then the limit of $\tau_n/\Theta$ is the probability $W$ of that state.[^368-5]

With this meaning a count of complexions gives $\ln W$ only if the complexions that are counted are equally frequent in time. The paper holds that Planck was not free to choose them. A choice made on the grounds of Planck's own resonator picture would have led to the formula that Jeans defends.[^368-5] A closing note corrects an impression that this part of the paper could give. The book of Planck says that the theory is not finished, and the passage is meant as an attempt to state the principle more sharply, not as an objection to the theory “im eigentlichen Sinne” (in the proper sense).[^368-6]

The same pages state what has to be changed so that Planck's formula follows: keep the relation between resonator and field, and let an oscillator of frequency $\nu$ take only energies that are multiples of $h\nu$. This is the premise of (36.301). The paper refers for it to the author's work of 1906 and 1907.[^368-7]

#### 3. The principle read backward

The new step reverses the usual direction. Up to then one computed $W$ from a theory and then $S$ from $W$. Now:[^368-8]

> “Man kann diese Gleichung aber auch umgekehrt dazu benutzen, um aus den mit Hilfe der Erfahrung ermittelten Entropiewerten $S_\nu$ die statistische Wahrscheinlichkeit der einzelnen Zustände $A_\nu$ eines nach außen abgeschlossenen Systems zu ermitteln.”

In this book's translation: but one can also use this equation the other way, to find from the entropy values $S_\nu$, determined with the help of experience, the statistical probability of the individual states $A_\nu$ of a system closed to the outside. A theory that gives other values for these probabilities, the next sentence says, is evidently to be rejected.

For radiation the entropy follows from the measured spectrum (§33.9). So the measured spectrum fixes how often each value of $E$ occurs, and no model of light enters. For a value of $E$ in a range $dE$ the print writes[^368-8]

$$
dW=\text{const}\cdot e^{S/k}\,dE,\tag{36.422}
$$

with $N/R$ where (36.422) has $1/k$. Premise (iii) is this equation. It takes the range $dE$ as the measure of a state and ignores a factor that changes slowly with $E$.

#### 4. The expansion

Write $S_V(E)$ for the entropy of the band in the part and $S_R(E_0-E)$ for that in the rest, where $E_0$ is the fixed total. Premise (ii) gives $S=S_V+S_R$. Expand in $\Delta E$ about the most probable division. The terms of first order cancel there, which is the statement that the two parts have the same temperature $T$. So

$$
\begin{gathered}
S=\text{const}\\
+\frac12\big(S_V''+S_R''\big)\\
\times(\Delta E)^2+\cdots,
\end{gathered}\tag{36.423}
$$

where a double prime is the second derivative of an entropy with respect to its own energy. Both are negative, because $S''=d(1/T)/dE$ and the temperature rises with the energy.

The rest drops out for a large space. The entropy of equilibrium radiation is proportional to the volume at a given density, so $S''$ is inversely proportional to the volume. Hence $S_R''/S_V''=V/(V_0-V)$, which goes to zero with $V/V_0$. This is this book's way of justifying a step that the paper takes from the premise that the rest is very large.

Cut the series after the second order. Then (36.422) is a normal (Gaussian) distribution of $\Delta E$ with mean zero, and its mean square is

$$
\begin{gathered}
\langle(\Delta E)^2\rangle\\
=-\frac{k}{S_V''+S_R''}\\
\longrightarrow\ -\frac{k}{S_V''}\\
(V/V_0\to0).
\end{gathered}\tag{36.424}
$$

The paper says that stopping at the second order causes an error that is the smaller, the larger the part is against the cube of the wavelength.[^368-9]

On the way to this line the paper's exponent and mean square carry one slip of sign; the result is right.[^368-9]

*The finite space.* If $V$ is not small against $V_0$, keep both terms of (36.424). With $S_R''=S_V''\,V/(V_0-V)$ the mean square is $-k/S_V''$ times the factor $1-V/V_0$ (this book's addition). The factor vanishes for $V=V_0$, as it must: the energy of a closed space does not fluctuate.

#### 5. The second derivative from Planck's law

The paper gives this step in the words “nach einfacher Rechnung” (after a simple calculation).[^368-4] Here it is. Planck's law (34.242), solved for the temperature, is

$$
\begin{gathered}
\frac1T=\frac{k}{h\nu}\\
\times\ln\Big(1+\frac{8\pi h\nu^3}{c^3u_\nu}\Big).
\end{gathered}\tag{36.425}
$$

The entropy of the band has the derivative $1/T$ with respect to its energy $E=u_\nu V\,d\nu$. Differentiate (36.425) once more, with $dE=V\,d\nu\,du_\nu$:

$$
\begin{gathered}
S_V''=-k\,\Big/\\
\Big\{V\,d\nu\,\big[h\nu\,u_\nu\\
+c^3u_\nu^2/8\pi\nu^2\big]\Big\}.
\end{gathered}\tag{36.426}
$$

Indeed the derivative of the logarithm in (36.425) with respect to $u_\nu$ is $-8\pi h\nu^3/\big(u_\nu(c^3u_\nu+8\pi h\nu^3)\big)$. Put (36.426) into (36.424). This gives (36.421). ∎

#### 6. A second route

The mean square of the energy of a body in a heat bath had been known since 1902: it is (35.121), with $\Theta=kT$. In the present letters it reads

$$
\langle(\Delta E)^2\rangle=kT^2\,\frac{\partial\bar E}{\partial T}.\tag{36.427}
$$

The paper of March 1904 had used this formula on radiation (§35.9). Neither derivation of 1909 uses it. This book takes it as a second route. Its premises are those of (35.61): the part with its band is a system in weak contact with a large bath, with its external coordinates fixed. For discrete energies the integrals become sums and the steps of the proof stay. From (34.242),

$$
\frac{\partial u_\nu}{\partial T}=\frac{h\nu\,u_\nu}{kT^2}\Big(1+\frac{c^3u_\nu}{8\pi h\nu^3}\Big).
$$

Multiply by $kT^2V\,d\nu$. The bracket of (36.421) appears.

The two routes are one statement. Since $S''=d(1/T)/dE=-1/(T^2\,\partial E/\partial T)$, equation (36.424) with $V\ll V_0$ is (36.427). They differ in what they call a premise: (35.121) starts from a canonical distribution over states of a mechanical system, and the route of 1909 starts from an entropy and a meaning of probability, with no statement about what the states are.

#### 7. What the two terms are

Each term of (36.421) is the whole result for another spectrum.

*The first term.* For Wien's formula, $u_\nu=(8\pi h\nu^3/c^3)\,e^{-h\nu/kT}$ (33.241), one has $1/T=(k/h\nu)\ln(8\pi h\nu^3/c^3u_\nu)$, and the second derivative gives $\langle(\Delta E)^2\rangle=h\nu\,\bar E$. Now suppose that the radiation consists of separate portions of energy $h\nu$, each of which is found in $V$ with probability $V/V_0$, independently of the others. The number $M$ in $V$ is then binomially distributed, and in the limit $V/V_0\to0$ with a fixed mean $\bar M$ it follows Poisson's law, whose mean square deviation equals $\bar M$. With $E=Mh\nu$,

$$
\begin{gathered}
\langle(\Delta E)^2\rangle=(h\nu)^2\,\bar M\\
=h\nu\,\bar E .
\end{gathered}\tag{36.428}
$$

This is what the paper says of the first term: if it were present alone, it would give such a fluctuation “wie wenn die Strahlung aus voneinander unabhängig beweglichen, punktförmigen Quanten von der Energie $h\nu$ bestünde”, as if the radiation consisted of point-like quanta of energy $h\nu$ that move independently of one another.[^368-10] Independent quanta are sufficient for (36.428). A mean square alone does not fix a distribution. The step is the one that the volume law (36.181) takes by another path, and it has the same range, that of Wien's formula. The paper itself recalls that in 1905 its author had started from that formula, valid only in a limit. The print names the limit as small $\nu/T$; a later page of the same paper has it right, large $\nu/T$.[^368-11]

*The second term.* For the law of equal shares (36.1) one has $1/T=8\pi\nu^2k/(c^3u_\nu)$, and the second derivative gives the second term alone,

$$
\begin{gathered}
\langle(\Delta E)^2\rangle=\frac{c^3u_\nu^2}{8\pi\nu^2}\,V\,d\nu\\
=\frac{\bar E^{\,2}}{Z},\\
Z=\frac{8\pi\nu^2V\,d\nu}{c^3}.
\end{gathered}\tag{36.429}
$$

$Z$ is the number of modes in the band, by (36.61). So the relative mean square is $1/Z$: it depends on the number of independent vibrations and not on their strength. This is the fluctuation of random waves. In a linear theory the field at a place is a sum of many waves, which reinforce and weaken one another by chance. The paper says that the present theory gives only this term. It does not carry out the calculation of the interference, which it calls somewhat complicated, but argues by dimensions.[^368-12]

*The argument by dimensions.* Let $\sigma$ be the energy of radiation per unit volume and unit wavelength, so that $\sigma\,d\lambda=u_\nu\,d\nu$. The paper assumes that the mean square depends only on $\lambda$, $d\lambda$, $\sigma$ and $V$, and that it is proportional to $d\lambda$ and to $V$, because the fluctuations of neighboring bands and of large neighboring volumes are independent and add. Its dimension is energy squared, and $\sigma$ is an energy divided by the fourth power of a length. So

$$
\begin{gathered}
\langle(\Delta E)^2\rangle\\
=\text{number}\times\sigma^2\lambda^4\\
\times V\,d\lambda\\
=\text{number}\times\frac{c^3u_\nu^2}{\nu^2}\\
\times V\,d\nu .
\end{gathered}\tag{36.430}
$$

The second form uses $\lambda=c/\nu$, $d\lambda=c\,d\nu/\nu^2$ (in magnitude) and $\sigma=u_\nu\nu^2/c$. The argument fixes the term up to a number, which the paper puts at the order of 1. The number is $1/8\pi$.[^368-12]

*The second term with its number.* The following proof is this book's, in modern terms. Premises: the field of one mode has an amplitude $x+iy$, where $x$ and $y$ are independent normal variables with mean zero and the same mean square $s^2$; the energy $U$ of the mode is proportional to $x^2+y^2$; different modes are independent; and the band in the part is taken to be $Z=8\pi\nu^2V\,d\nu/c^3$ such modes, as for a cavity of the volume $V$ (a part with open boundaries is not exactly such a set). The normal amplitudes of this premise are those that the classical canonical distribution gives to a vibration with two squares in its energy. Since $\langle x^4\rangle=3s^4$,

$$
\begin{gathered}
\langle(x^2+y^2)^2\rangle\\
-\langle x^2+y^2\rangle^2\\
=8s^4-4s^4\\
=\langle x^2+y^2\rangle^2 .
\end{gathered}\tag{36.431}
$$

So one mode has $\langle(\Delta U)^2\rangle=\bar U^2$. For $Z$ independent modes with the same mean, the mean squares add: $Z\bar U^2=\bar E^{\,2}/Z$. This is (36.429), and the number in (36.430) is $1/8\pi$. ∎


<figure id="fig36-37" class="fig drawn">
<a href="fig/two-terms.svg"><img src="fig/two-terms.svg" alt="Two falling curves on a logarithmic scale against h nu/kT. The second term lies above the first at small values and below it at large values; they cross at ln 2." width="600" height="575"></a>
<figcaption><strong>Fig. 36.37.</strong> Modern reconstruction. For one mode, the two terms of (36.421) are equal when the mode holds one quantum on the average. </figcaption>
</figure>
#### 8. Both terms from the modes

The next proof is modern. It rests on quantum mechanics, which did not exist in 1909.

*Premises.* The field in a cavity of volume $V$, in weak contact with a bath at temperature $T$, is a set of independent modes. A mode of frequency $\nu$ has the energies $nh\nu$, $n=0,1,2,\ldots$, with probabilities proportional to $e^{-nh\nu/kT}$; the energy of the lowest state is left out, since it does not fluctuate. The band holds $Z=8\pi\nu^2V\,d\nu/c^3$ modes by (36.61).

*Proof.* Put $q=e^{-h\nu/kT}$. The probability of $n$ is $(1-q)q^n$. The geometric series and its two derivatives give

$$
\begin{gathered}
\bar n=\frac{q}{1-q},\\
\langle n^2\rangle=\frac{q(1+q)}{(1-q)^2},\\
\langle(\Delta n)^2\rangle=\frac{q}{(1-q)^2}\\
=\bar n+\bar n^2 .
\end{gathered}\tag{36.432}
$$

The modes are independent, so their mean squares add:

$$
\begin{gathered}
\langle(\Delta E)^2\rangle\\
=Z\,(h\nu)^2(\bar n+\bar n^2)\\
=h\nu\,\bar E+\frac{\bar E^{\,2}}{Z},
\end{gathered}\tag{36.433}
$$

with $\bar E=Zh\nu\bar n$. Since $u_\nu=8\pi h\nu^3\bar n/c^3$, this is (36.421). ∎

The proof holds for the modes of a cavity, with no expansion and however few the quanta. It does not hold word for word for a part with sharp boundaries cut out of a larger space: the field in such a part is not a set of independent modes. For that case (36.421) rests on premise (ii), and this book gives no proof beyond it.

Both terms come here from one law of probability for one mode. The fluctuation in (36.432) is not made by two processes, one for $\bar n$ and one for $\bar n^2$.

#### 9. What the sum excludes, and what it does not

The ratio of the first term to the second is

$$
\begin{gathered}
\frac{h\nu\,u_\nu}{c^3u_\nu^2/8\pi\nu^2}\\
=\frac{8\pi h\nu^3}{c^3u_\nu}\\
=e^{h\nu/kT}-1=\frac1{\bar n}.
\end{gathered}\tag{36.434}
$$

The terms are equal where $\bar n=1$, that is $h\nu=kT\ln2$. At 1700 degrees that is a wavelength of 12.4 µm, and at 300 degrees one of 70 µm (this book's figures, with $h/k=4.866\cdot10^{-11}$ and $c=3\cdot10^{10}$ cm/s). For green light of wavelength 0.5 µm at 1700 degrees the first term is $2.87\cdot10^7$ times the second (this book's figure). At a fixed temperature the ratio grows without bound with $\nu$.

A numerical example (this book's). Take $V=1$ mm³, $\nu=6\cdot10^{14}$ per second, a band of one hundredth of $\nu$, and 1700 degrees. The part holds $2.0\cdot10^9$ modes and, on average, 70 quanta. The root mean square of $\Delta E/\bar E$ is 0.12 from the first term and $2.2\cdot10^{-5}$ from the second. A theory that keeps only the second term gives a root mean square smaller by a factor of about 5400. The paper puts the point this way: the first term, which for the visible radiation around us gives a far larger contribution than the second, is not compatible with the present theory.[^368-13]

What is the theory that is excluded? It has two assumptions: the field obeys Maxwell's linear equations, and in equilibrium its amplitudes are distributed as classical statistical mechanics says. With both, (36.431) holds and the first term is absent. The linear equations alone do not exclude it. Here is an example of this book's. Let the energy of each mode be zero with probability $1-p$, and otherwise drawn from an exponential distribution with mean $m$, with $p=2\bar n/(2\bar n+1)$ and $pm=\bar U$. A classical wave can have such intensities. The mean square of the deviation is $2pm^2-\bar U^2=\bar U^2(2/p-1)=\bar U^2+h\nu\,\bar U$, the value of (36.433). Nothing in classical statistical mechanics gives these weights, and they depend on the constant $h$. The example shows only that the linear wave equation can be kept, at least for this mean square, if the weights of the amplitudes are changed. It does not show which premise fails in nature.

The paper's own words on the reach of the argument are careful:[^368-14]

> “Es kann nun zwar nicht behauptet werden, daß die Quantentheorie aus dem Planckschen Strahlungsgesetze als Konsequenz folge, und daß andere Interpretationen ausgeschlossen seien. Man kann aber wohl behaupten, daß die Quantentheorie die einfachste Interpretation der Planckschen Formel liefert.”

In this book's translation: it cannot indeed be claimed that the quantum theory follows from Planck's radiation law as a consequence, and that other interpretations are excluded. But one can well claim that the quantum theory gives the simplest interpretation of Planck's formula.

The paper goes beyond the statement of 1906 about emission and absorption. It is not enough, the same page says, to assume that radiation is emitted and absorbed only in quanta, as a property of matter. The fluctuations of the energy in space and those of the radiation pressure run as if the radiation consisted of quanta of that size.[^368-14] And the argument, the paper adds, would keep its essential worth if Planck's formula should still prove wrong, because the part of it that experience has confirmed well enough, Wien's law at large $\nu/T$, is the part that leads to light quanta.[^368-14]

#### 10. The same bracket again

The paper then treats a mirror that moves in a cavity and finds for the fluctuations of the radiation pressure a formula with the same two terms in its bracket; §36.9 gives that argument and the result, (36.481).

### Consequence

The paper draws its conclusion in one sentence: from the last two arguments it follows, in the author's opinion irrefutably, “daß die Konstitution der Strahlung eine andere sein muß, als wir gegenwärtig meinen” (that the constitution of radiation must be other than we at present think).[^368-15] It does not say what that constitution is.

It does say where to look. The experimental study of the consequences of the theory of light quanta, the paper holds, is one of the most important tasks of the experimental physics of the day: Stokes's rule and its exceptions, the speed of the electrons that light sets free, the number of acts that a given energy of light produces. The last relation, the paper says of its own statement of 1905, “ist leider bisher unbeachtet geblieben” (has unfortunately so far remained unnoticed). The list also names the use that J. Stark had made of light quanta to explain the shape of a spectral line of canal rays.[^368-16]

Then comes an argument of dimensions, taken in a changed form from Jeans. Let the law of radiation be built from the mean energy of a molecule, the speed of light, the frequency and the elementary charge $\varepsilon$. Then, up to pure numbers, $h$ is $\varepsilon^2/c$. The numbers are $h=6\cdot10^{-27}$ and $\varepsilon^2/c=7\cdot10^{-30}$. “Es fehlt ja hier um 3 Dezimalen” (three decimal places are missing here), the paper writes, and supposes that this comes from the unknown pure numbers. It reads the relation as a hint that the change of theory that yields the elementary charge will also yield the quantum structure of radiation.[^368-17]

The equations of that theory are not in the paper. The wave equation is to be replaced by one that is not linear and contains $\varepsilon$, and the author writes: “Es ist mir noch nicht gelungen, ein diesen Bedingungen entsprechendes Gleichungssystem zu finden” (I have not yet succeeded in finding a system of equations that meets these conditions).[^368-18]


<figure id="fig36-38" class="fig gallery">
<a href="img/ritz-1911-frontispiece.jpg"><img src="img/ritz-1911-frontispiece.jpg" alt="Walther Ritz (1878 to 1909), from his collected works." width="971" height="1500"></a>
<figcaption><strong>Fig. 36.38.</strong> Walther Ritz (1878 to 1909), from his collected works. <a href="https://archive.org/details/gesammeltewerkeo00ritzuoft/page/n9">Internet Archive</a></figcaption>
</figure>
The paper also began a dispute on another point. Its first section takes the forms of electrodynamics that use only retarded potentials, those in which a field is computed from the earlier motion of the charges, to be mathematical aids, “im Gegensatz zu Herrn Ritz” (in contrast to Mr Ritz).[^368-19] Ritz answered from Göttingen in a note received on 24 February. It takes up that point and not the quanta. Of the view that the choice between the forms touches only the way of computing, it says: “Diese Ansicht ist durchaus unhaltbar” (this view is wholly untenable). Ritz holds that the retarded forces are the only true solutions and that in them lies the root of irreversibility and of the second law.[^368-20]

The two then signed a short note together, dated Zürich, April 1909, and received on 13 April. It states what each holds. In a finite space, it says, a process can be represented in the retarded form, the advanced form and others; Einstein believes that one can confine the discussion to that case, and Ritz does not. It ends:[^368-21]

> “Ritz betrachtet die Einschränkung auf die Form der retardierten Potentiale als eine der Wurzeln des zweiten Hauptsatzes, während Einstein glaubt, daß die Nichtumkehrbarkeit ausschließlich auf Wahrscheinlichkeitsgründen beruhe.”

In this book's translation: Ritz regards the restriction to the form of the retarded potentials as one of the roots of the second law, while Einstein believes that irreversibility rests exclusively on grounds of probability. The note records the difference and does not remove it. Walther (also written Walter) Ritz, born at Sion in 1878, had studied at the Polytechnic in Zurich, where a biographer places Einstein among the students of the same section, and had qualified as a university teacher at Göttingen early in 1909. Ill for years, Ritz died in the clinic at Göttingen on 7 July 1909, at the age of 31, before the meeting at Salzburg.[^368-22]

In September the author of the paper of January was to speak before the German scientists and physicians at Salzburg. There the mirror stands in place of the volume. What pushes a mirror in a space full of radiation, and does the quantum live in the light or only in the matter?

## 36.9 Salzburg, 21 September 1909. The mirror

### Situation

<figure id="fig36-39" class="fig gallery">
<a href="img/salzburg-photochrom.jpg"><img src="img/salzburg-photochrom.jpg" alt="Salzburg, where Einstein spoke on 21 September 1909. Photochrom of the 1890s." width="1500" height="1102"></a>
<figcaption><strong>Fig. 36.39.</strong> Salzburg, where Einstein spoke on 21 September 1909. Photochrom of the 1890s. <a href="https://www.loc.gov/pictures/item/2002710948/">Library of Congress</a></figcaption>
</figure>

The 81st meeting of German scientists and physicians was held at Salzburg in September 1909. Its program set a third session for Tuesday, 21 September, at 3 in the afternoon, with Voigt of Göttingen in the chair. The first talk of that session, no. 17, was by “A. Einstein (Zürich)”. Its title was *Über die Entwicklung unserer Anschauungen über das Wesen und die Konstitution der Strahlung* (On the development of our views on the nature and constitution of radiation). The *Physikalische Zeitschrift* received the text on 14 October and printed it on 10 November, with the discussion after it.[^369-1] The speaker had been appointed in May to an associate professorship at Zurich, to begin in the middle of October.[^369-2]


<figure id="fig36-40" class="fig gallery">
<a href="img/physz-1909-p817-einstein.jpg"><img src="img/physz-1909-p817-einstein.jpg" alt="The opening of the Salzburg lecture (1909)." width="1206" height="1500"></a>
<figcaption><strong>Fig. 36.40.</strong> The opening of the Salzburg lecture (1909). <a href="https://archive.org/details/per_physikalische-zeitschrift_physikalische-zeitschrift_1909-11-10_22/page/n40">Internet Archive</a></figcaption>
</figure>
The text begins with the ether: the ether hypothesis, it says, must now be regarded as superseded. At once it states where the talk is going. A large group of facts about radiation, it says, shows that light has properties that are far easier to understand from Newton's emission theory than from the wave theory:[^369-3]

> “Deshalb ist es meine Meinung, daß die nächste Phase der Entwicklung der theoretischen Physik uns eine Theorie des Lichtes bringen wird, welche sich als eine Art Verschmelzung von Undulations- und Emissionstheorie des Lichtes auffassen läßt.”

In this book's translation: therefore it is my opinion that the next phase in the development of theoretical physics will bring us a theory of light that can be understood as a kind of fusion of the wave theory and the emission theory of light.

A long part on the ether and on the principle of relativity follows; this book does not take it up. Then the facts come, as questions. Why does it depend on the color of light, and not on its intensity, whether a certain photochemical reaction takes place? Why is the speed of the electrons that light sets free independent of the intensity? A second argument concerns the elementary act. A spherical wave that runs outward from an oscillating ion has no inverse among the elementary processes, while the collisions of molecules do. From X rays and the electrons that they release, the talk concludes: “Der Elementarvorgang der Strahlungsemission scheint gerichtet zu sein” (the elementary process of the emission of radiation appears to be directed).[^369-4]

Then comes Planck's theory. The talk repeats the objection that at a wavelength of 0.5 µm and 1700 degrees the element $h\nu$ is not small against the mean energy of a resonator but very large, so that the complexions that Planck counts leave out almost all distributions of the energy. “Die Plancksche Theorie annehmen heißt nach meiner Meinung geradezu die Grundlagen unserer Strahlungstheorie verwerfen” (to accept Planck's theory means, in my opinion, nothing less than to reject the foundations of our theory of radiation). The theory cannot be refused for that reason, the text adds: its value of the elementary charge, $4{,}69\cdot10^{-10}$, lies between the values found by counting α particles, $4{,}65\cdot10^{-10}$ by Rutherford and Geiger and $4{,}79\cdot10^{-10}$ by Regener.[^369-5] And if a resonator can take only multiples of $h\nu$, it is natural to assume that radiation is emitted and absorbed only in such quanta. This is the light quantum hypothesis. Could Planck's formula be true and yet follow from an assumption that looks less monstrous than Planck's, one that keeps the equations for the propagation of radiation? To answer this, the talk goes the other way round: take the formula as correct and ask what follows about radiation. Of two arguments that the speaker had carried out, only one is sketched, the one that is especially convincing to its author because it is easy to picture.[^369-6]

> **Question.** What pushes a mirror in a space that is full of radiation, and does Planck's quantum live in the light or only in the matter?

### Work

#### 1. The result

<figure id="fig36-41" class="fig gallery">
<a href="img/physz-1909-p824-einstein.jpg"><img src="img/physz-1909-p824-einstein.jpg" alt="The mirror: two terms in the fluctuation of the momentum (p. 824)." width="1091" height="1500"></a>
<figcaption><strong>Fig. 36.41.</strong> The mirror: two terms in the fluctuation of the momentum (p. 824). <a href="https://archive.org/details/per_physikalische-zeitschrift_physikalische-zeitschrift_1909-11-10_22/page/n47">Internet Archive</a></figcaption>
</figure>

A cavity at temperature $T$ holds radiation and a few molecules of an ideal gas. In it is a plate of area $A$ that can move freely, at right angles to its own plane and in no other way. Both faces reflect perfectly in the frequencies from $\nu$ to $\nu+d\nu$ and let all other radiation pass without absorbing it. The radiation gives the plate momentum in irregular amounts. Let $\Delta$ be the momentum that it gives in a time $\tau$, apart from the steady friction that section 2 describes. Then

$$
\begin{gathered}
\langle\Delta^2\rangle=\frac{A\,\tau\,d\nu}{c}\\
\times\Big[h\nu\,u_\nu+\frac{c^3u_\nu^2}{8\pi\nu^2}\Big].
\end{gathered}\tag{36.481}
$$

*Premises.* (i) The radiation that reaches both faces is isotropic and has the spectrum of Planck's law (34.242). (ii) The plate has the mean kinetic energy $kT/2$ of one degree of freedom. (iii) The momentum that the radiation gives after a given instant is uncorrelated with the momentum that the plate has at that instant. (iv) The forces of the gas and of the radiation are independent of each other. (v) The time $\tau$ is long against the time over which the force is correlated, which is at least of the order of $1/d\nu$, and short against the time $m/\Gamma$ in which the friction would stop the plate, $m$ being its mass and $\Gamma$ the coefficient of friction. (vi) The plate is slow, $w\ll c$ for its speed $w$, and large against the square of the wavelength.

The talk prints (36.481) with $\varrho$ for $u_\nu$ and $f$ for $A$, without a derivation.[^369-7] The paper of January prints the same formula for the mirror of its argument, with the steps of the balance and without the calculation of the friction.[^369-8]

#### 2. The balance

The talk explains why there must be fluctuations. When the plate rests, the pressures on its two faces are equal. When it moves, the face that goes ahead reflects more radiation than the other, so there is a resultant force against the motion that grows with the speed. The talk calls it “Strahlungsreibung” (radiation friction). Suppose the radiation did nothing else. The collisions with the gas would keep setting the plate in motion, the friction would keep braking it, and energy would pass from the gas to the radiation without end, until the gas had none left. There would be no equilibrium of temperature. So the radiation pressure cannot be steady. It must fluctuate, and its pushes must on the average make good what the friction takes away.[^369-9]

The balance in the paper of January is this. Let $p=mw$ be the momentum of the plate at a time $t$. At $t+\tau$ it is $p\,(1-\Gamma\tau/m)+\Delta$. In a steady state the mean of its square is the same at the two times:

$$
\begin{gathered}
\Big\langle\Big(p\,\big(1-\tfrac{\Gamma\tau}{m}\big)+\Delta\Big)^2\Big\rangle\\
=\langle p^2\rangle .
\end{gathered}\tag{36.482}
$$

By premise (iii) the cross term is zero. With $a=\Gamma\tau/m$ this gives $\langle\Delta^2\rangle=(2a-a^2)\langle p^2\rangle$. By premise (v), $a$ is small, and $a^2$ is dropped, an error of the relative size $\Gamma\tau/2m$. By premise (ii), $\langle p^2\rangle=mkT$. Hence

$$
\langle\Delta^2\rangle=2\,\Gamma\,\tau\,kT .\tag{36.483}
$$

The mass has dropped out. The gas has its own friction and its own pushes, which satisfy the same relation with its own coefficient; premise (iv) lets the two balances be taken apart.

Here $\Delta$ is a momentum, as in the talk; two slips of wording in the print of January are recorded in the note.[^369-10]

A plate with a mean kinetic energy $kT/2$, in radiation whose own modes do not have equal shares: the two premises do not contradict each other. The plate is one heavy body with one classical coordinate, and premise (ii) is used for it alone.

#### 3. The friction, proved

Neither print derives the friction. The paper of January gives the result and says that it omits the calculation “der Kürze halber” (for brevity):[^369-11]

$$
\begin{gathered}
\Gamma=\frac{3}{2c}\Big[u_\nu-\frac\nu3\,\frac{du_\nu}{d\nu}\Big]\\
\times A\,d\nu .
\end{gathered}\tag{36.484}
$$

The following proof is this book's.

*Premises.* (a) In the frame of the cavity the radiation is isotropic, with the energy $u_\nu$ per unit volume and frequency. (b) Its intensity $I_\nu$, the energy per unit time, area, solid angle and frequency, changes under a change of the frame so that $I_\nu/\nu^3$ is the same for the same wave in both frames. This is a result of the theory of relativity, taken here without proof. (c) The plate reflects perfectly in the band $d\nu$ as seen in its own frame. (d) Terms of the second order in $w/c$ are dropped.

*The radiation seen by the plate.* Let the plate move with the speed $w$ along $x$. Let $\mu$ be the cosine of the angle between the direction in which a ray travels and the $x$ axis, and let primes mark the frame of the plate. A wave of frequency $\nu'$ there has, in the cavity, the frequency $\nu=\nu'(1+\mu'w/c)$ to first order. With $I_\nu=cu_\nu/4\pi$ and premise (b), $I'_{\nu'}=(\nu'/\nu)^3 I_\nu$, that is

$$
\begin{gathered}
I'_{\nu'}(\mu')=\frac{c}{4\pi}\Big[u_{\nu'}\\
+\mu'\frac wc\\
\times\Big(\nu'\frac{du_{\nu'}}{d\nu'}-3u_{\nu'}\Big)\Big].
\end{gathered}\tag{36.485}
$$

*The force.* A ray that carries the energy $dW$ carries the momentum $dW/c$ along its direction. Reflection reverses its component along $x$, so the plate receives $2\mu'\,dW/c$. The energy that reaches a unit area in a unit time from the solid angle $d\Omega$ is $I'|\mu'|\,d\Omega\,d\nu'$. Rays with $\mu'>0$ strike one face and push forward; rays with $\mu'<0$ strike the other and push back. Over both faces together, the whole sphere of directions,

$$
\begin{gathered}
F=A\,d\nu\\
\times\int\frac{2I'_{\nu}(\mu')}{c}\,\mu'|\mu'|\,d\Omega .
\end{gathered}\tag{36.486}
$$

The first term of (36.485) is the same in all directions and gives zero, since $\mu'|\mu'|$ is odd. In the second the integral is $\int\mu'^2|\mu'|\,d\Omega=4\pi\int_0^1\mu^3\,d\mu=\pi$. So

$$
\begin{gathered}
F=-\frac{3w}{2c}\,A\,d\nu\\
\times\Big[u_\nu-\frac\nu3\frac{du_\nu}{d\nu}\Big].
\end{gathered}\tag{36.487}
$$

The force in the frame of the plate and in the frame of the cavity differ only in the second order. Since $F=-\Gamma w$, this is (36.484). ∎

*What the bracket measures.* Write $u_\nu=\nu^3g(\nu)$. Then the bracket is $-\tfrac13\nu^4\,g'(\nu)$. There is friction where $u_\nu/\nu^3$ falls with the frequency. For $u_\nu$ proportional to $\nu^3$ the friction vanishes, and for a spectrum that rises faster the force would push the plate on. Planck's law has $u_\nu/\nu^3$ falling at every frequency.


<figure id="fig36-42" class="fig drawn">
<a href="fig/mirror-faces.svg"><img src="fig/mirror-faces.svg" alt="A plate seen edge on moves to the right. Thin arrows of radiation strike its back face from the left, thick arrows strike its front face from the right. An arrow below, to the left, is the net force." width="600" height="525"></a>
<figcaption><strong>Fig. 36.42.</strong> Modern reconstruction, a schematic of (36.484) for Planck's law: the moving plate takes more momentum on its front face than on its back face. The arrows are not to scale. </figcaption>
</figure>
#### 4. Putting in Planck's law

From (34.242),

$$
\begin{gathered}
u_\nu-\frac\nu3\frac{du_\nu}{d\nu}\\
=\frac{h\nu\,u_\nu}{3kT}\Big(1+\frac{c^3u_\nu}{8\pi h\nu^3}\Big).
\end{gathered}\tag{36.488}
$$

To see it, put $x=h\nu/kT$. Then $\nu\,du_\nu/d\nu=u_\nu\big[3-xe^x/(e^x-1)\big]$, and $e^x/(e^x-1)=1+1/(e^x-1)=1+c^3u_\nu/8\pi h\nu^3$. Insert (36.488) into (36.484) and the result into (36.483). The temperature cancels, and (36.481) follows. ∎

The same steps with Wien's formula (33.241), where $u_\nu-\tfrac\nu3u'_\nu=h\nu u_\nu/3kT$, give the first term alone. With the law of equal shares (36.1), where the bracket of (36.484) is $u_\nu/3$, they give the second term alone. So the first term of (36.481) has the form that Wien's spectrum alone gives, and the second the form that the law of equal shares alone gives. As in (36.421), this does not show that two separate causes act in Planck's radiation.

The bracket in (36.481) is the bracket of the energy fluctuation (36.421). The two derivations are different. The energy formula came from the entropy of a part of a space and a meaning of probability (§36.8). The momentum formula comes from the balance of a moving plate and an electrodynamic friction. Neither uses (35.121). Of the two, the talk prints the momentum formula, and says in one sentence that another argument, on the distribution of the energy in space, gives corresponding results.[^369-12] The formula for the energy is in the paper of January and not in the talk.

#### 5. What the two terms say

The talk reads (36.481) as the paper of January read it. The sum looks as if two independent causes were at work. The wave theory explains the second term: beams of nearly the same direction, frequency and polarization interfere, and their interference must make the pressure fluctuate; a dimensional argument fixes the form of the term. It does not explain the first, and the first is far from small. In the range of Wien's formula it is practically the whole. For 0.5 µm and 1700 degrees, the talk says, it is “etwa $6{,}5\cdot10^7$ mal” (about $6{,}5\cdot10^7$ times) larger than the second.[^369-13]

The number does not follow from the data printed with it. The ratio of the terms is $e^{h\nu/kT}-1$, as in (36.434). With $h/k=4.866\cdot10^{-11}$ s K and $c=3\cdot10^{10}$ cm/s it is $2.87\cdot10^7$; with present-day constants it is $2.2\cdot10^7$. The printed value is about 2.3 times this book's figure. It occurs twice, once as the ratio of $h\nu$ to the mean energy of a resonator. The talk prints no constants, so the page does not decide where the number comes from, and its origin is not known. The conclusion that rests on it, a factor of the order of $10^7$, stands.[^369-13]

What would the plate do under the waves alone? Keep Planck's friction and only the second term. By (36.482) the plate then settles at a mean kinetic energy of $kT/2$ times the second term over the sum, that is, times $e^{-h\nu/kT}$ (this book's computation). For 0.5 µm and 1700 degrees that factor is $3.5\cdot10^{-8}$. In the cavity with the gas, the gas would keep supplying what the friction takes, and energy would drain into the radiation.

The talk then gives the picture that belongs to the first term. If radiation consisted of complexes of very small extent and energy $h\nu$, moving and being reflected independently of one another, “eine Vorstellung, welche die roheste Veranschaulichung der Lichtquantenhypothese darstellt” (a picture that is the crudest illustration of the light quantum hypothesis), the plate would receive pushes such as the first term alone describes. From the formula the talk then concludes, in spaced type, that besides the unevenness of the momentum of the radiation that follows from the wave theory there is another, which at low energy density far exceeds it.[^369-14] For scale, one quantum of 0.5 µm carries the momentum $h\nu/c=1.3\cdot10^{-22}$ g cm/s, and hands twice that to a mirror that it strikes head on (this book's figures).

#### 6. A second proof, without the equal shares of the plate

The proof above rests on premise (ii) and on the friction. The following one computes the pushes themselves, for a plate at rest. It is this book's, and it uses the quantum statistics of §36.8, which came after 1909.

*Premises.* (a) The radiation that falls on a face in the time $\tau$ consists of independent modes of a beam, counted as for a volume: the modes from the solid angle $d\Omega$ at the angle $\theta$ to the normal fill the volume $cA\tau\cos\theta$, and their number is $2\,(\nu^2/c^3)\,d\Omega\,d\nu\,cA\tau\cos\theta$. (b) The number of quanta in a mode has the mean $\bar n$ and the mean square deviation $\bar n+\bar n^2$ of (36.432) for one mode. (c) Each reflected quantum gives the plate the momentum $2h\nu\cos\theta/c$ along the normal. (d) The two faces receive independent radiation. (e) $\tau\gg1/d\nu$ and $A$ is large against the square of the wavelength, so that the edges of the counting do not matter.

*Proof.* The mean pushes on the two faces cancel, and the mean squares of their deviations add. For one face, each mode contributes $(2h\nu\cos\theta/c)^2(\bar n+\bar n^2)$. Integrate over the half sphere, where $\int\cos^3\theta\,d\Omega=\pi/2$, and double for the two faces:

$$
\begin{gathered}
\langle\Delta^2\rangle=2\int\frac{2\nu^2}{c^2}\\
\times A\tau\cos\theta\,d\nu\\
\times\Big(\frac{2h\nu\cos\theta}{c}\Big)^2\\
\times(\bar n+\bar n^2)\,d\Omega\\
=\frac{8\pi h^2\nu^4}{c^4}\\
\times(\bar n+\bar n^2)\,A\,\tau\,d\nu .
\end{gathered}\tag{36.489}
$$

With $u_\nu=8\pi h\nu^3\bar n/c^3$ the right side is that of (36.481). ∎

The result agrees with the balance, though it uses neither the friction nor the energy of the plate. It runs from the radiation to the plate. The argument of 1909 runs the other way, from the plate to the radiation. The next part shows why that direction was questioned.

#### 7. The discussion

<figure id="fig36-43" class="fig gallery">
<a href="img/physz-1909-p825-planck.jpg"><img src="img/physz-1909-p825-planck.jpg" alt="Planck answers: the step is not yet required (p. 825)." width="1114" height="1500"></a>
<figcaption><strong>Fig. 36.43.</strong> Planck answers: the step is not yet required (p. 825). <a href="https://archive.org/details/per_physikalische-zeitschrift_physikalische-zeitschrift_1909-11-10_22/page/n48">Internet Archive</a></figcaption>
</figure>

The discussion is printed in this order: Planck, H. Ziegler, Stark, Rubens, Planck, Stark, Einstein.[^369-15] Lorentz does not appear in it.

Planck first gave the thanks of the assembly and said that most of the talk would meet no contradiction, so that the remarks would keep to the points of difference. The first point was agreement: “Auch ich betone die Notwendigkeit der Einführung von gewissen Quanten” (I too stress the necessity of introducing certain quanta). The theory of radiation could not advance without dividing the energy in some sense into quanta, to be thought of as atoms of action. The question was where to look for them. From the last part of the talk it would follow that free radiation in the vacuum, the light waves themselves, is atomistic, so that Maxwell's equations would have to be given up:[^369-16]

> “Das scheint mir ein Schritt, der in meiner Auffassung noch nicht als notwendig geboten ist.”

In this book's translation: that seems to me a step which, in my view, is not yet required as necessary.

Then came an objection to the argument of the mirror. It concludes from the motion of matter to the fluctuations of the free radiation in the pure vacuum. That conclusion, Planck held, is beyond objection only if the interaction between the two is fully known; if it is not, the bridge is missing that leads from the motion of the mirror to the intensity of the incident radiation. And about that interaction little is known, since emission and absorption are the dark point. The proposal was to place the whole difficulty of the quantum theory there: perhaps a vibrating resonator has not a continuously variable energy but a simple multiple of an elementary quantum, and the processes in the pure vacuum could for the time being still be explained by Maxwell's equations.[^369-16]

In later terms, (36.489) supplies part of what was missing: it follows the pushes from the radiation to the plate. It still assumes what one quantum does to a mirror, premise (c), and takes the statistics of the free field as given. So it answers the objection only in part.

H. Ziegler proposed a model of primordial atoms of matter that move with the speed of light, which would build the bridge that Planck missed. The print gives no reply.[^369-17] Stark granted that Planck saw no reason yet for the consequence that free radiation is concentrated, and said that Stark too had once thought that one could confine oneself to the action of resonators. But one phenomenon, Stark held, led to that consequence and gave reason to take up the question: the radiation of an X-ray tube can act in concentrated form on a single electron at distances up to 10 meters. Rubens, whose work has appeared in Chapter 34, proposed a test: if the view is right, γ rays and X rays should produce scintillations on a fluorescent screen as α and β rays do.[^369-17]

Planck was cautious about X rays and set against Stark's fact another one, interference at path differences of hundreds of thousands of wavelengths: a quantum that interferes with itself would have to extend over hundreds of thousands of wavelengths, and that too is a difficulty. For waves of 0.5 µm, $10^5$ wavelengths are 5 cm (this book's figure). Stark hoped that with more good will toward the quantum hypothesis an explanation would be found, and noted that the experiments on interference were made with very dense radiation; with very thin radiation the phenomena might be different.[^369-18]

The speaker had the last word. One must not assume, the answer ran, that radiation consists of quanta that do not interact; that would make interference impossible to explain. “Ich denke mir ein Quantum als eine Singularität umgeben von einem großen Vektorfeld” (I think of a quantum as a singularity surrounded by a large vector field). Many quanta together would make a field that differs little from the one that the theory of radiation assumes, and the speaker saw no difficulty of principle in the phenomena of interference.[^369-19]

This answer and the independent complexes of section 5 are not the same picture. The talk had called the independent complexes the crudest illustration, and they give the first term only. A theory must give both.

### Consequence

The talk ends without one. As far as its author knew, no mathematical theory had yet been set up that does justice both to the wave structure and to the quantum structure that follows from the first term. The difficulty, the text says, is that the fluctuation properties of radiation, as the formula expresses them, give few formal points of support for building such a theory. Suppose diffraction and interference were still unknown, and one knew only that the pressure fluctuates as the second term says, with $\nu$ a parameter of unknown meaning that fixes the color: who would have imagination enough to build the wave theory of light on that basis?[^369-20]

What the talk offers instead is a picture, which for the present seems to its author the most natural one: fields of light tied to singular points, as electrostatic fields are tied to electrons, each point with a field like a plane wave whose amplitude falls off with the distance. Its author gives the picture no value as long as it does not lead to an exact theory. Its purpose is to show that the two structures that Planck's formula ascribes to radiation need not be regarded as incompatible.[^369-21]

The two speakers who opened and closed the discussion agreed that quanta are needed. Planck put them in the interaction between matter and radiation and kept Maxwell's equations for the vacuum. Einstein held that radiation itself has a structure that those equations do not give. The calculations of this section do not decide between the two. They follow from Planck's law and their stated premises, and the premises about the radiation in a part of a space, or about what a quantum does to a mirror, are the ones on which the two views differ.

The motions of the mirror, in the words of a footnote of January, are “durchaus analog” (entirely analogous) to the Brownian motion of suspended particles.[^369-22] The footnote states the analogy and gives no figure for a mirror. Can such pushes be seen, and can they count the molecules? Chapter 37 goes back to May 1905 and begins with those particles.

## Symbols used in individual sections

A letter can change its meaning from one section to another. Subscripts name a particular value of the quantity. Units are Gaussian (cm, g, s) unless a row says otherwise.

### §36.1

| Symbols | Meaning in this section |
|---|---|
| $d$, $z$ | Sign of a differential; the direction of the component $Z$. |
| $u_\nu$, $\varrho_\nu$, $T$, $c$, $L$, $R$, $N$, $k$ | Density of radiation per volume and unit frequency (erg s/cm³; the print writes $\varrho_\nu$); absolute temperature; speed of light (the print writes $L$); gas constant for one gram-molecule; molecules per gram-molecule; $k=R/N$. |
| $\bar E$, $\bar E_\nu$, $U$, $U_f$ | Mean energy of one linear vibration of a resonator (erg); in the model of part 6 also the mean energy in the field alone, $U_f$. |
| $\nu$, $\nu_m$ | Frequency (1/s); upper end of the range of resonators; in footnote 2 of the print also the index of the Fourier components. |
| $m$, $x$, $v$, $\omega$, $A$, $p$, $q$ | Mass (g), displacement (cm), velocity, $2\pi\nu$ (1/s), amplitude of a free vibration; momentum and coordinate of part 3. |
| $Z$, $\mathsf T$, $A_\nu$, $\alpha_\nu$, $f$, $F_i$, $f_i$ | Footnote 2 of the print: a component of the electric force, a long time (s), amplitudes and phases, probability densities. These $A$ and $\alpha$ are not those of the radiation formula. |
| $\alpha$, $\beta$ | Constants of the formula in the print of 1905 (erg s⁴/cm³ and s degree). |
| $W$, $V$, $g$, $n$, $n'$, $M$ | Part 5: total energy in the closed box (erg, not a probability); volume; number with mean energy of matter $gkT$; molecules per cm³; number of molecules; an arbitrary number. |
| $\gamma_g$, $\gamma_r$, $\Gamma$, $F_g$, $F_r$, $F$, $C$, $D_g$, $D_r$, $D$, $G$, $s$, $t$, $P$ | The model of part 6: damping rates (1/s), forces (dyn), correlation of a force and half its integral, response of the velocity, times, and the power from gas to field (erg/s; not the work of §36.5). |
| $h$ | Planck's constant (erg s). |
| $\sum$ | Sum. |

### §36.2

| Symbols | Meaning in this section |
|---|---|
| $\mathbf B$, $B$, $d$ | Magnetic field; sign of a differential. |
| $\ell$, $l$, $V$ | Side of the cube (cm; the print writes $l$); volume $\ell^3$ (in Jeans's print $V$ is the speed of light). |
| $\mathcal N$, $d\mathcal N$, $\nu$, $d\nu$, $c$ | Number of modes with frequency up to $\nu$; frequency; speed of light. |
| $f$, $a$, $\xi$, $\eta$, $\zeta$, $\lambda$, $e$, $\theta$ | Rayleigh's letters: frequency, speed of the waves, whole numbers, wavelength, kinetic energy of one mode (erg), absolute temperature. |
| $R$ | In parts 3 and 6 a radius in the lattice, a pure number; in part 8 Jeans's $R$ is $k$. |
| $N$ | Part 3: molecules in 1 cm³. |
| $\mathbf E$, $\mathbf B$, $\mathbf u$, $\mathbf a$, $a_i$, $k_i$, $\mathbf k$, $\kappa$, $n_i$, $\mathbf n$, $x$, $y$, $z$ | Electric and magnetic fields; the space pattern of one vibration with its constants; wave numbers (1/cm) and their length $\kappa$; whole numbers; coordinates. |
| $p$, $p_m$, $\omega$, $\omega_m$, $t$, $m$ | Amplitude of one mode, with $\int\mathbf u^2dV=4\pi c^2$; angular frequency (1/s); time; index of a mode. |
| $P(R)$, $Q(R)$, $m_1$, $m_2$ | Counts of positive triples and pairs; the two numbers of a pair. |
| $\Theta$, $u_\lambda$ | Modulus of the canonical ensemble, $kT$; density per unit wavelength (erg/cm⁴). |

### §36.3

| Symbols | Meaning in this section |
|---|---|
| $d$, $i$, $\mu$ | Sign of a differential; the imaginary unit, also an index; $\mu$ in a wavelength is the micrometer. |
| $m$, $x$, $\omega$, $F$, $F_0$, $\tau$, $t$, $s$, $z$ | Model oscillator: mass, displacement, angular frequency, force (dyn) and its size, duration of the force, times, $z=\dot x+i\omega x$. |
| $\mathcal E$, $\sigma$, $\sigma'$, $M(\sigma')$ | Final energy (erg); half width of a strip around the real time axis (s); integral of $\lvert F\rvert$ along the line $\operatorname{Im}t=-\sigma'$. |
| $T_p$, $n$, $f$, $p$ | Period (s); number of periods; Jeans's force between matter and ether and angular frequency. |
| $\lambda$, $l$, $N$, $R$ | Wavelength; side of a cube; molecules; Jeans's constant $R=k$. |
| $E$, $E_0$, $p$, $k$, $A$, $\theta$ | Jeans's letters in (36.125): energy per volume inside and outside, angular frequency, rate of a leak (1/s; not Boltzmann's constant), a constant, a short time. |
| $\varepsilon$, $U$, $x$, $h$, $u$ | Element of energy (erg); mean energy of a resonator; in part 4 $x=h\nu/kT$; Planck's constant; density of radiation as Planck's book writes it. |
| $\sum$, $n$ | Sum over $n$. |

### §36.4

| Symbols | Meaning in this section |
|---|---|
| $v$, $v_0$, $\mu$ | The print's letters for the two volumes; micrometer. |
| $E$, $V_0$, $V$, $S$, $S_0$, $d\nu$, $u_\nu$ | Energy of the radiation in a band; whole volume and part; entropies; width of the band; density. |
| $\varphi$, $\varphi_1$, $\varphi_2$, $\lambda$, $dE$, $\delta u_\nu$ | Entropy of radiation per volume and frequency; in part 4 entropy as a function of a probability; in part 2 a multiplier, not a wavelength. |
| $\alpha$, $\beta$, $a$, $b$ | Constants of Wien's formula in the print; constants of (33.430), with $a=\beta$, $b=h$. |
| $W$, $W_1$, $W_2$, $C$, $K$, $g$, $s$, $t$, $r$, $r'$, $r''$, $x$, $y$, $m$ | Relative probability; constant of Boltzmann's principle; the letters of the proof of (36.187). |
| $n$, $p$, $q$, $x_i$, $A$, $A_i$, $I$, $G$ | Number of points; pressure ($pV=nkT$); in part 7 densities, positions, sets of volume and the letters of the proof. |
| $Z$, $Z_1$, $\bar n$, $q$, $M$, $P$, $j$, $x$, $z$, $m$ | Parts 8 and 9: vibrations in the band and in the part; mean quanta in one vibration; numbers of quanta; a probability; $x=e^{-h\nu/kT}$; variable of a generating function. |
| $g(x)$ | $(1+x)\ln(1+x)-x\ln x$. |
| $\lg$, $\delta$ | The print's logarithm, natural; variation. |

### §36.5

| Symbols | Meaning in this section |
|---|---|
| $\mu$, $\varepsilon$, $v$, $P$ | Mass of the electron; magnitude of its charge; velocity component across the plate; in (36.241) a retarding potential. |
| $X$, $U(X)$, $Y(X)$, $\alpha$ | Potential difference between the plates; charge per second relative to its value at $+\infty$; the same without reflected light; effect of the reflected light. |
| $\nu_1$, $\nu_2$, $\nu_3$, $\nu_4$, $Q$, $n$ | Frequencies of the light; heat (erg); number of quanta. |
| $r$, $\tau$, $t$, $x$ | Rate of arrival of quanta (1/s); holding time (s); variables of the estimate. |
| $L$, $W$, $P$, $K$, $K_{\max}$, $\Pi$ | Energy lost inside the body; work done to leave; least work to leave (erg); kinetic energy outside; stopping potential. |
| $N$, $F$, $E$, $P'$, $R$, $\beta$ | Molecules per gram-molecule; charge of one gram-equivalent $N\varepsilon$ (the print writes $E$); $P'=NP$; gas constant; constant of Wien's formula. |
| $\nu_0$, $\Phi_e$, $\Phi_c$, $V$, $e$ | Threshold frequency; work per electron of the two electrodes; applied voltage; charge of the electron in SI units. |
| $J_a$, $\eta$, $n_e$ | Power delivered (erg/s); fraction of quanta that release an electron; electrons per second. |
| $J$, $A$, $j$ | Work to ionize per gram-equivalent; light absorbed (erg); gram-molecules ionized. |
| $U$, $E$ | In part 1 also the names of the lit plate and the second electrode. |
| $c$, $\lambda$ | Speed of light; wavelength. |

### §36.6

| Symbols | Meaning in this section |
|---|---|
| $n$, $P$, $m_1,\dots,m_n$, $\bar m$, $j$ | Number of equal resonators; number of elements; elements of each; $P/n$; a number of elements. |
| $\varepsilon$, $U$, $H$, $\bar H$, $\Delta H$, $S$, $W$ | Element of energy $h\nu$; mean energy of one resonator; total energy and its mean; width of the shell; entropy; weight (a volume or a number of lists). In part 8 $\varepsilon$ is a charge. |
| $x_\alpha$, $\xi_\alpha$, $\xi$, $x$, $E_\alpha$, $m$, $\omega$, $p_1,\dots,p_n$ | Deviation and velocity of a resonator; its energy; mass; angular frequency; the state variables of the print's formula. |
| $L$, $\varrho_\nu$, $\bar E_\nu$, $\alpha$, $\beta$, $\lg$ | Letters of the print: speed of light, density, mean energy, constants, natural logarithm. |
| $V_n$, $E$, $E_i$, $p_j$, $q$, $x$, $w_j$ | Volume of a region of $n$ energies; an energy; chance of $j$ elements; $q=e^{-\varepsilon/kT}$; in part 5 $x=\varepsilon/kT$; weight of the value $j\varepsilon$. |
| $\mu$, $Z(s)$, $s$, $E_0$, $E_{\min}$, $C$, $\delta$, $\mu_i$, $\lambda_i$, $t$, $s_0$, $Z_i$ | The letters of the theorem: a measure of weights, its transform, $s=1/kT$, constants, a unit mass at a point, image measures, $t=e^{-E}$. |
| $V$, $V_1$, $V_2$, $V_{12}$, $A$, $\nu_1$, $\nu_2$ | Part 8: potential differences of metals against the gas and between them; charge of a gram-molecule of a univalent ion; two threshold frequencies. |
| $\sum$, $\delta$, $d$ | Sum; symbols of integration. |

### §36.7

| Symbols | Meaning in this section |
|---|---|
| $d$ | Sign of a differential. |
| $M$, $\ell_1$, $\ell_2$, $\ell_3$, $f$, $g$, $h$ | Lorentz's body; edges of the box (cm; the print writes $f$, $g$, $h$). |
| $u$, $v$, $w$, $q_3$, $q_3'$, $\lambda$, $U$, $U_0$ | Three whole numbers of a standing wave; its two field coordinates; wavelength; electric energy and the part without field coordinates. |
| $E$, $E'$, $\Theta$, $q$, $a$ | Energy; the part without the chosen variable; modulus of the canonical ensemble (erg); a coordinate or momentum; a positive coefficient. |
| $\alpha$, $F(\lambda,T)$ | Lorentz's constant $3k/2$; energy per volume and unit wavelength (erg/cm⁴). |
| $\lambda_0$, $\lambda_1$, $\mathcal N$, $s$, $n$ | Shortest and a fixed wavelength; number of field modes; squared terms of the matter; number of coordinates. |
| $x$, $a$, $b$, $t$, $\omega$, $n$, $K_1$ | Part 5: distance (cm), constants (cm and cm/s), time, angular frequency (the print writes $n$), modified Bessel function. |
| $B(\lambda,T)$, $A(\lambda,T_0)$, $e(\lambda,T_0)$, $T_0$, $T_1$ | Black-body function of equal shares; absorbed fraction; emission; two temperatures. |
| $E_1$, $E_2$ | Emissive powers of part 8. |

### §36.8

| Symbols | Meaning in this section |
|---|---|
| $i$, $d$ | Index; sign of a differential. |
| $V_0$, $V$, $E$, $\bar E$, $\Delta E$, $E_0$, $\eta_0$, $v$, $\varepsilon$ | Whole volume and part; energy of the band in the part, its mean and deviation; total energy; the print writes $\eta_0$, $v$ and $\varepsilon$ for mean, volume and deviation. |
| $R$, $N$ | Gas constant; molecules per gram-molecule. |
| $S$, $S_V$, $S_R$, $\sigma$, $\Sigma$, $W$, $\Theta$, $\tau_n$, $A_n$, $l$ | Entropies of the whole, the part and the rest; a share of time; a long time of observation (s; in part 6, $\Theta=kT$ as in Chapter 35); time spent in the state $A_n$; number of states. |
| $M$, $\bar M$, $Z$, $n$, $\bar n$, $q$ | Number of quanta in the part; number of modes; quanta in one mode and their mean; $q=e^{-h\nu/kT}$. |
| $\sigma$, $\lambda$, $d\lambda$ | In part 7 the energy per volume and unit wavelength (erg/cm⁴). |
| $x$, $y$, $s$, $U$, $\bar U$, $\Delta U$, $p$, $m$ | Parts of the amplitude of a mode and their mean square; energy of one mode; in part 9 a probability and a mean energy. |
| $\varepsilon$ | In the last part also the elementary charge (electrostatic units). |

### §36.9

| Symbols | Meaning in this section |
|---|---|
| $t$, $d$ | Time; sign of a differential. |
| $A$, $m$, $w$, $p$, $\Delta$, $\tau$, $\Gamma$, $a$ | Area and mass of the plate, its speed, its momentum, momentum received in the time $\tau$, coefficient of friction (g/s), $a=\Gamma\tau/m$. |
| $f$, $\varrho$, $v$, $P$ | Letters of the prints for $A$, $u_\nu$, $w$ and $\Gamma$. |
| $I_\nu$, $\mu$, $d\Omega$, $dW$, $F$, $x$ | Intensity per area, solid angle and frequency; cosine of a ray's direction to the axis; solid angle; energy of a ray; force; the axis of motion. |
| $g(\nu)$, $x$ | $u_\nu/\nu^3$; $x=h\nu/kT$. |
| $\theta$, $\bar n$, $E$, $\bar E$ | Angle to the normal; mean quanta in one mode; mean energy of a resonator. |
| $C$ | A constant in Problem 36.9. |

### Problems and solutions

| Symbols | Meaning |
|---|---|
| Problems | The letters of the section that each problem names; also $n_1$, $n_2$, $n_3$, $i$, $F_0$, $\tau$, $m$, $\omega$, $t$, $C$, $\bar m$. |

## Not found

- **The number $6.5\cdot10^7$.** The Salzburg text prints it twice. It does not follow from the data printed with it, and its origin is not known.
- **The wavelength 1.9·10⁻⁵ cm.** Einstein's §9 gives this wavelength for air as Lenard's. The page of Lenard with the number was not traced.
- **Historians.** The works of M. J. Klein, T. S. Kuhn, O. Darrigol and J. Stachel on these years were not opened. H. Weyl's two papers of 1912 are known from catalog records only.
- **Letters.** The letters of Lenard and Einstein, of Planck to Einstein, and of Lorentz, Wien and Einstein in 1908 and 1909 are read in the works of others. Their manuscripts and the edition of Einstein's papers were not seen; Lorentz's answer to Wien of 6 June 1908 was not opened.
- **Other printings.** The Rome printing of 1908 and the corrected printings of Lorentz's Rome lecture, and Stark's book of 1902 that Einstein cites, were not opened. Nor were Lorentz's earlier paper on the emission of a metal plate and Jeans's paper of 1901 (*Phil. Trans.* 196).
- **Wien's work in Einstein's §3.** The page calls it a famous work and gives no title.
- **Editing of the discussion.** The print of the Salzburg discussion does not say who edited the remarks.
- **The friction of the mirror.** Neither print of 1909 gives a derivation; the one in §36.9 is this book's.

## Problems

Each problem states its data and assumptions. Where a problem takes a formula from a section, it says so. Numbers that are not from a section are set for the exercises; they are not measurements and are not claims about the past.

**Problem 36.1. A printed exponent (§36.1).** A paper prints $N=6.17\cdot10^{23}$, $\alpha=6.10\cdot10^{-56}$ and $\beta=4.866\cdot10^{-11}$. By (36.13), $N=(\beta/\alpha)\,8\pi R/c^3$. Take $R=8.31\cdot10^{7}$ erg per degree and $c=3\cdot10^{10}$ cm/s. Find $\alpha$ from $N$, $\beta$, $R$ and $c$. Which exponent of $\alpha$ agrees with the printed $N$, and what value of $N$ does the printed exponent give?

**Problem 36.2. Counting modes (§36.2).** In a cube of side $\ell$ with conducting walls, a triple of whole numbers $n_1,n_2,n_3\ge0$ gives vibrations of the frequency (36.66), $\nu=(c/2\ell)\sqrt{n_1^2+n_2^2+n_3^2}$. A triple with all three numbers positive carries two vibrations, a triple with exactly one zero carries one, and a triple with two or three zeros carries none. Count the vibrations with $2\ell\nu/c\le3$ and compare with $\pi R^3/3$ for $R=3$.

**Problem 36.3. A push with a jump (§36.3).** An oscillator of mass $m$ and angular frequency $\omega$ is at rest before a given force $F(t)$ acts. After the force has died away its energy is $\lvert\int F(t)\,e^{-i\omega t}dt\rvert^2/2m$ (36.121). Find the energy for $F=F_0e^{-t/\tau}$ for $t>0$ and $F=0$ before. For the smooth force $F_0/(1+t^2/\tau^2)$ the energy is (36.122). Compare the two at $\omega\tau=10$.

**Problem 36.4. All in one half (§36.4).** Radiation of one frequency in the range of Wien's formula has the energy $E=10\,h\nu$ in the volume $V_0$. By (36.189), the probability that all of it is in the part $V$ at a moment picked at random is $(V/V_0)^{E/h\nu}$. (a) Find it for one half of $V_0$. (b) For which $V$ is it $e^{-1}$? (c) At a fixed energy and band, the mean number $\bar n$ of quanta in one vibration of the field is inversely proportional to the volume, and Wien's range requires $\bar n$ small against 1. With $\bar n=0.001$ in $V_0$, may (36.189) be used for $V=V_0/10{,}000$?

**Problem 36.5. Light on a metal (§36.5).** Light of wavelength 0.29 µm falls on a metal from which the least work to take an electron is 2 electron volts. Use (36.251), $\Pi F=R\beta\nu-P'$, where $\Pi\cdot10^{-8}$ is the stopping potential in volts and $P'$ the least work for one gram-equivalent, so that $(P'/F)\cdot10^{-8}=2$ volts. Take $R=8.31\cdot10^{7}$, $\beta=4.866\cdot10^{-11}$, $F=9.6\cdot10^{3}$ and $c=3\cdot10^{10}$ cm/s. (a) Find the stopping potential. (b) Find the threshold frequency and wavelength. (c) Assume that each quantum releases an electron with a probability that does not depend on the intensity, and that no electron takes two quanta. The intensity is doubled. What changes?

**Problem 36.6. Three resonators (§36.6).** Three resonators hold four elements of energy. Each list of the three numbers of elements that adds to four has the same weight, and there are $(n+P-1)!/(P!\,(n-1)!)$ lists for $n$ resonators and $P$ elements (36.305). Find the number of lists and the share of them in which the first resonator has no element. Compare with the law for many resonators, (36.307), $p_j=(1-q)q^j$ with $q=\bar m/(1+\bar m)$ and $\bar m=P/n$.

**Problem 36.7. A silver plate (§36.7).** Polished silver absorbs one tenth of yellow light. Suppose the law of equal shares (36.1), so that the black-body density at a fixed frequency is proportional to the absolute temperature, and Kirchhoff's law, by which a body emits the absorbed fraction times the black-body value at its temperature. What fraction of the yellow light of a black body at 1200 °C does a silver plate at 15 °C send out? What would the fraction be for soot, taken to absorb all the light?

**Problem 36.8. Equal terms (§36.8).** In (36.421) the terms in the bracket are $h\nu\,u_\nu$ and $c^3u_\nu^2/8\pi\nu^2$. Planck's law is $u_\nu=8\pi h\nu^3\bar n/c^3$ with $\bar n=1/(e^{h\nu/kT}-1)$. Show that the two terms are equal when $\bar n=1$, and find the wavelength at which this happens at 1700 degrees absolute, with $h/k=4.866\cdot10^{-11}$ s degree and $c=3\cdot10^{10}$ cm/s.

**Problem 36.9. A spectrum without friction (§36.9).** A plate that reflects in a narrow band moves slowly through isotropic radiation. The friction is (36.484), $\Gamma=(3/2c)\,[u_\nu-(\nu/3)\,du_\nu/d\nu]\,A\,d\nu$, and the proof of it takes as a premise that $I_\nu/\nu^3$ is the same for the same wave in the two frames, with $I_\nu=cu_\nu/4\pi$. Show that $u_\nu=C\nu^3$ gives no friction, for a constant $C$, and explain why.

## Solutions

**Solution 36.1.** From (36.13), $\alpha=8\pi R\beta/(Nc^3)$. The numerator is $8\pi\times8.31\cdot10^{7}\times4.866\cdot10^{-11}=0.10163$, and the denominator is $6.17\cdot10^{23}\times2.7\cdot10^{31}=1.666\cdot10^{55}$. So $\alpha=6.10\cdot10^{-57}$. The digits are the printed ones and the exponent is $-57$. With the exponent $-56$, (36.13) gives $N=6.17\cdot10^{22}$, one tenth of the printed number.

**Solution 36.2.** With all numbers positive and $n_1^2+n_2^2+n_3^2\le9$ there are $(1,1,1)$, the three orders of $(1,1,2)$ and the three orders of $(1,2,2)$: seven triples, 14 vibrations. With exactly one zero the other two numbers have $m_1^2+m_2^2\le9$: $(1,1)$, $(1,2)$, $(2,1)$, $(2,2)$, four pairs with three places for the zero, so 12 vibrations. The total is 26, against $\pi\cdot27/3=28.3$.

**Solution 36.3.** The integral is $F_0\int_0^\infty e^{-t/\tau-i\omega t}dt=F_0\tau/(1+i\omega\tau)$. So the energy is $F_0^2\tau^2/2m(1+\omega^2\tau^2)$. At $\omega\tau=10$ the factor that multiplies $F_0^2\tau^2/2m$ is $1/101=9.9\cdot10^{-3}$. For the smooth force it is $\pi^2e^{-20}=2.03\cdot10^{-8}$. The smooth force gives $2.05\cdot10^{-6}$ of the energy of the force with a jump.

**Solution 36.4.** (a) $(1/2)^{10}=1/1024$. (b) $(V/V_0)^{10}=e^{-1}$, so $V=e^{-1/10}\,V_0=0.905\,V_0$. (c) No. In that part $\bar n=0.001\times10{,}000=10$, which is outside Wien's range.

**Solution 36.5.** (a) $\nu=c/\lambda=3\cdot10^{10}/2.9\cdot10^{-5}=1.0345\cdot10^{15}$ per second. Then $(R\beta\nu/F)\cdot10^{-8}=4.36$ volts, and the stopping potential is $4.36-2=2.36$ volts. (b) The slope is $(R\beta/F)\cdot10^{-8}=4.21\cdot10^{-15}$ volt second, so $\nu_0=2/4.21\cdot10^{-15}=4.75\cdot10^{14}$ per second and $\lambda_0=c/\nu_0=0.632$ µm. (c) Twice as many electrons leave in each second, and the stopping potential stays 2.36 volts.

**Solution 36.6.** $W=6!/(4!\,2!)=15$. If the first resonator has none, the other two share four elements in 5 ways, so the share is $5/15=1/3$. Here $\bar m=4/3$ and $q=4/7$, so the law for many resonators gives $1-q=3/7$. The difference comes from the small number of resonators: the exact share is $(n-1)/(n+P-1)=2/6$, and it tends to $1/(1+\bar m)$ as $n$ grows with $P/n$ fixed.

**Solution 36.7.** The temperatures are 288 and 1473 degrees absolute. For silver the fraction is $(1/10)\times(288/1473)=0.0196=1/51.1$; the print has a fiftieth. For soot it is $288/1473=1/5.11$. Neither body is seen to glow in a dark room.

**Solution 36.8.** The ratio of the first term to the second is $8\pi h\nu^3/(c^3u_\nu)=1/\bar n$, which is 1 when $\bar n=1$. Then $e^{h\nu/kT}=2$, so $\nu=(kT/h)\ln2=1700\times0.6931/4.866\cdot10^{-11}=2.42\cdot10^{13}$ per second, and the wavelength is $c/\nu=1.24\cdot10^{-3}$ cm, or 12.4 µm.

**Solution 36.9.** Here $du_\nu/d\nu=3C\nu^2$, so $u_\nu-(\nu/3)\,du_\nu/d\nu=0$ and $\Gamma=0$. The reason is that $I_\nu/\nu^3=cC/4\pi$ does not depend on the frequency or the direction. It then has the same value in the frame of the plate for every direction, so the plate sees isotropic radiation and the two faces receive equal pushes. Such a spectrum cannot hold at all frequencies for thermal radiation, since its total energy is infinite.

[^360-1]: Type D. A. Einstein, “Über einen die Erzeugung und Verwandlung des Lichtes betreffenden heuristischen Gesichtspunkt”, [*Annalen der Physik* (4) 17](https://archive.org/details/sim_annalen-der-physik_1905_17_1), 1905, p. 132; signed “Bern, den 17. März 1905”, received 18 March, p. 148; issued 9 June 1905.
[^360-2]: Type D. Lord Rayleigh, “The Dynamical Theory of Gases and of Radiation”, [*Nature* 72](https://archive.org/details/sim_nature-uk_1905-05-18_72_1855), 18 May 1905, pp. 54–55; dated “May 6.”, p. 55.

[^361-1]: Type D. A. Einstein, “Über einen die Erzeugung und Verwandlung des Lichtes betreffenden heuristischen Gesichtspunkt”, [*Annalen der Physik* (4) 17](https://archive.org/details/sim_annalen-der-physik_1905_17_1), 1905, pp. 132–148; “Bern, den 17. März 1905.” and “(Eingegangen 18. März 1905.)” on p. 148; the number is dated as issued on 9 June 1905.
[^361-2]: Type R. A. Einstein, “Erinnerungen – Souvenirs”, *Schweizerische Hochschulzeitung*, centenary number of the Polytechnic, 1955, pp. 147–148; read on page images of the ETH-Bibliothek, Zurich. The post began in 1902.
[^361-3]: Type D. Einstein 1905 (note 361-1), heading of § 1, [p. 133](https://archive.org/details/sim_annalen-der-physik_1905_17_1/page/n144).
[^361-4]: Type D. Einstein 1905, [p. 133](https://archive.org/details/sim_annalen-der-physik_1905_17_1/page/n144).
[^361-5]: Type D. Einstein 1905, [p. 134](https://archive.org/details/sim_annalen-der-physik_1905_17_1/page/n145).
[^361-6]: Type D. Einstein 1905, p. 133, footnote 1: “Diese Annahme ist gleichbedeutend mit der Voraussetzung, daß die mittleren kinetischen Energien von Gasmolekülen und Elektronen bei Temperaturgleichgewicht einander gleich seien.” The mention of Drude is in the same note.
[^361-7]: Type D. Einstein 1905, p. 134. The print's words for $N$ are “die Anzahl der „wirklichen Moleküle“ in einem Grammäquivalent”; this chapter says gram-molecule.
[^361-8]: Type D. Einstein 1905, [pp. 134–135](https://archive.org/details/sim_annalen-der-physik_1905_17_1/page/n146).
[^361-9]: Type D. Einstein 1905, [p. 135](https://archive.org/details/sim_annalen-der-physik_1905_17_1/page/n146), with footnote 1: “M. Planck, Ann. d. Phys. 1. p. 99. 1900.”
[^361-10]: Type D. Einstein 1905, p. 135, footnote 2.
[^361-11]: Type D. Einstein 1905, [p. 136](https://archive.org/details/sim_annalen-der-physik_1905_17_1/page/n147). The displayed equalities are the print's.
[^361-12]: Type D. Einstein 1905, p. 136, opening of § 2, “Über die Plancksche Bestimmung der Elementarquanta”.
[^361-13]: Type D. Einstein 1905, p. 136: “Die allen bisherigen Erfahrungen genügende Plancksche Formel”, with footnote 1: “M. Planck, Ann. d. Phys. 4. p. 561. 1901.” Numbers as printed, including the exponent $-56$.
[^361-14]: Type D. Einstein 1905, [p. 137](https://archive.org/details/sim_annalen-der-physik_1905_17_1/page/n148).
[^361-15]: Type D. Einstein 1905, p. 137.
[^361-16]: Type D. Einstein 1905, pp. 132–148, where neither name occurs; for the dates of the letters see §36.2.
[^361-17]: Type D. Lord Rayleigh, “The Dynamical Theory of Gases and of Radiation”, [*Nature* 72](https://archive.org/details/sim_nature-uk_1905-05-18_72_1855), 18 May 1905, pp. 54–55; dated “May 6.”, p. 55.
[^361-18]: Type H. J. D. Norton, “Atoms, entropy, quanta: Einstein's miraculous argument of 1905”, *Studies in History and Philosophy of Modern Physics* 37, 2006, pp. 71–100, at pp. 72–73; [the author's copy of the published text](https://sites.pitt.edu/~jdnorton/papers/miraculous.pdf), read in the text layer of the file and paraphrased here.



[^362-1]: Type D. Lord Rayleigh, “The Dynamical Theory of Gases”, [*Nature* 71](https://archive.org/details/sim_nature-uk_1905-04-13_71_1850), 13 April 1905, p. 559; the footnote cites “Remarks upon the Law of Complete Radiation”, *Phil. Mag.* 49, 1900, p. 539.
[^362-2]: Type H. J. J. O'Connor and E. F. Robertson, [“James Hopwood Jeans”](https://mathshistory.st-andrews.ac.uk/Biographies/Jeans/), MacTutor History of Mathematics.
[^362-3]: Type D. J. H. Jeans, “The Dynamical Theory of Gases”, [*Nature* 71](https://archive.org/details/sim_nature-uk_1905-04-27_71_1852), 27 April 1905, p. 607.
[^362-4]: Type D. Lord Rayleigh, “The Dynamical Theory of Gases and of Radiation”, [*Nature* 72](https://archive.org/details/sim_nature-uk_1905-05-18_72_1855), 18 May 1905, pp. 54–55; dated “May 6.” at the end, p. 55. The quotations are on p. 54.
[^362-5]: Type D. The same letter, p. 54, expressions (1) to (5).
[^362-6]: Type D. The same letter, pp. 54–55, expressions (6) to (9).
[^362-7]: Type D. The same letter, p. 55, expressions (10) to (15) and the text after them.
[^362-8]: Type D. The same letter, p. 55.
[^362-9]: Type D. H. Weyl, 1912, two papers on the frequencies of a cavity, known here from catalog records only (*Mathematische Annalen* 71, p. 441; *Journal für die reine und angewandte Mathematik* 141, p. 163); not opened.
[^362-10]: Type D. J. H. Jeans, “The Dynamical Theory of Gases and of Radiation”, [*Nature* 72](https://archive.org/details/sim_nature-uk_1905-06-01_72_1857), 1 June 1905, pp. 101–102; dated “May 20.”
[^362-11]: Type D. J. H. Jeans, “On the Partition of Energy between Matter and Æther”, [*Philosophical Magazine* (6) 10](https://archive.org/details/londonedinburghd610190lon), July 1905, pp. 91–98: the footnote on p. 91, the count in the main text on p. 96, the postscript on pp. 97–98.
[^362-12]: Type D. Lord Rayleigh, “The Constant of Radiation as Calculated from Molecular Data”, [*Nature* 72](https://archive.org/details/sim_nature-uk_1905-07-13_72_1863), 13 July 1905, pp. 243–244; dated “Terling Place, Witham, July 7.”
[^362-13]: Type R. H. A. Lorentz, “Le partage de l'énergie entre la matière pondérable et l'éther”, [*Atti del IV Congresso internazionale dei matematici*](https://www.mathunion.org/fileadmin/ICM/Proceedings/ICM1908.1/ICM1908.1.ocr.pdf) (Rome, 1909), vol. 1, p. 161: “il y a déjà quelques années”, and “En me bornant à de grandes longueurs d'onde, j'ai trouvé une formule identique à celle que nous venons de déduire au moyen de la méthode de GIBBS” (in this book's translation: confining myself to long wavelengths, I found a formula identical with the one that we have just derived by the method of Gibbs). The earlier paper was not opened.



[^363-1]: Type D. J. H. Jeans, “The Dynamical Theory of Gases”, [*Nature* 71](https://archive.org/details/sim_nature-uk_1905-04-27_71_1852), 27 April 1905, p. 607.
[^363-2]: Type D. J. H. Jeans, “On the Application of Statistical Mechanics to the General Dynamics of Matter and Ether”, [*Proceedings of the Royal Society of London* A 76](https://archive.org/details/philtrans05123316), 1905, pp. 296–311, received 19 May, read 8 June; the principle is on p. 305, with a footnote to *The Dynamical Theory of Gases*, chapter 9. An abstract is in *Nature* 72, 13 July 1905, pp. 261–262.
[^363-3]: Type D. J. H. Jeans, “The Dynamical Theory of Gases and of Radiation”, [*Nature* 72](https://archive.org/details/sim_nature-uk_1905-06-01_72_1857), 1 June 1905, pp. 101–102; dated “May 20.”
[^363-4]: Type D. J. H. Jeans, “On the Partition of Energy between Matter and Æther”, [*Philosophical Magazine* (6) 10](https://archive.org/details/londonedinburghd610190lon), July 1905: the duration of a collision and the estimate, p. 96; the three stages, p. 97; the constant $R$, p. 97. The main text was written in March (footnote, p. 91). The quotation of Jeans's paper of 1901 (*Philosophical Transactions* 196, p. 397; not opened) is given on p. 91.
[^363-5]: Type D. Lord Rayleigh, “The Dynamical Theory of Gases and of Radiation”, [*Nature* 72](https://archive.org/details/sim_nature-uk_1905-05-18_72_1855), 18 May 1905, p. 55.
[^363-6]: Type D. Jeans, *Proceedings* A 76, p. 306, section 15.
[^363-7]: Type D. The same paper, p. 306, section 14.
[^363-8]: Type D. J. H. Jeans, “On the Laws of Radiation”, [*Proceedings of the Royal Society of London* A 76](https://archive.org/details/philtrans08875708), 1905, pp. 545–552; communicated by J. Larmor, received 11 October, read 16 November 1905; quotations from p. 545, which also gives the title of the author.
[^363-9]: Type D. J. H. Jeans, “A Comparison between Two Theories of Radiation”, [*Nature* 72](https://archive.org/details/sim_nature-uk_1905-07-27_72_1865), 27 July 1905, pp. 293–294.
[^363-10]: Type D. M. Planck, [*Vorlesungen über die Theorie der Wärmestrahlung*](https://archive.org/details/vorlesungenberd00plangoog) (Leipzig: J. A. Barth, 1906), preface, p. VI, dated “München, Ostern 1906”.
[^363-11]: Type D. The same book, p. 177, § 166, with footnote on J. H. Jeans, *Proc. Roy. Soc.* 76 A, pp. 296 and 545.
[^363-12]: Type D. The same book, p. 178.
[^363-13]: Type D. The same book, p. 179. The name “Rayleighschen Strahlungsgesetz” is on the same page.
[^363-14]: Type D. J. H. Jeans, [*The Dynamical Theory of Gases*](https://archive.org/details/dynamicaltheoryo00jeanrich) (Cambridge, 1904), §§ 236–249; the ether inside perfectly reflecting walls is taken up separately, at § 254. Read in the machine text of the scan.
[^363-15]: Type D. Lord Rayleigh, “The Dynamical Theory of Gases”, [*Nature* 71](https://archive.org/details/sim_nature-uk_1905-04-13_71_1850), 13 April 1905, p. 559.



[^364-1]: Type D. A. Einstein, “Über einen die Erzeugung und Verwandlung des Lichtes betreffenden heuristischen Gesichtspunkt”, [*Annalen der Physik* (4) 17](https://archive.org/details/sim_annalen-der-physik_1905_17_1), 1905, pp. 132–148; signed and received, p. 148; issued 9 June 1905, cover of the number. Lord Rayleigh, [*Nature* 71, p. 559](https://archive.org/details/sim_nature-uk_1905-04-13_71_1850), 13 April 1905, and [*Nature* 72, pp. 54–55](https://archive.org/details/sim_nature-uk_1905-05-18_72_1855), 18 May 1905; J. H. Jeans, [*Nature* 71, p. 607](https://archive.org/details/sim_nature-uk_1905-04-27_71_1852), 27 April 1905, and [*Nature* 72, pp. 101–102](https://archive.org/details/sim_nature-uk_1905-06-01_72_1857), 1 June 1905.
[^364-2]: Type D. Einstein 1905, p. 132.
[^364-3]: Type D. Einstein 1905, p. 133.
[^364-4]: Type D. Einstein 1905, p. 137, last sentence of § 2.
[^364-5]: Type D. Einstein 1905, p. 136 ($\beta=4.866\cdot10^{-11}$ in Planck's formula), p. 139 (the formula for $S-S_0$). The values of $h$ and $k$ are those of (34.361).
[^364-6]: Type D. Einstein 1905, p. 137, opening of § 3.
[^364-7]: Type D. Einstein 1905, p. 137 and footnote 1.
[^364-8]: Type D. Einstein 1905, pp. 138–139.
[^364-9]: Type D. Einstein 1905, p. 136 (Planck's formula as satisfying all experience so far) and p. 139 (Wien's law).
[^364-10]: Type D. Einstein 1905, p. 139.
[^364-11]: Type D. Einstein 1905, p. 139; the sentence on Boltzmann's principle runs from p. 139 to p. 140.
[^364-12]: Type D. Einstein 1905, p. 140.
[^364-13]: Type D. Einstein 1905, p. 140.
[^364-14]: Type D. Einstein 1905, p. 141.
[^364-15]: Type D. Einstein 1905, pp. 141–142.
[^364-16]: Type D. Einstein 1905, p. 142 and footnote 1.
[^364-17]: Type D. Einstein 1905, pp. 142–143.
[^364-18]: Type D. Einstein 1905, p. 143.
[^364-19]: Type D. Einstein 1905, p. 143.
[^364-20]: Type D. Einstein 1905, pp. 143–144.
[^364-21]: Type H. J. D. Norton, “Atoms, entropy, quanta: Einstein's miraculous argument of 1905”, [*Studies in History and Philosophy of Modern Physics* 37](https://sites.pitt.edu/~jdnorton/papers/miraculous.pdf), 2006, pp. 71–100, here pp. 72–73 and 88–89; read in the machine text of the file.
[^364-22]: Type H. E. Pérez and A. Gil, “Between equilibrium and fluctuation: Einstein's heuristic argument and Boltzmann's principle”, [preprint arXiv:2602.10738v1](https://arxiv.org/abs/2602.10738), 11 February 2026, pp. 1–2; read in the machine text of the file.



[^365-1]: Type D. A. Einstein, “Über einen die Erzeugung und Verwandlung des Lichtes betreffenden heuristischen Gesichtspunkt”, [*Annalen der Physik* (4) 17](https://archive.org/details/sim_annalen-der-physik_1905_17_1), 1905, pp. 132–148; §§ 7–9 on pp. 144–148.

[^365-2]: Type D. P. Lenard, “Ueber die lichtelektrische Wirkung”, [*Annalen der Physik* (4) 8](https://archive.org/details/sim_annalen-der-physik_1902_8_1), 1902, pp. 149–198; signature and date of receipt on p. 198. Lenard's appointment at Kiel in 1898: [NobelPrize.org, biography of Philipp Lenard](https://www.nobelprize.org/prizes/physics/1905/lenard/biographical/).

[^365-3]: Type D. Lenard 1902, p. 164, footnote 2.

[^365-4]: Type D. Lenard 1902, p. 162, Tables VIII and IX. A footnote there says that the value at $+\infty$ was taken with 20, 50 or 100 volts, corrected for conduction. The rows shown are a selection.

[^365-5]: Type D. Lenard 1902, pp. 163–164; the formula (36.243) is Lenard's equation (1) on p. 164.

[^365-6]: Type D. Lenard 1902, p. 165.

[^365-7]: Type D. Lenard 1902, p. 184, Table XVIII, compiled from the large originals of the curves of Fig. 2 of the plate.

[^365-8]: Type D. Lenard 1902, p. 166.

[^365-9]: Type D. Lenard 1902, pp. 167–168, Table X and the text that follows it.

[^365-10]: Type D. Lenard 1902, p. 168, § 26.

[^365-11]: Type D. Lenard 1902, p. 150.

[^365-12]: Type D. Lenard 1902, pp. 169–170, § 28.

[^365-13]: Type D. Einstein 1905, p. 144, § 7.

[^365-14]: Type D. Einstein 1905, p. 144. Other slips of print in the paper are noted where they occur: p. 146 ($10^{7}$ for $10^{-8}$) and p. 147 (“PE” for “$\Pi E$”).

[^365-15]: Type D. Einstein 1905, pp. 144–145.

[^365-16]: Type D. Einstein 1905, p. 145, § 8, with a footnote that cites Lenard 1902, pp. 169 and 170.

[^365-17]: Type D. Einstein 1905, p. 146. A footnote says that if the electron must first be freed from a neutral molecule, $P'$ is a sum of two terms.

[^365-18]: Type D. Einstein 1905, p. 146.

[^365-19]: Type D. Einstein 1905, p. 146, with a footnote that cites Lenard 1902, pp. 165 and 184 and Fig. 2 of the plate.

[^365-20]: Type D. Einstein 1905, p. 147; the footnote cites Lenard 1902, p. 150 and pp. 166–168.

[^365-21]: Type D. Einstein 1905, p. 147.

[^365-22]: Type D. P. Lenard, [*Annalen der Physik* (4) 12](https://archive.org/details/sim_annalen-der-physik_1903_12_3), 1903, p. 469, Table XXV.

[^365-23]: Type D. Einstein 1905, pp. 147–148. The book by Stark that the paper cites for the voltage, *Die Elektrizität in Gasen* (Leipzig 1902), p. 57, was not opened for this book. Lenard's page for the wavelength that acts on air was not traced for this book.

[^365-24]: Type D. Einstein 1905, p. 148.

[^365-25]: Type D, secondary. The letters are quoted as reported from A. Kleinert and C. Schönbeck, “Lenard und Einstein. Ihr Briefwechsel und ihr Verhältnis vor der Nauheimer Diskussion von 1920”, [*Gesnerus* 35](https://doi.org/10.1163/22977953-0350304010), 1978; the article was not seen in full, and page numbers were not obtained. As reported from it, the letter of 1905 goes on to spectral lines, not to the photoelectric effect. The date 5 May 1909 is given by B. R. Wheaton, “Philipp Lenard and the Photoelectric Effect, 1889–1911”, [*Historical Studies in the Physical Sciences* 9](https://doi.org/10.2307/27757381), 1978, pp. 299–322, which was not opened for this book.

[^365-26]: Type H. [NobelPrize.org, biography of Philipp Lenard](https://www.nobelprize.org/prizes/physics/1905/lenard/biographical/), reprinted from *Nobel Lectures, Physics 1901–1921*.

[^365-27]: Type D. J. Stark, “Beziehung des Doppler-Effektes bei Kanalstrahlen zur Planckschen Strahlungstheorie”, [*Physikalische Zeitschrift* 8](https://archive.org/details/per_physikalische-zeitschrift_physikalische-zeitschrift_1907-12-15_25), 1907, from p. 913 (footnote read in the machine text of the scan); and “Neue Beobachtungen an Kanalstrahlen in Beziehung zur Lichtquantenhypothese”, [*Physikalische Zeitschrift* 9](https://archive.org/details/per_physikalische-zeitschrift_physikalische-zeitschrift_1908-11-01_22), 1908, from p. 767; the sentence quoted is on p. 771, the remarks on Planck and on the ether on p. 768.

[^365-28]: Type D. J. Stark, “Über Röntgenstrahlen und die atomistische Konstitution der Strahlung”, [*Physikalische Zeitschrift* 10](https://archive.org/details/per_physikalische-zeitschrift_physikalische-zeitschrift_1909-09-01_17), No. 17, 1 September 1909, pp. 579–586, received 23 July; the argument on p. 583, the two hypotheses on p. 584, the last sentence on p. 586.



[^366-1]: Type D. A. Einstein, “Zur Theorie der Lichterzeugung und Lichtabsorption”, [*Annalen der Physik* (4) 20](https://archive.org/details/sim_annalen-der-physik_1906_20/page/n204/), 1906, pp. 199–206; the opening paragraphs on p. 199; “Bern, März 1906.” and “(Eingegangen 13. März 1906.)” on p. 206. The footnotes on p. 199 cite the paper of 1905, *Ann.* 17, p. 132, and M. Planck, *Ann.* 4, p. 561, 1901.
[^366-2]: Type D. Einstein 1906, § 1, “Die Plancksche Theorie der Strahlung und die Lichtquanten”, [p. 200](https://archive.org/details/sim_annalen-der-physik_1906_20/page/n205/).
[^366-3]: Type D. Einstein 1906, pp. 200–201 ([p. 201](https://archive.org/details/sim_annalen-der-physik_1906_20/page/n206/)), with footnotes to A. Einstein, *Ann. d. Phys.* 11, p. 170, 1903.
[^366-4]: Type D. Einstein 1906, [p. 202](https://archive.org/details/sim_annalen-der-physik_1906_20/page/n207/).
[^366-5]: Type D. Einstein 1906, [p. 203](https://archive.org/details/sim_annalen-der-physik_1906_20/page/n208/).
[^366-6]: Type D. Einstein 1906, p. 202.
[^366-7]: Type D. Einstein 1906, p. 203. The italics are the print's.
[^366-8]: Type D. Einstein 1906, p. 203, opening of § 2, “Eine zu erwartende quantitative Beziehung zwischen lichtelektrischer Zerstreuung und Voltaeffekt”.
[^366-9]: Type D. Einstein 1906, [p. 204](https://archive.org/details/sim_annalen-der-physik_1906_20/page/n209/).
[^366-10]: Type D. Einstein 1906, [p. 205](https://archive.org/details/sim_annalen-der-physik_1906_20/page/n210/).
[^366-11]: Type D. Einstein 1906, pp. 205–206 ([p. 206](https://archive.org/details/sim_annalen-der-physik_1906_20/page/n211/)). The print writes $-V_{12}=V_1-V_2=(R/A)\beta(\nu_1-\nu_2)$; (36.311) is the same with the sign moved. The numbers 4,2 and $10^{-15}$ are the print's.
[^366-12]: Type D, secondary. Planck to Einstein, 6 July 1907, as quoted by N. Straumann, “Lichtquanten und Moleküle”, [arXiv:physics/0507118](https://arxiv.org/abs/physics/0507118), 2005, p. 8 of the file, which gives the date and does not name the recipient; the italics are those of that page. The recipient is named by K. Hentschel, [“‘Lichtquanten’ bzw. ‘Photonen’”](https://biblioscout.net/book/chapter/10.3813/9783777633497/00004), p. 70 and note 35, whose printing of the passage has “an den Stellen” for “an der Stelle”, adds the word “Lichtquants” in brackets after “Wirkungsquantums” and continues it; the ellipsis in the continuation is that of this printing. Neither the manuscript nor the edition of Einstein's papers was seen.



[^367-1]: Type H. Biography of Lorentz, [NobelPrize.org](https://www.nobelprize.org/prizes/physics/1902/lorentz/biographical/), from *Nobel Lectures, Physics 1901–1921*.
[^367-2]: Type D. H. A. Lorentz, “Le partage de l'énergie entre la matière pondérable et l'éther”, [*Atti del IV Congresso internazionale dei matematici*](https://www.mathunion.org/fileadmin/ICM/Proceedings/ICM1908.1/ICM1908.1.ocr.pdf) (Rome, 1909), vol. 1, pp. 145–165. The date of the address is in the program of the same volume, pp. 24 and 31. The Rome printing of 1908 is listed among Lorentz's works in the article of note 16; it was not opened. A corrected version was to appear in *Il Nuovo Cimento* and in the *Revue générale des sciences*, as Lorentz wrote in July 1908; those versions were not opened. All page numbers below are of the *Atti*.
[^367-3]: Type D. *Atti*, p. 155, equation (11), and p. 156, equation (15).
[^367-4]: Type D. *Atti*, p. 156, equations (12) and (13); p. 157 for Hamilton's form.
[^367-5]: Type D. *Atti*, pp. 151–152.
[^367-6]: Type D. *Atti*, pp. 158–159.
[^367-7]: Type D. *Atti*, p. 162.
[^367-8]: Type D. *Atti*, p. 157.
[^367-9]: Type D. *Atti*, pp. 160–161.
[^367-10]: Type D. *Atti*, p. 161.
[^367-11]: Type D. *Atti*, pp. 162–163.
[^367-12]: Type D. *Atti*, p. 162, equation (17), and p. 163. The print writes the value as $\frac1{ab^2}\sqrt{\pi bn/2a}\;e^{-an/b}$, which equals the right side of (36.364).
[^367-13]: Type D. *Atti*, p. 163.
[^367-14]: Type D. O. Lummer and E. Pringsheim, “Über die Jeans-Lorentzsche Strahlungsformel”, [*Physikalische Zeitschrift* 9](https://archive.org/details/per_physikalische-zeitschrift_physikalische-zeitschrift_1908-07-15_14), issue of 15 July 1908, p. 449; dated “Breslau, Physikalisches Institut der Universität, Mai 1908”, received 1 June.
[^367-15]: Type D. The same note, p. 450. In quoting Lorentz it has “pour les ondes courtes” where the *Atti*, p. 163, has “pour les ondes les plus courtes”.
[^367-16]: Type H, quoting letters. A. J. Kox, “Hendrik Antoon Lorentz's struggle with quantum theory”, [*Archive for History of Exact Sciences* 67](https://www.einstein.caltech.edu/documents/27040/Kox-HistExactSci2013.pdf), 2013, pp. 149–170; here pp. 157–158. The letter of 6 June was not opened; its content is Kox's report on p. 158.
[^367-17]: Type D. H. A. Lorentz, “Zur Strahlungstheorie”, [*Physikalische Zeitschrift* 9](https://ilorentz.org/IL-publications/sources/Lorentz_PZ_1908.pdf), No. 17, 1908, p. 562; dated “Leiden, den 19. Juli 1908”, received 21 July.
[^367-18]: Type D. The same note, pp. 562–563.
[^367-19]: Type D. *Atti*, p. 164, “Note additionnelle”. The quotient 51.1 is this book's.
[^367-20]: Type H, quoting letters. Kox, the article of note 16; Einstein, p. 159; Lorentz, 6 May, p. 160. On 20 August 1908, as quoted there on p. 158, Lorentz had written to P. Zeeman of having been, in Kox's English, “very unfortunate in a certain respect with my Rome lecture”.
[^367-21]: Type H, quoting a letter. Kox, the article of note 16, p. 160.
[^367-22]: Type D. *Atti*, p. 161.



[^368-1]: Type D. A. Einstein, “Zum gegenwärtigen Stand des Strahlungsproblems”, [*Physikalische Zeitschrift* 10](https://archive.org/details/per_physikalische-zeitschrift_physikalische-zeitschrift_1909-03-15_6/page/n0/), No. 6, 15 March 1909, pp. 185–193; the opening, p. 185; signed “Bern, Januar 1909. (Eingegangen 23. Januar 1909.)”, p. 193.
[^368-2]: Type H for the university: M. Zimmermann, [uniaktuell.unibe.ch](https://www.uniaktuell.unibe.ch/2016/die_einstein_faelschung/index_eng.html), from the university archive; [einstein-bern.ch](https://einstein-bern.ch/einstein-and-bern), for Laub's stay; [einstein-website.de](https://einstein-website.de/en/patent-office), for the departure from the Patent Office. Type D for the joint papers: A. Einstein and J. Laub, [*Annalen der Physik* (4) 26](https://archive.org/details/sim_annalen-der-physik_1908_26_8), 1908, pp. 532–540 and 541–550, dated “Bern, 29. April 1908” and “Bern, 7. Mai 1908”.
[^368-3]: Type D. Einstein 1909, [pp. 186–187](https://archive.org/details/per_physikalische-zeitschrift_physikalische-zeitschrift_1909-03-15_6/page/n1/).
[^368-4]: Type D. Einstein 1909, [p. 189](https://archive.org/details/per_physikalische-zeitschrift_physikalische-zeitschrift_1909-03-15_6/page/n4/).
[^368-5]: Type D. Einstein 1909, § 4, [p. 187](https://archive.org/details/per_physikalische-zeitschrift_physikalische-zeitschrift_1909-03-15_6/page/n2/). The print writes $\tau_\nu$ and $A_\nu$ for the states.
[^368-6]: Type D. Einstein 1909, “Nachtrag”, [p. 193](https://archive.org/details/per_physikalische-zeitschrift_physikalische-zeitschrift_1909-03-15_6/page/n8/).
[^368-7]: Type D. Einstein 1909, § 5, [p. 188](https://archive.org/details/per_physikalische-zeitschrift_physikalische-zeitschrift_1909-03-15_6/page/n3/), with references to *Annalen* 20 (1906) and 22 (1907).
[^368-8]: Type D. Einstein 1909, § 6, [p. 188](https://archive.org/details/per_physikalische-zeitschrift_physikalische-zeitschrift_1909-03-15_6/page/n3/). The print writes $\eta$ for $E$.
[^368-9]: Type D. Einstein 1909, [pp. 188–189](https://archive.org/details/per_physikalische-zeitschrift_physikalische-zeitschrift_1909-03-15_6/page/n3/). The print writes $\sigma$ for $S_V$ and $\Sigma$ for $S_R$. One slip of sign: the paper writes the exponent of $dW$ as $-\frac12\frac NR\,S_V''\,\varepsilon^2$ and the mean square as $+1/(\frac NR S_V'')$. Since $S_V''$ is negative, the first grows without bound and the second is negative. From the paper's own equation (36.422) the exponent has a plus sign and the mean square a minus sign, as in (36.424). The final formula is right.
[^368-10]: Type D. Einstein 1909, [p. 189](https://archive.org/details/per_physikalische-zeitschrift_physikalische-zeitschrift_1909-03-15_6/page/n4/).
[^368-11]: Type D. Einstein 1909, [p. 188](https://archive.org/details/per_physikalische-zeitschrift_physikalische-zeitschrift_1909-03-15_6/page/n3/) (“für kleine Werte von $\nu/T$”) and [p. 191](https://archive.org/details/per_physikalische-zeitschrift_physikalische-zeitschrift_1909-03-15_6/page/n6/) (“für große $\nu/T$”).
[^368-12]: Type D. Einstein 1909, [p. 189](https://archive.org/details/per_physikalische-zeitschrift_physikalische-zeitschrift_1909-03-15_6/page/n4/). The print writes $\sigma$ for the density per wavelength, the same letter that it uses for an entropy.
[^368-13]: Type D. Einstein 1909, [p. 189](https://archive.org/details/per_physikalische-zeitschrift_physikalische-zeitschrift_1909-03-15_6/page/n4/): “Das erste Glied des obigen Ausdrucks für $\overline{\varepsilon^2}$, das bei der sichtbaren Strahlung, die uns allenthalben umgibt, einen weitaus größeren Beitrag liefert als das zweite, ist also mit der jetzigen Theorie nicht vereinbar.”
[^368-14]: Type D. Einstein 1909, § 8, [p. 191](https://archive.org/details/per_physikalische-zeitschrift_physikalische-zeitschrift_1909-03-15_6/page/n6/).
[^368-15]: Type D. Einstein 1909, § 8, [p. 190](https://archive.org/details/per_physikalische-zeitschrift_physikalische-zeitschrift_1909-03-15_6/page/n5/).
[^368-16]: Type D. Einstein 1909, § 9, [p. 191](https://archive.org/details/per_physikalische-zeitschrift_physikalische-zeitschrift_1909-03-15_6/page/n6/); the print cites J. Stark, *Phys. Z.* 9, 767 (1908).
[^368-17]: Type D. Einstein 1909, § 10, [p. 192](https://archive.org/details/per_physikalische-zeitschrift_physikalische-zeitschrift_1909-03-15_6/page/n7/). The printed variable of the unknown function, $R\varepsilon^2\nu/NcT$, is not a pure number; $N$ and $R$ have changed places, and the relation $k=N/R$ that follows in print should read $k=R/N$.
[^368-18]: Type D. Einstein 1909, [p. 193](https://archive.org/details/per_physikalische-zeitschrift_physikalische-zeitschrift_1909-03-15_6/page/n8/).
[^368-19]: Type D. Einstein 1909, § 1, [p. 185](https://archive.org/details/per_physikalische-zeitschrift_physikalische-zeitschrift_1909-03-15_6/page/n0/).
[^368-20]: Type D. W. Ritz, “Zum gegenwärtigen Stand des Strahlungsproblems. (Erwiderung auf den Aufsatz des Herrn A. Einstein.)”, [*Phys. Z.* 10, pp. 224–225](https://archive.org/details/per_physikalische-zeitschrift_physikalische-zeitschrift_1909-04-01_7/page/n7/); the quotation, p. 224; signed “Göttingen, Februar 1909. (Eingegangen 24. Februar 1909.)”, p. 225.
[^368-21]: Type D. W. Ritz and A. Einstein, “Zum gegenwärtigen Stand des Strahlungsproblems”, [*Phys. Z.* 10, pp. 323–324](https://archive.org/details/per_physikalische-zeitschrift_physikalische-zeitschrift_1909-05-01_9/page/n26/); signed “Zürich, April 1909. (Eingegangen 13. April 1909.)”, p. 324.
[^368-22]: Type H, secondary. P. Weiss, preface to W. Ritz, *Gesammelte Werke / Œuvres*, Paris, 1911, read in the machine text of the scan (archive.org item gesammeltewerkeo00ritzuoft), for the birth, the illness and the move to Göttingen; P. Forman, “Ritz, Walter”, *Dictionary of Scientific Biography*, [read at encyclopedia.com](https://www.encyclopedia.com/people/science-and-technology/physics-biographies/walter-ritz); the remark on Zurich rests there on C. Seelig and documents the same section, not a friendship.



[^369-1]: Type D. Program in [*Physikalische Zeitschrift* 10](https://archive.org/details/per_physikalische-zeitschrift_physikalische-zeitschrift_1909-11-10_22/page/n1/), No. 22, 10 November 1909, p. 778: “3. Sitzung, Dienstag, den 21. September, nachmittags 3 Uhr. Vorsitzender: Voigt (Göttingen).” The talk: A. Einstein, pp. 817–825, “Eingegangen 14. Oktober 1909” (p. 825); the discussion, pp. 825–826. The heading on p. 777 dates the meeting 21 to 25 September, the contents box on that page 19 to 25.
[^369-2]: Type H. [library.ethz.ch](https://library.ethz.ch/en/collections-and-archives/platforms/einstein-online/ausserordentlicher-professor-an-der-universitaet-zuerich-profes.html), Einstein Online, page on the associate professorship: appointed 7 May 1909 from 15 October.
[^369-3]: Type D. Einstein, Salzburg, [p. 817](https://archive.org/details/per_physikalische-zeitschrift_physikalische-zeitschrift_1909-11-10_22/page/n40/).
[^369-4]: Type D. Einstein, Salzburg, [pp. 820–821](https://archive.org/details/per_physikalische-zeitschrift_physikalische-zeitschrift_1909-11-10_22/page/n43/); the quotation, p. 821, is printed in spaced type.
[^369-5]: Type D. Einstein, Salzburg, [p. 822](https://archive.org/details/per_physikalische-zeitschrift_physikalische-zeitschrift_1909-11-10_22/page/n45/). The charges are in electrostatic units, as printed.
[^369-6]: Type D. Einstein, Salzburg, [pp. 822–823](https://archive.org/details/per_physikalische-zeitschrift_physikalische-zeitschrift_1909-11-10_22/page/n45/).
[^369-7]: Type D. Einstein, Salzburg, [pp. 823–824](https://archive.org/details/per_physikalische-zeitschrift_physikalische-zeitschrift_1909-11-10_22/page/n46/). The print writes a bar over $\Delta^2$.
[^369-8]: Type D. A. Einstein, “Zum gegenwärtigen Stand des Strahlungsproblems”, *Phys. Z.* 10, 1909, [pp. 189–190](https://archive.org/details/per_physikalische-zeitschrift_physikalische-zeitschrift_1909-03-15_6/page/n4/). The print writes $P$ for $\Gamma$, $f$ for $A$ and $v$ for $w$.
[^369-9]: Type D. Einstein, Salzburg, [p. 823](https://archive.org/details/per_physikalische-zeitschrift_physikalische-zeitschrift_1909-11-10_22/page/n46/).
[^369-10]: Type D. Einstein, January 1909, [p. 189](https://archive.org/details/per_physikalische-zeitschrift_physikalische-zeitschrift_1909-03-15_6/page/n4/) (the mirror) and [p. 190](https://archive.org/details/per_physikalische-zeitschrift_physikalische-zeitschrift_1909-03-15_6/page/n5/) (“Geschwindigkeitsänderung”); Salzburg, pp. 823–824 (“senkrecht zu ihrer Ebene”; “Bewegungsgröße”). The print of January calls $\Delta$ a change of speed, and the formulas that follow it then lack a factor $1/m^2$; they are right if $\Delta$ is a momentum. It has the mirror move “senkrecht zu seiner Normalen” (at right angles to its normal), but a mirror that moves in its own plane feels no such friction.
[^369-11]: Type D. Einstein, January 1909, [p. 190](https://archive.org/details/per_physikalische-zeitschrift_physikalische-zeitschrift_1909-03-15_6/page/n5/): “Durch eine Rechnung, welche ich hier der Kürze halber nicht angebe”.
[^369-12]: Type D. Einstein, Salzburg, [p. 824](https://archive.org/details/per_physikalische-zeitschrift_physikalische-zeitschrift_1909-11-10_22/page/n47/).
[^369-13]: Type D. Einstein, Salzburg, [p. 824](https://archive.org/details/per_physikalische-zeitschrift_physikalische-zeitschrift_1909-11-10_22/page/n47/); the same number on [p. 822](https://archive.org/details/per_physikalische-zeitschrift_physikalische-zeitschrift_1909-11-10_22/page/n45/) as the value of $\varepsilon/\bar E$.
[^369-14]: Type D. Einstein, Salzburg, [p. 824](https://archive.org/details/per_physikalische-zeitschrift_physikalische-zeitschrift_1909-11-10_22/page/n47/).
[^369-15]: Type D. “Diskussion”, [*Phys. Z.* 10, pp. 825–826](https://archive.org/details/per_physikalische-zeitschrift_physikalische-zeitschrift_1909-11-10_22/page/n48/). The print does not say who edited the remarks.
[^369-16]: Type D. Planck in the discussion, [p. 825](https://archive.org/details/per_physikalische-zeitschrift_physikalische-zeitschrift_1909-11-10_22/page/n48/) and the first lines of p. 826.
[^369-17]: Type D. Ziegler, Stark and Rubens, [p. 826](https://archive.org/details/per_physikalische-zeitschrift_physikalische-zeitschrift_1909-11-10_22/page/n49/). Stark: “Aber ich glaube doch, daß es eine Erscheinung gibt, die dazu führt, die elektromagnetische Strahlung losgelöst von Materie, im Raum als konzentriert sich vorstellen zu müssen.”
[^369-18]: Type D. Planck and Stark, p. 826. Planck: “Stark hat etwas für die Quantentheorie angeführt, ich will etwas dagegen anführen”.
[^369-19]: Type D. Einstein in the discussion, p. 826: “Ich sehe eine prinzipielle Schwierigkeit in den Interferenzerscheinungen nicht.”
[^369-20]: Type D. Einstein, Salzburg, [p. 824](https://archive.org/details/per_physikalische-zeitschrift_physikalische-zeitschrift_1909-11-10_22/page/n47/).
[^369-21]: Type D. Einstein, Salzburg, [pp. 824–825](https://archive.org/details/per_physikalische-zeitschrift_physikalische-zeitschrift_1909-11-10_22/page/n47/).
[^369-22]: Type D. Einstein, January 1909, [p. 189](https://archive.org/details/per_physikalische-zeitschrift_physikalische-zeitschrift_1909-03-15_6/page/n4/), footnote 2: “Die Bewegungen des Spiegels, von denen hier die Rede ist, sind der sogenannten Brownschen Bewegung suspendierter Teilchen durchaus analog.”


