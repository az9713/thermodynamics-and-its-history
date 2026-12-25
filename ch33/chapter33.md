## Chapter 33. Radiation and the second law

In 1897 Max Planck and Ludwig Boltzmann disagreed about the force of the second law. Boltzmann's theory of gases made it a statement of probability. Planck's textbook, finished in April of that year, left it to experience and allowed no exception (§31.8). Two months before the date of the book, on 4 February 1897, Planck had told the Berlin Academy of a process in which nothing is lost to friction and which still, in Planck's belief, runs only one way: “Einen lediglich aus conservativen Wirkungen bestehenden und dennoch einseitig verlaufenden Vorgang glaube ich erblicken zu müssen in den Wirkungen, welche ein ohne inneren Reibungs- oder Leitungswiderstand schwingender Resonator auf die ihn erregende Welle ausübt.” In this book's translation: “A process consisting solely of conservative actions and nevertheless running one-sidedly I believe I must see in the actions which a resonator, oscillating without any internal resistance of friction or of conduction, exerts on the wave that excites it.”[^330-1]

The process needs a place: a space closed by walls and filled with radiation. This place was already nearly forty years old in the theory of heat. In January 1860 Gustav Kirchhoff had written of a space enclosed by bodies of one temperature, through which no rays can pass. In it every pencil of rays is “seiner Qualität und Intensität nach gerade so beschaffen, als ob es von einem vollkommen schwarzen Körper derselben Temperatur herkäme”: in quality and intensity just as if it came from a perfectly black body of the same temperature.[^330-2] The material of the walls does not matter. Then the radiation must follow a law of its own, and the two laws of thermodynamics apply to it as they apply to steam.

> **Question.** How much of the radiation spectrum inside a closed cavity can we predict from the first two laws alone?

The chapter goes back to 1859 and follows the answer for forty years. The laws say that the radiation depends on frequency and temperature only. With the pressure that light exerts in Maxwell's theory, they say how the total energy grows with the temperature. With a mirror that moves slowly, they say how the whole spectrum at one temperature turns into the spectrum at another. Then they stop. One curve stays unknown, and each formula for it has needed something more: a picture of molecules, a set of measurements, or an entropy for a small vibrating body.

In the last sections Planck supplies such an entropy and in May 1899 calls it necessary. In March 1900 Planck writes that the increase of entropy alone does not fix it. By then, measurements in Charlottenburg show a drift: the constant of the distribution formula of 1896, taken from single wavelengths, grows as the waves grow longer. Measurements in Hannover, at lower temperatures, show no such trend.

### Starting quantities

Chapter 18 gives the second law and the entropy (18.544). Section 22.1 gives Maxwell's law of speeds (22.20). Chapter 31 gives the dispute on the second law between Boltzmann, Zermelo and Planck. From the theory of electricity the chapter takes Maxwell's equations and two results, and says where it uses them: radiation of energy $E$ in one direction carries the momentum $E/c$, and an oscillating dipole radiates.

A letter that a section uses in another sense is listed after the last section.

| Symbol | Quantity | Meaning or units |
|---|---|---|
| $T$ | Absolute temperature | The prints of 1884 have $t$; those of Wien and Planck have $\vartheta$. |
| $\nu$, $\lambda$ | Frequency; wavelength | $\nu\lambda=c$. In cycles per second; in cm or μ (1 μ = 10⁻⁴ cm). |
| $c$ | Speed of light | Planck uses $3\times10^{10}$ cm/s. |
| $E_\nu$, $A_\nu$ | Emissive power; absorbed fraction of a surface | Power per unit area, solid angle and frequency; a pure number. |
| $B_\nu(T)$ | Intensity of cavity radiation, both polarizations | As $E_\nu$. Planck's $\mathfrak K$ is one half of it. |
| $u_\nu$, $u_\lambda$, $u$ | Energy density per frequency; per wavelength; in all | $u=\int u_\nu\,d\nu$, also $\int u_\lambda\,d\lambda$; $u_\lambda=(c/\lambda^2)\,u_\nu$. |
| $p$, $V$ | Pressure of the radiation; volume | |
| $S$, $s$ | Entropy of the body named in the text; entropy density of radiation | In §§33.8 and 33.9, $S$ is the entropy of one resonator. |
| $\bar a$ | Constant of the fourth power, $u=\bar aT^4$ | The usual letter is $a$. The bar keeps it apart from Planck's $a$. |
| $g$, $\psi$ | The unknown functions of one variable | $u_\nu=\nu^3g(\nu/T)$, $u_\lambda=T^5\psi(\lambda T)$. In a quotation from Boltzmann or Wien $\psi$ is a density. |
| $A$ | Displacement constant, $\lambda_mT$ | μ·degree (absolute). The letter of Lummer and Pringsheim. No print read here calls it $b$. |
| $c_2$ | Constant of the exponent in Wien's distribution law | μ·degree or cm·degree (absolute). Wien and Lummer–Pringsheim print $c$; Paschen prints $c_2$. |
| $C$ | Constant factor of that law | |
| $v$, $L$, $\theta$ | Speed of the mirror; edge of the cavity; angle of a ray with the normal of the mirror | |
| $f(t)$, $\sigma$ | Dipole moment of a resonator; its logarithmic decrement | $\sigma$ is a small pure number, not the constant of emission. |
| $\varphi(t)$, $R$, $\tau$ | Function of the incoming spherical wave; radius of the sphere; $\tau=2R/c$ | These meanings are those of §33.7. The print of 1897 has a German capital T for $\tau$. |
| $U$ | Mean energy of one resonator | erg. In §§33.3 and 33.4, $U=uV$ is the energy of the whole cavity. |
| $a$, $b$ | Planck's two constants of 1899 | s·degree (absolute); erg·s. $a=c_2/c$. |
| $\Phi(U)$ | Positive function in the paper of March 1900 | The print has $f$. |

Four words need care. A **black body** absorbs all rays that fall on it. **Cavity radiation** is the radiation in a closed space of one temperature; a small hole in the wall sends it out. The **displacement law** joins the spectra of two temperatures. The **distribution law** gives the spectrum itself.

## 33.1 Heidelberg and Berlin, December 1859 to January 1860. A function that no wall can change

### Situation

<figure id="fig33-1" class="fig gallery">
<a href="img/kirchhoff-engraving-1888.jpg"><img src="img/kirchhoff-engraving-1888.jpg" alt="Gustav Kirchhoff. Engraving signed Kruell, printed in 1888 in Popular Science Monthly 33." width="1041" height="1500"></a>
<figcaption><strong>Fig. 33.1.</strong> Gustav Kirchhoff. Engraving signed Kruell, printed in 1888 in <em>Popular Science Monthly</em> 33. <a href="https://commons.wikimedia.org/wiki/File:PSM_V33_D010_Gustav_Robert_Kirchhoff.jpg">Wikimedia Commons</a></figcaption>
</figure>

On 15 December 1859 a communication of Gustav Kirchhoff, professor at Heidelberg, was presented to the Berlin Academy. Kirchhoff, born at Königsberg on 12 March 1824, was then 35 years old and had been professor at Heidelberg since 1854. From 1859 Kirchhoff and the chemist Bunsen studied the spectra of flames as a means of analyzing substances.[^331-1]

The communication of December followed one of October on the dark lines of the solar spectrum. It opens with that link: the earlier observations had seemed of interest “weil sie Schlüsse über die chemische Beschaffenheit der Sonnenatmosphäre ermöglichen” (“because they permit conclusions about the chemical constitution of the atmosphere of the sun”, this book's translation). From them Kirchhoff had passed “durch eine sehr einfache theoretische Betrachtung” (“by a very simple theoretical consideration”) to a general theorem. The example on the same page is the flame of a Bunsen lamp with sodium chloride or lithium chloride in it. Such a flame, the note says, gives a glowing body that emits light of a certain wavelength and no other, and absorbs light of that wavelength and no other.[^331-2]

For bodies that send out one kind of ray, a theorem of this form was older. Kirchhoff's longer paper, signed at Heidelberg in January 1860, begins by saying so. A body inside an enclosure at its own temperature keeps its temperature, so in a given time it absorbs as much radiation as it emits. “Schon vor langer Zeit hat man hieraus den Schluss gezogen, dass bei derselben Temperatur das Verhältniss zwischen dem Emissionsvermögen und dem Absorptionsvermögen für alle Körper das gleiche ist.” (“A long time ago the conclusion was already drawn from this that at the same temperature the ratio between the emissive power and the absorptive power is the same for all bodies.”) The paper adds the condition under which this had been concluded: that the bodies send out rays of one kind. Experiments, “namentlich von den Hrn. de la Provostaye und Desains” (“in particular by de la Provostaye and Desains”), had confirmed it in many cases for dark rays (this book's translations).[^331-3]

A hot body does not send out rays of one kind. It sends out a spectrum, and a body can absorb strongly at one wavelength and weakly at the next. The equality of the totals emitted and absorbed is one equation. It does not say that the equality holds wavelength by wavelength, because an excess at one wavelength can be paid for by a lack at another. The statement that Kirchhoff set out to prove closes that gap. In the italics of the print, shortened here: the ratio between emissive power and absorptive power, both taken for rays of one kind, “ist für alle Körper bei derselben Temperatur dasselbe” (“is the same for all bodies at the same temperature”, this book's translation).[^331-4]

The section asks on what the radiation in a closed vessel of one temperature depends. It states the result in modern form, gives the proof of December 1859 and the proof of January 1860 with the places where each is incomplete, and then gives a modern proof with its premises written out.

### Work

#### 1. The result, in the letters of this chapter

Take a space closed by walls that are all held at one absolute temperature $T$. Let $B_\nu(T)$ be the **intensity** of the radiation inside: the power that crosses a unit of area placed across a ray, for each unit of solid angle about the direction of the ray and each unit of frequency $\nu$, both polarizations together. Let $u_\nu$ be the energy of the radiation in a unit of volume for each unit of frequency. Take any surface that can be part of such a wall. Let $E_\nu$ be the **emissive power** of the surface in a given direction: the power that it emits of its own heat, for each unit of area as seen from that direction, of solid angle and of frequency. Let $A_\nu$ be the **absorbed fraction**: the part of a ray arriving along that direction, of frequency $\nu$, that the surface turns into heat, averaged over the two polarizations. The result of the section is

$$\frac{E_\nu}{A_\nu}=B_\nu(T),\qquad u_\nu=\frac{4\pi}{c}\,B_\nu .\tag{33.1}$$

Here $c$ is the speed of light. $E_\nu$ and $A_\nu$ depend on the material, the polish and the direction. Their quotient, where $A_\nu$ is not zero, depends on $\nu$ and $T$ and on nothing else. A **black body** is a surface with $A_\nu=1$ for every frequency and direction. For it (33.1) reads $E_\nu=B_\nu$: the radiation inside the closed space is the radiation of a black body of the same temperature. The premises are stated in subsection 4. The second equation of (33.1) uses one more fact that subsection 4 proves, that the intensity is the same in every direction.

#### 2. December 1859: two plates

The note of 15 December is read here in the reprint of 1898, which follows Kirchhoff's collected papers of 1882. The date of presentation comes from a footnote of the paper of 1860.[^331-5]

Its premises are two ideal objects. The one is a body that emits and absorbs rays of one wavelength $\Lambda$ and of no other. The other is a mirror that reflects every ray completely. “Giebt man dieses zu”, the note says (“If this is granted”), one can prove the theorem very easily from the general principles of the mechanical theory of heat.[^331-6]

Set up two parallel plates of unlimited size. The plate $C$ emits and absorbs the wavelength $\Lambda$ alone. The plate $c$ emits and absorbs every wavelength. Behind each plate, on the side turned away from the other, is a perfect mirror. The premise from the theory of heat is stated in one sentence: “Wenn in diesem Systeme die Gleichheit der Temperatur sich einmal hergestellt hat, so muss jeder der beiden Körper dieselbe Temperatur behalten, also durch Absorption so viel Wärme aufnehmen, als er durch Ausstrahlung verliert.” (“When equality of temperature has once been established in this system, each of the two bodies must keep this temperature, and so must take up by absorption as much heat as it loses by radiation”, this book's translation.)[^331-7]

Consider the rays that $c$ emits at a wavelength $\lambda$ other than $\Lambda$. The plate $C$ does not act on them. The mirror behind $C$ sends them back to $c$, which absorbs a part; the rest is sent back by the other mirror, returns to $c$, and so on until $c$ has taken all of it back. So these wavelengths cancel in the account of $c$, one by one. The whole balance of $c$ is therefore a balance at the single wavelength $\Lambda$. This is the step that the totals could not give: the special plate $C$ picks out one wavelength, and the mirrors return the rest.

Let $e$ be the amount that $c$ emits at $\Lambda$ and $a$ the fraction that $c$ absorbs there; let $E$ and $A$ be the same two quantities for $C$. Follow the amount $E$ from $C$. The plate $c$ absorbs $aE$ and returns $(1-a)E$. Of that, $C$ absorbs $A(1-a)E$ and returns $(1-A)(1-a)E$. Each round trip multiplies the amount by the same factor,

$$k=(1-A)(1-a).\tag{33.2}$$

So $c$ takes up $aE(1+k+k^2+\cdots)=aE/(1-k)$. The same count for its own emission $e$, which first meets $C$, gives $a(1-A)e/(1-k)$. The balance of $c$ is

$$e=\frac{aE}{1-k}+\frac{a\,(1-A)\,e}{1-k}.\tag{33.3}$$

Multiply by $1-k$ and collect the terms in $e$. The coefficient is

$$
\begin{aligned}
1-k-a(1-A)&=1-(1-A)\big[(1-a)+a\big]\\
&=A.
\end{aligned}
$$

So $eA=aE$, that is,

$$\frac{e}{a}=\frac{E}{A}.\tag{33.4}$$

Replace the plate $c$ by a plate of another material at the same temperature. The right side of (33.4) has not changed, so the left side has the same value for the new plate. The wavelength $\Lambda$ and the temperature were arbitrary. The common value is “eine Function der Wellenlänge und der Temperatur” (“a function of the wavelength and of the temperature”).[^331-8]

The series converges when $k<1$, which holds when at least one of $a$ and $A$ is not zero, and (33.4) needs $a>0$ and $A>0$. Beyond that, three things are taken for granted. First, a body with a single wavelength of emission and absorption is assumed for each $\Lambda$; the note says that it seems harmless to imagine one.[^331-6] Second, the count uses one value of $a$ and one of $A$, although the plates send and receive rays in all directions. The note defines the emission as what a plate sends out toward one side, all directions together, and does not treat the change of the absorbed fraction of a real surface with the angle. Third, polarization does not appear in the proof.

#### 3. January 1860: two openings and a thin plate

<figure id="fig33-2" class="fig gallery">
<a href="img/pogg-1860-p276-openings.jpg"><img src="img/pogg-1860-p276-openings.jpg" alt="Page 276 of the Annalen, 1860: Kirchhoff states the law and begins with two screens and their openings." width="883" height="1500"></a>
<figcaption><strong>Fig. 33.2.</strong> Page 276 of the <em>Annalen</em>, 1860: Kirchhoff states the law and begins with two screens and their openings. <a href="https://archive.org/details/sim_annalen-der-physik_1860_109_2/page/n83">Internet Archive</a></figcaption>
</figure>

<figure id="fig33-3" class="fig gallery">
<a href="img/pogg-1860-taf3-kirchhoff-figures.jpg"><img src="img/pogg-1860-taf3-kirchhoff-figures.jpg" alt="Plate III of volume 109, Figs. 1 to 4: Kirchhoff’s screens with openings and the body C. Joined from the two halves of a folded plate; figures of other papers are erased." width="870" height="1360"></a>
<figcaption><strong>Fig. 33.3.</strong> Plate III of volume 109, Figs. 1 to 4: Kirchhoff’s screens with openings and the body C. Joined from the two halves of a folded plate; figures of other papers are erased. <a href="https://archive.org/details/sim_annalen-der-physik_1860_109_4/page/n129">Internet Archive</a></figcaption>
</figure>

The longer paper removes the first of these assumptions, the body of one wavelength. It begins with a definition. The proof, it says, rests on the assumption that bodies are conceivable “welche bei unendlich kleiner Dicke alle Strahlen, die auf sie fallen, vollkommen absorbiren” (“which at an infinitely small thickness completely absorb all rays that fall on them”), and it names them: “Ich will solche Körper vollkommen schwarze, oder kürzer schwarze, nennen.” (“I will call such bodies perfectly black, or more briefly black.”)[^331-9]

**The geometry.** Before a body $C$ stand two screens with two small openings, 1 and 2, whose sizes are very small against their distance. Rays of $C$ that pass both openings form one narrow pencil. Kirchhoff takes the part of this pencil with wavelengths between $\lambda$ and $\lambda+d\lambda$, splits it into two parts polarized at right angles, and calls the intensity of one part $E\,d\lambda$. $E$ is the emissive power. $A$ is the fraction that $C$ absorbs from a pencil sent the opposite way, through 2 and then 1, with the same wavelength and polarization. So Kirchhoff's $E$ and $A$ belong to one pencil, one polarization and one wavelength. For a black body $E$ is written $e$.[^331-10]

**Step 1: black bodies, all wavelengths together.** Let $C$ be black, and let the space around it be closed by a black screen and black side walls at one temperature, inside a perfectly reflecting shell. Close opening 2 first with a black surface. The body keeps its temperature, so what it emits equals what reaches it. Then take the black surface away and put in its place a concave mirror whose center of curvature is at opening 1. The mirror sends back to $C$ the pencil that $C$ sends through the two openings. The temperature stays as before. Let $W$ be the total that $C$ emits, $G$ what reaches it from the rest of the enclosure, $f$ what the black surface at 2 sends to it, and $e_C$ what it sends through both openings, all four over all wavelengths. The two balances are $W=G+f$ and $W=G+e_C$. Subtract:

$$e_C=f.\tag{33.5}$$

The black body $C$, of whatever shape and substance, sends through the two openings what a black surface of the same temperature at opening 2 would send back the other way. The premise that does the work is that the temperature stays unchanged in both arrangements. The paper does not name the second law at this place. A footnote says that the bending of the rays at the edges of the opening is neglected, which is justified when the openings are large against the wavelength.[^331-11]

**Step 2: black bodies, one wavelength.** Equation (33.5) is again an equation between totals. To split it, Kirchhoff puts a small thin plate $P$ between the openings, one that shows the colors of thin films and neither emits nor absorbs. It stands at the polarizing angle, so that it reflects one of the two polarizations. It reflects a fraction $r$ of the pencil, and $r$ depends on the wavelength. A third opening is made where the plate throws the image of opening 2. It is closed once by a black surface and once by a concave mirror. In the second case, rays of $C$ reach the mirror by one reflection at the plate and come back to $C$ by another, so the fraction $r^2$ of $e$ returns. In both cases the other contributions, $Q$ from the black surface and $R$ through the plate from the walls, do not depend on what $C$ is made of. The balance is $\int_0^\infty e\,r^2\,d\lambda+R=Q$. Write the same balance for a second black body of the same temperature, with emission $e'$, and subtract:

$$\int_0^\infty (e-e')\,r^2\,d\lambda=0.\tag{33.6}$$

The optics of thin films gives, for a plate whose index of refraction differs infinitely little from one,

$$r=\rho\,\sin^2\frac{p}{\lambda},\tag{33.7}$$

where $p$ is proportional to the thickness of the plate and does not depend on $\lambda$, and $\rho$ does not depend on the thickness.[^331-12]

**Step 3: every thickness at once.** Put (33.7) into (33.6):

$$\int_0^\infty (e-e')\,\rho^2\sin^4\frac{p}{\lambda}\,d\lambda=0\qquad\text{for every }p.\tag{33.8}$$

One equation with a free parameter now holds in place of one equation. Kirchhoff writes $\sin^4x=\tfrac18(\cos4x-4\cos2x+3)$, differentiates (33.8) twice with respect to $p$, and obtains

$$\int_0^\infty \frac{(e-e')\,\rho^2}{\lambda^2}\left(\cos\frac{4p}{\lambda}-\cos\frac{2p}{\lambda}\right)d\lambda=0 .$$

Then put $\alpha=2/\lambda$ and $h(\alpha)=(e-e')\rho^2$ at the wavelength $2/\alpha$ (the print writes $f(\alpha)$). Since $d\lambda/\lambda^2=-d\alpha/2$ and the limits are exchanged,

$$\int_0^\infty h(\alpha)\,\big(\cos 2p\alpha-\cos p\alpha\big)\,d\alpha=0 .\tag{33.9}$$

In the integral with $\cos2p\alpha$ replace $\alpha$ by $\alpha/2$. It becomes $\tfrac12\int_0^\infty h(\alpha/2)\cos p\alpha\,d\alpha$. So $\int_0^\infty\big[h(\alpha/2)-2h(\alpha)\big]\cos p\alpha\,d\alpha=0$ for every $p$. Fourier's theorem says that a function is fixed by its cosine integrals, so the bracket vanishes:

$$h(\alpha/2)=2\,h(\alpha).\tag{33.10}$$

Apply (33.10) $n$ times: $h(\alpha/2^n)=2^n h(\alpha)$. If $h$ differed from zero at one $\alpha$, it would grow without bound as $\alpha$ goes to zero, that is, at long wavelengths. But $\rho$ is a proper fraction, and, says the paper, neither $e$ nor $e'$ can become infinite when $\lambda$ grows without end. So $h=0$ and $e=e'$ at every wavelength.[^331-13]

The algebra is right. The analysis needs premises that the print does not state. Differentiating under the integral sign twice is allowed, for instance, when $\int_0^\infty|h(\alpha)|(1+\alpha^2)\,d\alpha$ is finite. The uniqueness of the cosine integral needs $h$ integrable, and it gives $h=0$ at every point only for a continuous $h$. The last step needs $h$ bounded near $\alpha=0$. That condition cannot be dropped: $h(\alpha)=1/\alpha$ satisfies (33.10) and is not zero. It also needs $\rho\neq0$. The paper states that $p$ does not depend on the wavelength, which for a real plate means an index of refraction without dispersion. The conditions on $h$ are sufficient ones, stated by this book; of them the print states the finiteness of $e$ and $e'$ at long waves.

**Step 4: polarization.** If the pencil of a black body were in part linearly polarized, turning $C$ about the axis of the pencil would turn the plane of polarization and change $e$. It cannot change, so no part is linearly polarized. The absence of circular polarization is another matter: “Der Beweis dafür soll aber hier nicht geführt werden” (“But the proof of this is not to be given here”). The paper assumes instead that the black bodies it uses send out no excess of either kind.[^331-14]

**Step 5: the black pencil.** The value of $e$ can depend only on the geometry of the openings, the wavelength and the temperature. With $w_1$ and $w_2$ the areas of the openings as seen along the pencil, and $s$ their distance, the paper writes

$$e=J\,\frac{w_1w_2}{s^2},\tag{33.11}$$

“wo $J$ nur eine Function der Wellenlänge und der Temperatur bedeutet” (“where $J$ means a function of the wavelength and the temperature alone”).[^331-15] The factor $w_1\cdot w_2/s^2$ is an area times a solid angle. So $J$ is the intensity of one polarization for each unit of wavelength. In the letters of this chapter $B_\nu$ counts both polarizations and is taken per unit of frequency, so $J=\tfrac12 B_\lambda=\tfrac12\,(c/\lambda^2)\,B_\nu$.

**Step 6: a body that is not black.** Now let $C$ be any body. The same arrangement with the plate, after a further theorem on rays that are reflected and refracted on their way (it rests on the reversibility of ray paths), gives in place of (33.6)

$$\int_0^\infty (E-Ae)\,A\,r^2\,d\lambda=0,\tag{33.12}$$

and, “Durch dieselben Betrachtungen” (by the same considerations) as in step 3, $E/A=e$ at every wavelength.[^331-16] This is the theorem. One point of this book: (33.12) gives $(E-Ae)A=0$. Where $A=0$ this says nothing about $E$. Subsection 4 gives $E=0$ there.

The excluded cases are stated at the start of the paper: bodies that are electrified, that phosphoresce or that fluoresce, and bodies in which absorbed rays do something other than warm them.[^331-17] The note of 1859 needed a body of one wavelength; the paper of 1860 needs a black body, a perfect mirror and a thin plate that absorbs nothing. A footnote of 1860 says that the second communication of 1859 had proved the theorem “auf einem andern Wege, aber in geringerer Allgemeinheit” (“by another way, but in less generality”).[^331-5]

#### 4. A modern proof

<figure id="fig33-4" class="fig drawn">
<a href="fig/two-cavities.svg"><img src="fig/two-cavities.svg" alt="Two closed cavities of different walls and shapes at one temperature, joined by a small window with a filter. An arrow for the intensity of each runs into the window." width="600" height="487"></a>
<figcaption><strong>Fig. 33.4.</strong> Modern reconstruction, a schematic of (33.13). The filter passes one frequency, one cone of directions and one polarization, and reflects the rest. </figcaption>
</figure>

Kirchhoff's plate is a device that separates wavelengths, and the Fourier step undoes the fact that it separates them badly. A proof of today assumes a device that separates them sharply. Then the second law does the rest in a few lines. The price is that the ideal device is a premise.

**Premises.**

- (i) Each cavity is closed, and at each temperature of its walls the radiation in it has a steady state.
- (ii) The second law in the form of Clausius: no process has as its sole result the passage of heat from a colder body to a hotter one (§18.10 has the entropy that Clausius built on it).
- (iii) There are ideal lossless devices: a filter that passes a narrow band of frequency, a narrow cone of directions and one polarization, and reflects everything else; a retarding plate that changes one polarization into another without loss, and plane mirrors that reflect everything.
- (iv) At each frequency the walls absorb in such a way that the temperature of the walls fixes the steady state, and the intensity depends continuously on that temperature.
- (v) A window in the wall of a cavity is small, so that opening it does not disturb the radiation inside.
- (vi) For the last step: the surface is opaque, it gives back no radiation at another frequency than it received, the absorbed energy becomes heat, and ray paths can be run backwards (no magnetic rotation of the plane of polarization).
- (vii) A cavity is empty, with index of refraction one, and so is a channel that leads from one cavity to another. Radiation travels in them along rays, and the intensity does not change along a ray, also when a plane mirror of (iii) turns the ray. This description is good when the cavities, their windows and their parts are large against the wavelength.

Premise (iv) cannot be dropped. Take an empty box of perfect mirrors. Whatever radiation is put into it stays, at any temperature of the mirrors. Each such state is steady, as (i) asks, but the temperature fixes nothing, and no statement like (33.1) holds for it.

**The radiation is universal.** Let $I_1(\nu,\Omega,\varepsilon)$ be the intensity in cavity 1 at the window, for the frequency $\nu$, the direction $\Omega$ and the polarization $\varepsilon$, and $I_2$ the same for cavity 2. The two cavities have walls of any materials and any shapes, at the same temperature $T$, and are otherwise thermally isolated. Join them by the window, of area $\delta A$, closed by the filter. A ray that passes from 1 into 2 along $\Omega$ and a ray that passes from 2 into 1 along $-\Omega$ use the same channel. The net power from cavity 1 to cavity 2 is

$$\Delta=\big[I_1(\nu,\Omega,\varepsilon)-I_2(\nu,-\Omega,\varepsilon)\big]\cos\theta\,\delta A\,d\Omega\,d\nu ,\tag{33.13}$$

where $\theta$ is the angle between $\Omega$ and the normal of the window. All other rays are returned by the filter to the cavity they came from.

Suppose that $\Delta>0$ at the common temperature $T$. By premise (iv) the bracket is continuous in the two temperatures, so it stays positive when cavity 1 is a little colder, at $T-\eta$, and cavity 2 a little hotter, at $T+\eta$. Then energy passes from the colder walls through the radiation to the hotter walls, and nothing else changes. That contradicts premise (ii). The case $\Delta<0$ is the same with the two cavities exchanged. Hence $\Delta=0$:

$$I_1(\nu,\Omega,\varepsilon)=I_2(\nu,-\Omega,\varepsilon).\tag{33.14}$$

The two windows need not face each other directly. Let plane mirrors make a channel from a window of area $\delta A_1$, at any place in the wall of cavity 1, to a window of area $\delta A_2$, at any place in the wall of cavity 2, each window closed by a filter. Let $\theta_1$ and $\theta_2$ be the angles of the channel with the two wall normals. The mirrors can be set so that these angles have any values. Choose the shapes and areas of the windows so that both have the same cross-section across the channel; the areas then satisfy $\delta A_1\cos\theta_1=\delta A_2\cos\theta_2$. A plane mirror changes neither the cross-section of a pencil nor its solid angle. Take the solid angle $d\Omega$ so small that the pencil does not widen noticeably on its way, so that all of it but a negligible part passes through both windows. Let $\Omega_1$ be the direction in which this pencil leaves cavity 1, and $\Omega_2$ the direction in which the pencil of the opposite sense leaves cavity 2; for a single window shared by the two cavities, $\Omega_1=\Omega$ and $\Omega_2=-\Omega$. Let $\varepsilon_1$ and $\varepsilon_2$ be the polarizations that the two filters pass. Retarding plates in the channel turn the one into the other, and they can be chosen so that $\varepsilon_2$ is any polarization, linear or circular, for a given $\varepsilon_1$. So (33.13) holds with $\delta A_1\cos\theta_1$ in place of $\delta A\cos\theta$, and the second law gives $I_1(\nu,\Omega_1,\varepsilon_1)=I_2(\nu,\Omega_2,\varepsilon_2)$.

Now take as cavity 2 a fixed reference cavity with one window, one direction and one polarization. The right side is then one number for each $\nu$ and $T$, while cavity 1, the place of its window, the direction and the polarization are free. Cavity 1 may also be a copy of the reference cavity. Therefore

$$I_1(\nu,\Omega,\varepsilon)=K_\nu(T),\qquad B_\nu(T)=2K_\nu(T),\tag{33.15}$$

one function for all cavities, all directions and both polarizations. This is the content of Kirchhoff's cavity statement, and it includes the circular case that the print left out. The letter $K_\nu$ is the intensity of one polarization; it is Kirchhoff's $J$, taken per unit of frequency.

**Emission and absorption.** Take an element of an opaque wall. The radiation that leaves it toward the direction $\Omega$ has the intensity $B_\nu$, by (33.15) and premise (vii). It is made of two parts: what the element emits of its own heat, $E_\nu(\Omega)$, and what it reflects, from all directions, into $\Omega$. The incoming radiation also has the intensity $B_\nu$. Let $\beta(\Omega'\to\Omega)$ be the reflected intensity in direction $\Omega$ for each unit of power that falls on a unit of area from the direction of travel $\Omega'$. Then

$$B_\nu=E_\nu(\Omega)+B_\nu\int\beta(\Omega'\to\Omega)\,\cos\theta'\,d\Omega' .$$

The reversibility of ray paths, premise (vi), says that $\beta(\Omega'\to\Omega)=\beta(-\Omega\to-\Omega')$. With that exchange, the integral becomes the total fraction that the element reflects from a ray arriving along $-\Omega$, summed over all directions of departure. That fraction is $1-A_\nu(\Omega)$, because the element is opaque. So $B_\nu=E_\nu+(1-A_\nu)B_\nu$, and

$$E_\nu(\Omega)=A_\nu(\Omega)\,B_\nu(T).\tag{33.16}$$

This is the first equation of (33.1). It holds direction by direction, also where $A_\nu=0$, and there it gives $E_\nu=0$. When reflection changes the polarization, the same steps run with the polarization written next to each direction, and the mean over the two gives (33.16) with $A_\nu$ as defined in subsection 1.

Two consequences can be read off. A surface that absorbs strongly at a frequency emits strongly there. And among surfaces that satisfy premise (vi), none emits more of its own heat at any frequency than a black one of the same temperature, since $A_\nu\le1$.

**Density and emission.** A pencil of intensity $B_\nu$ in the solid angle $d\Omega$ carries through a unit of area across it, in the time $dt$, the energy $B_\nu\,d\Omega\,dt$ for each unit of frequency. That energy fills a length $c\,dt$ behind the area. So the pencil holds the energy $B_\nu\,d\Omega/c$ in a unit of volume. Since $B_\nu$ is the same in every direction,

$$u_\nu=\oint\frac{B_\nu}{c}\,d\Omega=\frac{4\pi}{c}\,B_\nu ,\tag{33.17}$$

which is the second equation of (33.1). Now cut a small hole in the wall. It lets out, for each unit of its area, the pencils of one half of all directions, each weighted by $\cos\theta$:

$$\int_{\theta<\pi/2}B_\nu\cos\theta\,d\Omega=2\pi B_\nu\int_0^{\pi/2}\cos\theta\sin\theta\,d\theta=\pi B_\nu=\frac{c\,u_\nu}{4}.\tag{33.18}$$

So the power leaving a black surface, or a small hole, is a quarter of $c$ times the energy density, frequency by frequency.

#### 5. How black is a hole?

A later use of (33.1) is to take a small hole in a heated vessel in place of a black surface (§33.3 and §33.6). The following count is this book's step and belongs to the modern treatment. It shows how a wall that is far from black gives a hole that is nearly black.

Take a hollow sphere of radius $R$. Let its inner wall reflect diffusely, that is, with a reflected intensity that is the same in all directions, and let the wall absorb the fraction $A_w>0$ of what strikes it. Let a hole, a small cap of the sphere, take up the fraction $\sigma_h$ of the whole surface. A sphere has a property that makes the count exact. A chord of length $d$ between two points of it makes the same angle $\theta$ with the two normals, with $\cos\theta=d/2R$. The share of the diffuse light from one point that falls on an element of area $dF$ at the other is $\cos^2\theta\,dF/(\pi d^2)=dF/(4\pi R^2)$. It does not depend on where the two points are. So after each reflection the light falls evenly over the sphere, and the fraction $\sigma_h$ of it goes out through the hole.

A ray that enters through the hole strikes the wall. There it is absorbed with probability $A_w$. With probability $1-A_w$ it is reflected, and then with probability $1-\sigma_h$ it strikes the wall again, where the same choice follows. The probability $P$ of absorption satisfies $P=A_w+(1-A_w)(1-\sigma_h)P$, so

$$P=\frac{A_w}{A_w+\sigma_h\,(1-A_w)}.\tag{33.19}$$

With a hole of one hundredth of the surface, $\sigma_h=0.01$, a wall with $A_w=0.5$ gives $P=0.990$, and a wall with $A_w=0.1$ gives $P=0.917$. With this hole, a wall that absorbs a tenth of what strikes it gives a hole that absorbs more than nine tenths. As $\sigma_h$ goes to zero at fixed $A_w>0$, $P$ goes to 1. At $A_w=0$, $P=0$ for every hole, however small: this is the box of mirrors again. The hole is nearly black when $\sigma_h$ is small against $A_w$, not when it is small alone.

The same balance is at work in Kirchhoff's §16. The paper states the cavity theorem and gives its reason in one sentence: a pencil of the same shape and of the opposite direction, followed through the infinitely many reflections that it suffers one after another at the bodies, “vollständig absorbirt wird” (“is completely absorbed”).[^331-18] Equation (33.19) shows what the sentence needs: the walls must absorb. With walls that reflect perfectly at some wavelength, the pencil is not absorbed at all, however many reflections it suffers. Kirchhoff's condition is that no rays pass through the bodies; the condition that they absorb is not stated there.


<figure id="fig33-5" class="fig gallery">
<a href="img/pogg-1860-p300-cavity.jpg"><img src="img/pogg-1860-p300-cavity.jpg" alt="Page 300, section 16: the statement on the closed cavity." width="872" height="1500"></a>
<figcaption><strong>Fig. 33.5.</strong> Page 300, section 16: the statement on the closed cavity. <a href="https://archive.org/details/sim_annalen-der-physik_1860_109_2/page/n107">Internet Archive</a></figcaption>
</figure>
### Consequence

<figure id="fig33-6" class="fig gallery">
<a href="img/pogg-1860-p292-the-task.jpg"><img src="img/pogg-1860-p292-the-task.jpg" alt="Page 292: to find the function of wavelength and temperature is “eine Aufgabe von hoher Wichtigkeit”, a task of great importance." width="886" height="1500"></a>
<figcaption><strong>Fig. 33.6.</strong> Page 292: to find the function of wavelength and temperature is “eine Aufgabe von hoher Wichtigkeit”, a task of great importance. <a href="https://archive.org/details/sim_annalen-der-physik_1860_109_2/page/n99">Internet Archive</a></figcaption>
</figure>

The emissive power of a platinum wire or a sheet of glass depends on the substance. The quotient of emission by absorption does not. In the cavity statement the paper puts it so: in a space closed by bodies of one temperature, through which no rays can pass, each pencil of rays is in quality and intensity “gerade so beschaffen, als ob es von einem vollkommen schwarzen Körper derselben Temperatur herkäme”, and is thus “unabhängig von der Beschaffenheit und Gestalt der Körper und nur durch die Temperatur bedingt” (“just as if it came from a perfectly black body of the same temperature”; “independent of the nature and shape of the bodies and fixed by the temperature alone”, this book's translations).[^331-19]

Kirchhoff drew consequences from it in the same paper. As a platinum wire is heated, rays of shorter and shorter wavelength appear, while the intensity of the longer ones grows; and it follows, the paper says, that all bodies begin to glow red at the same temperature. A footnote at this place cites Draper, who had written on the glow of heated bodies in 1847. How brightly they glow is another matter, since the intensity is proportional to the absorbed fraction. So metal glows more strongly than glass at one temperature, and glass more than a gas. Kirchhoff melted some sodium phosphate in a small ring of platinum wire in the flame of a Bunsen burner. The salt formed a clear liquid lens and did not shine at all, while the ring that touched it gave out the brightest light.[^331-20] A flame with sodium in it, placed before a hotter source, leaves dark lines where by itself it would shine, and so the dark lines of the solar spectrum can be read as a chemical analysis of the atmosphere of the sun.[^331-21]

The paper also ventures a property of the unknown function. With the highest degree of probability, it says, the function shows, at a constant temperature, no strongly marked maxima or minima as the wavelength changes.[^331-22] This too is an expectation and not a theorem.

What the theorem does not give is the function. Kirchhoff says so: “Es ist eine Aufgabe von hoher Wichtigkeit, diese Function zu finden.” (“It is a task of great importance to find this function.”) The paper expects large difficulties for the experiment, and yet holds that there is hope of finding the function by experiment, “da sie unzweifelhaft von einfacher Form ist, wie alle Functionen es sind, die nicht von den Eigenschaften einzelner Körper abhängen, und die man bisher kennen gelernt hat” (“since it is without doubt of simple form, like all functions that do not depend on the properties of particular bodies and that have become known so far”, this book's translations).[^331-23] The remark about simple form is an expectation drawn from earlier cases. It is not part of the proof.


<figure id="fig33-7" class="fig gallery">
<a href="img/stewart-engraving-1877.jpg"><img src="img/stewart-engraving-1877.jpg" alt="Balfour Stewart. Engraving of 1877, Popular Science Monthly 11; the engraver is not identified, and the monogram on the plate was not read." width="1300" height="1500"></a>
<figcaption><strong>Fig. 33.7.</strong> Balfour Stewart. Engraving of 1877, <em>Popular Science Monthly</em> 11; the engraver is not identified, and the monogram on the plate was not read. <a href="https://commons.wikimedia.org/wiki/File:PSM_V11_D270_Balfour_Stewart.jpg">Wikimedia Commons</a></figcaption>
</figure>
A paper by Balfour Stewart, read to the Royal Society of Edinburgh on 15 March 1858, reaches a statement about each kind of ray by another road. It compares, with a thermopile, the heat from polished plates of various substances and thicknesses with the heat from lamp-black at the same temperature, and states the law so: “The absorption of a plate equals its radiation, and that for every description of heat.” The argument offered as more rigorous places two equal plates inside a body at one uniform temperature and follows a ray through them. It assumes “an equal and independent radiation of each particle”, and up to that point the paper takes no account of reflection at the surfaces of the plates.[^331-24]

The paper then turns to reflection, at the surface of a body so thick that all the heat which enters is absorbed. For one case it shows that the heat radiated and reflected together equals the heat that a surface of lamp-black would radiate. It extends this to an enclosure, as a general principle drawn from that case; of its argument for one chosen form of enclosure the paper says that it makes the general case “highly probable (if not rigidly demonstrating)”. With walls “of any shape, or any variety of substances (all at a uniform temperature)”, the heat that leaves any part of the surface, radiated and reflected together, is what lamp-black would radiate from that part.[^331-24] The premises of the two proofs differ. Stewart works with particles that radiate equally and independently, with reflection and refraction at a surface, and with lamp-black as the standard of comparison. Kirchhoff works with black bodies defined as such, perfect mirrors and a thin plate that sorts wavelengths.

In 1898 Max Planck edited Kirchhoff's three papers on emission and absorption for Ostwald's series of classics. One of the editor's notes points to an assumption about the surfaces of the bodies that Kirchhoff's text makes without stating it. (The paper of 1860 does say, in a footnote, that it neglects the bending of rays at the openings.) An exact definition of a perfectly black body that can be applied to waves of any length has not yet been found, the note says, because the waves that fall on a body are in general not independent of the body itself; to assume that they are is right only when the wavelengths are vanishingly small against the radii of curvature of all surfaces. The remark is made on the longer version of the paper that Kirchhoff published in 1862.[^331-25] The modern proof above avoids the difficulty in one way: it speaks of intensities inside a cavity and of ideal filters, and it assumes the description by rays, premise (vii).

Ludwig Boltzmann, who was to use the theorem at Graz in 1884 (§33.3), spoke there on Kirchhoff in November 1887. In the preface to the printed speech Boltzmann writes of having had dealings with Kirchhoff “nur einmal vor etwa 17 Jahren ganz flüchtig und vorübergehend” (“only once, about 17 years ago, quite fleetingly and in passing”, this book's translation).[^331-26]

So in January 1860 the radiation in a closed space of one temperature is known to depend on two things, the wavelength and the temperature, and the dependence on them is not known. What does the function do when the temperature rises?

## 33.2 Vienna, 20 March 1879. A fourth power in other people's numbers

### Situation

Kirchhoff had left a function of the wavelength and the temperature that the theorem did not give (§33.1). A plainer question stood beside it, one that needs no spectrum: how much heat in all does a hot surface radiate, and how does the amount grow with the temperature?

On 20 March 1879 the Academy of Sciences at Vienna recorded that its secretary, Josef Stefan, presented a paper: “Der Secretär Herr Hofrath J. Stefan überreicht eine Abhandlung: ‚Über die Beziehung zwischen der Wärmestrahlung und der Temperatur‘.” Stefan, born near Klagenfurt on 24 March 1835, was four days short of 44 and since 1866 had directed the Physical Institute of the university in Vienna.[^332-1]

The paper begins with the law that it means to replace. Dulong and Petit had watched a large mercury thermometer cool, its bulb bare in some runs and silvered in others, and had concluded that the heat radiated by a body grows in a geometric progression when its temperature rises uniformly. As Stefan states it, the heat radiated in unit time by a body at the temperature $u$ is given by $m\,a^u$, where $m$ depends on the size and the nature of the surface and $a$ is, for all bodies, the number 1·0077.[^332-2] The law had been found to agree with their observations between 0° and 280°. It had then been taken as valid far beyond, and Pouillet had used it for the temperature of the sun. The “auffallend kleine Zahl” (“strikingly small number”) that Pouillet obtained had led others to dispute the law at high temperatures, and Ericsson and Soret, Stefan writes, had shown by several experiments that it cannot be used there.[^332-2]

The question of the section is which law of the temperature the measured rates of cooling follow. The answer of 1879 is a power: the fourth power of the absolute temperature. No derivation of it was found in the paper as read for this book. The paper reads old cooling data, and the whole weight of the statement rests on how well the numbers fit.

### Work

#### 1. What a cooling thermometer measures

A thermometer hung inside a vessel cools for three reasons. It radiates to the walls more than they radiate to it. The gas left in the vessel carries heat away. And the glass stem conducts heat. Let $\mathcal C$ be the heat capacity of the bulb, $F$ its surface, $T_1$ its absolute temperature and $T_2$ that of the vessel, and let $H(T)$ be the heat that one unit of area of the surface emits in unit time. If the bulb has one temperature throughout, and if the exchange by radiation between bulb and vessel is the difference of the two emissions, then

$$-\,\mathcal C\,\frac{dT_1}{dt}=F\big[H(T_1)-H(T_2)\big]+Q_{\text{gas}}+Q_{\text{stem}} .\tag{33.61}$$

The left side is read from the thermometer and the clock. The premise about radiation is sufficient when the vessel is black, or when its surface is very large against that of the bulb; it is this book's statement in modern form. A second premise is needed for the difference of emissions: the fraction that the bulb at $T_1$ absorbs from the radiation of the vessel must equal the fraction that it would emit and absorb as a surface at $T_2$. It is sufficient that the absorbed fraction of the bulb be the same at all frequencies and temperatures. The quantity wanted is $H$, and everything else in (33.61) has to be removed.

Dulong and Petit removed the gas in two ways. They pumped the vessel out, so that in most runs the pressure left did not exceed 2 mm of mercury (one of their two publications says 3 mm), and then they subtracted what remained by a formula for the effect of the air, derived from runs at higher pressures. The numbers on which their law rests are these corrected numbers, the cooling speeds for an empty space. Stefan's first objection is to the correction. The dynamical theory of gases says that the heat conducted by a gas does not depend on its density, and Stefan had confirmed this by experiments of Stefan's own for air from two atmospheres down to 4 mm. So a thermometer in air at 2 mm loses about as much heat by conduction as one in air at full pressure, and only the part carried by currents falls with the density. If the gas at 2 mm still carried currents, their effect was not what a formula taken from higher pressures gives; if it carried none, the amounts that Dulong and Petit subtracted have no meaning. The uncorrected speeds are not reported, so Stefan can only estimate the doubt from the size of the corrections: for a remaining pressure of 2 or 3 mm, 7 or 9 percent of the speed at 80° and 5 or 6 percent at 240°.[^332-3] And the paper warns that a formula which reproduces the speeds faithfully is no proof that it gives the heat radiated: “Es liefert übrigens die Probe, dass eine Formel die von Dulong und Petit bestimmten Abkühlungsgeschwindigkeiten getreu darstellt, noch nicht den Beweis, dass sie auch nur innerhalb der Grenzen der Beobachtung die von dem Thermometer ausgestrahlte Wärmemenge angibt.” (“Moreover, the test that a formula faithfully represents the cooling speeds determined by Dulong and Petit does not yet give the proof that, even within the limits of the observation, it states the heat radiated by the thermometer”, this book's translation.)[^332-4]

#### 2. The assumption, and the first table

<figure id="fig33-8" class="fig gallery">
<a href="img/wienber-1879-p392-two-formulas.jpg"><img src="img/wienber-1879-p392-two-formulas.jpg" alt="Page 392 of the Vienna Sitzungsberichte, 1879: the cooling speeds of Dulong and Petit, the values that the fourth power gives and the differences between the two. The differences that the formula of Dulong and Petit leaves stand under the table and are not in the picture." width="823" height="1052"></a>
<figcaption><strong>Fig. 33.8.</strong> Page 392 of the Vienna <em>Sitzungsberichte</em>, 1879: the cooling speeds of Dulong and Petit, the values that the fourth power gives and the differences between the two. The differences that the formula of Dulong and Petit leaves stand under the table and are not in the picture. <a href="https://archive.org/details/sitzungsbericht543klasgoog/page/n411">Internet Archive</a></figcaption>
</figure>

Dulong and Petit's formula, Stefan says, is purely empirical, and other formulas would do the same. One of them has as much simplicity, or even more, and is preferable in theory. The paper does not say at that place what the theoretical advantage is. The formula is introduced so: numbers very close to the measured speeds are obtained “wenn man annimmt, dass die von einem Körper ausgestrahlte Wärmemenge der vierten Potenz seiner absoluten Temperatur proportional ist” (“if one assumes that the heat radiated by a body is proportional to the fourth power of its absolute temperature”).[^332-5] In the letters of this section, with $T=273+t$ for a temperature $t$ on the Celsius scale, the two laws are

$$H_{\text{old}}(T)\propto a^{\,t},\qquad H_{\text{new}}(T)\propto T^4=(273+t)^4 .\tag{33.62}$$

Both are stated for the emission of a surface. Neither is the energy of radiation in a space.

For a vessel held at 0°, the net loss of a thermometer at $t$ is then proportional to $(273+t)^4-273^4$. The rule that the paper uses for its table is to divide this by 6 and to move the decimal point:

$$w_{\text{calc}}=\frac{(273+t)^4-273^4}{6}\times10^{-9}.\tag{33.63}$$

The divisor is the single constant that is fitted. The table compares Dulong and Petit's speeds with (33.63).[^332-5]

| $t$ | speed of Dulong and Petit | by (33.63) | difference |
|---|---|---|---|
| 80° | 1·74 | 1·66 | +0·08 |
| 100° | 2·30 | 2·30 | 0 |
| 120° | 3·02 | 3·05 | −0·03 |
| 140° | 3·88 | 3·92 | −0·04 |
| 160° | 4·89 | 4·93 | −0·04 |
| 180° | 6·10 | 6·09 | +0·01 |
| 200° | 7·40 | 7·42 | −0·02 |
| 220° | 8·81 | 8·92 | −0·11 |
| 240° | 10·69 | 10·62 | +0·07 |

Under the table the paper gives the differences that the formula of Dulong and Petit leaves on the same nine values, in units of the last digit: +2, −3, −3, −1, +2, +7, a 6 whose sign is not legible on the page image, −8, +1.[^332-5] The sum of the absolute values of these differences is 0.33, against 0.40 for the fourth power. Both sums are this book's, and neither depends on the unclear sign. The old law fits the table slightly better, and Stefan says so: “Letztere Formel entspricht den Beobachtungen allerdings besser, doch sind auch die Abweichungen der ersteren nicht sehr gross.” (“The latter formula does correspond better to the observations, yet the deviations of the former are also not very large”, this book's translation.)[^332-4] “The latter” is the formula of Dulong and Petit.

The largest relative difference of the fourth power is at 80°: 0·08 in 1·74, or about 4.6 percent. That is inside the doubt of 7 or 9 percent that Stefan assigns to the speed at that temperature. The table cannot decide between the laws.

#### 3. Why the table could not decide

<figure id="fig33-9" class="fig drawn">
<a href="fig/two-cooling-laws.svg"><img src="fig/two-cooling-laws.svg" alt="Emission against absolute temperature from 300 to 1500, on a logarithmic scale. The curves of the fourth power and of Dulong and Petit lie close together from 353 to 513 and part above; at 1500 they stand at 262 and 5680 times the value at 373." width="600" height="675"></a>
<figcaption><strong>Fig. 33.9.</strong> Modern reconstruction. Total emission of one surface by the fourth power (solid) and by Dulong and Petit’s $a^t$ with a = 1·0077 (dashed), both set to 1 at 373 degrees absolute. These are the two laws, not measurements. The shaded band is the range of Stefan’s first table. </figcaption>
</figure>

The reason can be read off the two laws themselves. The step is this book's. Compare the rates at which the two emissions grow, measured in relative terms:

$$\frac{d\ln H_{\text{new}}}{dT}=\frac4T,\qquad\frac{d\ln H_{\text{old}}}{dT}=\ln a .\tag{33.64}$$

The first falls as the temperature rises, the second is a constant. They are equal at one temperature,

$$T^*=\frac{4}{\ln a},\tag{33.65}$$

which is 521 on the absolute scale, or 248 °C, for $a=1.0077$. An exponential with the right slope near a point follows a power closely in the neighborhood of that point. The table runs from 80° to 240° above a vessel at 0°, that is, over absolute temperatures from 353 to 513, just below $T^*$. Over the nine temperatures of the table, the quotient of the two net losses, $\big(T^4-273^4\big)/\big(a^{t}-1\big)$, changes by 4.2 percent. That is smaller than the uncertainty that Stefan puts on the data. Two laws that are far apart at high temperature are almost the same law over the range that Dulong and Petit could measure with a mercury thermometer.

#### 4. Differences of two surfaces

There is a way to remove the gas and the stem without a theory of them. Take the same thermometer with two surfaces, once bare and once silvered, in the same vessel, at the same pressure and temperature. The gas and the stem take the same heat in both runs. The difference of the two cooling speeds comes from radiation alone, apart from currents in the gas, which the paper says are removed to a very close approximation. From (33.61), for a sphere of radius $r_1$ whose heat capacity is $c_s$ per unit of volume, so that $\mathcal C/F=c_s r_1/3$,

$$w_1-w_1'=\frac{3}{r_1c_s}\,(A-A')\,(T_1^4-T_2^4),\tag{33.66}$$

where $w_1$ and $w_1'$ are the cooling speeds of the bare and the silvered bulb and $H=A\,T^4$, with $A$ and $A'$ constants of the two surfaces. This is the fourth-power form of the paper's equation (8). Under the old law the right side would be proportional to $a^{t_1}-a^{t_2}=a^{t_2}(a^{\delta}-1)$, with $\delta$ the excess of the bulb over the vessel.[^332-6] So each law predicts that a quotient is constant: the difference of speeds divided by $T_1^4-T_2^4$, or divided by $a^{\delta}-1$.

**Dulong and Petit, bare and silvered**, air at 720 mm, vessel at 20°.[^332-7]

| excess $\delta$ | glass | silver | difference |
|---|---|---|---|
| 100° | 4·99 | 2·80 | 2·19 |
| 120° | 6·46 | 3·50 | 2·96 |
| 140° | 8·05 | 4·32 | 3·73 |
| 160° | 9·85 | 5·19 | 4·66 |
| 180° | 11·76 | 6·02 | 5·74 |
| 200° | 14·04 | 6·93 | 7·11 |

The paper's quotients by $a^{\delta}-1$ are 1·911, 1·977, 1·950, 1·947, 1·944, 1·972 (this book's recomputation agrees within 0·002 except at 120°, where it gives 1·973 for the printed 1·977); those by the difference of fourth powers are 1329, 1363, 1343, 1341, 1345, 1375, in units of $10^{-13}$. (The paper drops the decimal places of the second list and gives the mean, 1350, as 135·10⁻¹².) Both lists spread over 3.4 percent of their mean, a figure of this book. The paper concludes that the differences agree “Ebenso gut” (“just as well”) with the fourth power. These data do not decide either.[^332-7]

**De la Provostaye and Desains**, a cylindrical thermometer, bare and silvered, in a blackened vessel at 14°7, pressure 6 mm. Here, the paper argues, the air can have acted by conduction alone, and that drops out of the difference. The speeds are per second. Here $t$ is the temperature of the thermometer and the excess is $\delta=t-14{\cdot}7$. In this table and in the quotients that follow it, the quotients by fourth powers are in units of $10^{-15}$, those by $a^{\delta}-1$ in units of $10^{-5}$.[^332-8]

| $t$ | glass | silver | difference | by fourth powers | by $a^{\delta}-1$ |
|---|---|---|---|---|---|
| 75·1 | 0·05675 | 0·02035 | 0·03640 | 4648 | 6212 |
| 96·86 | 0·08318 | 0·02876 | 0·05442 | 4588 | 6236 |
| 108·6 | 0·09966 | 0·03333 | 0·06633 | 4621 | 6327 |
| 121·884 | 0·11934 | 0·03859 | 0·08075 | 4624 | 6373 |
| 136·584 | 0·14360 | 0·04479 | 0·09881 | 4641 | 6432 |

The quotients by fourth powers spread over 1.3 percent of their mean and show no trend. Those of the old law spread over 3.5 percent and rise at each step. The same thermometer, once blackened and once gilded, in a larger balloon, gives 5156, 5123, 5157 against 6818, 7014, 7109: spreads of 0.7 and 4.2 percent. Bare and gilded give 4542 and 4521 against 6220 and 6231. A second, spherical thermometer, blackened and silvered, gives three means of 5407, 5418, 5417 against 7044, 7105, 7277: spreads of 0.2 and 3.3 percent.[^332-9] The quotients of the old law grow with the temperature in all three. That is what (33.65) leads one to expect if the emission follows the fourth power: all these temperatures lie below $T^*$, where the old law rises too slowly.

The paper's verdict is measured: both formulas correspond equally well to Dulong and Petit's experiments, which refer to higher temperatures, but de la Provostaye and Desains's experiments, carried out in part at lower temperatures, are fitted less well by the formula of Dulong and Petit “als die neue Formel der vierten Potenzen” (“than by the new formula of the fourth powers”).[^332-10] No uncertainty is stated for these series. The paper's quotients by $a^{\delta}-1$ do not recompute with $a=1{\cdot}0077$. With $a^{100}=2{\cdot}146$, a value that the paper prints, 18 of the 19 quotients of this subsection recompute to within 8 units of the last digit, and one, printed 7044, comes out 7034.[^332-11]

#### 5. The range that decides

<figure id="fig33-10" class="fig gallery">
<a href="img/tyndall-engraving-1872.jpg"><img src="img/tyndall-engraving-1872.jpg" alt="John Tyndall. Engraving of the 1870s, Popular Science Monthly 2; the engraver is not identified." width="1113" height="1425"></a>
<figcaption><strong>Fig. 33.10.</strong> John Tyndall. Engraving of the 1870s, <em>Popular Science Monthly</em> 2; the engraver is not identified. <a href="https://commons.wikimedia.org/wiki/File:PSM_V02_D008_John_Tyndall.jpg">Wikimedia Commons</a></figcaption>
</figure>

Where the two laws are far apart, one measurement is enough to tell them apart, if it can be trusted. The paper gives the observation that had first moved its author:

> weil diese Bemerkung mich zuerst veranlasste, die Wärmestrahlung der vierten Potenz der absoluten Temperatur proportional anzunehmen

(“because this remark first caused me to assume the radiation proportional to the fourth power of the absolute temperature”). The remark is Wüllner's, made in a textbook on the experiments of Tyndall with a platinum wire made to glow by an electric current. From weak red heat, about 525°, to full white heat, about 1200°, the intensity of the radiation rose from 10·4 to 122, “also fast um das Zwölffache (genauer 11·7)” (“that is, almost twelvefold (more exactly 11·7)”).[^332-12] Now

$$\Big(\frac{1473}{798}\Big)^{4}=11.6,\tag{33.67}$$

the number that the paper prints. The old law gives for the same pair of temperatures $1.0077^{675}=177$ (with $a^{100}=2{\cdot}146$, 173), about 15 times the observed ratio. Turned round, the observation fixes an exponent:

$$n=\frac{\ln 11.7}{\ln(1473/798)}=4.01 .\tag{33.68}$$

This measured finding has four parts. The equation is that the ratio of the two intensities equals the ratio of the two emissions, $(T_{\text{hot}}/T_{\text{cold}})^n$, for one surface at one area. The printed data are the two temperatures, each with “about” and each named by the color of the glow, and the two intensities. The inference is (33.68). No uncertainty is stated. A small computation of this book shows what it would cost: if the upper temperature were 1100° instead of 1200°, $n$ would be 4.53; if it were 1300°, $n$ would be 3.62. An error of 100° in a temperature that is read from a color moves the exponent by about half a unit. The observation shows that the exponent is near 4 and not near the value that would give 177. It does not fix the exponent to 4.01.

The paper then takes Draper's measurements of 1847 on a platinum wire heated by a current, whose temperature Draper found from the expansion of the wire, a measure that the paper calls not quite definite. The table has thirteen temperatures from 800 to 1566 on the absolute scale, with intensities from 0·87 to 15·50. The paper gives twelve quotients by the fourth powers, from 18 to 25, for the thirteen rows; recomputed, the thirteen quotients run from 17.8 to 25.8, so the largest is 45 percent above the smallest. “Diese gehen wohl sehr weit aus einander” (“These do lie very far apart”), the paper says, but it adds that with observations of such low precision the differences do not weigh heavily. A straight line through the logarithms of the thirteen pairs, fitted by this book, has the slope 4.39 with a standard error of 0.13, which holds the scatter and nothing else. For the old law the paper gives the sharper comparison: between 800 and 1200 and 1600 on the absolute scale the emissions stand as 1 : 5 : 16 by the fourth power and as 1 : 21·5 : 462·2 by Dulong and Petit, and the coarse pattern of Draper's numbers is that of the first.[^332-13]

The last high-temperature data are Ericsson's. A calorimeter stood on a white-hot iron block, and the heat that it took up in a minute was recorded for temperature differences from 100° to 1600°. From 3·1 at 100° to 242·9 at 1600° the ratio is 78 by this book's division; the paper says about 80. With the surroundings at 15 °C, the fourth power gives 805 and the old law 177000.[^332-14] The paper says that the assumption behind the raw ratio, that the calorimeter receives its heat by radiation alone, is wrong, since much of it arrives by conduction. It removes a part proportional to the temperature difference. The reading at 200° is 6·5. To find the size $x$ of this part at 100°, the paper requires that the corrected readings at 100° and 200° stand in the ratio that the fourth power predicts for them, 3·16:

$$\frac{6.5-2x}{3.1-x}=3.16,\qquad x=2.84 .\tag{33.69}$$

It then corrects the reading at 1600° by the same conduction, finds a number near 200 against 0·25 by radiation at 100°, and calls the two in very exact agreement with 805 to 1. It notes that the conduction at 1600° is probably less than 16 times that at 100°, so that the amount subtracted is, if anything, too large. The paper also estimates the radiation at 100° in a second way, from an assumed emissive power of iron of a quarter of that of soot, and finds a value close to the first.[^332-15] The agreement with 805 is not an independent test of the fourth power: the value of $x$ was found by assuming it at the two low temperatures, and the second estimate rests on an assumed emissive power. The result is also sensitive to $x$. This book's arithmetic with (33.69) gives a ratio $(242.9-16x)/(3.1-x)$ of about 760 for $x=2.84$, 660 for $x=2.80$ and 980 for $x=2.90$.


<figure id="fig33-11" class="fig gallery">
<a href="img/draper-engraving-1874.jpg"><img src="img/draper-engraving-1874.jpg" alt="John William Draper. Engraving of the 1870s, Popular Science Monthly 4, signed “Bross” or “Bruss”; the engraver is not identified, and the year of the engraver’s death was not checked." width="1161" height="1500"></a>
<figcaption><strong>Fig. 33.11.</strong> John William Draper. Engraving of the 1870s, <em>Popular Science Monthly</em> 4, signed “Bross” or “Bruss”; the engraver is not identified, and the year of the engraver’s death was not checked. <a href="https://commons.wikimedia.org/wiki/File:PSM_V04_D270_John_William_Draper.jpg">Wikimedia Commons</a></figcaption>
</figure>
#### 6. The amount of the radiation

The paper also asks how much heat a square centimeter of a black surface at 100° radiates in a minute beyond what a surface at 0° radiates. Call this $H_{100}-H_0$. The chain from a cooling speed to this number has four steps, shown here with the bare and silvered thermometer. The mean quotient by fourth powers, $135\cdot10^{-12}$, times the factor $r_1c_s/3=0.45$ of the bulb (the ratio of the two printed numbers) gives $A-A'=6075\cdot10^{-14}$. Multiplied by $273^4$ this is 0·3374. Silver radiates a little, and an addition of 3 percent gives $AT_0^4=0·3475$ for glass. Then

$$H_{100}-H_0=\frac{1}{0.88}\Big[\Big(\frac{373}{273}\Big)^4-1\Big]AT_0^4,\tag{33.70}$$

where 0·88 is the emissive power of glass relative to a black surface. It gives 0·981.[^332-16]

The values from the other data are close to it: 1·012 and 1·037 (by the old and by the new formula) from the spherical thermometer of de la Provostaye and Desains, 1·002 from the direct cooling of Dulong and Petit's thermometer, 1·112 from Despretz's iron sphere and 1·014, 1·071, 1·015 from brass, zinc and tin. The cylinder gives 0·888 and 0·905, a tenth lower. The paper takes 1 gram-calorie per square centimeter and minute as approximately right and says that a decision between the larger and smaller values is hard to make.[^332-17] Two misprints are to be noted on the way: p. 416 prints $AT_0^4=0·3416$ for the cylinder where the arithmetic needs 0·3146, and p. 419 gives the cylinder value as 0·915 where p. 416 has 0·905.[^332-17]

With $H_{100}-H_0=1$ the two laws give very different amounts for the single surfaces: $H_0=0·87$ by Dulong and Petit and 0·40 by the fourth power. The paper says that such values for single surfaces have at present only a hypothetical meaning, and cannot be tested as long as no radiation toward a very cold body has been measured.[^332-18] A later value of the constant, computed from the exact constants of the present SI with 4.184 J to the calorie, gives $H_{100}-H_0=1.12$ and $H_0=0.45$, so the two numbers of 1879 for the fourth power lie 11 percent below.

#### 7. The sun

The paper ends with the sun. Pouillet had found that a square centimeter of its surface sends out 84888 units of heat per minute. With the fourth power and $H_0=0.4$ for a black surface, and with the sun as a surface of emissive power $\varepsilon$,

$$t_{\odot}=273\Big(\frac{84888}{0.4\,\varepsilon}\Big)^{1/4}-273 .\tag{33.71}$$

For $\varepsilon=1$ this is 5586°; for $\varepsilon=0.1$ it is 10147°. Pouillet, with the law of Dulong and Petit, had found 1461° and 1761° for the same two assumptions. With the constant 0·87 of subsection 6 the paper finds 1497° and 1797° from the old law. Soret's experiments with a heated disk of zirconia lead the paper to 5307° to 5565°, on the assumption that the sun and the disk have the same emissive power. The paper also notes that Violle's newer measurement of the sun's heat, 1·44 times Pouillet's, would raise the fourth-power figures of 5586° and 10147° by 10 percent. The last paragraph adds that Rosetti gives 9965°4 as a lower limit.[^332-19] The premises of (33.71) are a sun that radiates as a surface of one temperature with one emissive power, Pouillet's value of the sun's heat, and the extrapolation of a law compared with data that reach about 1890 on the absolute scale.

### Consequence

What the paper establishes is a regularity: a fourth power describes, within their uncertainties, data that several experimenters had taken for other purposes, and it extends further than the older formula. It does not establish a reason for the power, and this book found no derivation of the power in it. Lummer and Pringsheim, writing in 1897, put the matter so: Stefan had stated the law on the basis of the observations available up to 1879.[^332-20]

The paper also states the law for any surface, with a constant $A$ that depends on the nature of the surface. It is applied to glass, silver, gilding, soot and platinum. Kirchhoff's theorem shows what such a statement would need. By (33.1), a surface with absorbed fraction $A_\nu(T)$ emits $A_\nu(T)$ times what a black surface emits, frequency by frequency, so the total is

$$H_{\text{surface}}(T)=\pi\int_0^\infty A_\nu(T)\,B_\nu(T)\,d\nu .\tag{33.72}$$

The factor $\pi$ requires also that $A_\nu$ be the same in every direction. If $A_\nu$ does not depend on $\nu$ or $T$, then $H_{\text{surface}}$ is a fixed fraction of the emission of a black surface, and any law of the temperature that holds for the one holds for the other. If $A_\nu$ changes with frequency, the fraction is an average of $A_\nu$ weighted by the black spectrum, and nothing in §33.1 says that this average stays the same when the temperature changes. A fourth power for every surface is therefore a different claim from a fourth power for the black one. The paper does not make the distinction.

The later name “Stefan–Boltzmann law” joins two things that stand apart in time and in kind: the fit of 1879, and a derivation of five years later from the pressure of radiation and the second law. The paper of 1879 leaves a power without a derivation. Why should radiation go with the fourth power of the absolute temperature?

## 33.3 Florence and Graz, 1876 to 1884. Radiation that pushes

### Situation

In July 1876 Adolfo Bartoli published at Florence a memoir on the motions that light and heat produce and on the radiometer of Crookes. Born at Florence in 1851, Bartoli had studied at Pisa under Betti and Felici and was assistant at Bologna from 1874 to 1876. The memoir held a thought experiment with mirrors in a space full of radiation, and from it Bartoli drew a conclusion about the second law: heat could be carried from a cold body to a hot one without a price, unless something was wrong in the description of the radiation. The text is read here in the reprint that Bartoli made of those pages in 1884.[^333-1]

Josef Stefan's statement of the fourth power, the subject of §33.2, came in March 1879, as a regularity that Stefan read in the measurements of other persons, and it had no derivation. Ludwig Boltzmann had been Stefan's student and then for years Stefan's assistant.[^333-2] Boltzmann learned of Bartoli's mirrors when writing an abstract, printed in 1883, of a related paper. In 1884, in two papers of one volume of the *Annalen der Physik und Chemie*, the first signed at Graz, Boltzmann turned the argument into a derivation of Stefan's law. The new ingredient was a force. Boltzmann opens the second paper with it: “Maxwell hat aus seiner electromagnetischen Lichttheorie das Resultat abgeleitet, dass ein Strahl von Licht oder strahlender Wärme auf die Flächeneinheit bei senkrechter Incidenz einen Druck ausüben muss, welcher gleich ist der in der Volumeneinheit Aether infolge der Lichtbewegung enthaltenen Energie.” In this book's translation: “Maxwell has derived from his electromagnetic theory of light the result that a ray of light or of radiant heat, at perpendicular incidence, must exert on unit area a pressure equal to the energy contained in unit volume of ether because of the motion of the light.”[^333-3]

> **Question.** Why must radiation press on a mirror, and what does the pressure do to the energy in a cavity?

### Work

#### 1. The result of the section

Let a cavity of volume $V$ be filled with radiation of temperature $T$, and let $u$ be the energy density, the energy in unit volume. The pressure $p$ of the radiation on a wall, the energy density and the entropy density $s$ are

$$p=\tfrac13\,u,\qquad u=\bar a\,T^4,\qquad s=\tfrac43\,\bar a\,T^3 \tag{33.121}$$

with a constant $\bar a$ that the argument leaves open. The premises are these: the radiation depends on the temperature and not on the walls, (33.1); a beam of radiation of energy $E$ carries the momentum $E/c$, where $c$ is the speed of light; the radiation in the cavity has no preferred direction; reversible changes of the cavity exist; $u$ has a continuous derivative; and $s$ goes to zero with $T$. The statement about $p$ is not a consequence of the two laws of thermodynamics. It uses the momentum of radiation, which comes from Maxwell's theory, and an average over directions. The two laws then turn the pressure into the fourth power. The subsections below follow the history first and then give the proof with each premise in its place.

#### 2. Bartoli's mirrors

Bartoli takes two very thin spherical shells A and B with a common center, B the larger, each a perfect mirror on both sides. Inside A sits a perfectly black sphere C; outside B lies a black spherical surface $b$. The word black is used in Kirchhoff's sense. The space between C and $b$ is filled with radiation. In the cycle as Bartoli describes it, the shell B is destroyed, so that $b$ radiates into the space down to A; B is restored; A is removed; and B is shrunk to the size of A. At the end the radiation that stood between the two shells has been squeezed into C. The shrunk shell takes the place of A, and the cycle can be repeated as often as one likes. With C the hotter of the two black bodies, the print says, “si verrebbe così a far passare una quantità di calore grande quanto si vuole da un corpo più freddo ad uno più caldo”: “one would thus pass as large a quantity of heat as one likes from a colder body to a hotter one” (this book's translation).[^333-4]

The second law forbids this unless the shrinking of the mirror takes work. Bartoli asks for the smallest hypothesis that would supply it. In the words of the print, “in tal caso per ispiegare la spesa di un tal lavoro l'ipotesi più semplice è che, anche quando l'involucro non si deforma, ciascun elemento di superficie provi una pressione, una repulsione per effetto dei raggi calorifici emessi dal corpo nero che si trova al centro dell'involucro” (“in that case, to explain the spending of such work, the simplest hypothesis is that, even when the shell does not deform, each element of its surface undergoes a pressure, a repulsion by the effect of the heat rays sent out by the black body that is at the center of the shell”, this book's translation).[^333-5]

Bartoli then computes the pressure on an element of the spherical shell, by equating the work for a small decrease of the radius to the heat that the black body gains:

$$p=E_J\,\frac{2Q}{v} \tag{33.122}$$

where $Q$ is the heat that one square meter of the shell receives in one second, $v$ the speed of a heat ray and $E_J$ the mechanical equivalent of heat. (The print writes $E$; the letter is changed here to keep it apart from the energy $E$.) Bartoli applies the formula to a plane, perfectly reflecting surface that stands square to a beam of sunlight. With Pouillet's value for the heat of sunlight, $Q=0{,}293833$ calories, Joule's $E_J=428$ kilogram-meters and $v=298\,000\,000$ meters, the print gets $p=0{,}84$ milligram on a square meter. The product recomputes to 0.844.[^333-6]

The number is a prediction, and Bartoli had already searched for the force. In experiments at Bologna in 1874, with thin aluminum vanes in evacuated glass bulbs, sunlight and concentrated sunlight produced no rotation. The memoir concluded: “Mi sembra quindi vittoriosamente dimostrato che non si può attribuire alla luce ordinaria come alla luce polarizzata nessun sensibile potere impulsivo sopra i corpi su cui cade” (“It thus seems to me victoriously shown that no sensible impulsive power can be attributed to ordinary light, or to polarized light, on the bodies on which it falls”, this book's translation). The same memoir adds that the results do not exclude a very weak action, too small for the means used. A test of the same summer with a mirror on a long lever gave a small change in the damping of its swings under sunlight, and Bartoli could not tell whether the radiation or a disturbance caused it. Bartoli adds that a later experiment of another form gave results, still incomplete, that went into a sealed packet given to an academy in March 1882.[^333-7]

So the pressure was one way out among several. A note printed after the reprint lists four: a pressure on every surface that the rays strike; work needed to move a mirror in the radiation; an emissive power of a body that depends on its surroundings, down to zero inside a perfect mirror, which Bartoli calls improbable; and an ether with a temperature of its own and a kind of friction against radiation.[^333-8] Bartoli's argument thus shows that something in the simple picture must give. It does not show which thing, and it gives no law for the temperature.

#### 3. Graz, March 1884: the cycle made reversible

The road to Graz went through a review. Boltzmann wrote an abstract of a paper by H. T. Eddy, whose title Boltzmann prints as “radiant heat as an exception of the second law of thermodynamics”, and E. Wiedemann drew Boltzmann's attention to Bartoli's memoir of 1876.[^333-9] The paper that followed is signed at Graz in March 1884. Boltzmann writes that the views in it are not yet settled and that it is meant to draw others into the discussion: “um entweder Hrn. Bartoli selbst oder andere Physiker zur weiteren Discussion dieses Gegenstandes anzuregen” (“to move either Mr. Bartoli himself or other physicists to discuss this subject further”, this book's translation).[^333-10]

Boltzmann puts the cycle in a more general form. Four closed surfaces lie one inside the other, from the outside inward: A, then B, then C, then D. A and D are perfectly black, B and C perfect mirrors on both sides that conduct no heat, D is hotter than A, and the space between A and D is empty. B has a hole, so that A fills the space between B and C with its radiation. The hole of B closes and a hole opens in C. B shrinks until the space between B and C is very small, and almost all the energy that was there goes to D. The holes are reset and B takes its old shape. Heat has passed from the colder body to the hotter one without compensation, so that one of the ideas used must be corrected.[^333-11]

Boltzmann then removes the objections that a reader can raise against the apparatus. Perfect mirrors do not exist, but layered walls with mirrors outside and a poor conductor between them can be used with larger volumes: the heat held in the walls grows as their area, and the energy of the radiation as the volume. Holes can be closed by plates of rock salt. After these remarks Boltzmann states the way out: “Ein Ausweg scheint mir blos in der Annahme zu liegen, dass die Wärmestrahlung selbst, oder das dieselbe vermittelnde Medium Kräfte auf die Körper ausübt.” (“A way out seems to me to lie only in the assumption that the radiation of heat itself, or the medium that carries it, exerts forces on the bodies”, this book's translation.)[^333-12]

To compute the force, Boltzmann assumes that the pressure on a wall is always perpendicular to it, that in a closed space surrounded by bodies of one temperature it is a function $f(t)$ of the absolute temperature $t$ alone, and, by Kirchhoff's theorem, that the energy of the radiation in the space is the volume times a function of $t$. The process is made reversible: the surface C has the same volume as B at the start, C has a hole and B is closed. B grows by a volume $v$, irradiated inside by D at $t_2$ and outside by A at $t_1$; C closes; B grows by a further volume $w$, until the radiation between B and C has cooled to $t_1$; then B gets a hole and shrinks back at one temperature, with no work and no heat. The inner face of B and the outer face of C are given “eine Spur von Emissionsvermögen” (“a trace of emissive power”, this book's translation) and a negligible mass, so that the trapped radiation has a temperature. In the print, $\varphi(t)$ is the heat that unit area of a black surface sends out in unit time, $J$ the heat equivalent of work, and the radiation in unit volume is, as printed, $\pi\varphi(t)/c$. (The factor $\pi$ is wrong, as shown below; the next two relations are those of the print.) The second law requires the heat taken from D, divided by $t_2$, to equal the heat given to A, divided by $t_1$:

$$
\begin{gathered}
\frac{[af(t_2)+\varphi(t_2)]\,v}{t_2}\\
=\frac{[af(t_1)+\varphi(t_1)]\,(v+w)}{t_1},\\
a=\frac{Jc}{\pi}
\end{gathered}\tag{33.123}
$$

The step in which the trapped radiation cools is adiabatic, $(\pi/c)\,d[v\varphi(t)]=-Jf(t)\,dv$. This gives $\ln[(v+w)/v]$ as an integral over $\varphi'$, and the two statements together lead, for arbitrary $t_1$ and $t_2$, to $d[(af+\varphi)/t]=\varphi'(t)\,dt/t$. (The print has a misprint in the line before, where $\varphi$ is missing from the denominator.) Integrating once more gives

$$f(t)=\frac{\pi}{Jc}\,t\int\frac{\varphi(t)\,dt}{t^2} \tag{33.124}$$

The print has (33.124) without $J$, and in the member before it the integrand has $\varphi$ for $\varphi'$ and the last term has $\varphi t$ for $\varphi$.[^333-13]

There is also an error of the author in the factor. For the radiation from unit area of a black surface Boltzmann writes the share of the heat that leaves at angles between $\vartheta$ and $\vartheta+d\vartheta$ to the normal as $\varphi\cos\vartheta\,d\vartheta$. The solid angle between those two cones is proportional to $\sin\vartheta\,d\vartheta$. A black surface sends into each unit of solid angle a power proportional to $\cos\vartheta$, and the correct share is $2\varphi\sin\vartheta\cos\vartheta\,d\vartheta$. The energy density that follows is

$$u=\frac{4\varphi}{c} \tag{33.125}$$

and not the printed $\pi\varphi/c$; the correct value is larger by the factor $4/\pi=1.27$. The second paper uses $4\varphi$, with $J$ in the denominator, and refers to page 35 without saying that a change was made.[^333-14] The error changes the numbers and leaves the form of the argument. With $\psi=4\varphi/(cJ)$, the energy density in units of work, and with 4 in place of $\pi$ in (33.124), that relation becomes $f=t\int\psi\,dt/t^2$, or in differential form

$$t\,df-f\,dt=\psi\,dt \tag{33.126}$$

This equation says that the two unknown functions, the pressure and the energy density, are tied by the second law. It does not fix either of them.

In this first paper the direction of the inference runs from Stefan's law to the pressure. For $\varphi=At^4$ the integral gives, apart from a constant multiplied by $t$, a pressure proportional to $\varphi$; the constant, in the words of the print, is one “welche aus diesen Betrachtungen nicht bestimmt werden kann und wohl am zweckmässigsten gleich 0 gesetzt wird” (“which cannot be determined from these considerations and is probably most suitably set equal to 0”, this book's translation). The print gets $f=\pi\varphi/3c$, which agrees with Bartoli's result apart from the numerical factor. With the correct factor of (33.125) it is $f=4\varphi/(3cJ)=\psi/3$.[^333-15]

Boltzmann also computes a size. A surface irradiated from one side by a body at 100 °C and from the other by one at 0 °C feels a difference of pressure. With 0,0167 gram calories per second and square centimeter for the difference of the two radiations, the print gives 0,00002 milligram weight on a square centimeter. The printed formula gives 0.000025, and the correct factor gives 0.000032. The print adds that the force would be 10000 times larger at 3000°, where air currents would disturb the observation even more. With 3000 read as degrees Celsius, the ratio of the differences of fourth powers is $8.3\times10^3$, so the printed figure is a round one. The page prints 3000° without naming the scale; read as absolute temperature, the ratio is $5.9\times10^3$. The difference between 0,00002 and 0.000025 is what a value cut to one digit gives, but the page does not decide whether that or an error of arithmetic is the cause.[^333-16]

Boltzmann also objects to Bartoli's formula for the heat that the black sphere gains, $\Theta=2KRs/v$, where $K$ is the heat that unit area sends out in one second, $s$ the surface of the sphere and $R$ the radius of the mirror shell. The formula, Boltzmann writes, “scheint mir blos diejenigen Wärmestrahlen zu umfassen, welche nahe radial die Kugel durchlaufen” (“seems to me to cover only those heat rays that cross the sphere nearly radially”, this book's translation), and the rays along all other chords of the sphere have to be added as soon as the sphere has the least emissive and absorbing power.[^333-17]

One more remark in this paper matters for §33.6. Boltzmann reports experiments, begun some time before, in which the radiation that leaves a small hole or slit of an enclosure with walls at one temperature stands in place of the radiation of a black body, using a principle that Christiansen had applied to scratched metals. No results are given.[^333-18]

Near the end the paper names another way out and does not reject it. The contradiction could also be removed if the medium resisted bodies that move in it, as friction does. Heat passing through the walls, or taken up and given off by them, can remove the contradiction when the mirror moves slowly, so such a resistance might matter only at high speeds. The process could then hardly be computed, because it would not be reversible.[^333-30]

The paper closes with a reason for wanting the proof even if the force can never be shown: “Aber sollten selbst diese ponderomotorischen Kräfte des die Wärmestrahlung fortpflanzenden Mittels für immer ausserhalb des Bereiches des experimentell Nachweisbaren liegen, so schien es mir doch von hohem Interesse zu sein, wenn sich deren Existenz aus dem zweiten Hauptsatze a priori beweisen liesse.” (“But even if these ponderomotive forces of the medium that carries radiant heat should lie forever outside what experiment can show, it seemed to me of great interest if their existence could be proved a priori from the second law”, this book's translation.)[^333-19]

#### 4. The second paper: the fourth power

<figure id="fig33-12" class="fig drawn">
<a href="fig/cylinder-pistons.svg"><img src="fig/cylinder-pistons.svg" alt="A cylinder between a base B and a face G, drawn twice. First the piston S moves from B to the distance a. Then a second piston T shuts B off, and S moves on by x." width="600" height="700"></a>
<figcaption><strong>Fig. 33.12.</strong> Modern reconstruction of the cylinder of 1884, a schematic of (33.129). S is pushed by the pressure of the radiation behind it. </figcaption>
</figure>

The second paper, four pages long, reverses the direction. It takes the pressure from Maxwell's theory and derives the law of temperature. Boltzmann starts with the sentence quoted in the Situation, a result for one beam at perpendicular incidence. In a cavity the rays do not all strike a wall squarely. Boltzmann first uses a shortcut taken from the theory of gases: the space is a cube, and one third of the radiation travels along each of the three edges. Each face is then struck by one third of the radiation, so that $f=\psi/3$.[^333-20]

For oblique rays Boltzmann then argues by analogy with a gas molecule that hits a wall at an angle. Only the component perpendicular to the wall counts, both in the momentum and in the number that arrives, so a ray at the angle $\vartheta$ presses with $\cos^2\vartheta$ times its energy density. Of the energy density $\psi$, the part $\tfrac12\psi\sin\vartheta\,d\vartheta$ moves toward the wall at angles between $\vartheta$ and $\vartheta+d\vartheta$, and an equal part moves away. The two parts together press with $\psi\cos^2\vartheta\sin\vartheta\,d\vartheta$, and the integral from 0 to $\pi/2$ is

$$f=\psi\int_0^{\pi/2}\cos^2\vartheta\sin\vartheta\,d\vartheta=\frac{\psi}{3} \tag{33.127}$$

the value of the cube. Boltzmann then puts it into (33.126). Since $df=d\psi/3$, the equation reads $t\,d\psi/3=4\psi\,dt/3$, and integration gives

$$\psi=ct^4 \tag{33.128}$$

where the letter $c$ of the print is a constant of integration and not the speed of light; it is $\bar a$ of (33.121). The print calls it a law that Stefan had set up empirically some time before and that had been found in good agreement with the observations.[^333-21] Boltzmann adds: “Es folgt also aus der electromagnetischen Lichttheorie und dem zweiten Hauptsatze unmittelbar das Stefan'sche Gesetz der Abhängigkeit der Wärmestrahlung von der Temperatur, ein gewiss bemerkenswerthes Resultat, wenn auch sicher niemand den vielfach provisorischen Charakter der hier durchgeführten Rechnungen verkennen wird.” In this book's translation: “Thus Stefan's law of the dependence of radiant heat on temperature follows directly from the electromagnetic theory of light and the second law, a surely remarkable result, although no one will fail to see the in many ways provisional character of the calculations carried out here.”[^333-22]

The paper ends with a second route to (33.126) that avoids the four surfaces. A hollow cylinder with a perfectly black envelope that lets no heat through holds a black piston S. At the start S lies on the base B, of unit area, which has the temperature $t_0$. S moves out to the distance $a$: B supplies the radiation $a\psi(t_0)$ now in the space and the work $af(t_0)$, both measured as work. A second piston T then shuts B off, and S moves on by $x$ while nothing enters or leaves, so that

$$d\big[(a+x)\,\psi(t)\big]=-f(t)\,dx \tag{33.129}$$

and the temperature falls from $t_0$ to $t$. The space to the right of S and the face G that closes it are kept at the final temperature $t$, and G takes up the heat $(a+x)[\psi(t)+f(t)]$. The process is reversible, so heat over temperature is the same at both ends:

$$\frac{(a+x)\,[\psi(t)+f(t)]}{t}=\frac{a\,[\psi(t_0)+f(t_0)]}{t_0}=\text{constant} \tag{33.130}$$

Differentiating (33.130) and adding $d[(a+x)f(t)]$ to both sides of (33.129) gives $\psi\,dt+f\,dt=t\,df$, which is (33.126) again.[^333-23]

Three gaps are visible in the two papers. The energy in unit volume is taken to depend on $t$ alone, by Kirchhoff's theorem, which the second paper uses without naming it; that the pressure depends on $t$ alone is an assumption that Boltzmann states in the first paper. The oblique pressure rests on an analogy with molecules. And the radiation that expands behind the piston is taken to remain the radiation of a temperature, which the black walls of the cylinder are there to secure.


<figure id="fig33-13" class="fig gallery">
<a href="img/annalen-1884-p292-fourth-power.jpg"><img src="img/annalen-1884-p292-fourth-power.jpg" alt="Page 292 of Wiedemann’s Annalen, 1884: Boltzmann reaches the fourth power in a few lines." width="886" height="1500"></a>
<figcaption><strong>Fig. 33.13.</strong> Page 292 of Wiedemann’s <em>Annalen</em>, 1884: Boltzmann reaches the fourth power in a few lines. <a href="https://archive.org/details/sim_annalen-der-physik_1884_22_6/page/n147">Internet Archive</a></figcaption>
</figure>
#### 5. The pressure $u/3$, with every premise

The proof below is modern. It fills the second of the gaps, and the marks show which part is whose.

Premises.

1. The radiation in the cavity is a sum of streams that travel in different directions with the speed $c$. The energy densities of the streams add, and so do the momenta that they deliver. (This treats the streams as independent: interference terms between them average to zero.)
2. A stream carries momentum along its direction of travel, of size energy divided by $c$. This is taken from the theory of electricity and not proved from thermodynamics. Boltzmann reports Maxwell's result for one case, a ray at perpendicular incidence, where the pressure equals the energy in unit volume (pp. 291–292); the use of the momentum as a vector in every direction is this book's step.
3. The radiation has no preferred direction (the isotropy used in (33.1)): streams within a solid angle $d\Omega$ hold the energy density $u\,d\Omega/4\pi$.
4. A wall is plane, and in equilibrium the streams that leave it, reflected or emitted, have the same energy densities as those that arrive, turned about the wall.

Take a piece of wall of area $A$ and a time $dt$. A stream at the angle $\vartheta$ to the normal of the wall strikes it with the energy contained in a slanted cylinder of base $A$ and height $c\cos\vartheta\,dt$, which is $u\,(d\Omega/4\pi)\,cA\cos\vartheta\,dt$. Its momentum is that energy divided by $c$, and the part of it perpendicular to the wall carries one more factor $\cos\vartheta$: $uA\cos^2\vartheta\,(d\Omega/4\pi)\,dt$. This step, from momentum as a vector along the ray to the two factors of $\cos\vartheta$, is this book's step; Boltzmann reaches the factors by the analogy with a molecule. The average of $\cos^2\vartheta$ over the incoming half of all directions is Boltzmann's:

$$\int_{\text{half}}\cos^2\vartheta\,\frac{d\Omega}{4\pi}=\frac12\int_0^{\pi/2}\cos^2\vartheta\sin\vartheta\,d\vartheta=\frac16 \tag{33.131}$$

The arriving streams thus give the wall the momentum $u/6$ for each unit of area and time. The streams that leave push the wall back as a gun is pushed by its shot, and by premise 4 the amount is again $u/6$. The components along the wall cancel by symmetry. The pressure is the sum,

$$p=\frac u6+\frac u6=\frac u3 \tag{33.132}$$

The same for a mirror and for a black wall in equilibrium, because premise 4 covers both. A shorter route to the number is this. If $(n_x,n_y,n_z)$ is the unit vector along a ray, then $n_x^2+n_y^2+n_z^2=1$, and isotropy makes the three averages equal, so each is $1/3$. This explains why Boltzmann's cube with one third along each edge gives the exact value.

The same premises connect the two letters of the first paper. A hole of area $A$ in the wall lets out in time $dt$ the energy of the slanted cylinders of the streams that strike it, so the power per unit area of a black surface is

$$\varphi=\int_{\text{half}}c\,u\cos\vartheta\,\frac{d\Omega}{4\pi}=\frac{cu}{4} \tag{33.133}$$

which is (33.125) read backward. And Bartoli's formula (33.122) agrees: a beam with the heat $Q$ per square meter and second has the energy density $Q/v$ in heat units, and a mirror that reflects it square receives the pressure $2Q/v$, converted to work units by $E_J$. This comparison is this book's; Bartoli derived the formula from the second law and the bookkeeping of the beam, without Maxwell's theory.

Maxwell's own sentence, in article 792 of the first edition, speaks of waves that travel one way: “Hence in a medium in which waves are propagated there is a pressure in the direction normal to the waves, and numerically equal to the energy in unit of volume.” The factor 1/3 for a cavity is not in that article. Later knowledge: in 1901 P. Lebedew measured the pressure of light and reported agreement with the forces computed by Maxwell and Bartoli within the errors of the experiment, putting the permissible absolute error for white light at about 20 percent; in 1903 E. F. Nichols and G. F. Hull found observed and calculated pressure to differ by about 1 percent, within what they called the probable errors of observation.[^333-24][^333-29]

#### 6. The fourth power, with every premise

The proof is again modern. Premises.

1. The state of the radiation in a cavity is fixed by the temperature $T>0$ and the volume $V>0$.
2. The energy is $U=u(T)\,V$, with $u$ the same for all walls, by (33.1). The walls hold a negligible amount of heat.
3. The function $u$ has a continuous derivative. (This is sufficient for the steps below.)
4. The pressure is $p=u/3$, from (33.132).
5. The volume can be changed reversibly: a piston moves slowly compared with the speed of light, and walls of black material of negligible heat capacity keep the radiation in equilibrium while it moves.
6. The second law gives a function $S$ of the state with $dS=(dU+p\,dV)/T$ for reversible changes, as in (18.544), with $T$ the absolute temperature.

(In this subsection $U=uV$ is the energy of the whole cavity.) With premises 2 and 4,

$$dS=\frac{V\,u'(T)}{T}\,dT+\frac{4\,u(T)}{3T}\,dV \tag{33.134}$$

The coefficients are the two partial derivatives of $S$. By premise 3 their cross derivatives exist and are continuous, so they are equal:

$$\frac{\partial}{\partial V}\left(\frac{Vu'}{T}\right)=\frac{u'}{T}=\frac{\partial}{\partial T}\left(\frac{4u}{3T}\right)=\frac43\left(\frac{u'}{T}-\frac{u}{T^2}\right) \tag{33.135}$$

The middle and right members give $T\,u'(T)=4\,u(T)$. Then $(u/T^4)'=(Tu'-4u)/T^5=0$, so that

$$u(T)=\bar a\,T^4 \tag{33.136}$$

for $T>0$. The constant $\bar a$ is not determined by these premises. Integrating (33.134) gives $S=\tfrac43\bar a T^3V+S_0$. The premise that the entropy density goes to zero with the temperature sets $S_0=0$, which completes (33.121). This premise is a convention about the zero of the entropy and does not come from the two laws. A cavity that expands reversibly while no heat enters or leaves keeps $S$, and so keeps

$$V\,T^3=\text{constant} \tag{33.137}$$

a relation that §33.4 will use.

The premises show what each part of the argument does. Drop premise 4 and suppose in its place that the pressure is some function $p(T)$ with a continuous derivative. Then (33.134) reads $dS=(Vu'/T)\,dT+((u+p)/T)\,dV$, and the equality of the cross derivatives gives $T\,p'=u+p$, which is Boltzmann's (33.126). It is one equation for two functions. For $u=\bar aT^4$ its solutions are $p=\bar aT^4/3+CT$ with any constant $C$: the constant that Boltzmann set to zero in the first paper. So the second law cannot give the factor $1/3$; the momentum of radiation and the average over directions give it. Suppose instead that $p=wu$ with a constant $w>0$. The same steps give $w\,Tu'=(1+w)\,u$ and

$$u\propto T^{(1+w)/w} \tag{33.138}$$

For $w=1/3$ the exponent is 4. For $w=1$ it would be 2. And if a wall could be moved at no cost at every temperature, so that $p=0$, the equation $T\,p'=u+p$ would give $u=0$: under the other premises the cavity could hold no radiation energy. That is the modern form of Bartoli's point. Among Bartoli's four ways out, the third denies premise 2, since the emissive power would depend on the surroundings, and the fourth denies premise 5, since a friction of the ether would make the change irreversible.

A value for $\bar a$ is later knowledge: it is $7.57\times10^{-16}$ J m⁻³ K⁻⁴, from the constants used today.[^333-25] At 300 K this gives $u=6.1\times10^{-6}$ J/m³ and a pressure of $2.0\times10^{-6}$ pascal, about $5\times10^{10}$ times smaller than one atmosphere.

### Consequence

<figure id="fig33-14" class="fig gallery">
<a href="img/annalen-1884-p293-provisional.jpg"><img src="img/annalen-1884-p293-provisional.jpg" alt="Page 293: Boltzmann calls the calculations in many ways provisional." width="872" height="1500"></a>
<figcaption><strong>Fig. 33.14.</strong> Page 293: Boltzmann calls the calculations in many ways provisional. <a href="https://archive.org/details/sim_annalen-der-physik_1884_22_6/page/n148">Internet Archive</a></figcaption>
</figure>

The derivation changed the status of Stefan's rule. Stefan had a fit to data. Boltzmann had a theorem, on premises that a reader can list and test one by one. The theorem needed a result from the theory of electricity, and Boltzmann's words on the provisional character of the calculations stand beside it. It also had a limit that the papers do not hide: the constant $\bar a$ stays open, and the law concerns the total energy, summed over all colors.

In Florence, Bartoli signed on 1 May 1884 the note that carries the reprinted pages. Its stated chief purpose was to establish Bartoli's priority, by eight years, over Eddy. A postscript, added as the manuscript went to the press, reports that the number of the *Annalen* with Boltzmann's first paper has arrived, a paper “che non ho ancora avuto il tempo di esaminare attentamente, ma dove la mia priorità sull'Eddy è indubbiamente riconosciuta” (“which I have not yet had time to examine with attention, but where my priority over Eddy is undoubtedly acknowledged”, this book's translation).[^333-26] The exchange was in print. A letter between Bartoli and Boltzmann was not found.

The second paper also reaches beyond its premises. Its last pages suggest that hypotheses like Kirchhoff's could prove the law not only for the total heat but for each kind of ray, “sodass bei allen Temperaturen die von einem schwarzen Körper ausgesandte Wärme einer gewissen Strahlengattung der gleiche Bruchtheil der gesammten ausgesandten Wärme sein müsste, wie unter anderen Lecher vermuthete” (“so that at all temperatures the heat of a certain kind of ray sent out by a black body would have to be the same fraction of the total heat sent out, as Lecher among others conjectured”, this book's translation).[^333-27] The conjecture is false. In symbols it says that the energy density at the frequency $\nu$ is $u_\nu=k(\nu)\,T^4$ for all $\nu>0$ and $T>0$. Section 33.4 will show that $u_\nu=\nu^3g(\nu/T)$, (33.181). Take as a last premise that the total $\int u_\nu\,d\nu$ is finite, as (33.121) says. Put $\nu=xT$ in both: $k(xT)\,T^4=x^3T^3g(x)$, so that $k(xT)\,xT=x^4g(x)$. The left side depends on the product $xT$ only, and the right side on $x$ only, so both are one constant $C_0$. Then $k(\nu)=C_0/\nu$, and

$$u_\nu=\frac{C_0\,T^4}{\nu},\qquad \int_0^\infty u_\nu\,d\nu=\infty\quad\text{for }C_0>0 \tag{33.139}$$

The integral of $d\nu/\nu$ grows without bound at both ends, which contradicts the finite total $\bar aT^4$. A spectrum with fixed fractions for each color cannot exist. The reason shows in the cylinder: the proof works with the radiation as a whole, which black walls reset to equilibrium. A proof for one color would need the radiation of that color to keep its color while a piston or mirror moves, and a moving mirror changes the frequency of what it reflects.

Section 33.4 takes up the question below with a paper by Wilhelm Wien in the proceedings of the Berlin Academy for the session of 9 February 1893.[^333-28]

> **Question.** A moving mirror changes the color of the light that it reflects and the energy that goes with it. Can this change be followed color by color, so that the spectrum at one temperature yields the spectrum at any other?

## 33.4 Berlin, 9 February 1893. The slow mirror

### Situation

<figure id="fig33-15" class="fig gallery">
<a href="img/helmholtz-gartenlaube-1891.jpg"><img src="img/helmholtz-gartenlaube-1891.jpg" alt="Hermann von Helmholtz. Engraved portrait in Die Gartenlaube, 1891. The engraver is not named, and the Wikimedia Commons page of the picture states no license." width="1000" height="1257"></a>
<figcaption><strong>Fig. 33.15.</strong> Hermann von Helmholtz. Engraved portrait in <em>Die Gartenlaube</em>, 1891. The engraver is not named, and the Wikimedia Commons page of the picture states no license. <a href="https://commons.wikimedia.org/wiki/File:Die_Gartenlaube_%281891%29_b_594.jpg">Wikimedia Commons</a></figcaption>
</figure>

On 9 February 1893 a paper was laid before the physical-mathematical class of the Berlin Academy. Its title was “Eine neue Beziehung der Strahlung schwarzer Körper zum zweiten Hauptsatz der Wärmetheorie” (A new relation of the radiation of black bodies to the second law of the theory of heat). Its author was Dr. Willy Wien in Charlottenburg, and von Helmholtz presented it.[^334-1] The number of the *Sitzungsberichte* that holds it was issued on 16 February.[^334-2]

The paper starts from what Boltzmann had done nine years before. Boltzmann had shown, on a process that Bartoli had devised, that the second law requires a pressure of radiation on a surface; the electromagnetic theory of light gives such a pressure; and from the relation Boltzmann had derived Stefan's fourth-power law for black bodies (§33.3). Wien then states the task of the new paper: “Diese Schlüsse sind noch einer Vervollständigung fähig, wenn man sich nicht auf die Betrachtung der Gesammtstrahlung beschränkt, sondern die Strahlung nach ihren Wellenlängen zerlegt denkt.” In this book's translation: these conclusions can still be completed if one does not restrict oneself to the total radiation but thinks of the radiation as resolved into its wavelengths.[^334-3]

The gap was large. Kirchhoff's argument of 1860 shows that the radiation in a closed space of one temperature depends on the wavelength and the temperature, and on nothing that belongs to the walls (§33.1). That is a function of two variables about which the argument says nothing further. The fourth power (33.121) fixes one number that this function yields at each temperature: its integral. The conjecture that Boltzmann took up in 1884, that each kind of ray keeps a fixed share of the total, does not hold (§33.3); and measured spectra move toward short waves when a body grows hotter.

Wien was 29 years old. A recollection written in 1927 and printed in 1930 gives the path to this paper. Wien was born on 13 January 1864 at Gaffken near Fischhausen in East Prussia, the only child of a farming family.[^334-4] An injury of the spine from childhood grew worse until the father could be moved only in a wheelchair, and the mother ran much of the farm. In 1879 the director of the school at Rastenburg advised that the boy leave and become a farmer. The parents held that the son must still complete the school; they took Wien out and had teachers of the school give private lessons to close the gaps. Wien then entered a school in Königsberg, went to Göttingen in 1882, left before the end of the semester, and learned farming on a neighboring estate. Then came Berlin, mathematics and physics, and from the winter of 1883–84 the laboratory of Helmholtz. The doctorate of 1886 was on the diffraction of light at sharp edges.[^334-5]

At Easter 1886 a fire burned buildings of the family estate of Drachenstein, and Wien stayed to help rebuild. The choice of a career stayed open for years. The risk, as the recollection puts it, was that with the farm given up for good and no success in science, Wien's life could easily be a failed one. In 1889 a drought destroyed the harvest, and in spring 1890 the estate was sold.[^334-6] In the same spring of 1890 Wien became Helmholtz's assistant at the Physikalisch-Technische Reichsanstalt, the imperial institute for physics and technology in Charlottenburg. The first task there was work on a new unit of light, for which Wien heated a sheet of platinum and measured its temperature with a thermocouple. Then followed measurements of high temperatures with Ludwig Holborn, published from 1892.[^334-7] At the time of the paper of February 1893, the measurement of hot bodies was part of Wien's daily work.

According to the recollection of 1927, thirty-four years after the event, Helmholtz did not accept the paper at once. Helmholtz had held that radiation could no longer be treated by thermodynamics, hesitated, and then told Wien of being convinced that the argument was right.[^334-8] No document of 1893 about this was found.

The argument needs a process that changes the radiation in a cavity without any hot body. Wien's process is a slow piston that reflects. A wave reflected by a moving surface returns with another wavelength, as the pitch of a horn changes when it approaches. The piston does work against the pressure of the radiation and so changes its energy. Wavelength and energy change together, by amounts that can be computed. If the result is again black radiation, its spectrum at the new temperature follows from the spectrum at the old one.

> **Question.** If the spectrum of cavity radiation is known at one temperature, is it known at all temperatures?

### Work

<figure id="fig33-16" class="fig gallery">
<a href="img/university-berlin-1890s.jpg"><img src="img/university-berlin-1890s.jpg" alt="The University of Berlin, Unter den Linden. Photochrom of about 1890 to 1900. The photographer is not named; the Library of Congress reports no known restrictions, which is not an explicit mark of the public domain." width="1006" height="741"></a>
<figcaption><strong>Fig. 33.16.</strong> The University of Berlin, Unter den Linden. Photochrom of about 1890 to 1900. The photographer is not named; the Library of Congress reports no known restrictions, which is not an explicit mark of the public domain. <a href="https://www.loc.gov/pictures/item/2002713618/">Library of Congress</a></figcaption>
</figure>

#### 1. The result

The answer is yes. There is a function $g$ of one variable such that the energy density of cavity radiation per unit frequency is

$$
\begin{gathered}
u_\nu(\nu,T)=\nu^3\,g\!\left(\frac{\nu}{T}\right),\\
\text{the same as}\\
u_\lambda(\lambda,T)=T^5\,\psi(\lambda T).
\end{gathered}\tag{33.181}
$$

Here $u_\nu\,d\nu$ is the energy in unit volume between the frequencies $\nu$ and $\nu+d\nu$, $u_\lambda\,d\lambda$ is the same energy counted by wavelength, $T$ is the absolute temperature, and $g$ and $\psi$ are functions that this argument does not determine. This is the displacement law. It rests on the pressure and the fourth power (33.121), on a mirror that moves slowly against the speed of light, on walls that mix the directions of the rays many times during the motion, and on the statement that the slow change leaves the radiation black.

The paper of 1893 prints neither of the two forms. It prints a sentence and a rule of construction, given below.

#### 2. Wien's argument of 1893

<figure id="fig33-17" class="fig gallery">
<a href="img/sitzber-1893-p62-wien-law.jpg"><img src="img/sitzber-1893-p62-wien-law.jpg" alt="Page 62 of the Berlin Sitzungsberichte, 1893: the sentence in spaced print and the rule with the fifth power." width="995" height="1500"></a>
<figcaption><strong>Fig. 33.17.</strong> Page 62 of the Berlin <em>Sitzungsberichte</em>, 1893: the sentence in spaced print and the rule with the fifth power. <a href="https://archive.org/details/sitzungsberichte1893deut/page/n81">Internet Archive</a></figcaption>
</figure>

Wien names the premises at the start: the electromagnetic theory of light, according to which a ray presses in its direction with a force fixed by its energy; perfectly black and perfectly reflecting bodies, the latter also such that they scatter; the second law also for radiation; and Doppler's principle for light.[^334-9]

The apparatus is a thought experiment. A cylinder of unit cross-section holds two pistons, $B$ and $C$, each with a shutter. One end is a black body $A$ at the temperature $\vartheta_1$, the other a black body $D$ at a higher temperature $\vartheta_2$. The pistons, the shutters and the side walls throw back all radiation and scatter it, so that no direction is preferred. The space between $B$ and $C$ is space 2; space 3 lies between $C$ and $D$.[^334-10]

With the shutter of $B$ open and that of $C$ closed, space 2 fills with radiation from $A$ and space 3 with radiation from $D$. Close $B$. Push $B$ toward $C$ with a speed $v$ infinitely small against the speed of light $c$, until the energy density in space 2 equals that in space 3. Then, says the paper, “kann dann aus dem zweiten Hauptsatz schliessen, dass die Energievertheilung im Spectrum der Strahlen in beiden Räumen ebenfalls die gleiche ist”: one can conclude from the second law that the spectral distribution in the two spaces is the same too.[^334-11]

The proof runs by contradiction. Suppose some wavelength carried more energy in space 3 than in space 2. Put before the shutter of $C$ a thin transparent plate that passes this wavelength preferentially and reflects the others preferentially, and open the shutter. More energy goes from 3 to 2 than back, and space 2 becomes denser than space 3. Close the shutter, remove the plate, and let $C$ move under the excess pressure until the densities are equal again; this yields an amount of work $Q$. Then the pistons are taken back to their places. Wien concludes that the start is restored and that $Q$ has been gained from heat without any other change that could compensate it. The second law forbids this.[^334-12]

The consequence turns a question about heat into a question about mechanics. The radiation of the hotter body $D$ has the same spectrum as the compressed radiation of the colder body $A$. Whoever knows what the piston did to the spectrum of $A$ knows the spectrum of $D$.

**The piston.** For one reflection of a ray that strikes the piston head-on, the period of oscillation $T$ changes to $T'=(c-2v)T/c$, and so the wavelength $\lambda$ changes to

$$\lambda'=\frac{c-2v}{c}\,\lambda .\tag{33.182}$$

(In this one display of the print, $T$ is a period and not a temperature.) For oblique rays the normal component alone counts. Wien then follows Boltzmann: in a cube one may put one third of all the energy into rays normal to the piston, one third into each of the two other directions; and the walls at rest scatter the radiation and restore the even distribution at once.[^334-13]

Let $\varphi(\lambda)$ be the density of energy per unit wavelength before the motion. After one reflection the two thirds that did not meet the piston are unchanged, and the third that did is shortened by a small length $h$. The new curve is, to first order in $h$,[^334-14]

$$f_1(\lambda)=\tfrac23\,\varphi(\lambda)+\tfrac13\,\varphi(\lambda+h)=\varphi\!\left(\lambda+\frac h3\right).\tag{33.183}$$

After $n$ reflections the paper writes $\varphi(\lambda+nh/3)$, valid if $nh$ is small against $\lambda$. Let $a-x$ be the distance between the pistons, which shrinks by $dx$. A ray normal to the piston then meets it

$$n=\frac{dx}{2(a-x)}\cdot\frac cv\tag{33.184}$$

times, and Wien requires $n$ to be large against 1 while $dx$ is small against $2(a-x)$. Multiplying the factor of (33.182) $n$ times and letting $c/v$ grow gives the total shortening; averaged with the factor one third it is[^334-15]

$$d\lambda=-\frac{dx}{3(a-x)}\,\lambda,\qquad \lambda=\sqrt[3]{\frac{a-x}{a}}\;\lambda_0 .\tag{33.185}$$

**The energy.** The piston is pressed by one third of the energy density, $\psi/3$. The work of the piston goes into the radiation, so $d\psi=\tfrac43\psi\,dx/(a-x)$, and

$$
\begin{gathered}
\psi=\left(\frac{a}{a-x}\right)^{4/3}\psi_0,\\
\text{hence}\quad\frac{\psi}{\psi_0}=\frac{\lambda_0^4}{\lambda^4}.
\end{gathered}\tag{33.186}
$$

(Here $\psi$ is Wien's letter for the total density, not the function of (33.181).) By Stefan and Boltzmann, $\psi/\psi_0=\vartheta^4/\vartheta_0^4$. Comparing the two,[^334-16]

$$\vartheta\lambda=\vartheta_0\lambda_0 .\tag{33.187}$$

The paper puts the result in spaced print: “Im normalen Emissionsspectrum eines schwarzen Körpers verschiebt sich mit veränderter Temperatur jede Wellenlänge so, dass das Product aus Temperatur und Wellenlänge constant bleibt.” In this book's translation: in the normal emission spectrum of a black body every wavelength shifts, when the temperature changes, so that the product of temperature and wavelength stays constant.[^334-17]

Then comes the rule for the whole curve. A strip of width $d\lambda_0$ moves to $\lambda$ and takes the width $d\lambda=(\vartheta_0/\vartheta)\,d\lambda_0$, so that with unchanged content its height would rise by the factor $\vartheta/\vartheta_0$. In addition, the paper says, each ordinate changes by Stefan's law as $\vartheta^4/\vartheta_0^4$. So[^334-18]

$$\varphi=\varphi_0\,\frac{\vartheta^5}{\vartheta_0^5}.\tag{33.188}$$

“Auf diese Weise erhält man alle Punkte der neuen Energiecurve” (in this way one obtains all points of the new energy curve, in this book's translation). Sentence and rule together say what (33.181) says in wavelength: the point $(\lambda_0,\varphi_0)$ of one curve goes to the point $(\lambda_0\vartheta_0/\vartheta,\ \varphi_0\vartheta^5/\vartheta_0^5)$ of the other. The paper adds that the result agrees with the displacement of the maximum that H. F. Weber had derived from a radiation law of Weber's own.[^334-19]

#### 3. What the argument of 1893 leaves open

The paper reaches the right curve. Seven places in it need more than it gives.

First, the filter. A plate that prefers one band is assumed to exist. The paper also states that $Q$ is gained from heat and that nothing else changes, without writing out the account for the two bodies $A$ and $D$. Written out, it holds; the account is this book's. The pressure $u/3$ does not depend on the spectrum. Let $C$ go back with its shutter open. This costs no work, because the pressures on its two sides are equal, and $D$ keeps both spaces at its density. Then close the shutter of $C$ again. So the return stroke of $B$ gives back the work of the forward stroke, and space 2 ends with the density that it had at the start. The body $A$, which fills space 2 at the start and at the end, has given and taken equal amounts of energy. The energy of $Q$ has then come from $D$ alone.

Second, the cube. One third of the energy normal to the piston and two thirds parallel to it is a mean value put in place of all directions. Thiesen wrote in 1900 that this simplification is “hier nicht ohne weiteres zulässige”, not admissible here without more (this book's translation).[^334-20]

Third, the order of the limits. The number (33.184) is a ratio of two small quantities, $dx/(a-x)$ and $v/c$. The paper requires it to be large. Thiesen's footnote continues that the inaccuracy of the three directions is, as it seems to Thiesen, compensated by a peculiar consideration which assumes, without closer reason, that a quantity which as the ratio of two independent infinitesimals must stay undetermined is to be taken as infinitely large. The gap is closed by stating which quantity goes to zero first.[^334-20]

Fourth, the linear step (33.183) holds for $nh$ small against $\lambda$; a finite change needs the integration that leads to (33.185).

Fifth, a slip of sign. The paper defines $h$ as a shortening, so $h$ is positive. On page 60 it sets the wavelength after $n$ reflections to $\lambda+nh$ and finds $nh=-\lambda\,dx/(a-x)$, which makes $nh$ negative. Put into $\varphi(\lambda+nh/3)$, this moves every feature of the curve to longer waves, the wrong way. The next sentence of the paper states the right direction: every value of $\lambda$ becomes smaller when $x$ grows. The result (33.185) is right.[^334-15]

Sixth, the factor $\vartheta^4$. Stefan's law is a law for the total. The paper applies it to “jedes $\varphi$”, each ordinate, without showing why each band gains in the same ratio.[^334-18]

Seventh, a misprint: the footnote on Boltzmann's papers of 1884 gives volume 32 of the *Annalen*; the volume is 22.[^334-3]

#### 4. The modern proof: one reflection

<figure id="fig33-18" class="fig drawn">
<a href="fig/receding-mirror.svg"><img src="fig/receding-mirror.svg" alt="A ray strikes a mirror at the angle theta to the normal and leaves at the angle theta prime, while the mirror recedes with the speed v." width="600" height="550"></a>
<figcaption><strong>Fig. 33.18.</strong> Modern reconstruction, the geometry of (33.189). The ray from a receding mirror has a lower frequency. The angles are not to scale. </figcaption>
</figure>

The proof that follows is modern. It uses these premises.

1. A cavity of volume $V$ is closed by walls that absorb nothing and exchange no heat. One wall is a plane mirror of area $A$ that moves along its normal with the speed $v$. The other walls are at rest and scatter the light in all directions.
2. The radiation moves with the speed $c$. At the moving mirror the field obeys one condition at all points and times, so that the phases of the incoming and the reflected wave agree on the mirror.
3. A wave packet of energy $E$ carries the momentum $E/c$ in its direction of travel (Maxwell's theory).
4. The wavelength is small against the size of the cavity, so that one may follow rays. This is a sufficient condition; subsection 8 treats long waves in a cube.
5. The walls change the directions so fast, compared with the motion of the mirror, that at every moment the radiation is isotropic.
6. The volumes $V_0$ before and $V_1$ after are fixed and finite, the walls are fixed, and then $v/c\to0$.

One convention for signs: $v>0$ means that the mirror recedes and the cavity grows. For a compression $v$ is negative and all formulas stand.

Let the mirror be the plane $x=vt$. A plane wave of frequency $\nu$ whose direction makes the angle $\theta$ with the $x$ axis strikes it and leaves with the frequency $\nu'$ at the angle $\theta'$ to the backward direction. The phases are $\nu\,(t-(x\cos\theta+y\sin\theta)/c)$ and $\nu'\,(t-(-x\cos\theta'+y\sin\theta')/c)$. They agree on $x=vt$ for all $t$ and $y$. With $\beta=v/c$ this gives two equations,

$$
\begin{gathered}
\nu\,(1-\beta\cos\theta)=\nu'\,(1+\beta\cos\theta'),\\
\nu\sin\theta=\nu'\sin\theta' .
\end{gathered}\tag{33.189}
$$

Put $\alpha=\nu'/\nu$. The first equation gives $\alpha\cos\theta'=(1-\alpha-\beta\cos\theta)/\beta$, the second $\alpha\sin\theta'=\sin\theta$. Square both and add. The result is $(1-\alpha)\,[\alpha(1-\beta^2)-(1-2\beta\cos\theta+\beta^2)]=0$. The root $\alpha=1$ is the incoming wave itself. The other is

$$\frac{\nu'}{\nu}=\frac{1-2\beta\cos\theta+\beta^2}{1-\beta^2}=1-2\beta\cos\theta+O(\beta^2).\tag{33.190}$$

A ray reaches the receding mirror if $\cos\theta>\beta$. For a head-on ray the exact factor is $(c-v)/(c+v)$ for the frequency. For Wien's compressing piston the exact factor of the wavelength is $(c-v)/(c+v)$ with $v$ the speed of approach, and (33.182) differs from it by $2(v/c)^2/(1+v/c)$, an error of second order for one reflection.

#### 5. The energy of one packet

A packet of energy $E$ strikes the mirror and leaves with energy $E'$. The momentum normal to the mirror changes from $E\cos\theta/c$ to $-E'\cos\theta'/c$. The mirror receives the difference, $(E\cos\theta+E'\cos\theta')/c$, and moves on with its speed $v$, held by whatever drives it. The work done on the mirror is this momentum times $v$, and it is taken from the packet:

$$
\begin{gathered}
E-E'=\beta\,(E\cos\theta+E'\cos\theta'),\\
\text{so}\quad E\,(1-\beta\cos\theta)=E'\,(1+\beta\cos\theta').
\end{gathered}\tag{33.191}
$$

This is the relation that the frequencies obey. Therefore

$$
\begin{gathered}
\frac{E'}{\nu'}=\frac{E}{\nu}\\
\text{exactly, at every angle and speed.}
\end{gathered}\tag{33.192}
$$

The momentum along the mirror is unchanged, since $E\sin\theta=E'\sin\theta'$ by (33.192) and the second phase equation; the mirror needs no force along its own surface. Equation (33.192) is the statement that carries the whole proof. It concerns a packet, whose energy is counted once; the intensity of a steady beam, which also counts how close the packets follow one another, changes by a different factor.

#### 6. All rays together

**One ray first.** In a box of length $L$ with the moving mirror as one end and reflecting walls all round, a ray at the angle $\theta$ meets the mirror $c\cos\theta/2L$ times in unit time. With the shift $-2(v/c)\cos\theta$ of each meeting,

$$\frac{\dot\nu}{\nu}=-\frac{c\cos\theta}{2L}\cdot\frac{2v\cos\theta}{c}=-\frac vL\cos^2\theta .\tag{33.193}$$

The mean of $\cos^2\theta$ over all directions is $\int_0^1\mu^2\,d\mu=1/3$, with $\mu=\cos\theta$. Wien's three directions give the same number: one third of the rays with $\cos^2\theta=1$ and two thirds with 0.

A mean is not enough. If every ray keeps its own angle, rays at different angles are shifted by different amounts, and the spectrum is smeared. With smooth walls the angle also changes during a long motion: in a box with smooth walls whose length is doubled, a ray that starts at the angle $\theta$ ends with $\nu_1/\nu_0=\sqrt{1-\tfrac34\cos^2\theta}$, from 1/2 for a head-on ray to 1 for a grazing one. The slower the mirror, the closer this formula holds; the spread does not shrink.

Scattering walls remove the spread. Let each flight after a scattering have a direction independent of the earlier ones (a sufficient model). A ray that meets the mirror has a direction weighted by $\cos\theta$, with mean $\cos\theta=2/3$, so the mean shift at one meeting is $-\tfrac43 v/c$; a ray meets the mirror $cA/4V$ times in unit time. The product is $-Av/3V$. The number of meetings during a fixed change of volume grows as $c/v$, while the square of one shift falls as $(v/c)^2$. For independent shifts the variances add, and the variance of $\ln\nu$ between rays is of the order $v/c$. As $v/c\to0$ every ray receives the same shift:

$$\frac{\dot\nu}{\nu}=-\frac13\,\frac{\dot V}{V},\qquad \nu\,V^{1/3}=\text{constant}.\tag{33.194}$$

This book followed 4000 rays numerically in a box with one moving mirror and five scattering walls until the length had doubled. At $v/c=0.01$ the mean of $\ln(\nu_1/\nu_0)$ was $-0.227$ and at $v/c=0.001$ it was $-0.231$, against the limit $-\tfrac13\ln2=-0.231$. The spread fell from 0.052 to 0.016, a factor of 3.2, near $\sqrt{10}$. With smooth walls the spread was 0.18 at both speeds.

In one dimension, with no angles at all, the exact factor of each reflection can be multiplied out. A ray leaves the fixed wall when the length is $L_0$, and its meetings with the mirror are counted while the length is at most $2L_0$. At $v/c=0.01$ there are 35 of them and the frequency ratio is 0.4966; at 0.001 there are 347 and the ratio is 0.49957; at 0.0001 there are 3466 and the ratio is 0.49997. The limit is 1/2.

**The band.** The rays that had frequencies between $\nu$ and $\nu+d\nu$ in the volume $V_0$ have, in $V_1$, frequencies between $k\nu$ and $k(\nu+d\nu)$, with $k=(V_0/V_1)^{1/3}$. Each keeps $E/\nu$. So their total energy divided by the frequency is unchanged, $V_1u'(k\nu)\,k\,d\nu/(k\nu)=V_0u(\nu)\,d\nu/\nu$, where $u$ and $u'$ are the densities per unit frequency before and after. Since $V_0/V_1=k^3$,

$$
\begin{gathered}
u'(k\nu)=k^3\,u(\nu),\\
\text{that is}\quad\frac{u'(\nu')}{\nu'^3}=\frac{u(\nu)}{\nu^3}.
\end{gathered}\tag{33.195}
$$

This holds for any isotropic spectrum $u$, black or not. It uses mechanics and the momentum of light, and no law of heat.

#### 7. The same result from a balance equation

The count can be made without following any ray; this is a second proof of (33.195) and it holds for a cavity of any shape. Isotropy means that the energy per unit volume and frequency in the directions between $\mu$ and $\mu+d\mu$ is $u_\nu\,d\mu/2$. In unit time the volume $A(c\mu-v)$ of rays with $\mu>\beta$ reaches the receding mirror. A ray that leaves with the frequency $\nu$ arrived with $\nu/\alpha$, where $\alpha$ is (33.190) at $\cos\theta=\mu$. Its energy is multiplied by $\alpha$ and the width of its band too, so the two factors cancel. The energy per unit frequency in the cavity therefore obeys

$$\frac{\partial\,(Vu_\nu)}{\partial t}=A\int_\beta^1(c\mu-v)\,\bigl[u_\nu(\nu/\alpha)-u_\nu(\nu)\bigr]\frac{d\mu}{2}.\tag{33.196}$$

Let $u_\nu$ be twice differentiable in $\nu$. Then $u_\nu(\nu/\alpha)-u_\nu(\nu)=2\beta\mu\,\nu\,\partial u_\nu/\partial\nu+O(\beta^2)$. The leading integral is $\int_0^1c\mu\cdot 2\beta\mu\,d\mu/2=v/3$, and $Av=\dot V$. So, up to terms of relative order $v/c$,

$$\frac{\partial\,(Vu_\nu)}{\partial t}=\frac{\dot V}{3}\,\nu\,\frac{\partial u_\nu}{\partial\nu}.\tag{33.197}$$

Follow a point that moves on the frequency axis with $\nu V^{1/3}$ constant, so that $\dot\nu=-\nu\dot V/3V$. Along it,

$$\frac{du_\nu}{dt}=\frac{\partial u_\nu}{\partial t}+\dot\nu\,\frac{\partial u_\nu}{\partial\nu}=-\frac{\dot V}{V}\,u_\nu .\tag{33.198}$$

So $Vu_\nu$ is constant along the path, and with $V\nu^3$ constant also $u_\nu/\nu^3$, which is (33.195). The neglected term of second order contains $\partial^2u_\nu/\partial\nu^2$. It smears the spectrum; it is the spread of subsection 6 seen from another side. This book solved the equation with the exact factor (33.190) for two arbitrary spectra and a volume grown eight times. The largest difference from (33.195), relative to the largest value of the spectrum, was about 4% at $v/c=0.01$, 0.5% at 0.001 and 0.05% at 0.0001.

Integrate (33.197) over all frequencies, with $\nu u_\nu\to0$ at both ends. The right side is $-(\dot V/3)\,u$. So the total energy $U=uV$ falls by $p\,\dot V$ with $p=u/3$, as it must. From $dU=-(U/3V)\,dV$,

$$U\,V^{1/3}=\text{constant}.\tag{33.199}$$

#### 8. A check with standing waves

A second route avoids rays and so also holds for long waves, for a cube with mirror walls whose edge $L$ is changed slowly, all three sides alike. Its electromagnetic vibrations are standing waves with the frequencies $\nu=(c/2L)\sqrt{n_1^2+n_2^2+n_3^2}$, the $n_i$ being whole numbers. All change as $1/L=V^{-1/3}$, so (33.194) holds for each with no mixing and no spread. Each vibration is a harmonic oscillator with a slowly changing angular frequency $\omega$. Its energy $E$ changes only because $\omega$ changes, $dE/dt=\omega\dot\omega q^2$, where $q$ is the coordinate. If $\dot\omega$ is small against $\omega^2$, average over one period, during which the mean of $\omega^2q^2$ is $E$: the result is $dE/E=d\omega/\omega$. So $E/\nu$ is constant to leading order, the counterpart of (33.192).

#### 9. Black before and after

Up to here nothing says that the compressed or expanded radiation is black radiation of some temperature. The following argument is this book's arrangement of a modern one, and it replaces the cylinder with two bodies. Its premises: a speck of black matter with negligible heat capacity absorbs and emits at all frequencies; put into a cavity, it turns whatever radiation is there into black radiation of the same energy, and black radiation of a given energy and volume is one definite state (33.1), (33.121); a mirror that moves slowly with the speck inside leaves the radiation black at each moment; and a change that happens by itself cannot be completely undone without leaving another change behind (the second law).

Start with black radiation of temperature $T_0$ in the volume $V_0$, the speck inside. Take the speck out. Move the mirror slowly to $V_1$; the energy becomes $U_1=U_0(V_0/V_1)^{1/3}$ by (33.199). Now put the speck in. Suppose the radiation were not black. Then the speck would change it, at fixed energy, into black radiation at $(U_1,V_1)$. Leave the speck inside and move the mirror slowly back. The radiation stays in equilibrium with the speck, its pressure is $u/3$, and so (33.199) holds again: at $V_0$ the energy is $U_0$, and the radiation, black, is the radiation of the start. The work taken on the way out equals the work returned. No heat has passed. Every body is as before, so the change made by the speck has been completely undone, which the second law excludes. Therefore the speck changes nothing: the slowly changed radiation is black already.

The argument shows also why the premise on the speck matters. Without any absorbing matter, a cavity can hold a spectrum of any shape for ever, and (33.195) carries that shape along.

#### 10. The temperature, and the law

<figure id="fig33-19" class="fig drawn">
<a href="fig/scaled-curve.svg"><img src="fig/scaled-curve.svg" alt="One curve of arbitrary shape, scaled to the temperatures T0, 1.2 T0 and 1.4 T0. The peaks move to shorter wavelengths and rise, along one dash-dot line." width="600" height="625"></a>
<figcaption><strong>Fig. 33.19.</strong> Modern reconstruction of (33.201), per unit wavelength. The shape is arbitrary and is not a law of radiation: the theorem fixes only how one curve follows from another. Wavelength times T is constant at the peak, and the height goes as the fifth power of T. </figcaption>
</figure>

Let black radiation at $T_0$ in $V_0$ become black radiation at $T_1$ in $V_1$. With $U=\bar aT^4V$ from (33.121), equation (33.199) reads $T^4V^{4/3}=$ constant, so

$$T_1\,V_1^{1/3}=T_0\,V_0^{1/3},\qquad T_1=kT_0 .\tag{33.200}$$

The same follows from the constant entropy $S=\tfrac43\bar aT^3V$ of a reversible change without heat. Now (33.195) reads $u_\nu(k\nu,kT_0)=k^3u_\nu(\nu,T_0)$, and $k$ can be any positive number, by a compression or an expansion. Choose one fixed temperature $T_*$ and set $g(x)=u_\nu(xT_*,T_*)/(xT_*)^3$. With $k=T/T_*$ the relation gives $u_\nu(\nu,T)=\nu^3g(\nu/T)$. That is (33.181).

In wavelength, $u_\lambda\,|d\lambda|=u_\nu\,|d\nu|$ and $\nu=c/\lambda$ give $u_\lambda=(c/\lambda^2)\,u_\nu$, hence

$$
\begin{gathered}
u_\lambda=\frac{c^4}{\lambda^5}\,g\!\left(\frac{c}{\lambda T}\right)=T^5\,\psi(\lambda T),\\
\psi(y)=\frac{c^4}{y^5}\,g\!\left(\frac cy\right).
\end{gathered}\tag{33.201}
$$

If $\psi$ has a greatest value at one point $y=A$, then the maximum of $u_\lambda$ at the temperature $T$ lies at the wavelength $\lambda_m$ with

$$\lambda_m\,T=A .\tag{33.202}$$

The second law adds one restriction on the shape. Join two cavities of temperatures $T_1<T_2$ through a filter that passes the band at $\nu$ alone (the ideal filter of (33.1)). If $u_\nu(\nu,T_1)$ were larger than $u_\nu(\nu,T_2)$, energy would pass from the colder cavity to the hotter one with no other change. So $u_\nu$ does not fall when $T$ rises: $g(x)$ does not rise with $x$, and $y^5\psi(y)$ does not fall with $y$. Wien drew this conclusion in 1894: the curves of different temperatures “einander nie schneiden dürfen”, may never cross one another (this book's translation).[^334-21]

The existence of a maximum is a further property of $\psi$, not a consequence of the premises. The function $\psi(y)=(1+y)^{-5}$ meets (33.181) and the restriction, gives a finite total, and falls at every wavelength. The maximum is known from measurement (§33.6). The total is $u=\int_0^\infty\nu^3g(\nu/T)\,d\nu=T^4\int_0^\infty x^3g(x)\,dx$. So, if the integral is finite, the fourth power reappears, and $\bar a=\int_0^\infty x^3g(x)\,dx$.

For a cavity grown slowly to eight times its volume, $k=1/2$. The temperature halves, each wavelength doubles, the density falls to 1/16 and the total energy to one half; the curve $u_\lambda$ at the doubled wavelength has 1/32 of its old height. One measured curve at one temperature gives, by this rule, the curves at all temperatures.

### Consequence

The law reduces a function of two variables to a function of one. Kirchhoff's argument had shown that $u_\nu$ depends on $\nu$ and $T$ alone; the pressure of Maxwell's theory had given the integral over $\nu$; the slow mirror gives the way the whole curve moves. These are three results with three sets of premises, and each needs the one before.

Wien returned to the matter in 1894 in a long paper on the temperature and entropy of radiation. It gives a second derivation that uses no mean over directions: a small source sits at the center of a large mirror that is part of a sphere, so that all rays strike it head-on. The argument holds for a source small against the radius. The paper states the result in italics: “Sobald die Energievertheilung im Spectrum eines schwarzen Körpers bei einer Temperatur bekannt ist, lässt sie sich für jede andere ableiten.” In this book's translation: as soon as the energy distribution in the spectrum of a black body is known at one temperature, it can be derived for every other.[^334-22]

The name by which the law is known came later. The earliest use found in the prints read for this chapter is in a paper of O. Lummer and E. Pringsheim of 3 February 1899, who speak of Wien's “Verschiebungsgesetz”.[^334-23] The earliest print found of the short form is of 1900, where M. Thiesen wrote that Wien's law of 1893, joined to Boltzmann's, leads to the expression $E=T^5\psi[\lambda T]$, where $\psi$ is the sign of a function still unknown, and added in a footnote: “Die hier gegebene Formulierung des Gesetzes fehlt bei Wien” (the formulation given here is absent in Wien, in this book's translation). Thiesen also held that Wien's derivation was not free of objection, and wrote that the doubts could easily be removed by another formulation, given further on.[^334-24]

The premises used above do not fix $g$. Take any positive function $g$ that does not rise and for which $\int x^3g\,dx$ is finite. Then $u_\nu=\nu^3g(\nu/T)$ has a fourth power for its total, and changes under a slow mirror into the spectrum of the new temperature. No premise of subsections 4 to 10 selects one such $g$. To compute $g$ something must be added: a property of matter, a measurement, or a further principle.

In June 1896 Wien signed in Charlottenburg a second paper on the same curve. What did it add to the two laws?

## 33.5 Hannover and Charlottenburg, May and June 1896. One formula, two ways

### Situation

Friedrich Paschen dated at Hannover, May 1896, the first part of a long paper on the spectra of solid bodies. The paper ends with an addition headed June 1896, and the closing lines of that addition, just above the date of May, report an exchange. Paschen had found that a formula with a falling power and an exponential fitted the blacker bodies well, and writes: “Hr. W. Wien, dem ich dies mittheilte, schrieb mir, dass er genau das gleiche Gesetz mit dem Werthe a = 5 aus einigen Annahmen über die Erregung der Schwingungen für den absolut schwarzen Körper schon früher abgeleitet habe, und dass er seine Ableitung nunmehr publiciren wolle.” In this book's translation: Mr. W. Wien, to whom I told this, wrote to me that he had already derived exactly the same law with a = 5, from some assumptions on the excitation of the vibrations, for the absolutely black body, and that he now intended to publish his derivation.[^335-1] Wien signed that derivation at Charlottenburg in June 1896.[^335-2]

Paschen was born at Schwerin on 22 January 1865, had studied at Strasbourg and Berlin, had been assistant to W. Hittorf at Münster and then to H. Kayser at the Technische Hochschule (technical university) in Hannover, and in 1895 had become extraordinary professor. In 1893 Paschen had built a sensitive galvanometer, the instrument on which the measurement of weak heat radiation depended.[^335-3]

The two authors came to the same curve from two sides. The two laws of thermodynamics, with the pressure of Maxwell's theory, leave one function of one variable free (33.181). Paschen measured radiating surfaces and looked for a formula that reproduced the numbers. Wien looked for assumptions about matter from which the function would follow. Neither had a black body to measure: Paschen's surfaces were platinum, lamp soot, iron oxide, copper oxide and graphite, and the first part of the paper reports iron oxide alone.[^335-4]

> **Question.** What must be added to the two laws to get a spectrum?

### Work

#### 1. The formula

The formula that both reached is

$$
\begin{gathered}
u_\lambda=\frac{C}{\lambda^5}\,e^{-c_2/\lambda T},\\
\text{the same as}\\
u_\nu=\frac{C}{c^4}\,\nu^3\,e^{-c_2\nu/cT}.
\end{gathered}\tag{33.241}
$$

Here $u_\lambda$ is the energy density per unit wavelength, $C$ and $c_2$ are positive constants, $c$ is the speed of light, and $T$ is the absolute temperature. It is the distribution law of 1896. Wien prints it for an intensity $\varphi_\lambda$; the constant of the intensity and the constant $C$ of the density differ by a factor that the paper does not fix. It is not the displacement law of 1893, which is a consequence of premises on radiation alone. This formula needs (33.181) and, in addition, an exponential form with a front factor free of the temperature,

$$u_\lambda=F(\lambda)\,e^{-f(\lambda)/T},\tag{33.242}$$

which Wien drew from two hypotheses about molecules and from Maxwell's law of speeds, written without its factor that depends on the temperature. It needs one more assumption, on the absorption of the gas (subsection 5). It is a model of its time and not a theorem. The second form of (33.241) follows from $u_\nu=(c/\nu^2)\,u_\lambda$. It has the shape $\nu^3g(\nu/T)$ with $g(x)=(C/c^4)\,e^{-c_2x/c}$.

#### 2. Paschen's way: a measured surface

<figure id="fig33-20" class="fig gallery">
<a href="img/annalen-1896-p492-paschen.jpg"><img src="img/annalen-1896-p492-paschen.jpg" alt="Page 492 of the Annalen, 1896: the end of an addition headed June, in which Paschen reports Wien’s letter; the date below it is Hannover, May 1896." width="919" height="1500"></a>
<figcaption><strong>Fig. 33.20.</strong> Page 492 of the <em>Annalen</em>, 1896: the end of an addition headed June, in which Paschen reports Wien’s letter; the date below it is Hannover, May 1896. <a href="https://archive.org/details/sim_annalen-der-physik_1896_58_3/page/n81">Internet Archive</a></figcaption>
</figure>

Paschen's radiator was a platinum strip heated by a steady current from a battery of accumulators, coated with the substance under study. A thermocouple between the two thin leaves of the strip gave the temperature, referred to the boiling and melting points of known substances. A spectrobolometer with a prism of fluorite spread the radiation into its wavelengths.[^335-5]

**The measurement.** The equation that turns a reading into a number is the following. The deflection of the galvanometer in the spectrum of the prism is multiplied by the factor that converts an interval of angle into an interval of wavelength, corrected for the reflections at the mirrors and the prism, and increased by the emission of the shutter at about 15 °C that closed the beam. The result $J$ is proportional to the emission per unit wavelength, in units fixed by the apparatus.[^335-5]

**The data.** Table V gives, for 47 curves of iron oxide from 390 to 1397 degrees absolute, the wavelength $\lambda_m$ of the maximum in μ (1 μ = 10⁻⁴ cm). The products $\lambda_mT$ recomputed from the printed columns run from 2512 to 2801; the mean of the five coldest curves is 2533 and that of the five hottest 2755, a rise of 8.7%. Table VI gives the heights $J_m$ of the maxima, from 0.167 at 390 degrees to 214.1 at 1397.[^335-6]

**The inference.** Paschen writes that $\lambda_m$ times the absolute temperature was nearly constant but not strictly, and fits $\lambda_mT^\beta=c$ with $\beta=0.9500$ and $c=1866.5$. For the heights Paschen fits $J_m=c'T^\alpha$ with $\alpha=5.6577$.[^335-7] This book's least-squares slope of $\ln J_m$ against $\ln T$ from Table VI is 5.655. For a black body (33.181) requires the height to grow as $T^5$. For iron oxide $J_mT^{-5}$ grows by a factor 2.17 over the range.

**The uncertainty.** Paschen states a temperature error of less than 5 degrees up to 800 °C and less than 10 degrees at 1100 °C, and none for $\lambda_m$.[^335-5] Two curves at 801 degrees absolute gave 3.188 and 3.223 μ, a difference of 1.1%.[^335-6]

**The formula.** The addition of June joins the fits into one expression with $\lambda T^\beta$ in the exponent and a number $\alpha$ that depends on the body. For iron oxide the best $\alpha$ is 5.609, the mean of 5.560 from the shapes of the curves and 5.658 from the heights, with $c_1=213\,100$ and $c_2=10\,470$. With $\beta=1$, which the paper says the observations of iron oxide already come near and which follows for an absolutely black body from Wien's theory, the expression takes the simpler form $J=c_1\lambda^{-\alpha}e^{-c_2/(\lambda T)}$. A footnote says that the constant $c_2$ would then have to be $2600\times5.61=1460$; the product is 14586, so a digit is missing in the print.[^335-8]

The form has a property that a fit can be tested by. Its maximum is at $\lambda_m T=c_2/\alpha$, and there

$$\frac{J}{J_m}=\left(\frac{\lambda_m}{\lambda}\,e^{(\lambda-\lambda_m)/\lambda}\right)^{\alpha},\tag{33.243}$$

so that all curves of one body, measured in units of their own maximum, have one shape.[^335-9]

#### 3. Wien's way: hypotheses on molecules

<figure id="fig33-21" class="fig gallery">
<a href="img/annalen-1896-p669-wien.jpg"><img src="img/annalen-1896-p669-wien.jpg" alt="Page 669: Wien names Paschen’s formula; signed Charlottenburg, June 1896." width="968" height="1500"></a>
<figcaption><strong>Fig. 33.21.</strong> Page 669: Wien names Paschen’s formula; signed Charlottenburg, June 1896. <a href="https://archive.org/details/sim_annalen-der-physik_1896_58_4/page/n82">Internet Archive</a></figcaption>
</figure>

Wien begins by saying what thermodynamics does not give. The way the radiation and its distribution change with temperature can be derived by thermodynamics, with the electromagnetic theory of light and without special hypotheses; the distribution itself has not been derived in this way. Black radiation is the state of thermal equilibrium and so of greatest entropy. If a process were known that changed wavelengths, without work and without absorption, in a known way that raised the entropy, the condition of greatest entropy would fix the distribution. No such process shows itself. “Es ist daher eine Bestimmung der Energievertheilung ohne Hypothesen nicht möglich.” (A determination of the energy distribution without hypotheses is therefore not possible, in this book's translation.)[^335-10]

Wien names two earlier attempts to build a complete law on assumptions, by E. v. Lommel in 1877 and by W. Michelson in 1887. Michelson, as Wien reports the assumptions, supposed that Maxwell's law of speeds holds also in solids, that the period of the vibration that a molecule excites is set by its speed, and that the intensity is the number of molecules of that period times unknown functions of temperature and speed. Wien takes over what Wien calls Michelson's happy idea, to use Maxwell's law, and uses the two laws of 1884 and 1893 to need fewer assumptions.[^335-11]

The radiator is taken to be a gas. This is permitted by Kirchhoff's result (§33.1): the radiation in a space whose walls have one temperature is black also if it comes from gases that absorb, to some degree, at all wavelengths. For a gas the kinetic theory gives the distribution of speeds. Wien writes the number of molecules with speed between $v$ and $v+dv$ as proportional to $v^2e^{-v^2/w^2}dv$, with $\tfrac32 w^2$ equal to the mean square of the speed, so that the absolute temperature is proportional to $w^2$. (The print writes $\alpha$ for $w$; here $v$ is a molecular speed.) This is Maxwell's law (22.20), $N\,(4/w^3\sqrt\pi)\,v^2e^{-v^2/w^2}dv$, without the factor before $v^2$.[^335-12]

Then comes the hypothesis. “Wir machen die Hypothese, dass jedes Molecül Schwingungen einer Wellenlänge aussendet, die nur von der Geschwindigkeit des bewegten Molecüls abhängt und deren Intensität eine Function dieser Geschwindigkeit ist.” In this book's translation: we make the hypothesis that every molecule sends out vibrations of one wavelength, which depends on the speed of the moving molecule alone, and whose intensity is a function of this speed. Wien gives a reason for the form: special assumptions on the emission are for the time being wholly arbitrary, so the safest course is to make the needed hypothesis as simple and general as possible.[^335-13]

The hypothesis has two parts. The paper says that electric charges of molecules can excite electromagnetic waves, and gives no mechanical or electrical ground for either part. The first, H1: a molecule emits one wavelength, fixed by its speed, $\lambda=\lambda(v)$. The second, H2: the intensity depends on that speed alone. Then $v$ is a function of $\lambda$, and the intensity between $\lambda$ and $\lambda+d\lambda$ is proportional to the number of molecules that emit these periods and to a function of $\lambda$. Wien writes

$$\varphi_\lambda=F(\lambda)\,e^{-f(\lambda)/\vartheta},\tag{33.244}$$

where $\varphi_\lambda$ is the intensity per unit wavelength, $F$ and $f$ are unknown functions, and $\vartheta$ is the absolute temperature.[^335-13]

Wien does not present the law as proved. The remaining hypotheses, the paper says before it starts, still leave uncertainty in the theoretical foundation; but the results can be compared with experience directly and widely, and experience will then decide whether the hypotheses are right.[^335-23]

#### 4. The last step: from the form to the formula

Wien fixes $f$ and $F$ with the two laws. By Boltzmann and by Wien's paper of 1893, the total grows as the fourth power of the temperature and each wavelength changes in inverse proportion to it. The paper concludes that $\lambda$ and $\vartheta$ can occur in the exponent only as the product $\lambda\vartheta$, so that $f(\lambda)/\vartheta=c/(\lambda\vartheta)$. (This $c$ is the constant of the exponent, $c_2$ here, not the speed of light.) Then the total $\int_0^\infty F(\lambda)e^{-c/\lambda\vartheta}d\lambda$ must be a constant times $\vartheta^4$. Wien expands $F$ in a series of powers of $1/\lambda$, integrates each term, which gives $a_n\,(\vartheta/c)^{n-1}\,\Gamma(n-1)$ for the term $a_n\lambda^{-n}$, and concludes that all coefficients vanish but the one with $n=5$. Hence[^335-14]

$$\varphi_\lambda=\frac{C}{\lambda^5}\,e^{-c/\lambda\vartheta}.\tag{33.245}$$

The step has two assumptions that the paper does not state: that $F$ has such a series, and that the integral may be taken term by term. For $n\le1$ the integrals diverge. Neither assumption is needed.

**Modern proof of the step.** Let $F(\lambda)>0$ and $f(\lambda)$ be any functions, and let

$$
\begin{gathered}
F(\lambda)\,e^{-f(\lambda)/T}=T^5\,\psi(\lambda T)\\
\text{for all }\lambda>0,\;T>0,
\end{gathered}\tag{33.246}
$$

with some function $\psi$. Put $y=\lambda T$, take logarithms, and collect the terms:

$$\ln F(\lambda)+5\ln\lambda-\frac{\lambda f(\lambda)}{y}=5\ln y+\ln\psi(y).\tag{33.247}$$

The right side does not contain $\lambda$. Take the difference of the equation at two values $y_1\ne y_2$: it gives $\lambda f(\lambda)\,(1/y_2-1/y_1)$ equal to a number free of $\lambda$. So $\lambda f(\lambda)$ is a constant, $c_2$. Then $\ln F+5\ln\lambda$ is, at fixed $y$, free of $\lambda$, hence a constant, $\ln C$. So

$$f(\lambda)=\frac{c_2}{\lambda},\qquad F(\lambda)=\frac{C}{\lambda^5}.\tag{33.248}$$

No smoothness is needed. This is exact: it shows that among all formulas of the exponential form (33.244), with $F$ free of the temperature, (33.241) is the one that obeys (33.181). The constant $c_2$ must be positive, for otherwise $\int_0^\infty u_\lambda\,d\lambda$ diverges at short waves.

The fourth power has no separate role in this proof, because (33.181) already contains it.

#### 5. What is proved and what is assumed

Three levels lie on top of one another. The first is what the two laws give with the pressure of light: (33.181), with $g$ free (§33.4). The second is the exponential form (33.244), with a front factor free of the temperature. It rests on H1, H2, Maxwell's law without the factor that depends on the temperature, and one more assumption: the spectrum of the cavity has the shape of the spectrum that the molecules emit. By (33.1) the black intensity is $E_\nu/A_\nu$, so the assumption holds if the gas absorbs the same fraction at all wavelengths and temperatures. This remark is this book's. The third is the combination, (33.241), which follows from the first two by the proof above. A doubt about H1, H2 or this assumption passes to the formula; the doubt does not pass to (33.181).

A further point concerns the factor that Wien's text drops. Maxwell's law (22.20) has the factor $w^{-3}$ before $v^2$, proportional to $T^{-3/2}$. With H1 and H2, the number of molecules per unit volume being fixed, that factor stays in front: (33.244) reads $T^{-3/2}F(\lambda)e^{-f(\lambda)/T}$. The same proof, with $T^{-3/2}$ kept, gives

$$u_\lambda=C\,\lambda^{-13/2}\,T^{-3/2}\,e^{-c_2/\lambda T}.\tag{33.249}$$

This also has the form $T^5\psi(\lambda T)$, and its total grows as $T^4$. Its maximum lies at $\lambda_mT=c_2/6.5$ and not at $c_2/5$. The two laws therefore do not decide between the exponents 5 and 13/2; the difference is made by the factor. To get $\lambda^{-5}$ one must add that the front factor does not depend on the temperature, which H1, H2 and the normalized law do not give. This observation is this book's.

A second, smaller point concerns a sentence of the paper. It says that the curve of the energy against wavelength stays the same at another temperature if the ordinates are reduced in the ratio $1/\vartheta^4$ and the abscissas enlarged in the ratio $\vartheta$. For the energy per unit wavelength the ratio for the ordinates is $1/\vartheta^5$, as Wien's own rule of 1893 has it; $1/\vartheta^4$ is right for the energy of a band. The use made of the sentence, that $\lambda$ and $\vartheta$ enter as a product, holds either way.[^335-14]

#### 6. Two maxima, the total, and the shape

<figure id="fig33-22" class="fig drawn">
<a href="fig/two-maxima.svg"><img src="fig/two-maxima.svg" alt="Two curves of the same radiation against wavelength at 1500 degrees absolute. The density per wavelength peaks at 1.93 micrometers, the density per frequency at 3.21." width="600" height="800"></a>
<figcaption><strong>Fig. 33.22.</strong> Modern reconstruction of (33.241) at 1500 degrees absolute with 14455 micrometer degrees, Paschen’s value of April 1899. Above, per unit wavelength; below, per unit frequency. Each curve is shown as a share of its own peak. </figcaption>
</figure>

**Two maxima.** A density per unit wavelength and a density per unit frequency of the same radiation have their maxima at different places, because equal intervals of $\lambda$ are not equal intervals of $\nu$. From (33.241),

$$
\begin{aligned}
\frac{d\ln u_\lambda}{d\lambda}&=-\frac5\lambda+\frac{c_2}{\lambda^2T}=0\\
&\qquad\text{at }\lambda T=\frac{c_2}{5},\\
\frac{d\ln u_\nu}{d\nu}&=\frac3\nu-\frac{c_2}{cT}=0\\
&\qquad\text{at }\lambda T=\frac{c}{\nu}\,T=\frac{c_2}{3}.
\end{aligned}
\tag{33.250}
$$

Each derivative changes sign once, from positive to negative, so each maximum is unique. With $c_2=14455$ μ·degree, the value that Paschen obtained from cavities in April 1899 (§33.6), the two products are 2891 and 4818.[^335-15] At 1500 degrees absolute the curve per wavelength peaks at 1.93 μ and the curve per frequency at 3.21 μ. Under the curve per wavelength, 26.5% of the total lies at wavelengths shorter than the first of these and 64.7% at wavelengths shorter than the second.

**The total.** With $x=c_2/\lambda T$,

$$u=\int_0^\infty\frac{C}{\lambda^5}\,e^{-c_2/\lambda T}\,d\lambda=\frac{C\,T^4}{c_2^4}\int_0^\infty x^3e^{-x}\,dx=\frac{6C}{c_2^4}\,T^4 .\tag{33.251}$$

So the constant of the fourth power is $\bar a=6C/c_2^4$: a measurement of $\bar a$ and of $c_2$ fixes $C$. Paschen's family with another exponent $\alpha$ gives a total that grows as $T^{\alpha-1}$; for $\alpha=5.560$ that is, by this book's count, $T^{4.56}$. Paschen's own figure for the total of iron oxide is $T^{4.708}$, the exponent $\alpha=5.658$ of the heights less $\beta=0.950$.[^335-16] Wien closes the paper with this remark: if $\alpha$ is not 5, the total emission would not follow Stefan's law.[^335-17] A surface such as iron oxide, which is not black, is under no such obligation, since its absorption can change with wavelength (33.1).

**The shape.** The curve falls to zero at both ends. In units of $\lambda_m$ its two inflexions lie at $1\pm\sqrt{1/6}$. At every wavelength the value rises with the temperature, so curves of two temperatures do not cross. Wien checks this against a condition of 1894: toward long waves the curve must fall more slowly than the curve $\text{const}/\lambda^5$, that is, the product $\lambda^5\varphi_\lambda$ must not fall as $\lambda$ grows. The formula meets it: the product is $C\,e^{-c/\lambda\vartheta}$, which rises.[^335-18]

### Consequence

Each paper says that the other side acted first or independently. Paschen reports that Wien had derived the law earlier. Wien writes that when the formula had been derived, Paschen had found, independently of it, the formula $\varphi_\lambda=(C/\lambda^\alpha)\,e^{-c/\lambda\vartheta}$ as the one that reproduced Paschen's observations best, and had permitted its mention.[^335-19] Both statements are printed. The dates do not settle the order: Paschen's date of May stands below a text that includes an addition headed June, and Wien's paper is dated June. The letters themselves were not found, and this book does not decide who was first. Nothing read here shows that Wien and Paschen met.

Paschen's second part, signed at Hannover in January 1897, extends the measurements to copper oxide, soot, carbon filaments and platinum, still without a cavity. For copper oxide the mean of $\lambda_mT$ is 2562 and the mean exponent from the curves 5.618.[^335-20] For the black body the paper draws a limit: “Die Versuche rechtfertigen nur den Schluss, dass α für den absolut schwarzen Körper höchstens 5,24 sein kann.” (The experiments justify the conclusion that α for the absolutely black body can be at most 5.24, in this book's translation.) On the history of the formula Paschen adds: “Diese Formel konnte ich allein aus einer Discussion der Eigenschaften der in logarithmischen Maassen dargestellten Energiecurven ableiten, bevor ich von Wien's Ableitung Kenntniss hatte.” (I could derive this formula solely from a discussion of the properties of the energy curves drawn in logarithmic measure, before I knew of Wien's derivation, in this book's translation.) Paschen counts two assumptions that Wien added to those of 1893: Maxwell's law of speeds, and that the wavelength a molecule emits depends on its speed alone (H1). One may accept the first, the paper says, but nothing is known about the justification of the second; for Wien's hypothesis to be confirmed, it would have to be proved that it is the only one that yields the final formula.[^335-21]

Neither proof above meets that demand. The proof of subsection 4 shows that only one formula of the exponential form obeys (33.181), and the observation of subsection 5 shows that the factor free of the temperature is a further assumption. Neither shows that molecules must emit as H1 and H2 say.

Both lines of work lacked a black body. A surface such as platinum or iron oxide has properties of its own, and the law to be tested belongs to black radiation. In the same paper of January 1897 Paschen takes up a proposal that Wien and Otto Lummer had made in 1895: to realize black radiation in a hollow space and let it out through a small opening. Paschen expects it to work at low temperatures, for which some measurements by F. Kurlbaum already seem to speak, and to be costly at high ones; for these the paper proposes another arrangement, a glowing body inside a reflecting cavity.[^335-22] Who would heat such a cavity, and what would its spectrum show?

## 33.6 Charlottenburg, 1895 to 3 November 1899. A hole in a heated vessel

### Situation

<figure id="fig33-23" class="fig gallery">
<a href="img/reichsanstalt-postcard-1913.jpg"><img src="img/reichsanstalt-postcard-1913.jpg" alt="A postcard of 1913, later than the events. The card prints “Technische Reichsanstalt”; that it shows the Physikalisch-Technische Reichsanstalt in Charlottenburg is an inference." width="1500" height="961"></a>
<figcaption><strong>Fig. 33.23.</strong> A postcard of 1913, later than the events. The card prints “Technische Reichsanstalt”; that it shows the Physikalisch-Technische Reichsanstalt in Charlottenburg is an inference. <a href="https://commons.wikimedia.org/wiki/File:Berlin-Charlottenburg_Postkarte_080.jpg">Wikimedia Commons</a></figcaption>
</figure>

Three laws were waiting for a test. The total energy density of black radiation grows as $T^4$ (33.121). The spectrum at one temperature fixes the spectrum at any other (33.181). And the formula of 1896, $u_\lambda=C\lambda^{-5}e^{-c_2/\lambda T}$ (33.241), gives the whole spectrum with two constants. The surfaces that Paschen had measured were not black (§33.5), and a surface that is something else does not refute a law for black radiation.

A way to make black radiation had been proposed in 1895, and the idea of a hole was older. Boltzmann had described in 1884 experiments in which the radiation leaving a small hole or slit of a heated enclosure stood in place of the radiation of a black body, without giving results (§33.3). The footnote with which Otto Lummer and Ernst Pringsheim introduce their work of 1897 also says that Ch. E. St. John had found by experiment, at the same time as the proposal, that bright metals and metals blackened with oxides, glowing in a heated cavity, had almost the same brightness and sent out beams like those of a black body.[^336-1]

Much of the work was done at the Reichsanstalt in Charlottenburg (§33.4). Lummer, born at Gera on 17 July 1860, had taken a doctorate under Helmholtz in 1884 and had followed Helmholtz to the institute in 1887.[^336-2] Pringsheim, born at Breslau on 11 July 1859, had also taken a doctorate under Helmholtz, in 1882, with a thesis on the radiometer, and had qualified as a university teacher in 1886.[^336-3] Paschen worked at Hannover (§33.5).

> **Question.** Do the three laws hold for a cavity?


<figure id="fig33-24" class="fig gallery">
<a href="img/wien-zumbusch-1913.jpg"><img src="img/wien-zumbusch-1913.jpg" alt="Wilhelm Wien, painted by Ludwig von Zumbusch, as printed in 1913, later than the events." width="968" height="856"></a>
<figcaption><strong>Fig. 33.24.</strong> Wilhelm Wien, painted by Ludwig von Zumbusch, as printed in 1913, later than the events. <a href="https://commons.wikimedia.org/wiki/File:Ludwig_von_Zumbusch._Bildnis_des_Herrn_Prof._Wien_in_Würzburg.jpg">Wikimedia Commons</a></figcaption>
</figure>
### Work

#### 1. A hole in place of a surface

<figure id="fig33-25" class="fig gallery">
<a href="img/annalen-1895-p451-wien-lummer.jpg"><img src="img/annalen-1895-p451-wien-lummer.jpg" alt="Page 451 of the Annalen, 1895: Wien and Lummer on the cavity method." width="954" height="1500"></a>
<figcaption><strong>Fig. 33.25.</strong> Page 451 of the <em>Annalen</em>, 1895: Wien and Lummer on the cavity method. <a href="https://archive.org/details/sim_annalen-der-physik_1895_56_11/page/n18">Internet Archive</a></figcaption>
</figure>

Wien and Lummer proposed in 1895 the following. From a known consequence of Kirchhoff's law, they write, the space inside bodies of one temperature holds radiation of the density that black bodies would produce. And to make this a practical method, “muss man einen Hohlraum auf möglichst gleichmässige Temperatur bringen und durch eine Öffnung seine Strahlung nach aussen gelangen lassen” (one must bring a cavity to a temperature as uniform as possible and let its radiation pass out through an opening, in this book's translation). The paper notes that the opening disturbs the equilibrium, the more the larger it is against the inner surface, and that the disturbance can be calculated.[^336-4] It is a proposal; no measurement is reported.

The calculation can be done exactly in one case, the sphere of §33.1, subsection 5, with a flat opening in place of the cap. Let $a>0$ be the absorbed fraction of the diffusely reflecting wall ($A_w$ there), and let $f$ be the area of the cap divided by the area of the whole sphere ($\sigma_h$ there). By the count there, the opening absorbs the fraction

$$\alpha_{\rm eff}=\frac{a}{a+f(1-a)}\tag{33.301}$$

of the light that enters. By Kirchhoff's law (§33.1) it sends out, at each wavelength, the same fraction of black radiation. So it falls short of a black surface by

$$1-\alpha_{\rm eff}=\frac{f(1-a)}{a+f(1-a)}.\tag{33.302}$$

With $f=0.01$, a wall with $a=0.9$ falls short by 0.11 percent, and a bright wall with $a=0.1$ by 8.3 percent. At the same opening, the blacker wall reduces the shortfall from 8.3 to 0.11 percent. The sphere with a flat opening and the numbers are this book's; of the vessels of 1897, one was a hollow copper sphere with a neck, and the correction for the opening was not applied to it.

#### 2. Three heated vessels, 1897

<figure id="fig33-26" class="fig gallery">
<a href="img/annalen-1897-p395-lummer-pringsheim.jpg"><img src="img/annalen-1897-p395-lummer-pringsheim.jpg" alt="Page 395 of the Annalen, 1897: the first page of Lummer and Pringsheim, with a footnote on the start with Wien." width="935" height="1500"></a>
<figcaption><strong>Fig. 33.26.</strong> Page 395 of the <em>Annalen</em>, 1897: the first page of Lummer and Pringsheim, with a footnote on the start with Wien. <a href="https://archive.org/details/sim_annalen-der-physik_1897_63/page/n412">Internet Archive</a></figcaption>
</figure>

Lummer began the work in the spring of 1896 “in Gemeinschaft mit Hrn. W. Wien” (together with Mr. Wien, in this book's translation), as a footnote signed by Lummer says. Wien left the institute for a call to Aachen after the preliminary experiments, and Pringsheim joined in the autumn of 1896.[^336-5] Their paper, signed on 21 October 1897, begins with a judgment on the earlier tests of the fourth power: “Allen bisher zur Prüfung des Stefan-Boltzmann'schen Gesetzes angestellten Versuchen haftet mehr oder weniger der Mangel an, dass sie nicht mit vollkommen schwarzen Körpern durchgeführt worden sind.” (All experiments made so far to test the Stefan–Boltzmann law suffer more or less from the defect that they were not carried out with perfectly black bodies, in this book's translation.)[^336-6]

Three arrangements cover three ranges. At 100 °C a vessel was heated with boiling water. From 200 to 600 °C the cavity was a hollow copper sphere in a bath of molten saltpeter inside an iron kettle; the bath could be held for half an hour or longer to within 1 or 2 degrees. For the higher temperatures an iron vessel in a furnace took over; the table below has furnace runs from 526 °C and bath runs up to 604 °C. Thermometers served up to about 500 °C; above that the temperature was read with three thermocouples that Holborn and Wien had compared with a gas thermometer. The surfaces inside were copper blackened with platinum chloride at the low temperatures and iron oxide at the high ones, both with low reflectivity; the receiver was a surface bolometer of Lummer and Kurlbaum, its platinum strips covered with platinum black. The corrections for the opening were not applied. The authors argue that with such walls they cannot matter much.[^336-7] Equation (33.302) shows what that rests on: $a$ must be close to 1 at all the wavelengths that carry energy.


<figure id="fig33-27" class="fig gallery">
<a href="img/annalen-1897-p401-cavity-vessel.jpg"><img src="img/annalen-1897-p401-cavity-vessel.jpg" alt="Page 401, Figs. 2 and 3: the iron cavity in its furnace, and the cavity alone." width="970" height="1500"></a>
<figcaption><strong>Fig. 33.27.</strong> Page 401, Figs. 2 and 3: the iron cavity in its furnace, and the cavity alone. <a href="https://archive.org/details/sim_annalen-der-physik_1897_63/page/n418">Internet Archive</a></figcaption>
</figure>
#### 3. The total radiation

<figure id="fig33-28" class="fig gallery">
<a href="img/kurlbaum-duehrkoop-1907.jpg"><img src="img/kurlbaum-duehrkoop-1907.jpg" alt="Ferdinand Kurlbaum. Photogravure by Rudolf Dührkoop, 1907, later than the events." width="982" height="1253"></a>
<figcaption><strong>Fig. 33.28.</strong> Ferdinand Kurlbaum. Photogravure by Rudolf Dührkoop, 1907, later than the events. <a href="https://commons.wikimedia.org/wiki/File:Rudolf_Dührkoop_-_Ferdinand_Kurlbaum_%281907%29_%28KTHzB.jpg">Wikimedia Commons</a></figcaption>
</figure>

**Turning the reading into a quantity.** A bolometer is a thin strip whose resistance changes when it is warmed; the change is read with a galvanometer. It looks at the opening, then at a shutter. Take these premises: the deflection is proportional to the change in the power that the strip receives; the opening and the shutter fill the same part of its view; the shutter is black at 290 degrees absolute; and the strip absorbs the same fraction at all wavelengths. By (33.121) a hole lets out a power proportional to $T^4$ (§33.3). The deflection is then proportional to the difference. The authors write $A=C\,(T^4-290^4)$; this book writes $D$ for the deflection, because $A$ is needed below:[^336-8]

$$D=C\,\big(T^4-290^4\big).\tag{33.303}$$

If the fourth power holds from 290 degrees upward, $C$ must come out the same at all temperatures.

**The printed data.** The thirteen runs of March to May 1897 are these. $D$ is the deflection reduced to one measure, the computed column, as printed, agrees within 0.5 percent with $116\,(T^4-290^4)$ on the same scale, and $T$ is in degrees absolute.[^336-9]

| $T$ | $C$ | $D$ observed | computed |
|---|---|---|---|
| 373.1 | 127 | 156 | 143 |
| 492.5 | 124 | 638 | 600 |
| 733 | 118 | 3320 | 3270 |
| 755 | 120 | 3810 | 3700 |
| 799 | 111 | 4440 | 4660 |
| 820 | 116 | 5150 | 5170 |
| 877 | 118 | 6910 | 6810 |
| 1106 | 110 | 16400 | 17200 |
| 1125 | 111 | 17700 | 18500 |
| 1403 | 116 | 44700 | 45000 |
| 1492 | 116 | 57400 | 57600 |
| 1522 | 113 | 60600 | 62400 |
| 1561 | 114 | 67800 | 69100 |

**The inference.** The mean is printed as 116, and the single values run from 110 to 127. The authors call the differences very small for so difficult an experiment. They explain the low values of the runs at 799, 1106 and 1125 degrees by a lack of thermal equilibrium in the furnace of fire clay, saying that an error of 10 degrees in the temperature would be enough; a change of 10 degrees at 799 changes $C$ by 5.1 percent. Without these three runs the values still show a small trend, which the authors leave open because the results are provisional. The trend nearly disappears if the fourth power is replaced by the power 3.96. A least-squares fit by this book of the logarithms of all thirteen printed deflections gives 3.93; a fit of the deflections themselves, in which the hottest runs weigh most, gives 4.02. The conclusion of the paper is: “Es ist somit die Richtigkeit des Stefan-Boltzmann'schen Strahlungsgesetzes für einen schwarzen Körper innerhalb der absoluten Temperaturen 290 und 1560° als erwiesen zu betrachten.” (The correctness of the Stefan–Boltzmann radiation law for a black body between the absolute temperatures 290 and 1560° is thus to be considered proved, in this book's translation.)[^336-10]

**The uncertainty.** The authors state none for the constant or for the exponent. The standard error of the mean of $C$, computed here from the scatter of the thirteen values, is 1.4; it says nothing about errors that all runs share, such as the temperature scale.

#### 4. From a bolometer to a spectrum

<figure id="fig33-29" class="fig gallery">
<a href="img/annalen-1892-p221-bolometer.jpg"><img src="img/annalen-1892-p221-bolometer.jpg" alt="Page 221 of the Annalen, 1892, Fig. 5: the surface bolometer of Lummer and Kurlbaum." width="900" height="1500"></a>
<figcaption><strong>Fig. 33.29.</strong> Page 221 of the <em>Annalen</em>, 1892, Fig. 5: the surface bolometer of Lummer and Kurlbaum. <a href="https://archive.org/details/sim_annalen-der-physik_1892_46_6/page/n44">Internet Archive</a></figcaption>
</figure>

The spectrum needs more than one reading. In the paper presented to the Physical Society at Berlin on 3 February 1899, Lummer and Pringsheim describe an electrically heated cylindrical cavity whose temperature is measured with a thermocouple and stays constant within a few degrees for hours. For this electrically heated black body they cite a paper of 1898 by Lummer with F. Kurlbaum, and they say that its total radiation had been shown to follow the fourth power. A mirror spectrometer with a prism of fluorite, lent by Professor Rubens, spreads the radiation from 0.7 to 6 μ, and a bolometer strip 0.6 mm wide, with a slit of the same width, takes one narrow piece of it. The strip was made in the manner of the surface bolometer of Lummer and Kurlbaum.[^336-11] The same paper objects to the derivation of 1896: its hypotheses, the authors write, are arbitrary, and to apply the result for a gas to a cavity seems to them inadmissible.[^336-11]

**Turning the reading into a quantity.** Take these premises: the slit and the strip subtend the same small angle $\Delta\theta$ at the prism; the deflection $D$ is proportional to the power on the strip; and a fraction $\tau(\lambda)$ of the light of wavelength $\lambda$ survives the mirrors, the prism and the air. The strip at the angle $\theta$ collects the wavelengths in the interval $|d\lambda/d\theta|\,\Delta\theta$. With an apparatus constant $k$,

$$E(\lambda)\,\tau(\lambda)=\frac{k\,D(\theta)}{|d\lambda/d\theta|}.\tag{33.304}$$

Here $E(\lambda)$ is the emission per unit wavelength in the observers’ units. Before losses, an infinitesimal band contributes $E(\lambda)\,d\lambda$. If the spectrum and transmission vary little across the slit, the transmitted signal is proportional to $E(\lambda)\,\tau(\lambda)\,|d\lambda/d\theta|\,\Delta\theta$. The fixed angular width is absorbed into the calibration constant in (33.304). The authors convert to the spectrum per unit wavelength with the dispersion formula of fluorite that Paschen had determined, and they state that they did not correct for the losses at the mirrors and prism, which they judged small against the errors that they could not control.[^336-12] Each curve was observed at 25 points, once going and once returning, and the two readings agreed on the average to 1 percent. The temperatures refer to a scale of the institute that was not yet published.[^336-13]

#### 5. The maximum

<figure id="fig33-30" class="fig gallery">
<a href="img/vdpg-1899-p34-curves-february.jpg"><img src="img/vdpg-1899-p34-curves-february.jpg" alt="Page 34 of the Verhandlungen, 1899, Fig. 1: observed and calculated curves, February 1899." width="989" height="1500"></a>
<figcaption><strong>Fig. 33.30.</strong> Page 34 of the <em>Verhandlungen</em>, 1899, Fig. 1: observed and calculated curves, February 1899. <a href="https://archive.org/details/verhandlungende63unkngoog/page/n45">Internet Archive</a></figcaption>
</figure>

Two consequences of (33.181) can be tested at the maximum. Suppose that $\psi(x)$ has one maximum, of height $M$ at $x=x_0$. Then $u_\lambda=T^5\psi(\lambda T)$ has its maximum at $\lambda_m=x_0/T$, of height $MT^5$. So

$$\lambda_mT=A,\qquad E_mT^{-5}=B,\tag{33.305}$$

with constants $A$ and $B$. The displacement law gives the first, and with it the second. For the formula with the exponent $\alpha$ in place of 5, $E=C\lambda^{-\alpha}e^{-c/\lambda T}$, the logarithm has the derivative $-\alpha/\lambda+c/(\lambda^2T)$, which vanishes at $\lambda_mT=c/\alpha$. So

$$c=\alpha A.\tag{33.306}$$

(This $c$ is the constant of the exponent, $c_2$ in (33.241), which Lummer and Pringsheim print as $c$.) At the maximum $E_m=C\lambda_m^{-\alpha}e^{-\alpha}=C\,(T/A)^{\alpha}e^{-\alpha}$, so $E_mT^{-\alpha}=C A^{-\alpha}e^{-\alpha}$, and

$$C=B\,A^{\alpha}e^{\alpha}.\tag{33.307}$$

With $\alpha\ne5$ this formula does not have the form (33.181); a radiator that follows it is not black, if (33.181) holds.

**The printed data of February.** The first series is of July 1898; $T$ is in degrees absolute, $\lambda_m$ in μ.[^336-14]

| $T$ | $\lambda_m$ | $E_m\cdot10^{-7}$ | $A=\lambda_mT$ | $B=E_mT^{-5}\cdot10^{9}$ |
|---|---|---|---|---|
| 836.5 | 3.5 | 220.5 | 2928 | 5383 |
| 1087 | 2.61 | 795 | 2837 | 5227 |
| 1377 | 2.10 | 2662 | 2892 | 5377 |
| 1416 | 2.02 | 3070 | 2860 | 5393 |

For 1087 degrees $E_mT^{-5}$ is 5239 against the printed 5227; the mean of the recomputed values is 5348.

The means are $A=2879$ and $B=5345\cdot10^{-9}$. The paper concludes that $A$ and $B$ are “nahezu constant” (nearly constant, in this book's translation), as the displacement law requires, and from $\alpha=5$ it takes $c=5A=14395$. The page prints $C=AB^5e^5=1569\cdot10^{11}$; equation (33.307) requires $C=BA^5e^5$, which gives that number, while the printed order of the letters does not. It is a misprint.[^336-15]

For the second series the spectrometer was built into a box that was to be filled with dry air low in carbonic acid; the series itself was still taken in ordinary room air, at 11 places of the spectrum that were nearly free of absorption. It gave a different result.[^336-16]

| $T$ | $\lambda_m$ | $E_m\cdot10^{-7}$ | $A$ | $B=E_mT^{-5.2}\cdot10^{9}$ |
|---|---|---|---|---|
| 813.5 | 3.67 | 178 | 2986 | 1308 |
| 947 | 3.10 | 387 | 2936 | 1290 |
| 1089 | 2.54 | 828 | 2766 | 1334 |
| 1234 | 2.29 | 1560 | 2826 | 1313 |
| 1426 | 2.01 | 3350 | 2866 | 1329 |

The mean of $A$ is 2876. But $E_mT^{-5}$ rose with the temperature, and only $E_mT^{-5.2}$ was nearly constant, so the authors set $\alpha=5.2$ and $c=5.2A=14955$. They suspect that the radiator had departed from blackness. With the spectrometer in its box the opening was harder to adjust, so they had made it larger, which let more cold air in. Whether that is the cause, or errors of the experiment, they say cannot be decided with certainty.[^336-17]

**The uncertainty.** The paper gives no error for $A$ or $c$. The four values of $A$ in the first series run from 2837 to 2928; their standard error, computed here from the scatter alone, is 20. The paper computes a temperature from the mean of $B$ for each curve; this book reads from that column that the computed and the measured temperatures differ by at most 4 degrees.[^336-14]

#### 6. Paschen's cavities, April 1899

Paschen came to the cavity from the measured surfaces. The first cavity measurements, with ordinary bolometers, came closer to the formula, but Paschen reports that “es war unmöglich, die Intensität des Energiemaximums genau proportional der fünften Potenz der Temperatur zu finden, ohne die Fehlergrenzen ganz beträchtlich zu überschreiten” (it was impossible to find the intensity of the energy maximum exactly proportional to the fifth power of the temperature without exceeding the limits of error quite considerably, in this book's translation). Making the openings much smaller changed nothing. Paschen concluded that the receiver was to blame: a strip that absorbs different fractions of different wavelengths.[^336-18] The paper, which Max Planck presented to the Academy on 27 April 1899, therefore puts the bolometer strip at the center of a reflecting hemisphere, so that light the strip does not absorb returns to it, and blackens it with soot or with platinum black. The cavities are cylindrical or pear-shaped, with an opening of about 1 cm² at 10 to 13 cm from the back wall, lined with copper oxide, soot or platinum black, and heated by the steam of boiling water (100 °C), aniline (190), diphenylamine (304) and sulfur (450).[^336-19]

**Turning the reading into a quantity.** Paschen writes the emission per unit wavelength as $J=c_1\lambda^{-5}e^{-c_2/\lambda T}$, which is (33.241) in an arbitrary measure, and reads $J$ from the deflections with a dispersion of fluorite that Paschen had newly determined. The shutter radiates too: Paschen computes its spectrum from the formula under test and adds it to each observed intensity, noting that this is how the test of the total radiation is made as well.[^336-20]

**The printed data.** For the four bolometers that the paper counts, the products $\lambda_mT$ and the values of $J_m/T^5$ are these.[^336-21]

| Bolometer | temperatures, °C | $\lambda_mT$, mean | $J_m/T^5\cdot10^{14}$ |
|---|---|---|---|
| II | 450, 304, 191 | 2894 | 1.869 to 1.886 |
| III | 450, 304, 191, 100 | 2892 | 3.76 to 3.83 |
| IV | 450, 304, 190, 100 | 2888 | 1.98 to 2.023 |
| V | 450, 304, 189, 100 | 2890 | 2.117 to 2.123 |

The measure of $J$ differs from bolometer to bolometer, so the last column is compared within a row. (For III the mean of the printed products is 2891.2, not the printed 2892. Rounding of the products does not account for 0.8; the page does not decide whether the sum or a printed value is wrong. The general mean is not affected.) With an ordinary strip blackened with soot, the same kind of measurement had given $\lambda_mT=2780$, 2764 and 2757 and values of $J_m/T^5$ that were not constant.[^336-22]

**The inference and the uncertainty.** The general mean is 2891, and Paschen concludes: “Darnach ergiebt sich $c_2=5\times2891=14455$, mit einem von mir auf 40 geschätzten höchstens möglichen Fehler.” (Hence $c_2=5\times2891=14455$, with a greatest possible error that I estimate at 40, in this book's translation.) Paschen puts the greatest possible error of the mean at about 3 per mille; that is 43 on 14455. It is a judged limit, not a standard error. Temperature differences inside the cavity reached 1 degree with aniline and 3 degrees with sulfur.[^336-23]

#### 7. One constant or many?

<figure id="fig33-31" class="fig drawn">
<a href="fig/drift-of-c.svg"><img src="fig/drift-of-c.svg" alt="Five values of the constant c against wavelength: 13510 at 1.21 micrometers, 13810, 14240, 14800, and 16510 at 4.96. A dotted line marks the level of the first value." width="600" height="600"></a>
<figcaption><strong>Fig. 33.31.</strong> Modern plot of the five printed values of February 1899, from lines of constant wavelength of one measured series (Lummer and Pringsheim). The formula of 1896 requires one value of c at all wavelengths; the values rise by 22 percent. The authors left open whether errors of observation cause the rise. </figcaption>
</figure>

The maximum uses one point of each curve. The formula says more: at each fixed wavelength,

$$\lg E=\gamma_1-\frac{\gamma_2}{T},\qquad c=\frac{\lambda\,\gamma_2}{\lg e},\tag{33.308}$$

where $\lg$ is the logarithm to base 10.[^336-24] Plotting $\lg E$ against $1/T$ gives an isochromate, a line for one color. The formula requires every isochromate to be straight and every line to give the same $c$. The converse holds too: if every isochromate is straight for all $T$, then $u_\lambda=F(\lambda)e^{-f(\lambda)/T}$, and the proof in subsection 4 of §33.5, which uses (33.181), gives (33.241). Lummer and Pringsheim argued in this way in November 1899: perfectly straight isochromates force the form $F(\lambda)e^{-f(\lambda)/T}$, and from that form Wien had derived the law.[^336-32] So a $c$ that differs between lines is a failure of the formula, or of the apparatus, or of the premise that the radiation is black. The test does not need the exponent 5.

A measured line covers a finite range of temperatures, and over such a range a slope is an average of local slopes. Define the local constant $c_{\rm app}(\lambda,T)=-\lambda\,\partial\ln u_\lambda/\partial(1/T)$. By (33.181), $u_\lambda=\lambda^{-5}\chi(x)$ with $x=\lambda T$ and $\chi(x)=x^5\psi(x)$. At fixed $\lambda$, $1/T=\lambda/x$, so

$$c_{\rm app}=-\frac{d\ln\chi}{d(1/x)},\qquad x=\lambda T.\tag{33.309}$$

For black radiation the local constant is a function of the product $\lambda T$ alone. A drift with the wavelength at a fixed range of temperatures is a drift with $\lambda T$, and two observers can be compared only where their ranges of $\lambda T$ overlap. The argument is this book's.

**February.** The isochromates of the first series are, the paper says, “zwar nahe gerade Linien” (nearly straight lines, in this book's translation), but the pairs $C$ and $c$ taken from them “zeigen aber einen beträchtlichen Gang” (show, however, a considerable trend, in this book's translation).[^336-25]

| $\lambda$, μ | 1.21 | 1.96 | 2.20 | 3.63 | 4.96 |
|---|---|---|---|---|---|
| $c$ | 13510 | 13810 | 14240 | 14800 | 16510 |
| $C\cdot10^{-11}$ | 1067 | 1219 | 1449 | 1771 | 2261 |

The constant rises by 22 percent. The paper prints these pairs and not the measured ordinates, so $c$ cannot be recomputed from printed readings; what can be recomputed is the distance of each pair from the single formula with $c=14395$ and $C=1569\cdot10^{11}$. At 836.5 degrees the ratio of the two is 1.63 at 1.21 μ, 1.11 at 1.96 μ and 0.87 at 4.96 μ; at 1416 degrees it is 1.14 at 1.21 μ and 1.07 at 4.96 μ. The paper says that deviations above 10 percent occur only at the extreme end of the rising branch; the value 0.87, on the falling branch, does not fit that statement.[^336-26] The pairs are fitted straight lines and need not pass through each observed point, so this book does not call it an error. On the cause the authors wrote: “Ob aber dieser Gang von $C$ und $c$ im Wesen der Strahlung des schwarzen Körpers begründet ist oder von systematischen, schwer controlirbaren Beobachtungsfehlern (wie z. B. die durch diffuse Strahlung hervorgerufene Unreinheit des Spectrums) herrühren, dürfte erst durch Versuche entschieden werden können, die sich über ein grösseres Wellenlängengebiet und über ein grösseres Temperaturintervall erstrecken.” (Whether this trend of $C$ and $c$ is founded in the nature of the radiation of the black body, or comes from systematic errors of observation that are hard to control, such as the impurity of the spectrum caused by diffuse radiation, can probably be decided only by experiments over a larger range of wavelengths and of temperatures, in this book's translation.)[^336-25]

Paschen's paper, 83 days later, prints the ordinates for one bolometer. The logarithms $\lg J$ are given for six wavelengths: at 373, 462.4, 577.1 and 723 degrees for the four longest, at the last three temperatures for 2.280 μ, and at the last two for 1.887 μ, where two points cannot test a straight line.[^336-27] And Paschen reports that the isochromates “waren innerhalb der Messungsfehler gerade Linien” (were straight lines within the errors of measurement, in this book's translation).[^336-27] A least-squares line through the printed ordinates, computed here, gives these constants.

| $\lambda$, μ | 1.887 | 2.280 | 3.355 | 4.663 | 6.263 | 7.738 |
|---|---|---|---|---|---|---|
| $c_2$ as printed | 14360 | 14450 | 14450 | 14450 | 14460 | 14440 |
| $c_2$ fitted here | 14364 | 14444 | 14421 | 14466 | 14511 | 14506 |

Paschen leaves out 1.887 μ, where the points lie at the far end of the short branch. In this book's fit the other five lines give 14421 to 14511, and the printed values 14440 to 14460. The standard errors of the fitted slopes, computed here, are 22 to 84, and each printed value lies within one standard error of the fitted one. So the two agree, and the spread of the fit establishes no trend. For the calculation of the lines the page refers to p. 665 of Paschen's paper of January 1897 (§33.5); that page was not checked for this book. Paschen notes that they rest on very few points and that the constants from the whole curves are much more exact.

The two sets overlap in $\lambda T$. Paschen's line at 7.738 μ covers $\lambda T$ from 2886 to 5595 μ·degree and gives 14440; the February line at 3.63 μ covers 3036 to 5140 and gives 14800, 2.5 percent more. Paschen's limit of 0.3 percent holds for the mean from the maxima and not for one line, and Lummer and Pringsheim state no error. The large value of February, 16510 at 4.96 μ, belongs to $\lambda T$ from 4149 to 7023, which reaches beyond every line of Paschen's. By (33.309) a black cavity has one local constant at each $\lambda T$, and the temperatures of April did not reach those values.

#### 8. November 1899

<figure id="fig33-32" class="fig gallery">
<a href="img/vdpg-1899-p217-november-curves.jpg"><img src="img/vdpg-1899-p217-november-curves.jpg" alt="Page 217, Fig. 1: black body, Series IV; observed and calculated curves part at long waves, November 1899." width="1005" height="1500"></a>
<figcaption><strong>Fig. 33.32.</strong> Page 217, Fig. 1: black body, Series IV; observed and calculated curves part at long waves, November 1899. <a href="https://archive.org/details/verhandlungende63unkngoog/page/n228">Internet Archive</a></figcaption>
</figure>

On 3 November 1899 Lummer and Pringsheim presented three new series. A footnote of the paper says that the results had in the main been reported on 19 September 1899 to the physics section of the Naturforscherversammlung (the assembly of German scientists) at Munich.[^336-28] In series III the back wall of the cylindrical cavity was a bundle of small porcelain tubes, and the measurements were pushed to longer waves. Series IV used a better cavity over the widest range of temperatures that the authors had reached, and series V repeated measurements with a second fluorite prism, lent by F. Braun at Strasbourg, to see how much the results depend on the spectrometer.[^336-28] Series IV is printed thus; $T_B$ is the temperature computed from the mean of $B$, in degrees absolute, and $E_m$ is in the authors' measure.[^336-29]

| $T$ | $\lambda_m$, μ | $E_m$ | $A$ | $B\cdot10^{17}$ | $T_B$ |
|---|---|---|---|---|---|
| 1646 | 1.78 | 270.6 | 2928 | 2246 | 1653.5 |
| 1460.4 | 2.04 | 145.0 | 2979 | 2184 | 1460.0 |
| 1259.0 | 2.35 | 68.8 | 2959 | 2176 | 1257.5 |
| 1094.5 | 2.71 | 34.0 | 2966 | 2164 | 1092.3 |
| 998.5 | 2.96 | 21.50 | 2956 | 2166 | 996.5 |
| 908.5 | 3.28 | 13.66 | 2980 | 2208 | 910.1 |
| 723 | 4.08 | 4.28 | 2950 | 2166 | 721.5 |
| 621.2 | 4.53 | 2.026 | 2814 | 2190 | 621.3 |

In the first row $E_mT^{-5}$ is $2240\cdot10^{-17}$ against the printed 2246; the printed $T_B$ agrees with 2240.

The mean of $A$ is printed as 2940 and that of $B$ as $2188\cdot10^{-17}$. The eight printed values of $A$ give 2941.5, which rounds to the printed 2940; in the first row $1646\times1.78$ is 2930 against a printed 2928, within the rounding of $\lambda_m$. The authors conclude that (33.305) holds. They give no error for 2940 or for any $c$; the standard error of the mean of the eight values of $A$, computed here, is 19. The scatter of $A$ about its mean, which this book computes as 4.3 percent below to 1.4 percent above, lies within the accuracy with which $\lambda_m$ can be read, they say. Temperatures above 1000 degrees rest on an extrapolation with a quadratic formula of L. Holborn and L. Day, so that there the constancy of $B$ tests the law and the temperature scale together; at 1646 degrees the authors hold the 1653 computed from the radiation to be the more reliable value, which is to use the law to measure the temperature. Series III also gave $\lambda_mT=2940$, but $E_m$ grew there as $T^{5.05}$, which the authors put down to unequal brightness inside that radiator. Series V gave $\lambda_mT=2930$, and its curves differ nowhere by more than 3.5 percent from those of the first prism.[^336-30] The constant for the maximum, $5\times2940=14700$ (the product is this book's), is not the constant of February.

With these values of $A$ and $B$, they write, formula (3) of their paper, which is (33.241), in general represents the experiments well.[^336-30] The isochromates bore on the question of chance. The paper states: “Dass die Abweichungen zwischen Theorie und Beobachtung systematischer Natur sind, tritt deutlich hervor, wenn man aus den beobachteten Curven die „isochromatischen Geraden“ […] bildet” (that the deviations between theory and observation are of a systematic nature appears clearly when one forms from the observed curves the isochromatic straight lines, in this book's translation; the dots in brackets stand for a formula). In every series so far, $c$ at the same place of the spectrum comes out nearly the same. It rose in series I from 13500 to 16500 between 1.2 and 5 μ, and in series III to about 18500 at 8.3 μ. The authors add that this agrees with H. Beckmann, who, as they report, found $c=24000$ near 24 μ. In 1899 H. Rubens reworked Beckmann's measurements on rays reflected four times from fluorite. With one wavelength of 24.4 μ, as Beckmann had assumed, the constant had come out as 24250; with two bands, at 24 and 32 μ, the data require 26000, where 14500 holds at short waves. One might be tempted, Rubens writes, to conclude that the formula with 14500 gives quite false results in the far infrared, but on a closer view it still gives values that do not differ much from the right ones.[^336-31] From the common course of $c$ in different arrangements and radiators Lummer and Pringsheim draw a careful conclusion: it “ist wahrscheinlich gemacht, dass die Abweichungen zwischen der beobachteten und nach Formel (3) berechneten Energiecurven nicht auf zufälligen Beobachtungsfehlern beruhen” (it has been made probable that the deviations between the observed curves and those computed from formula (3) do not rest on accidental errors of observation, in this book's translation).[^336-32]

And the lines are not straight. Looking again, the authors found that the isochromates are slightly convex toward the axis of $1/T$, a criterion so insensitive, they write, that it had escaped them before. The cavity that they had used does not reproduce the formula exactly, so that it cannot both obey the Stefan–Boltzmann law and the displacement law and have straight isochromates.[^336-33] On the theory that Planck had given the formula (§33.8) they wrote: “Soviel uns scheint, wäre die Planck'sche Theorie erst zwingend, wenn wirklich nachgewiesen werden kann, dass jede von obiger Gleichung abweichende Form zu einem Ausdruck der Entropie führt, der dem Entropiegesetz widerspricht.” (As it seems to us, Planck's theory would be compelling only if it could really be shown that every form differing from the equation above leads to an expression for the entropy that contradicts the law of entropy, in this book's translation.)[^336-34]


<figure id="fig33-33" class="fig gallery">
<a href="img/vdpg-1899-p218-november.jpg"><img src="img/vdpg-1899-p218-november.jpg" alt="Page 218: the text and Table I of November 1899." width="1005" height="1500"></a>
<figcaption><strong>Fig. 33.33.</strong> Page 218: the text and Table I of November 1899. <a href="https://archive.org/details/verhandlungende63unkngoog/page/n229">Internet Archive</a></figcaption>
</figure>
#### 9. What can make a drift

The table puts the isochromate constants side by side, one row for each wavelength. All are values of the constant of the exponent, in μ·degree. The February series and the November value are those of Lummer and Pringsheim, the April columns those of Paschen's bolometer V; the November value is printed only in round form.[^336-35]

| $\lambda$, μ | series I, February | series II, February | April, printed | April, fitted here | November, series III (round) |
|---|---|---|---|---|---|
| 1.01 |  | 13560 |  |  |  |
| 1.21 | 13510 |  |  |  |  |
| 1.30 |  | 14330 |  |  |  |
| 1.59 |  | 14230 |  |  |  |
| 1.887 |  |  | 14360 | 14364 |  |
| 1.96 | 13810 |  |  |  |  |
| 2.11 |  | 14670 |  |  |  |
| 2.20 | 14240 |  |  |  |  |
| 2.280 |  |  | 14450 | 14444 |  |
| 2.29 |  | 14410 |  |  |  |
| 3.32 |  | 15330 |  |  |  |
| 3.355 |  |  | 14450 | 14421 |  |
| 3.63 | 14800 |  |  |  |  |
| 3.71 |  | 15220 |  |  |  |
| 3.85 |  | 15260 |  |  |  |
| 4.64 |  | 15810 |  |  |  |
| 4.663 |  |  | 14450 | 14466 |  |
| 4.96 | 16510 | 15890 |  |  |  |
| 5.73 |  | 16130 |  |  |  |
| 6.263 |  |  | 14460 | 14511 |  |
| 7.738 |  |  | 14440 | 14506 |  |
| 8.3 |  |  |  |  | about 18500 |

Series II, whose radiator the authors distrusted, was computed with $\alpha=5.2$; the slope, and so $c$, does not depend on $\alpha$. It rises from 13560 to 16130, by 19 percent, but not at every step: it falls three times between neighbors. The first series rises by 22 percent, and series III of November reached about 18500 at 8.3 μ, 37 percent above the round value of 13500 that the authors give for series I at 1.2 μ. No ordinates and no pairs are printed for November, so that constant cannot be recomputed from printed numbers. Paschen's printed values, at the low temperatures, show no trend.

Which errors could make such a rise? Three cases can be decided.

**A factor that depends on the wavelength only.** If the reading is $k(\lambda)E$, as for losses at the mirrors and prism or an imperfectly black receiver, then

$$\lg\big(k(\lambda)E\big)=\lg k(\lambda)+\lg E.\tag{33.310}$$

The added term changes $\gamma_1$ and leaves $\gamma_2$, and so $c$, unchanged. The authors make this point in November for the water vapor and carbonic acid of the air, the mirrors, the prism and the platinum black.[^336-36]

**A faulty temperature scale.** Let the true temperature be $h(T)$ where $T$ is the value that the observer reads, and let every wavelength be measured at the same temperatures. If the formula holds, $\ln E=\ln(C\lambda^{-5})-(c/\lambda)\,(1/h(T))$. The least-squares slope is linear in the ordinates, so that

$$c_{\rm fitted}=c\,S,\tag{33.311}$$

where $S$ is the least-squares slope of $1/h(T)$ against $1/T$ over those temperatures. $S$ is the same for every wavelength. Under these premises a temperature error can change $c$ and can bend the lines, but it cannot make $c$ depend on the wavelength.

**Stray light.** Let the reading be $E+s$, where $E$ obeys (33.241) and $s\ge0$ is light of other wavelengths scattered onto the strip, growing as $T^m$. Then $d\ln E/d(1/T)=-c/\lambda$ and $d\ln s/d(1/T)=-mT$, so that $c_{\rm app}=(Ec+s\,m\lambda T)/(E+s)$ and

$$c_{\rm app}-c=\frac{s}{E+s}\,\big(m\lambda T-c\big).\tag{33.312}$$

Stray light lowers the local constant where $\lambda T<c/m$ and raises it where $\lambda T>c/m$. With $m=5$, the growth of the light near the maximum, the crossing lies at the maximum itself. This is the direction of the drift that was found. Paschen had explained points that lay too high at the short end by light of longer waves, with $c_2$ too small there. The size is another matter. To give 16510 at 4.96 μ and 1100 degrees if the true constant were 14395, stray light would have to make up, as an estimate with the fitted slope taken as the local value at 1100 degrees, 16 percent of the reading for $m=5$, or 28 percent for $m=4$. The authors judged it too small, in these words of November: “Die mit der Temperatur zunehmenden Abweichungen übertreffen jedenfalls an Grösse beträchtlich die Fehler, welche von der Verunreinigung des Spectrums durch diffuse Strahlung herrühren.” (The deviations, which increase with temperature, in any case considerably exceed in size the errors that arise from the contamination of the spectrum by diffuse radiation, in this book's translation.) They print no number for the stray light, and this book cannot test the judgment from what is printed.[^336-37]

Other errors lie outside these three cases, among them a deflection that is not proportional to the power, and a radiator whose emission at a given wavelength changes with temperature. The authors name such a radiator, and answer that series II, with a radiator that was not black, gave nearly the same $c$.[^336-36]

### Consequence

By November 1899 the three laws had been tested on cavities, with different results. The fourth power held within the accuracy of Lummer and Pringsheim's runs from 290 to 1560 degrees absolute, with a small trend left open. In each series that the authors counted, $\lambda_mT$ was constant, and its height grew as $T^5$ in the radiators that the authors trusted. The formula of 1896 fitted Paschen's cavities up to 723 degrees, and the cavity at the Reichsanstalt showed a constant that rose with the wavelength. The table lists the values in use and where each came from.

| Value | Whose | When | From which test |
|---|---|---|---|
| 14440 | Wanner and Paschen | 12 January 1899 | isochromates between 0.48 and 0.67 μ, by photometry, from platinum coated with iron oxide in a reflecting envelope[^336-38] |
| 14395 | Lummer and Pringsheim | 3 February 1899 | five times the mean $\lambda_mT=2879$ of series I |
| 14455, greatest error 40 | Paschen | 27 April 1899 | five times $\lambda_mT=2891$ from four bolometers |
| 13510 to 16510, then about 18500 | Lummer and Pringsheim | 3 February and 3 November 1899 | single isochromates at different wavelengths |
| 26000 | Rubens, from Beckmann's measurements | 1899 | residual rays of fluorite at 24 and 32 μ |
| 2940 ($\lambda_mT$) | Lummer and Pringsheim | 3 November 1899 | maxima of series IV, and of series III |

Later knowledge: the value of $c_2$ accepted today is 14388 μ·degree; the drift at long waves is taken up in Chapter 34.[^336-39]

The paper of November closes its first part with a restraint. For low temperatures, from 373 to 723 degrees absolute, Paschen had found complete agreement between 2 and 9 μ; their own deviations grow with the temperature; and before giving a final judgment on the validity of the formula they hold it necessary to extend the experiments to a wider range of temperatures and wavelengths. On 2 February 1900 Pringsheim reported to the Physical Society on joint experiments at long waves.[^336-40] In the paper presented on 3 November 1899 Lummer and Pringsheim claimed this much: the deviations are of a systematic nature and probably not accidental, and the cavity that they had used does not reproduce the formula exactly. On the validity of the formula they reserved a final judgment.

## 33.7 Berlin, 4 February 1897 to 7 July 1898. The reversed wave

### Situation

<figure id="fig33-34" class="fig gallery">
<a href="img/university-vienna-1890s.jpg"><img src="img/university-vienna-1890s.jpg" alt="The main building of the University of Vienna on the Ring, not the physics institute in the Türkenstrasse. Photochrom of about 1890 to 1900. The photographer is not named; the Library of Congress reports no known restrictions, which is not an explicit mark of the public domain." width="1006" height="736"></a>
<figcaption><strong>Fig. 33.34.</strong> The main building of the University of Vienna on the Ring, not the physics institute in the Türkenstrasse. Photochrom of about 1890 to 1900. The photographer is not named; the Library of Congress reports no known restrictions, which is not an explicit mark of the public domain. <a href="https://www.loc.gov/pictures/item/2002708401/">Library of Congress</a></figcaption>
</figure>

This section goes back from the measurements of November 1899 to February 1897. On 4 February 1897 Max Planck placed before the Berlin Academy the first of a series of papers, “Über irreversible Strahlungsvorgänge” (on irreversible processes of radiation). Planck's textbook of thermodynamics, finished two months later, took the second law from experience (§31.8). The paper set out to derive one-way change from forces that lose no energy:[^337-1]

> “Es erwächst daraus der theoretischen Physik die fundamentale Aufgabe, einseitig verlaufende Veränderungen auf conservative Wirkungen zurückzuführen.”

In this book's translation: from this there arises for theoretical physics the fundamental task of tracing one-way changes back to conservative actions. The task, Planck wrote, had not been solved completely in a single case. Gas theory had tried, through the collisions of molecules, but the motions that it assumes are not one-way, and a state once reached must in general return as closely as one likes; a footnote cites Zermelo and Boltzmann (§31.6, §31.7).[^337-1]

The candidate was a resonator without friction and without electrical resistance, which acts on the wave that excites it. Planck wrote “glaube ich”, “I believe”, and gave no proof. The paper itself grants that radiation in an empty space with mirror walls runs just as well backward:[^337-2]

> “Man übersieht leicht, dass dieser Vorgang keineswegs einseitig verläuft, sondern dass er genau entsprechend auch in entgegengesetzter Richtung verlaufen könnte.”

In this book's translation: one easily sees that this process does not by any means run one way, but that it could run in just the same manner in the opposite direction. The resonator was to make the difference.

> **Question.** Can equations with no preferred direction in time give an irreversible process?

### Work

#### 1. Boltzmann's objection, 17 June 1897

<figure id="fig33-35" class="fig gallery">
<a href="img/sitzber-1897-p660-boltzmann-objection.jpg"><img src="img/sitzber-1897-p660-boltzmann-objection.jpg" alt="Page 660 of the Berlin Sitzungsberichte, 1897: the first page of Boltzmann’s objection." width="1025" height="1500"></a>
<figcaption><strong>Fig. 33.35.</strong> Page 660 of the Berlin <em>Sitzungsberichte</em>, 1897: the first page of Boltzmann’s objection. <a href="https://archive.org/details/sitzungsberichte1897deutsch/page/n689">Internet Archive</a></figcaption>
</figure>

Ludwig Boltzmann answered in the same Academy 133 days later. Planck's formulas, Boltzmann wrote, would surely be useful for computing experiments with electric resonators, and perhaps for the theory of the dispersion of light.[^337-3]

> “Den Consequenzen aber, welche er daraus für die Erklärung oder schematische Darstellung irreversibler Vorgänge zieht, kann ich nicht beipflichten.”

(This book's translation: but I cannot agree with the consequences that Planck draws from this for the explanation or schematic description of irreversible processes.) The reason is one sentence about Maxwell's equations. As long as no Joule heat is produced anywhere, the equations and boundary conditions stay satisfied if at one instant all electric forces are left as they are and all magnetic forces and the direction of time are reversed. Resonators of infinite conductivity, Boltzmann added, are only parts of the mirror wall with a special shape. A plane wave that has passed a resonator and set it vibrating would, after the reversal, run back; the wave that the resonator sent out would stream back onto it; and the plane wave would finally leave in the form in which it had first arrived. Boltzmann concluded:[^337-4]

> “Alle Einseitigkeiten, welche Hr. Planck in der Wirkung der Resonatoren findet, rühren also daher, dass er einseitige Anfangsbedingungen wählt.”

In this book's translation: all the one-sidedness that Mr. Planck finds in the action of the resonators therefore comes from the choice of one-sided initial conditions.

#### 2. The reversal, proved

The following proof is modern. It replaces the point resonator of the print by a resonator of small but finite size, so that every quantity stays finite.

*Premises.* The space $V$ is bounded, and its wall is a perfect conductor, on which the tangential electric force vanishes, $\mathbf n\times\mathbf E=0$. The units are Gaussian. A resonator is a charge that can shift along the $z$ axis. Its shape is described by a smooth function $h(\mathbf x)\ge0$, zero outside a small region inside $V$ and with $\int h\,d^3x=1$. Its dipole moment is $f(t)$, the charge density is $\rho=-f\,\partial h/\partial z$, and the current density is $\mathbf j=\dot f\,h\,\hat{\mathbf z}$. A dot means a derivative with respect to time. The fields are continuously differentiable. $K$ and $L$ are positive constants of the resonator. The equations are

$$
\begin{gathered}
\nabla\times\mathbf E=-\frac1c\dot{\mathbf H},\\
\nabla\times\mathbf H=\frac1c\dot{\mathbf E}+\frac{4\pi}{c}\mathbf j,\\
\nabla\cdot\mathbf E=4\pi\rho,\qquad
\nabla\cdot\mathbf H=0,\\
L\ddot f+Kf=\int E_z\,h\,d^3x .
\end{gathered}
\tag{33.361}
$$

Charge is conserved, since $\dot\rho=-\dot f\,\partial h/\partial z=-\nabla\cdot\mathbf j$. There is no term for resistance. Several resonators add one term each, and the proofs below go through term by term.

**Theorem (reversal).** If $(\mathbf E,\mathbf H,f)$ solves (33.361) with the wall condition, then so does

$$
\begin{gathered}
\mathbf E_u(\mathbf x,t)=\mathbf E(\mathbf x,-t),\\
\mathbf H_u(\mathbf x,t)=-\mathbf H(\mathbf x,-t),\\
f_u(t)=f(-t).
\end{gathered}\tag{33.362}
$$

*Proof.* From $f_u(t)=f(-t)$ follow $\rho_u(t)=\rho(-t)$, $\mathbf j_u(t)=-\mathbf j(-t)$ and $\ddot f_u(t)=\ddot f(-t)$. In the first equation the left side is $\nabla\times\mathbf E$ taken at $-t$. On the right, $\partial\mathbf H_u/\partial t$ is $\dot{\mathbf H}$ taken at $-t$, with two changes of sign that cancel. So the right side is $-\dot{\mathbf H}(-t)/c$, and the equation at $t$ is the original equation at $-t$. In the second equation the left side changes sign, $-\nabla\times\mathbf H(-t)$; on the right, $\dot{\mathbf E}_u(t)=-\dot{\mathbf E}(-t)$ and $\mathbf j_u(t)=-\mathbf j(-t)$ both change sign. The two equations for the divergences and the resonator equation keep their form, and $\mathbf n\times\mathbf E_u=0$ on the wall. ∎

The reversed motion is the only motion that starts from the reversed state. To show this, take the energy

$$
\begin{aligned}
W={}&\frac1{8\pi}\int_V(\mathbf E^2+\mathbf H^2)\,d^3x\\
&{}+\tfrac12\,(Kf^2+L\dot f^2).
\end{aligned}\tag{33.363}
$$

By the first two equations, $\mathbf E\cdot\dot{\mathbf E}+\mathbf H\cdot\dot{\mathbf H}=-c\,\nabla\cdot(\mathbf E\times\mathbf H)-4\pi\,\mathbf E\cdot\mathbf j$. The integral of the first term is a flux through the wall, and $(\mathbf E\times\mathbf H)\cdot\mathbf n=(\mathbf n\times\mathbf E)\cdot\mathbf H=0$ there. Hence the field loses energy at the rate $\int\mathbf E\cdot\mathbf j\,d^3x=\dot f\int E_zh\,d^3x$. By the last equation this is the rate $\dot f\,(L\ddot f+Kf)$ at which the resonator gains it. So $dW/dt=0$. The equations are linear, so the difference of two solutions is a solution. If two solutions agree at one instant, the difference has $W=0$ then, hence always, and every term of $W$ is nonnegative. The two solutions are the same. That a solution exists for the given start is assumed here and not proved.

The theorem has a consequence that goes beyond the example of the plane wave. Call the *state* at time $t$ the set $X=(\mathbf E,\mathbf H,f,\dot f)$, and let $\mathsf TX=(\mathbf E,-\mathbf H,f,-\dot f)$ be the reversed state. Let $\mathcal A$ be a set of solutions that contains with each solution its reverse (33.362), and let $S$ be a function of the state with $S(\mathsf TX)=S(X)$. Energies, squares of field strengths and sums over all directions of intensities are functions of this kind.

A solution on an interval of time has its reverse on the mirrored interval.

**Corollary.** If $S(X(t))$ never decreases along any solution in $\mathcal A$, then $S$ is constant along every solution in $\mathcal A$.

*Proof.* Let $X(t)$ belong to $\mathcal A$. The reversed solution $X_u(t)=\mathsf TX(-t)$ belongs to $\mathcal A$, and $S(X_u(t))=S(X(-t))$. It never decreases as $t$ grows, so $S(X(t))$ never increases. It also never decreases. ∎

So a law of one-way change for such an $S$ cannot hold for all motions. It can hold only for a set of motions that is not closed under reversal. This is this book's form of Boltzmann's objection, and it marks the place where any repair has to act.

#### 3. Planck's answer, 8 July 1897

Planck replied in the next session of the class, 21 days after the objection:[^337-5]

> “Im Folgenden beabsichtige ich klarzustellen, dass es sich hiebei nur um eine missverständliche Deutung der von mir entwickelten Theorie handelt.”

(This book's translation: in what follows I intend to make clear that this is only a mistaken reading of the theory that I developed.) The answer rests on a side condition that the papers had stated from the start: the exciting wave has a finite and continuous intensity at the place of the resonator at all times. The wave that the resonator sends out is large close to a very small resonator. Reverse the magnetic forces, and this outgoing wave becomes an incoming one, which now counts to the exciting wave; the exciting wave then breaks the condition.[^337-5]

> “Der BOLTZMANN'sche Einwand bezieht sich also auf einen singulären Fall, der in meiner Theorie von vorneherein ausdrücklich ausgeschlossen ist”

In this book's translation: Boltzmann's objection thus refers to a singular case that my theory expressly excludes from the outset. In formulas, the field near the resonator is a sum $f(t-r/c)/r+g(t+r/c)/r$ of an outgoing and an incoming wave. Planck assigned the incoming wave $g$ to the exciting wave, which must be finite, and concluded that $g=0$; Planck called this statement in a certain sense the core of the theory. The paper ends by preferring its own way to the view that puts the conditions of irreversibility “ausschliesslich in den Anfangszustand der Welt”, exclusively in the initial state of the world.[^337-6]

The argument has a gap, and this book's step shows it. Let the original motion have the exciting wave $F^p(t,r)$, finite at $r=0$, and the outgoing wave $f(t-r/c)/r$ of the resonator. In the reversed motion the total is $F^p(-t,r)+f(-t-r/c)/r$. Put $g(s)=f(-s)$, so that the second term is $g(t+r/c)/r$, incoming. In the reversed motion the resonator has the moment $g(t)$, and a resonator that vibrates sends out the wave $g(t-r/c)/r$. The exciting wave is what remains of the total after this wave is taken away:

$$
\begin{gathered}
F^p(-t,r)\\
{}+\frac{g(t+r/c)-g(t-r/c)}{r}\\
\xrightarrow{\;r\to0\;}\;F^p(-t,0)\\
{}+\frac{2}{c}\,g'(t).
\end{gathered}\tag{33.364}
$$

The difference of the two waves in $g$ has the form of a primary wave with $\varphi(t)=-g(t)$, so by (33.367) (part 5) its field at the center is $-4g'''(t)/3c^3$, beside that of $F^p$. Function and field stay finite and continuous if $f$ has a continuous third derivative. The incoming wave alone is singular at the center, but the incoming wave alone is not the exciting wave. The side condition therefore does not exclude the reversed motion. Planck had noted that in the reversed motion the resonator would have to do nothing but soak up spherical waves, against the theory's rule that a vibrating resonator always sends waves out. The communication of December 1897 itself writes the exciting wave as a difference of this kind (part 5). The split (33.364) removes this conflict too: the resonator sends out a wave and also takes energy from the exciting wave; where it lost energy in the forward motion, it gains energy in the reversed one.

#### 4. Boltzmann's second note, 18 November 1897

Boltzmann returned 133 days after Planck's reply. The calculations on the scattering of plane waves by very small resonators were correct, and their correctness Boltzmann had never doubted. But a side condition of Planck's kind produces irreversibility in mechanics too: take particles that move almost in one direction near fixed centers, and forbid the motions that converge on the centers. In a closed mirror space the directly opposite process is always possible.[^337-7] Boltzmann then gave three further points.[^337-8] First, resonators of perfect conductivity are parts of the wall and cannot create irreversibility. Second, mechanical models that obey exactly the equations of the electromagnetic theory of light are mathematically possible; if resonators could produce irreversible processes, then Poincaré would at least be wrong that such processes cannot be derived from the differential equations of pure mechanics. Third, one could determine for radiation, as in gas theory, a most probable state, in which the waves cross in the most varied ways. In a space with resonators of enough variety it would very probably develop out of any ordered start, and the return to order would happen only in relatively few exceptional cases:

> “Doch kann die Unmöglichkeit hievon bei der Strahlung so wenig wie in der Gastheorie bewiesen werden.”

In this book's translation: but the impossibility of this can be proved for radiation as little as in gas theory. Boltzmann went on: with equations of finite differences in place of the differential equations, a field in a bounded space must come back, apart from singular cases, as closely as one likes to its initial state.

#### 5. The sphere, 16 December 1897

Twenty-eight days later Planck presented a third communication. It does not name Boltzmann. It states three properties that an irreversible process must have.[^337-9] First, a direct reversal must be excluded: if at any instant the magnetic forces are given the opposite sign and the electric forces are left alone, the motion must not run backward. Second, a return of the whole system to an earlier state, exactly or very nearly, must be absolutely excluded. Third, for long enough times certain conditions of a steady state must set in and must never be lost again. To test them Planck chose a case that can be solved: spherical waves in a hollow sphere of radius $R$ with mirror walls, the resonator at the center. The equations hold, Planck said, when three numbers are small: the damping decrement $\sigma$ of the resonator, the ratio of its size to the wavelength of its own vibration, and the ratio of that wavelength to $R$. The statements are restricted to times for which these approximations stay good, a range that can be made as long as one likes by making the three numbers small enough.[^337-10]

**The field and the wall.** All components of the field come from one function $F(r,t)$ with $\partial^2F/\partial t^2=c^2\nabla^2F$. In the notation of vectors, which is this book's, $\mathbf E=\nabla\,\partial F/\partial z-\hat{\mathbf z}\,\ddot F/c^2$. Let $\theta$ be the angle with the $z$ axis. Then $\partial F/\partial z=\cos\theta\,\partial F/\partial r$, and the component of $\mathbf E$ along the sphere, in the direction of increasing $\theta$, is

$$
E_\theta=\sin\theta\left(\frac{\ddot F}{c^2}-\frac1r\frac{\partial F}{\partial r}\right).
$$

A perfect mirror requires $E_\theta=0$ at $r=R$, which is the condition that the print numbers (8). For a simple wave of wavelength $\lambda$ the second term is smaller than the first by a factor of the order $\lambda/2\pi R$. Under the premise $\lambda\ll R$ it is dropped, so $\ddot F(R,t)=0$. Two integrations, with the constants set to zero, give the condition that the print numbers (10):[^337-11]

$$
F(R,t)=0.\tag{33.365}
$$

**The two waves.** Near the resonator Planck writes $F$ as a primary wave, which excites, and a secondary wave, which the resonator sends out. The primary wave is finite at the center and therefore has the form $[\varphi(t-r/c)-\varphi(t+r/c)]/r$: an incoming spherical wave that passes through the center and goes out again. The secondary wave is $f(t-r/c)/r$, with $f$ the moment of the dipole.[^337-12] At $r=R$, the condition (33.365) reads $\varphi(t-R/c)+f(t-R/c)=\varphi(t+R/c)$. Shift the time by $R/c$ and write $\tau=2R/c$ for the time to the wall and back (the print has a German capital T):

$$
\varphi(t+\tau)-\varphi(t)=f(t).\tag{33.366}
$$

What leaves the center at $t$, the old incoming wave plus the new emitted one, comes back as the incoming wave at $t+\tau$.[^337-13]

**The force on the resonator.** Expand the primary wave for small $r$. It is $-2\varphi'(t)/c-r^2\varphi'''(t)/3c^3$ plus terms in $r^4$. For a function $F_0(t)+r^2F_2(t)$ the field at the center is $E_z=2F_2-\ddot F_0/c^2$, so the exciting field there is[^337-12]

$$
E^p(t)=\frac{4}{3c^3}\,\varphi'''(t).\tag{33.367}
$$

The resonator also feels its own wave. Split it into two halves:

$$
\frac{f(t-r/c)}{r}=\frac{f(t-r/c)-f(t+r/c)}{2r}+\frac{f(t-r/c)+f(t+r/c)}{2r}.
$$

The first half has the form of a primary wave with $\varphi=f/2$, so by (33.367) it acts on the resonator with the finite force $2f'''(t)/3c^3$. The second half is large near the center, but its expansion in $r$ contains only $f$ and derivatives of $f$ of even order. These terms do not change when the direction of time is changed, and they can be counted into the constants $K$ and $L$ of the resonator (this book's reading; for a point resonator the step needs a finite size). The equation of motion is then the one that the print numbers (22):[^337-14]

$$
Kf+L\ddot f-\frac{2}{3c^3}\,\dddot f=\frac{4}{3c^3}\,\varphi'''(t).\tag{33.368}
$$

The term with $\dddot f$ is the reaction of the emitted radiation. It is the only term on the left with an odd number of time derivatives.

**The solution is fixed.** Given $\varphi$ from $t=0$ to $t=\tau$ and the values of $f$, $\dot f$ and $\ddot f$ at $t=0$, (33.368) gives $f$ up to $\tau$; then (33.366) gives $\varphi$ up to $2\tau$; then (33.368) gives $f$ up to $2\tau$; and so on by turns. The print needs only $f(0)$ and $f'(0)$, because it first reduces (33.368) to an equation of the second order.[^337-13]

**The claim.** Planck then asked what a reversal at $t=0$ would need. The electric force at every point at time $t$ must equal the force at $-t$. So the resonator must have the moment $f_u(t)=f(-t)$. Planck also required the exciting force to reverse, $E^p_u(t)=E^p(-t)$, which by (33.367) holds for $\varphi_u(t)=-\varphi(-t)$. These two functions do not satisfy (33.366), and Planck concluded[^337-15]

> “dass eine Umkehrung des hier behandelten Strahlungsvorgangs absolut ausgeschlossen ist.”

(This book's translation: that a reversal of the radiation process treated here is absolutely excluded.) The algebra is right. With $\varphi_u(t)=-\varphi(-t)$, the left side of (33.366) is $\varphi(-t)-\varphi(-t-\tau)=f(-t-\tau)$, while the right side must be $f(-t)$. The two agree for all $t$ only if $f$ repeats itself after the time $\tau$.

#### 6. The oversight, 3 March 1898

<figure id="fig33-36" class="fig drawn">
<a href="fig/reversed-wave.svg"><img src="fig/reversed-wave.svg" alt="A resonator at the center of a mirror sphere, drawn twice. Forward, a wave leaves it and its moment dies down. Reversed, a wave closes in on it and its moment grows." width="600" height="875"></a>
<figcaption><strong>Fig. 33.36.</strong> Modern reconstruction, a schematic of (33.369). The moment of the reversed motion is that of the forward motion read backward in time. Rings and traces are not computed fields. </figcaption>
</figure>

Boltzmann answered 77 days later, under the title “Über vermeintlich irreversibele Strahlungsvorgänge” (on supposedly irreversible processes of radiation). Planck had integrated Maxwell's equations for a special case by a very interesting method, Boltzmann wrote, but the conclusion did not follow:[^337-16]

> “Dass er aber aus seinen Formeln die Irreversibilität des betreffenden Vorganges ableiten zu können glaubt, scheint mir auf einem Versehen zu beruhen, wie ich im Folgenden zeigen will.”

In this book's translation: but that Planck believes the irreversibility of this process can be derived from these formulas seems to me to rest on an oversight, as I will show in what follows. The reversed motion is given by[^337-17]

$$
f_u(t)=f(-t),\qquad\varphi_u(t)=-\varphi(-t)-f(-t).\tag{33.369}
$$

The proof takes two lines, one for each equation. For (33.366):

$$
\begin{aligned}
\varphi_u(t+\tau)-\varphi_u(t)={}&[\varphi(-t)-\varphi(-t-\tau)]\\
&-f(-t-\tau)+f(-t);
\end{aligned}
$$

the bracket is $f(-t-\tau)$ by (33.366) taken at the time $-t-\tau$, so the sum is $f(-t)=f_u(t)$. For (33.368): the left side for $f_u$ is $Kf+L\ddot f+2\dddot f/3c^3$ taken at $-t$, which by (33.368) at $-t$ is $4(\varphi'''+\dddot f)/3c^3$; and the right side, $4\varphi_u'''(t)/3c^3$, is the same. ∎

The same functions reverse the whole field. In $F_u(t,r)$ the terms with $f(-t+r/c)$ cancel, and what remains is $F(-t,r)$. Planck's pair $\varphi_u(t)=-\varphi(-t)$ fails both equations unless the motion is special: in (33.368) it leaves the difference $4\dddot f(-t)/3c^3$. The oversight was in the word “exciting”. The division of a field into a wave that excites and a wave that is sent out is made with a direction in time. Reversal keeps the total field and changes the division, and the exciting force changes by

$$
E^p_u(t)=E^p(-t)+\frac{4}{3c^3}\,\dddot f(-t).
$$

Boltzmann closed with a case in which the difference is the whole force. A resonator vibrates at first, and the unbounded medium around it is at rest. Waves go out, and the resonator soon comes close to rest, while no exciting force ever acts on it. Now reverse. The waves run in and set it vibrating.[^337-18]

> “Während also beim directen Vorgange die erregenden elektrischen Kräfte fehlen, sind sie beim umgekehrten vorhanden.”

(This book's translation: thus while the exciting electric forces are absent in the direct process, they are present in the reversed one.)

#### 7. The second requirement

Planck's second property, no return to an earlier state, is stated with a limit of time. The communication of December 1897 says that a return is possible only for waves that are “tuned” to the system of sphere and resonator. For other waves, with a finite but not too small number of partial vibrations, an approximate return is excluded “für alle Zeiten, auf die überhaupt die vorliegenden Gleichungen einen Schluss gestatten” (for all times about which the present equations permit any conclusion at all). The equations hold only below the time $\tau^2/\tau_0$, where $\tau_0$ is the period of the resonator's own vibration, and Planck argues that the time of return in general grows very fast with the number of partial vibrations, so that it passes this bound already for a moderate number.[^337-19] The following theorem is modern and is this book's. It shows what the exact system does without the limit of time.

*Premises.* The conservative linear system, field and resonator together, has a complete set of normal modes with discrete angular frequencies $\omega_1,\omega_2,\ldots$ (some may be zero). The state is then a list of complex numbers $z_k(t)=z_k(0)\,e^{-i\omega_kt}$, and the energy is $W=\sum_k|z_k|^2<\infty$. That a sphere with a resonator has such a set is assumed here, not proved.

**Theorem (return).** For every $\varepsilon>0$ and every $T_0>0$ there is a time $t>T_0$ with

$$
\sum_k|z_k(t)-z_k(0)|^2<\varepsilon^2 .\tag{33.370}
$$

*Proof.* Choose $N$ so large that $\sum_{k>N}|z_k(0)|^2<\varepsilon^2/8$. Each term $|z_k(t)-z_k(0)|^2$ is at most $4|z_k(0)|^2$, so these modes add less than $\varepsilon^2/2$ to the sum at any time. For the first $N$ modes choose a whole number $M$ with $(2\pi/M)^2W<\varepsilon^2/2$, and a time $T_1>T_0$. Look at the points with coordinates $\omega_knT_1/2\pi$, $k=1,\ldots,N$, each reduced to its fractional part, for $n=0,1,\ldots,M^N$. Cut the unit cube into $M^N$ equal boxes. There are $M^N+1$ points, so two of them, with numbers $n<n'$, share a box. Put $t=(n'-n)T_1$, which is at least $T_1$. Each $\omega_kt$ then differs from a whole multiple of $2\pi$ by less than $2\pi/M$, so $|e^{-i\omega_kt}-1|<2\pi/M$. The first $N$ modes add less than $(2\pi/M)^2W<\varepsilon^2/2$. ∎

Under the premises, every state of finite energy returns as closely as one likes, measured by the energy of the difference, whether it is tuned or not. The theorem concerns the exact linear system for all times. It gives no return time inside the range for which Planck had claimed the exclusion, and so does not contradict that claim; the count of boxes $M^N$ gives only an upper bound for the wait, which grows exponentially with the number $N$ of modes kept (compare §31.7). It bears out the second and third of Boltzmann's points of November: from mechanical models of the ether, and from a version of the equations with finite differences, Boltzmann had argued that such returns occur. The proof here needs neither.

#### 8. The concession, 7 July 1898

<figure id="fig33-37" class="fig gallery">
<a href="img/sitzber-1898-p475-planck-concession.jpg"><img src="img/sitzber-1898-p475-planck-concession.jpg" alt="Page 475, 1898, section 26: Planck concedes that the proof of impossibility has a gap and that the theorem is false in its general form." width="985" height="1500"></a>
<figcaption><strong>Fig. 33.37.</strong> Page 475, 1898, section 26: Planck concedes that the proof of impossibility has a gap and that the theorem is false in its general form. <a href="https://archive.org/details/sitzungsberichte1898deut/page/n40">Internet Archive</a></figcaption>
</figure>

The fourth communication came 126 days after Boltzmann's third note. Its last section, § 26, quotes the sentence on absolute exclusion and takes it back. The condition that the exciting force must reverse with the motion is inessential for a reversal, “worauf Hr. L. Boltzmann inzwischen hingewiesen hat”, as Boltzmann had meanwhile pointed out. The whole field can be reversed without a reversal of the exciting force.[^337-20]

> “Aus diesem Grunde ist der an die Nichterfüllbarkeit einer unwesentlichen Bedingung geknüpfte Beweis der Unmöglichkeit lückenhaft und dem entsprechend auch der am Eingang dieses Paragraphen citirte Satz in seiner allgemeinen Form falsch.”

In this book's translation: for this reason the proof of impossibility, which was tied to the failure of an inessential condition, has a gap, and accordingly the theorem quoted at the start of this section is false in its general form. The paper prints Boltzmann's two functions (33.369) and states that to every process of radiation there is in fact a corresponding one that is its complete reversal.[^337-21]

**Natural radiation.** What takes the place of the theorem is a condition on the exciting wave. The wave is written as a sum of simple vibrations. The energy of the resonator, the paper finds, is not fixed by the intensity of this wave at the frequency of the resonator: it depends also on unknown amplitudes and phases of the single vibrations, so that a definite general relation between energy and intensity “garnicht existirt”, does not exist at all. To obtain one, Planck assumes that certain sums over the fast, unmeasurable parts of these quantities vanish (the equations (69) of the paper), and names the radiation that satisfies them:[^337-22]

> “eine jede Strahlung, welche diesen Gleichungen Genüge leistet, als »natürliche Strahlung«, dagegen jede andere als »auf den Resonator abgestimmt« bezeichnen”

(This book's translation: to call every radiation that satisfies these equations “natural radiation”, and every other one “tuned to the resonator”.) In modern words, the single vibrations of the exciting wave keep no fixed relation of phase that a resonator of this width could use. This is a condition that a wave may or may not meet. It is not a theorem about waves. With it the paper obtains the energy $U$ of the resonator from the intensity $I_0(t)$ of the exciting wave, when $I_0$ changes slowly:[^337-23]

$$
U=I_0(t)-\frac{1}{2\sigma\nu_0}\,\frac{dI_0}{dt}.\tag{33.371}
$$

Here $\nu_0$ is the frequency of the resonator, and $I_0$ is normed in the paper so that $U=I_0$ for a steady wave. The resonator lags behind a changing intensity, and the lag has a direction in time. From relations of this kind the paper shows for one special system, the resonator in the sphere, that a certain entropy of resonator and radiation together never decreases.[^337-24] §33.8 proves the balance of which (33.371) is the first approximation.

**Which motions are excluded.** The reversal of a ringing resonator shows what the condition rules out. Take the resonator equation of the second order, to which (33.368) reduces for weak damping, in the form $L\ddot f+\Gamma\dot f+Kf=E(t)$ with $\Gamma=2\sigma\nu_0L$ and $E$ the exciting force. Its energy $U=(Kf^2+L\dot f^2)/2$ changes by

$$
\frac{dU}{dt}=P_a-P_e,\qquad P_a=E\dot f,\qquad P_e=\Gamma\dot f^2,\tag{33.372}
$$

the power absorbed from the wave minus the power sent out. The reversed motion $f_u(t)=f(-t)$ solves the same equation with the force $E_u(t)=E(-t)-2\Gamma\dot f(-t)$, as substitution shows. Its absorbed power is therefore

$$
P_{a,u}(t)=-P_a(-t)+2P_e(-t).
$$

For the resonator that rings down with no exciting wave, $P_a=0$, so the reversed wave delivers twice the power that the resonator sends out. The energy grows. The power delivered is $4\sigma\nu_0$ times the energy of the resonator itself (by this book's average of $\dot f^2$ over a period, $P_e=2\sigma\nu_0U$ in the mean). A natural wave delivers a mean power fixed by its own intensity, whatever the resonator does. The reversed wave is fixed by the state of the resonator. It is therefore not natural radiation in the sense of the model of §33.8; this book has not tested it against the equations (69) of the paper. In a steady state, by contrast, the mean of $P_a$ equals the mean of $P_e$, so $P_{a,u}$ has the same mean as $P_a$, and the balance of energy does not tell the two directions apart. This agrees with the new theorem of the paper, which speaks of radiation of variable intensity:[^337-25]

> “Wenn ein Resonator zu irgend einer Zeit durch natürliche Strahlung von veränderlicher Intensität erregt wird, so ist der Eintritt des umgekehrten Vorgangs für alle späteren Zeiten absolut ausgeschlossen, so lange die erregende Welle die Eigenschaften der natürlichen Strahlung behält”.

(This book's translation: if a resonator is excited at some time by natural radiation of variable intensity, then the occurrence of the reversed process is absolutely excluded for all later times, so long as the exciting wave keeps the properties of natural radiation.) The last clause carries the weight. It fits the corollary of part 2: the set of natural motions is not closed under reversal.

**An objection that the paper raises and answers.** The clause has to hold for all later times. Planck saw no obstacle to assuming this, and raised an obvious doubt against it: the integral expressions on which all the calculations rest “unmöglich für alle Zeiten den Bedingungen (69) der natürlichen Strahlung entsprechen” (cannot possibly satisfy the conditions of natural radiation for all times); sooner or later they will fail them. The doubt, Planck answered, rests on a false premise. The integral expressions are approximations for limited times only, and a resonator given by frequency and damping alone does not have a definite solution for all times. So the doubt is no obstacle in principle. It gives a result instead: if irreversibility is to hold for all times in closed spaces, its ground must lie also in finer properties of the radiating centers, of which one could learn only by measuring the single vibrations.[^337-26] The answer removes the objection. It does not derive the hypothesis, and it gives no proof that any field keeps it for all times.

### Consequence

In 518 days, from February 1897 to July 1898, the source of the one-way change moved. In February 1897 it was to be the resonator, under equations without friction. In July 1897 it was a condition of finiteness at the center, which (33.364) shows to be met by the reversed motion too. In December 1897 it was a proof that rested on the reversal of the exciting force. In July 1898 it is a hypothesis about the radiation that comes in. Already on 17 June 1897 Boltzmann had written that pictures of dissipative phenomena made with electromagnetic waves would again need “der übrigens nicht neuen, sondern uralten Hypothese”, the hypothesis, not new but very old, that the initial states are ordered in a special way.[^337-3] Boltzmann's third point of November 1897, a most probable state of disorder that can be overturned only in exceptional cases, stands near to this hypothesis, but no print read here says that Planck took it from there. What Planck wrote in the journal version of the series, received in November 1899, is an analogy. In gas theory the second law is saved by a special hypothesis: “Es ist dies in der Ausdrucksweise von L. Boltzmann die Hypothese der „molecularen Unordnung“” (in Boltzmann's way of speaking, the hypothesis of molecular disorder), and natural radiation between mirror walls would probably meet a very similar difficulty, if asked to hold without limit and if one looked closer into the nature of the oscillators.[^337-27] In recollections of 1945 Planck wrote that Boltzmann had held a tone of irritation toward Planck, both in publications and in private correspondence, on account of the earlier dispute with Zermelo; no letter between them of these years was found for this book.[^337-28]

The second law of §31.8 and the theory of gases had disagreed about exceptions. The radiation of July 1898 has a law of one direction as well, and it rests on a premise about disorder that the equations do not supply. The premise can still be useful: (33.371) relates the energy of a resonator to the intensity of the wave that excites it. What remains is to relate that energy to the intensity of the radiation around the resonator, and to ask what entropy belongs to it. That is the work of 18 May 1899.

## 33.8 Berlin, 18 May 1899. An entropy for a resonator

### Situation

On 18 May 1899 the Berlin Academy met in general session, and Max Planck presented the fifth and last communication on irreversible processes of radiation. Its subject was no longer the hollow sphere of 1897 but arbitrary waves in a mirror cavity of any shape, with one resonator or with many at sufficient distances from each other. Planck announced at the start that the electromagnetic theory would be joined to the entropy of Clausius and would then give the laws of heat radiation, among them the law of the distribution of energy in the spectrum of the black body.[^338-1]

The resonator had a history of its own. In a paper of 21 March 1895 Planck had studied how a small resonator takes up and sends out waves, and wrote that the study had not been prompted by tasks of acoustics or of electricity in the narrower sense:[^338-2]

> “Dieselbe ist vielmehr angeregt worden durch die Frage nach den stationären Strahlungsvorgängen innerhalb eines mechanisch ruhenden Mediums, welches sich auf gleichmässiger constanter Temperatur befindet und von Körpern der nämlichen Temperatur umgeben ist.”

In this book's translation: it was prompted rather by the question of the steady processes of radiation inside a medium at mechanical rest, which is at a uniform constant temperature and surrounded by bodies of the same temperature. This is the cavity of Kirchhoff (§33.1). A second paper, of 20 February 1896, gave the equation of a resonator that is damped only by its own radiation. Neither paper relates the energy of the resonator to the density of the radiation around it.[^338-3] With the hypothesis of natural radiation of July 1898 (§33.7) Planck could now make that relation. Three weeks before 18 May, on 27 April, Planck had presented to the Academy Friedrich Paschen's measurements of cavity radiation, with the constant of Wien's distribution law (§33.6).[^338-22]

> **Question.** What does the entropy of a resonator have to be, so that its equilibrium with radiation gives a spectrum?

### Work

#### 1. The result, and its premises

The first result connects a small vibrating body with the radiation that surrounds it. Let $U$ be the mean energy of a resonator of frequency $\nu$, and $u_\nu$ the energy of the radiation per unit volume and unit frequency. Then

$$
u_\nu=\frac{8\pi\nu^2}{c^3}\,U.\tag{33.421}
$$

*Premises.* The resonator is a dipole that is small against the wavelength of its own vibration. Its motion is damped only by the radiation that it sends out, not by resistance. The damping is weak: its logarithmic decrement $\sigma$, a pure number, is small. The radiation is a stationary random field with a continuous spectrum near $\nu$; it is the same in all directions and has no preferred polarization. The relation then holds in the limit $\sigma\to0$. The damping drops out of it, so that $U$ does not depend on the size or make of the resonator. The print writes the relation in other letters; the form (33.421) is the modern one.

The relation will carry the next chapters. It turns the question of Kirchhoff, the function $u_\nu(T)$, into a question about one vibration with one energy.

#### 2. Planck's route

The paper starts from the equation of 1896 for the moment $f(t)$ of the dipole,[^338-4]

$$
\ddot f+2\sigma\nu\dot f+4\pi^2\nu^2 f=\frac{3c^3\sigma}{4\pi^2\nu}\,Z,\tag{33.422}
$$

where $Z$ is the component, along the dipole, of the electric field of the waves at the place of the resonator, and a dot means a derivative with respect to time. The energy of the resonator is[^338-5]

$$
\begin{gathered}
U=\tfrac12K f^2+\tfrac12L\dot f^2,\\
K=\frac{16\pi^4\nu^3}{3c^3\sigma},\\
L=\frac{4\pi^2\nu}{3c^3\sigma}.
\end{gathered}\tag{33.423}
$$

Here $K/L=4\pi^2\nu^2$, so the resonator has the frequency $\nu$. Multiplying (33.422) by $L\dot f$ gives $\dot U=Z\dot f-2\sigma\nu L\dot f^2$: the first term is the power taken from the field, the second the power sent out. The paper notes that the first can be negative, when $Z$ points against the current in the resonator.[^338-5]

The route then has these steps.

1. $Z$ is written as a Fourier integral over an arbitrarily long but finite time, and (33.422) is solved for each frequency, with a phase that changes fast near $\nu$.[^338-6]
2. The intensity $\mathfrak J_\nu$ of the exciting vibration is defined, a quantity that changes slowly with time. It is the part of the mean square of $Z$ that falls to a unit of frequency.[^338-7]
3. Natural radiation is assumed. The energy of the resonator contains products of the amplitudes and phase differences of two partial waves, quantities that change too fast to be measured. Planck introduces, as the nearest and probably only possible hypothesis, that in the integrals these products may be replaced by their slowly changing mean values, and calls every radiation that fits it “natural” radiation.[^338-8] The deviations from the means are, in a second wording, “klein und unregelmässig”, small and irregular.
4. The energy then obeys, equation (22) of the print,[^338-9]

$$
\frac{dU}{dt}+2\sigma\nu U=\frac{3c^3\sigma}{16\pi^2\nu}\,\mathfrak J_\nu.\tag{33.424}
$$

5. For a steady field, $U=3c^3\mathfrak J_\nu/32\pi^2\nu^2$. The paper sets this out in spaced type: at constant irradiation the energy of the resonator is proportional to the intensity of its own frequency in the exciting vibration and to the cube of the speed of light, and inversely to the square of the frequency, “aber unabhängig von der Dämpfung”, but independent of the damping.[^338-9]
6. The field at the resonator is made up of rays from all directions. Let $\mathfrak K_\nu$ be the intensity of one ray with one linear polarization. For rays without preferred direction or polarization, $\int\sin^2\theta\,d\Omega=8\pi/3$, and[^338-10]

$$
\mathfrak J_\nu=\frac{32\pi^2}{3c}\,\mathfrak K_\nu=\frac{4\pi}{3}\,u_\nu,\qquad u_\nu=\frac{8\pi}{c}\,\mathfrak K_\nu.\tag{33.425}
$$

7. In the steady state this gives $\mathfrak K_\nu=\nu^2U/c^2$, the print's equations (34) and (49), and with $u_\nu=8\pi\mathfrak K_\nu/c$ the relation (33.421).[^338-11]

The second form of $\mathfrak J_\nu$ in (33.425) has a direct reading: the mean square of one component of the field is a third of the mean square of the whole, and the latter is $4\pi$ times the energy density. Every step except the third is a calculation. The third is a hypothesis about the field.

#### 3. Where the hypothesis enters

The next two parts are this book's proof in modern form. It states a model of the field in full and then needs no other assumption.

*Model.* The exciting field is a sum of many waves of nearly the same spacing,

$$
Z(t)=\sum_k C_k\cos(2\pi\nu_kt-\vartheta_k),\tag{33.426}
$$

with fixed amplitudes $C_k$ and phases $\vartheta_k$ that are chosen independently and uniformly from 0 to $2\pi$. Averages over the choice of the phases are written $\langle\ \rangle$. The frequencies are so dense that sums over $k$ may be replaced by integrals, with $\sum_{\nu_k\in d\nu}C_k^2/2=S_E(\nu)\,d\nu$. The function $S_E$, the *spectral density* of the field, is nonnegative, bounded, and is continuous at the frequency of the resonator, written $\nu_0$ in this part and the next. The equivalent of $\mathfrak J_\nu$ is $S_E$.

The average of a product $\cos(2\pi\nu_kt-\vartheta_k)\cos(2\pi\nu_lt-\vartheta_l)$ over the phases is zero for $k\ne l$ and one half for $k=l$, at every instant. That is the whole use of the phases, and it is the point where natural radiation enters. One field with fixed phases loses the cross terms only in a mean over a time long against $1/|\nu_k-\nu_l|$. Over shorter times they stay, and the intensity fluctuates. Planck's hypothesis removes them at the level that a measurement can see.

#### 4. The steady relation, proved

Put a wave $\cos 2\pi\nu t$ on the right of (33.422). The steady solution is $f=\mathrm{Re}\,[H(\nu)e^{2\pi i\nu t}]$ with

$$
H(\nu)=\frac{3c^3\sigma/4\pi^2\nu_0}{4\pi^2(\nu_0^2-\nu^2)+4\pi i\sigma\nu_0\nu}.
$$

The equation is linear, so the steady solution for (33.426) is the sum of these, each wave with its own phase. The transient dies as $e^{-\sigma\nu_0t}$ and is taken to be gone. The phase average removes the cross terms in $f^2$ and in $\dot f^2$, and

$$
\begin{gathered}
\langle U\rangle\\
=\int_0^\infty S_E(\nu)\,|H(\nu)|^2\\
{}\times\frac{K+4\pi^2\nu^2L}{2}\,d\nu\\
=\frac{3c^3}{32\pi^2\nu_0^2}\\
{}\times\int_0^\infty S_E(\nu)\,w_\sigma(\nu)\,d\nu,
\end{gathered}\tag{33.427}
$$

where

$$
w_\sigma(\nu)=\frac{b_0}{\pi}\,\frac{\nu_0^2+\nu^2}{(\nu_0^2-\nu^2)^2+b_0^2\nu^2},\qquad b_0=\frac{\sigma\nu_0}{\pi}.
$$

The second form of (33.427) follows by inserting $H$, $K=4\pi^2\nu_0^2L$ and $L$; the letter $b_0$ is local and is not Planck's $b$.

**Lemma.** For $a>0$ and $b>0$ put $D=(a^2-x^2)^2+b^2x^2$. Then

$$
\int_0^\infty\frac{x^2\,dx}{D}=\frac{\pi}{2b},\qquad\int_0^\infty\frac{dx}{D}=\frac{\pi}{2a^2b}.\tag{33.428}
$$

*Proof.* Divide numerator and denominator of the first integrand by $x^2$: it is $1/[(x-a^2/x)^2+b^2]$. The substitution $x\to a^2/x$ turns the integral into $\int_0^\infty (a^2/x^2)\,dx/[(x-a^2/x)^2+b^2]$. Take the mean of the two forms. With $y=x-a^2/x$ one has $dy=(1+a^2/x^2)\,dx$, and $y$ runs from $-\infty$ to $\infty$, so the integral is $\tfrac12\int_{-\infty}^\infty dy/(y^2+b^2)=\pi/2b$. The same substitution $x\to a^2/x$ applied to the second integral turns it into $a^{-2}$ times the first. ∎

By (33.428), $\int_0^\infty w_\sigma\,d\nu=1$: the weight $w_\sigma$ is a probability density. For a flat spectrum, $S_E=s$, (33.427) gives $\langle U\rangle=3c^3s/32\pi^2\nu_0^2$ exactly, for every $\sigma$. This is step 5 of Planck's route.

**Theorem.** Under the premises of the model, $\langle U\rangle\to3c^3S_E(\nu_0)/32\pi^2\nu_0^2$ as $\sigma\to0$.

*Proof.* Choose $\delta>0$. Outside the interval $|\nu-\nu_0|<\delta$ the fraction $(\nu_0^2+\nu^2)/(\nu_0^2-\nu^2)^2$ has a finite integral, and there $w_\sigma$ is at most $b_0/\pi$ times this fraction. So the weight outside the interval tends to zero with $\sigma$. The difference $\int S_Ew_\sigma\,d\nu-S_E(\nu_0)$ is at most the largest value of $|S_E(\nu)-S_E(\nu_0)|$ inside the interval plus the bound of $S_E$ times twice the weight outside. The second part tends to zero, and the first can be made as small as desired by the choice of $\delta$. ∎

The field is isotropic and unpolarized, so the mean square of the component $Z$ is a third of $\langle\mathbf E^2\rangle$, frequency by frequency. For a superposition of travelling plane waves with independent phases, the electric and the magnetic parts of the energy are equal, and $u_\nu=\langle\mathbf E^2\rangle_\nu/4\pi$. Hence $S_E=4\pi u_\nu/3$, as in (33.425), and the theorem reads $U=c^3u_\nu/8\pi\nu^2$. This is (33.421). ∎

#### 5. The balance of a resonator

The relation (33.421) is for a steady field. Equation (33.424) says more: how the energy follows a field whose intensity changes slowly. The following proof of it is again this book's.

*Premises.* Replace the field $Z$ by white noise whose intensity is that of $Z$ near the frequency $\nu$ of the resonator; this is an idealization for a spectrum that is flat over a band much wider than $\sigma\nu$. Its values at different times are independent, and it delivers in a short time $dt$ a random push $\int Z\,dt$ with mean zero and variance $\tfrac12\mathfrak J(t)\,dt$. The intensity $\mathfrak J(t)$, the one-sided spectral density, changes little during one period. The push in $(t,t+dt)$ is independent of the earlier motion of the resonator.

By (33.422) the push changes the velocity $\dot f$ by $\Delta=A\int Z\,dt$, with $A=3c^3\sigma/4\pi^2\nu$. The change of $\tfrac12L\dot f^2$ is $L\dot f\Delta+\tfrac12L\Delta^2$. The first term has mean zero, because the push is independent of $\dot f$. The second has the mean $\tfrac14LA^2\mathfrak J\,dt$. Since $LA=1$, the mean power delivered is $A\mathfrak J/4$, and

$$
\frac{d\langle U\rangle}{dt}=\frac{3c^3\sigma}{16\pi^2\nu}\,\mathfrak J(t)-2\sigma\nu L\,\langle\dot f^2\rangle.\tag{33.429}
$$

This is exact in the model. The power delivered is fixed by the field and does not depend on what the resonator is doing, in contrast with the reversed wave of §33.7. It remains to replace $L\langle\dot f^2\rangle$ by $\langle U\rangle$. In a weakly damped oscillation the two forms of energy, $\tfrac12L\dot f^2$ and $\tfrac12Kf^2$, have equal means over a period, up to terms of the order of $\sigma$. So for means over a period (33.429) becomes (33.424) with an error of relative order $\sigma$. ∎

With isotropic radiation, (33.425) turns (33.424) into the form on p. 460 of the print, $\dot U+2\sigma\nu U=2c^2\sigma\mathfrak K_\nu/\nu$.[^338-10] The energy approaches the value set by the field with the time constant $1/2\sigma\nu$. It does so from above and from below. This is the one-way behavior that §33.7 was looking for, and it rests on the independence of the pushes from the past.

#### 6. An entropy, by definition

<figure id="fig33-38" class="fig gallery">
<a href="img/sitzber-1899-p465-entropy.jpg"><img src="img/sitzber-1899-p465-entropy.jpg" alt="Page 465, 1899: the entropy of a resonator, Planck’s equation (41)." width="976" height="1500"></a>
<figcaption><strong>Fig. 33.38.</strong> Page 465, 1899: the entropy of a resonator, Planck’s equation (41). <a href="https://archive.org/details/sitzungsberichte1899deutsch/page/n522">Internet Archive</a></figcaption>
</figure>

The paper now turns to entropy. It assigns to every resonator an entropy $S$ and to every ray an entropy that travels with it, and adds them up. For the resonator it does not derive the function. It defines it:[^338-12]

> “Die Entropie $S$ eines Resonators mit der Schwingungszahl $\nu$ und der Energie $U$ definiren wir folgendermaassen”

(This book's translation: we define the entropy $S$ of a resonator of frequency $\nu$ and energy $U$ as follows):

$$
S=-\frac{U}{a\nu}\,\ln\frac{U}{e\,b\,\nu},\tag{33.430}
$$

where $a$ and $b$ are two universal positive constants and $e$ is the base of the natural logarithms, put in for convenience only. For a ray of one linear polarization the entropy intensity is $\mathfrak L_\nu=-(\mathfrak K_\nu/a\nu)\ln(c^2\mathfrak K_\nu/eb\nu^3)$. With $\mathfrak K_\nu=\nu^2U/c^2$ this is $(\nu^2/c^2)\,S(U)$: the ray carries the entropy of the resonator that is in balance with it, times the number $\nu^2/c^2$.[^338-12]

**Why it can serve as an entropy.** The paper proves that the total entropy of resonators and radiation never decreases in the processes of this theory, which it calls far from the most general; the proof uses the convex shape of $x\ln x$.[^338-13] The case that shows the mechanism is this book's.

*Premises.* A mirror cavity holds, per unit volume, $n$ resonators of frequency $\nu$ with all orientations, far from each other. The radiation stays homogeneous, isotropic and unpolarized, and its density $u_\nu$ is nearly constant over a narrow band $\Delta\nu$ with which the resonators exchange energy, and the exchanged energy is spread evenly over the band. The band holds $u_\nu\Delta\nu$ energy per unit volume.

Write $u_\nu=8\pi\nu^2V/c^3$. Then $V$ is the energy that a resonator would have in balance with the present radiation, and by (33.424) $\dot U=2\sigma\nu\,(V-U)$. The entropy per volume of the radiation in the band is $(8\pi\nu^2/c^3)\,S(V)\,\Delta\nu$, so its change is $S'(V)$ times the change of its energy. Energy is conserved, so the radiation loses $n\,dU$. The total entropy therefore changes at the rate $n\dot U\,[S'(U)-S'(V)]$, and with $S'(U)=-(1/a\nu)\ln(U/b\nu)$,

$$
\frac{dS_t}{dt}=\frac{2\sigma n}{a}\,(V-U)\,\ln\frac{V}{U}\;\ge0.\tag{33.431}
$$

The product is zero only for $U=V$, the balance (33.421). ∎

The proof uses only that $S'$ falls as $U$ grows. It applies therefore also to the more general family that Planck writes down later in the paper.

#### 7. The equilibrium, and the distribution law

<figure id="fig33-39" class="fig drawn">
<a href="fig/entropy-slope.svg"><img src="fig/entropy-slope.svg" alt="Above, the entropy of one resonator against its energy, with a top at the energy b nu. Below, the slope of that curve, which falls through zero there." width="600" height="750"></a>
<figcaption><strong>Fig. 33.39.</strong> Modern reconstruction of (33.430) and its slope, in units of b and a. The slope is the inverse temperature; it vanishes at U = bν, the limit of infinite temperature. </figcaption>
</figure>

At the maximum of the total entropy, a small transfer of energy from one resonator to another, of the same or another frequency, leaves the total unchanged. So $dS/dU$ has the same value for all of them. The paper calls this common value $1/\vartheta$, and later identifies $\vartheta$ with the absolute temperature $T$.[^338-14] From (33.430),

$$
\frac1T=\frac{dS}{dU}=-\frac{1}{a\nu}\ln\frac{U}{b\nu},\qquad U=b\nu\,e^{-a\nu/T}.\tag{33.432}
$$

The factor $e$ in (33.430) serves to cancel the 1 that the derivative produces. With (33.421),

$$
u_\nu=\frac{8\pi b\,\nu^3}{c^3}\,e^{-a\nu/T}.\tag{33.433}
$$

This has the form (33.181), $\nu^3g(\nu/T)$ with $g(x)=(8\pi b/c^3)e^{-ax}$. It is the distribution law (33.241) with $c_2=ac$ and $C=8\pi bc$. Per wavelength, the unpolarized intensity is $E_\lambda=(2c^2b/\lambda^5)\,e^{-ac/\lambda T}$, the paper's equation (55):[^338-15]

> “Diess ist genau das von Hrn. W. Wien aufgestellte Energievertheilungsgesetz”

(This book's translation: this is exactly the law of the distribution of energy set up by Mr. W. Wien.) The paper adds that the law had been shown to hold, at least very nearly, by Paschen, by Paschen and Wanner, and by Lummer and Pringsheim.[^338-15]

One limit of the argument must be said. The resonators are linear and at rest, so each frequency keeps its own energy: a resonator sends out at the frequency at which it takes in. In the model of part 6 no process can move energy from frequency $\nu$ to another. The equality of $1/T$ across frequencies is the condition for the largest entropy at a given total energy, and the paper states it by means of an imagined transfer.[^338-14] These resonators do not carry it out. This remark is this book's. In Kirchhoff's cavity the exchange between frequencies needs a body that can make it.

**The whole radiation.** Integrate (33.433) with $\int_0^\infty x^3e^{-x}dx=6$, and the entropy of the rays in the same way:

$$
u=\frac{48\pi b}{c^3a^4}\,T^4,\qquad s=\frac{64\pi b}{c^3a^4}\,T^3.\tag{33.434}
$$

Then $s=4u/3T$, as (33.121) requires.[^338-16] So the entropy of the resonators agrees with the thermodynamics of radiation of 1884 (§33.3), and the identification of $\vartheta$ with $T$ is consistent: $ds=du/T$.

#### 8. The claim of necessity

The last step is the largest claim. Wien, Planck wrote, had derived the law from assumptions on the number of radiating centers in unit volume and on their speeds (§33.5). In the new theory these play no part, and the law appears as a necessary consequence of the definition of the entropy.[^338-17] The question whether the law is necessary is thus the question whether the definition is. Planck told of a search:

> “Ich habe mich wiederholt bemüht, den Ausdruck (41) […] so abzuändern bez. zu verallgemeinern, dass er immer noch allen theoretisch wohlbegründeten elektromagnetischen und thermodynamischen Gesetzen Genüge leistet, aber es ist mir diess nicht gelungen.”

In this book's translation: I have repeatedly tried to change or generalize the expression (41) so that it still satisfies all well-founded electromagnetic and thermodynamic laws, but I have not succeeded. As an example Planck took $S=-(U/f(\nu))\ln(U/\varphi(\nu))$ with two unknown positive functions $f$ and $\varphi$ of the frequency. The entropy still increases, and the equilibrium becomes $U=(\varphi/e)\,e^{-f/T}$. This is the form at which Wien had arrived, and from which Wien had shown that the special form follows.[^338-17] The step can be proved in two lines. By (33.421) and (33.181), $\nu^2\varphi(\nu)e^{-f(\nu)/T}$ is a fixed multiple of $\nu^3g(\nu/T)$. Put $T=\nu/x$ and take the logarithm:

$$
\ln\frac{\varphi(\nu)}{\nu}-x\,\frac{f(\nu)}{\nu}=\ln g(x)+\mathrm{const}.\tag{33.435}
$$

The right side does not contain $\nu$. Comparing two values of $x$ shows that $f/\nu$ is constant, and then $\varphi/\nu$ is constant: $f=a\nu$, $\varphi=eb\nu$. So within this family the displacement law leaves only (33.430). The family is a choice. The search changes two functions inside the shape $U\ln U$; the paper states that any form of the distribution law that departs from the form with the two functions $f$ and $\varphi$ leads to contradictions with the increase of entropy, and prints no proof of it.[^338-17] The conclusion is put as a belief that the search compels:[^338-18]

> “Ich glaube hieraus schliessen zu müssen, dass die im §17 gegebene Definition der Strahlungsentropie und damit auch das Wien'sche Energievertheilungsgesetz eine nothwendige Folge der Anwendung des Princips der Vermehrung der Entropie auf die elektromagnetische Strahlungstheorie ist und dass daher die Grenzen der Gültigkeit dieses Gesetzes, falls solche überhaupt existiren, mit denen des zweiten Hauptsatzes der Wärmetheorie zusammenfallen.”

In this book's translation: I believe I must conclude from this that the definition of the entropy of radiation given in § 17, and with it Wien's law of the distribution of energy, is a necessary consequence of applying the principle of the increase of entropy to the electromagnetic theory of radiation, and that therefore the limits of validity of this law, if any exist at all, coincide with those of the second law of the theory of heat. The further experimental test of the law, the paper adds, gains thereby all the more interest in principle.[^338-18]

#### 9. Two constants from two measurements

<figure id="fig33-40" class="fig gallery">
<a href="img/sitzber-1899-p479-constants.jpg"><img src="img/sitzber-1899-p479-constants.jpg" alt="Page 479, 1899: the constants a and b and the section on natural units." width="976" height="1500"></a>
<figcaption><strong>Fig. 33.40.</strong> Page 479, 1899: the constants a and b and the section on natural units. <a href="https://archive.org/details/sitzungsberichte1899deutsch/page/n536">Internet Archive</a></figcaption>
</figure>

The constants $a$ and $b$ are not derived. They are computed from two measurements.[^338-19]

*First datum.* Ferdinand Kurlbaum had found in 1898 that 1 cm² of a black body at 100 °C sends into the air each second 0.01763 gram calories more than at 0 °C. By (33.434) the emission of a surface, $cu/4$, is $12\pi bT^4/c^2a^4$. With $c=3\cdot10^{10}$ cm/s and $419\cdot10^5$ erg for one calorie,

$$
\begin{gathered}
\frac{12\pi b}{c^2a^4}\,(373^4-273^4)\\
=0.01763\cdot419\cdot10^5,\\
\frac{b}{a^4}=1.278\cdot10^{15}.
\end{gathered}\tag{33.436}
$$

*Second datum.* Paschen's constant of the exponent, $c_2=14455$ μ·degree (absolute), the mean of the best observations. With $c_2=ac$ it gives $a=0.4818\cdot10^{-10}$ s·degree (absolute), and then $b=6.885\cdot10^{-27}$ erg·s. From the printed inputs this book computes $b=6.8867\cdot10^{-27}$, higher by 2.5 parts in 10,000; the difference is a rounding.

The paper prints no uncertainty for $a$ or $b$. Paschen had estimated the largest possible error of $c_2$ at 40 (§33.6). Since $b$ goes as $a^4$, this alone is 1.1 percent in $b$. The choice of the measurement matters more. With 14395, five times the displacement constant of Lummer and Pringsheim of February 1899, $b$ becomes $6.773\cdot10^{-27}$; with 14955, their second value of the same paper, $7.890\cdot10^{-27}$. Both numbers are this book's. In later letters, $b$ is Planck's constant $h$ and $a$ is $h/k$; the present values differ from those of 1899 by 3.9 and 0.4 percent. In the paper of 1899, $b$ is a constant in a formula for an entropy.

**Natural units.** With the speed of light $c$ and the constant of gravitation $f=6.685\cdot10^{-8}$ cm³/(g·s²), the two constants fix units of length, mass, time and temperature:[^338-20]

$$
\begin{aligned}
\sqrt{\frac{bf}{c^3}}&=4.13\cdot10^{-33}\ \mathrm{cm},\\
\sqrt{\frac{bc}{f}}&=5.56\cdot10^{-5}\ \mathrm g,\\
\sqrt{\frac{bf}{c^5}}&=1.38\cdot10^{-43}\ \mathrm s,\\
a\sqrt{\frac{c^5}{bf}}&=3.50\cdot10^{32}\ {}^\circ\mathrm C.
\end{aligned}
\tag{33.437}
$$

The letter $f$ is here the constant of gravitation, not the dipole moment. Since these units do not depend on any special body or substance, the paper says, they keep their meaning “für alle Zeiten und für alle, auch ausserirdische und aussermenschliche Culturen”, for all times and for all cultures, including extraterrestrial and non-human ones, and can therefore be called “natural units of measure”. They keep it as long as the laws of gravitation, of the travel of light in empty space and the two laws of heat hold.[^338-20]


<figure id="fig33-41" class="fig gallery">
<a href="img/sitzber-1899-p480-units.jpg"><img src="img/sitzber-1899-p480-units.jpg" alt="Page 480: the natural units of length, mass, time and temperature." width="985" height="1500"></a>
<figcaption><strong>Fig. 33.41.</strong> Page 480: the natural units of length, mass, time and temperature. <a href="https://archive.org/details/sitzungsberichte1899deutsch/page/n537">Internet Archive</a></figcaption>
</figure>
### Consequence

The number of 18 May 1899 was issued in print on 1 June. It joins a relation that is proved, (33.421), to an entropy that is defined, (33.430). From the two follow Wien's distribution law and the fourth power with the right relation between energy and entropy; two measurements fix the two universal constants. The relation holds under premises of the model, with natural radiation as one of them. The entropy is a choice that the search of § 23 supports and does not prove.

After 18 May and before the journal version was received on 7 November 1899, Boltzmann made a remark to Planck by word of mouth. A footnote to the deduction of the intensity $\mathfrak J_\nu$ says that the deduction had been somewhat changed from the account of 18 May, “Dank einer mündlichen Bemerkung des Hrn. Boltzmann” (thanks to an oral remark of Mr. Boltzmann). The footnote gives no place and no day.[^338-21] The same version lists the measurements that confirm the law, and a footnote added in proof says that the last three works it cites, those of Lummer and Pringsheim, of Beckmann and of Rubens, find deviations from Wien's law.[^338-23]

The measurements of the Reichsanstalt were now a test of Wien's law and, if the claim holds, of the second law too. The question that the claim leaves open for a reader is whether the increase of entropy leaves no other function for the entropy of a resonator.

## 33.9 Berlin, 2 February to March 1900. The premise that the second law does not give

### Situation

<figure id="fig33-42" class="fig gallery">
<a href="img/vdpg-1900-p37-minutes.jpg"><img src="img/vdpg-1900-p37-minutes.jpg" alt="Page 37 of the Verhandlungen, 1900: the minutes of 2 February with Thiesen, Pringsheim and Planck." width="1002" height="1500"></a>
<figcaption><strong>Fig. 33.42.</strong> Page 37 of the <em>Verhandlungen</em>, 1900: the minutes of 2 February with Thiesen, Pringsheim and Planck. <a href="https://archive.org/details/verhandlungende01goog/page/n47">Internet Archive</a></figcaption>
</figure>

In May 1899 Max Planck had held that Wien's distribution law is a necessary consequence of the increase of entropy (§33.8). The ground was a search that had found no other entropy for a resonator. The measurements had meanwhile shown a drift. Lummer and Pringsheim had found on 3 February 1899, before that claim, that the constants of the formula, taken from their cavity, drifted with the wavelength, and on 3 November 1899, after it, they wrote that the deviations between theory and observation were of a systematic nature, and that it had been made probable that they did not rest on accidental errors of observation (§33.6).

The German Physical Society met on 2 February 1900 with E. Warburg in the chair. After a remark on heat conduction by H. Diesselhorst, M. Thiesen spoke on the law of black radiation, and Pringsheim gave an account of experiments made with Lummer on the radiation of the black body and of platinum at long waves. Planck followed. The minutes say that Planck discussed at length, in connection with the two lectures before, the premises of the theory of radiation, and told of[^339-1]

> “eine neuerdings von ihm gefundene direkte Deduktion der Strahlungs-Entropie aus dem zweiten Hauptsatz der Thermodynamik”

(this book's translation: a direct deduction of the entropy of radiation from the second law of thermodynamics, which Planck had lately found), to be published soon. The minutes give no formula.

Thiesen's lecture was printed separately. It writes the law of §33.4 as $E=T^5\psi[\lambda T]$, notes that Wien does not give it this form, and says what the law achieves:[^339-2]

> “Zunächst wird dadurch die Funktion $E$ von zwei Variabeln auf die Funktion $\psi$ von nur einer Variable zurückgeführt”

(this book's translation: first, the function $E$ of two variables is thereby reduced to the function $\psi$ of only one variable). This was how far thermodynamics and Maxwell's theory had brought Kirchhoff's question of 1859. One function of one variable was left.

> **Question.** Does the increase of entropy fix the entropy of a resonator?

### Work

#### 1. Why Planck went back

<figure id="fig33-43" class="fig gallery">
<a href="img/annalen-1900-p731-correction.jpg"><img src="img/annalen-1900-p731-correction.jpg" alt="Page 731: Planck corrects an earlier remark." width="906" height="1500"></a>
<figcaption><strong>Fig. 33.43.</strong> Page 731: Planck corrects an earlier remark. <a href="https://archive.org/details/sim_annalen-der-physik_1900_1_4/page/n110">Internet Archive</a></figcaption>
</figure>

The paper that carries out the deduction is signed “Berlin, März 1900” and reached the *Annalen der Physik* on 22 March. It begins with the claim of the year before. The failed attempts to change the expression for the entropy had led to the view that it, and Wien's distribution law with it, are necessary. Since then, the paper says, Paschen's newest observations had again confirmed the law in essentials, while Lummer and Pringsheim had found divergences at longer waves so large that Thiesen had put another formula in its place.[^339-3] Planck drew no verdict from this:[^339-4]

> “Obschon nun ein Conflict zwischen Beobachtung und Theorie wohl erst dann als zweifellos constatirt gelten kann, wenn die Zahlen der verschiedenen Beobachter miteinander hinreichend übereinstimmen, so bildete die zwischen den Beobachtern schwebende Frage doch auch für mich eine Anregung”

(this book's translation: although a conflict between observation and theory can be taken as established beyond doubt only when the numbers of the different observers agree well enough with one another, the question pending between the observers was nevertheless a stimulus for me too) to set out the premises of the theory and to test them more sharply. The plan was to drop one thing, the definition of the entropy that had been put in without argument, and to compute the entropy instead.

#### 2. The premises

*The resonator and the field.* The resonator is that of §33.8: small against the wavelength, damped only by its own radiation, with a small logarithmic decrement $\sigma$. The field is natural radiation. A single resonator can then have an entropy, because its motion is not one simple oscillation but many of nearly the same period, or one with an irregularly changing phase:[^339-5]

> “In jedem Falle kann man von einer Unordnung, also auch von einer Entropie und einer Temperatur des Resonators sprechen.”

(This book's translation: in either case one can speak of a disorder, and hence also of an entropy and a temperature of the resonator.) The word points to the molecular disorder of Boltzmann's theory of gases, with which Planck had compared natural radiation (§33.7).

*The energy.* Around the resonator, take in the solid angle $d\Omega$ the two rays that fall on it with linear polarizations at right angles, of intensities $\mathfrak K$ and $\mathfrak K'$, and the two that leave on the other side, $\mathfrak K''$ and $\mathfrak K'''$. All are intensities per unit frequency at the resonator's frequency $\nu$. With $\theta$ the angle between ray and resonator, and $\omega$ the angle between the electric field of the ray $\mathfrak K$ and the normal of the plane through ray and axis,[^339-6]

$$
\frac{dU}{dt}+\frac{3c^2\sigma}{4\pi\nu}\int d\Omega\,(\mathfrak K''+\mathfrak K'''-\mathfrak K-\mathfrak K')=0,\tag{33.481}
$$

$$
\begin{gathered}
\mathfrak K''=\mathfrak K\cos^2\omega\\
{}+\mathfrak K'\sin^2\omega,\\
\mathfrak K'''=\cos^2\theta\\
{}\times(\mathfrak K\sin^2\omega+\mathfrak K'\cos^2\omega)\\
{}+\frac{\nu^2U}{c^2}\sin^2\theta.
\end{gathered}\tag{33.482}
$$

The wave whose electric field is across the resonator passes by. The other wave keeps the share $\cos^2\theta$ and receives in exchange the share $\sin^2\theta$ of $\nu^2U/c^2$, the intensity that would be in balance with the resonator.

*The entropy.* The resonator has an entropy $S$, a function of its energy $U$ and of $\nu$. A ray has an entropy intensity $\mathfrak L$, a function of $\mathfrak K$ and $\nu$. Both functions are unknown. The entropies add, so the change of the total entropy $S_t$ that the resonator causes in the time $dt$ is

$$
\begin{gathered}
dS_t=dS+\frac{3c^2\sigma}{4\pi\nu}\,dt\\
{}\times\int d\Omega\,(\mathfrak L''+\mathfrak L'''-\mathfrak L-\mathfrak L').
\end{gathered}\tag{33.483}
$$

*The second law.* $dS_t$ is never negative.

*Smoothness.* $S$ and $\mathfrak L$ have continuous second derivatives. This premise is this book's way of saying what the paper uses when it expands in a Taylor series.

#### 3. What the second law gives

Take a field that does not change in time, is unpolarized and is the same in all directions, $\mathfrak K=\mathfrak K'=\mathfrak K_0$. By (33.482), $\mathfrak K''=\mathfrak K_0$. Write $U_0=c^2\mathfrak K_0/\nu^2$ for the energy in balance with this field, and let the resonator have a little more or less, $U=U_0+\Delta U$. Then[^339-7]

$$
\begin{gathered}
dU=-2\sigma\nu\,\Delta U\,dt,\\
\mathfrak K'''=\mathfrak K_0\\
{}+\frac{\nu^2}{c^2}\sin^2\theta\,\Delta U.
\end{gathered}\tag{33.484}
$$

Only $\mathfrak L'''$ differs from the entropy intensity of the incoming rays. Expand it to the second order in $\Delta U$ and integrate with $\int\sin^2\theta\,d\Omega=8\pi/3$ and $\int\sin^4\theta\,d\Omega=32\pi/15$. Expand $dS=S'(U)\,dU$ about $U_0$ as well. The result is

$$
\begin{gathered}
dS_t=dU\,\bigg[S'(U_0)-\frac{d\mathfrak L}{d\mathfrak K}\\
{}+\bigg(S''(U_0)\\
{}-\frac{2\nu^2}{5c^2}\frac{d^2\mathfrak L}{d\mathfrak K^2}\bigg)\Delta U\bigg],
\end{gathered}\tag{33.485}
$$

with the derivatives of $\mathfrak L$ taken at $\mathfrak K_0$. The sign of $dU$ is opposite to that of $\Delta U$, and $\Delta U$ may have either sign and be as small as one likes. The first term in the bracket therefore makes $dS_t$ negative for one of the two signs, unless it vanishes. So the second law requires $d\mathfrak L/d\mathfrak K=S'(U_0)$ at $\mathfrak K_0$.

One more premise enters here: such stationary fields exist for every $U_0$ in an interval. Then the equality holds for every $\mathfrak K$ in the corresponding interval, and it may be integrated and differentiated:

$$
\mathfrak L(\mathfrak K)=\frac{\nu^2}{c^2}\,S\!\left(\frac{c^2\mathfrak K}{\nu^2}\right),\qquad\frac{d^2\mathfrak L}{d\mathfrak K^2}=\frac{c^2}{\nu^2}\,S''.\tag{33.486}
$$

A constant of integration has no physical meaning and is left out. This is the relation between ray and resonator that §33.8 had found in the definitions; here it follows. Put into (33.485), with $\Phi=-\tfrac35S''$,

$$
dS_t=\tfrac35\,S''(U)\,dU\,\Delta U=-\Phi(U)\,dU\,\Delta U.\tag{33.487}
$$

The paper writes $f(U)$ for $\Phi(U)$. Since $dU\,\Delta U$ is negative, the second law requires $\Phi\ge0$, and $\Phi>0$ is sufficient.[^339-8] The entropy of a resonator must be a concave function of its energy.

**The factor 3/5.** The balance of §33.8 gave, near equilibrium, $S''\,dU\,\Delta U$ without this factor. The two calculations follow the emitted energy differently. There the radiation was one isotropic state, the same for the rays that arrive and the rays that leave, which changed only by the little that passes in $dt$, so that the first derivative of the ray entropy was enough. Here the arriving rays are the stationary field, and the rays that leave carry the whole excess, with the pattern $\sin^2\theta$. Their second derivative enters and takes away $2/5$ of the term. The sign is the same in both.

#### 4. Nothing more follows

<figure id="fig33-44" class="fig gallery">
<a href="img/annalen-1900-p730-planck.jpg"><img src="img/annalen-1900-p730-planck.jpg" alt="Page 730 of the Annalen, 1900: equations (12) and (13), and the sentence that the increase of entropy alone allows no further conclusion." width="941" height="1500"></a>
<figcaption><strong>Fig. 33.44.</strong> Page 730 of the <em>Annalen</em>, 1900: equations (12) and (13), and the sentence that the increase of entropy alone allows no further conclusion. <a href="https://archive.org/details/sim_annalen-der-physik_1900_1_4/page/n109">Internet Archive</a></figcaption>
</figure>

Here the paper takes back a sentence:[^339-9]

> “Weitere Schlüsse auf den Wert der Entropie lassen sich aus dem Satze der Entropievermehrung allein nicht ziehen, weder in dem hier betrachteten speciellen, noch in dem allgemeineren Falle, dass sich der Resonator in einem beliebigen Strahlungsfelde befindet.”

(This book's translation: no further conclusions about the value of the entropy can be drawn from the principle of the increase of entropy alone, neither in the special case considered here nor in the more general case that the resonator is in an arbitrary field of radiation.) Every positive $\Phi$, the paper states, makes the general change (33.483) positive; the proof would take too much space. A footnote says that Thiesen's formula satisfies the condition too. The paper concludes that the remark in the last but one paragraph of § 23 of the earlier work needs a correction.[^339-9] In the journal version of that work the paragraph states that every distribution law that departs from the form with two free functions of the frequency, at which Wien had first arrived, leads to contradictions with the increase of entropy. The claim of necessity rested on it.[^339-10]

The proof that the paper does not print is short. It is this book's.

**Theorem.** In the natural field of the paper, let $S$ be concave and differentiable for positive energies, let $\mathfrak L$ be given by (33.486), let $U$ be positive, and let the intensities in all directions lie between two positive bounds. Then $dS_t\ge0$ in (33.483), for all such rays.

*Proof.* Measure each ray by the resonator energy that would balance it: $x=c^2\mathfrak K/\nu^2$, and likewise $x'$, $x''$, $x'''$. Put $z=x\sin^2\omega+x'\cos^2\omega$, the part that the resonator can take up. Then (33.482) reads $x''+z=x+x'$ and $x'''=z\cos^2\theta+U\sin^2\theta$. So (33.481) becomes

$$
\frac{dU}{dt}=-\frac{3\sigma\nu}{4\pi}\int d\Omega\,\sin^2\theta\,(U-z),\tag{33.488}
$$

and (33.483) becomes

$$
\begin{gathered}
\frac{dS_t}{dt}=S'(U)\,\frac{dU}{dt}\\
{}+\frac{3\sigma\nu}{4\pi}\int d\Omega\,\big[S(x'')\\
{}+S(x''')-S(x)-S(x')\big].
\end{gathered}\tag{33.489}
$$

Concavity is used three times. For the two weighted means $x''$ and $z$ of $x$ and $x'$ it gives, on adding, $S(x'')+S(z)\ge S(x)+S(x')$. For the weighted mean $x'''$ of $z$ and $U$ it gives $S(x''')\ge\cos^2\theta\,S(z)+\sin^2\theta\,S(U)$. Together,

$$
S(x'')+S(x''')-S(x)-S(x')\ge\sin^2\theta\,\big[S(U)-S(z)\big].
$$

Last, a concave function lies below its tangent, $S(z)\le S(U)+S'(U)(z-U)$, so the right side is at least $S'(U)\sin^2\theta\,(U-z)$. By (33.488) the integral in (33.489), with its factor, is then at least $-S'(U)\,dU/dt$. Hence $dS_t/dt\ge0$. ∎

So the increase of entropy, for this resonator in any natural field whose intensities lie between two positive bounds, holds for every concave $S$. It chooses none of them.

#### 5. The new premise

To fix the function the paper turns to many resonators. Put $n$ resonators, equal in all respects, into the stationary field, and let the same processes run in each, independently. Their energy, its excess and its change are $U_n=nU$, $\Delta U_n=n\,\Delta U$ and $dU_n=n\,dU$, and their entropy is $S_n=nS$. The paper first rejects a tempting guess, that $S_n$ depends on $U_n$ as $S$ does on $U$: no physical reason supports it, since an entropy by itself has no physical meaning. Only its increase has one. The premise is then laid on the increase:[^339-11]

> “Denn der notwendige physikalische Zusammenhang zwischen Energieänderung und Entropievermehrung würde wohl kaum begreiflich erscheinen, wenn man nicht annehmen wollte, dass die Entropievermehrung bei der betrachteten Strahlung der $n$ Resonatoren vollständig bestimmt ist durch ihre Energie $U_n$, deren Abweichung $\Delta U_n$ vom stationären Wert, und die in der Zeit $dt$ erfolgende Energieänderung $dU_n$, und dass infolge dessen die Grösse der Entropievermehrung auch dann erhalten wird, wenn man in den Ausdruck (13) überall $U_n$ statt $U$ setzt.”

In this book's translation: for the necessary physical connection between change of energy and increase of entropy would hardly be conceivable if one were unwilling to assume that the increase of entropy in the radiation of the $n$ resonators considered is completely determined by their energy $U_n$, its deviation $\Delta U_n$ from the stationary value and the change of energy $dU_n$ in the time $dt$, and that in consequence the amount of the increase is obtained also by putting $U_n$ everywhere for $U$ in expression (13). Expression (13) of the print is (33.487).

The increase is also $n$ times that of one resonator. The two expressions give $dU_n\,\Delta U_n\,\Phi(U_n)=n\,dU\,\Delta U\,\Phi(U)$, that is, for every whole number $n$ and every $U>0$,

$$
\Phi(nU)=\frac{\Phi(U)}{n}.\tag{33.490}
$$

**Solution.** The paper states that the solution is a constant divided by $U$, and notes that the restriction to whole $n$ does no harm. The proof uses that $\Phi$ is continuous, which the premise of smoothness gives. Apply (33.490) at $U/n$ to get $\Phi(U/n)=n\,\Phi(U)$. Then at $mU/n$ it gives $\Phi(mU/n)=(n/m)\,\Phi(U)$ for all whole $m$ and $n$. So $\Phi(q)=\Phi(1)/q$ for rational $q$, and by continuity for all positive $q$. ∎ Two integrations of $\tfrac35S''=-\Phi$ then give, with positive $\alpha$ and $\beta$ that may depend on $\nu$, and without an additive constant,

$$
S=-\alpha U\ln(\beta U).\tag{33.491}
$$

With the definition of temperature, $1/T=dS/dU=-\alpha\ln(\beta eU)$, the balance energy is $U=e^{-1/\alpha T}/\beta e$. This is the family that §33.8 reached by trial. By (33.421) and the displacement law (33.181), $1/\alpha$ and $1/\beta$ are proportional to $\nu$: $1/\alpha=a\nu$, $1/\beta=eb\nu$. The paper draws the conclusion:[^339-12]

> “und damit stellen die Gleichungen (14) und (15) genau die von mir früher unvermittelt eingeführten Definitionen der Resonatorentropie $S$ und der strahlenden Entropie $\mathfrak L$ vor”

(this book's translation: and thereby equations (14) and (15) represent exactly the definitions of the entropy $S$ of the resonator and of the radiant entropy $\mathfrak L$ that I had earlier introduced without derivation). The same constants $a$ and $b$ are printed again. Wien's distribution law was kept, and its ground was changed. Planck wrote that the view of the expression had been made firmer still, even if the reasons that support it had in part somewhat shifted.[^339-13]

#### 6. The premise that the second law does not give

The test of the premise is this book's. It needs only what the second law and the independence of the resonators give.

For $n$ independent resonators that share their energy equally, $S_n(x)=n\,S(x/n)$, where $x$ is the total energy. Hence $S_n''(x)=S''(x/n)/n$, and the function that belongs to the system is

$$
\Phi_n(x)=\frac{\Phi(x/n)}{n}.\tag{33.492}
$$

Then $dU_n\,\Delta U_n\,\Phi_n(U_n)=n\,dU\,\Delta U\,\Phi(U)$ is an identity. It holds for every positive $\Phi$. Additivity and the increase of entropy are both satisfied, and no condition on $\Phi$ results.

The sentence quoted above can thus be read in two ways. First: for a given number $n$, the increase is determined by $U_n$, $\Delta U_n$ and $dU_n$. This is true for every $\Phi$, by (33.492). Second: it is determined by these three whatever the number is, so that the system has the same function as one resonator, $\Phi_n=\Phi$. Planck's step (33.490) needs the second. It is a premise of its own. It says that $n\,S(x/n)$ and $S(x)$ differ only by a linear function of $x$ (a multiple of $x$ plus a constant), for every $n$. No step from the second law leads there.

#### 7. A second function

Take $\Phi(U)=\gamma/U^2$, with $\gamma$ a positive constant. It is positive, so the increase (33.487) is positive. Its $S$ is concave, so by the theorem of part 4 the general increase (33.483) is never negative for intensities between two positive bounds. It satisfies the second law.

It fails the premise. For $n=10$ the system has $\Phi_{10}(x)=10\,\gamma/x^2$, ten times $\Phi(x)$. In any unit of energy take $U=1$, $\Delta U=0.01$ and $dU=-0.001$. The ten resonators together gain the entropy $10\times10^{-5}\gamma=10^{-4}\gamma$. Planck's substitution, with $U_{10}=10$, $\Delta U_{10}=0.1$ and $dU_{10}=-0.01$, gives $10^{-5}\gamma$, one tenth of that. With $\Phi=\alpha'/U$, $\alpha'$ constant, both give $10^{-4}\alpha'$.

So there is a function that obeys the second law and not the premise. Its spectrum, however, has an infinite total energy. Its entropy is $(5\gamma/3)\ln U$ plus a term linear in $U$. With the displacement law (33.181) this gives $g(y)=8\pi k/[c^3(y-\kappa)]$ with $y=\nu/T$ and constants $k>0$ and $\kappa\le0$. The integrand $y^3g(y)$ then grows as $y^2$, against the finite energy that (33.121) requires.

A function that passes this test too, and still fails the premise, is the entropy of the spectrum (33.181) with $g(y)=y^{-1/2}e^{-ay}$, where $a$ is any positive constant. Here $g'<0$, and $\int_0^\infty y^3g(y)\,dy$ is finite, so the total energy is finite. By (33.421) the energy of the resonator is $U=\nu G(y)$ with $G=c^3g/8\pi$, and $G$ falls from infinity to zero as $y$ grows from zero to infinity. So every positive energy has one value of $y$. Since $dS/dU=1/T=y/\nu$, and $y$ falls as $U$ grows, $S$ is concave. One more derivative gives $S''=1/[\nu^2G'(y)]$, where $G'/G=-(a+1/(2y))$, so that

$$
\Phi=\frac{3}{5\,\nu\,U\,(a+1/(2y))}.
$$

By the theorem of part 4 this entropy satisfies the second law. The product $U\Phi$ changes with $U$, because $y$ changes with $U$. So (33.490) fails. The premise excludes a function that the second law, the displacement law and a finite total energy allow.

#### 8. What the two laws leave open

The answer to the question of the chapter can now be stated as a theorem, which is this book's.

**Theorem.** Assume the relation (33.421), the definition $1/T=\partial S/\partial U$ and concavity of $S$ in $U$. (i) If $S=\Sigma(U/\nu)$ with $\Sigma''<0$, the spectrum has the form (33.181). (ii) Conversely, if the spectrum has the form (33.181) with a differentiable $g$ and $g'<0$, then $S=\Sigma(U/\nu)$ with $\Sigma''<0$, up to a term that does not depend on $U$.

*Proof.* (i) Here $1/T=\Sigma'(U/\nu)/\nu$, so $\Sigma'(U/\nu)=\nu/T$. The function $\Sigma'$ falls strictly and therefore has an inverse $h$, and on the range of $\Sigma'$

$$
U=\nu\,h(\nu/T),\qquad u_\nu=\frac{8\pi\nu^3}{c^3}\,h(\nu/T).\tag{33.493}
$$

(ii) Here $U=\nu\,G(\nu/T)$ with $G=c^3g/8\pi$. Since $G$ falls strictly, $\nu/T=G^{-1}(U/\nu)$. Then $\partial S/\partial U=G^{-1}(U/\nu)/\nu$, and integration gives $S=\Sigma(U/\nu)+$ a function of $\nu$ alone, with $\Sigma'=G^{-1}$. ∎

The entropy of 1899 is one choice, $\Sigma(y)=-(y/a)\ln(y/eb)$. Thermodynamics, Maxwell's theory and the resonator leave one function $\Sigma$ of one variable. It must be concave, and the total energy must stay finite, as (33.121) requires: $\int_0^\infty y^3h(y)\,dy<\infty$. Within these limits it is free. Thiesen's words of February hold for the entropy as for the energy.

### Consequence

The paper of March 1900 removed one claim and put another in its place. The increase of entropy alone does not give the entropy of a resonator; the increase of entropy together with a premise on $n$ resonators does. The distribution law of 1896 stood on that premise.

On 19 October 1900 Planck came before the same Society and questioned it. The equation for $n$ resonators was certainly right on its side of one resonator taken $n$ times. About the other side Planck wrote:[^339-14]

> “Dagegen würde ich es wohl für möglich, wenn auch immer noch für nicht leicht begreiflich und jedenfalls schwer beweisbar ansehen, dass der Ausdruck links nicht allgemein die ihm früher von mir zugeschriebene Bedeutung besitzt, mit anderen Worten: dass die Werte von $U_n$, $dU_n$ und $\Delta U_n$ gar nicht hinreichen, um die fragliche Entropieänderung zu bestimmen, sondern dass dazu auch $U$ selber bekannt sein muss.”

In this book's translation: on the other hand I would consider it possible, although still not easy to conceive and at any rate hard to prove, that the expression on the left does not in general have the meaning that I formerly ascribed to it, in other words: that the values of $U_n$, $dU_n$ and $\Delta U_n$ do not at all suffice to determine the change of entropy in question, but that for this $U$ itself must also be known.

To know $U$ beside $U_n$ is to know the number $n$. The doubt is thus aimed at the second reading of part 6.

With it the entropy of a resonator was open again. Four things pass from this chapter to the next: the relation (33.421), the rule $1/T=dS/dU$, a function $S$ that is not fixed, and a formula that drifts as the wavelength grows (§33.6). Which function of one variable is the entropy? That is the question of 19 October 1900, and Chapter 34 takes it up.

## Symbols used in individual sections

A letter can change its meaning from one section to another. Subscripts name a particular value of the quantity.

### §33.1

| Symbols | Meaning in this section |
|---|---|
| $x$, $d$ | Any angle in Kirchhoff's identity for $\sin^4x$; $d$ before a quantity marks a small part of it. |
| $K_\nu$, $B_\nu$, $u_\nu$ | Intensity of one polarization, and of both (erg/(cm² sr)); energy density per unit frequency (erg s/cm³). |
| $E_\nu$, $A_\nu$, $E$, $A$ | Emissive power (as $B_\nu$) and absorbed fraction (a pure number). In the accounts of 1859 and 1860, $E$ and $A$ are these two quantities for the body $C$. |
| $I_1$, $I_2$, $\Delta$, $\delta A$, $\Omega$, $\theta$, $\varepsilon$, $\eta$ | Intensities at the window from two cavities; net power (erg/s); area of the window (cm²); direction, with solid angle $d\Omega$ (sr); angle of the channel with the normal of a wall; polarization; a small difference of temperature (K). Subscripts 1 and 2 name the cavity or the window on its side. |
| $\beta$ | Reflected intensity for each unit of power that falls on a unit of area (1/sr). |
| $C$, $c$, $e$, $a$, $\Lambda$, $k$ | Print of 1859: two plates (where $c$ names a plate); emission and absorbed fraction of the plate $c$; the one wavelength of the plate $C$ (cm); $k=(1-A)(1-a)$. |
| $J$, $e$, $w_1$, $w_2$, $s$ | Print of 1860: intensity of one polarization per unit wavelength; emission of a black body; areas of the two openings as seen along the pencil (cm²); their distance (cm). |
| $P$, $r$, $\rho$, $p$, $Q$, $R$, $\alpha$ | Print of 1860: the thin plate; its reflected fraction; a factor free of the thickness; a length proportional to the thickness (cm); two other contributions to a balance; $\alpha=2/\lambda$ (1/cm). |
| $h$, $e_C$, $W$, $G$, $f$, $n$ | This book: $h(\alpha)=(e-e')\rho^2$; totals over all wavelengths in step 1; a count of repetitions. |
| $R$, $d$, $dF$, $A_w$, $\sigma_h$, $P$ | Subsection 5: radius of a sphere and length of a chord (cm); element of area; absorbed fraction of its wall; area of the hole over the whole sphere; probability of absorption. |

### §33.2

| Symbols | Meaning in this section |
|---|---|
| $d$ | Sign of a differential. |
| $t$, $T$, $T_1$, $T_2$ | Celsius temperature; absolute temperature $273+t$, of the bulb and of the vessel. |
| $u$, $m$, $a$ | Temperature in the law $m\,a^u$ of Dulong and Petit; a constant of the surface; $a=1.0077$. |
| $H$, $H_t$, $H_0$, $H_{100}$ | Heat emitted by a unit of area in a unit of time, in general and of a black surface at $t$ degrees (gram calories per cm² and minute in subsection 6). |
| $\mathcal C$, $F$, $Q_{\text{gas}}$, $Q_{\text{stem}}$, $r_1$, $c_s$ | Heat capacity and surface of the bulb; heat lost by gas and stem in a unit of time; radius of the bulb; heat capacity of a unit of volume. |
| $w$, $w_1$, $w_1'$, $\delta$ | Speeds of cooling in the scale of the print, of the bare and the silvered bulb; excess of the bulb over the vessel (degrees). |
| $A$, $A'$, $T_0$ | Constants of the fourth power for two surfaces (not the absorbed fraction $A_\nu$); $T_0=273$. |
| $T^*$, $n$, $x$ | Temperature of equal relative slope; exponent; part of Ericsson's reading that comes by conduction. |
| $A_\nu$, $B_\nu$, $t_{\odot}$, $\varepsilon$ | As in §33.1; temperature of the sun (°C); its emissive power against a black surface. |

### §33.3

| Symbols | Meaning in this section |
|---|---|
| $u$, $p$, $s$, $\bar a$ | Energy density (J/m³); pressure (Pa); entropy density (J/(m³ K)); constant of the fourth power (J/(m³ K⁴)). |
| $A$, $B$, $C$, $D$, $b$, $S$, $T$, $G$ | Names of shells, surfaces and pistons in the thought experiments. |
| $E_J$, $Q$, $v$ | Bartoli's mechanical equivalent of heat; heat that a unit of area receives in a second; speed of a heat ray. |
| $\Theta$, $K$, $s$, $R$ | Bartoli's formula as Boltzmann cites it: heat gained; heat sent out by a unit of area; surface of the sphere; radius of the mirror shell. |
| $t$, $t_0$, $t_1$, $t_2$, $f$, $\varphi$, $J$ | Boltzmann: absolute temperature; pressure of the radiation; emission of a unit of area of a black surface; heat equivalent of work. |
| $a$, $v$, $w$ | In the cycle of March 1884: $a=Jc/\pi$; two volumes. In the cylinder, $a$ and $x$ are distances. |
| $\psi$, $\vartheta$, $c$, $A$ | Energy in unit volume in units of work; angle of a ray with the normal; in (33.128) a constant of integration; in $\varphi=At^4$ a constant. |
| $U$, $V$, $S$, $S_0$, $w$ | Energy of the whole cavity (J), volume (m³), entropy (J/K) and a constant in it; in subsection 6, $w$ is the constant in $p=wu$. |
| $n_x$, $n_y$, $n_z$, $d\Omega$, $\Omega$ | Components of the unit vector along a ray; element of solid angle. |
| $k$, $g$, $x$, $C_0$ | A function of the frequency in the conjecture of 1884; the function of (33.181); $x=\nu/T$; a constant. |

### §33.4

| Symbols | Meaning in this section |
|---|---|
| $u_\nu$, $u_\lambda$, $u$, $u'$ | Densities per unit frequency, per unit wavelength and in all; in (33.195), $u$ and $u'$ are the densities per unit frequency before and after. |
| $\vartheta$, $\varphi$, $f_1$, $h$, $n$, $a-x$, $dx$, $\psi$ | Wien's argument: temperature; density per wavelength; the same after one reflection; shortening of a wave; number of reflections; distance of the pistons and its decrease; total density. |
| $A$, $B$, $C$, $D$, $Q$, $T$ | The black bodies $A$ and $D$ and the pistons $B$ and $C$; work obtained; in (33.182), $T$ and $T'$ are periods. |
| $v$, $c$, $\beta$, $\theta$, $\mu$, $\alpha$ | Speed of the mirror, positive when it recedes (cm/s); speed of light; $\beta=v/c$; angle with the normal; $\mu=\cos\theta$; ratio $\nu'/\nu$. |
| $V$, $V_0$, $V_1$, $A$, $t$, $x$, $y$ | Volume (cm³); area of the moving mirror (cm²); time; coordinates. |
| $E$, $L$, $L_0$, $k$, $U$, $U_0$, $U_1$ | Energy of a wave packet (erg); edge of a box (cm); $k=(V_0/V_1)^{1/3}$; energy of the whole radiation in the cavity (erg). |
| $n_1$, $n_2$, $n_3$, $n_i$, $\omega$, $q$ | Whole numbers of a standing wave; angular frequency and coordinate of one vibration. |
| $g$, $\psi$, $x$, $y$, $T_*$, $A$, $\lambda_m$ | The unknown functions and their arguments; a fixed temperature; displacement constant $\lambda_mT$; wavelength of the maximum. |
| $S$, $E$ | Entropy of the radiation; in Thiesen's formula, $E$ is the intensity per unit wavelength. |

### §33.5

| Symbols | Meaning in this section |
|---|---|
| $d$ | Sign of a differential. |
| $C$, $c_2$, $c$ | Constants of the distribution formula; in subsection 4, $c$ is Wien's letter for $c_2$; elsewhere $c$ is the speed of light. |
| $J$, $J_m$, $\lambda_m$, $\beta$, $c'$, $c_1$, $\alpha$ | Paschen: emission per unit wavelength and its greatest value (units of the apparatus); wavelength of the maximum (μ); exponents and constants of fits. |
| $F$, $f$, $\varphi_\lambda$, $\vartheta$ | Unknown functions of the wavelength; Wien's intensity per unit wavelength; absolute temperature. |
| $v$, $w$, $N$ | Speed of a molecule and the parameter of Maxwell's law (cm/s); number of molecules in unit volume. |
| $a_n$, $n$, $\Gamma$ | Coefficients of Wien's series, their index, and Euler's Gamma function. |
| $\psi$, $y$, $g$, $x$ | Functions and variables of (33.181); $y=\lambda T$; $x=c_2/\lambda T$. |
| $E_\nu$, $A_\nu$ | Emissive power and absorbed fraction, as in §33.1. |

### §33.6

| Symbols | Meaning in this section |
|---|---|
| $a$, $f$, $\alpha_{\rm eff}$ | Subsection 1: absorbed fraction of the wall ($A_w$ of §33.1); area of the cap over the whole sphere ($\sigma_h$ there); absorbed fraction of the opening. |
| $D$, $C$, $T$ | Deflection of the galvanometer; constant of (33.303), not the $C$ of the spectrum; absolute temperature. |
| $E$, $J$, $E_m$, $J_m$, $\lambda_m$ | Emission per unit wavelength in the measures of the observers, their greatest values, and the wavelength there (μ). |
| $d$ | Differential operator in wavelength intervals and derivatives, not a further measured quantity. |
| $\theta$, $\Delta\theta$, $k$, $\tau$ | Angle in the spectrometer; angle subtended by slit and strip; an apparatus factor; fraction of light that survives. |
| $A$, $B$, $T_B$, $\alpha$, $c$, $c_1$, $c_2$, $C$ | $\lambda_mT$ (μ·degree); $E_mT^{-\alpha}$; temperature computed from the mean of $B$; exponent; constant of the exponent, written $c$ by Lummer and Pringsheim, where $c$ is not the speed of light; constants in front. |
| $M$, $x_0$, $x$, $\psi$, $\chi$ | Height and place of the maximum of $\psi$; $x=\lambda T$; $\chi(x)=x^5\psi(x)$. |
| $\gamma_1$, $\gamma_2$, $e$, $\lg$, $c_{\rm app}$ | Intercept and slope of a line of one wavelength; base of natural logarithms; logarithm to base 10; local constant of (33.309). |
| $k(\lambda)$, $h(T)$, $S$, $s$, $m$ | A factor of the apparatus; true temperature for a reading $T$; a fitted slope; stray light; its power of $T$. |
| $u_\lambda$, $F$, $f$ | Density per unit wavelength; in subsection 7, the functions of §33.5. |

### §33.7

| Symbols | Meaning in this section |
|---|---|
| $d$, $i$ | Sign of a differential; in part 7, the imaginary unit. |
| $\mathbf E$, $\mathbf H$, $\mathbf n$, $V$ | Electric and magnetic field strengths (Gaussian units); normal of the wall; space inside the mirror wall. |
| $h(\mathbf x)$, $\mathbf x$, $x$, $z$, $\hat{\mathbf z}$ | Shape of a resonator, of integral 1 (1/cm³); place; the axis of the dipole. |
| $f$, $f_u$, $\rho$, $\mathbf j$, $K$, $L$, $W$ | Dipole moment and that of the reversed motion; charge and current densities; positive constants of the resonator; energy of field and resonator (erg). |
| $X$, $\mathsf T$, $S$, $\mathcal A$, $t$ | State; operation of reversal; a function of the state; a set of solutions; time. |
| $F$, $F^p$, $r$, $g$, $s$ | The function from which the field comes and its primary part; distance from the center (cm); $g(s)=f(-s)$. |
| $R$, $\theta$, $\lambda$, $\sigma$ | Radius of the sphere (cm); angle with the axis; wavelength; logarithmic decrement. |
| $\tau_0$ | Part 7: period of the resonator's own vibration (s). |
| $\varphi$, $\tau$, $E^p$, $E_z$, $E_\theta$, $F_0$, $F_2$ | Function of the incoming spherical wave; $\tau=2R/c$ (s); exciting field at the resonator; components of the field; coefficients of an expansion. |
| $\omega_k$, $z_k$, $k$, $N$, $M$, $n$, $n'$, $T_0$, $T_1$, $\varepsilon$ | Part 7: frequencies and amplitudes of the modes, their index, a cut, a number of boxes, counting numbers, times and a tolerance. |
| $U$, $I_0$, $\nu_0$, $\Gamma$, $E$, $E_u$ | Energy of the resonator (erg); intensity of the exciting wave as normed in 1898; frequency of the resonator; $\Gamma=2\sigma\nu_0L$; exciting force in part 8. |
| $P_a$, $P_e$ | Power absorbed and power sent out (erg/s). |

### §33.8

| Symbols | Meaning in this section |
|---|---|
| $d$, $h$ | Sign of a differential; $h$ is the later letter for Planck's constant, with $k$ for Boltzmann's. |
| $U$, $V$, $u_\nu$ | Mean energy of a resonator (erg); energy in balance with the present radiation; energy density per unit frequency (erg s/cm³). |
| $f$, $\sigma$, $Z$, $K$, $L$, $A$ | Dipole moment; logarithmic decrement; component of the exciting field along the dipole; constants of the resonator; $A=3c^3\sigma/4\pi^2\nu$. |
| $\mathfrak J_\nu$, $\mathfrak K_\nu$, $\theta$, $\Omega$ | Intensity of the exciting vibration; intensity of one linearly polarized ray; angle with the dipole; solid angle. |
| $C_k$, $\vartheta_k$, $\nu_k$, $\nu_l$, $k$, $l$, $S_E$, $\nu_0$, $\mathbf E$ | Amplitudes, phases and frequencies of the model field; their indices; its spectral density; frequency of the resonator; electric field. |
| $H(\nu)$, $\mathrm{Re}$, $i$, $w_\sigma$, $b_0$, $s$, $\delta$ | Response of the resonator to a unit wave; real part; imaginary unit; a weight; $b_0=\sigma\nu_0/\pi$; a flat spectrum; a half width. |
| $D$, $a$, $b$, $x$, $y$ | Letters of the lemma in part 4; there $a$ and $b$ are not Planck's constants. |
| $\int Z\,dt$, $\Delta$, $t$ | A push of the field and the change of velocity that it makes; time. |
| $S$, $\mathfrak L_\nu$, $e$, $\ln$, $n$, $\Delta\nu$, $S_t$ | Entropy of a resonator (erg/degree); entropy intensity of one ray; base of natural logarithms; resonators in unit volume; a band; total entropy in unit volume. |
| $T$, $\vartheta$, $a$, $b$, $C$, $c_2$, $g$, $E_\lambda$, $s$, $u$ | Absolute temperature, written $\vartheta$ in the print; Planck's two constants; constants of (33.241); function of (33.181); unpolarized intensity per unit wavelength; entropy and energy densities. |
| $f(\nu)$, $\varphi(\nu)$ | In part 8, two positive functions of the frequency. |
| $f$ | In part 9, the constant of gravitation (cm³/(g s²)). |

### §33.9

| Symbols | Meaning in this section |
|---|---|
| $d$ | Sign of a differential. |
| $U$, $U_0$, $\Delta U$, $S$, $S_t$, $T$ | Energy of one resonator; its value in balance with the steady field; the excess (erg); entropy; total entropy (erg/degree); temperature. |
| $\mathfrak K$, $\mathfrak K'$, $\mathfrak K''$, $\mathfrak K'''$, $\mathfrak K_0$, $\mathfrak L$ | Intensities of linearly polarized rays; entropy intensity of one ray. |
| $\theta$, $\omega$, $\Omega$, $t$, $\sigma$ | Angle of a ray with the axis of the resonator; angle between the electric field of the ray $\mathfrak K$ and the normal of the plane through ray and axis; solid angle; time; logarithmic decrement. |
| $\Phi$ | $\Phi=-\tfrac35S''$; the print has $f(U)$. |
| $x$, $x'$, $x''$, $x'''$, $z$ | $c^2\mathfrak K/\nu^2$ for the four rays (erg), and the part that the resonator can take up. |
| $n$, $m$, $q$, $U_n$, $\Delta U_n$, $S_n$, $\Phi_n$ | Number of resonators; a second whole number; a rational number; the quantities of the system. |
| $\alpha$, $\beta$, $\alpha'$, $\gamma$ | Positive constants. |
| $\Sigma$, $h$, $G$, $g$, $y$, $E$, $\psi$ | Functions of one variable and their argument, with $y=\nu/T$ in part 7; in the quotation of Thiesen, $E$ is the intensity and $\psi$ the unknown function. |
| $a$, $b$, $e$ | Planck's constants; base of natural logarithms. In the second function of part 7, $a$ is any positive constant. |
| $k$, $\kappa$ | Constants of the spectrum that belongs to the first function of part 7. |

## Not found

- **Kirchhoff.** The first printing of the note of December 1859 was not opened; it is read in the reprint of 1898. The theorem on the paths of reflected and refracted rays was read in the machine text of the scan.
- **The fourth power.** No derivation of it was found in Stefan's paper. The memoirs of Dulong and Petit, Wüllner's textbook, Tyndall's experiments, Draper's memoirs, Ericsson's volume and the work of Reiter and Feichtinger of 2022 on Stefan were not opened. The paper states no uncertainty for its series, and one sign among its printed differences is not legible.
- **Pressure.** Bartoli's memoir of 1876 and Eddy's paper were not opened. A letter between Bartoli and Boltzmann was not found. Boltzmann gives no results of the experiments with a hole.
- **The slow mirror.** No document of 1893 on Helmholtz's hesitation was found. The recollection of Wien was read in a transcription that was not compared with the print. H. F. Weber's paper of 1888 was not opened.
- **The formula of 1896.** The letters between Wien and Paschen were not found, and the prints do not settle which of the two had the formula first. Nothing read for this book shows that they met. Wien gives no mechanical or electrical ground for the two hypotheses on molecules.
- **The cavities.** The papers of St. John, of Lummer with Kurlbaum and of Wanner with Paschen, and Beckmann's dissertation, were not opened. No uncertainty is printed for the constant of 1897 or for the constants of 1899 by Lummer and Pringsheim. For November 1899 no ordinates are printed for the lines of one wavelength, and no number for the stray light.
- **Reversal.** No letter between Planck and Boltzmann of 1897 to 1899 was found. No print read says that Planck took natural radiation from Boltzmann.
- **The resonator.** The paper of May 1899 prints no uncertainty for its two constants. The place and the day of Boltzmann's oral remark are not given.
- **March 1900.** The minutes of 2 February give no formula. Planck states without a printed proof that every positive function $\Phi$ satisfies the second law in the general case.

## Problems

Each problem states its data and assumptions. Where a problem takes values from a section, it says so. Other numbers are set for the exercises; they are not measurements and are not claims about the past.

**Problem 33.1. Two holes in a hollow sphere (§33.1).** Take the sphere of §33.1: its inner wall reflects diffusely and absorbs the fraction $A_w$ of the light that strikes it. Now it has two holes, which take the fractions $\sigma_1$ and $\sigma_2$ of the whole sphere surface. A ray of one frequency enters through the first hole and strikes the wall. (a) Find the probabilities that the ray is absorbed, leaves by the first hole and leaves by the second. (b) Find the mean number of times that it strikes the wall. (c) Give these numbers for $A_w=0.1$ and $\sigma_1=\sigma_2=0.01$, and compare them with the case $\sigma_2=0$. (d) With $A_w=0.1$, how small must $\sigma_1+\sigma_2$ be for the ray to be absorbed with probability 0.99? (e) Which premise of the proof of (33.1) fails for $A_w=0$, and what becomes of the ray then?

**Problem 33.2. A glowing wire (§33.2).** By §33.2, the intensity of the radiation of a glowing platinum wire rose by the factor 11.7 between about 525 and 1200 °C. Add 273 for the absolute temperature, and take the intensity as proportional to the emission of one surface. (a) Find the exponent $n$ if the emission goes as the $n$th power of the absolute temperature. (b) What factor does the law of Dulong and Petit, emission proportional to $a^t$ with $a=1.0077$ and $t$ in °C, give for the same two temperatures? (c) At which temperature do $T^4$ and $a^t$ have the same relative slope $d\ln H/dT$, and what does that say about data between 80 and 240 °C?

**Problem 33.3. Pressure (§33.3).** (a) At which temperature is the pressure of cavity radiation one atmosphere, 101325 Pa? Use $p=\bar aT^4/3$ with $\bar a=7.566\times10^{-16}$ J m⁻³ K⁻⁴. (b) A medium of one temperature has the pressure $p=wu$ with a constant $w\ge0$. Its energy density $u$ depends on $T$ alone and has a continuous derivative, the energy of a volume $V$ is $uV$, and reversible changes of volume exist with $dS=(dU+p\,dV)/T$. Which function of $T$ is $u$? What does $w=0$ give?

**Problem 33.4. A slow expansion (§33.4).** A cavity filled with black radiation of temperature $T_0$ and energy $U_0$ is expanded slowly, without heat exchange, to eight times its volume, under the premises of §33.4. Take as known that the radiation stays black, that $U=\bar aT^4V$, that each frequency changes as $V^{-1/3}$ (33.194), and that the energy of each wave packet divided by its frequency stays the same. Find the factors by which the temperature, each wavelength, the energy density, the total energy, and the height of $u_\lambda$ at the shifted wavelength change. How much work does the radiation do?

**Problem 33.5. Two maxima (§33.5).** Show that for (33.241) the densities $u_\nu$ and $u_\lambda$, related by $u_\nu\,|d\nu|=u_\lambda\,|d\lambda|$ with $\nu=c/\lambda$, have their maxima at $\lambda T=c_2/3$ and $\lambda T=c_2/5$. Compute both products for $c_2=14455$ μ·degree, Paschen's value of April 1899. Why do the two places differ?

**Problem 33.6. One reading or two (§33.6).** Take the formula (33.241) at the wavelength 4.96 μ, with an unknown factor $C$ that belongs to the apparatus. (a) By what factor does the intensity grow from 1000 to 1500 degrees absolute with $c_2=13510$ μ·degree? (b) With $c_2=16510$ μ·degree? (c) Both constants are printed values of February 1899. Could one reading at one temperature decide between them? What does decide?

**Problem 33.7. Two reversed motions (§33.7).** A resonator at the center of a mirror sphere has the moment $f$ and the incoming wave function $\varphi$, both with continuous third derivatives. They satisfy $\varphi(t+\tau)-\varphi(t)=f(t)$, which is (33.366), and $Kf+L\ddot f-(2/3c^3)\dddot f=(4/3c^3)\,\varphi'''(t)$, which is (33.368). (a) Show that $f_u(t)=f(-t)$ and $\varphi_u(t)=-\varphi(-t)-f(-t)$ satisfy both equations. (b) Show that $f_u(t)=f(-t)$ and $\varphi_u(t)=-\varphi(-t)$ do not, unless the motion is special.

**Problem 33.8. Two constants (§33.8).** By Planck's theory of 1899 a black surface emits $12\pi bT^4/c^2a^4$ per unit of area and time, and the constant of the exponent in (33.241) is $c_2=ac$. Kurlbaum's measurement: 1 cm² of a black body at 100 °C sends out 0.01763 gram calories each second more than at 0 °C. Take 373 and 273 degrees absolute, one calorie as $419\times10^5$ erg, $c=3\times10^{10}$ cm/s, and $c_2=14395$ μ·degree (1 μ = 10⁻⁴ cm). Find $a$ and $b$. How much does $b$ change with $c_2=14455$ μ·degree?

**Problem 33.9. Many resonators (§33.9).** One resonator has the entropy $S(U)$, concave, with $\Phi=-\tfrac35S''$ positive and continuous, and near balance the entropy increases by $-\Phi(U)\,dU\,\Delta U$, which is (33.487). Take $n$ independent resonators that share their energy equally, so that $S_n(x)=n\,S(x/n)$ for the total energy $x$, and $U_n=nU$, $\Delta U_n=n\,\Delta U$, $dU_n=n\,dU$. (a) Find $\Phi_n$, the function of the system, and show that the increase of the system is $n$ times that of one resonator for every $\Phi$. (b) Suppose that the increase of the system is obtained by putting $U_n$, $\Delta U_n$ and $dU_n$ into the expression for one resonator, for every $n$. Which $\Phi$ remains? (c) With $\Phi=\gamma/U^2$, $n=10$, $U=1$, $\Delta U=0.01$ and $dU=-0.001$, compare the two numbers, and then with $\Phi=\alpha'/U$.

## Solutions

**Solution 33.1.** (a) By §33.1, subsection 5, the light that the wall of the sphere reflects diffusely falls evenly on the whole sphere. So at each strike on the wall the ray is absorbed with probability $A_w$. Otherwise it is reflected, and it then leaves by a hole with probability $\sigma_1$ or $\sigma_2$, or strikes the wall again in the same situation as before. So its path ends at a given strike with the probability

$$q=A_w+(1-A_w)(\sigma_1+\sigma_2).$$

The three ends share this in proportion:

$$
\begin{gathered}
P_{\rm abs}=\frac{A_w}{q},\\
P_1=\frac{(1-A_w)\,\sigma_1}{q},\qquad P_2=\frac{(1-A_w)\,\sigma_2}{q}.
\end{gathered}
$$

(b) The path reaches its $n$th strike with probability $(1-q)^{n-1}$, so the mean number of strikes is $\sum_{n\ge1}(1-q)^{n-1}=1/q$. (c) With two holes $q=0.118$: the ray is absorbed with probability 0.847, leaves by each hole with probability 0.076 and strikes the wall 8.5 times in the mean. With $\sigma_2=0$, $q=0.109$: it is absorbed with probability 0.917, as in §33.1, leaves with probability 0.083 and strikes 9.2 times. The second hole takes its light from both other ends. (d) Solving $P_{\rm abs}=0.99$ for the openings gives

$$\sigma_1+\sigma_2=\frac{A_w\,(1-P_{\rm abs})}{P_{\rm abs}\,(1-A_w)}=\frac{0.001}{0.891}=0.00112.$$

(e) Premise (iv): at each frequency the walls absorb in such a way that the temperature of the walls fixes the steady state. For $A_w=0$, $P_{\rm abs}=0$: the ray leaves as it came, by one hole or the other, and the sphere is not black however small the holes are.

**Solution 33.2.** (a) $1473/798=1.8459$, and $n=\ln 11.7/\ln 1.8459=4.01$. (b) The interval is 675 degrees: $1.0077^{675}=177$. (c) $d\ln T^4/dT=4/T$ and $d\ln a^t/dT=\ln a$ agree at $T=4/\ln a=521$ degrees absolute, about 248 °C. The data between 353 and 513 degrees absolute lie below this temperature and near it, where the exponential follows the power closely; they cannot separate the two laws well. The reading at 1473 degrees absolute is far above it, where the exponential grows much faster.

**Solution 33.3.** (a) $T=(3p/\bar a)^{1/4}$. Here $3p=303975$ Pa and $3p/\bar a=4.018\times10^{20}$ K⁴, so $T=1.42\times10^5$ K. (b) $dS=(Vu'/T)\,dT+((1+w)u/T)\,dV$. The equality of the cross derivatives gives

$$\frac{u'}{T}=(1+w)\left(\frac{u'}{T}-\frac{u}{T^2}\right),\qquad w\,T\,u'=(1+w)\,u .$$

For $w>0$ this gives $u=CT^{(1+w)/w}$ with a constant $C\ge0$. For $w=1/3$ it is $T^4$. For $w=0$ the equation reads $0=u$: no energy density is possible.

**Solution 33.4.** With $k=(V_0/V_1)^{1/3}=1/2$, each frequency is multiplied by 1/2, so each wavelength by 2. Each packet keeps energy over frequency, so the total energy is $U_1=kU_0=U_0/2$. From $U=\bar aT^4V$ with $V_1=8V_0$, $(T_1/T_0)^4=(1/2)/8=1/16$, so $T_1=T_0/2$. The density $u=\bar aT^4$ falls to 1/16. A band $d\lambda$ becomes $2\,d\lambda$, and its energy $u_\lambda V\,d\lambda$ changes by 1/2, because each packet keeps the quotient of energy by frequency. So $u_\lambda$ changes by $(1/2)/(8\times2)=1/32=k^5$. The work done by the radiation is $U_0-U_0/2=U_0/2$.

**Solution 33.5.** $\ln u_\lambda=\ln C-5\ln\lambda-c_2/\lambda T$. Its derivative is $(c_2/\lambda T-5)/\lambda$, positive for $\lambda T<c_2/5$ and negative above, so the maximum is at $\lambda T=c_2/5=2891$ μ·degree. The density per frequency is $u_\nu=(C/c^4)\,\nu^3e^{-c_2\nu/cT}$. The derivative of its logarithm is $3/\nu-c_2/cT$, zero at $\nu=3cT/c_2$, that is at $\lambda T=c_2/3=4818$ μ·degree. The two differ because $u_\nu=u_\lambda\,\lambda^2/c$, and the factor $\lambda^2$ moves the maximum to longer waves.

**Solution 33.6.** At one wavelength the factor in front cancels in a ratio:

$$\frac{u(1500)}{u(1000)}=\exp\left[\frac{c_2}{\lambda}\left(\frac1{1000}-\frac1{1500}\right)\right]=\exp\left[\frac{c_2}{3000\,\lambda}\right],$$

with $3000\,\lambda=14880$. (a) $\exp(13510/14880)=2.48$. (b) $\exp(16510/14880)=3.03$. (c) No. One reading gives one number, and the unknown factor $C$ can absorb it for either value of $c_2$. The ratio of two readings at two temperatures is free of $C$, and here the two predicted ratios differ by 22 percent.

**Solution 33.7.** (a) For the first equation,

$$
\begin{aligned}
\varphi_u(t+\tau)-\varphi_u(t)={}&[\varphi(-t)-\varphi(-t-\tau)]\\
&-f(-t-\tau)+f(-t).
\end{aligned}
$$

By (33.366) at the time $-t-\tau$ the bracket is $f(-t-\tau)$, so the sum is $f(-t)=f_u(t)$. For the second, $\dddot f_u(t)=-\dddot f(-t)$, so the left side is $Kf+L\ddot f+(2/3c^3)\dddot f$ taken at $-t$. By (33.368) at $-t$ this is $(4/3c^3)\,[\varphi'''(-t)+\dddot f(-t)]$. The right side is the same, because $\varphi_u'''(t)=\varphi'''(-t)+\dddot f(-t)$. (b) Now $\varphi_u(t+\tau)-\varphi_u(t)=f(-t-\tau)$, which equals $f_u(t)=f(-t)$ for all $t$ only if $f$ repeats itself after the time $\tau$. In the second equation the right side is $(4/3c^3)\,\varphi'''(-t)$, and the two sides differ by $(4/3c^3)\,\dddot f(-t)$, which vanishes for all $t$ only if $f$ is at most quadratic in $t$.

**Solution 33.8.** $c_2=1.4395$ cm·degree, so $a=c_2/c=4.798\times10^{-11}$ s·degree. From the two temperatures,

$$
\begin{gathered}
\frac{12\pi b}{c^2a^4}\,(373^4-273^4)\\
=0.01763\times419\times10^5,\\
\frac{b}{a^4}=1.278\times10^{15}.
\end{gathered}
$$

Hence $b=6.773\times10^{-27}$ erg·s. With $c_2=14455$ μ·degree, $a=4.818\times10^{-11}$ s·degree and $b=6.887\times10^{-27}$ erg·s, which is 1.7 percent more: $b$ goes as $a^4$.

**Solution 33.9.** (a) $S_n''(x)=S''(x/n)/n$, so $\Phi_n(x)=\Phi(x/n)/n$. The increase of the system is $-\Phi_n(U_n)\,dU_n\,\Delta U_n=-(\Phi(U)/n)\,n^2\,dU\,\Delta U$, which is $n$ times the increase of one resonator, for every $\Phi$. (b) The premise is $\Phi_n=\Phi$, that is $\Phi(nU)=\Phi(U)/n$. It gives $\Phi(U/n)=n\,\Phi(U)$ and then $\Phi(mU/n)=(n/m)\,\Phi(U)$ for all whole $m$ and $n$. So $\Phi(q)=\Phi(1)/q$ for rational $q$, and by continuity $\Phi$ is a constant divided by $U$. (c) With $\Phi=\gamma/U^2$ one resonator gains $10^{-5}\gamma$ and ten gain $10^{-4}\gamma$. The substitution $U_{10}=10$, $\Delta U_{10}=0.1$, $dU_{10}=-0.01$ gives $10^{-5}\gamma$, one tenth as much. With $\Phi=\alpha'/U$ both ways give $10^{-4}\alpha'$. The function $\gamma/U^2$ tests the premise only: the spectrum that belongs to it has an infinite total energy, and §33.9, part 7, gives a second function with a finite one.

[^330-1]: Type D. Max Planck, “Über irreversible Strahlungsvorgänge”, [*Sitzungsberichte* of the Berlin Academy 1897](https://archive.org/details/sitzungsberichte1897deutsch), p. 58, session of 4 February 1897.
[^330-2]: Type D. G. Kirchhoff, “Ueber das Verhältniss zwischen dem Emissionsvermögen und dem Absorptionsvermögen der Körper für Wärme und Licht”, [*Annalen der Physik und Chemie* 109](https://archive.org/details/sim_annalen-der-physik_1860_109_2), 1860, pp. 300–301; signed “Heidelberg, im Januar 1860”.

[^331-1]: Type H. The [Heidelberg institute's account](https://www.kip.uni-heidelberg.de/oeffwiss/kirchhoff) for the birth, the call to Heidelberg in 1854 and the joint study of spectra from 1859; also “Kirchhoff, Gustav Robert”, [*Neue Deutsche Biographie*](https://www.deutsche-biographie.de/gnd118723146.html), vol. 11. For the date 15 December 1859 see note 5.
[^331-2]: Type D, reprint. G. Kirchhoff, “Ueber den Zusammenhang zwischen Emission und Absorption von Licht und Wärme”, in [*Abhandlungen über Emission und Absorption*](https://archive.org/details/abhandlungenber00kircgoog), ed. Max Planck (Ostwald's Klassiker 100, Leipzig 1898), p. 6. The editor's note on p. 37 gives the first printing as the *Monatsberichte* of the Berlin Academy, December 1859, and dates the earlier paper to October 1859. The first printing of the December note was not opened.
[^331-3]: Type D. G. Kirchhoff, “Ueber das Verhältniss zwischen dem Emissionsvermögen und dem Absorptionsvermögen der Körper für Wärme und Licht”, [*Annalen der Physik und Chemie* 109](https://archive.org/details/sim_annalen-der-physik_1860_109_2), 1860, p. 275. In quotations from this print the long s is written as s.
[^331-4]: Type D. Same paper, p. 276.
[^331-5]: Type D. Same paper, p. 298, footnote: two communications “am 27. Oct. und am 15. Dec. 1859 vorgelegt” (presented on 27 October and 15 December 1859), and the quoted words on the second.
[^331-6]: Type D, reprint. Klassiker 100 (note 2), p. 6. The body of one wavelength, the text says, may be imagined without objection (“erscheint als unbedenklich”).
[^331-7]: Type D, reprint. Klassiker 100, p. 7. The proof with the two plates is on pp. 7 and 8; the letters $C$, $c$, $E$, $e$, $A$, $a$, $k$ and $\Lambda$ are those of the print.
[^331-8]: Type D, reprint. Klassiker 100, p. 9.
[^331-9]: Type D. *Annalen* 109 (note 3), p. 277.
[^331-10]: Type D. Same paper, pp. 276 to 277.
[^331-11]: Type D. Same paper, pp. 277 to 279; the footnote on diffraction is on p. 278. The letters $W$, $G$, $f$ and $e_C$ are this book's.
[^331-12]: Type D. Same paper, pp. 279 to 281. The letters $Q$, $R$, $r$, $\rho$ and $p$ are those of the print.
[^331-13]: Type D. Same paper, pp. 281 to 282. The letter $h$ is this book's, for the print's $f$.
[^331-14]: Type D. Same paper, pp. 282 to 283.
[^331-15]: Type D. Same paper, p. 283.
[^331-16]: Type D. Same paper, p. 291. The theorem on the paths of reflected and refracted rays is on pp. 283 to 290, read in the machine text of the scan.
[^331-17]: Type D. Same paper, p. 276.
[^331-18]: Type D. Same paper, p. 300.
[^331-19]: Type D. Same paper, pp. 300 to 301.
[^331-20]: Type D. Same paper, pp. 292 to 293. The footnote on p. 293 cites Draper, *Phil. Mag.* 30, p. 345.
[^331-21]: Type D. Same paper, p. 298.
[^331-22]: Type D. Same paper, p. 293, section 13. This book's paraphrase.
[^331-23]: Type D. Same paper, p. 292.
[^331-24]: Type D. Balfour Stewart, “An Account of some Experiments on Radiant Heat, involving an extension of Prevost's Theory of Exchanges”, [*Transactions of the Royal Society of Edinburgh* 22](https://archive.org/details/transactionsofro22royal), Part I, pp. 1, 13 to 19; read 15 March 1858. The law is stated in Article 19 and the argument for plates is Article 20. Articles 24 to 33, pp. 14 to 19, treat reflection; the words on what is highly probable are in Article 24, the words on the enclosure in Article 32, p. 18, and Article 33 says that the relation used must hold for every individual description of heat.
[^331-25]: Type D. Klassiker 100 (note 2), p. 38, note 6 of the editor, which refers to p. 13 of that volume; p. 38 also says that the text so annotated is the one in the second edition, 1862, of Kirchhoff's researches on the solar spectrum, and that the *Annalen* paper of 1860 is a shorter account. This book's paraphrase.
[^331-26]: Type R. L. Boltzmann, [*Populäre Schriften*](https://archive.org/details/populreschrifte00boltgoog), Leipzig 1905, pp. 51 to 52, in the preface to the speech given at the University of Graz on 15 November 1887.



[^332-1]: Type D. *Sitzungsberichte der mathematisch-naturwissenschaftlichen Classe* of the Academy of Sciences at Vienna 79, [II. Abtheilung](https://archive.org/details/sitzungsbericht543klasgoog), 1879, session of 20 March 1879, pp. 387 to 388. For the birth: Boltzmann, *Populäre Schriften*, Leipzig 1905, p. 92, footnote 1, type R; for the direction of the institute from October 1866: Reiter and Feichtinger, 2022 (Austrian Academy of Sciences, *Denkschriften* 88), type H; this work was not opened for this book.
[^332-2]: Type D. J. Stefan, “Über die Beziehung zwischen der Wärmestrahlung und der Temperatur”, same volume, p. 391. Dulong and Petit's memoirs are cited on p. 393 as *Annales de chimie et de physique* VII (1817) and *Journal de l'école polytechnique* XI; they were not opened for this book.
[^332-3]: Type D. Same paper, pp. 393 and 394, and pp. 395 to 397 read in the machine text of the scan. The figures of uncertainty, 7 or 9 percent at 80° and 5 or 6 percent at 240°, are on p. 397.
[^332-4]: Type D. Same paper, p. 393.
[^332-5]: Type D. Same paper, p. 392. The table and the differences of the older formula are on this page.
[^332-6]: Type D. Same paper, pp. 406 to 407 and 414, equation (8). The letters $\mathcal C$, $F$, $Q$ and $c_s$ are this book's; $c_s$ stands for the product of the print's $c$ and $s$.
[^332-7]: Type D. Same paper, pp. 406 to 407. The first column is the excess of the thermometer over the vessel.
[^332-8]: Type D. Same paper, pp. 407 to 408.
[^332-9]: Type D. Same paper, pp. 408 to 410. The spreads in percent are this book's.
[^332-10]: Type D. Same paper, p. 410.
[^332-11]: Type D. Same paper, p. 413, for $a^{100}=2{\cdot}146$. The recomputation is this book's.
[^332-12]: Type D. Same paper, p. 421. The quoted words about the remark and the numbers are the paper's. Wüllner's textbook and Tyndall's experiments were not opened for this book.
[^332-13]: Type D. Same paper, pp. 421 to 422; Draper's numbers are cited there from the *Scientific Memoirs*, p. 44, not opened for this book.
[^332-14]: Type D. Same paper, pp. 422 to 423; the table is cited from Ericsson's *Contributions to the centennial exhibition*, p. 49.
[^332-15]: Type D. Same paper, pp. 424 to 425.
[^332-16]: Type D. Same paper, pp. 407 and 414.
[^332-17]: Type D. Same paper, pp. 415 to 419; the values 0·888 and 0·905 on p. 416, the values for the metals on pp. 418 and 419, the summary on p. 419. Pages 417 and 418 were read in the machine text of the scan.
[^332-18]: Type D. Same paper, p. 420.
[^332-19]: Type D. Same paper, pp. 425 to 428; pp. 425 to 427 read in the machine text of the scan, p. 428 on the page image.
[^332-20]: Type D. O. Lummer and E. Pringsheim, “Die Strahlung eines ‚schwarzen‘ Körpers zwischen 100 und 1300° C.”, [*Annalen der Physik und Chemie* 63](https://archive.org/details/sim_annalen-der-physik_1897_63), 1897, p. 395.



[^333-1]: Types D and H. Adolfo Bartoli, “Il calorico raggiante e il secondo principio di termodinamica”, [*Nuovo Cimento*, series 3, 15](https://fisica.unipv.it/percorsi/pdf/bartoli-NC-1884.pdf), 1884, pp. 193–202. Page 193 gives the memoir of 1876, *Sopra i movimenti prodotti dalla luce e dal calore e sopra il radiometro di Crookes*, as published at Florence in July 1876 by Le Monnier; page 194 says that pages 22 to 27 of it are reprinted without a syllable changed. The memoir itself was not opened. The life: M. Gliozzi, “Bartoli, Adolfo”, [*Dizionario Biografico degli Italiani*](https://www.treccani.it/enciclopedia/adolfo-bartoli_res-4ff40786-87e7-11dc-8e9d-0016357eee51_%28Dizionario-Biografico%29/) 6, 1964.
[^333-2]: Type R. Ludwig Boltzmann, speech of 8 December 1895, in [*Populäre Schriften*](https://archive.org/details/populreschrifte00boltgoog), Leipzig 1905, p. 102: “Obwohl zuerst Student und dann jahrelang Assistent, hörte ich von ihnen nie ein anderes Wort, als es der Freund zum Freunde spricht” (“although first a student and then for years an assistant, I never heard from them any word other than a friend speaks to a friend”, this book's translation; “them” are Stefan and Loschmidt).
[^333-3]: Type D. L. Boltzmann, “Ableitung des Stefan'schen Gesetzes, betreffend die Abhängigkeit der Wärmestrahlung von der Temperatur aus der electromagnetischen Lichttheorie”, [*Annalen der Physik und Chemie* 22, issue 6](https://archive.org/details/sim_annalen-der-physik_1884_22_6), 1884, p. 291. The footnote of the page cites Maxwell, *Treatise on Electricity and Magnetism*, 1873, vol. II, article 792, p. 391. The statement on the pressure is given here as Boltzmann reports it.
[^333-4]: Type D. Bartoli, reprint of 1884 (note 1), pp. 194–195. The quotation is on p. 195.
[^333-5]: Type D. Bartoli, reprint of 1884, pp. 196–197. The quotation is on p. 197.
[^333-6]: Type D. Bartoli, reprint of 1884, pp. 197–198. The print has $v=298\,000\,000$ meters and $p=0{,}84$ milligram. The recomputation is this book's.
[^333-7]: Type D. Bartoli, reprint of 1884, pp. 198–201: the experiments at Bologna in 1874 (pp. 49–53 of the memoir), the conclusion on p. 200, the reservation from p. 54 of the memoir, also on p. 200, and the test with the lever on p. 201.
[^333-8]: Type D. Bartoli, “Nota alla memoria precedente”, printed after the reprint, pp. 200–202.
[^333-9]: Type D. L. Boltzmann, “Ueber eine von Hrn. Bartoli entdeckte Beziehung der Wärmestrahlung zum zweiten Hauptsatze”, [*Annalen der Physik und Chemie* 22, issue 5](https://archive.org/details/sim_annalen-der-physik_1884_22_5), 1884, p. 31. Its footnotes cite the abstract in *Beiblätter* 7, p. 251, 1883, and Bartoli's memoir of 1876. Eddy's paper was not opened; its year, 1882, is from Bartoli's reprint, p. 193. The signature “Graz, im März 1884” is on p. 39.
[^333-10]: Type D. Boltzmann, first paper, p. 32.
[^333-11]: Type D. Boltzmann, first paper, pp. 32–33; p. 33 read in the machine text of the scan.
[^333-12]: Type D. Boltzmann, first paper, pp. 33–34. The quotation is on p. 34.
[^333-13]: Type D. Boltzmann, first paper, pp. 34–38: the assumptions on pp. 34–35, the reversible cycle on p. 36, the adiabatic step and the second law on p. 37, the integral on p. 38.
[^333-14]: Type D. Boltzmann, first paper, p. 35; second paper, p. 292, footnote 2, which gives $\psi$ as the quantity written there $4\varphi(t)/cJ$ and cites p. 35. The correction of the factor is computed here.
[^333-15]: Type D. Boltzmann, first paper, p. 38.
[^333-16]: Type D. Boltzmann, first paper, p. 38. The value 0,0167 is cited there from Stefan and from Christiansen. The recomputed pressures and the ratio are this book's.
[^333-17]: Type D. Boltzmann, first paper, p. 35. The page of Bartoli that it cites, p. 24, is of the memoir of 1876.
[^333-18]: Type D. Boltzmann, first paper, p. 35, citing Christiansen, *Annalen* 21, p. 364, 1884.
[^333-19]: Type D. Boltzmann, first paper, p. 39.
[^333-20]: Type D. Boltzmann, second paper, p. 291. The method of the cube is cited there from Krönig, *Pogg. Ann.* 99, p. 315, 1856.
[^333-21]: Type D. Boltzmann, second paper, pp. 292–293.
[^333-22]: Type D. Boltzmann, second paper, p. 293.
[^333-23]: Type D. Boltzmann, second paper, p. 294.
[^333-24]: Type D. J. C. Maxwell, [*A Treatise on Electricity and Magnetism*](https://archive.org/details/electricandmagne02maxwrich), vol. II, first edition, Oxford 1873, Art. 792, p. 391. P. Lebedew, “Untersuchungen über die Druckkräfte des Lichtes”, [*Annalen der Physik* (4) 6](https://archive.org/details/sim_annalen-der-physik_1901_6_3), 1901, pp. 433–458, at p. 457 for the error and p. 458 for the conclusion.
[^333-25]: Not a claim about the past. The modern calculation uses the integrated spectrum derived in §36.3, so $\bar a=8\pi^5 k^4/(15c^3h^3)$. Equivalently, divide four times the [Stefan–Boltzmann constant](https://physics.nist.gov/cgi-bin/cuu/Value?sigma) by the speed of light. With SI values this gives $4(5.670374419\times10^{-8})/299792458\simeq7.56573\times10^{-16}$ in J m⁻³ K⁻⁴.
[^333-26]: Type D. Bartoli, reprint of 1884, p. 200 (purpose and date) and p. 202 (postscript).
[^333-27]: Type D. Boltzmann, second paper, pp. 293–294. The footnote cites Lecher, *Wien. Ber.* 85, p. 441, and *Annalen* 17, p. 477, 1882.
[^333-28]: Type D. Wilhelm Wien, [*Sitzungsberichte* of the Berlin Academy 1893](https://archive.org/details/sitzungsberichte1893deut), pp. 55–62, session of the physical-mathematical class of 9 February 1893, issued 16 February.
[^333-29]: Type D. E. F. Nichols and G. F. Hull, “Über Strahlungsdruck”, [*Annalen der Physik* (4) 12](https://archive.org/details/sim_annalen-der-physik_1903_12_2), 1903, from p. 225; the table is on p. 261 and the conclusion on p. 263.
[^333-30]: Type D. Boltzmann, first paper, pp. 38–39.



[^334-1]: Type D. W. Wien, “Eine neue Beziehung der Strahlung schwarzer Körper zum zweiten Hauptsatz der Wärmetheorie”, [*Sitzungsberichte* of the Berlin Academy 1893](https://archive.org/details/sitzungsberichte1893deut), pp. 55–62; p. 55: “Von Dr. Willy Wien in Charlottenburg. (Vorgelegt von Hrn. von Helmholtz.)” The session of 9 February is in the running heads.
[^334-2]: Type D. The same volume, foot of p. 62: “Ausgegeben am 16. Februar.”
[^334-3]: Type D. Wien 1893, p. 55. The footnote there reads “Wied. Ann. Bd. 32 S. 31 und 291. 1884.”; Boltzmann's two papers of 1884 are in volume 22 (§33.3).
[^334-4]: Type R. W. Wien, “Ein Rückblick”, written 1927, printed in *Aus dem Leben und Wirken eines Physikers*, Leipzig 1930; read in an online transcription on zeno.org, not compared with the print, pp. 1, 5.
[^334-5]: Type R. The same, pp. 2, 4–10. The year of the doctorate is also given by S. L. Wolff, “Wien, Wilhelm”, [*Neue Deutsche Biographie* 28](https://www.deutsche-biographie.de/gnd118767844.html), 2024, pp. 80–83 (type H).
[^334-6]: Type R. “Ein Rückblick”, pp. 10–12; the sentence on the risk is on p. 11.
[^334-7]: Type R. “Ein Rückblick”, pp. 12–18. The first paper with Holborn: L. Holborn and W. Wien, “Ueber die Messung hoher Temperaturen”, *Annalen der Physik und Chemie* 47, 1892, pp. 107–134 (type D).
[^334-8]: Type R. “Ein Rückblick”, pp. 16–17.
[^334-9]: Type D. Wien 1893, pp. 55–56.
[^334-10]: Type D. Wien 1893, pp. 56–57.
[^334-11]: Type D. Wien 1893, p. 57. The sentence in the print begins “Man kann dann aus dem zweiten Hauptsatz schliessen”.
[^334-12]: Type D. Wien 1893, p. 57; the last words run on to p. 58.
[^334-13]: Type D. Wien 1893, p. 58. The mean value of the cube is given on p. 56 as Boltzmann's.
[^334-14]: Type D. Wien 1893, pp. 58–59.
[^334-15]: Type D. Wien 1893, pp. 59–60. The count of the sign is this book's.
[^334-16]: Type D. Wien 1893, p. 61.
[^334-17]: Type D. Wien 1893, p. 62.
[^334-18]: Type D. Wien 1893, p. 62: “Nun verändert sich ausserdem mit der Temperatur jedes φ nach dem Stefan'schen Gesetze” (now each φ also changes with the temperature by Stefan's law, in this book's translation).
[^334-19]: Type D. Wien 1893, p. 62, which cites H. F. Weber, *Sitzungsberichte* of the Berlin Academy 1888, p. 565.
[^334-20]: Type D. M. Thiesen, “Über das Gesetz der schwarzen Strahlung”, [*Verhandlungen der Deutschen physikalischen Gesellschaft* 2](https://archive.org/details/verhandlungende01goog), 1900, p. 66, footnote 2: “Hr. Wien adoptiert die hier nicht ohne weiteres zulässige Vereinfachung der Betrachtung durch Zerlegung der Strahlung in drei aufeinander rechtwinklige Richtungen. Wie mir scheint, wird eine hierdurch eingeführte Ungenauigkeit compensiert durch eine eigentümliche Betrachtung, welche von der nicht näher begründeten Annahme ausgeht, dass eine Grösse, welche ihrer Natur nach, als Verhältnis zweier voneinander unabhängig unendlich klein zu setzenden Grössen, unbestimmt bleiben muss, als unendlich gross anzunehmen sei.” In this book's translation: Mr. Wien adopts the simplification, here not admissible without more, of resolving the radiation into three directions at right angles. As it seems to me, an inaccuracy thus introduced is compensated by a peculiar consideration that starts from the assumption, not further justified, that a quantity which by its nature, as the ratio of two quantities to be made infinitely small independently of each other, must remain undetermined, is to be taken as infinitely large.
[^334-21]: Type D. Wien 1894, p. 158.
[^334-22]: Type D. W. Wien, “Temperatur und Entropie der Strahlung”, [*Annalen der Physik und Chemie* 52](https://archive.org/details/sim_annalen-der-physik_1894_52_5), 1894, pp. 132–165; the derivation with the sphere on pp. 155–157, the sentence on pp. 157–158.
[^334-23]: Type D. O. Lummer and E. Pringsheim, “Die Vertheilung der Energie im Spectrum des schwarzen Körpers”, [*Verhandlungen der Deutschen physikalischen Gesellschaft* 1](https://archive.org/details/verhandlungende63unkngoog), 1899, pp. 23–41, at pp. 26–28; session of 3 February 1899.
[^334-24]: Type D. Thiesen 1900, p. 66, text and footnote 1.



[^335-1]: Type D. The addition is headed “Nachtrag im Juni 1896” (p. 487). F. Paschen, “Ueber Gesetzmässigkeiten in den Spectren fester Körper. Erste Mittheilung”, [*Annalen der Physik und Chemie* 58](https://archive.org/details/sim_annalen-der-physik_1896_58_3), 1896, pp. 455–492; the words quoted are on p. 492, signed “Hannover, Mai 1896”.
[^335-2]: Type D. W. Wien, “Ueber die Energievertheilung im Emissionsspectrum eines schwarzen Körpers”, [*Annalen der Physik und Chemie* 58](https://archive.org/details/sim_annalen-der-physik_1896_58_4), 1896, pp. 662–669, signed “Charlottenburg, Juni 1896”.
[^335-3]: Type H. H. Kant, “Paschen, Friedrich”, [*Neue Deutsche Biographie* 20](https://www.deutsche-biographie.de/gnd11889210X.html), 2001, pp. 82–83.
[^335-4]: Type D. Paschen 1896, p. 460.
[^335-5]: Type D. Paschen 1896, pp. 459–462 and, for the correction for the shutter, p. 484.
[^335-6]: Type D. Paschen 1896, Table V, pp. 475–476, and Table VI, pp. 477–478. Means, range and difference are this book's from the printed columns; the printed products run from 2513 to 2800. In one row of both tables, printed as 1357 degrees absolute, the computed columns agree with 1337, so that this temperature seems to be misprinted.
[^335-7]: Type D. Paschen 1896, p. 474, equations (5) and (7).
[^335-8]: Type D. Paschen 1896, pp. 487–491; the values and the footnote on p. 491. The form on p. 489 prints $cT^\beta$ in the denominator of the exponent where the constants of the same page require $\lambda T^\beta$.
[^335-9]: Type D. Paschen 1896, p. 487. The derivation of the shape from the form with $\alpha$ is this book's.
[^335-10]: Type D. Wien 1896, p. 662.
[^335-11]: Type D. Wien 1896, pp. 662–663.
[^335-12]: Type D. Wien 1896, pp. 664–665.
[^335-13]: Type D. Wien 1896, p. 665.
[^335-14]: Type D. Wien 1896, pp. 666–667.
[^335-15]: Type D. F. Paschen, “Über die Vertheilung der Energie im Spectrum des schwarzen Körpers bei niederen Temperaturen”, [*Sitzungsberichte* of the Berlin Academy 1899](https://archive.org/details/sitzungsberichte1899deutsch/page/419), pp. 405–420, at p. 419; session of 27 April 1899.
[^335-16]: Type D. Paschen 1896, p. 478.
[^335-17]: Type D. Wien 1896, p. 669: “Ist α nicht 5, so würde die Gesammtemission dem Stefan'schen Gesetze nicht folgen.” (If α is not 5, the total emission would not follow Stefan's law, in this book's translation.)
[^335-18]: Type D. Wien 1896, pp. 667–668; the condition of 1894 is in Wien, *Annalen der Physik und Chemie* 52, p. 159.
[^335-19]: Type D. Wien 1896, p. 669: “Als ich die Formel für φλ aus den erwähnten theoretischen Ueberlegungen abgeleitet hatte, war unabhängig davon von Hrn. Prof. Paschen die Formel [the formula with α] (wo α eine Constante ist), als die, seine Beobachtungen am besten wiedergebende, gefunden, und er hatte die Freundlichkeit, mir davon Nachricht zu geben und die Mittheilung seiner Formel an dieser Stelle zu gestatten.” (When I had derived the formula from the theoretical considerations mentioned, Prof. Paschen had found, independently of it, the formula with α as the one that reproduced the observations best, and was so kind as to inform me and to permit its communication here; in this book's translation.)
[^335-20]: Type D. F. Paschen, “Ueber Gesetzmässigkeiten in den Spectren fester Körper (Zweite Mittheilung)”, [*Annalen der Physik und Chemie* 60](https://archive.org/details/sim_annalen-der-physik_1897_60_4), 1897, pp. 662–723, signed “Hannover, Januar 1897”; Table III, pp. 674–675.
[^335-21]: Type D. Paschen 1897, pp. 709–711.
[^335-22]: Type D. Paschen 1897, p. 719, which cites W. Wien and O. Lummer, *Annalen der Physik und Chemie* 56, 1895, p. 451.
[^335-23]: Type D. Wien 1896, pp. 663–664.



[^336-1]: Type D. O. Lummer and E. Pringsheim, “Die Strahlung eines ‚schwarzen‘ Körpers zwischen 100 und 1300° C.”, [*Annalen der Physik und Chemie* 63](https://archive.org/details/sim_annalen-der-physik_1897_63), 1897, pp. 395–410, at p. 396, note 1, which names Ch. E. St. John, *Annalen* 56, 1895, pp. 433–450. St. John's paper was not opened for this book.
[^336-2]: Type H. “Lummer, Otto”, [*Neue Deutsche Biographie* 15](https://www.deutsche-biographie.de/gnd117667498.html).
[^336-3]: Type H. H. Rechenberg, “Pringsheim, Ernst”, [*Neue Deutsche Biographie* 20](https://www.deutsche-biographie.de/gnd117696021.html), 2001, pp. 723–724.
[^336-4]: Type D. W. Wien and O. Lummer, “Methode zur Prüfung des Strahlungsgesetzes absolut schwarzer Körper”, [*Annalen der Physik und Chemie* 56](https://archive.org/details/sim_annalen-der-physik_1895_56_11), 1895, pp. 451–456, at p. 453. The words quoted are printed in italics.
[^336-5]: Type D. Lummer and Pringsheim 1897, p. 395, note 1, signed “Lummer”.
[^336-6]: Type D. Lummer and Pringsheim 1897, p. 396.
[^336-7]: Type D. Lummer and Pringsheim 1897, pp. 396–397 and 400–401, and Table II, p. 408, for the runs in the furnace and in the bath. The comparison of the thermocouples with the gas thermometer is described by L. Holborn and W. Wien, *Annalen der Physik und Chemie* 47, 1892, and 56, 1895.
[^336-8]: Type D. Lummer and Pringsheim 1897, p. 409. The premises are stated by this book.
[^336-9]: Type D. Lummer and Pringsheim 1897, Table II, p. 408. The computed column is printed there; the factor 116 is the mean of the column $C$.
[^336-10]: Type D. Lummer and Pringsheim 1897, pp. 409–410. The fits with 3.93 (logarithms of the deflections) and 4.02 (deflections) are this book's.
[^336-11]: Type D. O. Lummer and E. Pringsheim, “Die Vertheilung der Energie im Spectrum des schwarzen Körpers”, [*Verhandlungen der Deutschen physikalischen Gesellschaft* 1](https://archive.org/details/verhandlungende63unkngoog), 1899, pp. 23–41, at pp. 30–32. The paper on the fourth power is O. Lummer and F. Kurlbaum, Physical Society of Berlin, 1898, not opened for this book.
[^336-12]: Type D. Lummer and Pringsheim, February 1899, p. 32, and p. 36 with its note, which runs on to p. 37. Equation (33.304) and its premises are this book's.
[^336-13]: Type D. Lummer and Pringsheim, February 1899, pp. 32–33.
[^336-14]: Type D. Lummer and Pringsheim, February 1899, p. 32 for the date of the series and Table I, p. 33. The standard error and the reading of the last column as 4 degrees are this book's.
[^336-15]: Type D. Lummer and Pringsheim, February 1899, pp. 34–35. The check of the constant $C$ is this book's.
[^336-16]: Type D. Lummer and Pringsheim, February 1899, pp. 38–39, Table III.
[^336-17]: Type D. Lummer and Pringsheim, February 1899, pp. 39–41.
[^336-18]: Type D. F. Paschen, “Über die Vertheilung der Energie im Spectrum des schwarzen Körpers bei niederen Temperaturen”, [*Sitzungsberichte* of the Berlin Academy 1899](https://archive.org/details/sitzungsberichte1899deutsch/page/406), pp. 405–420, at pp. 406–407.
[^336-19]: Type D. Paschen 1899, p. 405 for Planck, pp. 408–410 for the apparatus.
[^336-20]: Type D. Paschen 1899, p. 405 for the formula and p. 411, with note 3, for the dispersion and the shutter.
[^336-21]: Type D. Paschen 1899, pp. 413–414.
[^336-22]: Type D. Paschen 1899, p. 412, and p. 413 for the mean of bolometer III. The mean of the printed products is this book's.
[^336-23]: Type D. Paschen 1899, p. 419 for the value and the limits, p. 410 for the temperature differences.
[^336-24]: Type D. The logarithmic form is equation (X) of Lummer and Pringsheim, February 1899, p. 35, and it is used again in November, p. 222. The converse and what follows it in this subsection are this book's.
[^336-25]: Type D. Lummer and Pringsheim, February 1899, p. 36, with Table II; the sentence on the cause runs on to p. 37. The last digit of the fourth wavelength is blurred in the scan; compared with the figures 3 and 8 of the same page it is read here as 3.
[^336-26]: Type D. Lummer and Pringsheim, February 1899, p. 35 for the statement on the deviations. The ratios are this book's, from Table II and the constants of p. 35.
[^336-27]: Type D. Paschen 1899, pp. 415–416, with the table of $\lg J$ for bolometer V on p. 416. The footnote of that page leaves out the line at 1.887 μ from the mean. The least-squares fit is this book's.
[^336-28]: Type D. O. Lummer and E. Pringsheim, “1. Die Vertheilung der Energie im Spectrum des schwarzen Körpers und des blanken Platins; 2. Temperaturbestimmung fester glühender Körper”, [*Verhandlungen der Deutschen physikalischen Gesellschaft* 1](https://archive.org/details/verhandlungende63unkngoog), 1899, pp. 215–235, at p. 215, and pp. 219–220 for the second prism.
[^336-29]: Type D. Lummer and Pringsheim, November 1899, Table I, p. 218. The last column of the print, the difference of $T_B$ from $T$, is left out here.
[^336-30]: Type D. Lummer and Pringsheim, November 1899, pp. 219–221. L. Holborn and L. Day are cited there for the extrapolation.
[^336-31]: Type D. Lummer and Pringsheim, November 1899, p. 222, which cites H. Beckmann, dissertation, Tübingen 1898, and H. Rubens, *Annalen der Physik und Chemie* 69, 1899, p. 576. Beckmann's dissertation was not opened; the value 24000 is given here as Lummer and Pringsheim give it. The paper of Rubens is “Ueber die Reststrahlen des Flussspathes”, [*Annalen der Physik und Chemie* 69](https://archive.org/details/sim_annalen-der-physik_1899_69_3), 1899, pp. 576–588; the values 24250 and 26000 are on pp. 583 and 585–586.
[^336-32]: Type D. Lummer and Pringsheim, November 1899, pp. 223–224.
[^336-33]: Type D. Lummer and Pringsheim, November 1899, p. 224.
[^336-34]: Type D. Lummer and Pringsheim, November 1899, p. 225. The formula printed above these words on that page has the exponent $-\lambda/cT$, a misprint for $-c/\lambda T$, which p. 224 prints. The translation is this book's.
[^336-35]: Type D. Lummer and Pringsheim, February 1899, pp. 36 and 40 (Tables II and IV); Paschen 1899, p. 416; Lummer and Pringsheim, November 1899, p. 222.
[^336-36]: Type D. Lummer and Pringsheim, November 1899, p. 223.
[^336-37]: Type D. Paschen 1899, p. 416, note 4, on the short end; Lummer and Pringsheim, November 1899, p. 226. Equations (33.310) to (33.312), and the shares of 16 and 28 percent, are this book's.
[^336-38]: Type D. Lummer and Pringsheim, February 1899, p. 37, note 3, and Paschen 1899, p. 419. The paper of H. Wanner and Paschen, *Sitzungsberichte* of the Berlin Academy 1899, pp. 5–11, was not opened for this book. Paschen 1899, p. 419, gives the date, 12 January 1899, and calls the value considerably less accurate than that of April. Lummer and Pringsheim wrote in February that the conclusions of Paschen and Wanner cannot be judged until it is known how closely their radiator obeys the formula (p. 37, note 3, running on to p. 38). The description of the radiator is theirs.
[^336-39]: Type H. The value $c_2=14388$ μ·degree is computed from the constants of nature that are fixed in the SI (Chapter 21).
[^336-40]: Type D. Lummer and Pringsheim, November 1899, p. 226. For 2 February 1900, [*Verhandlungen der Deutschen physikalischen Gesellschaft* 2](https://archive.org/details/verhandlungende01goog), 1900, p. 37.



[^337-1]: Type D. Max Planck, “Über irreversible Strahlungsvorgänge. Erste Mittheilung”, [*Sitzungsberichte* of the Berlin Academy 1897](https://archive.org/details/sitzungsberichte1897deutsch), session of 4 February 1897, pp. 57–68: the task on p. 57, the gas theory and the footnote on Zermelo and Boltzmann on p. 58.
[^337-2]: Type D. The same paper, p. 58.
[^337-3]: Type D. Ludwig Boltzmann, “Über irreversible Strahlungsvorgänge”, the same volume, pp. 660–662, session of 17 June 1897, p. 660. The paper ends on p. 662 with the date of issue, 24 June. The words on the hypothesis are on p. 661.
[^337-4]: Type D. The same note, pp. 660–661. The example of the plane wave begins on p. 660 and ends on p. 661, where the quotation stands. The premise stated there is that there is neither Joule heat nor a process outside Maxwell's equations, such as hysteresis.
[^337-5]: Type D. M. Planck, the same title, “Zweite Mittheilung”, [*Sitzungsberichte* 1897, second half](https://archive.org/details/sitzungsberichte1897deut), session of 8 July 1897, pp. 715–717: the quotation and the condition on p. 715, the reversal and the second quotation on p. 716.
[^337-6]: Type D. The same paper, p. 717. The paper writes $f$ and $g$ for the two waves.
[^337-7]: Type D. L. Boltzmann, “Über irreversible Strahlungsvorgänge. Zweite Mittheilung”, the same volume, session of 18 November 1897, pp. 1016–1018, p. 1016. The sentence on the closed mirror space begins on this page.
[^337-8]: Type D. The same note, p. 1018. The quotation and the sentence on finite differences end the third point.
[^337-9]: Type D. M. Planck, “Dritte Mittheilung”, the same volume, session of 16 December 1897, pp. 1122–1145: the three requirements on p. 1123.
[^337-10]: Type D. The same paper, pp. 1123–1124.
[^337-11]: Type D. The same paper, §§ 1–4, pp. 1125–1128: the field equations on pp. 1125–1126, the boundary conditions (8), (9) and (10) on p. 1128.
[^337-12]: Type D. The same paper, § 9, pp. 1135–1136, equations (18) and (19), and § 3, p. 1128, equations (6) and (7), for the expansion at the center and the field there.
[^337-13]: Type D. The same paper, § 10, p. 1137: equation (24), its reading in words, and the statement of when the solution is fixed.
[^337-14]: Type D. The same paper, equation (22), used on p. 1137. The split into two halves and the account of $K$ and $L$ are this book's.
[^337-15]: Type D. The same paper, § 12, p. 1139. The print writes the particular solutions out in sines and cosines; the general form given here is this book's.
[^337-16]: Type D. L. Boltzmann, “Über vermeintlich irreversibele Strahlungsvorgänge. Dritte Mittheilung”, [*Sitzungsberichte* of the Berlin Academy 1898](https://archive.org/details/sitzungsbericht33unkngoog), pp. 182–187, session of 3 March 1898, issued 10 March; p. 182.
[^337-17]: Type D. The same note, p. 183; the two functions are also printed in Planck's paper of 7 July 1898, p. 476. The proof in two lines is this book's arrangement.
[^337-18]: Type D. The same note, pp. 186–187; the quotation is on p. 187. Boltzmann notes there that in this example the derivative of the function of the wave jumps at one place, which does not matter for the point.
[^337-19]: Type D. Planck's paper of 16 December 1897, pp. 1124–1125, and § 15, pp. 1141–1143; the quoted words and the bound are on p. 1143. The print writes a German capital T for $\tau=2R/c$.
[^337-20]: Type D. M. Planck, “Vierte Mittheilung”, [*Sitzungsberichte* of the Berlin Academy 1898](https://archive.org/details/sitzungsberichte1898deut), session of 7 July 1898, pp. 449–476, § 26, p. 475.
[^337-21]: Type D. The same section, p. 476.
[^337-22]: Type D. The same paper, § 22, pp. 468–469.
[^337-23]: Type D. The same paper, equation (70), p. 469. The paper writes a German capital J for the intensity.
[^337-24]: Type D. The same paper, §§ 23–24, pp. 471–473; the increase of the sum is on p. 473.
[^337-25]: Type D. The same paper, § 26, p. 476.
[^337-26]: Type D. The same paper, § 25, pp. 473–474; the quoted words are on p. 473.
[^337-27]: Type D. M. Planck, “Ueber irreversible Strahlungsvorgänge”, [*Annalen der Physik* (4) 1](https://archive.org/details/sim_annalen-der-physik_1900_1_1), 1900, pp. 69–122, received 7 November 1899, p. 75. The footnote there cites Boltzmann's *Vorlesungen über Gastheorie* 1, p. 21.
[^337-28]: Type R. M. Planck, “Wissenschaftliche Selbstbiographie”, written 1945, in M. Planck, [*Vorträge, Reden, Erinnerungen*](https://archive.org/details/MaxPlanckVortraegeRedenErinnerungen), p. 63, read in the machine text of the scan; paraphrased here.



[^338-1]: Type D. Max Planck, “Über irreversible Strahlungsvorgänge. Fünfte Mittheilung (Schluss)”, [*Sitzungsberichte* of the Berlin Academy 1899](https://archive.org/details/sitzungsberichte1899deutsch/page/440), pp. 440–480, general session of 18 May 1899, issued 1 June: the plan of the paper on pp. 440–441.
[^338-2]: Type D. M. Planck, “Absorption und Emission electrischer Wellen durch Resonanz”, session of 21 March 1895, reprinted by the author in [*Annalen der Physik und Chemie* 57](https://archive.org/details/sim_annalen-der-physik_1896_57_1), 1896, pp. 1–14, p. 14. The same passage is on p. 301 of the *Sitzungsberichte* of 1895.
[^338-3]: Type D. The paper of 1895, on absorption and emission, pp. 7–9 of the reprint; and M. Planck, “Ueber electrische Schwingungen, welche durch Resonanz erregt und durch Strahlung gedämpft werden”, session of 20 February 1896, first printed in the *Sitzungsberichte* of 1896, from p. 151, and reprinted in *Annalen der Physik und Chemie* 60 (1897), from p. 577: the energy of the resonator is equation (19), p. 589, the damping by radiation equations (25) and (27), pp. 591–592, and the equation of the resonator equation (31), p. 593.
[^338-4]: Type D. The paper of 18 May 1899, equation (1), p. 441, with a footnote that cites the paper of 1896. The paper writes $\nu_0$ for the frequency of the resonator.
[^338-5]: Type D. The same paper, equations (2)–(4), p. 442; the remark on negative absorption is on the same page. The paper writes $U_0$.
[^338-6]: Type D. The same paper, pp. 442–443. The phase is the paper's $\gamma_\nu$.
[^338-7]: Type D. The same paper, pp. 449–451, read in part in the machine text of the scan. On p. 451 the paper notes that the assumption of a definite intensity for each frequency had always been made in the theory of heat and light radiation.
[^338-8]: Type D. The same paper, § 9, pp. 451–453; the hypothesis and the name are on p. 453.
[^338-9]: Type D. The same paper, equation (22) and the statement in spaced type, p. 455.
[^338-10]: Type D. The same paper, equations (32) and (33), p. 460. The paper writes $\mathfrak K$ for the intensity of one linearly polarized ray; its $\vartheta$ there is the angle with the resonator, written $\theta$ here.
[^338-11]: Type D. The same paper, equation (34), p. 461, equation (49), p. 470, and the relation between $u_\nu$ and $\mathfrak K$ on p. 471.
[^338-12]: Type D. The same paper, equation (41) and (43), p. 465, and pp. 465–466 for the entropy of the rays. The paper writes “log”.
[^338-13]: Type D. The same paper, § 18, pp. 467–469, read in the machine text of the scan.
[^338-14]: Type D. The same paper, § 19, p. 470: the imagined transfer between resonators of frequencies $\nu$ and $\nu_1$, and equation (50). The identification with the thermodynamic temperature is in §§ 20–21, pp. 472–474, read in the machine text of the scan.
[^338-15]: Type D. The same paper, § 23, p. 475, with footnotes to the works of Wien, Paschen, Wanner, Lummer and Pringsheim.
[^338-16]: Type D. The same paper, equations (52)–(54), p. 471.
[^338-17]: Type D. The same paper, p. 476.
[^338-18]: Type D. The same paper, p. 477.
[^338-19]: Type D. The same paper, § 25, pp. 478–479, equation (57). Kurlbaum's measurement is cited there from *Annalen der Physik und Chemie* 65 (1898), p. 754; Paschen's value from the *Sitzungsberichte* of 27 April 1899. The value 14455 with its error of 40 is on p. 419 of that paper (§33.6).
[^338-20]: Type D. The same paper, § 26, pp. 479–480. The value of the constant of gravitation is cited from F. Richarz and O. Krigar-Menzel (1898).
[^338-21]: Type D. M. Planck, “Ueber irreversible Strahlungsvorgänge”, [*Annalen der Physik* (4) 1](https://archive.org/details/sim_annalen-der-physik_1900_1_1), 1900, pp. 69–122, received 7 November 1899, p. 88, footnote 1. The footnote names p. 450 of the paper of 18 May. That the remark came after 18 May is this book's inference from the wording.
[^338-22]: Type D. Paschen's paper is headed “Vorgelegt von Hrn. Planck” (*Sitzungsberichte* of the Berlin Academy 1899, p. 405).
[^338-23]: Type D. The journal version, p. 117, footnote 3, “Anm. bei d. Corr.”



[^339-1]: Type D. [*Verhandlungen der Deutschen Physikalischen Gesellschaft* 2](https://archive.org/details/verhandlungende01goog), 1900, Nr. 3, p. 37, minutes of the session of 2 February 1900. On 19 October Planck wrote of having maintained the necessity of Wien's law before the Society also (the same volume, p. 202).
[^339-2]: Type D. M. Thiesen, “Über das Gesetz der schwarzen Strahlung”, the same volume, Nr. 5, pp. 65–66, headed as a lecture of 2 February; the day of issue of the number was not seen. The footnote on p. 66 says that the form given is absent in Wien.
[^339-3]: Type D. M. Planck, “Entropie und Temperatur strahlender Wärme”, [*Annalen der Physik* (4) 1](https://archive.org/details/sim_annalen-der-physik_1900_1_4), 1900, pp. 719–737, signed March 1900, received 22 March: pp. 719–720. The paper cites Paschen's observations from the *Sitzungsberichte* of 1899, p. 959, and Lummer and Pringsheim from the *Verhandlungen* 1, 1899, p. 215.
[^339-4]: Type D. The same paper, p. 720.
[^339-5]: Type D. The same paper, p. 725.
[^339-6]: Type D. The same paper, equations (1)–(3), pp. 726–727. The paper writes $\vartheta$ for the angle written $\theta$ here. The paper names the angle between the plane of polarization of $\mathfrak K$ and that plane; the plane of polarization of that usage stands at right angles to the electric field.
[^339-7]: Type D. The same paper, equations (4)–(9), p. 728.
[^339-8]: Type D. The same paper, equations (9a)–(13), pp. 729–730.
[^339-9]: Type D. The same paper, pp. 730–731; the footnote on Thiesen is on p. 730.
[^339-10]: Type D. M. Planck, “Ueber irreversible Strahlungsvorgänge”, *Annalen der Physik* (4) 1, 1900, § 23, pp. 117–118. The paper of March 1900 cites this version as its earlier work, on p. 719.
[^339-11]: Type D. The same paper, § 6, pp. 731–732.
[^339-12]: Type D. The same paper, p. 732, equations (14) and (15), and p. 733. The paper writes “log”, and $\vartheta$ for the temperature.
[^339-13]: Type D. The same paper, p. 720: “wenn sich auch die Gründe, welche dieselbe stützen, zum Teil etwas verschoben haben”.
[^339-14]: Type D. M. Planck, “Ueber eine Verbesserung der Wien'schen Spectralgleichung”, *Verhandlungen* 2, 1900, Nr. 13, p. 203, presented on 19 October 1900, in the [same volume](https://archive.org/details/verhandlungende01goog).


