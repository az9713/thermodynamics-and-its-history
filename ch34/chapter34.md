## Chapter 34. The energy element and the count of atoms

In October 1900 Max Planck needed the entropy of a resonator to predict the spectrum of radiation. He already had a relation that gives the density of cavity radiation of one frequency from the mean energy $U$ of a small resonator of that frequency (33.421). The rule is the definition of temperature: $1/T$ is the slope $dS/dU$ of the entropy of the resonator. The gap is the entropy $S(U)$ itself. The second law asks that it be concave and does not say more. In March 1900 Planck had fixed it with a further premise on $n$ resonators, and on 19 October Planck put that premise in doubt (§33.9).

One function was in use. It leads to the distribution formula of 1896 (33.241), and in Charlottenburg this formula drifted as the waves grew longer (§33.6). In June 1900 the *Philosophical Magazine* printed two pages by Lord Rayleigh on the same formula. Seen from the side of theory, he wrote, it was hardly more than a guess.[^340-1]

A resonator is not the only body with an entropy. Boltzmann had found in 1877 that the entropy of a gas goes with the logarithm of a number of arrangements (§§28.4 to 28.6). A gas has molecules to arrange. For a resonator in a field of radiation it is not evident what there is to count.

> **Question.** What must a resonator’s entropy look like to reproduce the measured spectrum? What arrangements does Planck count to obtain it?

The answer comes with the formula first and the count after it. In October 1900 Planck chooses a second derivative of the entropy that passes into Wien's form at small energies and into the form for long waves at large ones, and a formula of two constants follows. In December Planck presents a count that leads to the same formula. The count needs equal parts of energy of a finite size, and it needs a hypothesis on what is equally probable. In January 1901 the size of the parts follows from the displacement law.

The two constants get numbers from two measurements on black bodies, already in the talk of December. One of the two constants stands in the entropy of the resonators where the entropy of a gas has the gas constant for one molecule. If this constant is the gas constant for one molecule, a measurement of heat and wavelength gives the mass of an atom. The last section compares the number of molecules that follows, and the charge that follows from it, with the numbers that others had found.

### Starting quantities

Chapter 33 gives the displacement law (33.181), Wien's distribution law (33.241) and the relation (33.421), and in §33.9 the premise that Planck doubted. Chapter 28 gives Boltzmann's count of 1877 with the number (28.183), the entropy of a gas, and Maxwell's equal division of energy (§28.8). All quantities are in the units of the prints: centimeter, gram, second, degree, and electrostatic units of charge.

A letter that a section uses in another sense is listed after the last section.

| Symbol | Quantity | Meaning or units |
|---|---|---|
| $T$ | Absolute temperature | Rayleigh and Planck have $\theta$ or $\vartheta$ in several prints. |
| $\nu$, $\lambda$, $c$ | Frequency; wavelength; speed of light | $\nu\lambda=c$. Planck uses $c=3\times10^{10}$ cm/s. |
| $u_\nu$, $u$ | Energy density of the radiation per frequency; in all | Both polarizations, as in Chapter 33. |
| $E$ | Intensity per wavelength in the formulas of October 1900, on a free scale | Elsewhere also an energy: of a group of resonators (§34.5), per volume and wavelength (§34.6), or of gas and resonators (§34.8). |
| $U$, $S$ | Mean energy and entropy of one resonator | erg; erg/degree. |
| $U_N$, $S_N$ | Energy and entropy of $N$ equal resonators | $U_N=NU$, $S_N=NS$. |
| $c_2$ | Constant of the exponent | cm·degree or μ·degree. The print of 19 October 1900 writes $c$. |
| $\lambda_m$ | Wavelength of the greatest intensity at one temperature | $\lambda_mT$ in μ·degree or cm·degree. |
| $\alpha$, $\beta$ | Constants of the second derivative of 19 October 1900 | $\alpha<0$, $\beta>0$. Not the $\alpha$, $\beta$ of (33.491). |
| $N$ | Number of resonators of one frequency | Not a number of molecules. |
| $P$ | Number of energy elements shared by them | A whole number. |
| $\varepsilon$ | Energy element | erg. $\varepsilon=h\nu$. |
| $h$, $k$ | Planck's two constants | erg·s; erg/degree. $h$ is the $b$ of §33.8, and $h/k$ is its $a$. |
| $\mathfrak R$ | Number of complexions | $\mathfrak R_0$ is its greatest value over all divisions of the energy among the frequencies. |
| $W$ | Probability in the paper of 1901 | Proportional to $\mathfrak R$; its factor is not fixed. |
| $R$ | Gas constant for one gram-molecule | $8.31\times10^7$ erg/degree in Planck's prints. |
| $\omega$ | Mass of a molecule over the mass of a gram-molecule | $1/\omega$ is the number of molecules in a gram-molecule, the later $N_{\rm A}$. |
| $e$ | Elementary electric charge | In an exponent $e$ is the base of the natural logarithms. |
| $\sigma$ | Constant of the total emission of a black surface | In Chapter 33 and in §34.6 $\sigma$ is a decrement. |

Three words need care. A **resonator** is a small vibrating body with one frequency, a tool of the theory. A **complexion** is one full assignment: how many elements each numbered resonator has. An **energy element** is one of the equal parts into which the energy of a group is divided. The prints of 1900 and 1901 read here do not say what energies one resonator can have.

## 34.1 The *Philosophical Magazine*, January to June 1900. The graver modes

### Situation

In January 1900 the *Philosophical Magazine* printed a paper by Lord Rayleigh, born John William Strutt (§32.1), on the law of partition of kinetic energy. Its subject was a doctrine of the theory of gases: that in a steady state the kinetic energy of a system is on the average shared equally among its degrees of freedom. Waterston had stated a case of it, and Maxwell and Boltzmann had made it general. In March 1900 Planck found the entropy of a resonator by another road, from a premise on $n$ resonators (§33.9), and Wien's distribution law came out of it. In June the same magazine printed two further pages by Rayleigh, on the radiation of a black body, and there the doctrine of equal shares was put to use.

> **Question.** What does the equal division of energy say about radiation of long waves?

### Work

#### 1. The result, and its premises

Let $u_\lambda\,d\lambda$ be the energy of the radiation in unit volume between the wavelengths $\lambda$ and $\lambda+d\lambda$, and let $T$ be the absolute temperature. The note of June proposes that for large $\lambda T$

$$
\begin{gathered}
u_\lambda\propto T\,\lambda^{-4},\\
\text{which by (33.421) is}\\
\text{the same as}\quad U\propto T,
\end{gathered}\tag{34.1}
$$

where $U$ is the mean energy of a resonator of the frequency $c/\lambda$ in this radiation, and $c$ is the speed of light. The factor in $U\propto T$ is the same for all frequencies.

*Premises.* Each mode of vibration of the radiation has the same mean energy, proportional to $T$. The modes of radiation in a cube with reflecting walls are counted like the vibrations of a cubical mass of air. The side of the cube is long against the wavelength. The equal division holds for the slowest modes, those of long wavelength, although it fails in general. The last premise is a hope of the print and not a theorem, and so (34.1) is not a theorem either. The note of June writes $\theta$ for the temperature. It prints the first relation of (34.1) as a proportionality, with no constant; the form $U\propto T$ is this book's, by way of (33.421).

#### 2. January: the equal division

The paper of January is a defense of Maxwell's deduction of equal partition, in the form that Maxwell gave it in 1879 (§28.8). It opens with the disagreement. It would hardly be too much to say, the paper states, that no two writers are fully agreed.[^341-1] The strongest objections Rayleigh assigns to Lord Kelvin, who had written that the reduction of the kinetic energy to a sum of squares leaves the parts of a system with no correspondence to any defined set of variables. Rayleigh had answered in 1892, and the paper of 1900 takes that answer further.[^341-1]

The core of the argument is the one of §28.8. Fix the configuration of the system, and choose the momenta $p_1,\dots,p_n$ so that the kinetic energy is $\tfrac12\sum p_r^2$. For a given total energy the momenta lie on a sphere, and over the systems that pass through this configuration, in the steady distribution that Maxwell chose, every $p_r^2$ has the same mean. That is (28.423). It is a statement about many systems at one instant. To make it a statement about one system over a long time, a premise is needed. Rayleigh states it sharply:[^341-2]

> “It must be observed, however, that if we take it quite literally, the assumption is of a severely restrictive character; for it asserts that the system, starting from any phase, will traverse *every* other phase (consistent with the energy condition) *before* returning to the initial phase.”

A *phase* is a set of values of all coordinates and momenta. §28.8 shows that a smooth path cannot pass through every point of a surface of constant energy, and states what later mathematics put in the place of this premise, the condition that the motion be ergodic. That condition is a premise of its own.

**From kinetic energy to the energy of a mode.** A mode of vibration that is harmonic, of angular frequency $\omega$, has a coordinate $a\cos(\omega t+\varphi)$. Its kinetic energy is $E\sin^2(\omega t+\varphi)$ and its potential energy $E\cos^2(\omega t+\varphi)$, where $E$ is the total. The difference is $E\cos(2\omega t+2\varphi)$, and its mean over a time $\Theta$ is in size at most $E/\omega\Theta$. So over a long time the potential energy has the same mean as the kinetic energy,

$$
\overline{E_{\rm pot}}=\overline{E_{\rm kin}},\qquad\overline{E}=2\,\overline{E_{\rm kin}}.
$$

If every mode has the same mean kinetic energy, proportional to $T$, then every mode has the same mean energy, proportional to $T$. This step is this book's. The premises are harmonic modes, a time long against $1/\omega$, and an energy and a phase of each mode that stay the same during that time.

#### 3. January: the difficulty

The last two pages of the paper turn to the measured specific heats. A molecule whose ratio of specific heats is 1.67, as in argon, helium and mercury vapor, has by (28.425) room for three degrees of freedom. The value 1.4 of the principal diatomic gases gives room for five: three of translation and two of rotation. Nothing is left for the motion of the two atoms along the line that joins them, although by the law its share should not be smaller. The paper says of this:[^341-3]

> “We are here brought face to face with a fundamental difficulty, relating not to the theory of gases merely, but rather to general dynamics.”

In dynamics a bond that would need much potential energy to stretch may be treated as rigid. The law of equal partition takes no account of potential energy, however large. The paper ends:[^341-4]

> “What would appear to be wanted is some escape from the destructive simplicity of the general conclusion relating to partition of kinetic energy, whereby the energy of motions involving larger amounts of potential energy should be allowed to be diminished in consequence. If the argument, as above set forth after Maxwell, be valid, such escape must involve a repudiation of Maxwell's fundamental postulate as practically applicable to systems with an immense number of degrees of freedom.”

The escape is wanted for the specific heats of gases. The pages of January are about gases and dynamics; radiation is not named in them. Of Rayleigh's two papers of 1900, the difficulty stands in the paper of January, and the application to radiation in the note of June.

#### 4. June: a doubt about Wien's law

<figure id="fig34-1" class="fig gallery">
<a href="img/philmag-1900-p539-rayleigh.jpg"><img src="img/philmag-1900-p539-rayleigh.jpg" alt="Rayleigh doubts Wien&#x27;s formula (June 1900, p. 539)." width="921" height="1500"></a>
<figcaption><strong>Fig. 34.1.</strong> Rayleigh doubts Wien's formula (June 1900, p. 539). <a href="https://archive.org/details/londonedinburgh549190lond/page/n554">Internet Archive</a></figcaption>
</figure>

The note of June is headed “Remarks upon the Law of Complete Radiation”, complete radiation being that of an ideally black body.[^341-5] It accepts the form that the arguments of Boltzmann and Wien give, the displacement law (33.181), and it names Wien's distribution law, $c_1\lambda^{-5}e^{-c_2/\lambda T}$ per unit of wavelength. Of that law it says that “viewed from the theoretical side the result appears to me to be little more than a conjecture”, although Planck has supported it on general thermodynamic grounds. It grants that Paschen's observations are well represented with $c_2=14455$, in microns and degrees. Then comes the objection:[^341-6]

> “Nevertheless, the law seems rather difficult of acceptance, especially the implication that as the temperature is raised, the radiation of given wave-length approaches a limit.”

For visible light the limit lies out of reach. At $\lambda=60\ \mu$, the wavelength of rays that Rubens had isolated by reflection from sylvite, the print says that above 1000 degrees there would be little further increase.[^341-7] The number behind that sentence is this book's: $c_2/\lambda T=0.241$ at 1000 degrees, so by Wien's formula the intensity there is already 0.79 of its limit, and the limit is 1.27 times the value at 1000 degrees.

What does this objection rest on? A radiation of one wavelength that stops growing contradicts no law that the earlier sections used. The increase of entropy permits it, and so does the displacement law. It is a judgment of what is probable before any experiment, and the note says as much: the modification that follows appears “more probable *à priori*”, and the question “is one to be settled by experiment”.[^341-7] In the language of resonators the point can be put more sharply. By (33.421), Wien's law gives a resonator an energy that stays below a bound however high the temperature; the equal division gives an energy that grows with the temperature without limit.

#### 5. June: the count of modes

<figure id="fig34-2" class="fig drawn">
<a href="fig/mode-points.svg"><img src="fig/mode-points.svg" alt="A square grid of whole-number points. A unit square is attached to each point within the distance R of the origin. Three quarter circles have the radii R minus root 3, R and R plus h; the points between the last two form the shell." width="600" height="656"></a>
<figcaption><strong>Fig. 34.2.</strong> Modern reconstruction of the count in (34.2), drawn with two of the three whole numbers; in space the quarter circles are eighths of spheres and the squares are cubes. The squares stay inside the radius R and cover the smaller radius (dashed). The points between R and R + h are the shell. </figcaption>
</figure>

<figure id="fig34-3" class="fig gallery">
<a href="img/philmag-1900-p540-rayleigh.jpg"><img src="img/philmag-1900-p540-rayleigh.jpg" alt="The graver modes and the factor θλ⁻⁴ (p. 540)." width="921" height="1500"></a>
<figcaption><strong>Fig. 34.3.</strong> The graver modes and the factor θλ⁻⁴ (p. 540). <a href="https://archive.org/details/londonedinburgh549190lond/page/n555">Internet Archive</a></figcaption>
</figure>

For the new form the note turns to the doctrine of equal shares, which “for some reason not yet explained” fails in general, and says that “it seems possible that it may apply to the graver modes”, that is, to the slowest.[^341-8] Take first a stretched string. Its frequencies are as $1, 2, 3,\dots$, so an equal share for each mode puts equal energy into equal intervals of frequency, once the frequency is high enough for many modes to fall in one interval. In a cube of air the frequencies belong to three whole numbers. The print measures frequency by $k$, the reciprocal of the wavelength; this book writes $q$ for it, since $k$ is Planck's constant in this chapter, and writes $m_1,m_2,m_3$ for the three whole numbers that the print calls $p,q,r$. Then, in suitable units, the square of the frequency is $m_1^2+m_2^2+m_3^2$.

The modern form of this statement is the following. In a cube of side $L$ with rigid walls, the pressure of a standing sound wave is proportional to $\cos(\pi m_1x/L)\cos(\pi m_2y/L)\cos(\pi m_3z/L)\cos 2\pi\nu t$, and the wave equation holds if $\nu=c_s|m|/2L$, where $|m|^2=m_1^2+m_2^2+m_3^2$ and $c_s$ is the speed of sound. That these products make up every standing wave of the cube is the theorem on Fourier cosine series, used here as known. With $q=\nu/c_s$ a mode has $|m|=2Lq$. To count modes is to count points with whole coordinates in a shell. The print says that their number, “proportional to the volume of the corresponding spherical shell”, may be represented by $q^2\,dq$.[^341-8] It gives no proof, and the proof is short.

**Lemma.** Let $N(R)$ be the number of triples of positive whole numbers with $|m|\le R$, where $R\ge\sqrt3$. Then

$$
\begin{gathered}
\frac\pi6\,(R-\sqrt3)^3\le N(R)\le\frac\pi6\,R^3,\\
\text{so that}\\
0\le\frac\pi6R^3-N(R)\le\frac{\sqrt3\,\pi}{2}R^2.
\end{gathered}\tag{34.2}
$$

*Proof.* Attach to each triple the unit cube of the points $x$ with $m_i-1<x_i\le m_i$. These cubes do not overlap. Each point of such a cube has positive coordinates that are not larger than the $m_i$, so it lies within the distance $R$ of the origin. The cubes therefore lie in one octant of the ball of radius $R$, whose volume is $\pi R^3/6$. This gives the upper bound. Conversely, take any point $x$ with positive coordinates and $|x|\le R-\sqrt3$, and round each coordinate up to a whole number $m_i$. The point moves by at most $\sqrt3$, so $|m|\le R$, and $x$ lies in the cube of that triple. The cubes cover this smaller octant of a ball, which gives the lower bound. Last, $R^3-(R-\sqrt3)^3\le3\sqrt3R^2$. ∎

For $R=20$ there are 3719 triples, 0.888 of $\pi R^3/6$; for $R=100$ there are 511 776, or 0.977. By (34.2) the missing fraction is at most of the order of $1/R$.

**The shell.** Let $1\ll h\ll R$. The number of triples with $R<|m|\le R+h$ is $\tfrac{\pi}{2}R^2h$ with a relative error of the order of $h/R$ from the thickness and of $1/h$ from (34.2), and both are small. With $R=2Lq$ and $h=2L\,dq$, the condition is that $L\,dq$ be large and $dq$ small against $q$: a cube large against the wavelength and a narrow band that still holds many modes. The volume of the cube is $V=L^3$, and the number of modes in the band is

$$
dN\propto V\,q^2\,dq.\tag{34.3}
$$

The triples that have a zero among their numbers, which belong to sound but were left out of the lemma, are at most of the order of $R^2$ in all and do not change (34.3).

**From air to radiation.** The print applies the result to radiation in one sentence. Each mode has an energy proportional to the temperature, so the energy per unit volume is proportional to $T\,q^2\,dq$, or, with $q=1/\lambda$ and $|dq|=d\lambda/\lambda^2$,

$$
u_\lambda\,d\lambda\propto T\,\lambda^{-4}\,d\lambda.\tag{34.4}
$$

This is (34.1). The gap is the analogy. Light in a cube is not sound in a cube: it has two polarizations, and its boundary condition is that of Maxwell's equations. The print names neither. Neither changes the power of $q$ in (34.3), a statement made here without proof, but both bear on the constant, which the print does not give and which Chapter 36 takes up.

The note adds one check. The result has “the prescribed form”: in (33.181), $u_\lambda=T^5\psi(\lambda T)$, the choice $\psi(x)\propto x^{-4}$ gives exactly $T\lambda^{-4}$.[^341-8] A second check is this book's. By (33.421), $u_\nu=8\pi\nu^2U/c^3$. A resonator that is itself a harmonic vibration and takes the equal share has $U\propto T$, so $u_\nu\propto\nu^2T$, which is (34.4) again. Both routes use the equal division; one applies it to the modes of the radiation and the other to the resonator.

#### 6. June: the exponential factor

The suggestion proper is that $\lambda^{-4}$, rather than the $\lambda^{-5}$ to which Wien's law tends, “may be the proper form when $\lambda\theta$ is great”. To have a formula for all wavelengths the note then adds, in its words, “If we introduce the exponential factor”,[^341-9]

$$
u_\lambda\,d\lambda=c_1\,T\,\lambda^{-4}\,e^{-c_2/\lambda T}\,d\lambda,\tag{34.5}
$$

with constants $c_1$ and $c_2$. No argument is printed for the factor. It tends to 1 for large $\lambda T$, so that (34.4) is kept there, and it forces the intensity to zero for small $\lambda T$. The formula belongs to the family (34.61) with the exponents 4 and 1.

Two properties follow that the note does not state. At a fixed temperature (34.5) is greatest at $\lambda=c_2/4T$. And its total over all wavelengths is finite:

$$
\int_0^\infty c_1T\lambda^{-4}e^{-c_2/\lambda T}\,d\lambda=\frac{2c_1}{c_2^{\,3}}\,T^4.\tag{34.6}
$$

*Proof.* Put $x=c_2/\lambda T$, so that $\lambda=c_2/Tx$ and $d\lambda=-(c_2/Tx^2)\,dx$. The integrand becomes $c_1T^4c_2^{-3}x^2e^{-x}\,dx$, with $x$ from 0 to infinity, and $\int_0^\infty x^2e^{-x}\,dx=2$. ∎

So the total energy of (34.5) grows as the fourth power of the temperature, as (33.121) requires. The note says nothing about a total.

The note also writes (34.5) with the frequency as the variable, which, it says, “is probably to be preferred”.[^341-9]

### Consequence

The pages of June put one new power of the wavelength beside Wien's law, with a count of modes for its ground, a doctrine that the same author had found in difficulty five months earlier, and a factor without a ground. They gave no value for the constants of the new form and did not compare it with data. They ended by handing the matter to the laboratories:[^341-10]

> “Whether (6) represents the facts of observation as well as (2) I am not in a position to say. It is to be hoped that the question may soon receive an answer at the hands of the distinguished experimenters who have been occupied with this subject.”

The (6) and (2) of the print are (34.5) and Wien's law. A footnote dated 1902, which Rayleigh added to the reprint of the note in the collected papers of 1903, is attached to the words “when $\lambda\theta$ is great”, that is, to the form (34.4) for long waves and not to (34.5) with its factor. “This is what I intended to emphasize”, it begins. It says that this anticipation was confirmed very shortly afterwards by the researches of Rubens and Kurlbaum, and that the formula of Planck, given about the same time, “seems best to meet the observations”.[^341-11] That is a later judgment; §34.4 sets (34.5) against the readings. What did the experimenters find at long waves? Lummer and Pringsheim reported in September what their prisms showed (§34.2).

## 34.2 Aachen, 18 September 1900. The formula that failed at long waves

### Situation

On 18 September 1900, at Aachen, the physics section of the meeting of German naturalists and physicians heard the essential content of a paper by Otto Lummer and Ernst Pringsheim on black radiation of long waves. The authors had read a paper under the same head to the Physical Society at Berlin on 2 February 1900, and the print carries that date. A footnote to the title gives the other one: “Der Inhalt dieser Arbeit ist im Wesentlichen in der Sitzung vom 18. September 1900 der Abteilung für Physik der Naturforscherversammlung in Aachen mitgeteilt worden.” (The content of this work was communicated in essence at the session of 18 September 1900 of the physics section of the Naturforscher meeting in Aachen, in this book's translation.) So the text that can be read today is later than 18 September. It cites reports to the Paris congress of 1900 and Rayleigh's note of June. The day on which it was issued is not printed on the pages read, and the text is used here as a print of the autumn, not as a record of what was said in February.[^342-1]

The same meeting heard from Pringsheim, on the same day, what Heinrich Rubens and Ferdinand Kurlbaum had found with much longer waves, those left over after repeated reflection on fluorite. That work is the subject of §34.4.[^342-2]

The formula on trial was Wien's distribution law (33.241), which Lummer and Pringsheim call the Wien–Planck spectral equation and write

$$E=C\,\lambda^{-5}\,e^{-c/\lambda T}.$$

Here $E$ is the energy at the wavelength $\lambda$, per unit of wavelength, on the scale of the apparatus, $T$ is the absolute temperature, and $C$ and $c$ are constants. The letter $c$ is the constant of the exponent, $c_2$ in Chapter 33. It is not the speed of light, which does not occur in this section. The same authors had found in 1899 that $c$, computed from one wavelength at a time, grew from 13,510 at 1.21 μ to 16,510 at 4.96 μ, and in a later series to 18,500 at 8.3 μ (§33.6). Friedrich Paschen and H. Wanner, between 1 and 9 μ, had found the formula confirmed. Lummer and Pringsheim set the two results against each other on the third page of the paper, and add that Planck had claimed the formula to be a necessary consequence of the increase of entropy (§33.9).[^342-3]

> **Question.** Does Wien's distribution formula hold between 12 and 18 μ?

### Work

#### 1. The answer in one formula

The paper answers no, and puts in its place a member of a family of formulas that Lummer and Jahnke had set up:[^342-4]

$$E=C\,T^{5-\mu}\,\lambda^{-\mu}\,e^{-c/(\lambda T)^{\nu}} .\tag{34.61}$$

In this section $\mu$ and $\nu$ are two pure numbers, the exponents; $\nu$ is not a frequency, and the sign μ after a number means micrometers. The constants $C>0$ and $c>0$ do not depend on $\lambda$ or on $T$. The constant $c$ is fixed by the wavelength $\lambda_m$ of the greatest intensity at the temperature $T$:

$$c=\frac{\mu}{\nu}\,(\lambda_mT)^{\nu}$$

(the proof is in subsection 6). The paper uses $\lambda_mT=2940$ μ·degree. Four members of the family matter here.[^342-4]

| Formula | $\mu$ | $\nu$ | $c$ for $\lambda_mT=2940$ |
|---|---|---|---|
| Wien | 5 | 1 | 14,700 |
| M. Thiesen, earlier in 1900 | 4.5 | 1 | 13,230 |
| Rayleigh, June 1900 (§34.1) | 4 | 1 | 11,760 |
| Lummer and Jahnke, the pair chosen in this paper | 4 | 1.3 | 99,300 |

The values of $c$ are this book's arithmetic, except 14,700, which the paper prints. For $\nu\ne1$ the constant has the dimension of $(\lambda T)^\nu$, so the last number cannot be compared with the other three. The result of the paper is that black radiation from 1 to 18 μ is best represented with $\mu=4$ and $\nu=1.3$. What this statement rests on, and how far, is the matter of the rest of the section.

#### 2. A prism of sylvite

The instrument was the mirror spectrometer of the authors' earlier work, with a bolometer 19 minutes of arc wide and of about 20 ohm. The spectrum came from “ein vorzügliches, Hrn. Prof. Rubens gehöriges Sylvinprisma” (an excellent sylvite prism belonging to Professor Rubens, in this book's translation).[^342-5] Sylvite is potassium chloride. It was chosen because it passes long waves and still disperses them: between 12 and 18 μ the dispersion of this prism is nearly 2 degrees, and above 18 μ the absorption grows so fast that the prism is useless. The spectrometer and the bolometer stood in a box whose air was freed, as far as possible, of carbon dioxide and water vapor, both of which absorb in this region.[^342-6]

The radiators were cavities with an opening, as in §33.6. For the lower temperatures they were blackened inside with soot, platinum chloride or iron oxide and held in baths of liquid air, boiling water and molten saltpeter; for the higher ones an electrically heated black body served. The observations run from about 85 degrees absolute to nearly 1800. At about 650 degrees the electrically heated body and a sphere in the saltpeter bath gave the same radiation at all wavelengths within a few percent.[^342-7]

A difficulty at these wavelengths is stray light. The intensity at 15 μ is small, and a small part of the strong radiation of short wavelengths, scattered onto the strip, can equal it. Between the opening and the slit the authors could put a shutter of two kinds: a metal flap cooled by running water, or a plate of fluorite about 4 mm thick. Fluorite passes all waves below 7 μ and absorbs all above 12 μ. With the fluorite plate in place the long waves are cut off and the scattered short waves are not, so the plate serves, in their words, “als Controle dafür, dass die gemessene Strahlung frei von falscher, diffuser Strahlung ist” (as a check that the measured radiation is free of false, diffuse radiation, in this book's translation).[^342-8]

#### 3. Turning the reading into an intensity

**The measurement equation.** A reading $D$ is a galvanometer deflection at one setting of the prism, reduced to one sensitivity of the bolometer. Take these premises: the deflection is proportional to the difference of the powers that reach the strip from the opening and from the shutter; the two fill the same part of the strip's view; the shutter radiates as a black body at its own temperature; and no stray light reaches the strip. Then $D(T)$ measures $E(\lambda,T)-E(\lambda,T_0)$ and not $E(\lambda,T)$, where $T_0$ is the temperature of the shutter. To remove $T_0$ the authors subtract the deflection for the black body in liquid air, 85 degrees absolute:[^342-9]

$$
\begin{gathered}
E(\lambda,T)=G\,\alpha(\lambda)\,w(\lambda)\\
{}\times\big[D(T)-D(85)\big].
\end{gathered}\tag{34.62}
$$

Here $G$ is one constant for all wavelengths, $\alpha(\lambda)$ corrects for the absorption in the prism, and $w(\lambda)$ converts the reading in the spectrum of the prism into a reading per unit of wavelength, with the dispersion that Rubens and Trowbridge had measured for sylvite. The bracket is $E(85)$ short of $E(T)$. That this does not matter can be checked: by either Wien's formula or the chosen member of (34.61), $E(85)$ is less than 0.4 percent of $E(287)$ at every wavelength from 12.3 to 17.9 μ, and a smaller share at higher temperatures (this book).

An **isochromate** is the curve of $E$ against $T$ at one wavelength. Equation (34.62) shows why the authors turn to isochromates for their test. In the ratio of two intensities at one wavelength the factors $G$, $\alpha(\lambda)$ and $w(\lambda)$ cancel:

$$\frac{E(\lambda,T_2)}{E(\lambda,T_1)}=\frac{D(T_2)-D(85)}{D(T_1)-D(85)} .$$

The authors say the same: in isochromates “die Absorption, die selective Reflexion etc. keine Rolle spielt” (absorption, selective reflection and so on play no part, in this book's translation).[^342-10] The absolute values need more. There the factors $\alpha$ for the prism are applied: 1.01, 1.02, 1.10, 1.16 and 1.35 at 12.3, 13.3, 15, 16.5 and 17.9 μ. To join the sylvite readings to the earlier readings with a fluorite prism, the authors computed the curve at 287 degrees near its maximum at 10.25 μ from their fluorite work and matched the piece of the observed curve between 11 and 13 μ to it; near the maximum, they say, Wien's and Thiesen's formulas give the form equally well. That one factor fixes $G$.[^342-11]

#### 4. The failure

<figure id="fig34-4" class="fig gallery">
<a href="img/vdpg-1900-p170-curves.jpg"><img src="img/vdpg-1900-p170-curves.jpg" alt="The isochromates leave Wien&#x27;s straight lines (Fig. 1, 1900). The handwriting on the plate is a later reader&#x27;s." width="1002" height="1500"></a>
<figcaption><strong>Fig. 34.4.</strong> The isochromates leave Wien's straight lines (Fig. 1, 1900). The handwriting on the plate is a later reader's. <a href="https://archive.org/details/verhandlungende01goog/page/n180">Internet Archive</a></figcaption>
</figure>

For Wien's formula the isochromate has a simple form. Take the logarithm at fixed $\lambda$:

$$\ln E=\ln\!\big(C\lambda^{-5}\big)-\frac{c}{\lambda}\cdot\frac1T .\tag{34.63}$$

So the logarithm of the intensity, drawn against $1/T$, is a straight line of slope $-c/\lambda$. The paper draws the observed points in this way for 12.3, 13.3, 15, 16.5 and 17.9 μ, and beside them, dashed, the straight lines of Wien's formula with $c=14{,}700$. The observed curves are bent and leave the lines at the higher temperatures. The deviations, the authors write, “sind zumal bei den höheren Temperaturen so gross, dass sie durch Beobachtungsfehler schlechterdings nicht erklärt werden können” (are, above all at the higher temperatures, so large that they absolutely cannot be explained by errors of observation, in this book's translation).[^342-12]

Their Table II gives the size. The upper row is the excess of the observed value over the computed one at the highest temperature, in percent of the observed value. The lower row is the value of $c$ that a straight line through the observed curve at 1193 and at 1638 degrees would require.[^342-13]

| Wavelength | 12,3 μ | 13,3 μ | 15 μ | 16,5 μ | 17,9 μ |
|---|---|---|---|---|---|
| observed minus computed | 40 % | 42 % | 44 % | 46 % | 50 % |
| $c$ | 24800 | 25300 | 28600 | 30400 | 31700 |

“Es ist somit erwiesen,” the text goes on, “dass die Wien-Planck'sche Spectralgleichung die von uns gemessene schwarze Strahlung für das Gebiet von 12 μ bis 18 μ nicht darstellt.” (It is thus proved that the Wien–Planck spectral equation does not represent the black radiation measured by us for the region from 12 μ to 18 μ, in this book's translation.)[^342-13]

**The printed data.** The paper gives a part of its observations in a third table, on the absolute scale of subsection 3, with three computed values under each observed one. The first line of each block is observed (beob.), then the formula with $\mu=4$, $\nu=1.3$, then Thiesen's, then Wien's.[^342-14]

| $T$ | line | 12,3 μ | 13,25 μ | 15 μ | 16,5 μ | 17,9 μ |
|---|---|---|---|---|---|---|
| 287 | beob. | 0,040 | 0,038 | 0,030 | 0,023 | 0,020 |
| | 4; 1,3 | 0,040 | 0,037 | 0,031 | 0,026 | 0,022 |
| | Thiesen | 0,040 | 0,037 | 0,032 | 0,028 | 0,024 |
| | Wien | 0,039 | 0,036 | 0,030 | 0,026 | 0,022 |
| 373 | beob. | 0,099 | 0,088 | 0,066 | 0,050 | 0,041 |
| | 4; 1,3 | 0,104 | 0,090 | 0,070 | 0,055 | 0,045 |
| | Thiesen | 0,107 | 0,095 | 0,074 | 0,060 | 0,049 |
| | Wien | 0,107 | 0,094 | 0,074 | 0,060 | 0,049 |
| 700 | beob. | 0,49 | 0,40 | 0,26 | 0,18 | 0,14 |
| | 4; 1,3 | 0,51 | 0,41 | 0,27 | 0,18 | 0,15 |
| | Thiesen | 0,57 | 0,45 | 0,31 | 0,22 | 0,17 |
| | Wien | 0,47 | 0,36 | 0,23 | 0,16 | 0,12 |
| 1095 | beob. | 1,11 | 0,87 | 0,52 | 0,37 | 0,27 |
| | 4; 1,3 | 1,11 | 0,86 | 0,56 | 0,40 | 0,29 |
| | Thiesen | 1,24 | 0,95 | 0,60 | 0,42 | 0,30 |
| | Wien | 0,85 | 0,63 | 0,38 | 0,26 | 0,18 |
| 1200 | beob. | 1,29 | 1,00 | 0,59 | 0,42 | 0,31 |
| | 4; 1,3 | 1,28 | 0,99 | 0,63 | 0,45 | 0,33 |
| | Thiesen | 1,41 | 1,08 | 0,68 | 0,47 | 0,34 |
| | Wien | 0,93 | 0,69 | 0,42 | 0,28 | 0,19 |
| 1492 | beob. | 1,78 | 1,35 | 0,80 | 0,56 | 0,41 |
| | 4; 1,3 | 1,75 | 1,34 | 0,85 | 0,60 | 0,43 |
| | Thiesen | 1,87 | 1,41 | 0,87 | 0,60 | 0,43 |
| | Wien | 1,11 | 0,81 | 0,48 | 0,31 | 0,22 |
| 1650 | beob. | 1,96 | 1,52 | 0,92 | 0,63 | 0,46 |
| | 4; 1,3 | 2,01 | 1,53 | 0,96 | 0,67 | 0,48 |
| | Thiesen | 2,11 | 1,58 | 0,97 | 0,66 | 0,48 |
| | Wien | 1,23 | 0,89 | 0,52 | 0,34 | 0,23 |

At 1650 degrees Wien's line falls short of the observed one by 37, 41, 43, 46 and 50 percent (this book). Table II refers to the highest temperature of the figure, which lies above 1650, so the differences of a few percent between the two rows do not show an error.

One computed cell does not follow from its own formula. At 700 degrees and 16.5 μ the line for $\mu=4$, $\nu=1.3$ has 0,18, where the formula, on the scale that fits the rest of that line, gives 0.20 (this book). The page does not decide between a misprint and a slip of computation.


<figure id="fig34-5" class="fig gallery">
<a href="img/vdpg-1900-p171-observed-computed.jpg"><img src="img/vdpg-1900-p171-observed-computed.jpg" alt="Table II: at the highest temperature, Wien&#x27;s formula falls short of the observed intensities by 40 to 50 percent of their value (p. 171)." width="1002" height="1500"></a>
<figcaption><strong>Fig. 34.5.</strong> Table II: at the highest temperature, Wien's formula falls short of the observed intensities by 40 to 50 percent of their value (p. 171). <a href="https://archive.org/details/verhandlungende01goog/page/n181">Internet Archive</a></figcaption>
</figure>
#### 5. A test that needs no scale

The factor that joins the sylvite readings to the fluorite scale was found by matching to a computed curve. A reader can ask whether another factor would save Wien's formula. It would not, and the table shows it without any factor (this book's argument).

Suppose Wien's formula holds at one wavelength with any constants $C$ and $c$. From two temperatures $T_1<T_2$ and the two intensities $E_1$, $E_2$, equation (34.63) gives

$$c=\frac{\lambda\,\ln(E_2/E_1)}{1/T_1-1/T_2}.\tag{34.64}$$

The right side does not contain $C$, and a common factor of $E_1$ and $E_2$ drops out of it. If the formula is true, every pair of temperatures must give the same $c$. At 12.3 μ three pairs from the observed line give:

| pair | $E_1$, $E_2$ | $c$ from (34.64) | range allowed by the last printed digit |
|---|---|---|---|
| 287 and 700 | 0,040 and 0,49 | 14,990 | 14,860 to 15,130 |
| 700 and 1200 | 0,49 and 1,29 | 20,000 | 19,710 to 20,300 |
| 1200 and 1650 | 1,29 and 1,96 | 22,640 | 22,290 to 22,990 |

The three ranges do not overlap. So no choice of $C$ and $c$ makes Wien's formula pass through the observed values at 12.3 μ. The same fact can be put in one number. For Wien's formula

$$
\begin{gathered}
\frac{E(1650)}{E(287)}=\\
\exp\!\left[\frac c\lambda\left(\frac1{287}-\frac1{1650}\right)\right].
\end{gathered}\tag{34.65}
$$

With $c=14{,}700$ and $\lambda=12.3$ μ the right side is 31.2. The observed ratio is $1.96/0.040=49$, and the rounding of the two printed values allows 48.3 to 49.7.

The first pair gives a value within 2 percent of 14,700. At low temperatures the old formula is near the data, and the paper says so in the sentence that states the failure. Wien's values, it says, are entered to show that the equation represents black radiation of long waves at low temperatures, “während sie, wie schon erwähnt, bei den hohen Temperaturen vollständig versagt” (whereas, as already mentioned, it fails completely at the high temperatures, in this book's translation).[^342-15]

Could the temperatures be wrong? For Wien's formula with 14,700 to give 1,96 at 12.3 μ where it gives 1,23 at 1650 degrees, the true temperature would have to be about 4600 degrees (this book), an error of nearly 3000 degrees.

The columns of Table II show the same thing across wavelengths. Formula (34.64) applied to the observed values at 1200 and 1650 degrees gives 22,640, 24,410, 29,320, 29,440 and 31,080 for the five wavelengths. These differ from the printed 24800 to 31700, which were read from the curve at two other temperatures; the last printed digit alone leaves the value at 17.9 μ uncertain between 28,960 and 33,220. The authors conclude that the quantity $c$, rising fast with wavelength and temperature, “nicht als eine „Naturconstante“ betrachtet werden darf” (may not be regarded as a “constant of nature,” in this book's translation). In the next sentences they call the attempt of Paschen and Wanner to fix $c$ as exactly as possible premature and the stated precision illusory, and they withdraw the ground from the far-reaching conclusions that had been drawn from the Wien–Planck equation.[^342-16]

**The measured finding.** The equation is (34.62). The data are the figures and Tables II and III. The inference is that the spectrum between 12 and 18 μ does not follow (33.241) with any one value of $c$. The authors state no numerical uncertainty. They state these limits: a correction for the width of the slit, computed for the observed curves, nowhere exceeds 5 percent; this correction was left out of the absolute values, because its differences between temperatures and wavelengths do not exceed a few percent; the absorption factors of the prism can be found only approximately; and the differences at 15, 16.5 and 17.9 μ suggest that the air in the box still absorbs.[^342-17] None of these limits is near the 37 to 50 percent at issue. They do limit how sharply the data can choose between formulas that differ by a few percent.

#### 6. What all members of the family share

The four statements of this subsection are exact consequences of (34.61) with constant $C>0$, $c>0$ and $\nu>0$. The paper states the two formulas for the constants; the proofs are this book's.

**The displacement law.** Write $x=\lambda T$. Then $T^{5-\mu}\lambda^{-\mu}=T^5x^{-\mu}$, so

$$E=T^5\,\psi(\lambda T),\qquad\psi(x)=C\,x^{-\mu}e^{-c/x^{\nu}} .$$

This is the form (33.181), for every $\mu$ and $\nu$. The displacement law therefore cannot choose among the members.

**The maximum.** At fixed $T$, with $x=\lambda T$,

$$\lambda\,\frac{\partial\ln E}{\partial\lambda}=-\mu+\frac{c\,\nu}{x^{\nu}} .$$

Suppose $\mu>0$. The right side falls steadily from $+\infty$ to $-\mu$ as $x$ grows, so it vanishes once, and $E$ rises before that point and falls after it. The point is $x^\nu=c\nu/\mu$, that is

$$c=\frac{\mu}{\nu}\,(\lambda_mT)^{\nu}.\tag{34.66}$$

At this wavelength $c/x^\nu=\mu/\nu$, and the height is $E_m=C\,T^5x^{-\mu}e^{-\mu/\nu}$, so

$$C=E_mT^{-5}\,(\lambda_mT)^{\mu}\,e^{\mu/\nu}.\tag{34.67}$$

These are the two further lines that the paper prints with the formula. So every member has $\lambda_mT$ constant and $E_m$ proportional to $T^5$.

**Long waves and high temperatures.** As $\lambda T$ grows, $c/(\lambda T)^\nu$ goes to zero and the exponential to 1:

$$E\;\approx\;C\,T^{5-\mu}\lambda^{-\mu}\qquad(\lambda T\ \text{large}).\tag{34.68}$$

The ratio of the two sides goes to 1. At one wavelength the intensity therefore grows without bound if $\mu<5$, approaches a limit if $\mu=5$, and grows in proportion to $T$ only if $\mu=4$. Wien's formula has the limit $C\lambda^{-5}$. This was Rayleigh's objection to it (§34.1), and the form (34.1) is the case $\mu=4$.

**The total.** Put $y=c/(\lambda T)^{\nu}$. Then $\lambda=c^{1/\nu}y^{-1/\nu}/T$, and $y$ runs from $\infty$ to $0$ as $\lambda$ runs from $0$ to $\infty$. The substitution gives

$$
\begin{gathered}
\int_0^\infty E\,d\lambda\\
=\frac{C\,T^4}{\nu\,c^{(\mu-1)/\nu}}\int_0^\infty y^{\frac{\mu-1}{\nu}-1}e^{-y}\,dy\\
=\frac{C\,\Gamma\!\big(\tfrac{\mu-1}{\nu}\big)}{\nu\,c^{(\mu-1)/\nu}}\;T^4 .
\end{gathered}\tag{34.69}
$$

The integral is finite exactly when $\mu>1$. All four members meet this, and all four give the fourth power of the temperature.

So the three laws that had been confirmed on cavities, the fourth power, $\lambda_mT$ constant and $E_m\propto T^5$, hold for every member with $\mu>1$. The paper demands them first of its radiators: that a radiator obey them is the condition without which no conclusion on the form of the spectral equation can be drawn from its radiation.[^342-18] Since all four formulas obey them too, the three laws cannot choose among the four.

#### 7. The search for a formula

To choose, the authors ask more. A “usable” equation shall satisfy the three laws and, in addition, represent their fluorite observations of shorter waves with sufficient approximation. By a method of Lummer and Jahnke, three pairs of exponents do that: $(5;\,0.9)$, $(4.5;\,1.0)$ and $(4;\,1.2)$. This excludes the Wien–Planck pair $(5;\,1)$, and it excludes Rayleigh's $(4;\,1)$.[^342-19]

What is excluded here needs care. Rayleigh had proposed $\lambda^{-4}$ “when $\lambda\theta$ is great” and had added an exponential factor without an argument (§34.1). Lummer and Pringsheim test that factor together with $\lambda^{-4}$ as a formula for all waves. The part that fails their fluorite data is the whole formula; by (34.68) the pair $(4;\,1.3)$, which they keep, has the same behavior at long waves as Rayleigh's. Later in the paper they give their reason for setting it aside: it represents the observed curves at short waves worse than Wien's does.[^342-20]

The three usable pairs were then computed for the long waves and matched to the observations at 1000 degrees. Thiesen's pair followed the isochromates best of the three, though not completely. Further computation showed that $(4;\,1.3)$ does considerably better, and the authors say of it in spaced type: “Man kann die Isochromaten durch die beobachteten Punkte ohne Zwang so hindurchlegen, dass sie mit den Isochromaten für $\mu=4$ und $\nu=1{,}3$ auf der ganzen Länge coincidiren.” (The isochromates can be laid through the observed points without forcing in such a way that they coincide over their whole length with the isochromates for $\mu=4$ and $\nu=1.3$, in this book's translation.)[^342-21]

Why should a law with $\mu=4$ produce a rising $c$? A short computation, this book's, shows it. Define the local constant of an isochromate as the value that (34.64) gives for two neighboring temperatures, $c_{\rm loc}=-\lambda\,\partial\ln E/\partial(1/T)$. From (34.61), with $s=1/T$,

$$
\begin{gathered}
\ln E=\ln C-\mu\ln\lambda-(5-\mu)\ln s\\
{}-c\,\lambda^{-\nu}s^{\nu},
\end{gathered}
$$

and differentiation in $s$ gives

$$c_{\rm loc}=(5-\mu)\,\lambda T+c\,\nu\,(\lambda T)^{1-\nu}.\tag{34.70}$$

For Wien's pair this is the constant $c$. For any pair with $\mu<5$ the first term grows with $\lambda T$. At 12.3 μ:

| pair | $c_{\rm loc}$ at 287 degrees | $c_{\rm loc}$ at 1430 degrees |
|---|---|---|
| Wien | 14,700 | 14,700 |
| Thiesen | 15,000 | 22,020 |
| Rayleigh | 15,290 | 29,350 |
| (4; 1.3) | 14,660 | 24,470 |

The pair $(4;\,1.3)$ starts near Wien's value and rises; its local constant increases for every $\lambda T$ above 3380 μ·degree, and the data begin at 3530. Between 1193 and 1638 degrees it gives by (34.64) the values 24,070, 25,230, 27,420, 29,330 and 31,120 for the five wavelengths. The printed values of Table II, read from the observed curves, are 24800, 25300, 28600, 30400 and 31700: the largest difference is 4 percent. So the rise of $c$ in Table II, from 12.3 to 17.9 μ, is what one formula with fixed constants produces when its readings are forced into Wien's form. This is a check of consistency, not an independent test, since the exponents were chosen with these observations in view. The pair does not account for the values of 1899 at short waves: with it, (34.70) gives no local constant below about 14,660 at any wavelength and temperature (this book), but 13,510 had been found at 1.21 μ.

#### 8. What an isochromate can show

<figure id="fig34-6" class="fig drawn">
<a href="fig/isochromate-12um.svg"><img src="fig/isochromate-12um.svg" alt="Intensity at 12.3 micrometers against absolute temperature. The observed points rise from 0.040 at 287 degrees to 1.96 at 1650. Wien&#x27;s values rise only to 1.23, and a horizontal line marks the limit 2.5 that Wien&#x27;s formula cannot pass." width="600" height="675"></a>
<figcaption><strong>Fig. 34.6.</strong> Modern reconstruction. Lummer and Pringsheim, 1900, Table III at 12.3 μm: observed values (circles) and the printed Wien column (squares). The dashed curve is Wien's formula with c = 14700, scaled to the printed value at 287 degrees. The limit, 64.3 times that value, is computed in this book. </figcaption>
</figure>

The authors state the limit of their own method:

> “Wenn aber auch eine Gleichung die Form der Isochromaten richtig wiedergiebt, so braucht sie, falls das beobachtete Wellenlängengebiet ein beschränktes ist, noch nicht die richtige Spectralgleichung zu sein. Denn aus der Form einer Isochromate lassen sich auf die Gültigkeit der Spectralgleichung nur negative, keine positiven Schlüsse ziehen.”

(But even if an equation renders the form of the isochromates correctly, it need not yet be the right spectral equation, if the observed range of wavelengths is a limited one. For from the form of an isochromate only negative and no positive conclusions can be drawn on the validity of the spectral equation. This book's translation.)[^342-22]

The logic can be made exact (this book's proof). Grant the displacement law, $E=T^5\psi(\lambda T)$. The observations between 12.3 and 17.9 μ and between 287 and 1772 degrees, with the reference at 85 degrees that (34.62) subtracts, involve $\psi(x)$ only for $x$ between about 1000 and 31,700 μ·degree. Let $\psi$ agree with all of them. Take a smooth function $g\ge0$ that is zero for $x\ge1000$ and positive somewhere below. Then $\psi\,(1+g)$ agrees with the same observations, and it is a different law. A rejection therefore holds, if the readings and the premises are right; a fit leaves infinitely many laws open. The restriction to a family with two exponents narrows the choice, but it is an assumption of the search and not a result of the measurement.

How well do the named members fit the observed values of the third table? The paper compares by eye and by its own absolute scale. The following numbers are this book's: each formula was given one free factor, chosen so that the median of the ratio of formula to observed value over all 35 values is 1, with $\lambda_mT=2940$, and the deviation is formula over observed value, minus 1.

| pair | median size of the deviation | range |
|---|---|---|
| (4; 1.3) | 3.0 % | −8.3 to +8.8 % |
| Thiesen | 3.7 % | −10 to +14 % |
| Rayleigh | 15 % | −41 to +24 % |
| Wien | 22 % | −30 to +56 % |

So by this measure the chosen pair is the best of the four on these values. Its margin over Thiesen's formula is under 1 percent in the median, smaller than the limits that the authors name. The order also depends on the method. With the factor from least squares on the intensities themselves, the medians are 3.5 percent for Thiesen's pair and 4.2 percent for $(4;\,1.3)$.

### Consequence

The paper closes on this result: black radiation from 1 to 18 μ is best represented by (34.61) with $\mu=4$ and $\nu=1.3$. The authors attach two reservations. From 1200 degrees upward the formula does not reproduce their fluorite observations exactly, with small deviations that might vanish after corrections for selective reflection at the mirrors. And the second exponent may not be exact: “Vielleicht ist der wahre Wert von $\nu$ nicht genau 1,3, sondern etwas kleiner. Jedenfalls liegt er näher bei 1,3 als bei 1,2.” (Perhaps the true value of $\nu$ is not exactly 1.3 but somewhat smaller. In any case it lies nearer to 1.3 than to 1.2. This book's translation.) Measurements in the visible region are to decide it.[^342-23]

The paper gives no theory for either exponent. It states why $\mu=4$, $\nu=1.3$ is preferred, namely that it fits, and no reason why a black cavity should radiate so. Nothing in it says which entropy of a resonator would produce it. Planck's paper of 19 October 1900, which takes up that question, cites page 174 of this one; §34.3 begins twelve days before it, with what the longest waves showed.[^342-24]

## 34.3 Berlin, 7 to 19 October 1900. A second derivative

### Situation

On Sunday, 7 October 1900, Heinrich Rubens paid Planck a visit. This is known here from an account that G. Hettner printed 22 years later, in an article on the part that the work of Rubens had in Planck's formula. Hettner names no source for the visit and does not claim to have been there.

Planck's paper of March had obtained Wien's distribution law from a premise on $n$ resonators (§33.9). The same section showed that the function $\Phi=\gamma/U^2$, with a positive constant $\gamma$, obeys the second law and breaks the premise, and that the spectrum that belongs to it has an infinite total energy. By October the law that Planck had derived was in doubt: Lummer and Pringsheim had found that Wien's formula fails at long waves and high temperatures (§34.2). Rubens and Ferdinand Kurlbaum were measuring much longer waves, those that are left after repeated reflection from crystals. By Hettner's account,[^343-1]

> “Als am Sonntag, dem 7. Oktober 1900, Rubens mit seiner Frau bei Planck einen Besuch machte, kam das Gespräch auch auf die Messungen, mit denen Rubens beschäftigt war.”

In this book's translation: when Rubens with his wife paid Planck a visit on Sunday, 7 October 1900, the talk turned also to the measurements that occupied Rubens. Hettner continues that Rubens reported that for the longest waves a law held which Lord Rayleigh had lately put forward,

$$
E_{\lambda,T}=c_1\,\frac{T}{\lambda^4}\,e^{-c_2/\lambda T},
$$

so that a generally valid formula had to pass into this form for large $\lambda T$. Here $E_{\lambda,T}$ is the intensity per unit of wavelength, $c_1$ and $c_2$ are constants, and $T$ is the absolute temperature. The form is (34.5) of §34.1; Hettner's footnote warns that it is not the law later named after Rayleigh and Jeans. Planck, the account goes on, made a calculation at once:[^343-2]

> “Noch an demselben Abend teilte er Rubens diese Formel auf einer Postkarte mit, die dieser am nächsten Morgen erhielt. Ein oder zwei Tage darauf ging Rubens wieder zu Planck und konnte ihm die Nachricht bringen, daß die neue Formel vorzüglich mit seinen Beobachtungen stimme.”

In this book's translation: that same evening Planck sent Rubens the formula on a postcard, which Rubens received the next morning. One or two days later Rubens called on Planck again and could bring the news that the new formula agreed excellently with the observations. The postcard is known here from this article alone.

> **Question.** Which entropy joins the two limits, the one that Wien's formula describes and the one that the long waves show?

### Work

#### 1. The result, and its premises

<figure id="fig34-7" class="fig gallery">
<a href="img/vdpg-1900-p202-planck-formula-paper.jpg"><img src="img/vdpg-1900-p202-planck-formula-paper.jpg" alt="Planck&#x27;s improvement of Wien&#x27;s equation (p. 202; the pencil notes are a later reader&#x27;s)." width="1002" height="1500"></a>
<figcaption><strong>Fig. 34.7.</strong> Planck's improvement of Wien's equation (p. 202; the pencil notes are a later reader's). <a href="https://archive.org/details/verhandlungende01goog/page/n212">Internet Archive</a></figcaption>
</figure>

Let $U$ be the mean energy of a resonator of frequency $\nu$, and $S(U)$ its entropy. The temperature is defined by $1/T=dS/dU$. Planck's proposal of October 1900 is the first of the following three equations; the other two follow from it.

$$
\begin{gathered}
\frac{d^2S}{dU^2}=\frac{\alpha}{U(\beta+U)},\\
U=\frac{\beta}{e^{-\beta/\alpha T}-1},\\
E=\frac{C\lambda^{-5}}{e^{c_2/\lambda T}-1}.
\end{gathered}\tag{34.121}
$$

Here $\alpha$ and $\beta$ are constants with $\alpha<0$ and $\beta>0$, $E$ is the intensity at the wavelength $\lambda$ on a free scale, and $C$ and $c_2$ are constants.

*Premises.* The first equation is a choice and is not derived; it is taken to hold for every $U>0$. For the second, each positive temperature belongs to one finite energy of the resonator, and the temperature is positive at every energy. For the third, the relation (33.421) between a resonator and the radiation around it, and the displacement law (33.181) at all frequencies and temperatures, with the same form of the first equation for every frequency.

The print of 19 October contains the first equation and the third, with $c$ in place of $c_2$. The signs of $\alpha$ and $\beta$, the second equation and the two integrations are not in it. The parts below give the steps in this order: what the long waves ask of $S$, what Wien's formula asks, the choice, the two integrations, the displacement law, and two tests of what the choice costs.

#### 2. The long waves, and the second function of §33.9

Take first the function of §33.9, $\Phi=\gamma/U^2$. By (33.487) $\Phi$ stands for $-\tfrac35S''$, where a prime means a derivative with respect to $U$. So

$$
S''=-\frac{\kappa}{U^2},\qquad\kappa=\frac{5\gamma}{3}>0,
$$

and one integration gives $1/T=\kappa/U+K$, with a constant $K$. One premise fixes it: the temperature rises without limit as the energy does, so that $1/T\to0$ as $U\to\infty$. Then $K=0$ and $U=\kappa T$. The energy of the resonator is proportional to the temperature.

The constant $\kappa$ could still depend on the frequency. By (33.421) the spectrum is $u_\nu=8\pi\nu^2\kappa(\nu)\,T/c^3$, and by (33.181) it must be $\nu^3g(\nu/T)$, where $g$ is a function of one variable and $c$ is the speed of light. Put $x=\nu/T$. Then

$$
\frac{8\pi}{c^3}\,\kappa(\nu)=x\,g(x).
$$

The left side depends on $\nu$ alone and the right side on $x$ alone. Every pair of positive values of $\nu$ and $x$ occurs, with $T=\nu/x$. So both sides are one constant, $\kappa$ does not depend on the frequency, and with a constant $A$

$$
\begin{gathered}
u_\nu=A\,\nu^2T,\\
u_\lambda=u_\nu\,\frac{c}{\lambda^2}=A\,c^3\,\frac{T}{\lambda^4}.
\end{gathered}\tag{34.122}
$$

This is the form (34.1). It is the case of the spectrum of part 7 of §33.9 in which the temperature rises without limit as the energy does. It cannot be the law at all wavelengths: at a fixed temperature the measured intensity rises with the wavelength to a greatest value and falls again, and $T\lambda^{-4}$ only falls. It can be a limit.

#### 3. Wien's limit, and the choice

<figure id="fig34-8" class="fig drawn">
<a href="fig/reciprocal-curvature.svg"><img src="fig/reciprocal-curvature.svg" alt="Against the energy U of one resonator: a straight line, a parabola and their sum. Line and parabola cross at U equal to beta. The sum lies close to the line at small U; the parabola is the larger part at large U." width="600" height="675"></a>
<figcaption><strong>Fig. 34.8.</strong> Modern reconstruction. The quantity −1/S″ as Planck's choice of 19 October gives it: the line βU/κ (Wien's limit) plus the parabola U²/κ (long waves). The two parts are equal at U = β. </figcaption>
</figure>

The other limit was already Planck's own. By (33.241) and (33.491), Wien's distribution law belongs to a resonator entropy with $S''$ proportional to $-1/U$, with a factor that depends on the frequency. So the reciprocal of $-S''$ behaves in two ways. In Wien's region, at short waves and low temperatures, where the energy is small, it grows as $U$. At long waves and high temperatures, where the energy is large, it grows as $U^2$, by part 2.

The plainest function with both properties adds the two reciprocals. With Wien's factor written as $\kappa/\beta$,

$$
\begin{gathered}
-\frac{1}{S''}=\frac{\beta U}{\kappa}+\frac{U^2}{\kappa},\\
\text{that is,}\quad S''=-\frac{\kappa}{U(\beta+U)}.
\end{gathered}\tag{34.123}
$$

The second term divided by the first is $U/\beta$. It is small for $U\ll\beta$ and large for $U\gg\beta$, and $\beta$ is the energy at which the two are equal. Comparison with (34.121) gives $\alpha=-\kappa$.

To speak of reciprocals that add is this book's wording. The joining of the two limits is in Hettner's account of the calculation of 7 October, which writes the two second derivatives, $-\text{const}/U^2$ for large $U$ and $-\text{const}/U$ for small $U$, and then says that Planck had the very happy thought of joining the two formulas in one expression, $-\text{const}/U(U+\text{const})$.[^343-3]

Planck's print of 19 October argues differently and names one limit. After doubting the premise of March (§33.9), it says:[^343-4]

> “Im Verfolg dieses Gedankens bin ich schliesslich dahin gekommen, ganz willkürlich Ausdrücke für die Entropie zu construiren, welche, obwohl complicirter als der Wien'sche Ausdruck, doch allen Anforderungen der thermodynamischen und elektromagnetischen Theorie ebenso vollkommen Genüge zu leisten scheinen wie dieser.”

In this book's translation: following up this thought I have finally come to construct, quite arbitrarily, expressions for the entropy which, although more complicated than Wien's expression, still seem to satisfy all requirements of the thermodynamic and electromagnetic theory just as completely as it does. Among these expressions one struck Planck as coming nearest to Wien's in simplicity, and as worth testing, since Wien's does not suffice to represent all observations. It is the first equation of (34.121). A footnote gives the reason for starting from the second derivative: this quantity has a simple physical meaning.[^343-5] In (33.487) it is the factor that turns a change of energy and a distance from equilibrium into an increase of entropy.

Three grounds are printed for this expression among the others:[^343-6]

> “Er ist bei weitem der einfachste unter allen Ausdrücken, welche $S$ als logarithmische Function von $U$ liefern (was anzunehmen die Wahrscheinlichkeitsrechnung nahe legt) und welche ausserdem für kleine Werte von $U$ in den obigen Wien'schen Ausdruck übergehen.”

In this book's translation: it is by far the simplest of all expressions that yield $S$ as a logarithmic function of $U$ (which the calculus of probability suggests one should assume) and that, besides, pass into the above expression of Wien for small values of $U$. So the grounds are simplicity, a logarithm that probability suggests, and Wien's expression for small $U$. The text makes no count of anything. It gives no form of $S''$ for large $U$, and it does not name Rayleigh.

**Signs.** The print states none. They follow from concavity, $S''<0$, which the increase of entropy needed in §33.9, if it is asked for every $U>0$. For $\beta<0$ the product $U(\beta+U)$ changes its sign at $U=-\beta$, so $S''$ would be negative on one side only. For $\beta=0$ the choice is the long-wave form alone. So a concave function of the form (34.121) with both limits has $\beta>0$ and $\alpha<0$.

#### 4. The first integration

The gap in the print here is the integration itself. Write $\kappa=-\alpha$. The identity

$$
\frac{1}{U(\beta+U)}=\frac1\beta\left(\frac1U-\frac1{\beta+U}\right)
$$

turns (34.123) into $dS/dU=(\kappa/\beta)\ln[(\beta+U)/U]+K$. As $U\to\infty$ the logarithm tends to zero and $1/T$ tends to $K$. A positive $K$ would mean that no energy, however large, reaches the temperature $1/K$. A negative $K$ would make $1/T$ negative at large energies. The premise on the temperature excludes both, so $K=0$ and

$$
\frac1T=\frac{\kappa}{\beta}\,\ln\!\left(1+\frac{\beta}{U}\right).\tag{34.124}
$$

The right side falls steadily from infinity to zero as $U$ goes from zero to infinity. Each positive temperature therefore belongs to exactly one energy. Solving for it gives $1+\beta/U=e^{\beta/\kappa T}$, and this is the second equation of (34.121).

Both limits can now be read from the energy itself. Put $z=\beta/\kappa T$, so that $U=\beta/(e^z-1)$. For small $z$ one has $U=\kappa T-\beta/2$ up to terms that vanish with $z$: the long-wave form, less a fixed amount. For large $z$, $U$ is $\beta e^{-z}$ times $1/(1-e^{-z})$: Wien's form, with a factor that tends to one.

#### 5. The second integration

<figure id="fig34-9" class="fig gallery">
<a href="img/vdpg-1900-p204-formula.jpg"><img src="img/vdpg-1900-p204-formula.jpg" alt="The new formula in print (p. 204). The handwriting is a later reader&#x27;s." width="1002" height="1500"></a>
<figcaption><strong>Fig. 34.9.</strong> The new formula in print (p. 204). The handwriting is a later reader's. <a href="https://archive.org/details/verhandlungende01goog/page/n214">Internet Archive</a></figcaption>
</figure>

The print stops short of the entropy itself. Integrate (34.124) once more and choose the constant so that $S\to0$ as $U\to0$; a constant in an entropy has no physical meaning. The result is

$$
\begin{gathered}
S=\kappa\left[\left(1+\frac U\beta\right)\ln\!\left(1+\frac U\beta\right)\right.\\
\left.{}-\frac U\beta\,\ln\frac U\beta\right].
\end{gathered}\tag{34.125}
$$

*Proof.* With $y=U/\beta$, the derivative of the bracket with respect to $y$ is $\ln(1+y)+1-\ln y-1=\ln(1+1/y)$. Multiplied by $\kappa\,dy/dU=\kappa/\beta$ it is the right side of (34.124). Both terms of the bracket tend to zero with $y$. ∎

This function rises with the energy, since $1/T>0$, and it is concave, since (34.123) is negative. It is a logarithmic function of $U$, as the first ground asks. §34.5 obtains a function of this form from a count, (34.249).

The theorem of §33.9, part 4, asks only that $S$ be concave and differentiable for positive energies. So for this entropy of the resonator, with the entropy of the rays defined from it by (33.486), the total entropy never decreases, for all rays of the natural field of that section whose intensities lie between two positive bounds. The print says that its expressions seem to satisfy the requirements. For this one requirement the theorem, which is this book's, turns “seem” into a proof.

#### 6. The displacement law

The third equation of (34.121) needs to know how $\alpha$ and $\beta$ depend on the frequency. A footnote of the print states the displacement law for the resonator, $S=f(U/\nu)$, and adds that Planck will set this out on another occasion.[^343-7] This book proved it in §33.9, part 8: if the spectrum has the form (33.181) with a function $g$ that is differentiable and falls strictly, then $S=\Sigma(U/\nu)$, up to a term that does not depend on $U$. Here $U$ rises with $T$ at each frequency, by (34.124), so the premise on $g$ asks nothing new.

The term in $\nu$ alone drops out of $S''$. So $S''=\Sigma''(y)/\nu^2$ with $y=U/\nu$, and with (34.121), for every $y>0$ and every $\nu$,

$$
\frac{1}{\Sigma''(y)}=\frac{U(\beta+U)}{\alpha\nu^2}=\frac{\beta}{\alpha\nu}\,y+\frac{1}{\alpha}\,y^2.
$$

The left side does not contain $\nu$. A polynomial in $y$ has one set of coefficients, so $1/\alpha$ and $\beta/\alpha\nu$ do not contain $\nu$ either:

$$
\alpha=-\kappa,\qquad\beta=\beta_1\,\nu,\tag{34.126}
$$

where $\kappa$ and $\beta_1$ are positive constants, the same for all resonators. Conversely, with (34.126) the energy is $U=\beta_1\nu/(e^{\beta_1\nu/\kappa T}-1)$, which is $\nu$ times a function of $\nu/T$, and (33.181) holds. In §34.5 the constant $\beta_1$ is written $h$, and $\kappa$ is written $k$. Neither letter is in the print of October.

#### 7. The spectrum

By (33.421), $u_\nu=8\pi\nu^2U/c^3$. The energy between two frequencies is the energy between the two wavelengths that belong to them, so $u_\lambda=u_\nu\,c/\lambda^2$. With $\nu=c/\lambda$,

$$
u_\lambda=\frac{8\pi\beta_1 c\,\lambda^{-5}}{e^{c_2/\lambda T}-1},\qquad c_2=\frac{\beta_1c}{\kappa}.\tag{34.127}
$$

The measured intensity of a black body is proportional to $u_\lambda$, and on a free scale the factor $8\pi\beta_1c$ becomes a constant $C$. This is the third equation of (34.121). The print gives it with these words before it: from the relation $dS/dU=1/T$ and Wien's displacement law one obtains from the expression above the formula of radiation with two constants.[^343-8] The two constants are $C$ and the one written $c$, which is the $c_2$ of this book and not the speed of light. The unit of $c_2$ is that of a wavelength times a temperature.

#### 8. What becomes of the premise on $n$ resonators

Planck's paper of March asked that a system of $n$ equal resonators have the same function $\Phi$ as one of them, $\Phi(nU)=\Phi(U)/n$, as in (33.490). For the new entropy, $\Phi=-\tfrac35S''=\tfrac35\,\kappa/U(\beta+U)$, and therefore

$$
\frac{n\,\Phi(nU)}{\Phi(U)}=\frac{\beta+U}{\beta+nU}.\tag{34.128}
$$

The premise asks that this be 1. For $n\ge2$ it is less than 1 at every positive energy; for $n=10$ and $U=\beta$ it is $2/11$. It tends to 1 as $nU/\beta\to0$, in Wien's region, and to $1/n$ as $U/\beta\to\infty$, which is the case of $\gamma/U^2$. So the premise is nearly true where Wien's formula is nearly true. The failure does not collide with the second law: by part 6 of §33.9 the premise is not a consequence of that law.

#### 9. The choice is not forced

The two limits, concavity and the displacement law do not fix the function. The following is this book's; no discussion of it was found in the pages read for this chapter. Take any number $p>0$ and put

$$
\begin{gathered}
S_p''\\
=-\frac{\kappa}{U\,(\beta^p+U^p)^{1/p}},\\
\beta=\beta_1\nu.
\end{gathered}\tag{34.129}
$$

The case $p=1$ is Planck's. Each $S_p$ is concave. The ratio of $-1/S_p''$ to $\beta U/\kappa$ tends to 1 as $U/\beta\to0$, and its ratio to $U^2/\kappa$ tends to 1 as $U/\beta\to\infty$: the same two limits. Integrate from $U$ to infinity with $1/T\to0$ there, and substitute $w=\beta/x$ for the variable $x$ of the integral:

$$
\begin{gathered}
\frac1T=\kappa\int_U^\infty\frac{dx}{x\,(\beta^p+x^p)^{1/p}}\\
=\frac{\kappa}{\beta}\,F_p\!\left(\frac{\beta}{U}\right),\\
F_p(z)=\int_0^z\frac{dw}{(1+w^p)^{1/p}}.
\end{gathered}\tag{34.130}
$$

The function $F_p$ rises from zero and grows without limit, since its integrand is positive and tends to $1/w$. So each positive temperature again belongs to one energy. That energy depends on $T$ through $\beta/\kappa T=\beta_1\nu/\kappa T$, and $U$ is $\nu$ times a function of $\nu/T$: the displacement law holds.

The functions differ. Let $p>q>0$, $w>0$ and $M=(1+w^p)^{1/p}$. The two numbers $1/M$ and $w/M$ are smaller than 1 and their $p$-th powers add to 1. A number below 1 grows when its exponent is lowered from $p$ to $q$, so their $q$-th powers add to more than 1. Hence $M<(1+w^q)^{1/q}$. So $F_p(z)>F_q(z)$ for every $z>0$. Since $F_p(\beta/U_p)=\beta/\kappa T=F_q(\beta/U_q)$, the energy $U_p$ is larger than $U_q$ at every temperature. The spectra are different at every frequency. ∎

The case $p=2$ can be written out. There $F_2(z)=\ln\!\big(z+\sqrt{1+z^2}\big)$ and

$$
U=\frac{\beta}{\sinh(\beta/\kappa T)}.
$$

At long waves it tends to $\kappa T$, as Planck's does. At short waves it tends to $2\beta e^{-\beta/\kappa T}$, twice Planck's value with the same exponent. So the second derivative in its two limits does not fix the ratio between the constant of Wien's law and the constant of the long waves. That ratio comes from the integral over all energies between. Measurements on one scale in both regions can decide it; the limits alone cannot. The entropy of this case is also built from logarithms, with square roots inside them. Planck's ground for (34.121) is that it is the simplest such expression. Simplicity is a ground for a choice, not a proof of it.

### Consequence

<figure id="fig34-10" class="fig gallery">
<a href="img/vdpg-1900-p181-minute-19-october.jpg"><img src="img/vdpg-1900-p181-minute-19-october.jpg" alt="The meeting of 19 October 1900." width="1002" height="1500"></a>
<figcaption><strong>Fig. 34.10.</strong> The meeting of 19 October 1900. <a href="https://archive.org/details/verhandlungende01goog/page/n191">Internet Archive</a></figcaption>
</figure>


<figure id="fig34-11" class="fig gallery">
<a href="img/warburg-pape-study-c1903.jpg"><img src="img/warburg-pape-study-c1903.jpg" alt="Emil Warburg, study by William Pape (about 1900-1905)." width="727" height="1024"></a>
<figcaption><strong>Fig. 34.11.</strong> Emil Warburg, study by William Pape (about 1900-1905). <a href="https://commons.wikimedia.org/wiki/File:William_Pape_-_Portraitstudie_Prof._Emil_Warburg,_Physiker._Entwurf_zu_dem_verschollenen_Gem%C3%A4lde_%22Letzte_Sitzung_der_Preu%C3%9Fischen_Akademie_der_Wissenschaften_im_alten_Haus%22_-_BG-M_12043-12_-_Berlinische_Galerie.jpg">Wikimedia Commons</a></figcaption>
</figure>
On Friday, 19 October 1900, the German Physical Society met in Berlin with Emil Warburg in the chair. The minutes record that F. Kurlbaum reported, from experiments made jointly with H. Rubens, on the emission of long waves by the black body, and that[^343-9]

> “Bei der sich an diesen Vortrag anschliessenden lebhaften Discussion spricht Hr. M. Planck über eine Verbesserung der Wien'schen Spectralgleichung.”

In this book's translation: in the lively discussion that followed this talk, M. Planck spoke on an improvement of Wien's spectral equation. Planck's text is thus a contribution to a discussion. It begins with the results that Kurlbaum had just reported. They had, it says, emphatically confirmed the assertion first made by Lummer and Pringsheim that Wien's law does not have the general meaning that had been ascribed to it from several sides, and has at most the character of a limiting law, whose very simple form comes only from a restriction to short wavelengths or low temperatures. A footnote adds that Friedrich Paschen, too, had written to Planck of noticeable departures from that law which Paschen had found lately. Planck then states what Planck had held before: “Da ich selber die Ansicht von der Notwendigkeit des Wien'schen Gesetzes auch an dieser Stelle vertreten habe” (since I myself have maintained, before the Society also, the view that Wien's law is necessary, in this book's translation; §33.9).[^343-10]

For the new formula the claim was limited:[^343-11]

> “welche, soweit ich augenblicklich sehen kann, den Gang der seither publicirten Beobachtungszahlen ebenso befriedigend wiedergiebt, wie die besten bisher aufgestellten Spectralgleichungen, nämlich die von Thiesen, die von Lummer-Jahnke und die von Lummer-Pringsheim. (Wird an einigen Zahlen erläutert.)”

In this book's translation: which, as far as I can see at the moment, reproduces the course of the observed numbers published so far as satisfactorily as the best spectral equations set up until now, namely those of Thiesen, of Lummer and Jahnke and of Lummer and Pringsheim. (Illustrated by some numbers.) The numbers are not printed. The claim is equality with the best formulas, not superiority. The other formulas belong to the family (34.61). For the last of the three the footnote cites p. 174 of the September paper (§34.2). That page gives the name of Lummer and Jahnke to the pair $(4;\,1.2)$ and introduces the pair $(4;\,1.3)$ as related to it; p. 178 of the same paper calls the formula with $(4;\,1.3)$ that of Lummer and Jahnke. Planck closes by calling the new formula the simplest, next to Wien's, from the standpoint of the electromagnetic theory of radiation. The text of 19 October has no constant $h$ or $k$, no element of energy and no count.

Hettner gives the same order of events at the end: on that Friday Kurlbaum reported on the measurements, and Planck followed with the formula and showed by some numerical examples that it agreed with the observations.[^343-12] Planck's own recollection, printed in 1943, has another day for the comparison. By it, Rubens called on Planck on the morning after the session and said that in the night after its close Rubens had compared the formula closely with the measured data and had found satisfactory agreement everywhere.[^343-13] Hettner places a report of agreement one or two days after 7 October, before the session; Planck places one on the morning after the session. Each account stands on its teller.

The experiments that were to judge the formula were also older than the formula. Rubens and Kurlbaum wrote, in a paper presented to the Berlin Academy on 25 October, that Planck had given a fifth formula after their experiments were already concluded.[^343-14] And the share of the experiments was described in more than one way. In a paper presented to the Society on 1 March 1901, Lummer and Pringsheim wrote of the isochromates, the curves of intensity against temperature at one wavelength, which they had found to be curved:[^343-15]

> “Auf Grund unserer Versuche und in Anlehnung an seine Theorie hat neuerdings M. Planck die Spectralgleichung Wien's durch die folgende ersetzt”

In this book's translation: on the basis of our experiments and in connection with his theory, M. Planck has lately replaced Wien's spectral equation by the following one.

So on the evening of 19 October the formula had two constants and, in print, three grounds that were not a derivation. Other formulas with two or more constants described the published numbers about as well, by its author's own account. Longer waves could tell some of them apart. What Rubens and Kurlbaum set beside their measurements at 51 μ is the subject of §34.4.

## 34.4 Berlin, 25 October 1900. Fifty-one microns

### Situation

<figure id="fig34-12" class="fig gallery">
<a href="img/charlottenburg-hochschule-1892-front.jpg"><img src="img/charlottenburg-hochschule-1892-front.jpg" alt="The Technische Hochschule in Charlottenburg in 1892." width="1500" height="1345"></a>
<figcaption><strong>Fig. 34.12.</strong> The Technische Hochschule in Charlottenburg in 1892. <a href="https://commons.wikimedia.org/wiki/File:Technische_Hochschule_Berlin_(1892)_-_Hauptgeb%C3%A4ude_%C3%B6stliche_Seite.jpg">Wikimedia Commons</a></figcaption>
</figure>

<figure id="fig34-13" class="fig gallery">
<a href="img/charlottenburg-hochschule-1892-hall.jpg"><img src="img/charlottenburg-hochschule-1892-hall.jpg" alt="Entrance hall of the Technische Hochschule (1892)." width="1500" height="1420"></a>
<figcaption><strong>Fig. 34.13.</strong> Entrance hall of the Technische Hochschule (1892). <a href="https://commons.wikimedia.org/wiki/File:Technische_Hochschule_Berlin_(1892)_-_Hauptgeb%C3%A4ude._Eintrittshalle_an_der_Vorderseite.jpg">Wikimedia Commons</a></figcaption>
</figure>

On 25 October 1900, six days after the session of the Physical Society (§34.3), Friedrich Kohlrausch laid before the Berlin Academy a paper by Heinrich Rubens and Ferdinand Kurlbaum on the emission of long heat waves by the black body. The part of the proceedings that contains it was issued on 1 November.[^344-1] Rubens had been a professor at the Technische Hochschule in Charlottenburg since May of that year. Kurlbaum worked at the Physikalisch-Technische Reichsanstalt, which Kurlbaum had joined in 1891 in the optical laboratory under Lummer.[^344-2]

The order of events matters for what the measurements can show. The observations were concluded before Planck gave the formula, as the authors say (§34.3); the longer version of 1901 says that they were concluded in essence.[^344-3] The results for one of the two crystals had also been public since 18 September, when Pringsheim presented them at Aachen (§34.2).[^344-4] Earlier still, H. Beckmann had measured the long waves from fluorite, in a dissertation of 1898 at Tübingen that was made at the suggestion of one of the two authors. Beckmann had found that Wien's formula could not render the readings with the constant $c=14{,}500$ of the short waves and had needed $c=26{,}000$. The readings ran only from the temperature of solid carbon dioxide to about 600 °C, too short a range, the authors say, to separate the laws.[^344-5]

> **Question.** Which of the five formulas then in print gives the temperature law of the longest waves?

### Work

<figure id="fig34-14" class="fig gallery">
<a href="img/annalen-1901-p649-rubens-kurlbaum.jpg"><img src="img/annalen-1901-p649-rubens-kurlbaum.jpg" alt="Rubens and Kurlbaum test the radiation laws (1901)." width="961" height="1500"></a>
<figcaption><strong>Fig. 34.14.</strong> Rubens and Kurlbaum test the radiation laws (1901). <a href="https://archive.org/details/sim_annalen-der-physik_1901_4_4/page/n2">Internet Archive</a></figcaption>
</figure>

#### 1. The result

At wavelengths of 24 to 51 μ, the authors find, the intensity curve is bent upward at low temperatures, and above 0 °C it is straight: between 0 and 1500 °C the radiation grows, within the limit of error, in proportion to the difference of temperature between the radiating body and the body that receives the radiation.[^344-6] With $D$ for the reading and $T_s=293$ degrees absolute for the receiving side,

$$
\begin{gathered}
D(T)\;\propto\;T-T_s\\
(T\ge 273\ \text{degrees absolute}),
\end{gathered}\tag{34.181}
$$

within the errors of the experiment. This is a statement about readings, not a law derived from anything. A formula for the spectrum of black radiation must give it at these wavelengths.

#### 2. Residual rays

<figure id="fig34-15" class="fig gallery">
<a href="img/annalen-1901-p655-fig1-residual-rays.jpg"><img src="img/annalen-1901-p655-fig1-residual-rays.jpg" alt="The path of the rays over the crystal faces (Fig. 1)." width="961" height="1500"></a>
<figcaption><strong>Fig. 34.15.</strong> The path of the rays over the crystal faces (Fig. 1). <a href="https://archive.org/details/sim_annalen-der-physik_1901_4_4/page/n8">Internet Archive</a></figcaption>
</figure>

A prism cannot reach these wavelengths with enough light. The method used in its place rests on a property of some crystals: in a narrow band of the infrared they reflect almost as a metal does, and elsewhere they reflect weakly. Radiation that has been reflected several times from such surfaces keeps the band and loses the rest. The reason is one line, this book's. Let a surface reflect the fraction $r_1$ inside the band and the smaller fraction $r_2$ outside it. After $n$ reflections the two parts are multiplied by $r_1^n$ and $r_2^n$, so their ratio is multiplied by

$$\left(\frac{r_1}{r_2}\right)^{n},\tag{34.182}$$

which grows without limit as $n$ grows, while the band itself loses light only as $r_1^n$. What is left are the **residual rays** (Reststrahlen). Fluorite gives a band with two maxima, at 24.0 and 31.6 μ; four surfaces are enough. The authors treat the band as two sharp wavelengths, and give the second a weight of $1.2^4$, which they print as 2.0, because each surface reflects it nearly 1.2 times as well. Rock salt gives a band with a mean wavelength of 51.2 μ.[^344-7]

The rock salt band is weak against the total radiation of the source, and here the purification met a limit. With five surfaces the stray heat was still 10 percent of the reading at a source temperature of 600 °C; a sixth surface reduced it to “etwa 1/20”, as printed, without saying of what, but at 1474 °C it was again nearly 8 percent. The authors did not add a further surface. They measured the stray part with a plate of rock salt, which absorbs the residual rays entirely and passes 90 percent of the rest, and subtracted it. With fluorite the stray part at 1472 °C was 2.5 percent, and was measured and subtracted in the same way. Their remark on why it grows is worth a formula. The stray heat is composed nearly like the total radiation and so grows as $T^4$, while the residual rays grow about as $T$. Their ratio therefore grows as

$$\frac{\text{stray}}{\text{band}}\;\propto\;T^{3}.\tag{34.183}$$

A correction that is small at 600 °C is not small at 1500 °C.[^344-8]

**The apparatus.** The radiation left the black body $K$ through a water-cooled diaphragm $D_1$, 1 cm across and held at 20 °C, passed a second diaphragm and a double-walled shutter $S$ cooled from the same water supply, was reflected from the crystal surfaces $P_1$ to $P_4$, and was gathered by a silvered concave mirror $M$ onto a thermopile $T$. The thermopile fed an armored galvanometer whose sensitivity could be checked at any time.[^344-9]

**Six black bodies.** Body I was surrounded by liquid air; II was filled with solid carbon dioxide and ether; III was heated by steam; IV was heated electrically and was the body used for fluorite from 300 to 1500 °C. The rock salt band was too weak for this arrangement. For it the authors removed the diaphragm $D_1$ and set I, II and III directly before $D_2$. IV, with an opening of only 12 mm, had to stay behind $D_1$, so they built two more electrically heated bodies with openings of 30 mm: V, of Marquardt mass wound with platinum band, for 300 to 1500 °C, and VI, of iron blackened with iron oxide and heated by a nickel spiral, used from 300 to 600 °C. From 500 °C on IV served as a control for rock salt. Its deflections were 7.5 times smaller than with V and VI and were multiplied by this factor, which was fixed by making IV and V agree near 1000 °C. The temperatures of the electrically heated bodies were read with a Le Chatelier thermocouple on the determinations of Holborn and Day.[^344-10]

With these means the product $\lambda T$ reached about $51.2\times1773=90{,}800$ μ·degree. The largest value in the prism measurements of Lummer and Pringsheim was $17.9\times1772=31{,}700$. The factor is 2.9, the authors' “threefold”.[^344-11]

#### 3. Turning the reading into an intensity

**The measurement equation.** Take these premises: the deflection is proportional to the difference of the powers that reach the thermopile with the shutter open and closed; the shutter radiates as a black body at $T_s=293$; the stray part has been removed; and the response of the surfaces and the thermopile, $w(\lambda)$, does not depend on the temperature of the source. Then

$$
\begin{gathered}
D(T)=K\int_{\text{band}}\big[E(\lambda,T)\\
{}-E(\lambda,T_s)\big]\,w(\lambda)\,d\lambda,
\end{gathered}\tag{34.184}
$$

with one constant $K$ of the apparatus. The authors compare formulas with readings in the following way. Each band is replaced by one or two wavelengths $\lambda_j$ with weights $w_j$, and each formula is fixed so that it agrees with the reading at 1000 °C, set at 132 units. So the quantity in every column of their tables is

$$
\begin{gathered}
E_{\rm tab}(T)=132\;\frac{f(T)-f(293)}{f(1273)-f(293)},\\
f(T)=\sum_j w_j\,E(\lambda_j,T).
\end{gathered}\tag{34.185}
$$

For fluorite the sum has the two terms $E(24.0,T)+2.0\,E(31.6,T)$. That the columns were computed this way is this book's inference; the print gives the two wavelengths and the weight but not the rule, and the rule reproduces the columns.[^344-12]

The front constant $C$ of a formula and the constant $K$ both cancel in (34.185). The test is therefore a test of the shape of the curve against temperature, not of the absolute intensity. The matching point is a choice, and the authors say what it does: the point at 1000 °C was chosen so that the deviations appear as small as possible, and if all curves were made to coincide at 1500 °C, the deviations would be considerably larger.[^344-13]

#### 4. Five formulas

<figure id="fig34-16" class="fig gallery">
<a href="img/annalen-1901-p652-fifth-formula.jpg"><img src="img/annalen-1901-p652-fifth-formula.jpg" alt="Planck&#x27;s formula enters as the fifth (p. 652)." width="961" height="1500"></a>
<figcaption><strong>Fig. 34.16.</strong> Planck's formula enters as the fifth (p. 652). <a href="https://archive.org/details/sim_annalen-der-physik_1901_4_4/page/n5">Internet Archive</a></figcaption>
</figure>

The authors set side by side the formulas of Wien, of Thiesen, of Rayleigh, of Lummer and Jahnke with $\mu=4$ and $\nu=1.3$, and of Planck. Each contains a constant $c$ of its exponent, which they fix from the position of the maximum with $\lambda_mT=2890$ μ·degree.[^344-14]

| | formula $E=$ | $c$ from $\lambda_mT$ | $c$ for 2890 |
|---|---|---|---|
| (1) Wien | $C\lambda^{-5}e^{-c/\lambda T}$ | $5\,\lambda_mT$ | 14,450 |
| (2) Thiesen | $C\lambda^{-5}\sqrt{\lambda T}\,e^{-c/\lambda T}$ | $4.5\,\lambda_mT$ | 13,005 |
| (3) Rayleigh | $C\lambda^{-5}\,\lambda T\,e^{-c/\lambda T}$ | $4\,\lambda_mT$ | 11,560 |
| (4a) Lummer and Jahnke | $C\lambda^{-5}\,\lambda T\,e^{-c/(\lambda T)^{1.3}}$ | $\frac{4}{1.3}(\lambda_mT)^{1.3}$ | 97,100 |
| (5) Planck | $C\lambda^{-5}/(e^{c/\lambda T}-1)$ | $4.965\,\lambda_mT$ | 14,349 |

The first four are members of the family (34.61); the fifth is the last equation of (34.121). The number 4.965 is the position of Planck's maximum, derived with (34.373) in §34.7. All five satisfy the three laws that had been confirmed on cavities, as the authors say. For the first four this is shown in §34.2, (34.66), (34.67) and (34.69). Planck's formula has the form $T^5\psi(\lambda T)$ with $\psi(x)=Cx^{-5}/(e^{c/x}-1)$, which gives the displacement law and with it $\lambda_mT$ constant and $E_m\propto T^5$; the substitution $\lambda T=x$ then gives a total proportional to $T^4$.[^344-15]

For small values of $\lambda T$ the five differ little. They part at long waves and high temperatures.

#### 5. What each predicts at long waves

At one wavelength let $c/\lambda T$ be small. The exponential $e^{-c/\lambda T}$ goes to 1 and the first three formulas go to $C\lambda^{-5}$ times $1$, $\sqrt{\lambda T}$ and $\lambda T$. So, as the authors state, the isochromate of Wien tends to a constant, that of Thiesen grows as $\sqrt T$, and those of Rayleigh, of Lummer and Jahnke and of Planck grow as $T$:[^344-16]

$$
\begin{gathered}
\text{Wien}\to\text{const},\\
\text{Thiesen}\to\text{const}\cdot\sqrt T,\\
\text{Rayleigh, Lummer–Jahnke,}\\
\text{Planck}\to\text{const}\cdot T.
\end{gathered}\tag{34.186}
$$

By (34.181) the last three have the right limit. The limit does not say how fast it is reached, and the tables do not reach it. The next term does, and here the computation is this book's.

**Rayleigh.** For $x>0$ one has $1-x<e^{-x}<1-x+x^2/2$. With $x=c/\lambda T$ and after multiplication by $T$,

$$
\begin{gathered}
T-\frac c\lambda\;<\;T\,e^{-c/\lambda T}\\
<\;T-\frac c\lambda+\frac{c^2}{2\lambda^2T}.
\end{gathered}\tag{34.187}
$$

**Planck.** The corresponding bounds are

$$
\begin{gathered}
\frac1x-\frac12\;<\;\frac{1}{e^x-1}\\
<\;\frac1x-\frac12+\frac{x}{12}\qquad(x>0).
\end{gathered}\tag{34.188}
$$

*Proof.* One has $1/(e^x-1)+\tfrac12=\tfrac12\coth(x/2)$. Put $u=x/2>0$. We show that $1/u<\coth u<1/u+u/3$. For the left side, set $g(u)=u\cosh u-\sinh u$. Then $g(0)=0$ and $g'(u)=u\sinh u>0$, so $g>0$, which is $\coth u>1/u$. For the right side, set $h(u)=(u^2+3)\sinh u-3u\cosh u$. Then $h(0)=0$, and differentiation gives $h'(u)=u^2\cosh u-u\sinh u=u\,g(u)>0$. So $h>0$. Division of $h>0$ by $3u\sinh u$ gives $\coth u<1/u+u/3$. Halving the two inequalities and putting $u=x/2$ gives (34.188). ∎

Multiplied by $c/\lambda$, with $x=c/\lambda T$, the bounds read

$$
\begin{gathered}
T-\frac{c}{2\lambda}\;<\;\frac{c}{\lambda}\,\frac{1}{e^{c/\lambda T}-1}\\
<\;T-\frac{c}{2\lambda}+\frac{c^2}{12\lambda^2T}.
\end{gathered}\tag{34.189}
$$

So at one wavelength Planck's formula tends to a straight line in $T$ that does not pass through zero. At long waves it lies below the line through zero by half of $c/\lambda$; Rayleigh's lies below by the whole of $c/\lambda$. At 51.2 μ the two offsets are 140 and 226 degrees. The term that is left out of Planck's line is at most 3.7 degrees at 1773, 12.5 at 523 and 22 at 293. The formula of Lummer and Jahnke behaves differently. Its offset, $T\big(1-e^{-c/(\lambda T)^{1.3}}\big)$, falls from 89 degrees at 293 to 61 at 1773 and in the long run dies away as $T^{-0.3}$.

Why, then, are the columns of Rayleigh and Planck so close? Take a reading that is exactly a straight line, $E=K(T-b)$, with any offset $b$. Put it into (34.185):

$$
\begin{gathered}
E_{\rm tab}(T)\\
=132\,\tfrac{(T-b)-(293-b)}{(1273-b)-(293-b)}\\
=132\,\frac{T-293}{980}.
\end{gathered}\tag{34.190}
$$

The offset $b$ cancels. A difference against the shutter, scaled at one point, cannot see where a straight line would cross zero. It sees only the curvature. On the pure line (34.190) every column would give 199.3 at 1773 degrees; the observed values there are 196.8 for rock salt and 201.5 for fluorite.

#### 6. The tables

<figure id="fig34-17" class="fig gallery">
<a href="img/annalen-1901-p659-fig2-curves.jpg"><img src="img/annalen-1901-p659-fig2-curves.jpg" alt="Fluorite: the points against four formulas (Fig. 2)." width="961" height="1500"></a>
<figcaption><strong>Fig. 34.17.</strong> Fluorite: the points against four formulas (Fig. 2). <a href="https://archive.org/details/sim_annalen-der-physik_1901_4_4/page/n12">Internet Archive</a></figcaption>
</figure>

The two tables of 25 October are printed again without change in 1901. The columns give the Celsius and the absolute temperature, the observed value, interpolated from the readings, and the five formulas.[^344-17]

**Table I, residual rays of fluorite, 24.0 and 31.6 μ.**

| t | T | observed | Wien | Thiesen | Rayleigh | Lummer–Jahnke | Planck |
|---|---|---|---|---|---|---|---|
| −273 | 0 | — | −42.4 | −20.7 | −10.7 | −17.8 | −15.4 |
| −188 | 85 | −15.5 | −41.0 | −20.2 | −10.5 | −17.5 | −15.0 |
| −80 | 193 | −9.4 | −26.8 | −14.0 | −7.4 | −11.5 | −9.3 |
| +20 | 293 | 0 | 0 | 0 | 0 | 0 | 0 |
| +250 | 523 | +30.3 | +50.6 | +35.7 | +25.3 | +30.0 | +28.8 |
| +500 | 773 | +64.3 | +88.9 | +71.8 | +58.3 | +64.5 | +62.5 |
| +750 | 1023 | +98.3 | +114.5 | +104 | +94.4 | +98 | +96.7 |
| +1000 | 1273 | +132 | +132 | +132 | +132 | +132 | +132 |
| +1250 | 1523 | +167 | +145 | +157.5 | +174.5 | +167 | +167.5 |
| +1500 | 1773 | +201.5 | +155 | +181 | +209 | +201 | +202 |
| ∞ | ∞ | — | +226 | +∞ | +∞ | +∞ | +∞ |

**Table II, residual rays of rock salt, 51.2 μ.**

| t | T | observed | Wien | Thiesen | Rayleigh | Lummer–Jahnke | Planck |
|---|---|---|---|---|---|---|---|
| −273 | 0 | — | −121.5 | −44 | −20 | −27 | −23.8 |
| −188 | 85 | −20.6 | −107.5 | −40 | −19 | −24.5 | −21.9 |
| −80 | 193 | −11.8 | −48.0 | −21.5 | −11.5 | −13.5 | −12.0 |
| +20 | 293 | 0 | 0 | 0 | 0 | 0 | 0 |
| +250 | 523 | +31.0 | +63.5 | +40.5 | +28.5 | +31 | +30.4 |
| +500 | 773 | +64.5 | +96 | +77 | +62.5 | +65.5 | +63.8 |
| +750 | 1023 | +98.1 | +118 | +106 | +97 | +99 | +97.2 |
| +1000 | 1273 | +132 | +132 | +132 | +132 | +132 | +132 |
| +1250 | 1523 | +164.5 | +141 | +154 | +167 | +165.5 | +166 |
| +1500 | 1773 | +196.8 | +147.5 | +175 | +202 | +198 | +200 |
| ∞ | ∞ | — | +194 | +∞ | +∞ | +∞ | +∞ |

This book recomputed the columns from the formulas with (34.185). Most cells agree with the print within about 1.5 units. Two do not. Rayleigh's value for fluorite at 1523 degrees is printed 174.5 and computes as 169.8; Wien's value for rock salt at 773 is printed 96 and computes as 98.3. Both cells stand unchanged in 1901, where a third table, for quartz at 8.85 μ, has another, 53,4 where the formula gives 52.1. The pages do not decide between a misprint and a slip of computation.[^344-18]

One statement of the paper the recomputation does not bear out fully. The authors say that with the single band at 24 μ in place of the two bands the curves would change by less than 1 mm above 0 °C. This book finds differences of up to 2.0 units for Wien's formula, 1.3 for Thiesen's, 1.5 for Rayleigh's and less than 1 for those of Lummer and Jahnke and of Planck; the units of the tables are about millimeters of rock salt deflection.[^344-19] Nothing in the comparison of the five turns on it.

#### 7. The comparison

<figure id="fig34-18" class="fig drawn">
<a href="fig/five-formulas-51um.svg"><img src="fig/five-formulas-51um.svg" alt="Two panels against temperature at 51.2 micrometers. Above, five formulas and seven readings: the curves of Wien and Thiesen bend away from the readings, the other three lie close to them. Below, formula minus reading for Rayleigh, Lummer and Jahnke, and Planck, all between minus 5 and plus 6." width="600" height="1050"></a>
<figcaption><strong>Fig. 34.18.</strong> Modern reconstruction. Rubens and Kurlbaum, rock salt: the readings (circles) and the five formulas as this book recomputes them, on a scale with 132 at 1273 degrees. Below, the three closest formulas minus the readings. Wien's curve differs by up to 88 and Thiesen's by up to 21, outside the lower panel. </figcaption>
</figure>

The authors compare by the figures and the tables. In the print of October the figures draw the formulas of Wien, Thiesen and Rayleigh and, in part, that of Lummer and Jahnke; Planck's is left out because it nearly coincides with the curve through the points. The figures shown here are from the print of 1901, which draws Planck's formula and leaves out that of Lummer and Jahnke.[^344-29] The following numbers are this book's: each formula was recomputed by (34.185) and compared with the seven observed values of each table other than the two fixed points. The table gives the root of the mean squared difference, in the units of the tables.

| formula | fluorite | rock salt |
|---|---|---|
| Wien | 27 | 46 |
| Thiesen | 10 | 14 |
| Rayleigh | 4.5 | 2.7 |
| Lummer and Jahnke | 1.0 | 1.9 |
| Planck | 1.5 | 1.7 |

The authors read the figures in this order: none of the formulas of Wien, Thiesen and Rayleigh renders the observations within the errors; Rayleigh's comes closest of the three and Wien's lies farthest off; the formula of Lummer and Jahnke departs very little, beyond the errors only at very low temperatures; and Planck's renders them well at all temperatures.[^344-20] The low temperatures separate the last two. For rock salt at 85 and 193 degrees the observed values are smaller than the recomputed ones of Lummer and Jahnke by 18 and 11 percent, and smaller than Planck's by 8 and 4 percent. The authors give the first difference as up to 20 percent.[^344-20]

With the quartz series of 1901 there is one more reservation: there the authors find small deviations from Planck's formula between 0 and 1000 °C, which appear to be systematic. In the printed table the observed value exceeds Planck's by 3.2 units at 800 degrees absolute and by 2.2 at 1100; by this book's recomputation, by 2.8 and 1.4.[^344-21]


<figure id="fig34-19" class="fig gallery">
<a href="img/annalen-1901-p660-fig3-rock-salt.jpg"><img src="img/annalen-1901-p660-fig3-rock-salt.jpg" alt="Rock salt: the same test (Fig. 3)." width="961" height="1500"></a>
<figcaption><strong>Fig. 34.19.</strong> Rock salt: the same test (Fig. 3). <a href="https://archive.org/details/sim_annalen-der-physik_1901_4_4/page/n13">Internet Archive</a></figcaption>
</figure>
#### 8. Can another constant save Wien's formula?

The constant $c$ of the table was fixed from the maximum. A defender of Wien's formula could ask for another, as Beckmann had. With rock salt one wavelength is involved, and each observed value then asks for its own constant. Put $u=c/\lambda$ and $\beta_T=1/293-1/T$. Wien's formula in (34.185) gives the ratio to the value at 1273 degrees as

$$R(u)=\frac{E_{\rm tab}(T)}{132}=\frac{e^{u\beta_T}-1}{e^{u\beta_{1273}}-1}.\tag{34.191}$$

For $T>293$ and $T\ne1273$ this ratio is monotone in $u$, so an observed value fixes at most one $c$. *Proof* (this book's). The derivative of $\ln R$ in $u$ is $p(\beta_T)-p(\beta_{1273})$, with $p(z)=z/(1-e^{-uz})$. The function $p$ rises with $z>0$, since the numerator of its derivative is $1-(1+uz)e^{-uz}>0$. So the sign of the derivative of $\ln R$ is the sign of $\beta_T-\beta_{1273}$: $R$ falls for $T<1273$ and rises for $T>1273$. ∎

Solved for the observed values of rock salt, (34.191) gives:

| $T$ | observed | $c$ required, μ·degree |
|---|---|---|
| 523 | 31.0 | 59,300 |
| 773 | 64.5 | 69,200 |
| 1023 | 98.1 | 77,400 |
| 1773 | 196.8 | 91,600 |

The last printed digit of the readings moves these values by less than 200. There is no one $c$. So Wien's formula fails at 51 μ for every choice of its two constants, under the premises of (34.184) and with a matched point at 1000 °C taken as exact. Beckmann could fit one constant because the range was short; the authors say so in a footnote.[^344-22]

The wavelength number is another input. With Lummer and Pringsheim's $\lambda_mT=2940$ in place of 2890, Planck's column for rock salt changes by at most 0.2 (this book). The verdict does not depend on it.

#### 9. The measured finding

The equation is (34.184) with (34.185). The data are Tables I and II, the series of figures for fluorite and rock salt, and, in 1901, the quartz series. The inference is (34.181): above 0 °C the readings grow as the difference of temperature, within the limit of error; so a formula for black radiation must give an intensity proportional to $T$ for very large wavelengths and temperatures, as those of Rayleigh, Lummer and Jahnke and Planck do. The authors state no error as a number. They state corrections for stray heat of 2.5 percent for fluorite and nearly 8 percent for rock salt at the highest temperatures, and say that the readings with body IV are much less exact than the others. By the table of this section the difference between Planck's formula and the readings has a root mean square of 1.1 to 1.3 percent of the value at 1000 °C (this book).[^344-23]

The finding does not decide the absolute intensity, since the scale was fitted. It does not decide between a law with a constant offset and one whose offset dies away, beyond what the low temperatures show. It does decide against Wien's formula and Thiesen's, with their constants taken from the maximum, and, by part 8, against Wien's with any constant.

### Consequence

<figure id="fig34-20" class="fig gallery">
<a href="img/sitzber-1900-p931-planck.jpg"><img src="img/sitzber-1900-p931-planck.jpg" alt="The fifth formula, added after the experiments (Academy, p. 931)." width="974" height="1500"></a>
<figcaption><strong>Fig. 34.20.</strong> The fifth formula, added after the experiments (Academy, p. 931). <a href="https://digilib.bbaw.de/digilib/Scaler?fn=/silo10/Bibliothek.tiff/10-sitz/1900-2/tif/&amp;dw=1100&amp;pn=230">BBAW digital library</a></figcaption>
</figure>

The verdict of 25 October has two parts. Of the three formulas with an intensity proportional to $T$, Rayleigh's cannot be the law, since Lummer and Pringsheim had shown that it fails at short wavelengths, and it also departs systematically from the readings of the authors. Of the other two the paper says: “Zur Wiedergabe der Lummer-Pringsheim'schen Beobachtungen, sowie der unserigen, sind die Gleichungen (4ᵃ und 5) beide wohl geeignet, doch verdient die Planck'sche, falls sie dasselbe leistet, ihrer grösseren Einfachheit wegen den Vorzug.” (Both equations (4a) and (5) are well suited to render the observations of Lummer and Pringsheim as well as ours, but Planck's deserves preference for its greater simplicity, if it achieves the same. This book's translation.)[^344-24]

The condition in that sentence is real. On 25 October the authors had compared Planck's formula with their own readings, not with those of Lummer and Pringsheim. This book has made that comparison with Table III of §34.2, one free factor for each formula, chosen as in §34.2. The median deviation of Planck's form from the observed values is 6.1 percent with $c=14{,}700$, five times 2940, and 3.9 percent with a lower value chosen for this book, $c=14{,}000$; with the constant of its own maximum, $4.965\cdot2940$, it is 5.4 percent. The formula of Lummer and Jahnke reaches 3.0 percent, and Wien's, with $c=14{,}700$, 22.2 percent. So on the data of the prisms Planck's formula is, at each of these three constants, a little farther from the readings than that of Lummer and Jahnke, and nearer than Wien's by factors of 3.6 to 5.8. The order depends on the constants. The smallest median of Planck's form, 2.2 percent, is at $c$ near 13,370, a constant chosen to fit these values; it would put the maximum at $\lambda_mT$ near 2690, short of the measured 2940. If the constant of each formula is chosen freely, the median is 2.2 percent for Planck's and 2.0 percent for that of Lummer and Jahnke. These values from the prisms do not separate the two formulas. In 1943 Planck recalled that Lummer and Pringsheim had at first believed to have found deviations and had soon withdrawn the objection, Pringsheim having told Planck that the deviations came from an error of computation.[^344-25]

The version of the paper received on 10 February 1901 drops the condition. Its last sentence on the two says that both render the observations of the authors well, and that Planck's deserves preference for its greater simplicity. A footnote adds that Planck has meanwhile derived the formula with the help of the electromagnetic theory of radiation and the calculus of probability.[^344-26] Rayleigh's footnote of 1902 to the note of June 1900, given in §34.1, records their confirmation and names Planck's formula.[^344-27]

So two formulas were left in October, and one of them was simpler. The authors preferred it for that reason. Neither their paper nor Planck's text of 19 October gives it a derivation. Planck gave one to the Physical Society on 14 December, and there cited their paper as a direct confirmation of the formula for very long waves.[^344-28] What that derivation counts is the subject of §34.5.

## 34.5 Berlin, 14 December 1900. A hundred elements among ten resonators

### Situation

<figure id="fig34-21" class="fig gallery">
<a href="img/vdpg-1900-p235-minute-14-december.jpg"><img src="img/vdpg-1900-p235-minute-14-december.jpg" alt="The meeting of 14 December 1900." width="1002" height="1500"></a>
<figcaption><strong>Fig. 34.21.</strong> The meeting of 14 December 1900. <a href="https://archive.org/details/verhandlungende01goog/page/n245">Internet Archive</a></figcaption>
</figure>

The German Physical Society met on Friday 14 December 1900. Warburg was in the chair at the start and Otto Lummer after him. The chairman reported the deaths of two members from outside Berlin, the professors of physics Anton Oberbeck of Tübingen and Eduard Ketteler of Münster, and those present rose in their memory. Planck then spoke twice, on the so-called paradox of Wien and after that on the theory of the law of energy distribution in the normal spectrum.[^345-1]

The formula of the second talk was eight weeks old (§34.3). Planck opened by saying why it had seemed usable in October: not only the apparently good agreement of the few numbers with the measurements, but mainly its simple build and the very simple logarithmic expression that it gives for the entropy of a resonator, which seemed to promise a general interpretation sooner than any other formula proposed, apart from Wien's, which the facts do not confirm. A footnote added that Heinrich Rubens and Ferdinand Kurlbaum had since confirmed it directly for very long waves (§34.4).[^345-2] Numbers that agree and an expression with logarithms are not a derivation. The talk set out to give one.

Its starting thought is stated in one sentence:[^345-3]

> “Entropie bedingt Unordnung, und diese Unordnung glaubte ich erblicken zu müssen in der Unregelmässigkeit, mit der auch im vollkommen stationären Strahlungsfelde die Schwingungen des Resonators ihre Amplitude und ihre Phase wechseln”.

In this book's translation: entropy requires disorder, and I believed I had to see this disorder in the irregularity with which the vibrations of the resonator change their amplitude and phase even in a perfectly steady field of radiation. The changes are slow against one period of vibration and fast against the time of a measurement. The constant energy of a steadily vibrating resonator is therefore a mean over time. Planck adds that it comes to the same thing to take the mean, at one instant, of the energies of a large number of like resonators in the same field, far enough apart not to act on each other directly.[^345-4]

The second reading gives something to count. If the entropy of one resonator depends on how energy is shared at one moment among many resonators, then it is a property of a distribution, and Ludwig Boltzmann had shown what a distribution has to do with the second law (§§28.4 to 28.6). Planck says that this led to a conjecture: that the entropy of a resonator could be calculated by introducing into the electromagnetic theory of radiation those considerations of probability[^345-4]

> “deren Bedeutung für den zweiten Hauptsatz der Thermodynamik Hr. L. Boltzmann zuerst aufgedeckt hat”,

whose importance for the second law of thermodynamics Mr. L. Boltzmann had been the first to uncover (this book's translation). The footnote names Boltzmann's paper of 1877, from its page 373. The conjecture, Planck continues, has been confirmed, at the price of a somewhat wider form of the hypothesis of natural radiation (§33.7).

Planck did not give the whole deduction. The talk promised instead “ein neues, ganz elementares Verfahren” (“a new, quite elementary procedure”, this book's translation), which, with no knowledge of any spectral formula or theory, gives with one constant of nature the share of each color in a given amount of energy, and with a second constant the temperature. The listeners were warned that much in it would seem arbitrary and laborious. Planck put no weight here on showing that the rules are necessary or easy to carry out, and put weight on their being clear and unambiguous.[^345-5]

> **Question.** In how many ways can energy be shared among many equal resonators, and what follows from the number?

### Work

<figure id="fig34-22" class="fig gallery">
<a href="img/vdpg-1900-p237-planck-first-page.jpg"><img src="img/vdpg-1900-p237-planck-first-page.jpg" alt="&quot;Zur Theorie des Gesetzes der Energieverteilung&quot; (p. 237)." width="1002" height="1500"></a>
<figcaption><strong>Fig. 34.22.</strong> "Zur Theorie des Gesetzes der Energieverteilung" (p. 237). <a href="https://archive.org/details/verhandlungende01goog/page/n247">Internet Archive</a></figcaption>
</figure>

#### 1. The two results, and their premises

The talk rests on a count. Let $P$ equal elements of energy be shared among $N$ resonators. A *complexion* is one full assignment: how many elements each numbered resonator has. The number of complexions is

$$
\mathfrak R=\frac{(N+P-1)!}{(N-1)!\,P!}.\tag{34.241}
$$

*Premises.* $N\ge1$ resonators that can be told apart by their numbers. $P\ge0$ elements of equal size that carry no numbers: an assignment is fixed by how many elements each resonator has, and the question which element it has does not arise. No upper limit on the number of elements that one resonator may have, short of $P$ itself.

From the count, four further premises lead to the radiation law. Let $U$ be the mean energy of one resonator of frequency $\nu$, $u_\nu$ the energy of the radiation per unit volume and unit frequency, and $T$ the absolute temperature. Then

$$
\begin{gathered}
U=\frac{h\nu}{e^{h\nu/kT}-1},\\
u_\nu=\frac{8\pi h\nu^3}{c^3}\,\frac{1}{e^{h\nu/kT}-1}.
\end{gathered}\tag{34.242}
$$

*Premises.* (i) The entropy of the resonators is $k\ln\mathfrak R$, up to an additive constant, with $k$ one constant for all frequencies. (ii) Every complexion is equally probable. (iii) The element of a resonator of frequency $\nu$ has the size $\varepsilon=h\nu$, with $h$ a second constant. (iv) $N$ is large, and $P/N$ is fixed and may be treated as a continuous variable. To these is added the relation (33.421), $u_\nu=8\pi\nu^2U/c^3$, taken from the electromagnetic theory of §33.8. Premise (iii) is laid down in this talk. It is not derived in it.

#### 2. The arrangement

<figure id="fig34-23" class="fig gallery">
<a href="img/vdpg-1900-p240-ten-resonators.jpg"><img src="img/vdpg-1900-p240-ten-resonators.jpg" alt="A hundred elements among ten resonators (p. 240)." width="1002" height="1500"></a>
<figcaption><strong>Fig. 34.23.</strong> A hundred elements among ten resonators (p. 240). <a href="https://archive.org/details/verhandlungende01goog/page/n250">Internet Archive</a></figcaption>
</figure>

Planck's system is a transparent medium, with speed of light $c$, inside mirror walls. In it, at suitable distances from each other, are many linear resonators: $N$ of frequency $\nu$, $N'$ of frequency $\nu'$, $N''$ of frequency $\nu''$, and so on, all the numbers $N$ large. The system holds a given total energy $E_t$, part of it radiation that travels in the medium and part vibration of the resonators. The question is how the energy is shared in the steady state, and what temperature the system then has.[^345-6]

The resonators are taken up first. By way of trial one gives the $N$ resonators of frequency $\nu$ an energy $E$, the $N'$ resonators of frequency $\nu'$ an energy $E'$, and so on, with

$$
E+E'+E''+\ldots=E_0<E_t.\tag{34.243}
$$

The rest, $E_t-E_0$, is left to the radiation. It remains to share $E$ among the $N$ resonators of its frequency. Here the print makes its step:[^345-7]

> “Wenn $E$ als unbeschränkt teilbare Grösse angesehen wird, ist die Verteilung auf unendlich viele Arten möglich. Wir betrachten aber — und dies ist der wesentlichste Punkt der ganzen Berechnung — $E$ als zusammengesetzt aus einer ganz bestimmten Anzahl endlicher gleicher Teile und bedienen uns dazu der Naturconstanten $h=6{,}55\cdot10^{-27}$ [erg × sec].”

In this book's translation: if $E$ is regarded as a quantity that can be divided without limit, the sharing is possible in infinitely many ways. But we regard $E$, and this is the most essential point of the whole calculation, as composed of a quite definite number of finite equal parts, and use for this the constant of nature $h=6.55\times10^{-27}$ erg·s.

The constant times the frequency gives the *energy element* $\varepsilon$, and the energy divided by the element gives the number of elements:[^345-8]

$$
\varepsilon=h\nu,\qquad P=\frac{E}{\varepsilon}.\tag{34.244}
$$

The value of $h$ is stated at this point without its source. Further on, Planck says that $h$ and $k$ come from the radiation law and from measurements by Kurlbaum and by Lummer and Pringsheim; §34.7 carries out that calculation.

The quotient $E/\varepsilon$ need not be a whole number. The print disposes of this in one sentence:[^345-8]

> “Wenn der so berechnete Quotient keine ganze Zahl ist, so nehme man für $P$ eine in der Nähe gelegene ganze Zahl.”

If the quotient so calculated is not a whole number, take for $P$ a whole number lying near it (this book's translation). If the number taken is one of the two neighbors of the quotient, the elements per resonator, $x=P/N$, change by less than $1/N$, which tends to zero as $N$ grows.

The words of the rule should be kept as they stand. They say that the energy of a *group* of resonators of one frequency is taken as a whole number of elements, and that the number is rounded if the division does not come out. They state no rule on the energies that one vibrating resonator can have, although the picture of a complexion writes a whole number of elements under each resonator. Historians disagree on what that number means (§34.6, part 7).

#### 3. The complexions

<figure id="fig34-24" class="fig drawn">
<a href="fig/fifteen-complexions.svg"><img src="fig/fifteen-complexions.svg" alt="Fifteen rows of four dots and two bars, in four groups: figures 4 0 0 (3 cases), 3 1 0 (6), 2 2 0 (3) and 2 1 1 (3)." width="600" height="825"></a>
<figcaption><strong>Fig. 34.24.</strong> Modern reconstruction. All 15 complexions of 4 elements on 3 resonators. A dot is an element; a bar parts one resonator from the next. </figcaption>
</figure>

The distribution of the $P$ elements over the $N$ resonators can now happen only in a finite number of ways. Each way Planck calls a *Complexion*, a word taken, as the paper says, from one that Boltzmann had used for a similar notion. The resonators are written side by side by their numbers, and under each the number of elements that falls to it. The print shows one such picture:[^345-9]

| Resonator | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Elements | 7 | 38 | 11 | 0 | 9 | 2 | 20 | 4 | 4 | 5 |

Here $N=10$ and $P=100$. The lower row adds to 100. The number of complexions is the number of lower rows that can be written in this way. Two that hold the same figures in a different order are different complexions. “From the theory of combinations”, the print says, the number of all possible complexions is[^345-10]

$$
\begin{gathered}
\frac{N(N+1)\cdots(N+P-1)}{1\cdot2\cdots P}\\
=\frac{(N+P-1)!}{(N-1)!\,P!}.
\end{gathered}\tag{34.245}
$$

No proof is printed. One was at hand in §28.4, with marks and bars, and it applies word for word. Write a complexion $(n_1,\ldots,n_N)$, with whole numbers $n_i\ge0$ and $n_1+\ldots+n_N=P$, as a line of signs: $n_1$ marks, a bar, $n_2$ marks, a bar, and so on, ending with $n_N$ marks. The line has $P$ marks and $N-1$ bars. Each complexion gives one line, and each line of $P$ marks and $N-1$ bars gives back one complexion, by counting the marks between the bars. So the number of complexions is the number of ways to choose which of the $N+P-1$ places hold marks, which is (34.241). The marks carry no numbers, and that is the second premise of §1 at work.

Take $N=3$ resonators and $P=4$ elements. There are $\binom{6}{4}=15$ lines. Sorted by the figures that they contain, they fall into four rows:

| Figures | Complexions | Number |
|---|---|---:|
| 4, 0, 0 | 400, 040, 004 | 3 |
| 3, 1, 0 | 310, 301, 130, 103, 031, 013 | 6 |
| 2, 2, 0 | 220, 202, 022 | 3 |
| 2, 1, 1 | 211, 121, 112 | 3 |

For $N=10$ and $P=100$ formula (34.241) gives $4{,}263{,}421{,}511{,}271$, about $4.26\times10^{12}$. The picture that the print shows is one of them.

The premise on the elements carries weight. Suppose that the elements had numbers too, so that two assignments were different when two resonators exchanged two elements. Each of the $P$ elements would then choose among $N$ resonators, and the count would be $N^P$, which for the same example is $10^{100}$. An entropy $k\ln N^P$ would be $kx\ln N$ for each resonator, with $x=P/N$. At a given mean energy it grows without limit as resonators are added, so it cannot be the entropy of one resonator of energy $U$. Planck's rule, one picture and one count, is a choice about what counts as different, and the choice shapes the result. (This remark is this book's.)

#### 4. The same number as Boltzmann's, put to another use

The count (34.241) had stood in print since 1877. In the model of §28.4 there are $N$ molecules that share $\lambda$ units of kinetic energy, $\lambda$ being here a whole number and not a wavelength. The number of all complexions, $J$ in (28.183), is $\binom{\lambda+N-1}{N-1}$ when no upper limit on the units of one molecule takes effect. With $\lambda=P$ this is (34.241). Boltzmann writes that one easily finds that $J$ has the value of this binomial coefficient.[^345-11] Planck's print cites Boltzmann's paper for the role of probability and for the word, and it gives no page for the number. That the two numbers are equal is a fact of arithmetic; it does not show that one was taken from the other.

The use differs. Boltzmann's unit of energy is an aid to the count, and at the end it is made to tend to zero (§28.5); Planck's element keeps a finite size. Boltzmann sorts the complexions into rows, each row a list $w_0,w_1,w_2,\ldots$ of how many molecules have 0, 1, 2, $\ldots$ units, and counts the complexions $W(\mathbf w)$ of each row. $J$ is the sum,

$$
\begin{gathered}
J=\sum_{\mathbf w}W(\mathbf w),\\
W(\mathbf w)=\frac{N!}{w_0!\,w_1!\,w_2!\cdots},
\end{gathered}\tag{34.246}
$$

and it serves as the denominator of a probability. The entropy is then attached to the row with the largest $W$, the most probable distribution. Planck forms no rows. The paper takes the total number itself. In the example of 3 and 4 the largest row, 3, 1, 0, has 6 complexions and the total is 15, so $\ln6=1.792$ against $\ln15=2.708$, a ratio of 0.66.

Would the two choices give different entropies? For each resonator, in the limit of many resonators, they give the same. This is this book's proof.

*Claim.* Let $P=xN$ with $x$ fixed, and let $M$ be the largest of the numbers $W(\mathbf w)$. Then $(\ln J-\ln M)/N\to0$ as $N\to\infty$.

*Proof.* Let $Y$ be the number of rows. Since $J$ is a sum of $Y$ terms, none larger than $M$, we have $J/Y\le M\le J$, that is, $0\le\ln J-\ln M\le\ln Y$. A row is a way to write $P$ as a sum of at most $N$ positive whole numbers, the order not counted. So $Y$ is at most $p(P)$, the number of all ways to write $P$ as such a sum. For any $s>0$, each of these $p(P)$ ways occurs as a term of the expansion of $\prod_{j\ge1}(1-e^{-js})^{-1}$, with weight $e^{-Ps}$, and all terms are positive. Hence $p(P)\,e^{-Ps}\le\prod_{j\ge1}(1-e^{-js})^{-1}$. The logarithm of the product is

$$
\begin{gathered}
-\sum_{j\ge1}\ln(1-e^{-js})=\sum_{j\ge1}\sum_{m\ge1}\frac{e^{-jsm}}{m}\\
=\sum_{m\ge1}\frac{1}{m}\,\frac{1}{e^{ms}-1}\\
\le\sum_{m\ge1}\frac{1}{m^2s}=\frac{\pi^2}{6s},
\end{gathered}
$$

where the order of summation may be changed because all terms are positive, and $e^{ms}-1\ge ms$. So $\ln p(P)\le Ps+\pi^2/6s$. The choice $s=\pi/\sqrt{6P}$ makes the right side smallest and gives

$$
\ln Y\le\ln p(P)\le\pi\sqrt{2P/3}.\tag{34.247}
$$

With $P=xN$ the bound grows as $\sqrt N$, so $\ln Y/N\to0$. ∎

The approach is slow. For $N=10$ and $P=100$ there are 6,292,069 rows, and $\ln M=15.10$ against $\ln J=29.08$, a ratio of 0.52. For $N=30$ and $P=300$ the ratio is 0.74. The statement is one about the limit, and it needs that limit.

#### 5. The short form of the number

<figure id="fig34-25" class="fig gallery">
<a href="img/vdpg-1900-p241-k-value.jpg"><img src="img/vdpg-1900-p241-k-value.jpg" alt="The constant k and the entropy (p. 241)." width="1002" height="1500"></a>
<figcaption><strong>Fig. 34.25.</strong> The constant k and the entropy (p. 241). <a href="https://archive.org/details/verhandlungende01goog/page/n251">Internet Archive</a></figcaption>
</figure>

The print continues from (34.245) with “und mit genügender Annäherung” (and with sufficient approximation, this book's translation) to[^345-10]

$$
\mathfrak R\approx\frac{(N+P)^{N+P}}{N^N\,P^P}.
$$

No error bound is printed. Here is one, this book's, with no use of Stirling's formula. Put $C=\binom{N+P}{N}$. The binomial theorem gives

$$
(N+P)^{N+P}=\sum_{i=0}^{N+P}\binom{N+P}{i}N^iP^{N+P-i}.
$$

The term with $i=N$ is $C\,N^NP^P$. It is the largest term: the ratio of term $i+1$ to term $i$ is $(N+P-i)N/[(i+1)P]$, which is at least 1 exactly when $i\le N-P/(N+P)$, so the terms rise up to $i=N$ and fall after it (for $N,P\ge1$). A sum of $N+P+1$ positive terms is at least its largest term and at most $N+P+1$ times that term. So

$$
\begin{gathered}
\frac{1}{N+P+1}\,\frac{(N+P)^{N+P}}{N^NP^P}\le C\\
\le\frac{(N+P)^{N+P}}{N^NP^P},\\
\mathfrak R=\frac{N}{N+P}\,C.
\end{gathered}\tag{34.248}
$$

Take logarithms. Write

$$
g(x)=(1+x)\ln(1+x)-x\ln x.
$$

The logarithm of the short form is exactly $N\,g(P/N)$, and (34.248) says that $\ln\mathfrak R$ lies below it by at most $\ln(N+P+1)+\ln[(N+P)/N]$. With $P=xN$ this deficit grows as $\ln N$, so

$$
\begin{gathered}
\lim_{N\to\infty}\frac{\ln\mathfrak R}{N}=g(x)\\
=(1+x)\ln(1+x)-x\ln x.
\end{gathered}\tag{34.249}
$$

It is the logarithm that converges, not the number. For $N=10$ and $P=100$ the short form is 83.8 times the exact count. For $N=1000$ and $P=3000$ the relative error of its logarithm is 0.25 percent. For $x=10$, the ratio of the example, $g=3.351$, while $\ln\mathfrak R/N$ is 2.908 at $N=10$, 3.344 at $N=1000$ and 3.350 at $N=10000$. “Sufficient approximation” is sufficient for an entropy of many resonators, which is the logarithm.

#### 6. The largest number of complexions among the frequencies

The same count is made for the resonators of each other frequency, and the numbers are multiplied, which gives the number $\mathfrak R$ of complexions of the whole trial division $E,E',E'',\ldots$ Planck does maximize, but over this division and not over the rows of §4:[^345-12]

> “Unter allen Energieverteilungen nun, welche bei constant gehaltenem $E_0=E+E'+E''+\ldots$ möglich sind, giebt es eine einzige ganz bestimmte, für welche die Zahl der möglichen Complexionen $\mathfrak R_0$ grösser ist als für jede andere”.

In this book's translation: among all energy distributions that are possible with $E_0$ held constant, there is one single quite definite one for which the number of possible complexions $\mathfrak R_0$ is greater than for any other. This division is the one that the resonators take up in the steady field. It is to be sought, “eventuell durch Probiren” (if need be by trial, this book's translation). From it follow $U=E/N$, $U'=E'/N'$ and so on, and from these the radiation by (33.421), which the print writes as $u_\nu\,d\nu=(8\pi\nu^2/c^3)\,U_\nu\,d\nu$. The value of $E_0$ is then corrected until the radiation and the resonators together hold the given total $E_t$. The temperature follows from the second constant:[^345-13]

$$
\frac1T=k\,\frac{d\ln\mathfrak R_0}{dE_0}.\tag{34.250}
$$

The print writes $\vartheta$ for the temperature, and $\log$ for the natural logarithm; it calls $\vartheta$ a temperature in Celsius degrees, and its formulas need that temperature counted from the absolute zero. The value of the second constant is given as $k=1.346\times10^{-16}$ erg/degree. About the product the print says:[^345-13]

> “Das Product $k\log\mathfrak R_0$ ist die Entropie des Systems der Resonatoren; sie ist die Summe der Entropien aller einzelnen Resonatoren.”

The product $k\log\mathfrak R_0$ is the entropy of the system of resonators; it is the sum of the entropies of all the single resonators (this book's translation). So the print of 14 December has $k$ times the logarithm of a number of complexions as an entropy. It has no letter $S$ in this place and no letter $W$, and the number is that of the whole system of resonators.

#### 7. The calculation that the print does not give

The next page says that it would be very laborious to carry out the rules literally, and that a more general calculation, exactly by the rules and “durchaus mühelos” (quite effortless, this book's translation), gives the law. The calculation is not printed.[^345-14] What follows is this book's reconstruction of it.

*Premises.* Classes $i=1,\ldots,m$ of resonators, $N_i\ge1$ of them with element $\varepsilon_i>0$, and a total $E_0>0$. Each $N_i$ is large. $E_i\ge0$ is treated as a continuous variable, and $\ln\mathfrak R_i$ is replaced by its leading form (34.249), $N_i\,g(E_i/N_i\varepsilon_i)$.

We must make $F=\sum_iN_i\,g(E_i/N_i\varepsilon_i)$ as large as possible with $\sum_iE_i=E_0$. The function $g$ has

$$
\begin{gathered}
g'(x)=\ln\Bigl(1+\frac1x\Bigr)>0,\\
g''(x)=-\frac{1}{x(1+x)}<0,
\end{gathered}
$$

so it rises and is strictly concave for $x\ge0$, with $g(0)=0$. The slope of term $i$ with respect to $E_i$ is $(1/\varepsilon_i)\ln(1+N_i\varepsilon_i/E_i)$. Ask that all slopes have one common value $\kappa>0$. That gives

$$
E_i(\kappa)=\frac{N_i\varepsilon_i}{e^{\kappa\varepsilon_i}-1}.\tag{34.251}
$$

Each $E_i(\kappa)$ decreases continuously and strictly from arbitrarily large values, as $\kappa\to0$, to zero, as $\kappa\to\infty$. So their sum does the same, and there is exactly one $\kappa$ for which the sum is $E_0$. Call the energies at this $\kappa$ by $E_i^*$. Now take any other division $E_i\ge0$ with the same total. A strictly concave function lies below its tangent, except at the point of contact. Hence each term of $F$ at $E_i$ is at most its value at $E_i^*$ plus $\kappa(E_i-E_i^*)$, with equality only if $E_i=E_i^*$. Add the terms. The corrections add to $\kappa(E_0-E_0)=0$, and so $F$ at the other division is smaller than $F$ at $E^*$. The maximum exists and there is one. ∎

This proves, within the premises, the sentence that the print states about the single division. For the temperature, let $E_0$ vary. The derivative of $\sum_iE_i(\kappa)$ is negative, so $\kappa$ is a differentiable function of $E_0$, and so are the $E_i^*$. Then

$$
\frac{d\ln\mathfrak R_0}{dE_0}=\sum_i\kappa\,\frac{dE_i^*}{dE_0}=\kappa,
$$

and (34.250) says that $\kappa=1/kT$. All the classes therefore have one temperature. Divide (34.251) by $N_i$, put $\varepsilon_i=h\nu_i$, and drop the index:

$$
U=\frac{\varepsilon}{e^{\varepsilon/kT}-1}=\frac{h\nu}{e^{h\nu/kT}-1}.\tag{34.252}
$$

The numbers $N_i$ have dropped out. With (33.421) this is (34.242). ∎

*The error of the continuous variable.* With whole numbers the slope is a difference, and it can be computed exactly from (34.241):

$$
\begin{gathered}
\ln\mathfrak R(P+1)-\ln\mathfrak R(P)\\
=\ln\frac{N+P}{P+1}.
\end{gathered}\tag{34.253}
$$

It differs from the continuous slope $\ln[(N+P)/P]$ by $\ln(1+1/P)$, about $1/P$. The replacement of premise (iv) is therefore good when each class holds many elements. That is more than the print's condition that each $N$ is large. At $\lambda=0.5\,\mu$ and 1000 degrees, with the printed $h$ and $k$, $\varepsilon/kT=29.2$ and $U/\varepsilon=2.1\times10^{-13}$: one element among about $4.8\times10^{12}$ resonators. A class of this color must have far more than $10^{13}$ resonators before it holds many elements. In the model the number of resonators is free, so the premise can be met; it is a premise all the same.

At long waves the elements are plentiful. With $\lambda=51.2\,\mu$, $\nu=5.86\times10^{12}$ per second and $\varepsilon=3.84\times10^{-14}$ erg, a mean of ten elements for each resonator, the ratio of the printed example, needs $kT=\varepsilon/\ln1.1=10.5\,\varepsilon$, that is, $T$ near 2990 degrees.

#### 8. How many elements one resonator has (this book's step)

<figure id="fig34-26" class="fig drawn">
<a href="fig/staircase.svg"><img src="fig/staircase.svg" alt="Probability that one resonator has n elements, for n from 0 to 40. A falling staircase for many resonators and dots for 10 resonators with 100 elements follow each other closely." width="600" height="600"></a>
<figcaption><strong>Fig. 34.26.</strong> Modern reconstruction, this book's step. The probability Pr(n) with 10 elements a resonator on average: the exact values (34.254) for N = 10, P = 100 (dots) and the limit (34.255) (staircase). </figcaption>
</figure>

The prints do not ask with what probability one resonator has a given number of elements. The count answers it if the figure under a resonator in the picture of §3, which the print calls the number of elements that fall to it, is taken as a property of that resonator, so that it makes sense to ask for the probability that it is $n$.

*Claim.* With all complexions equally probable and $N\ge2$, the probability that resonator 1 has $n$ elements, $0\le n\le P$, is

$$
\begin{gathered}
\Pr(n)=\\
\frac{\dbinom{N+P-n-2}{N-2}}{\dbinom{N+P-1}{N-1}}.
\end{gathered}\tag{34.254}
$$

*Proof.* Give resonator 1 the $n$ elements. The complexions that remain are those of $P-n$ elements among $N-1$ resonators, and (34.241) counts them. Divide by the number of all complexions. ∎

*Claim.* As $N\to\infty$ with $P/N\to x$, for each fixed $n$,

$$
\Pr(n)\to\frac{x^n}{(1+x)^{n+1}}.\tag{34.255}
$$

*Proof.* From (34.254), $\Pr(0)=(N-1)/(N+P-1)\to1/(1+x)$, and $\Pr(n+1)/\Pr(n)=(P-n)/(N+P-n-2)\to x/(1+x)$. ∎

The probabilities fall in equal ratios, a geometric staircase. For $x=10$ the limit gives $\Pr(0)=1/11=0.091$, and each further probability is $10/11$ of the one before. For $N=10$ and $P=100$ the exact value of $\Pr(0)$ is $9/109=0.083$. This is the form $w_j=w_0q^j$ that Boltzmann's most probable row takes (§28.5, where the ratio $q$ is written $x$), here with $q=x/(1+x)$, and it comes out with no search for a largest row. Its mean is $x$. A short calculation gives for it

$$
\begin{gathered}
-\sum_{n\ge0}\Pr(n)\ln\Pr(n)\\
=(1+x)\ln(1+x)-x\ln x=g(x),
\end{gathered}
$$

the entropy per resonator of (34.249) in units of $k$. The talk writes a number of elements under each resonator (§3). Whether Planck meant that number as the energy that the resonator has is a question on which historians disagree (§34.6, part 7).

#### 9. What the talk says it rests on

After the formula, which the print says agrees exactly with the spectral formula given before, $E_\lambda\,d\lambda=c_1\lambda^{-5}\,d\lambda/(e^{c_2/\lambda\vartheta}-1)$, Planck turns to the question whether the deduction is necessary. That the element of a class of resonators must be proportional to the frequency can, the print says, be inferred at once from Wien's displacement law. The inference is named and not carried out. The relation between $u$ and $U$ is one of the basic equations of the electromagnetic theory of radiation. For the rest the whole deduction rests on one theorem, that the entropy of a system of resonators of given energy is proportional to the logarithm of the total number of complexions that are possible with that energy.[^345-15] The theorem speaks of the total number. Read as the sum over all divisions among the frequencies, it is more than the $\mathfrak R_0$ of part 6, which is the largest term of that sum. This book's remark: let the number $m$ of classes stay fixed, and let the numbers of resonators and the energy $E_0$ grow in proportion to one number $N$. Each class but the last then has at most a multiple of $N$ possible numbers of elements, and the last takes what is left. So the number of divisions is at most a multiple of $N^{m-1}$. The sum is at least its largest term and at most that term times the number of divisions. So the logarithm of the total exceeds $\ln\mathfrak R_0$ by at most a multiple of $\ln N$, and per resonator the two agree in the limit.

The theorem is then split in two: (1) the entropy of the system in a given state is proportional to the logarithm of the probability of that state, and (2) the probability of each state is proportional to the number of its complexions, or in other words, any one definite complexion is as probable as any other. The two halves are not of one kind. Of the first the print says that for radiation it probably comes to no more than a definition of the probability of a state, since there is no other means to define it than the determination of the entropy, and that this is one of the differences from the kinetic theory of gases. Of the second:[^345-16]

> “Der 2. Satz bildet den Kernpunkt der ganzen vorliegenden Theorie; sein Beweis kann in letzter Linie nur durch die Erfahrung geliefert werden.”

The second proposition is the core of the whole theory; its proof can in the last resort be given only by experience (this book's translation). Planck adds that it can also be taken as a sharper form of the hypothesis of natural radiation, and in a footnote answers Wilhelm Wien, whose report to the Paris congress of 1900, as the footnote gives it, had found the theory unsatisfying because it did not show that this hypothesis is the only one that leads to irreversibility:[^345-17]

> “Denn wenn man die Hypothese beweisen könnte, so wäre es eben keine Hypothese mehr”.

For if the hypothesis could be proved, it would be no hypothesis any more (this book's translation). On the same standard, the note goes on, the kinetic theory of gases would have to be declared unsatisfying too.

The talk closed with an announcement: the considerations that had here only been indicated were to be given soon elsewhere, at length and with all the calculations.[^345-16]

### Consequence

The talk of 14 December put a number of arrangements where October had a guessed second derivative. The count (34.241) is exact arithmetic. The law (34.242) follows from it with the four premises of part 1 and the relation (33.421). The print states the two premises on probability as its underlying theorem, lays down $\varepsilon=h\nu$ as a rule, and takes (33.421) from a theory in which the energy of a resonator varies continuously. The calculation from the count to the law was not printed. The minutes print no discussion after the two talks.[^345-1] In 1922 G. Hettner wrote that it was no wonder that this physical theory, unheard-of in its novelty, met at first with a very divided reception, but that Rubens spoke in agreement at once; Hettner names none of those who were divided.[^345-18]

The announced account reached the *Annalen der Physik* on 7 January 1901. There the calculation is printed, and there the element is not prescribed (§34.6). On the evening of 14 December two things stood open in the print. The equal probability of the complexions could be tested only by experience. And the size of the element, $h\nu$, was a rule whose ground, the displacement law, was named and not shown. Why must the element be proportional to the frequency?

## 34.6 Berlin, January 1901. The entropy of one resonator

### Situation

<figure id="fig34-27" class="fig gallery">
<a href="img/annalen-1901-p553-planck.jpg"><img src="img/annalen-1901-p553-planck.jpg" alt="The first page of Planck&#x27;s paper on the law of distribution in the Annalen (p. 553; received 7 January 1901)." width="961" height="1500"></a>
<figcaption><strong>Fig. 34.27.</strong> The first page of Planck's paper on the law of distribution in the Annalen (p. 553; received 7 January 1901). <a href="https://archive.org/details/sim_annalen-der-physik_1901_4_3/page/n130">Internet Archive</a></figcaption>
</figure>

On 7 January 1901 the *Annalen der Physik* received Planck's paper “Ueber das Gesetz der Energieverteilung im Normalspectrum”, the longer account that the talk of 14 December had announced (§34.5).[^346-1] It begins with the measurements of Lummer and Pringsheim and of Rubens and Kurlbaum, which had shown that Wien's law, derived also by Planck, does not hold generally. The foundations of the theory, natural radiation among them, stand. What must be found is the one link of the chain that can be changed.[^346-2]

The paper narrows the search. If the entropy $S$ of one resonator is known as a function of its energy $U$, the relation $dS/dU=1/T$ gives $U$ as a function of the temperature, and (33.421) gives the radiation. The normal distribution is the one in which the radiation of all frequencies has the same temperature. So, the paper says, the whole problem comes down to determining $S$ as a function of $U$.[^346-3]

Planck then gives a short history of the premises that had been tried. In the first paper $S$ was set down by definition. Planck had then believed it to be the only expression of its kind, and had later seen that there must be others (§33.9). The additional condition had been a theorem on $N$ equal resonators in one field, near equilibrium: the increase of their total entropy $S_N=NS$ in a small irreversible change depends only on their total energy $U_N=NU$ and its changes, not on $U$. That theorem, the paper says, had then seemed immediately plausible. It leads with necessity to Wien's law. Then comes the withdrawal:[^346-4]

> “Da nun aber letzteres durch die Erfahrung nicht bestätigt wird, so ist man zu dem Schlusse gezwungen, dass auch jener Satz in seiner Allgemeinheit nicht richtig sein kann und daher aus der Theorie zu entfernen ist.”

In this book's translation: since the latter is not confirmed by experience, one is forced to conclude that that theorem too cannot be right in its generality and is therefore to be removed from the theory. A footnote points to the criticisms that the theorem had already met, from Wien and from Lummer in their reports to the Paris congress of 1900.[^346-4] The withdrawn theorem is the premise on $n$ resonators of March 1900 that Planck had doubted on 19 October. Now it goes, and another condition must take its place.

> **Question.** Why must the energy element be $h\nu$, and what does the argument assume?

### Work

#### 1. The result, and its premises

The entropy of one resonator of frequency $\nu$ and mean energy $U$ is

$$
\begin{gathered}
S=k\left[\Bigl(1+\frac{U}{h\nu}\Bigr)\ln\Bigl(1+\frac{U}{h\nu}\Bigr)\right.\\
\left.{}-\frac{U}{h\nu}\ln\frac{U}{h\nu}\right]=k\,g\!\left(\frac{U}{h\nu}\right),
\end{gathered}\tag{34.301}
$$

with $g(x)=(1+x)\ln(1+x)-x\ln x$ as in (34.249), and $g(0)=0$. From it follows the radiation law (34.242).

*Premises.* (i) $N$ equal resonators, far enough apart not to act on each other directly, share the energy $U_N=NU$, and their entropy is $S_N=NS$. (ii) $S_N=k\ln W+$ const, where $W$ is the probability that the $N$ resonators have the energy $U_N$. (iii) The energy $U_N$ is a whole number $P$ of equal elements $\varepsilon$, of a size that depends on the frequency only, and $N$ and $P$ are large. (iv) All complexions are equally probable. (v) The displacement law (33.181) and the relation (33.421). The constant $h$ does not enter as a premise: that $\varepsilon=h\nu$ is now a conclusion.

#### 2. A definition and a hypothesis

The paper opens its calculation with the sentence of December on disorder, now with a consequence attached: if the amplitude and phase of a resonator were absolutely constant, there could be no entropy, and the energy of the vibration would be wholly convertible into work.[^346-5] The energy $U$ is a mean over time, or, what comes to the same, the mean at one instant over many like resonators. Then the entropy of the system of $N$ resonators is set, up to an additive constant that stays arbitrary, proportional to the logarithm of the probability $W$ that they hold the energy $U_N$:[^346-6]

$$
S_N=k\ln W+\text{const}.\tag{34.302}
$$

The paper writes $\log$ for the natural logarithm. About this equation it says:[^346-6]

> “Diese Festsetzung kommt nach meiner Meinung im Grunde auf eine Definition der genannten Wahrscheinlichkeit $W$ hinaus”.

In the author's opinion this stipulation comes at bottom to a definition of the probability $W$ (this book's translation), since the premises of the electromagnetic theory give no hold for speaking of such a probability in any definite sense. In favor of the choice the paper names its simplicity and its close kinship with a theorem of the kinetic theory of gases, with a footnote to page 428 of Boltzmann's paper of 1877.

To compute $W$, the paper continues, it is necessary to conceive $U_N$ not as a continuous quantity that can be divided without limit, but as a discrete one, composed of a whole number of finite equal parts:[^346-7]

$$
U_N=P\,\varepsilon.\tag{34.303}
$$

Here $P$ is a whole number, “im allgemeinen grosse”, large in general, and the value of $\varepsilon$ is for the moment left open. In December the element had been $h\nu$ from the start of the count; here it has no value yet. The December rule for a quotient that does not come out is gone, since (34.303) takes $P$ whole from the start.

The complexions are counted as in December, with the same picture of ten resonators and a hundred elements, and give $\mathfrak R=(N+P-1)!/(N-1)!\,P!$, which is (34.241).[^346-8] For the large numbers the paper uses “Stirling's theorem” in the first approximation, $N!=N^N$, and so reaches $\mathfrak R=(N+P)^{N+P}/N^NP^P$. The formula $N!=N^N$ leaves out the factor $e^{-N}$ and a factor that grows only as $\sqrt N$. The powers of $e$ cancel between numerator and denominator. The bounds (34.248) say how good the result is: the logarithm for one resonator is exact in the limit.

Then comes the premise that carries the count:[^346-9]

> “irgend eine bestimmte Complexion ist ebenso wahrscheinlich, wie irgend eine andere bestimmte Complexion.”

Any definite complexion is as probable as any other definite complexion (this book's translation). The paper calls this a hypothesis, and says that whether it holds in nature can in the last resort be tested only by experience. If experience should one day decide for it, one might draw from it conclusions on the nature of the vibrations of a resonator, namely on the character of the “indifferenten und ihrer Grösse nach vergleichbaren ursprünglichen Spielräume” (the indifferent original ranges, comparable in size) in the sense of J. von Kries. To go further in this direction, the paper says, would at the present state of the question be premature.[^346-9]

The two premises on probability are of different kinds. (34.302) says what the word $W$ means. The hypothesis says which number $W$ is proportional to, namely $\mathfrak R$; the factor of proportionality goes into the constant of (34.302).

#### 3. The entropy of one resonator

With the constant chosen suitably,

$$
\begin{gathered}
S_N=k\ln\mathfrak R\\
=k\bigl[(N+P)\ln(N+P)\\
{}-N\ln N-P\ln P\bigr].
\end{gathered}\tag{34.304}
$$

Put $P/N=U/\varepsilon$, from (34.303) and $U_N=NU$, and divide by $N$. The result is $S=k\,g(U/\varepsilon)$, the form (34.301) with $\varepsilon$ in place of $h\nu$.[^346-10] Its slope and curvature are

$$
\begin{gathered}
\frac{dS}{dU}=\frac{k}{\varepsilon}\ln\Bigl(1+\frac{\varepsilon}{U}\Bigr),\\
\frac{d^2S}{dU^2}=-\frac{k}{U(\varepsilon+U)}<0.
\end{gathered}\tag{34.305}
$$

So $S$ is concave, as §33.9 asked. The curvature has the form (34.121) that Planck had chosen on 19 October, with $\alpha=-k$ and $\beta=\varepsilon$, and $S$ itself is (34.125), the second integration of §34.3, with $k$ for $-\alpha$. What had there been a choice that joined two limits is here computed from a count, and the two constants of October have a reading: the one is $k$ with a minus sign, the other the energy element.

#### 4. The displacement law for a resonator

<figure id="fig34-28" class="fig drawn">
<a href="fig/entropy-scaling.svg"><img src="fig/entropy-scaling.svg" alt="Above, the entropy of one resonator against its energy for three frequencies: three separate rising curves. Below, the same entropy against energy divided by frequency: points of all three frequencies lie on one curve." width="600" height="875"></a>
<figcaption><strong>Fig. 34.28.</strong> Modern reconstruction. The entropy (34.301) of one resonator, at the frequencies ν₀, 2ν₀ and 3ν₀, against U (above) and against U/ν (below). </figcaption>
</figure>

The element is still free. Wien's displacement law fixes it. A footnote of 19 October had already put that law in a form for one resonator and left the account for later (§34.3). The paper calls this law the most valuable part of the firmly founded theory of heat radiation and takes it in the form that M. Thiesen had given in 1900. With $E\,d\lambda$ the energy per volume of black radiation between $\lambda$ and $\lambda+d\lambda$,[^346-11]

$$
E\,d\lambda=T^5\,\psi(\lambda T)\,d\lambda,
$$

where $\psi$ is one function of one argument. The paper writes $\vartheta$ for $T$.

Planck asks what this law says in a medium with any speed of light $c$, and passes from wavelength to frequency, since only the frequency is kept when one compares media. With $u$ the energy density per unit frequency, $u\,d\nu$ for $E\,d\lambda$, $c/\nu$ for $\lambda$ and $c\,d\nu/\nu^2$ for $d\lambda$ give $u=T^5\,(c/\nu^2)\,\psi(cT/\nu)$. Next comes the law of Kirchhoff and Clausius: the energy that a black surface sends into a transparent medium at given temperature and frequency is inversely proportional to $c^2$. “Also”, says the paper, $u$ is inversely proportional to $c^3$, and so[^346-11]

$$
u=\frac{\nu^3}{c^3}\,F\!\left(\frac{T}{\nu}\right),\tag{34.306}
$$

where $F$ is again one function of one argument, with constants that do not depend on $c$. (The paper writes $f$, and says that $f$ is a new function each time.)

The step from $c^{-3}$ to (34.306) has a premise that the paper does not state: the function $\psi$ can be different in different media. If $\psi$ were one function for all media, then $uc^3=T^5c^4\psi(cT/\nu)/\nu^2$ would be independent of $c$ only if $\psi(z)$ were proportional to $z^{-4}$, and that is the long-wave limit (34.1), not the law at all wavelengths. With a $\psi_c$ for each medium the argument goes through, and it is this: at given $\nu$ and $T$, $uc^3$ is the same in every medium, so $\psi_c(cz)\,c^4$, with $z=T/\nu$, is one function of $z$. It needs, besides, a speed $c$ that does not depend on the frequency in the range used, since $\lambda=c/\nu$ was differentiated with $c$ fixed.

The paper then turns to the resonator. From an equation of 1900 for the intensity of one polarized ray, $\mathfrak K=\nu^2U/c^2$, and the known relation $u=8\pi\mathfrak K/c$, it has (33.421), $u=8\pi\nu^2U/c^3$.[^346-12] Set this against (34.306): $U=\nu\,F(T/\nu)/8\pi$, in which $c$ no longer occurs. Turned round, where $F$ rises strictly, $T=\nu\times$ a function of $U/\nu$. So $dS/dU=1/T$ is $1/\nu$ times a function of $U/\nu$, and integration gives[^346-12]

$$
S=\Sigma\!\left(\frac{U}{\nu}\right).\tag{34.307}
$$

The entropy of a resonator depends on the single variable $U/\nu$ and besides on universal constants only. This, Planck says, is the simplest version of Wien's displacement law known to the author.[^346-12]

*The short proof.* This is the theorem of §33.9, part 8, and it gives the same without a medium. By (33.181), $u_\nu=\nu^3\varphi(\nu/T)$ in a vacuum, and by (33.421), $U=\nu\,G(\nu/T)$ with $G=c^3\varphi/8\pi$. *Premise:* $G$ falls strictly, so it has an inverse. Then $1/T=G^{-1}(U/\nu)/\nu$, and integrating $dS/dU=1/T$ over $U$ gives $S=\Sigma(U/\nu)+C(\nu)$ with $\Sigma'=G^{-1}$. ∎

The integration leaves the term $C(\nu)$, a function of the frequency alone. The paper does not mention it. It is zero if the entropy of each resonator vanishes at zero energy, and the counted entropy (34.301) does vanish there, because $g(0)=0$.

#### 5. Why the element is proportional to the frequency

<figure id="fig34-29" class="fig gallery">
<a href="img/annalen-1901-p561-energy-element.jpg"><img src="img/annalen-1901-p561-energy-element.jpg" alt="The element is proportional to the frequency (p. 561)." width="961" height="1500"></a>
<figcaption><strong>Fig. 34.29.</strong> The element is proportional to the frequency (p. 561). <a href="https://archive.org/details/sim_annalen-der-physik_1901_4_3/page/n138">Internet Archive</a></figcaption>
</figure>

The paper now needs one sentence:[^346-13]

> “Wenden wir das Wien'sche Verschiebungsgesetz in der letzten Fassung auf den Ausdruck (6) der Entropie $S$ an, so erkennen wir, dass das Energieelement $\varepsilon$ proportional der Schwingungszahl $\nu$ sein muss, also: $\varepsilon=h\cdot\nu$”.

In this book's translation: if we apply Wien's displacement law in the last version to the expression (6) for the entropy, we recognize that the energy element $\varepsilon$ must be proportional to the frequency $\nu$. Equation (6) of the paper is $S=k\,g(U/\varepsilon)$. Here is the step in full, this book's.

*Claim.* Let the resonators of frequency $\nu$ have the element $\varepsilon_\nu>0$, depending on $\nu$ only, and let their entropy be $S=k_\nu\,g(U/\varepsilon_\nu)$ with $k_\nu>0$. Let the entropy also be $\Sigma(U/\nu)$ with one function $\Sigma$ for all $\nu>0$. Then $k_\nu$ is one constant $k$, and $\varepsilon_\nu=h\nu$ with one constant $h>0$.

*Proof.* Put $U=y\nu$. Then $\Sigma(y)=k_\nu\,g(a_\nu y)$ with $a_\nu=\nu/\varepsilon_\nu$, for all $y>0$ and all $\nu$. Differentiate with respect to $y$ and multiply by $y$:

$$
y\,\Sigma'(y)=k_\nu\,a_\nu y\,\ln\Bigl(1+\frac{1}{a_\nu y}\Bigr).
$$

The left side does not contain $\nu$. As $y$ grows without limit, the right side tends to $k_\nu$. So $k_\nu=k$ is one constant. Now $\Sigma(y)=k\,g(a_\nu y)$, and $g$ rises strictly, since $g'(x)=\ln(1+1/x)>0$. So two values of $\nu$ that give the same $\Sigma(y)$ give the same $a_\nu y$, and $a_\nu$ is one constant $1/h$. Hence

$$
\varepsilon=h\nu.\tag{34.308}
$$

∎

The proof shows that a $k$ common to all frequencies, which the paper takes for granted, need not be added: the displacement law forces it. Premise (iii) is needed, with an element that does not depend on $U$ or $T$; an element that grew with the energy would change the function $g(U/\varepsilon)$ into another. And (34.308) is the inference that the talk of December had named and not carried out.

The paper calls $h$ and $k$ universal constants.[^346-13] Their values are not part of this argument.

#### 6. The law, and its two ends

From $1/T=dS/dU$ and (34.305) with $\varepsilon=h\nu$:[^346-14]

$$
\begin{gathered}
\frac1T=\frac{k}{h\nu}\ln\Bigl(1+\frac{h\nu}{U}\Bigr),\\
U=\frac{h\nu}{e^{h\nu/kT}-1},\\
u_\nu=\frac{8\pi h\nu^3}{c^3}\,\frac{1}{e^{h\nu/kT}-1}.
\end{gathered}
$$

These are (34.242). In wavelength, with $E\,d\lambda=u_\nu\,d\nu$ and $|d\nu|=c\,d\lambda/\lambda^2$:

$$
E=\frac{8\pi ch}{\lambda^5}\,\frac{1}{e^{ch/k\lambda T}-1}.\tag{34.309}
$$

This is the form of 19 October, (34.121), with $c_2=ch/k$. The December maximization over the frequencies (§34.5, (34.251)) does not appear in this paper; it has its place in the sentence that all frequencies have one temperature.

Two limits, this book's computation. Write $z=h\nu/kT$, so that $U/kT=z/(e^z-1)$.

- **Small element.** As $\varepsilon\to0$ with $U$ fixed, $S=k\ln(U/\varepsilon)+k+$ a term that vanishes with $\varepsilon/U$, so $1/T\to k/U$ and $U=kT$. This is the equal share of §34.1, and by (33.421) it gives the form (34.1). At $z=0.1$, $U/kT=0.9508$.
- **Large element.** As $h\nu/kT$ grows, $U\approx h\nu\,e^{-h\nu/kT}$. This is Wien's law (33.241) with the constants of May 1899 read as $a=h/k$ and $b=h$ (§33.8).

For $h\nu=kT$, $U/kT=0.582$, against 1 for the small-element limit and 0.368 for Wien's. For $h\nu=5kT$, $U/kT=0.0339$, against Wien's 0.0337. Neither the talk nor the paper discusses the limit $\varepsilon\to0$, on the pages read for this section. The book of 1906 does (part 8).

#### 7. What the count assumes

| Statement | How the prints give it | Page |
|---|---|---|
| $U_N=NU$, $S_N=NS$ for $N$ resonators that do not act on each other | set | 1901, pp. 555–556 |
| $S_N=k\ln W+$ const | a definition of $W$ | 1901, p. 556; December, p. 243 |
| $U_N$ is a whole number of equal elements | “notwendig” in order to find $W$ | 1901, p. 556 |
| all complexions equally probable | a hypothesis, testable by experience only | 1901, pp. 557–558; December, p. 243 |
| $\mathfrak R$ replaced by the Stirling form | “in first approximation” | 1901, p. 557 |
| $S=\Sigma(U/\nu)$ | from the displacement law, the law of Kirchhoff and Clausius, and the relation of 1900 | 1901, pp. 558–561 |
| $u_\nu=8\pi\nu^2U/c^3$ | from the electromagnetic theory, where the energy of a resonator varies continuously (§33.8) | 1901, p. 560; December, pp. 241–242 |

The last two rows stand beside the third. The relation between $u_\nu$ and $U$ was derived for a resonator whose energy takes every value, and the count uses equal parts of a finite size. No sentence on the pages of 1900 and 1901 read for this section discusses the two together.

What do the prints say about the energies of one resonator? They say that the energy of the whole group of resonators of one frequency is a whole number of elements. The talk of December rounds the number if the division does not come out. The paper of 1901 takes it as a whole number from the start. Both write a whole number of elements under each resonator in the picture of a complexion. No page of 1900 or 1901 read here states a rule on the energies that a single vibrating resonator can have at a moment. Whether the number under a resonator is meant as the energy that it has is open between historians. The book of 1906 goes further in one direction and speaks of regions (part 8).

**Historians.** Historians have disagreed on what Planck assumed in 1900. O. Darrigol, in a preprint of 2000, tabulates the positions.[^346-15] At one end stands discontinuity: M. J. Klein, among others, holds that the derivation of 1900 required the energy of a resonator to be a multiple of a unit. At the other end stands continuity: Thomas Kuhn holds that a restriction of the energy of a resonator played no part in Planck's thought of that time. Between the two, H. Kangro, Allan Needell and P. Galison hold that Planck had not settled the point, or that it was not central to Planck's concerns. Darrigol, who takes part in the dispute, agrees with Kuhn that Planck did not intend to restrict the energy to discrete values in 1900–01. C. A. Gearhart, in 2002, finds the arguments that Planck could not have meant discrete energies “hard to defend”, and on the question whether Planck had already thought about their physical meaning writes that “We don't know.”[^346-16] This book takes no side and states only what the pages print.

#### 8. The book of 1906

<figure id="fig34-30" class="fig gallery">
<a href="img/planck-1906-title.jpg"><img src="img/planck-1906-title.jpg" alt="Planck&#x27;s lectures of 1906." width="934" height="1500"></a>
<figcaption><strong>Fig. 34.30.</strong> Planck's lectures of 1906. <a href="https://archive.org/details/uberdietheoewarm00planrich/page/n10">Internet Archive</a></figcaption>
</figure>

Planck's lectures on the theory of heat radiation, with a preface dated Easter 1906, take up the argument again.[^346-17] Three things in them change the picture.

**The logarithm is derived from a proposition about entropy and probability.** The 1901 paper set $S_N=k\ln W+$ const and called it a definition. The book puts at the head a proposition of which it says that it will not attempt a general proof: the entropy of a system in a given state depends only on the probability of that state, $S=f(W)$. For two systems that are independent, a body on the earth, say, and a cavity on Sirius, the probabilities multiply, $W=W_1W_2$, and the entropies add. So[^346-18]

$$
f(W_1W_2)=f(W_1)+f(W_2).\tag{34.310}
$$

Differentiate with respect to $W_1$: $W_2f'(W_1W_2)=f'(W_1)$. Then with respect to $W_2$: $f'(W)+Wf''(W)=0$, with $W=W_1W_2$. The general integral is $f=k\ln W+$ const, and the book writes $S=k\ln W+$ const. The constant $k$ is the same for a terrestrial and a cosmic system.[^346-18] *Premises:* $W$ takes a continuum of positive values and $f$ has two derivatives. One remark of this book: (34.310) with $W_1=W_2=1$ gives $f(1)=2f(1)$, so the constant in $f$ is zero; the differential equation loses that condition. An arbitrary constant in the entropy can come back only if the factor of $W$ is not fixed.

A count gives whole numbers, not a continuum. For whole $W$, (34.310) alone does not give a logarithm: let $f(n)$ be the number of prime factors of $n$, counted with repetition. Then $f(mn)=f(m)+f(n)$, yet $f(2)=f(3)=1$. Monotony repairs this, this book's proof. Let $f$ be nondecreasing on the whole numbers, satisfy (34.310), and have $f(b)>0$ for some $b\ge2$. For $a\ge2$ and a whole $m$ choose $n$ with $b^n\le a^m<b^{n+1}$. Then $n\,f(b)\le m\,f(a)\le(n+1)\,f(b)$ and $n\ln b\le m\ln a<(n+1)\ln b$. So $f(a)/f(b)$ and $\ln a/\ln b$ both lie between $n/m$ and $(n+1)/m$, and differ by at most $1/m$. As $m$ is arbitrary, they are equal, and $f(a)=k\ln a$. ∎

**The count is related to the rows.** The book says first that one could proceed as for the molecules of a gas: take all possible distribution laws of the energy, compute the number of complexions of each, and add; the sum is the probability $W$.[^346-19] That is the sum (34.246). Then it counts directly. It divides $U_N$ into $P$ elements and writes a complexion as a row of resonator numbers, each as often as the resonator has elements, so that three resonators and four elements give the rows 1111, 1112, and so on to 3333. There are 15, and the book says so.[^346-19] In such a picture, the book writes, a definite energy falls to each individual resonator.[^346-19] The element is then fixed by comparing $S$ with the displacement law, $\varepsilon=h\nu$.

**The constant gets a name.** What strikes first in the result, the book says, is a new universal constant $h$ with the dimension of energy times time. The book says that $h$ surely plays some part in the elementary vibrations at a center of emission, and that the theory so far gives no closer hold on that part from the side of electrodynamics.[^346-20]

> “Ich möchte dieselbe als „elementares Wirkungsquantum“ oder als „Wirkungselement“ bezeichnen, weil sie von derselben Dimension ist wie diejenige Größe, welcher das Prinzip der kleinsten Wirkung seinen Namen verdankt.”

I would like to call it elementary quantum of action or element of action, because it has the same dimension as the quantity to which the principle of least action owes its name (this book's translation).

The book then gives a second route to $\varepsilon=h\nu$, which does not use the energy as the thing counted but the state of the resonator.[^346-21] The state is given by the moment $f$ of the dipole and its rate $\dot f$. Areas in the plane of $f$ and $\dot f$ are not in general a measure of probability, the book says; they are one if the ordinate is the *impulse* $p=L\dot f$ (the book writes $g$), with $U=\tfrac12Kf^2+p^2/2L$ and $K/L=4\pi^2\nu^2$ as in (33.423). The curve of constant $U$ is then an ellipse with half axes $\sqrt{2U/K}$ and $\sqrt{2UL}$, and its area is

$$
\begin{gathered}
\pi\sqrt{\frac{2U}{K}}\cdot\sqrt{2UL}\\
=2\pi U\sqrt{\frac LK}=\frac{U}{\nu}.
\end{gathered}\tag{34.311}
$$

The probability that the energy lies between $U$ and $U+\Delta U$ is measured by the area between the two ellipses, $\Delta U/\nu$. Cut the plane into rings of equal area. They correspond to equal probabilities, and their widths in energy are the energy elements. Setting the common area equal to $h$ gives $\varepsilon=h\nu$, “ohne daß wir das Wiensche Verschiebungsgesetz herangezogen haben” (without having called on Wien's displacement law, this book's translation). Now $h$ is the size of an elementary region in the plane of states of a resonator, valid for every frequency.[^346-21]

Two things are put in: that equal areas of this plane are equally probable, for which the book points to Boltzmann's lectures on gases and to Gibbs, and that the finite area is the same $h$ for resonators of every frequency. The choice of the impulse matters, and here is this book's check. In the plane of $f$ and $\dot f$ the ellipse has half axes $\sqrt{2U/K}$ and $\sqrt{2U/L}$ and area $2\pi U/\sqrt{KL}=3c^3\sigma U/4\pi^2\nu^2$, with $K$ and $L$ of (33.423). Equal rings there would give an element proportional to $\nu^2/\sigma$, which depends on the damping of the particular resonator. Only the plane with the impulse gives an element free of it.

One gap remains, also this book's remark. If a resonator may be anywhere in its ring, and equal areas are equally probable, its energy is spread evenly over the ring from $n\varepsilon$ to $(n+1)\varepsilon$, with mean $(n+\tfrac12)\varepsilon$. The count in elements gives it $n\varepsilon$. The two differ by $\varepsilon/2$ for each resonator, which shifts $U$ by a constant. Pages 152 to 157 of the book do not mention it.

The book states at once what hangs on the finite size: with $h$ taken as infinitely small, one would come to a law that the book calls Rayleigh's, a special case of the general one.[^346-21] That question belongs to Chapter 36.


<figure id="fig34-31" class="fig drawn">
<a href="fig/rings-1906.svg"><img src="fig/rings-1906.svg" alt="Four concentric circles around the origin in the plane of the moment and the impulse, bounding rings of equal area. The boundaries are labeled U equal to 1, 2, 3 and 4 times h nu." width="600" height="538"></a>
<figcaption><strong>Fig. 34.31.</strong> Modern reconstruction of the construction of § 150 of the book of 1906, not of 1900 or 1901. The curves U = nhν in the plane of the moment f and the impulse p, with the axes scaled so that the ellipses are circles. Each ring has the area h. </figcaption>
</figure>
### Consequence

<figure id="fig34-32" class="fig gallery">
<a href="img/planck-1906-p154.jpg"><img src="img/planck-1906-p154.jpg" alt="h receives its name (1906, p. 154)." width="934" height="1500"></a>
<figcaption><strong>Fig. 34.32.</strong> h receives its name (1906, p. 154). <a href="https://archive.org/details/uberdietheoewarm00planrich/page/n169">Internet Archive</a></figcaption>
</figure>

The paper that the *Annalen* received on 7 January 1901, and printed in the third issue of that year's volume 4, set out the parts of the argument. The theorem on $N$ resonators was withdrawn. A definition of probability and a hypothesis of equal probability stood in its place. The count of complexions gave the entropy (34.304), the displacement law gave $\varepsilon=h\nu$, and the calculation from there to the law was printed. The relation (33.421) came from a theory with continuous energy, and the pages read did not discuss that. In 1906 the logarithm was derived from that proposition and the additivity of entropy, $h$ received a name, and the elements were read as equal regions of a plane of states.

Two constants stand in the result, $h$ and $k$, the paper's “universelle Constante”. The argument gives them no numbers. The paper takes them from two measurements on black bodies, and so did the talk of December. The next section follows those two measurements.

## 34.7 Charlottenburg and Berlin, June 1898 to January 1901. Two numbers, two constants

### Situation

This section goes back two and a half years, to June 1898. On the 14th of that month the *Annalen der Physik und Chemie* received a paper by Ferdinand Kurlbaum, a communication from the Physikalisch-Technische Reichsanstalt, the imperial institute of physics and technology in Charlottenburg. The usual arrangement of a bolometer, a thin strip whose resistance changes when radiation warms it, allowed no more than comparisons of one source with another. Kurlbaum had changed the procedure:[^347-1]

> “Durch das folgende, wesentlich geänderte Verfahren habe ich die von dem Bolometer absorbirte Wärmemenge direct auf eine Stromwärmemenge zurückgeführt und somit absolut messbar gemacht.”

In this book's translation: by the following, substantially changed procedure I have referred the quantity of heat absorbed by the bolometer directly to a quantity of heat produced by a current, and so made it measurable in absolute units. The method was applied to the radiation of a black body between 0 and 100 °C.

On 14 December 1900 Max Planck gave the German Physical Society values of two constants, $h$ on one page of the printed talk and $k$ two pages later, before any word on where the numbers came from. The page after that names two measurements, one by Kurlbaum and one by Otto Lummer and Ernst Pringsheim.[^347-2] The calculation is not in that print. It stands in §§ 11 and 12 of the paper that the *Annalen* received on 7 January 1901, which opens its part on numerical values with this sentence:[^347-3]

> “Die Werte der beiden Naturconstanten $h$ und $k$ lassen sich mit Hülfe der vorliegenden Messungen ziemlich genau berechnen.”

In this book's translation: the values of the two constants of nature $h$ and $k$ can be computed rather accurately with the help of the available measurements.

> **Question.** How do two measured numbers give $h$ and $k$, and how well?

### Work

#### 1. The result, and its premises

The two constants of the radiation law (34.242) have the values

$$
\begin{gathered}
h=6.55\cdot10^{-27}\ \mathrm{erg\cdot s},\\
k=1.346\cdot10^{-16}\ \mathrm{erg/degree}.
\end{gathered}\tag{34.361}
$$

*Premises.* The radiation law (34.242) holds at every frequency with one $h$ and one $k$. The body that radiates is black. The difference of the energy that 1 cm² of it sends out each second at 100 °C and at 0 °C is Kurlbaum's 0,0731 watt. At one temperature the intensity per wavelength is greatest at the wavelength $\lambda_m$ with $\lambda_mT=2940$ μ·degree, the number of Lummer and Pringsheim. The speed of light in the air of the laboratory is taken as $c=3\cdot10^{10}$ cm/s, and the absolute temperature as $T=t+273$, where $t$ is in degrees Celsius.

The values follow from the premises by calculation. They are no better than the two measured numbers, and the first half of this section is about those.

#### 2. Kurlbaum's measurement: radiation against electric current

The source was a black body after the design of W. Wien and O. Lummer: a brass cylinder, coated inside with a matt lacquer made of soot, in a brass box that could be filled with the steam of boiling water or brought to the temperature of melting ice. A shutter rinsed with water stood before the opening. A diaphragm with a mean diameter of 1,993 cm fixed the area that radiates to the strip. The bolometer was one arm of a Wheatstone bridge, so that a change of its resistance moves the needle of a galvanometer.[^347-4] The measurement has four parts: the equation that turns the readings into the quantity, the data, the inference, and the uncertainty.

**The equation.** The procedure has two halves. In the first, the measuring current $J_1$ flows through the strip, the shutter opens, and the radiation moves the needle. In the second there is no radiation; the current is raised to $J_2$, and the heat of the current itself moves the needle. $J_2$ is chosen so that the needle moves as far as before. Let $W_1$ be the resistance of the strip and $C$ the factor that turns electric power into heat per second. The heat that the raised current adds is $(J_2^2-J_1^2)W_1C$ each second; the warming by less than 0,1 degree changes $W_1$ by about three parts in ten thousand, which is neglected.[^347-5]

The two heats are not equal, and the reason is in the needle. The following premises are needed: the rise of temperature of the strip is proportional to the heat supplied, which the paper says is shown by experiment; the change of resistance is proportional to the rise of temperature; and the deflection of the needle is proportional to the change of resistance times the current that measures it. The first half reads the radiant heat $s$ per second with the current $J_1$, the second the added current heat with the current $J_2$. Equal deflections mean $J_1\,s=J_2\,(J_2^2-J_1^2)W_1C$, so

$$
s=(J_2^2-J_1^2)\,W_1C\,\frac{J_2}{J_1}.\tag{34.362}
$$

This is the paper's equation (1).[^347-5]

Next, $s$ must be turned into the emission of the source. Write $M$ for the energy that 1 cm² of a black surface sends into the half space each second. A black surface follows the cosine law of Lambert: into a small solid angle $d\Omega$ at the angle $\theta$ to its normal it sends the power $M\cos\theta\,d\Omega/\pi$ per unit area. Let the diaphragm, of radius $r_2$, be small against its distance from the strip, so that it acts as a point source of area $\pi r_2^2$. Then $s=Mr_2^2\int\cos\theta\,d\Omega$, the integral over the directions from the diaphragm to the strip. Draw the sphere about the center of the diaphragm that passes through the four corners of the strip, and let $r_1$ be its radius. Carry the strip onto this sphere along straight lines from the center, and project the patch so obtained onto the plane of the diaphragm. An element $r_1^2\,d\Omega$ of the sphere projects to the area $r_1^2\cos\theta\,d\Omega$. So the projection has the area $F=r_1^2\int\cos\theta\,d\Omega$, and $s=Mr_2^2F/r_1^2$, or

$$
\begin{gathered}
M=s\,\frac{r_1^2}{F\,r_2^2},\\
r_1^2=e^2+\frac{a^2}{4}+\frac{b^2}{4},
\end{gathered}\tag{34.363}
$$

with $e$ the distance of the strip from the diaphragm and $a$, $b$ the sides of the strip. With (34.362) put in for $s$, this is the paper's equation (2). The print first states the ratio $f:\pi r_1^2$, with $f=ab$, as an approximation. It then says that strictly the projected area $F$ must replace $f$, that for its data $F$ is 1/2 percent larger, and it gives $F$ in closed form.[^347-5] For the second bolometer that form gives $F=1.0052\,f$, the same as an integral over the strip (this book's numbers). The derivation above is this book's, in modern form.

The print also says that to take the diaphragm as a point causes an error of less than one part in a thousand, which it neglects.[^347-5] An integral over the strip and the whole diaphragm, taken as a disk that radiates uniformly by the cosine law, does not confirm that bound; the integral is this book's. At $e=18.94$ cm the strip takes up 0.27 percent less than it would from a point source of the same area, and so (34.363) gives $M$ too small by 0.27 percent. The page does not show how the bound was found.

The strip radiates as well as receives, and it has its own temperature. What the measurement gives is a net quantity, $M$ at the temperature of the body less $M$ at the temperature of the strip. Kurlbaum wrote $S$ for this emission; it is not an entropy. The law of Stefan, $M=\sigma T^4$ for a black surface, then turns one run into one value of the constant:

$$
\sigma=\frac{M(T_2)-M(T_1)}{T_2^4-T_1^4},\tag{34.364}
$$

where $T_2$ is the temperature of the body and $T_1$ that of the bolometer.[^347-6]

**The data.** Kurlbaum used two bolometers: $B_1$ with 10 strips and a measured area of 1003 mm², $B_2$ with 5 strips and 1129 mm². Their resistances at 17 °C, without the leads, were 33,87 and 8,095 ohm. The factor $C$ was set at 0,240. The page prints its unit as gram calories per square centimeter and second, which is not the unit of a factor from electric power to heat; gram calories per watt-second is meant, and this book reads the printed unit as a misprint.[^347-7] The eight runs are printed as follows, with temperatures in degrees Celsius and $\Delta M$, the net emission, in gram calories per cm² and second.[^347-8]

| Run | Bolometer | $t$ of bolometer | $t$ of body | $\Delta M$ | $\sigma\cdot10^{12}$ |
|---|---|---|---|---|---|
| 1 | $B_1$ | 18,7 | 100,1 | 0,01577 | 1,299 |
| 2 | $B_1$ | 18,2 | 99,0 | 0,01513 | 1,265 |
| 3 | $B_1$ | 18,1 | 99,8 | 0,01551 | 1,278 |
| 4 | $B_1$ | 16,7 | 99,9 | 0,01572 | 1,279 |
| 5 | $B_2$ | 16,7 | 99,8 | 0,01559 | 1,271 |
| 6 | $B_2$ | 17,0 | 99,9 | 0,01579 | 1,284 |
| 7 | $B_2$ | 16,9 | 100,1 | 0,01550 | 1,260 |
| 8 | $B_2$ | 17,2 | 99,7 | 0,01566 | 1,283 |

The mean of the last column is printed as 1,277. From the printed $\Delta M$ and temperatures, with $T=t+273$, this book recomputes seven of the eight values of $\sigma$ within 0.14 percent. Run 6 gives 1.288 against the printed 1,284; the page does not decide between a rounding of the temperatures, a misprint and a slip. The eight printed values lie from 1.3 percent below to 1.7 percent above their mean.

Run 8 can also be followed from the apparatus. The page gives a voltage of 4,065, and resistances in the bridge from which the currents are $J_1=7.280$ and $J_2=13.642$ milliampere. With $W_1=8.101$ ohm (the printed 8,095 at 17 °C, raised to 17.2 °C), $e=18.94$ cm, the sides 3.533 and 3.196 cm and $F=1.005f$, (34.362) and (34.363) give $\Delta M=0.01568$, 0.15 percent above the printed 0,01566. The premise that the strip at its working current has the resistance measured without the leads is this book's; the check shows that the printed equations and the printed column belong together.

**The inference.** The body was also set to 0 °C and to 100 °C in turn, and the quotient of the emission and the difference of the fourth powers came out as 2960 and 2951 in an arbitrary unit. The two agree within a third of a percent, and Kurlbaum takes the law of Stefan as fulfilled in this interval. From the mean $\sigma$ of the eight runs follows the net emission between 0 and 100 °C,[^347-9]

$$
\begin{gathered}
M_{100}-M_0\\
=0{,}01763\ \frac{\text{gram calories}}{\mathrm{cm^2\,s}}.
\end{gathered}\tag{34.365}
$$

**The uncertainty.** The paper gives no number for the total error. It names a doubt about the receiver:[^347-10]

> “Es ist noch nicht genau untersucht, wie weit das Bolometer absolut schwarz ist. Wenn Platinmoor auch innerhalb der sichtbaren Strahlen angenähert ebensoviel wie ein schwarzer Körper absorbirt, so kann doch in dem Gebiet der hier in Betracht kommenden langen Wellen leicht eine Abweichung von einigen Procenten vorhanden sein.”

In this book's translation: it has not yet been examined exactly how far the bolometer is absolutely black; even if platinum black absorbs in the visible rays approximately as much as a black body, in the region of the long waves in question here a deviation of some percent can easily be present. A strip that takes up less than all of the radiation makes $\sigma$ come out too small. The source, by another estimate of the paper, came within about 1 percent of an ideal black body.[^347-11] The pages on the sources of error name further ones. The temperature inside a strip of the bolometer is spread differently according to whether radiation or the current heats it; the paper reports from experiments that the difference between interior and surface is in any case less than 1 percent of the difference between bolometer and surroundings. It calls absorption by the carbon dioxide of the room air negligible. A change of the distance showed no noticeable diffuse reflection from the diaphragms.[^347-20]

#### 3. One constant in two units

<figure id="fig34-33" class="fig gallery">
<a href="img/annalen-1898-p759-kurlbaum.jpg"><img src="img/annalen-1898-p759-kurlbaum.jpg" alt="Kurlbaum&#x27;s number (1898, p. 759)." width="966" height="1500"></a>
<figcaption><strong>Fig. 34.33.</strong> Kurlbaum's number (1898, p. 759). <a href="https://archive.org/details/sim_annalen-der-physik_1898_65_4/page/n90">Internet Archive</a></figcaption>
</figure>

At the end of the paper Kurlbaum compares the result with those of earlier observers from 1874 to 1883, which are in gram calories, and then changes the unit. The calorie still carried considerable uncertainties, the page says, while the watt had been excellently defined in recent years. The result is[^347-12]

$$
\begin{gathered}
\sigma=5{,}32\cdot10^{-12}\ \mathrm{watt},\\
M_{100}-M_0=0{,}0731\ \frac{\mathrm{watt}}{\mathrm{cm^2}},
\end{gathered}\tag{34.366}
$$

where $\sigma$ is per cm² and fourth power of the degree. The two printed numbers do not agree with each other. The first gives $5.32\cdot10^{-12}\,(373^4-273^4)=0.07343$ watt per cm². The calorie value (34.365) with the factor 0.240 gives $0.01763/0.240=0.07346$. The printed 0,0731 is smaller than these by 0.45 and 0.49 percent. The page does not decide between a misprint and a slip of arithmetic, and no printed correction of this figure was found. Planck took 0,0731, in December 1900 and in January 1901.[^347-13] The number is kept here as printed, since the constants of 1900 were computed from it. With 0.07343 in its place $k$ would be $1.352\cdot10^{-16}$ and $h$ would be $6.578\cdot10^{-27}$, each 0.45 percent above the values from 0,0731; these are this book's numbers.

#### 4. The second number: the place of the maximum

The second measurement is on the spectrum of a black cavity. Its four parts were given in §33.6 and are recalled here.

*Equation.* At each temperature the intensity is measured as a function of the wavelength, the wavelength $\lambda_m$ of the greatest intensity is read from the curve, and the product $\lambda_mT$ is formed. By the displacement law (33.181) the product must be the same at all temperatures. *Data.* The series that gave the number was presented on 3 November 1899. It has eight temperatures from 621 to 1646 degrees absolute, with products from 2814 to 2980 μ·degree; the table is in §33.6.[^347-14] *Inference.* The authors print the mean as 2940. *Uncertainty.* They state none. This book computes a standard error of 19, or 0.65 percent, from the scatter of the eight values. A further series of the same paper gave 2930. Friedrich Paschen had found 2891 in April 1899, with an error that Paschen put at about 3 parts in a thousand at most.[^347-15]

The footnote of December 1900 cites a later page of Lummer and Pringsheim, where the 2940 is used to place the maximum of one curve: at 287 degrees it lies at 10,25 μ, and $2940/287=10.24$.[^347-16]

#### 5. The first equation: the total density

The first number concerns the whole spectrum, so the radiation law has to be integrated over all frequencies. Planck did this on p. 562 of the paper of January 1901.[^347-17] The integrand is expanded in a series of exponentials, and the series is integrated term by term. The print does not say why that is allowed. The following proof is modern and closes that step.

*Premises.* The density per unit frequency is $u_\nu$ of (34.242) for every $\nu>0$, with the same $h$ and $k$. The total density is its integral $u=\int_0^\infty u_\nu\,d\nu$. With $x=h\nu/kT$,

$$
u=\frac{8\pi k^4T^4}{c^3h^3}\int_0^\infty\frac{x^3\,dx}{e^x-1}.\tag{34.367}
$$

For $x>0$ the number $e^{-x}$ lies between 0 and 1, so the geometric series gives $1/(e^x-1)=\sum_{n\ge1}e^{-nx}$. Every term $x^3e^{-nx}$ is nonnegative. For nonnegative functions the integral of a sum is the sum of the integrals (the theorem of monotone convergence). Three integrations by parts give $\int_0^\infty x^3e^{-nx}\,dx=6/n^4$. Hence

$$
\int_0^\infty\frac{x^3\,dx}{e^x-1}=\sum_{n\ge1}\frac{6}{n^4}=6\,\zeta(4),\tag{34.368}
$$

where $\zeta(4)$ names the sum $\sum n^{-4}$. ∎

The print gives this sum as 1,0823. That value can be checked without a long calculation. The terms up to $n=10$ add to 1.082037. The rest of the sum lies between the integrals $\int_{11}^\infty x^{-4}dx$ and $\int_{10}^\infty x^{-4}dx$, that is between 0.000250 and 0.000333. So the sum lies between 1.08228 and 1.08238.

It also has a closed form, $\zeta(4)=\pi^4/90=1.082323$. A proof takes three lines. On $-\pi\le y\le\pi$ the Fourier series of $y^2$ is $\pi^2/3+4\sum_{n\ge1}(-1)^n\cos ny/n^2$. Parseval's identity for this continuous function reads $\frac1\pi\int_{-\pi}^{\pi}y^4\,dy=\frac12\left(\frac{2\pi^2}{3}\right)^2+\sum_{n\ge1}\frac{16}{n^4}$. The left side is $2\pi^4/5$, so $\sum n^{-4}=\left(\frac25-\frac29\right)\pi^4/16=\pi^4/90$. ∎

Therefore

$$
u=\frac{48\pi\,\zeta(4)\,k^4}{c^3h^3}\,T^4.\tag{34.369}
$$

The fourth power of the law of Stefan, assumed in (34.364), comes out of the radiation law, and its constant contains $h$ and $k$.

One more step links the density in a cavity to the emission of a surface. The radiation in the cavity goes equally in all directions, so the energy per unit volume and unit solid angle is $u/4\pi$. Through a unit area of an opening passes in each second the energy $c\cos\theta\,u/4\pi$ per unit solid angle. The integral of $\cos\theta$ over a half space is $\pi$. So

$$
M=\frac{cu}{4}.\tag{34.370}
$$

Let $u_1$ be the density at 1 degree, so that $u=u_1T^4$. Then $M_{100}-M_0=\frac{c}{4}u_1\,(373^4-273^4)$. With $M_{100}-M_0=7{,}31\cdot10^5$ erg per cm² and second,

$$
\begin{gathered}
u_1=\frac{4\cdot7.31\cdot10^5}{3\cdot10^{10}\,(373^4-273^4)}\\
=7.062\cdot10^{-15},\\
\frac{k^4}{h^3}=\frac{u_1c^3}{48\pi\,\zeta(4)}=1.1682\cdot10^{15}
\end{gathered}\tag{34.371}
$$

in units of erg, cm, second and degree. The print has 7,061 for the first number, the same value cut after the third decimal, and 1,1682 for the second, as its equation (14).[^347-17]

#### 6. The second equation: the maximum

The second number needs the law per wavelength. A band $d\lambda$ corresponds to a band of frequencies $d\nu=c\,d\lambda/\lambda^2$, so (34.242) gives an intensity per wavelength of the form

$$
E_\lambda=\frac{C\lambda^{-5}}{e^{c_2/\lambda T}-1},\qquad c_2=\frac{ch}{k},\tag{34.372}
$$

with $C$ a constant. This is the formula of October 1900 (34.121), now with its $c_2$ expressed by $h$ and $k$.

Put $x=c_2/\lambda T$. At fixed $T$ the intensity is a constant times $g(x)=x^5/(e^x-1)$, and as $\lambda$ runs through all positive values, so does $x$. A short calculation gives

$$
\begin{gathered}
\frac{g'(x)}{g(x)}=\frac5x-\frac{e^x}{e^x-1}\\
=\frac{5\,\bigl[\varphi(x)-1\bigr]}{x\,(e^x-1)},\\
\varphi(x)=\Bigl(1-\frac x5\Bigr)e^x.
\end{gathered}\tag{34.373}
$$

The print writes the condition for the maximum as $\varphi(x)=1$ and calls it a transcendental equation with the root 4,9651.[^347-18] That there is one such root, and that it marks a maximum, is not argued there; this is the modern proof. The derivative is $\varphi'(x)=(4-x)e^x/5$. So $\varphi$ starts at $\varphi(0)=1$, rises until $x=4$, where it is $e^4/5=10.92$, and falls from there on, with $\varphi(5)=0$. On $0<x\le4$ it is larger than 1. Beyond 4 it decreases without bound, so it passes the value 1 once, between 4 and 5. Call that point $x_m$. By (34.373), $g$ increases for $x<x_m$ and decreases for $x>x_m$. Hence there is one maximum, at $x_m$. ∎

The root is found by repeating $x\to5(1-e^{-x})$ from $x=5$. Between 4 and 5 the slope of this map is at most $5e^{-4}=0.092$, so each step brings the value closer to the root; the result is $x_m=4.965114$.

The premise “per wavelength” changes the result. The same radiation, taken per unit frequency, has its greatest value where $x=3(1-e^{-x})$, that is at $x=2.821$. The measured number is that of the curve per wavelength. Used with the other root, it would give a value of $h/k$ smaller by the factor 1.760.

From $x_m=ch/k\lambda_mT$, with $\lambda_mT=0.294$ cm·degree,

$$
\begin{gathered}
\frac hk=\frac{x_m\,\lambda_mT}{c}=\frac{4.9651\cdot0.294}{3\cdot10^{10}}\\
=4.866\cdot10^{-11}\ \mathrm{s\cdot degree}.
\end{gathered}\tag{34.374}
$$

#### 7. Two equations for two unknowns

Write $X=k^4/h^3$ and $r=h/k$, two letters for this section. Then

$$
\begin{gathered}
X r^3=\frac{k^4}{h^3}\cdot\frac{h^3}{k^3}=k,\\
X r^4=k\,r=h.
\end{gathered}\tag{34.375}
$$

Each pair of positive values of $X$ and $r$ gives one pair of $h$ and $k$. With (34.371) and (34.374), and no rounding between the steps, $h=6.5485\cdot10^{-27}$ erg·s and $k=1.3458\cdot10^{-16}$ erg/degree. Rounded, these are (34.361), which is now proved under its premises. The rounding has to come at the end: if the rounded $X=1.1682\cdot10^{15}$ and $r=4.866\cdot10^{-11}$ are used, $h$ comes out as $6.5495\cdot10^{-27}$ and $k$ as $1.3460\cdot10^{-16}$.

The paper of January 1901 prints the two values as equations (15) and (16) and adds: “Das sind dieselben Zahlen, welche ich in meiner früheren Mitteilung angegeben habe.” (These are the same numbers that I gave in my earlier communication, in this book's translation.)[^347-18]

The whole chain fits in one table.

| Quantity | Value | Where it comes from |
|---|---|---|
| $M_{100}-M_0$ | $7{,}31\cdot10^5$ erg/(cm²·s) | Kurlbaum, p. 759 |
| $\lambda_mT$ | 0,294 cm·degree | Lummer and Pringsheim |
| $u_1$ | $7.062\cdot10^{-15}$ erg/(cm³·degree⁴) | (34.371) |
| $k^4/h^3$ | $1.1682\cdot10^{15}$ | (34.371) |
| $h/k$ | $4.8658\cdot10^{-11}$ s·degree | (34.374) |
| $h$ | $6.5485\cdot10^{-27}$ erg·s | (34.375) |
| $k$ | $1.3458\cdot10^{-16}$ erg/degree | (34.375) |

#### 8. How well?

<figure id="fig34-34" class="fig drawn">
<a href="fig/h-k-two-lines.svg"><img src="fig/h-k-two-lines.svg" alt="On logarithmic scales for h and k, a line of slope three quarters and a line of slope one cross at a small angle, at h = 6.5485 and k = 1.3458. A second point, the present values, lies above both lines." width="600" height="700"></a>
<figcaption><strong>Fig. 34.34.</strong> Modern reconstruction. The emission fixes k⁴/h³ (solid line) and the maximum fixes h/k (dashed line). The scales give equal lengths to equal ratios, so the lines cross at 8.1 degrees and a small shift of one line moves the crossing far. The diamond marks the present values. </figcaption>
</figure>

Planck printed no uncertainty for $h$ or $k$. The formulas show how an error of a measurement passes to a constant. From (34.371) and (34.374), $X$ is proportional to $(M_{100}-M_0)\,c^2$ and $r$ to $\lambda_mT/c$. Hence

$$
\begin{gathered}
k\propto\frac{(M_{100}-M_0)\,(\lambda_mT)^3}{c},\\
h\propto\frac{(M_{100}-M_0)\,(\lambda_mT)^4}{c^2}.
\end{gathered}\tag{34.376}
$$

One percent in the emission is one percent in each constant. One percent in $\lambda_mT$ is 3.0 percent in $k$ and 4.1 percent in $h$. A drawing shows the reason for the large factors. On logarithmic scales for $h$ and $k$, the first measurement fixes a line of slope 3/4, the second a line of slope 1. The two lines cross at an angle of 8.1 degrees, so a small shift of either line moves the crossing point a long way.

A bound needs the errors of the inputs, and the prints give little. Kurlbaum allows some percent for the blackness of the bolometer; Lummer and Pringsheim state nothing. If one takes 3 percent for the emission and the standard error of 0.65 percent for $\lambda_mT$, and adds without regard to sign, the result is about 5 percent for $k$ and 6 percent for $h$. This estimate is this book's and rests on the two assumed figures.

The present values give a modern yardstick. Since 2019 the International System of Units fixes $h=6.62607\cdot10^{-27}$ erg·s, $k=1.380649\cdot10^{-16}$ erg/degree and $c$ exactly. The printed values (34.361) are smaller by 1.15 percent for $h$ and 2.51 percent for $k$. The unrounded values are smaller by 1.17 and 2.52 percent, and (34.376) divides these differences among the inputs.

| Input | Value used in 1900 | Present value | Input differs by | Factor in $k$ | Factor in $h$ |
|---|---|---|---|---|---|
| $M_{100}-M_0$, watt/cm² | 0.0731 | 0.07826 | −6.60 % | 0.9340 | 0.9340 |
| $\lambda_mT$, cm·degree | 0.2940 | 0.28978 | +1.46 % | 1.0444 | 1.0596 |
| $c$, cm/s | $3\cdot10^{10}$ | $2.99792\cdot10^{10}$ | +0.069 % | 0.9993 | 0.9986 |
| product | | | | 0.9748 | 0.9883 |

The errors of the two measurements work against each other. Had the emission alone been right, with $\lambda_mT$ left at 2940, $k$ would have come out 4.4 percent too large and $h$ 5.8 percent too large, farther from the present values than the constants that were printed. The small differences of 1900 are in part a compensation of two errors, and no statement about either measurement by itself.

#### 9. The correction of 1912

Kurlbaum returned to the constant in a paper received by the German Physical Society on 3 June 1912. Work of 1899 and 1900, and a study of the reflection of black surfaces by T. Royds, the paper says, give a correction of 2 to 3 percent for the lack of blackness of the bolometer, as Kurlbaum had always stated when asked:[^347-19]

> “Deshalb halte ich nach meinen Messungen den Wert von $5{,}32\cdot10^{-12}$ Watt + 2,5 Proz. = $5{,}45\cdot10^{-12}$ Watt für wahrscheinlich.”

In this book's translation: therefore I hold, according to my measurements, the value of 5.32 · 10⁻¹² watt plus 2.5 percent, that is 5.45 · 10⁻¹² watt, to be probable. With this $\sigma$ and the same $\lambda_mT$ the lines above give $h=6.739\cdot10^{-27}$ and $k=1.385\cdot10^{-16}$. These numbers are this book's. They differ from the present values by +1.7 and +0.3 percent. No mention of the figure 0,0731 was found in the pages of 1912.

#### 10. From May 1899 to December 1900

The constant $h$ had appeared before, under the letter $b$, in the paper of May 1899 (§33.8). There $b=6.885\cdot10^{-27}$, and $a=0.4818\cdot10^{-10}$ is what is now written $h/k$. In December 1900 the value of the constant was lower by 4.9 percent: from the printed inputs of both years, $h/b=0.9509$. The two calculations have the same shape. In 1899 the radiation law was Wien's, whose integral is $\int x^3e^{-x}dx=6$; in 1900 it was (34.242), whose integral is $6\zeta(4)$. Call $\Delta M$ the emission difference and $\Delta_4=373^4-273^4$. Then

$$
\begin{gathered}
b=\frac{(\Delta M)_{1899}\,c^2a^4}{12\pi\,\Delta_4},\\
h=\frac{(\Delta M)_{1900}\,c^2r^4}{12\pi\,\zeta(4)\,\Delta_4},
\end{gathered}\tag{34.377}
$$

and division gives

$$
\begin{gathered}
\frac hb=\frac1{\zeta(4)}\cdot\frac{(\Delta M)_{1900}}{(\Delta M)_{1899}}\cdot\Bigl(\frac ra\Bigr)^4\\
=0.9239\cdot0.9896\cdot1.0400\\=0.9509.
\end{gathered}\tag{34.378}
$$

Here $a$ is computed from the printed $c_2=14455$; the rounded $a$ and $b$ printed in 1899 give 0.9511.

| Factor | What changed | Printed reason |
|---|---|---|
| 0.9239 | the radiation law | the new law requires it |
| 0.9896 | Kurlbaum's number: 0,0731 watt of p. 759 in place of 0,01763 calories of p. 754 | none |
| 1.0400 | the second number: $4.9651\cdot2940$ in place of Paschen's $c_2=14455$ | none |

The second factor has two parts. One, 0.9951, is the discrepancy of 0.49 percent between Kurlbaum's two units. The other, 0.9944, is a difference of conversion: Kurlbaum's factor 0,240 means $416.7\cdot10^5$ erg to the calorie, and Planck had used $419\cdot10^5$ in 1899.

The third factor also has two parts. One, $(4.9651/5)^4=0.9724$, comes from the new law, which puts the maximum at another $x$. The other, $(2940/2891)^4=1.0695$, comes from the change of the measurement: Paschen's 14455 was five times a product $\lambda_mT=2891$. No print says why Planck passed to the number of Lummer and Pringsheim. What can be said from the formulas is this book's: a product $\lambda_mT$ is read from the curves without choice of a law, while $c_2=14455$ is tied to Wien's law; under the new law Paschen's product would give $c_2=4.9651\cdot2891=14354$. With Paschen's product in place of 2940, the constants of 1900 would have been $h=6.123\cdot10^{-27}$ and $k=1.280\cdot10^{-16}$, both this book's numbers, 7.6 and 7.3 percent below the present values.

The second constant $k$ has no letter of its own in the paper of 1899. The quotient $b/a$ stands where it would stand, and amounts to $1.429\cdot10^{-16}$ erg/degree.

### Consequence

Two numbers from two instruments give two constants. The emission of a black surface between ice and steam fixes $k^4/h^3$, and the place of the maximum of its spectrum fixes $h/k$. Each step between the readings and the constants is now a theorem or a stated premise. What limits the result is the blackness of one strip of platinum black, for which Kurlbaum allowed some percent in 1898 and 2.5 percent in 1912, and a mean of eight products with no stated error.

The two constants do not stand in the same kind of place. The constant $h$ fixes the size of the energy element, $\varepsilon=h\nu$, which belongs to the resonators and their radiation. The constant $k$ multiplies a logarithm: the entropy of the resonators is $k$ times the logarithm of the number of their complexions. It is measured in erg per degree, as an entropy is. Boltzmann's entropy of a gas has the same form, a constant times the logarithm of a number of arrangements (§28.6), and there the constant contains the gas constant for one molecule. No gas was weighed or counted in Kurlbaum's measurement or in that of Lummer and Pringsheim. The question is whether the constant that they fix is the constant of the gas. The next section takes it up.

## 34.8 Berlin, 14 December 1900 to 3 May 1901. A count of molecules from radiation

### Situation

This section goes back to 14 December 1900. When Max Planck, in the talk of that day, had given the law and had said on what it rests, the talk was not over:[^348-1]

> “Zum Schluss möchte ich noch auf eine wichtige Consequenz der entwickelten Theorie hinweisen, die zugleich eine weitere Prüfung ihrer Zulässigkeit ermöglicht.”

In this book's translation: in conclusion I should like to point out an important consequence of the theory developed, which at the same time makes possible a further test of its admissibility.

The consequence is a number of molecules. The gas laws contain the gas constant $R$ for one gram-molecule, the amount whose mass in grams is the molecular weight. They do not say how many molecules that amount holds. The kinetic theory had estimates from the sizes of molecules. O. E. Meyer's book on that theory introduces its own with caution: after the methods of the book it would not appear “an unallowable boldness” to try “to calculate the mass of a molecule in absolute measure, or at least to determine a limiting value of it”, in the words of the English translation of 1899.[^348-2]

Planck's passage on the subject was printed twice. It closes the talk of December, on pp. 244 and 245, and the *Annalen der Physik* received it again, with a longer derivation, on 9 January 1901, under the title “Ueber die Elementarquanta der Materie und der Elektricität” (on the elementary quanta of matter and of electricity).[^348-3]

> **Question.** Why does a constant of radiation give the number of molecules?

### Work

#### 1. The result, and its premises

Let $\omega$ be the mass of one molecule divided by the mass of a gram-molecule of the same substance, so that $1/\omega$ is the number of molecules in a gram-molecule, later written $N_{\rm A}$. Then

$$
\begin{gathered}\omega=\frac kR,\\\frac1\omega=\frac Rk=6{,}175\cdot10^{23}.\end{gathered}\tag{34.421}
$$

*Premises.* A gas of single atoms in which the forces between atoms can be neglected, so that $pV=n\omega RT$ for $n$ molecules at pressure $p$ and volume $V$. The constant $k$ of the resonators is the one that radiation fixes, (34.361), and $R=8{,}31\cdot10^7$ erg/degree. Gas and resonators can stand in one thermal equilibrium, at one absolute temperature $T$. The last premise is a rule that joins the two counts; Planck's rule is in part 3, and a proof from another rule in part 4. The number in (34.421) is Planck's,[^348-4] and it follows from the unrounded $k$ of (34.375).

#### 2. Boltzmann's entropy of a gas

The starting point is the result of 1877 that §28.6 followed. The paper of January 1901 states it so:[^348-5]

> “In seiner grundlegenden Abhandlung „Ueber die Beziehung zwischen dem zweiten Hauptsatz der mechanischen Wärmetheorie und der Wahrscheinlichkeitsrechnung bez. den Sätzen über das Wärmegleichgewicht“ hat Hr. L. Boltzmann die Entropie eines im Gleichgewicht befindlichen einatomigen Gases dargestellt durch den Logarithmus der Wahrscheinlichkeit des Zustandes”.

In this book's translation: in the fundamental treatise on the relation between the second law of the mechanical theory of heat and the calculus of probability, or the theorems on thermal equilibrium, L. Boltzmann represented the entropy of a monatomic gas in equilibrium by the logarithm of the probability of the state. The relation from p. 428 of that treatise, (28.320), is

$$
\int\frac{dQ}{\mu}=\frac23\,\Omega=\frac23\ln\mathfrak P.\tag{34.422}
$$

Here $dQ$ is the heat supplied, in mechanical units, $\mathfrak P$ the number of complexions of the velocities, and $\mu$ the mean kinetic energy of an atom. Boltzmann and Planck write $T$ for $\mu$. This book keeps $T$ for the absolute temperature, as §28.6 did.

The change from $\mu$ to $T$ takes two lines. Let $m$ be the mass of a gram-atom, so that one atom has the mass $\omega m$, and let $\overline{v^2}$ be the mean square of the speed. Then $\mu=\tfrac12\omega m\,\overline{v^2}$, and the kinetic theory gives $\overline{v^2}=3RT/m$. Hence

$$
\mu=\frac32\,\omega RT.\tag{34.423}
$$

Then $dQ/T=\tfrac32\,\omega R\,dQ/\mu$, and by (34.422)

$$
\begin{gathered}\int\frac{dQ}{T}=\frac32\,\omega R\cdot\frac23\ln\mathfrak P\\=\omega R\ln\mathfrak P.\end{gathered}\tag{34.424}
$$

The factor $2/3$ cancels. It was the price of measuring temperature by the mean kinetic energy. The talk of December writes the result as $\omega R\log\mathfrak P_0$, where $\mathfrak P_0$ is the number of complexions of the most probable distribution of velocities, the “Permutabilität”. It calls $R$ the known gas constant, $8{,}31\cdot10^7$ for $O=16$.[^348-6] The logarithm is the natural one.

So there are two entropies of one form. The gas has $\omega R\ln\mathfrak P_0$, and the resonators have $k\ln\mathfrak R_0$ (§34.5, (34.250)), each up to an additive constant.

#### 3. Planck's step: one factor

<figure id="fig34-35" class="fig gallery">
<a href="img/vdpg-1900-p244-molecules.jpg"><img src="img/vdpg-1900-p244-molecules.jpg" alt="A count of molecules from radiation (p. 244)." width="1002" height="1500"></a>
<figcaption><strong>Fig. 34.35.</strong> A count of molecules from radiation (p. 244). <a href="https://archive.org/details/verhandlungende01goog/page/n254">Internet Archive</a></figcaption>
</figure>

The paper of January states the condition under which the two may be compared:[^348-7]

> “Der hier auftretende Zusammenhang zwischen Entropie und Wahrscheinlichkeit hat wohl nur dann einen physikalischen Sinn, wenn er allgemein gilt, nicht nur für die Geschwindigkeiten der Atome und die Schwingungen der Resonatoren einzeln, sondern auch für beide Vorgänge zusammengenommen.”

In this book's translation: the connection between entropy and probability that appears here has, it may be said, a physical meaning only if it holds generally, not only for the velocities of the atoms and the vibrations of the resonators singly, but also for both processes taken together. The sentence is in the *Annalen* print; the December print comes to the step without it.

Put resonators into the gas. By the theory, the entropy of the whole is proportional to the logarithm of the number of all complexions, velocities and radiation together. The electromagnetic theory of radiation, the print says, makes the velocities of the atoms completely independent of the distribution of the radiant energy. So the number for the whole is the product of the two numbers, and with one factor of proportionality $f$,[^348-8]

$$
f\ln(\mathfrak P_0\,\mathfrak R_0)=f\ln\mathfrak P_0+f\ln\mathfrak R_0.\tag{34.425}
$$

The first term on the right is the entropy of the velocities and the second that of the radiation. Comparison with the two expressions that each has by itself gives

$$
f=\omega R=k.\tag{34.426}
$$

The comparison can be made strict by a step that is this book's. If $f\ln\mathfrak P_0$ and $\omega R\ln\mathfrak P_0$ are the entropy of the same gas in all its states, up to constants, then $(f-\omega R)\ln\mathfrak P_0$ does not change when the state changes. The number $\mathfrak P_0$ does change, for example with the energy. So $f=\omega R$. The same argument with $\mathfrak R_0$ gives $f=k$.

The step has four premises. (1) One factor $f$ serves for the gas, for the resonators, and for both together. (2) The two numbers of complexions multiply, because velocities and radiation are independent. (3) Boltzmann's expression for the gas. (4) The gas laws with $R$. The first premise is a hypothesis. It cannot be proved from the radiation law or from the gas theory, each of which knows one of the two systems.

#### 4. A proof from another rule

The following proof is this book's and is modern in form. It does not assume an entropy $f\ln W$ for the gas or for the combined system. It assumes something about which division of energy the system takes.

*Premises.*

1. The system is a vessel of fixed volume that holds $n$ atoms of an ideal gas and the resonators. Its energy $E$ is fixed and is the sum $E_g+E_r$ of the energy of the gas and that of the resonators; the energy of their interaction is neglected. The energy of the radiation in the vessel is held apart.
2. A complexion of the whole is a pair, one complexion of the velocities and one of the resonators. All pairs that belong to the energy $E$ are equally probable. The numbers of atoms and of resonators of each frequency are large, and the energies are treated as continuous variables. For one division of the energy, $E_g$ to the gas and $E_r$ to the resonators, the logarithm of the number of pairs is then taken to be $\ln\mathfrak P_0(E_g)+\ln\mathfrak R_0(E_r)$. For the resonators this is the leading form (34.249), and among the frequencies the largest division stands for all of them (§34.5, part 9). For the gas the largest distribution of the velocities stands for all of them; this proof assumes that and does not prove it.
3. The state that the system takes up is the division with the largest number of pairs.
4. For the gas, $\ln\mathfrak P_0=\tfrac{3n}2\ln E_g+{\rm const}$ at fixed $n$ and volume. This is the energy dependence of (28.310).
5. The gas is the thermometer: $E_g=\tfrac32n\,\omega RT$, which is (34.423) for $n$ atoms.
6. For the resonators, $d\ln\mathfrak R_0/dE_r=1/kT_r$, where $T_r$ is the temperature in the radiation law (34.242), as in (34.250). Bodies in equilibrium have one temperature, $T_r=T$, and the radiation law was measured on the scale of the gas thermometer.

*Proof.* Write $\kappa(E_r)=d\ln\mathfrak R_0/dE_r$. We must make

$$
\begin{gathered}
F(E_r)=\ln\mathfrak R_0(E_r)+\frac{3n}2\ln(E-E_r),\\
0<E_r<E,
\end{gathered}
$$

as large as possible. Its slope is

$$
F'(E_r)=\kappa(E_r)-\frac{3n}{2\,(E-E_r)}.\tag{34.427}
$$

By (34.251) in §34.5 the number $\kappa$ decreases strictly from arbitrarily large values to zero as the energy of the resonators grows from zero. The second term increases strictly from $3n/2E$ without bound as $E_r$ goes toward $E$. So $F'$ decreases strictly from positive values without bound to negative values without bound. It is zero at one point $E_r^*$, where $F$ has its one maximum. There $\kappa(E_r^*)=3n/2E_g^*$, with $E_g^*=E-E_r^*$. The left side is $1/kT_r$ by premise 6, and the right side is $1/\omega RT$ by premise 5. With $T_r=T$,

$$
\frac1{kT}=\frac1{\omega RT},\qquad k=\omega R.\tag{34.428}
$$

∎

The constant of the radiation is the gas constant for one molecule. The result does not depend on the number of atoms, the number of resonators, the frequency or the total energy. The two rules that carry it, premises 2 and 3, are of the same kind as Planck's hypothesis of equal probability, now for the joint system.

#### 5. The arithmetic

<figure id="fig34-36" class="fig drawn">
<a href="fig/chain-k-to-e.svg"><img src="fig/chain-k-to-e.svg" alt="A chain of boxes. From k, divided by the gas constant R, comes the mass ratio omega. From omega come the molecules in a gram-molecule, the mass of a hydrogen atom, the molecules in a cubic centimeter and the elementary charge. A separate branch from k gives alpha. Each arrow names its outside input." width="600" height="950"></a>
<figcaption><strong>Fig. 34.36.</strong> Modern reconstruction. From the k of radiation to the constants of atoms, with the input that each step takes from outside radiation. The print does not give the charge of a gram-ion; 9654 is supplied in this book. </figcaption>
</figure>

With $\omega=k/R$ the rest is multiplication and division. The talk of December goes on:[^348-4]

> “oder: auf ein g-Molecül eines jeden Stoffes gehen $1/\omega=6{,}175\cdot10^{23}$ wirkliche Molecüle.”

In this book's translation: or: to a gram-molecule of any substance go $6.175\times10^{23}$ actual molecules. The other numbers are the mass of the hydrogen atom, $1{,}01\,\omega$; the number $n_0$ of gas molecules in 1 cm³ at 0 °C and 1 atmosphere, which the print calls Loschmidt's constant and writes with a Gothic N; the mean kinetic energy $\alpha$ of an atom at the absolute temperature 1, which it calls the Boltzmann-Drude constant and which is $\tfrac32k$; and the charge $e$ of a positive ion of one valence, or of an electron, which is the charge of a gram-ion times $\omega$:[^348-9]

$$
\begin{gathered}
m_{\rm H}=1{,}01\,\omega\\
=1{,}64\cdot10^{-24}\ \mathrm g,\\
n_0=\frac{1013200}{R\cdot273\cdot\omega}=2{,}76\cdot10^{19},\\
\alpha=\tfrac32\,\omega R=\tfrac32\,k\\
=2{,}02\cdot10^{-16}\ \mathrm{erg/degree},\\
e=4{,}69\cdot10^{-10}\\
\text{electrostatic units}.
\end{gathered}\tag{34.429}
$$

The unrounded $k$ of (34.375) gives all these figures as printed. The printed $k=1{,}346\cdot10^{-16}$ would give $1/\omega=6.174\cdot10^{23}$, and the printed $\omega=1{,}62\cdot10^{-24}$ would give $6.173\cdot10^{23}$; the difference from 6,175 is rounding.

Not every input comes from radiation. The print gives no source for $R$, for the atomic weight 1,01 of hydrogen, for 1013200 dyn/cm² as the pressure of one atmosphere, or for 273. The charge of a gram-ion is called known and is not printed. From $e=4{,}69\cdot10^{-10}$ and $\omega$ this book infers $2.896\cdot10^{14}$ electrostatic units, which is 9653 electromagnetic units. With 9654 the line gives $e=4.690\cdot10^{-10}$.

#### 6. How accurate?

<figure id="fig34-37" class="fig gallery">
<a href="img/vdpg-1900-p245-elementary-charge.jpg"><img src="img/vdpg-1900-p245-elementary-charge.jpg" alt="The elementary charge (p. 245)." width="1002" height="1500"></a>
<figcaption><strong>Fig. 34.37.</strong> The elementary charge (p. 245). <a href="https://archive.org/details/verhandlungende01goog/page/n255">Internet Archive</a></figcaption>
</figure>

The print ends with a claim:[^348-10]

> “Alle diese Beziehungen beanspruchen, wenn die Theorie überhaupt richtig ist, nicht annähernde, sondern absolute Gültigkeit. Daher fällt die Genauigkeit der berechneten Zahlen wesentlich mit derjenigen der relativ unsichersten, der Strahlungsconstanten $k$, zusammen, und übertrifft somit bei weitem alle bisherigen Bestimmungen dieser Grössen. Ihre Prüfung durch directere Methoden wird eine ebenso wichtige wie notwendige Aufgabe der weiteren Forschung sein.”

In this book's translation: if the theory is correct at all, all these relations claim not approximate but absolute validity. The accuracy of the calculated numbers therefore coincides essentially with that of the relatively most uncertain one, the radiation constant $k$, and thus exceeds by far all determinations of these quantities made so far. Their test by more direct methods will be a task of further research as important as it is necessary.

The first half of the argument is arithmetic. In (34.421) and (34.429), $\omega$, $\alpha$ and $e$ are proportional to $k$, and $1/\omega$ and $n_0$ to $1/k$. If $R$ and the charge of a gram-ion are known much better than $k$, the relative error of each number is that of $k$. By the proportionality (34.376),

$$
\frac1\omega\propto\frac{c}{(M_{100}-M_0)\,(\lambda_mT)^3},\tag{34.430}
$$

so 1 percent more in $\lambda_mT$ lowers the number of molecules by 2.9 percent, and 1 percent more in the emission lowers it by 1 percent. The print states no uncertainty for $k$. This book's estimate in §34.7 was about 5 percent. The statement that the numbers exceed earlier ones in accuracy is therefore Planck's judgment, with no error bound beside it.

The present values show how far off the numbers were. Since 2019 the International System of Units fixes the number in a gram-molecule (the mole) and the charge $e$ by definition.

| Quantity | Planck, 1900 | Present value | Planck differs by |
|---|---|---|---|
| Molecules in a gram-molecule | $6{,}175\cdot10^{23}$ | $6.022\cdot10^{23}$ | +2.5 % |
| Elementary charge, electrostatic units | $4{,}69\cdot10^{-10}$ | $4.803\cdot10^{-10}$ | −2.4 % |
| Molecules in 1 cm³ | $2{,}76\cdot10^{19}$ | $2.687\cdot10^{19}$ | +2.7 % |
| $\alpha=\tfrac32k$, erg/degree | $2{,}02\cdot10^{-16}$ | $2.071\cdot10^{-16}$ | −2.5 % |

With Kurlbaum's corrected constant of 1912 (§34.7) and everything else unchanged, the number in a gram-molecule becomes $6.000\cdot10^{23}$, 0.4 percent below the present value, and $e$ becomes $4.826\cdot10^{-10}$, 0.5 percent above it. These two numbers are this book's.

#### 7. The four comparisons

<figure id="fig34-38" class="fig gallery">
<a href="img/meyer-1899-p335-molecule-number.jpg"><img src="img/meyer-1899-p335-molecule-number.jpg" alt="Meyer&#x27;s number of hydrogen molecules (1899, p. 335)." width="866" height="1500"></a>
<figcaption><strong>Fig. 34.38.</strong> Meyer's number of hydrogen molecules (1899, p. 335). <a href="https://archive.org/details/kinetictheoryofg00meyeuoft/page/n356">Internet Archive</a></figcaption>
</figure>

<figure id="fig34-39" class="fig gallery">
<a href="img/annalen-1900-p578-drude.jpg"><img src="img/annalen-1900-p578-drude.jpg" alt="Drude&#x27;s number for the Loschmidt constant (p. 578)." width="943" height="1500"></a>
<figcaption><strong>Fig. 34.39.</strong> Drude's number for the Loschmidt constant (p. 578). <a href="https://archive.org/details/sim_annalen-der-physik_1900_1_3/page/n139">Internet Archive</a></figcaption>
</figure>

Beside the numbers the print sets numbers of others. Each rests on something, and the comparison is as good as that basis.

**Meyer.** The print says: “Hr. O. E. Meyer berechnet diese Zahl auf $640\cdot10^{21}$, also nahe übereinstimmend.” (O. E. Meyer computes this number at $640\cdot10^{21}$, and so in close agreement, in this book's translation.) The citation is to the second German edition of Meyer's book, p. 337.[^348-4] That German page was not opened for this book. In the English translation of the second edition, the number rests on the sizes of molecules: the molecules in 1 cm³ of air can cover an area of 18400 cm², the area of one is taken as about $3\times10^{-16}$ cm², and the quotient is $N=61\times10^{18}$, “about 60 trillion molecules” in 1 cm³ of any gas at atmospheric pressure.[^348-11] This is 2.2 times Planck's $n_0$. The English translation of the second edition has the passage on p. 335:[^348-12]

> “Hydrogen is about fourteen times lighter than air, and there are therefore about 640 trillions of hydrogen molecules in 1 milligram”.

A trillion there is $10^{18}$, as the line before on the same page shows, where $770\times60$ is “46,000 trillion”. So the page gives $640\cdot10^{18}$ molecules in one **milligram**, which is $6.40\cdot10^{23}$ in one **gram** of hydrogen. Planck's $640\cdot10^{21}$ is this figure per gram, set beside a number per gram-molecule. A gram-molecule of hydrogen, H₂, has a mass of 2.016 g. It holds, by Meyer's page, $1.29\cdot10^{24}$ molecules, 2.09 times Planck's number and 2.14 times the present one. Hans Kangro, in an edition of Planck's papers of 1972, noted the same: “Planck interpreted Meyer's results incorrectly. For Meyer spoke of ‘640 trillion molecules per mg’ of hydrogen.” Kangro computes $1.29\cdot10^{24}$ and adds that others of Meyer's time also used such nearly doubled values.[^348-13] On the evidence of the translation and of that note, the close agreement printed in 1900 and again in 1901 does not exist.

**Drude.** The print gives two numbers from Paul Drude's electron theory of metals: $n_0=2{,}1\cdot10^{19}$ and $\alpha=2{,}65\cdot10^{-16}$. Drude's theory gives the quotient of the heat conductivity and the electric conductivity of a metal in terms of $\alpha/e$ and the temperature. From silver at 18 °C Drude obtains $\alpha/e=4{,}42\cdot10^{-7}$. To get $\alpha$ alone, Drude takes the charge $e=6\cdot10^{-10}$ found by J. J. Thomson, and then gets $n_0$ from the gas laws.[^348-14] So both numbers contain Thomson's charge. They are also one comparison and not two: for an ideal gas $p=n_0\cdot\tfrac23\alpha\,T$, so $n_0\,\alpha=3p/2T$ is fixed by the pressure and the temperature. Drude's product and Planck's agree to the rounding, as they must.

The quotient $\alpha/e$ needs no charge of Thomson's. Planck's numbers give $4.30\cdot10^{-7}$, 2.6 percent below the $4{,}42\cdot10^{-7}$ that Drude computes from the measurements of Jaeger and Diesselhorst on silver; Planck does not print this comparison. It has a limit that is easy to miss. By (34.429),

$$
\begin{gathered}
\frac\alpha e=\frac{\tfrac32\,k}{\omega\times(\text{charge of a gram-ion})}\\
=\frac32\,\frac{R}{\text{charge of a gram-ion}}.
\end{gathered}\tag{34.431}
$$

The constant $k$ has dropped out. The quotient follows from the gas constant and from electrolysis alone, whatever the radiation law says. Its agreement with silver speaks for Drude's theory and these two data, and it does not test the constants of radiation.

**Richarz.** F. Richarz computed in 1894 the charge of one valence from the total charge of one sign carried by 1 cm³ of hydrogen, known from electrolysis, divided by the number of molecules in that volume, for which Richarz took about $10^{20}$. The paper marks the result with the sign $\approx$ instead of the equals sign to show its uncertainty, and says that the extreme values of the number of molecules in its table would change the result up to thirty times, or down to a twelfth.[^348-15] Planck quotes $1{,}29\cdot10^{-10}$ without the sign. With Planck's $n_0$ in place of $10^{20}$, Richarz's charge of hydrogen gives $4.68\cdot10^{-10}$. That is agreement by construction: the same electrolysis and the same $n_0$. The difference between 1,29 and 4,69 lies in the assumed number.

**Thomson.** The last value is a measurement of the charge. J. J. Thomson in 1898 sent X rays through a gas, measured the current that the ions carried, and counted the ions from a cloud of water drops formed on them by a sudden expansion, the size of the drops being found from the rate at which the cloud fell. For air, after a factor $8/9$ for the part of the current that the water in the vessel carried, the result is $e=6\cdot5\times10^{-10}$. Four runs with hydrogen, not corrected for the drops that form without the rays, gave values from 5·5 to 8·0, with a mean of 6·7.[^348-16] No uncertainty is printed. Planck calls this value the recent one (“neuerdings”). It is 39 percent above Planck's $e$ and 35 percent above the present one.

| Comparison | Printed value | What it rests on | Distance from Planck's value |
|---|---|---|---|
| Meyer, molecules per gram-molecule | $640\cdot10^{21}$ | per gram of hydrogen, not per gram-molecule | 109 % above, after correction |
| Drude, $n_0$ and $\alpha$ | $2{,}1\cdot10^{19}$; $2{,}65\cdot10^{-16}$ | Thomson's charge and the gas law | 24 % below; 31 % above |
| Richarz, $e$ | $1{,}29\cdot10^{-10}$ | an assumed $10^{20}$ molecules per cm³ | 72 % below |
| Thomson, $e$ | $6{,}5\cdot10^{-10}$ | a cloud of drops | 39 % above |

As determinations independent of Planck's $k$, the printed numbers are Meyer's from gas theory, Richarz's from an assumed number of molecules and Thomson's charge; the two of Drude inherit the latter. All of them lie 24 percent or more from Planck's. The present values lie within 3 percent. The print asks for a test by “more direct methods” and does not name them.


<figure id="fig34-40" class="fig gallery">
<a href="img/thomson-electrician-1896.jpg"><img src="img/thomson-electrician-1896.jpg" alt="J. J. Thomson (printed 1896)." width="700" height="783"></a>
<figcaption><strong>Fig. 34.40.</strong> J. J. Thomson (printed 1896). <a href="https://commons.wikimedia.org/wiki/File:JJ_Thomson.jpg">Wikimedia Commons</a></figcaption>
</figure>
#### 8. Boltzmann's answer

<figure id="fig34-41" class="fig gallery">
<a href="img/vdpg-1901-p76-election.jpg"><img src="img/vdpg-1901-p76-election.jpg" alt="Boltzmann and Planck on one list (May 1901)." width="973" height="1500"></a>
<figcaption><strong>Fig. 34.41.</strong> Boltzmann and Planck on one list (May 1901). <a href="https://archive.org/details/verhandlungende02goog/page/n75">Internet Archive</a></figcaption>
</figure>

What is known of Boltzmann's view of the work comes from Planck. Twenty years later, in the Nobel lecture of 2 June 1920 on the origin of quantum theory, Planck recalled an answer to a paper that Planck had sent. After the combinatorial procedure for the resonators, the lecture says:[^348-17]

> “und es gewährte mir eine besonders wertvolle Genugtuung für manche durchgemachte Enttäuschung, daß Ludwig Boltzmann in dem Briefe, mit dem er die Zusendung meines Aufsatzes beantwortete, sein Interesse und sein grundsätzliches Einverständnis mit dem von mir eingeschlagenen Gedankengang zu erkennen gab.”

In this book's translation: and it gave me a particularly valuable satisfaction, for many a disappointment gone through, that Ludwig Boltzmann, in the letter with which he answered the sending of my paper, showed his interest and his agreement in principle with the line of thought that I had taken. The sentence does not name the paper and gives no date. The letter is not known to us. The edition of Boltzmann's letters of 1994 lists a letter of thanks with no text, inferred from Planck's words.[^348-18]

A record of the two names side by side is dated. On 3 May 1901 the German Physical Society elected its board by acclamation: “Hr. L. Boltzmann, Vorsitzender” (chairman), and among the others “Hr. M. Planck, Rechnungsführer” (treasurer).[^348-19] The minute shows no act of one toward the other.

The same lecture of 1920 adds a later remark on the constant $k$: it is often called Boltzmann's constant, “obwohl Boltzmann selber sie meines Wissens niemals eingeführt hat” (although Boltzmann, so far as Planck knows, never introduced it, in this book's translation). The sentence goes on to explain this, as probable: from occasional remarks, Boltzmann seems not to have thought at all that an exact measurement of the constant could be carried out. And it says that since then a whole number of methods have been found to measure the mass of a single molecule with almost the same accuracy as that of a planet.[^348-20] Those methods and their numbers are the subject of Chapter 37.

### Consequence

<figure id="fig34-42" class="fig gallery">
<a href="img/annalen-1901-p564-constants.jpg"><img src="img/annalen-1901-p564-constants.jpg" alt="The first page of Planck&#x27;s paper on the elementary quanta in the Annalen, with Boltzmann&#x27;s relation and the gas constant (p. 564)." width="961" height="1500"></a>
<figcaption><strong>Fig. 34.42.</strong> The first page of Planck's paper on the elementary quanta in the Annalen, with Boltzmann's relation and the gas constant (p. 564). <a href="https://archive.org/details/sim_annalen-der-physik_1901_4_3/page/n141">Internet Archive</a></figcaption>
</figure>

A measurement of the emission of a black surface and of the place of a maximum gives the number of molecules in a gram-molecule, and with the atomic weight the mass of an atom: $1{,}64\cdot10^{-24}$ g for hydrogen. The route has three links: the radiation law fixes $k$; one entropy, or one most probable division of energy, makes $k$ the gas constant for one molecule; the gas laws then give the count. The charge of the electron follows from electrolysis. The numbers were given in the talk of 14 December 1900, and the present values differ from them by less than 3 percent. On the evidence of the English translation of Meyer's book and of Kangro's note, the agreement claimed in the print rested on a number that had been misread.

What holds the chain together is the premise that one relation between entropy and probability serves atoms and resonators alike. The paper of January 1901 states it as a condition: the relation has a physical meaning only if it holds generally. A premise for all systems cannot be drawn from two examples. Can the laws of heat be derived for any mechanical system? Chapter 35 takes up this question.

## Symbols used in individual sections

A letter can change its meaning from one section to another. Subscripts name a particular value of the quantity. Units are centimeter, gram, second and degree unless the table says otherwise.

### §34.1

| Symbols | Meaning in this section |
|---|---|
| $u_\lambda$, $u_\nu$, $U$, $T$, $\theta$ | Energy density per unit wavelength (erg/cm⁴) and per unit frequency (erg s/cm³); mean energy of a resonator (erg); absolute temperature, written $\theta$ in the print. |
| $\lambda$, $\nu$, $c$ | Wavelength (cm, or μ in quoted numbers); frequency (1/s); speed of light. |
| $n$, $p_r$ | Number of degrees of freedom; momenta with kinetic energy $\tfrac12\sum p_r^2$. |
| $\omega$, $a$, $\varphi$, $E$, $\Theta$ | For one mode: angular frequency (1/s), amplitude, phase, total energy (erg) and a time (s). |
| $q$, $m_1$, $m_2$, $m_3$, $\lvert m\rvert$ | Reciprocal of the wavelength (1/cm; the print has $k$); the three whole numbers of a mode (print: $p$, $q$, $r$) and their length. |
| $L$, $V$, $c_s$, $x$ | Side (cm) and volume (cm³) of the cube; speed of sound; a point in the space of the whole numbers. |
| $N(R)$, $R$, $h$, $dN$ | Number of triples; radius and thickness of the shell, in units of the lattice ($h$ is not Planck's constant here); number of modes in a band. |
| $\psi$, $c_1$, $c_2$, $x$ | Function of (33.181); constants of the forms of Wien and Rayleigh ($c_2$ in μ·degree where a number is given); variable of the integral (34.6). |
| $d$, $t$, $p$, $q$, $r$, $\mu$ | Sign of a differential; time (s); in the print, the three whole numbers of a mode; after a number, the micrometer. |

### §34.2

| Symbols | Meaning in this section |
|---|---|
| $T$, $T_0$, $T_1$, $T_2$, $\lambda$, $\lambda_m$ | Absolute temperature, that of the shutter, two temperatures; wavelength (μ) and that of the greatest intensity. |
| $E$, $E_1$, $E_2$, $E_m$ | Intensity per unit wavelength on the scale of the apparatus; its values at two temperatures and at $\lambda_m$. |
| $C$, $c$, $\mu$, $\nu$ | Constants of (34.61); $c$ is not the speed of light; $\mu$ and $\nu$ are two exponents, and $\nu$ is not a frequency. After a number, μ is the micrometer. |
| $D$, $G$, $\alpha(\lambda)$, $w(\lambda)$ | Deflection of the galvanometer; a constant of scale; correction for absorption in the prism; factor to unit wavelength. |
| $x$, $y$, $s$, $\psi$, $g$, $\Gamma$, $c_{\rm loc}$ | $x=\lambda T$; $y=c/(\lambda T)^\nu$; $s=1/T$; a function of $x$; an auxiliary function; Euler's Gamma function; the local constant of (34.70). |
| $d$, $\theta$ | Sign of a differential; in the product $\lambda\theta$, Rayleigh's letter for the temperature. |

### §34.3

| Symbols | Meaning in this section |
|---|---|
| $U$, $S$, $S''$, $T$ | Energy (erg), entropy (erg/degree) and second derivative of the entropy of one resonator; absolute temperature. |
| $\alpha$, $\beta$, $\kappa$, $\beta_1$, $K$ | Constants of 19 October ($\alpha<0$, $\beta>0$); $\kappa=-\alpha$; $\beta_1=\beta/\nu$; a constant of integration. |
| $\gamma$, $\Phi$, $n$ | Constant of $\Phi=\gamma/U^2$ (§33.9); $\Phi=-\tfrac35S''$; number of resonators. |
| $u_\nu$, $u_\lambda$, $g$, $A$, $E$, $C$, $c_1$, $c_2$ | Energy densities; function of (33.181); constant of (34.122); intensity on a free scale and its constant; constant of Hettner's formula; constant of the exponent (cm·degree). |
| $z$, $y$, $\Sigma$ | $z=\beta/\kappa T$ in part 4; $y=U/\beta$ in part 5 and $U/\nu$ in part 6; function of $U/\nu$. |
| $p$, $q$, $F_p$, $w$, $x$, $M$ | Exponents, functions and variables of the comparison family in part 9. |
| $d$, $f$ | Sign of a differential; a function, in $S=f(U/\nu)$. |

### §34.4

| Symbols | Meaning in this section |
|---|---|
| $T$, $t$, $T_s$, $\lambda$, $\lambda_j$, $w_j$ | Absolute and Celsius temperature; temperature of shutter and diaphragm (293); wavelength (μ); wavelengths and weights of a band. |
| $D$, $K$, $w(\lambda)$, $E$, $E_{\rm tab}$, $f$ | Reading; constant of the apparatus, and in (34.190) the slope of a line; response of surfaces and thermopile; intensity; value of the tables (132 at 1273); weighted sum. |
| $K$, $D_1$, $D_2$, $S$, $P_1$ to $P_4$, $M$, $T$ | In the description of the apparatus: black body, diaphragms, shutter, surfaces, mirror, thermopile. |
| $r_1$, $r_2$, $n$, $b$ | Reflected fractions; number of reflections; zero point of a straight line (degrees). |
| $C$, $c$, $\mu$, $\nu$, $\psi$ | Constants of a formula ($c$ is that of the exponent, μ·degree); exponents 4 and 1.3; function of the displacement law. |
| $x$, $u$, $g$, $h$ | $x=c/\lambda T$ or $\lambda T$; $u=x/2$, and in (34.191) $u=c/\lambda$; two auxiliary functions of the proof of (34.188). |
| $\beta_T$, $R(u)$, $p(z)$ | $1/293-1/T$; ratio of (34.191); an auxiliary function. |
| $d$, $\delta$ | Sign of a differential; in Solution 34.4, a small remainder (degrees). |

### §34.5

| Symbols | Meaning in this section |
|---|---|
| $N$, $N'$, $N_i$, $m$, $\nu_i$ | Numbers of resonators of one frequency; in part 7 the classes are numbered $i=1$ to $m$. |
| $E$, $E'$, $E_i$, $E_0$, $E_t$, $E_i^*$ | Energy of one class; of all resonators; of resonators and radiation together (erg); the values at the maximum. |
| $P$, $x$, $\varepsilon$, $n_i$ | Number of energy elements; $P/N$; the element (erg); elements of resonator $i$. |
| $\mathfrak R$, $\mathfrak R_0$, $\mathfrak R_i$, $\vartheta$ | Numbers of complexions; absolute temperature as printed. |
| $\lambda$, $J$, $W(\mathbf w)$, $w_j$, $M$, $Y$, $p(P)$, $s$ | In part 4, $\lambda$ is Boltzmann's number of energy units; total number of complexions; number of one row; occupation numbers; the largest $W$; number of rows; number of partitions; an auxiliary number. |
| $C$, $g(x)$, $F$, $\kappa$ | $\binom{N+P}{N}$; $(1+x)\ln(1+x)-x\ln x$; the function to be made largest; the common slope (1/erg). |
| $\Pr(n)$, $n$, $q$, $c_1$, $c_2$ | Probability that one resonator has $n$ elements; $q=x/(1+x)$, the ratio of successive probabilities for many resonators; constants of the formula of October. |
| $d$, $i$, $j$, $\mu$ | Sign of a differential; summation indices; after a number, the micrometer. |

### §34.6

| Symbols | Meaning in this section |
|---|---|
| $S$, $S_N$, $U$, $U_N$, $N$, $P$, $\varepsilon$, $W$ | Entropy and energy of one resonator and of $N$; number and size of the elements; probability, its factor not fixed. |
| $E$, $\psi$, $\psi_c$, $F$, $u$ | Energy density per wavelength of black radiation; functions of the displacement law; density per unit frequency. |
| $\mathfrak K$, $\varphi$, $G$, $\Sigma$, $C(\nu)$ | Intensity of one polarized ray; function with $u_\nu=\nu^3\varphi(\nu/T)$; $G=c^3\varphi/8\pi$; entropy as a function of $U/\nu$; a term of integration. |
| $a_\nu$, $k_\nu$, $y$, $z$ | $\nu/\varepsilon_\nu$; a factor that may depend on $\nu$; $U/\nu$; $z=T/\nu$ in part 4 and $h\nu/kT$ in part 6. |
| $a$, $b$ | Planck's constants of May 1899, and in the proof on whole numbers of complexions two whole numbers. |
| $f(W)$, $n$, $m$ | Entropy as a function of the probability; whole numbers. |
| $f$, $\dot f$, $p$, $K$, $L$, $\sigma$ | Dipole moment and its rate; impulse $L\dot f$ (print: $g$); constants of (33.423); logarithmic decrement. |
| $d$, $g$, $x$ | Sign of a differential; $g(x)=(1+x)\ln(1+x)-x\ln x$ of §34.5; its variable. |

### §34.7

| Symbols | Meaning in this section |
|---|---|
| $J_1$, $J_2$, $W_1$, $C$ | Measuring current and raised current (A); resistance of the strip (ohm); electrothermal factor, and in (34.372) the constant of the intensity. |
| $s$, $M$, $\Delta M$, $S$ | Radiant heat taken up per second; emission of 1 cm² of a black surface per second and its differences; $S$ is Kurlbaum's letter for this emission, not an entropy. |
| $e$, $a$, $b$, $f$, $F$, $r_1$, $r_2$, $d\Omega$, $\theta$ | Distance from diaphragm to strip; sides, area and projected area of the strip; distance from the center of the diaphragm to the corners of the strip; radius of the diaphragm; solid angle; angle with the normal. |
| $\sigma$, $T_1$, $T_2$, $t$ | Constant of emission; temperatures of bolometer and body; Celsius temperature. |
| $u_\nu$, $u$, $u_1$, $\zeta(4)$, $x$, $y$ | Densities per unit frequency, in all, and at 1 degree; the sum $\sum n^{-4}$; $h\nu/kT$ or $c_2/\lambda T$; variable of a Fourier series. |
| $E_\lambda$, $c_2$, $g$, $\varphi$, $x_m$ | Intensity per wavelength; $ch/k$; $x^5/(e^x-1)$; $(1-x/5)e^x$; its root 4.965114. |
| $X$, $r$, $\Delta_4$, $a$, $b$ | $k^4/h^3$; $h/k$; $373^4-273^4$; in part 10, Planck's constants of 1899. |
| $B_1$, $B_2$, $n$ | Kurlbaum's two bolometers; index of a sum. |

### §34.8

| Symbols | Meaning in this section |
|---|---|
| $\omega$, $R$, $n$, $n_0$, $1/\omega$ | Mass of a molecule over the mass of a gram-molecule; gas constant; number of atoms in the vessel; molecules in 1 cm³; molecules in a gram-molecule. |
| $k$, $f$, $\alpha$, $e$ | Constant of the radiation law; Planck's common factor; $\tfrac32k$; elementary charge (electrostatic units). |
| $\mu$, $m$, $\overline{v^2}$, $Q$, $p$, $V$, $T$ | Mean kinetic energy of an atom; mass of a gram-atom; mean square speed; heat in mechanical units; pressure; volume; absolute temperature. |
| $\mathfrak P$, $\mathfrak P_0$, $\mathfrak R_0$, $\Omega$ | Numbers of complexions of velocities and of resonators; $\Omega=\ln\mathfrak P$. |
| $E$, $E_g$, $E_r$, $T_r$, $F$, $\kappa$ | Energy in all, of the gas and of the resonators; temperature in the radiation law; the function to be made largest; $d\ln\mathfrak R_0/dE_r$. |
| $N$, $m_{\rm H}$, $M$, $\lambda_m$ | In the quotation from Meyer's book a number of molecules in 1 cm³; mass of the hydrogen atom; emission of §34.7; wavelength of the maximum. |
| $d$ | Sign of a differential. |

## Not found

- **January to June 1900.** The note of June gives no argument for its exponential factor. Its month is from a catalog record. No letter or meeting between Rayleigh and Planck was found.
- **Aachen.** The day of issue of the print of Lummer and Pringsheim is not on the pages read. The paper of Lummer and Jahnke and the dispersion measurement of Rubens and Trowbridge were not opened.
- **The formula of 19 October.** The postcard of 7 October is known from Hettner's article alone. The numbers with which Planck illustrated the formula are not printed. Planck's account of 1943 was read in the machine text of a reprint.
- **Fifty-one microns.** Beckmann's dissertation was not opened. The authors state no error as a number. Three printed cells of the tables do not recompute, and the pages do not decide why.
- **14 December 1900.** The calculation from the count to the law is not printed, and the minutes print no discussion. On the one scan read, two exponents on p. 242 look like the figure 8. The Paris reports of Wien and Lummer were not opened.
- **January 1901.** No page of 1900 or 1901 read here states a rule on the energies that a single vibrating resonator can have at a moment, or discusses the element beside the continuous theory behind (33.421). Whether the number that the prints write under a resonator is meant as the energy that it has is open between historians (§34.6, part 7). The works of Klein, Kuhn, Needell and Galison on this question, and Kangro's book of 1970, were not opened.
- **The constants.** No printed correction of the arithmetic behind Kurlbaum's 0,0731 was found (the correction of 1912 concerns the blackness of the bolometer, §34.7), and no printed reason for the change from Paschen's number to that of Lummer and Pringsheim. Planck prints no uncertainty for $h$ or $k$.
- **The atoms.** The German p. 337 of Meyer's book was not opened. The print gives no source for $R$, for the atomic weight of hydrogen or for the pressure of one atmosphere. No text and no date of Boltzmann's letter was found; the edition of Boltzmann's letters infers it from Planck's words.

## Problems

Each problem states its data and assumptions. Where a problem takes values from a section, it says so.

**Problem 34.1. A total and a maximum (§34.1).** Rayleigh's formula of June 1900 is $u_\lambda=c_1T\lambda^{-4}e^{-c_2/\lambda T}$, with positive constants $c_1$ and $c_2$. (a) Find the total energy density, the integral over all wavelengths. (b) At which wavelength is $u_\lambda$ greatest at a fixed temperature? Compare with Wien's form, $c_1\lambda^{-5}e^{-c_2/\lambda T}$.

**Problem 34.2. Two temperatures at 12.3 μ (§34.2).** At 12.3 μ Lummer and Pringsheim give the intensity 1,29 at 1200 degrees absolute and 1,96 at 1650, on one scale. (a) By what factor does Wien's formula $E=C\lambda^{-5}e^{-c/\lambda T}$ with $c=14{,}455$ μ·degree let the intensity grow? (b) Which constant $c$ gives the observed factor? (c) How far can the rounding of the two readings move that constant?

**Problem 34.3. The premise of March (§34.3).** One resonator has $S''=-\kappa/U(\beta+U)$ with positive constants $\kappa$ and $\beta$. Put $\Phi=-\tfrac35S''$. The premise of March 1900 was that $n$ equal resonators of total energy $nU$ have the same function, $\Phi(nU)=\Phi(U)/n$, which is (33.490). (a) Find $n\,\Phi(nU)/\Phi(U)$. (b) Evaluate it for $n=10$ and $U=\beta$. (c) For which energies is the premise nearly true?

**Problem 34.4. The second term (§34.4).** Planck's formula is $E=C\lambda^{-5}/(e^{x}-1)$ with $x=c/\lambda T$. For $x>0$ one has $1/x-\tfrac12<1/(e^x-1)<1/x-\tfrac12+x/12$. Take $c=14{,}455$ μ·degree, $\lambda=51.2$ μ and $T=1500$ degrees absolute. (a) How large is the second term of the expansion against the first? (b) Compare the two-term value of $(c/\lambda)/(e^x-1)$ with its exact value.

**Problem 34.5. Three resonators and four elements (§34.5).** Three numbered resonators share four equal elements of energy. A complexion says how many elements each resonator has, and all complexions are equally probable. (a) List the complexions, sorted by the figures that they contain. (b) Compare the logarithm of the number in the largest row with that of the total number. (c) Find the probability that the first resonator has $n$ elements.

**Problem 34.6. Between two limits (§34.6).** The mean energy of a resonator is $U=h\nu/(e^{h\nu/kT}-1)$. The limit of a small element gives $U=kT$. The limit of a large element gives Wien's form, $U=h\nu\,e^{-h\nu/kT}$. Find $U/kT$ by all three for $h\nu=kT$ and for $h\nu=5kT$.

**Problem 34.7. Kurlbaum's corrected constant (§34.7).** A black surface sends out $\sigma T^4$ per cm² and second, and $\sigma=cu_1/4$, where the radiation in a cavity has the energy density $u_1T^4$. The radiation law gives $u_1=48\pi\zeta(4)k^4/c^3h^3$ with $\zeta(4)=\pi^4/90$, and its maximum per wavelength is at $\lambda_mT=ch/kx_m$ with $x_m=4.965114$. Take $\sigma=5.45\cdot10^{-12}$ watt per cm² and fourth power of the degree (1 watt is $10^7$ erg/s), $\lambda_mT=2940$ μ·degree (1 μ is $10^{-4}$ cm) and $c=3\cdot10^{10}$ cm/s. Find $h$ and $k$, and compare them with $6.55\cdot10^{-27}$ erg·s and $1.346\cdot10^{-16}$ erg/degree. The values of 1900 rest on 0,0731 watt per cm² for the difference of the emission between 373 and 273 degrees absolute.

**Problem 34.8. One input improved (§34.8).** Use the relations of Problem 34.7 and the same $c$, now with $\sigma=5.32\cdot10^{-12}$ watt cm⁻² degree⁻⁴ and $\lambda_mT=2898$ μ·degree, and take $k=\omega R$ with $R=8.31\cdot10^7$ erg/degree. (a) Find $k$ and the number $1/\omega$ of molecules in a gram-molecule. (b) The present values are $k=1.381\cdot10^{-16}$ erg/degree, $1/\omega=6.022\cdot10^{23}$, $\sigma=5.670\cdot10^{-12}$ watt cm⁻² degree⁻⁴ and $\lambda_mT=2898$ μ·degree. What does the result show about the two inputs of 1900, $\sigma=5.30\cdot10^{-12}$ (from 0,0731 watt) and $\lambda_mT=2940$?

## Solutions

**Solution 34.1.** (a) Put $x=c_2/\lambda T$, so that $\lambda=c_2/Tx$ and $|d\lambda|=c_2\,dx/Tx^2$. Then $c_1T\lambda^{-4}|d\lambda|=c_1T^4c_2^{-3}x^2\,dx$, and $x$ runs from 0 to infinity. Since $\int_0^\infty x^2e^{-x}\,dx=2$,

$$
u=\frac{2c_1}{c_2^{\,3}}\,T^4.
$$

(b) The derivative of $\ln u_\lambda$ is $-4/\lambda+c_2/\lambda^2T$. It is positive below $\lambda T=c_2/4$ and negative above, so the maximum is at $\lambda T=c_2/4$. Wien's form has it at $\lambda T=c_2/5$.

**Solution 34.2.** At one wavelength $C\lambda^{-5}$ cancels, so

$$
\frac{E(1650)}{E(1200)}=\exp\!\left[\frac c\lambda\left(\frac1{1200}-\frac1{1650}\right)\right],
$$

and the bracket in the parentheses is $1/4400$. (a) $c/\lambda=1175.2$ degrees, and the factor is $e^{0.2671}=1.306$. The observed factor is $1.96/1.29=1.519$. (b) $c=4400\times12.3\times\ln(1.96/1.29)=22{,}640$ μ·degree. (c) The readings lie between 1,285 and 1,295 and between 1,955 and 1,965. The smallest ratio gives $c=22{,}290$ and the largest 22,990. This is about 1.5 percent either way, against a difference of about 8200 from 14,455.

**Solution 34.3.** (a) $\Phi(U)=\tfrac35\kappa/U(\beta+U)$ and $\Phi(nU)=\tfrac35\kappa/nU(\beta+nU)$. Hence

$$
\frac{n\,\Phi(nU)}{\Phi(U)}=\frac{\beta+U}{\beta+nU}.
$$

(b) $2\beta/11\beta=2/11$. (c) The premise asks for the value 1. The ratio is below 1 for every $n\ge2$ and $U>0$. It is near 1 when $nU$ is small against $\beta$, which is Wien's region. For $U$ large against $\beta$ it tends to $1/n$.

**Solution 34.4.** Here $c/\lambda=282.32$ degrees and $x=0.18822$. The given bounds, times $c/\lambda$, read $T-c/2\lambda+\delta$ with $0<\delta<(c/\lambda)^2/12T$. (a) The second term is $c/2\lambda=141.16$ degrees, which is 9.4 percent of $T=1500$. (b) Two terms give 1358.84 degrees. The exact value is 1363.3, larger by 4.4, inside the bound $\delta<4.43$.

**Solution 34.5.** (a)

| Figures | Complexions | Number |
|---|---|---:|
| 4, 0, 0 | 400, 040, 004 | 3 |
| 3, 1, 0 | 310, 301, 130, 103, 031, 013 | 6 |
| 2, 2, 0 | 220, 202, 022 | 3 |
| 2, 1, 1 | 211, 121, 112 | 3 |

The total is $15=6!/2!\,4!$. (b) The largest row has 6: $\ln6=1.792$ and $\ln15=2.708$, a ratio of 0.66. (c) If the first resonator has $n$ elements, the other two share $4-n$ in $5-n$ ways. So $\Pr(n)=(5-n)/15$: the values are 5/15, 4/15, 3/15, 2/15 and 1/15, with the sum 1 and the mean 4/3.

**Solution 34.6.** With $z=h\nu/kT$, $U/kT=z/(e^z-1)$. For $z=1$ it is 0.582, against 1 for the small element and $e^{-1}=0.368$ for Wien's form. For $z=5$ it is 0.0339, against 1 and $5e^{-5}=0.0337$. At $z=1$ both limits are far off. At $z=5$ Wien's form is within 0.7 percent, and $U=kT$ is about 30 times too large.

**Solution 34.7.** In erg units $\sigma=5.45\cdot10^{-5}$. So $u_1=4\sigma/c=7.267\cdot10^{-15}$ erg cm⁻³ degree⁻⁴. Then

$$
\begin{gathered}
\frac{k^4}{h^3}=\frac{u_1c^3}{48\pi\,\zeta(4)}=1.2021\cdot10^{15},\\
\frac hk=\frac{x_m\,\lambda_mT}{c}=4.8658\cdot10^{-11}.
\end{gathered}
$$

With $X=k^4/h^3$ and $r=h/k$ one has $k=Xr^3$ and $h=kr$. So $k=1.385\cdot10^{-16}$ erg/degree and $h=6.739\cdot10^{-27}$ erg·s. Both are larger than the values of 1900 by the factor 1.029, which is the ratio of $5.45\cdot10^{-12}$ to the $5.296\cdot10^{-12}$ that belongs to 0,0731 watt. A change of the emission passes to $h$ and to $k$ and leaves $h/k$ as it was.

**Solution 34.8.** (a) $u_1=4\sigma/c=7.093\cdot10^{-15}$, $k^4/h^3=1.1735\cdot10^{15}$ and $h/k=4.7963\cdot10^{-11}$, so $k=1.295\cdot10^{-16}$ erg/degree and $1/\omega=R/k=6.418\cdot10^{23}$. (b) The value of $k$ is 6.2 percent low and the number 6.6 percent high. The value $\lambda_mT=2898$ is the present one, while $\sigma=5.32\cdot10^{-12}$ is 6.2 percent below the present value. With the second input improved and the first left nearly as it was, the result is farther from the truth than Planck's $6.175\cdot10^{23}$, which is 2.5 percent high. In 1900 the error of $\sigma$ (6.6 percent low) and that of $\lambda_mT$ (1.5 percent high, taken to the third power in $k$) worked against each other.

[^340-1]: Type D. Lord Rayleigh, “Remarks upon the Law of Complete Radiation”, [*Philosophical Magazine* (5) 49](https://archive.org/details/londonedinburgh549190lond), 1900, p. 539. The month is from a catalog record; the pages do not print it.

[^341-1]: Type D. Lord Rayleigh, “The Law of Partition of Kinetic Energy”, [*Philosophical Magazine* (5) 49](https://archive.org/details/londonedinburgh549190lond), 1900, pp. 98–118, on pp. 98–100; p. 113 carries the signature line of No. 296, January 1900.
[^341-2]: Type D. The same paper, p. 111.
[^341-3]: Type D. The same paper, p. 117.
[^341-4]: Type D. The same paper, p. 118.
[^341-5]: Type D. Lord Rayleigh, “Remarks upon the Law of Complete Radiation”, the same volume, pp. 539–540. The pages do not print the month; June is taken from a catalog record.
[^341-6]: Type D. The same note, p. 539.
[^341-7]: Type D. The same note, p. 539.
[^341-8]: Type D. The same note, p. 540. For the cube the print cites § 267 of Rayleigh's *Theory of Sound*.
[^341-9]: Type D. The same note, p. 540, expressions (6) and (7).
[^341-10]: Type D. The same note, p. 540.
[^341-11]: Type R. Lord Rayleigh, [*Scientific Papers*, vol. 4](https://archive.org/details/scientificpapers04rayliala), p. 485, 1903, a footnote dated 1902 to the reprint of the note.

[^342-1]: Type D. O. Lummer and E. Pringsheim, “Ueber die Strahlung des schwarzen Körpers für lange Wellen”, [*Verhandlungen der Deutschen Physikalischen Gesellschaft* 2](https://archive.org/details/verhandlungende01goog), 1900, No. 12a, pp. 163–180; the head and note 1 on p. 163. The citations of Paris reports are on pp. 166 and 173, that of Rayleigh on p. 174.
[^342-2]: Type D. H. Rubens and F. Kurlbaum, “Anwendung der Methode der Reststrahlen zur Prüfung des Strahlungsgesetzes”, [*Annalen der Physik* (4) 4](https://archive.org/details/sim_annalen-der-physik_1901_4_4), 1901, pp. 649–666, at p. 649, note 2. The note gives the date and the name of Pringsheim; the town is in the note of Lummer and Pringsheim.
[^342-3]: Type D. Lummer and Pringsheim 1900, pp. 163–166. The formula is their equation (1); Table I, p. 164, has the values at 1.21 and 4.96 μ; p. 164 the value 18,500; p. 165 Paschen and Wanner; p. 166 Planck.
[^342-4]: Type D. Lummer and Pringsheim 1900, p. 173, equations (8), with the pairs of Wien, Thiesen and Rayleigh; p. 180 for the result. The paper of O. Lummer and E. Jahnke, *Annalen der Physik* 3, 1900, pp. 283–297, was not opened for this book. The value $\lambda_mT=2940$ is on p. 176 and 14,700 on p. 169.
[^342-5]: Type D. Lummer and Pringsheim 1900, p. 167. The words state that the prism belonged to Rubens. G. Hettner, *Die Naturwissenschaften* 10, 1922, p. 1035, says that Rubens lent it (type R).
[^342-6]: Type D. Lummer and Pringsheim 1900, pp. 167 and 169.
[^342-7]: Type D. Lummer and Pringsheim 1900, pp. 167–168 and 170.
[^342-8]: Type D. Lummer and Pringsheim 1900, pp. 167–168.
[^342-9]: Type D. Lummer and Pringsheim 1900, pp. 168–169. The premises, the letters of (34.62) and the estimate of 0.4 percent are this book's. The dispersion is that of H. Rubens and A. Trowbridge, *Annalen der Physik und Chemie* 60, 1897, pp. 724–739, as cited there; it was not opened for this book.
[^342-10]: Type D. Lummer and Pringsheim 1900, p. 169.
[^342-11]: Type D. Lummer and Pringsheim 1900, pp. 175–176.
[^342-12]: Type D. Lummer and Pringsheim 1900, pp. 169–171, with Fig. 1 on p. 170.
[^342-13]: Type D. Lummer and Pringsheim 1900, p. 171, Table II and the text around it. The sentence quoted is printed there in spaced type.
[^342-14]: Type D. Lummer and Pringsheim 1900, p. 178, Table III; the scale is described on p. 177.
[^342-15]: Type D. Lummer and Pringsheim 1900, p. 179.
[^342-16]: Type D. Lummer and Pringsheim 1900, p. 172. The values from (34.64) and their limits are this book's.
[^342-17]: Type D. Lummer and Pringsheim 1900, p. 168 for the correction of at most 5 percent, p. 175 for the absorption factors and the omitted correction, p. 178 for the air.
[^342-18]: Type D. Lummer and Pringsheim 1900, p. 171.
[^342-19]: Type D. Lummer and Pringsheim 1900, pp. 173–174.
[^342-20]: Type D. Lord Rayleigh, [*Philosophical Magazine* (5) 49](https://archive.org/details/londonedinburgh549190lond), 1900, p. 540; Lummer and Pringsheim 1900, p. 179.
[^342-21]: Type D. Lummer and Pringsheim 1900, p. 174.
[^342-22]: Type D. Lummer and Pringsheim 1900, p. 174; the passage runs on to p. 175.
[^342-23]: Type D. Lummer and Pringsheim 1900, p. 180.
[^342-24]: Type D. M. Planck, “Ueber eine Verbesserung der Wien'schen Spectralgleichung”, *Verhandlungen* 2, 1900, No. 13, pp. 202–204, at p. 204, note 4.

[^343-1]: Type R. G. Hettner, “Die Bedeutung von Rubens Arbeiten für die Plancksche Strahlungsformel”, *Die Naturwissenschaften* 10, Heft 48, 1 December 1922, pp. 1033–1038, on p. 1036 ([record of the article](https://zenodo.org/records/2441107)). The name Heinrich Rubens is printed so on p. 1033.
[^343-2]: Type R. The same article, p. 1036, with the formula numbered (4) there and its footnote.
[^343-3]: Type R. The same article, p. 1036, equations (6), (7) and (8). The words quoted in translation are “den überaus glücklichen Gedanken, beide Formeln in der Weise zu verbinden”.
[^343-4]: Type D. M. Planck, “Ueber eine Verbesserung der Wien'schen Spectralgleichung”, [*Verhandlungen der Deutschen Physikalischen Gesellschaft* 2](https://archive.org/details/verhandlungende01goog), 1900, No. 13, pp. 202–204, on p. 203. The session is that of 19 October; the day of issue of the number was not seen.
[^343-5]: Type D. The same paper, p. 203, footnote 2, which refers to p. 731 of the paper of March 1900.
[^343-6]: Type D. The same paper, p. 204.
[^343-7]: Type D. The same paper, p. 204, footnote 1.
[^343-8]: Type D. The same paper, p. 204.
[^343-9]: Type D. The same volume, p. 181, minutes of the session of 19 October 1900.
[^343-10]: Type D. Planck, the same paper, p. 202, text and footnote 1.
[^343-11]: Type D. The same paper, p. 204. The footnotes there cite Thiesen, the same volume, p. 67; Lummer and Jahnke, *Annalen der Physik* (4) 3, 1900, p. 288; Lummer and Pringsheim, the same volume, p. 174.
[^343-12]: Type R. Hettner, p. 1036.
[^343-13]: Type R. M. Planck, “Zur Geschichte der Auffindung des physikalischen Wirkungsquantums”, *Die Naturwissenschaften* 31, 1943, read in the machine text of the reprint in *Vorträge, Reden, Erinnerungen*, Springer 2001, p. 20. The passage is given here in paraphrase.
[^343-14]: Type D. H. Rubens and F. Kurlbaum, [*Sitzungsberichte der Königlich Preussischen Akademie der Wissenschaften zu Berlin*](https://digilib.bbaw.de/digilib/Scaler?fn=/silo10/Bibliothek.tiff/10-sitz/1900-2/tif/&dw=1100&pn=230), 1900, pp. 929–941, on p. 931: “nachdem unsere Versuche bereits abgeschlossen waren”. The version of 1901 in the *Annalen* has “im wesentlichen bereits abgeschlossen” (§34.4).
[^343-15]: Type D. O. Lummer and E. Pringsheim, [*Verhandlungen der Deutschen Physikalischen Gesellschaft* 3](https://archive.org/details/verhandlungende02goog), 1901, p. 39.

[^344-1]: Type D. H. Rubens and F. Kurlbaum, “Über die Emission langwelliger Wärmestrahlen durch den schwarzen Körper bei verschiedenen Temperaturen”, [*Sitzungsberichte* of the Berlin Academy 1900](https://digilib.bbaw.de/digilib/Scaler?fn=/silo10/Bibliothek.tiff/10-sitz/1900-2/tif/&dw=1100&pn=228), pp. 929–941. The presentation is recorded on p. 927, the day of issue, “Ausgegeben am 1. November”, on p. 961. Kohlrausch's forename is as in §30.2.
[^344-2]: Type H. H. Kant, “Rubens, Heinrich”, [*Neue Deutsche Biographie* 22](https://www.deutsche-biographie.de/gnd116669187.html), 2005, pp. 154–155, and the Catalogus Professorum of the Technische Universität Berlin for the date 15 May 1900; W. Fritz, “Kurlbaum, Ferdinand”, [*Neue Deutsche Biographie* 13](https://www.deutsche-biographie.de/gnd117555266.html), 1982, pp. 323–324. Only extracts of these entries were seen, not the whole articles.
[^344-3]: Type D. *Sitzungsberichte* 1900, p. 931: “nachdem unsere Versuche bereits abgeschlossen waren”. H. Rubens and F. Kurlbaum, “Anwendung der Methode der Reststrahlen zur Prüfung des Strahlungsgesetzes”, [*Annalen der Physik* (4) 4](https://archive.org/details/sim_annalen-der-physik_1901_4_4), 1901, pp. 649–666, at p. 652: “nachdem unsere Versuche im wesentlichen bereits abgeschlossen waren”.
[^344-4]: Type D. *Annalen* (4) 4, p. 649, note 2, on the results for fluorite.
[^344-5]: Type D. *Sitzungsberichte* 1900, pp. 932–933. Beckmann's dissertation, Tübingen 1898, was not opened; G. Hettner, *Die Naturwissenschaften* 10, 1922, p. 1035, says that it was made at the suggestion and under the direction of Rubens (type R). The comparison of 14,500 with 26,000 is on p. 933.
[^344-6]: Type D. *Sitzungsberichte* 1900, p. 938: “zwischen 0° und 1500° wächst die Reststrahlung innerhalb der Fehlergrenze proportional mit der Temperaturdifferenz zwischen dem strahlenden und dem bestrahlten Körper”, said of fluorite and then of rock salt.
[^344-7]: Type D. *Sitzungsberichte* 1900, pp. 932–933. Equation (34.182) is this book's. The band of fluorite is described there as a range of “metallic reflection” with two maxima.
[^344-8]: Type D. *Sitzungsberichte* 1900, pp. 934–935, with note 3 on p. 934.
[^344-9]: Type D. *Sitzungsberichte* 1900, p. 934, and Fig. 1, p. 933.
[^344-10]: Type D. *Sitzungsberichte* 1900, pp. 935–937; the holders of the thermocouple determinations are named on p. 937.
[^344-11]: Type D. *Sitzungsberichte* 1900, p. 933. The two products are this book's arithmetic.
[^344-12]: Type D. The wavelengths and the weight are on pp. 932–933, the matching at 1000 °C on pp. 939–940. The number 132, about the rock salt deflection in millimeters, is explained in *Annalen* (4) 4, p. 662, note 1. Equations (34.184) and (34.185) are this book's.
[^344-13]: Type D. *Sitzungsberichte* 1900, p. 940, note 1.
[^344-14]: Type D. *Sitzungsberichte* 1900, pp. 929–931, equations (1) to (5) and note 4 on p. 931.
[^344-15]: Type D. *Sitzungsberichte* 1900, p. 931. The proof for Planck's form is this book's.
[^344-16]: Type D. *Sitzungsberichte* 1900, pp. 931–932.
[^344-17]: Type D. *Sitzungsberichte* 1900, pp. 940–941, Tables I and II; *Annalen* (4) 4, Tables I and II, with the same values.
[^344-18]: Type D. The quartz table is Table III of the *Annalen* paper of 1901, the value 53,4 standing at 800 degrees absolute in Thiesen's column. The recomputations are this book's.
[^344-19]: Type D. *Sitzungsberichte* 1900, pp. 939–940.
[^344-20]: Type D. *Sitzungsberichte* 1900, p. 940. The root mean squares and the percentages from the recomputed columns are this book's.
[^344-21]: Type D. *Annalen* (4) 4, Table III, p. 665, and p. 666: “zwischen 0° und 1000° geringe Abweichungen von der Planck'schen Formel, welche systematisch zu sein scheinen”.
[^344-22]: Type D. *Sitzungsberichte* 1900, p. 933, note 1. Equation (34.191) and the values are this book's.
[^344-23]: Type D. *Sitzungsberichte* 1900, pp. 934–935 for the corrections, p. 937 for body IV, p. 938 for the limit of error.
[^344-24]: Type D. *Sitzungsberichte* 1900, p. 941.
[^344-25]: Type R. M. Planck, “Zur Geschichte der Auffindung des physikalischen Wirkungsquantums”, *Die Naturwissenschaften* 31, 1943, read in the machine text of the reprint in *Vorträge, Reden, Erinnerungen*, Springer 2001. The passage is given in paraphrase. The comparisons with Table III are this book's.
[^344-26]: Type D. *Annalen* (4) 4, p. 666 and note 1; the receipt is printed there.
[^344-27]: Type R. Lord Rayleigh, [*Scientific Papers* 4](https://archive.org/details/scientificpapers04rayliala), 1903, No. 260, p. 485, in a footnote dated 1902.
[^344-28]: Type D. M. Planck, [*Verhandlungen der Deutschen Physikalischen Gesellschaft* 2](https://archive.org/details/verhandlungende01goog), 1900, p. 237, note 2: “Inzwischen haben die Herren H. Rubens und F. Kurlbaum (Sitzungsber. d. k. Akad. d. Wissensch. zu Berlin vom 25. October 1900, p. 929) für sehr lange Wellen eine directe Bestätigung gegeben.”
[^344-29]: Type D. *Sitzungsberichte* 1900, p. 939, on Figs. 2 and 3; *Annalen* (4) 4, p. 663, on Figs. 2 to 4.

[^345-1]: Type D. Minutes of the session of 14 December 1900, [*Verhandlungen der Deutschen Physikalischen Gesellschaft* 2](https://archive.org/details/verhandlungende01goog), 1900, No. 17, p. 235. The minutes do not print who was in the chair during Planck's talks, and they print no discussion after them.
[^345-2]: Type D. M. Planck, “Zur Theorie des Gesetzes der Energieverteilung im Normalspectrum”, presented in the session of 14 December 1900, same volume, pp. 237–245, p. 237 and footnote 2. The footnote cites H. Rubens and F. Kurlbaum, *Sitzungsberichte* of the Berlin Academy, 25 October 1900, p. 929.
[^345-3]: Type D. The same paper, p. 237.
[^345-4]: Type D. The same paper, p. 238, with footnote 1: L. Boltzmann, “namentlich” *Sitzungsberichte* of the Vienna Academy (II) 76, p. 373, 1877.
[^345-5]: Type D. The same paper, pp. 238–239.
[^345-6]: Type D. The same paper, p. 239.
[^345-7]: Type D. The same paper, p. 239. The print writes a raised point for the multiplication and a decimal comma.
[^345-8]: Type D. The same paper, p. 240 for both, the sentence on the quotient word for word. The source of the values of $h$ and $k$ is named on p. 242.
[^345-9]: Type D. The same paper, p. 240. The table is the print's.
[^345-10]: Type D. The same paper, p. 240, for both displays.
[^345-11]: Type D. L. Boltzmann, “Über die Beziehung zwischen dem zweiten Hauptsatze der mechanischen Wärmetheorie und der Wahrscheinlichkeitsrechnung, respective den Sätzen über das Wärmegleichgewicht”, [*Sitzungsberichte* of the Vienna Academy (II) 76](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_76_1877/395/), 1877, p. 391.
[^345-12]: Type D. Planck, the paper of 14 December, pp. 240–241; the quotation is on p. 241.
[^345-13]: Type D. The same paper, p. 241.
[^345-14]: Type D. The same paper, p. 242.
[^345-15]: Type D. The same paper, p. 242, ending on p. 243. In the display of $u_\nu$ on p. 242 both small exponents, of $\nu$ and of $c$, look like the figure 8 on the one scan read. The algebra, the relation on p. 241 and the paper of 1901 give 3. The image does not decide between a misprint and heavy ink.
[^345-16]: Type D. The same paper, p. 243.
[^345-17]: Type D. The same paper, p. 243, footnote 1, which cites W. Wien's Paris report, II, p. 38, 1900.
[^345-18]: Type R. G. Hettner, “Die Bedeutung von Rubens Arbeiten für die Plancksche Strahlungsformel”, [*Die Naturwissenschaften* 10](https://zenodo.org/records/2441107), 1922, pp. 1033–1038, p. 1036: “Es ist nicht zu verwundern, daß diese unerhört neuartige physikalische Theorie zunächst sehr geteilte Aufnahme fand, aber Rubens äußerte sich sogleich zustimmend.” Written 22 years after the event.

[^346-1]: Type D. M. Planck, “Ueber das Gesetz der Energieverteilung im Normalspectrum”, [*Annalen der Physik* (4) 4](https://archive.org/details/sim_annalen-der-physik_1901_4_3), 1901, pp. 553–563, in No. 3 of the volume; the date of receipt stands on p. 563.
[^346-2]: Type D. The same paper, p. 553.
[^346-3]: Type D. The same paper, p. 554.
[^346-4]: Type D. The same paper, pp. 554–555, with footnote 1 on p. 555, which names W. Wien, report to the Paris congress, 2, p. 40, 1900, and O. Lummer, the same collection, 2, p. 92, 1900.
[^346-5]: Type D. The same paper, p. 555.
[^346-6]: Type D. The same paper, p. 556, equation (3) and the sentence after it; the footnote there cites L. Boltzmann, *Sitzungsberichte* of the Vienna Academy (II) 76, p. 428, 1877.
[^346-7]: Type D. The same paper, pp. 556–557, equation (4) and the sentence that follows.
[^346-8]: Type D. The same paper, p. 557.
[^346-9]: Type D. The same paper, pp. 557–558. The footnote on p. 558 cites Joh. v. Kries, *Die Principien der Wahrscheinlichkeitsrechnung*, Freiburg 1886, p. 36.
[^346-10]: Type D. The same paper, p. 558, equations (5) and (6).
[^346-11]: Type D. The same paper, pp. 558–560, equation (7). The form of the law is cited from M. Thiesen, *Verhandlungen der Deutschen Physikalischen Gesellschaft* 2, p. 66, 1900, and its discovery from W. Wien, *Sitzungsberichte* of the Berlin Academy, 9 February 1893, p. 55.
[^346-12]: Type D. The same paper, pp. 560–561, equations (8)–(10). The relation for $\mathfrak K$ is cited from equation (34) of M. Planck, *Annalen der Physik* (4) 1, p. 99, 1900.
[^346-13]: Type D. The same paper, p. 561.
[^346-14]: Type D. The same paper, p. 561, equations (11)–(13).
[^346-15]: Type H. O. Darrigol, “The Historians' Disagreements over the Meaning of Planck's Quantum”, [preprint 150 of the Max Planck Institute for the History of Science](https://www.mpiwg-berlin.mpg.de/sites/default/files/Preprints/P150.pdf), 2000, pp. 6–8 and 19; the table is on p. 6. The works of Klein, Kuhn, Needell and Galison on this question, and Kangro's book of 1970 that Darrigol cites, were not opened for this book; the positions are given as Darrigol and Gearhart report them.
[^346-16]: Type H. C. A. Gearhart, [“Planck, the Quantum, and the Historians”](https://employees.csbsju.edu/cgearhart/Planck/PQH.pdf), *Physics in Perspective* 4, 2002, pp. 170–215, pp. 173 and 207.
[^346-17]: Type D. M. Planck, [*Vorlesungen über die Theorie der Wärmestrahlung*](https://archive.org/details/vorlesungenberd00plangoog), Leipzig 1906; the date of the preface is read in the machine text of the scan.
[^346-18]: Type D. The book, §§ 133–134, pp. 135–137, equations (201)–(203).
[^346-19]: Type D. The book, § 148, pp. 151–153. The words on the individual resonator, p. 152: “in welcher jedem individuellen Resonator eine bestimmte Energie zukommt”.
[^346-20]: Type D. The book, § 149, pp. 153–154.
[^346-21]: Type D. The book, § 150, pp. 154–156, equations (228) and the ellipse. The footnote on p. 155 cites L. Boltzmann, *Gastheorie* II, p. 62 and after, and J. W. Gibbs, *Elementary Principles in Statistical Mechanics*, 1902.

[^347-1]: Type D. F. Kurlbaum, “Ueber eine Methode zur Bestimmung der Strahlung in absolutem Maass und die Strahlung des schwarzen Körpers zwischen 0 und 100 Grad”, [*Annalen der Physik und Chemie* (3) 65](https://archive.org/details/sim_annalen-der-physik_1898_65_4), 1898, pp. 746–760, on p. 746; the date of receipt, 14 June 1898, is on p. 760.

[^347-2]: Type D. M. Planck, “Zur Theorie des Gesetzes der Energieverteilung im Normalspectrum”, [*Verhandlungen der Deutschen Physikalischen Gesellschaft* 2](https://archive.org/details/verhandlungende01goog), 1900, pp. 237–245: $h$ on p. 239, $k$ on p. 241, the sentence on the measurements with two footnotes on p. 242. The footnotes give Kurlbaum's p. 759 with 0,0731 watt per cm², and Lummer and Pringsheim, p. 176 of the same volume, with 2940 μ·degree.

[^347-3]: Type D. M. Planck, “Ueber das Gesetz der Energieverteilung im Normalspectrum”, [*Annalen der Physik* (4) 4](https://archive.org/details/sim_annalen-der-physik_1901_4_3), 1901, pp. 553–563, on p. 562; the date of receipt is on p. 563.

[^347-4]: Type D. Kurlbaum's paper, pp. 747–748 and 751.

[^347-5]: Type D. The same paper, pp. 748–750: the two halves of the procedure, the neglect of the change of $W_1$, equation (1), the premise on the proportional warming, the cosine law, the ratio $f:\pi r_1^2$, the area $F$ with its closed form, the expression for $r_1$, the error from taking the diaphragm as a point and equation (2).

[^347-6]: Type D. The same paper, pp. 750 and 754.

[^347-7]: Type D. The same paper, pp. 751–752.

[^347-8]: Type D. The same paper, table on p. 753. The column of emission is printed there as whole numbers under the head “g-Cal. / cm² sec 0,0”, that is as the digits after 0,0.

[^347-9]: Type D. The same paper, p. 754, with the two quotients 2960 and 2951 and the equation for $S_{100}-S_0$.

[^347-10]: Type D. The same paper, p. 754, under “Fehlerquellen” (sources of error).

[^347-11]: Type D. The same paper, p. 751: “dass dieser schwarze Körper dem idealen bis auf ungefähr 1 Proc. nahe kommt”.

[^347-12]: Type D. The same paper, p. 759.

[^347-13]: Type D. Planck in the *Verhandlungen*, p. 242, footnote 1, and in the *Annalen*, p. 562.

[^347-14]: Type D. O. Lummer and E. Pringsheim, [*Verhandlungen der Deutschen Physikalischen Gesellschaft* 1](https://archive.org/details/verhandlungende63unkngoog), 1899, pp. 215–235, table I on p. 218.

[^347-15]: Type D. The paper of Lummer and Pringsheim of note 14 for 2930; F. Paschen, [*Sitzungsberichte* of the Berlin Academy](https://archive.org/details/sitzungsberichte1899deutsch), 1899, pp. 405–420, on p. 419.

[^347-16]: Type D. O. Lummer and E. Pringsheim, [*Verhandlungen* 2](https://archive.org/details/verhandlungende01goog), 1900, pp. 163–180, on p. 176, read in the machine text of the scan.

[^347-17]: Type D. Planck in the *Annalen*, p. 562, with equation (14).

[^347-18]: Type D. The same paper, § 12, p. 563, with equations (15) and (16).

[^347-19]: Type D. F. Kurlbaum, “Über die Konstante des Stefan-Boltzmannschen Gesetzes”, [*Verhandlungen der Deutschen Physikalischen Gesellschaft* 14](https://archive.org/details/verhandlungen-der-deutschen-physikalischen-gesellschaft-vol-14), 1912, pp. 576–580, on p. 580; the date of receipt and pp. 576–579 read in the machine text of the scan.

[^347-20]: Type D. The same paper, pp. 754–755, under “Fehlerquellen” (sources of error). It says that the first two of these sources are discussed more fully in another place, which was not opened for this book.

[^348-1]: Type D. M. Planck, “Zur Theorie des Gesetzes der Energieverteilung im Normalspectrum”, [*Verhandlungen der Deutschen Physikalischen Gesellschaft* 2](https://archive.org/details/verhandlungende01goog), 1900, pp. 237–245, on p. 244.

[^348-2]: Type D. O. E. Meyer, [*The Kinetic Theory of Gases*](https://archive.org/details/kinetictheoryofg00meyeuoft), translated from the second revised edition by R. E. Baynes, London, 1899, § 121, p. 335.

[^348-3]: Type D. M. Planck, “Ueber die Elementarquanta der Materie und der Elektricität”, [*Annalen der Physik* (4) 4](https://archive.org/details/sim_annalen-der-physik_1901_4_3), 1901, pp. 564–566. The head says that it is from the *Verhandlungen* 2, p. 244, communicated by the author; the date of receipt is on p. 566.

[^348-4]: Type D. The talk of 14 December, p. 244; the same words in the *Annalen*, pp. 565–566.

[^348-5]: Type D. Planck, the *Annalen* print, p. 564, with footnotes to L. Boltzmann, *Sitzungsberichte* of the Vienna Academy (II) 76, 1877, pp. 373 and 428.

[^348-6]: Type D. Planck, the talk of 14 December, p. 244; the change from the mean kinetic energy to the temperature is written out in the *Annalen*, p. 564.

[^348-7]: Type D. Planck, the *Annalen* print, p. 565.

[^348-8]: Type D. The talk of 14 December, p. 244, and the *Annalen*, p. 565, where the display (34.425) and the two equations (34.426) stand, with $\log$ for $\ln$. The December print writes the subscript 0 on both numbers; the *Annalen* print omits it.

[^348-9]: Type D. The talk, p. 245, and the *Annalen*, p. 566.

[^348-10]: Type D. The talk, p. 245, and the *Annalen*, p. 566, word for word the same.

[^348-11]: Type D. Meyer, the English translation of note 2, § 120, p. 333.

[^348-12]: Type D. Meyer, the English translation of note 2, p. 335.

[^348-13]: Type H. H. Kangro (ed.), [*Planck's Original Papers in Quantum Physics*](https://informationphilosopher.com/solutions/scientists/planck/Planck_Kangro.pdf), London, 1972, note 45 on p. 59.

[^348-14]: Type D. P. Drude, “Zur Elektronentheorie der Metalle”, [*Annalen der Physik* (4) 1](https://archive.org/details/sim_annalen-der-physik_1900_1_3), 1900, pp. 577–578, equations (20) to (24).

[^348-15]: Type D. F. Richarz, [*Annalen der Physik und Chemie* (3) 52](https://archive.org/details/sim_annalen-der-physik_1894_52_6), 1894, p. 397. The table of values to which the page refers is on p. 395, not read for this book.

[^348-16]: Type D. J. J. Thomson, “On the Charge of Electricity carried by the Ions produced by Röntgen Rays”, [*Philosophical Magazine* (5) 46](https://archive.org/details/londonedinburgh5461898lon), 1898, pp. 528–545; the value for air and the table for hydrogen are on p. 543.

[^348-17]: Type R. M. Planck, “Die Entstehung und bisherige Entwicklung der Quantentheorie”, lecture of 2 June 1920, in [*Physikalische Rundblicke*](https://archive.org/details/bub_gb_NsnPAAAAMAAJ), Leipzig, 1922, pp. 155–156; the head of the lecture, on p. 148, names it as the Nobel lecture and gives the date. Written twenty years after the event.

[^348-18]: Type H. W. Höflechner (ed.), *Ludwig Boltzmann. Leben und Briefe*, Graz, 1994, Part II, No. 570, p. II 342, read on the page image of the [web edition](https://austria-forum.org/web-books/boltzmannludwig30de1994kfu/000750). The edition prints no text of the letter. It states that the letter can be inferred from Planck's words; the date and the title of the paper that it gives are the editor's inferences.

[^348-19]: Type D. Minutes of 3 May 1901, [*Verhandlungen der Deutschen Physikalischen Gesellschaft* 3](https://archive.org/details/verhandlungende02goog), 1901, p. 76.

[^348-20]: Type R. Planck, *Physikalische Rundblicke*, p. 156.
