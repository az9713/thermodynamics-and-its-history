# Chapter 37 plan. The atoms counted

Stage W1, 2026-12-22. Sources: EVIDENCE.md PART 42 (REPORT 42.1 Einstein, Sutherland and Smoluchowski; 42.2 Perrin; 42.3 the counts; 42.4 lives), LEDGER.md entries L37-E, P, C, V, LIVES.md "Chapter 37 persons". Rules for writers: `ch37/BRIEF.md`. Chapter head, symbols and fixed tags: `ch37/CH37-FRAME.md`. The numbers of this plan: `code/ch37/plan_numbers.py` (PASS; it writes no file).

## 1. The question and the claim

**Question for the reader.** Can the motion of a visible particle give the number of molecules?

**Answer that the chapter can support.** Yes, under stated premises. The premises are: the particle has the mean kinetic energy of a molecule; its steps in separate times are independent; the liquid resists it as Stokes's law says.
- The molecular theory gives grains an osmotic pressure. With the friction this fixes the diffusion coefficient, $D=RT/(6\pi\eta aN_A)$ (Einstein, May 1905; the same relation in Sutherland, printed 1905).
- Independent steps give a displacement that grows as the square root of the time, $\langle x^2\rangle=2Dt$. A length, a time, a radius and a viscosity then give $N_A$.
- The thesis (30 April 1905) gives $N_A$ and the size of a sugar molecule from viscosity and diffusion. Its viscosity law had the factor 1. The right factor is 2.5, found in January 1911.
- Perrin counts grains at different heights (1908 to 1909) and measures displacements and rotations with Chaudesaigues and Dabrowski.
- Rutherford and Geiger (1908) and Millikan (1911) measure a charge. The charge of one gram-equivalent then gives $N_A$.

**What the agreement shows.** The values printed in 1911 by Millikan, Einstein, Perrin and Bancelin lie between 59 and $70\cdot10^{22}$. Laws with different premises give one order of magnitude and agree within about 20 percent. Under the opposite view, matter without a smallest part, no such number would exist, and none of these laws gives a reason why the numbers should be near one another.

**What it does not show.** That the values are equal within their errors: most prints state no error. That the methods are independent in each input (section 37.10 lists the shared ones). That the value 70,5 was right: it is 17 percent above the modern one.

**Main results of the chapter entry and their sections.** (1) Size of molecules: 37.3 and 37.9. (2) Displacement law: 37.1, 37.2, general form 37.4. (3) Perrin's values: 37.6 and 37.7. Result ids: E:Einstein:R6: 37.3, 37.9. R7: 37.1, 37.2. R8: 37.4.

## 2. Story line

1. **Pick-up.** §36.9 ends with a mirror pushed by light, in motions "durchaus analog" to those of particles in a liquid, and with the question whether such pushes can be seen and can count the molecules. The chapter head goes back from September 1909 to May 1905.
2. **37.1** Bern, May 1905. Thermodynamics gives grains no osmotic pressure; the molecular theory does. A force balance that Nernst used in 1888 and Sutherland used at Melbourne gives the diffusion coefficient.
3. **37.2** The same paper. Diffusion is the sum of steps. The paper asks for an experimenter, and does not judge whether this is the Brownian motion.
4. **37.3** Bern, 30 April 1905 to January 1906. Sugar in water: two equations for size and number. A derivative is wrong; the correction comes in January 1911.
5. **37.4** Bern, December 1905. Siedentopf has written or spoken; now the paper has the name Brownian motion. One general law gives displacement, rotation and the distribution with height.
6. **37.5** Lemberg, July 1906. Smoluchowski goes through the collisions, and gets a number that is larger by the root of 64/27.
7. **37.6** Paris, May 1908 to September 1909. Perrin counts grains, not knowing at first that the height law was in print.
8. **37.7** Paris, November 1908 to September 1909. An unfavorable test by V. Henri stands in print. Chaudesaigues, then Dabrowski, and Perrin test the displacement; Perrin watches spheres turn.
9. **37.8** Manchester, June 1908. Another road: Rutherford and Geiger count alpha particles one by one.
10. **37.9** From Einstein's letter of November 1909 to May 1911. Bancelin measures the viscosity of an emulsion and finds too much. Hopf finds the error. The factor becomes 2.5 and $N_A$ becomes $6{,}56\cdot10^{23}$.
11. **37.10** Chicago and Paris, 1909 to 1911. Millikan's drops give 4,891. Perrin answers in print that the agreement near 4,8 is accidental. The section puts the numbers and their premises side by side.
12. **Hand-over.** The equal share of energy, $\tfrac12kT$ for each square, has passed the test on grains. The same share fails for the heat of solids in the cold. Chapter 38 opens there: why does the heat of an atom go to zero in the cold?

Order in time: 37.8 (June 1908) stands after 37.7 (to September 1909). Open it with its date and one sentence that goes back.

## 3. Boundaries (exact)

| Chapter | It owns | Chapter 37 may say |
|---|---|---|
| 22 | Viscosity of gases | Nothing new. Stokes's drag on a sphere is in no finished chapter (search of all chapter files, 2026-12-22): it is proved in 37.1. |
| 23 | Size and number of molecules from the mean path; the table of §23.7; Loschmidt's name (§23.8) | One sentence and a citation. Perrin's comparison with van der Waals's equation (N = 62): as Perrin's words only. |
| 24 | The exponential law in a field of force, (24.138) | Cite it in 37.4 and 37.6. New: Einstein's use for a visible body, p. 376. |
| 29 | Osmotic pressure by thermodynamics: (29.303), (29.306), (29.361) | Cite. New: the statistical derivation for molecules and grains alike. Do not repeat the semipermeable wall arguments. |
| 30 | Nernst's force balance (30.302), (30.303); $D=RT/f$ (30.304) | Cite. New: suspended bodies, and $f=6\pi\eta aN_A$. |
| 34 | $h$, $k$ (34.361), $N$ (34.421) and $e$ (34.429) from radiation; the misread 640 | Cite 6.175 and 4,69 in 37.8 and 37.10. No derivation. |
| 35 | Canonical law (35.61); Einstein's shell and small part (35.361); the constant κ of 1904 (§35.9), with $k=2\varkappa$ | Cite as Einstein's own starting point; one sentence in 37.1 says that $R/N$ is $2\varkappa$. No repeat of the ensembles. |
| 36 | Light quanta; the mirror (36.483) with $\langle\Delta^2\rangle=2\Gamma\tau kT$; $N=6{,}17\cdot10^{23}$ from radiation | One sentence in 37.4 on the radiation remark of December 1905 (pp. 374 to 375). (36.483) is the momentum form for the mirror; 37.4 owns the displacement form. State the link once. |
| 38 | Specific heats; Einstein 1907; Nernst's theorem | Nothing. The last paragraph of 37.10 names the question only. |
| 39 | Brussels, 30 October to 3 November 1911; Perrin's table "Convergence des déterminations"; the meeting of Einstein and Perrin; the later lives | Nothing of the report of 1911. The table of 37.10 is this book's, from papers printed before October 1911. Perrin's own table of 1909 (memoir, p. 111) belongs to 37.10. |

**Dependencies on finished text.** 23, 24, 29, 30, 34, 35 and 36.9. All of these are written. The entry's "depends on" line has 23, 29, 34, 35 (decision 4).

## 4. Why ten sections

- The chapter has six proofs with different premises (pressure and drag; steps; strained flow; general law; collisions; corrected stresses) and four measurements with four items each (heights; displacements and rotation; alpha particles; oil drops).
- The thesis has two sections, 37.3 and 37.9, because the error and its correction are five years apart, and Perrin's grains are the reason for the correction. 37.9 needs 37.6.
- Not split: the pressure, the drag and $D$ make one argument (37.1). Millikan and the comparison make one section (37.10), because Perrin's printed dispute of May 1911 is about Millikan's number.
- Not separate: Regener (in 37.8), Sutherland (in 37.1), Svedberg and V. Henri (in 37.7), Ostwald's preface (in 37.10, one paragraph).
- Expected length: 37.1, 37.3, 37.6, 37.7, 37.8 and 37.10 about 5,000 words; 37.2 and 37.4 about 4,500; 37.5 and 37.9 about 4,000. No text for length alone.

## 5. The ten sections

| Section | Equation tags | Note prefix | Script | File |
|---|---|---|---|---|
| 37.1 | (37.1)–(37.60) | 371-n | `ep371_pressure.py` | `ch37/ep371.md` |
| 37.2 | (37.61)–(37.120) | 372-n | `ep372_steps.py` | `ch37/ep372.md` |
| 37.3 | (37.121)–(37.180) | 373-n | `ep373_sugar.py` | `ch37/ep373.md` |
| 37.4 | (37.181)–(37.240) | 374-n | `ep374_general.py` | `ch37/ep374.md` |
| 37.5 | (37.241)–(37.300) | 375-n | `ep375_collisions.py` | `ch37/ep375.md` |
| 37.6 | (37.301)–(37.360) | 376-n | `ep376_heights.py` | `ch37/ep376.md` |
| 37.7 | (37.361)–(37.420) | 377-n | `ep377_paths.py` | `ch37/ep377.md` |
| 37.8 | (37.421)–(37.480) | 378-n | `ep378_alpha.py` | `ch37/ep378.md` |
| 37.9 | (37.481)–(37.540) | 379-n | `ep379_factor.py` | `ch37/ep379.md` |
| 37.10 | (37.541)–(37.600) | 3710-n | `ep3710_drops.py` | `ch37/ep3710.md` |

Chapter head: notes 370-n. Scripts: `code/ch37/`.

**Rule for the numbers.** Seven tags are fixed: (37.1), (37.2), (37.61), (37.121), (37.122), (37.181), (37.182). They are the first one or two numbered displays of their sections, so they cannot break the order. A section numbers its other displays in reading order. Another section cites such a display by section and words.

Short names: E05 = Einstein, Ann. d. Phys. (4) 17, 549–560. T06 = Ann. d. Phys. (4) 19, 289–306 (the thesis text). E06 = Ann. d. Phys. (4) 19, 371–381. E11 = Ann. d. Phys. (4) 34, 591–592. S04, S05 = Sutherland, Dunedin report, 117–121, and Phil. Mag. (6) 9, 781–785. Sm06 = Smoluchowski, Ann. d. Phys. (4) 21, 756–780. P09 = Perrin, Ann. chim. phys. (8) 18, 5–114. RG1, RG2 = Rutherford and Geiger, Proc. R. Soc. A 81, 141–161 and 162–173. M11 = Millikan, Phys. Rev. 32, 349–397.

### 37.1 Bern, May 1905. Grains that press like molecules

**Question.** Does a grain that a microscope shows exert an osmotic pressure, and what follows for its motion?

**Persons.** Einstein (core; whole-life sheet in Chapter 35, only 1905 here); Sutherland (supporting; short sheet, REPORT 42.4); Nernst (by citation of §30.6).

**Sources.** E05, pp. 549–555; T06, pp. 302–304 (the same $D$ for sugar); S04, pp. 117–119 and contents list; S05, pp. 781–783. REPORT 42.1, parts 2, 6 and 8.

**Content.** Quote the opening (p. 549) with "Es ist möglich, daß ... identisch sind" and "kein Urteil". The conflict: classical thermodynamics gives no pressure to suspended bodies; the molecular theory does, because a grain differs from a dissolved molecule only by its size (pp. 550–551). The free energy and the state integral (pp. 551–553). The balance of force and diffusion (pp. 554–555). Then Sutherland: a paper listed for Tuesday 12 January 1904, printed in a report with the imprint Wellington 1905, has $D=RT/6\pi\eta a$ (p. 119); the paper of June 1905, signed Melbourne, March 1905, has the number $C$ of molecules in a gram-molecule and a term for slip. Sutherland wants the mass of albumin and does not solve for $C$. Einstein's §5 solves for $N$.

**Proofs and premises.**
- Fixed tag (37.1): $D=RT/(N_A\,6\pi\eta a)=kT/\Gamma$ with $\Gamma=6\pi\eta a$. Fixed tag (37.2): the drag $F=6\pi\eta aU$.
- *Pressure.* State integral of liquid and $n$ grains in the part $V^*$: $Z=J\,V^{*n}$ with $J$ independent of $V^*$; $p=kT\,\partial\ln Z/\partial V^*=nkT/V^*$. Premises: canonical law (35.61); grains do not act on one another (dilute); the liquid is homogeneous and the wall layer is small; the total volume of the liquid does not change when the wall moves. Give the change of variables that shows the independence of $J$. Original: the print uses $F=-(RT/N)\ln B$ from the papers of 1902 and 1903.
- *Balance.* Force $K$ on each grain in equilibrium: $Kn=kT\,dn/dx$. The same state as two flows: $Kn/\Gamma=D\,dn/dx$. So $D=kT/\Gamma$; $K$ cancels. Premises: the drift under $K$ and the diffusion add; $D$ does not depend on $K$; van 't Hoff's law for grains, just proved.
- *Stokes's law, in full (modern proof; the prints cite Kirchhoff).* Equations $\nabla p=\eta\nabla^2\mathbf u$, $\nabla\cdot\mathbf u=0$. Premises: steady flow; inertia neglected, $\rho Ua/\eta\ll1$; no slip at $r=a$; infinite liquid at rest far away. Give the solution, check the four conditions, prove uniqueness by the dissipation integral, and show that the traction is the constant $3\eta\mathbf U/2a$; times $4\pi a^2$ gives (37.2). Check of the premise: for $a=0.5$ µm, a speed of $10^{-3}$ cm/s in water gives $\rho Ua/\eta$ of about $5\cdot10^{-6}$.
- *Slip.* State Sutherland's (3) with its limits $6\pi$ and $4\pi$. Proof of the limit $4\pi$: exercise 1.

**Numbers.** $kT/\Gamma$ for $a=0.5$ µm in water at 17° with 0,011 and the modern $N_A$. Dates of S04 and S05 as printed.

**Ends with.** $D$ for a grain is known. But what does an eye see when a grain diffuses?

**Do not claim.** Priority of either author beyond the printed dates. That Sutherland was at Dunedin. A link between Einstein and Sutherland (none seen in the pages read). That E05 has discovered the Brownian motion.

### 37.2 Bern, May 1905. The square root of the time

**Question.** How far does a grain go in a given time, if its steps are independent?

**Persons.** Einstein.

**Sources.** E05, pp. 556–560. REPORT 42.1, part 2, with "Chain of the main result".

**Content.** The interval $\tau$: small against the times that one observes, long enough for independence (p. 556). The expansion and the diffusion equation (pp. 557–558). $\lambda_x=\sqrt{2Dt}$ (p. 559). The example, 0,8 µ in one second and about 6 µ in one minute. The formula solved for $N$ and the wish (p. 560).

**Proofs and premises.**
- Fixed tag (37.61): $\langle x^2\rangle=2Dt=\dfrac{RT}{N_A}\dfrac{t}{3\pi\eta a}$.
- *Original.* $f(x,t+\tau)=\int f(x+\Delta,t)\varphi(\Delta)\,d\Delta$, expanded to first order in $\tau$ and second in $\Delta$. Gaps to name: a $\tau$ of this kind is assumed to exist; the dropped terms are not estimated.
- *Modern 1, no expansion.* Independent steps with mean 0 and variance $\sigma^2$: the cross terms vanish and $\langle x^2\rangle=\sigma^2t/\tau$ for whole multiples of $\tau$. Premises: equal distribution, independence, finite variance.
- *Modern 2, the bridge.* Show that the $D$ of the steps, $\sigma^2/2\tau$, is the $D$ of Fick's flux in (37.1): multiply the diffusion equation by $x^2$ and integrate twice by parts. Premise: $f$ and $x\,\partial f/\partial x$ vanish fast enough far away.
- *Modern 3.* Limit of small steps: with $\sigma^2/\tau$ fixed and $\langle|\Delta|^3\rangle/\tau\to0$ the expansion error goes to zero for smooth $f$. The Gaussian solution; the shape for finite numbers of steps is only approximate.
- The mean speed $\sqrt{\langle x^2\rangle}/t$ grows without limit as $t\to0$: the law has a lower limit in time. Point to 37.4.

**Numbers.** 0.795 µm and 6.15 µm with the printed inputs ($N=6\cdot10^{23}$, 0,0135, 290 degrees). The printed viscosity for 17° is the value that T06, p. 305, gives for 9,5°; with 0,011 (P09, p. 77) one second gives 0.88 µm.

**Ends with.** "Möge es bald einem Forscher gelingen ..." (p. 560). Eleven days before the receipt, a longer text on sugar had been dated.

**Do not claim.** That a grain has the speed $\lambda_x/t$. That $\tau$ is measured.

### 37.3 Bern, 30 April 1905 to January 1906. Sugar in water

**Question.** Can viscosity and diffusion together give the size and the number of dissolved molecules?

**Persons.** Einstein; Grossmann (dedication; tie known from Chapter 35); Kleiner and Burkhardt (referees, title page).

**Sources.** T06, all pages; the separate thesis, Bern 1905 (ETH copy); Landolt and Börnstein 1905, pp. 81 and 372. REPORT 42.1, parts 3 and 7.

**Content.** The idea: large molecules in a small-molecule liquid act as spheres (p. 289). The flow around one sphere in a pure strain (pp. 290–294). The heat in a large ball (pp. 295–296), the mixture (pp. 297–301), the printed law $k^*=k(1+\varphi)$. Sugar: 2,45 cm³ for 1 g against 0,61 for solid sugar, and the reading "bound water" (pp. 301–302). The two equations (p. 304). Three sets of data, two numbers so far. The dates: signed 30 April; received by the *Annalen* 19 August; supplement January 1906. The footnote with page 549 of a volume that had not reached that page on 30 April was set later (inference).

**Proofs and premises.**
- Fixed tag (37.121): the velocity and pressure around a rigid sphere in a strain with principal rates $E_1+E_2+E_3=0$. With $M=\sum E_ix_i^2$: $u_i=E_ix_i\big(1-\tfrac{a^5}{r^5}\big)-\tfrac52\big(\tfrac{a^3}{r^5}-\tfrac{a^5}{r^7}\big)x_iM$, $p=p_0-5\eta a^3M/r^5$. Proof: check the equations and the boundary conditions; uniqueness as in 37.1.
- Fixed tag (37.122): with $\eta^*=\eta(1+c\varphi)$, $N_Aa^3=\dfrac{3}{4\pi c}\dfrac{\mathcal M}{\rho}\Big(\dfrac{\eta^*}{\eta}-1\Big)$ and $N_Aa=\dfrac{RT}{6\pi\eta D}$, so $N_A\propto\sqrt c$. Premises: spheres; large against the molecules of the solvent; dilute; no slip; slow flow; one radius in both experiments. The print has $c=1$.
- *The averaging.* The mean strain of the mixture is smaller by the factor $1-\varphi$. Show why the volume integral converges only conditionally and what the outer surface gives. The print does not argue this.
- *The printed result, marked as wrong at once.* State the heat of the print, $W=2\delta^2\eta(V-\Phi)$ with $\delta^2=\sum E_i^2$, and that the right result is in 37.9. Do not derive the wrong stress as if it were right. Say on the same page that the factor 1 is wrong.

**Numbers.** 1905: $NP^3=200$, $NP=2{,}08\cdot10^{16}$, $P=9{,}9\cdot10^{-8}$ cm, $N=2{,}1\cdot10^{23}$. 1906: $P=0{,}78\cdot10^{-6}$ mm, $N=4{,}15\cdot10^{23}$. The factor 1.98 between them comes from the data, not from the theory. Hosking's slope: this book gets 0.00014 to 0.00028 against the printed 0,000 25; the print does not say how it was interpolated.

**Ends with.** The supplement signed in January 1906 and printed in 1906: $4{,}15\cdot10^{23}$, with the factor 1. The error stays until January 1911 (37.9).

**Do not claim.** An error estimate of the prints (there is none). That the two values of $N$ agree with the later ones. That the Annalen text has the dedication.

### 37.4 Bern, December 1905. One law for every parameter

**Question.** What follows from the equal share of energy for any observable quantity of a body at rest in a warm liquid?

**Persons.** Einstein; Siedentopf (brief), Gouy (named). Tie: Siedentopf informs Einstein.

**Sources.** E06, all pages. REPORT 42.1, part 5.

**Content.** The first paragraph, quoted (p. 371): "teilte mir Hr. Siedentopf (Jena) mit". The exponential law for a parameter (pp. 372–373), a body held by a spring (p. 374), the height of grains (p. 376), the general law (pp. 376–378), displacement and rotation (pp. 379–380), the limit in time (pp. 380–381). One sentence on the radiation remark (p. 375), with a citation of Chapter 36.

**Proofs and premises.**
- Fixed tag (37.181): $\langle\Delta^2\rangle=\dfrac{2kT}{\Gamma_\alpha}\,t$ for a parameter $\alpha$ with drift velocity (force)/$\Gamma_\alpha$. Einstein's $B$ is $1/\Gamma_\alpha$.
- Fixed tag (37.182): $n(h)=n(0)\,\exp\!\big[-\tfrac43\pi a^3(\rho_g-\rho_l)\,gh/kT\big]$. Premises: canonical law; grains do not interact and do not stick to the bottom; uniform temperature. Printed on p. 376.
- *Original proof* of (37.181) from a stationary distribution in a potential, with the drift and the thermal steps in balance. Conditions to state: $t$ short against the change of the force along $\alpha$, long against the relaxation time; the step law is even and does not depend on $\alpha$.
- *Rotation.* Torque on a sphere that turns slowly: $8\pi\eta a^3\omega$. Proof: $\mathbf u=\boldsymbol\omega\times\mathbf r\,a^3/r^3$, $p$ constant; traction $3\eta\omega\sin\theta$. Then $\langle\vartheta^2\rangle=\dfrac{RT}{N_A}\dfrac{t}{4\pi\eta a^3}$ for one axis and small angles.
- *Modern: friction and random force (this is later; label it).* $m\dot v=-\Gamma v+\xi(t)$, $\langle\xi\rangle=0$, $\langle\xi(t)\xi(t')\rangle=2\Gamma kT\,\delta(t-t')$, start in equilibrium. Result: $\langle x^2\rangle=\dfrac{2kT}{\Gamma}\Big[t-\dfrac m\Gamma\big(1-e^{-\Gamma t/m}\big)\Big]$. Limits: $(kT/m)t^2$ for $t\ll m/\Gamma$ and (37.61) for $t\gg m/\Gamma$. Show that the strength $2\Gamma kT$ is forced by $\langle v^2\rangle=kT/m$. Compare with (36.483). Remark: the inertia of the liquid changes the short-time form again; Einstein does not treat it.

**Numbers.** Rotation: 100 degrees in 1 s for $a=0.5$ µm (this book 97, with $N=4\cdot10^{23}$ and 0,0135); 11 arc seconds for 0,5 mm. Limit about $10^{-7}$ s; $m/\Gamma=5.6\cdot10^{-8}$ s. The exact form is 0.90 of (37.61) at ten relaxation times and 0.99 at a hundred. The paper uses $N\approx4\cdot10^{23}$ here and $6\cdot10^{23}$ in May.

**Ends with.** "... diejenigen ... welche das Thema experimentell behandeln" (p. 371): the comparison is left to others.

**Do not claim.** That Siedentopf wrote a letter. That the Langevin form is of 1905 (Langevin's paper of 1908 was not read by any task: name it as later, with no content). That Perrin took the height law from here.

### 37.5 Lemberg, July 1906. The collisions

**Question.** Do millions of small pushes cancel, and what does a direct count of the collisions give?

**Persons.** Smoluchowski (supporting; whole short life here, exit 1917 included: see decision 3); Einstein.

**Sources.** Sm06, all pages. REPORT 42.1, part 9; ledger E21 to E25, E37, E38, V06, V07, V11.

**Content.** The text was worked from a paper laid before the Academy of Cracow on 9 July 1906; results "vor mehreren Jahren" (p. 756), a statement of the author with no document for the earlier date. The answer to Nägeli: the player who thinks that no large sum can be lost (p. 762). The deflections (pp. 765–767), the small particle (pp. 768–769), the large particle (pp. 770–772), the judgement on Einstein's methods (p. 772). The numerical factor "spielt in den Anwendungen natürlich gar keine Rolle" (p. 773). Later contact: Einstein's letter of 11 June 1908; the draft to Perrin of 24 January 1909 (both secondary).

**Proofs and premises.**
- *The coin game.* The mean excess of $n$ tosses is $\sqrt{2n/\pi}$ for large $n$ (Stirling).
- *Walk with persistence.* Equal steps $\ell$, each turned by the angle $\varepsilon$ with a free azimuth: exact sum; for $n(1-\cos\varepsilon)\gg1$, $\langle\Lambda^2\rangle=2n\ell^2/\delta$ with $\delta=1-\cos\varepsilon$.
- *Where the factor comes from (this book's step).* In the walk the mean velocity falls by the part $\delta$ at each collision, so the friction that belongs to it is $S'=Mn\delta$. With $S'$ the walk gives $\Lambda^2=2C^2M/S'$, which is Einstein's law in three dimensions, with no extra factor. The paper has $\delta=\tfrac9{32}m/M$, so $S'=\tfrac9{32}mn$, but it takes the friction of a small sphere from another estimate, $S=\tfrac23mn$ (p. 771). The ratio is $\tfrac23\big/\tfrac9{32}=\tfrac{64}{27}$. So the factor is the quotient of two estimates of one friction. The paper then carries it to large spheres (p. 772); that is an assumption.
- One form for the factor in the whole chapter: Smoluchowski over Einstein, 64/27 = 2.37 for $D$ and the mean square displacement, $\sqrt{64/27}=8/(3\sqrt3)=1.54$ for the root-mean-square displacement. The print states the inverse, 0.650 = $\sqrt{27/64}$, Einstein over Smoluchowski, for the displacement (p. 772).

**Numbers.** The two ratios. Particle speed by equal shares 0,4 cm/s against the observed $3\cdot10^{-4}$ (p. 764). Misprint p. 768: $\sqrt{2\pi/8}$ for $\sqrt{3\pi/8}=1.085$.

**Ends with.** 1908: Einstein sends papers to Lemberg and asks for Smoluchowski's. In Paris a count has begun.

**Do not claim.** That Smoluchowski was first, or second, in finding the law. That the draft of 1909 was sent. A meeting. That the factor is a printing error. That Smoluchowski later accepted Einstein's value: an old row of step 5 says it, and no source read for this chapter shows it.

### 37.6 Paris, May 1908 to September 1909. Grains in layers

**Question.** Do grains in a liquid thin out with height as the air does, and what $N_A$ do they give?

**Persons.** Perrin (core; home chapter: whole life up to 1911, REPORT 42.4 section 2); Dabrowski; J. Duclaux (critic in print); Dastre (lent the centrifuge); Langevin (made Einstein's theory known to Perrin, recollection of 1923).

**Sources.** P09, pp. 5–66; the notes of 11 May, 7 and 21 September and 5 October 1908 (C. R. 146, 967; 147, 475, 530, 594). REPORT 42.2, sections 4a to 4d, 5.1, 5.4.

**Content.** Perrin's life to 1908. The aim of the first note. Grains of gamboge and mastic, sorting, density, radius by three methods. The counts through a pinhole. The dispute with Duclaux and the direct test of Stokes's law. The sequence of values. "J'ai su depuis ..." (P09, pp. 32–33): Perrin learned later that Einstein and Smoluchowski had seen the height law. The note of May 1908 already names Einstein and Langevin for the equal share (p. 970).

**Proofs and premises.** Perrin's derivation from the osmotic pressure of the grains, in his form, then the citation of (37.182). Premises: dilute; equal grains; equilibrium reached; Stokes's law only where it gives the radius.

**The four items.** Measurement equation: $\dfrac{RT}{N}\ln\dfrac{n_0}{n}=\tfrac43\pi a^3(\Delta-\delta)gh$ (P09, p. 62). Data: the six series; the sixth has 13 000 grains, $a=0{,}212$ µ, $\Delta-\delta=0{,}2067$, four planes 5, 35, 65, 95 µ with 100, 47, 22,6, 12. Inference: $N=70{,}5\cdot10^{22}$, $e=4{,}11\cdot10^{-10}$. Uncertainty: none stated; this book's fit of the four printed counts gives 71.2 ± 2.0 (scatter of the four counts only); an error of 1 percent in $a$ changes $N$ by 3 percent.

**Numbers.** 67; 57, 60, 54; 71; 70,5. The end planes alone give 70.9. The note of 21 September prints steps of 40 µ; the memoir has 30.

**Ends with.** September 1909: "il devient assez difficile de nier la réalité objective des molécules" (p. 61). A year before, a student had begun to follow single grains.

**Do not claim.** That 70,5 is a mean. That it has an error of a stated size. That Perrin predicted the law first or did not know Einstein's name in May 1908. A cause for the 17 percent.

### 37.7 Paris, November 1908 to September 1909. Paths and turns

**Question.** Does a grain go as far, and turn as much, as (37.61) and (37.181) say?

**Persons.** Chaudesaigues (student), Dabrowski, Perrin; V. Henri, Svedberg (brief); Langevin (idea of the target figure); Violle (report on the prize).

**Sources.** P09, pp. 67–93; C. R. 147, 1044 (30 November 1908); 149, 477 (6 September 1909) and 549 (27 September 1909); 149, 1207 (20 December 1909). REPORT 42.2, sections 4e, 4f, 5.2, 5.3, 5.6.

**Content.** Svedberg 1906 to 1907 and Perrin's judgement (pp. 72–74). V. Henri's film of May and July 1908: displacements about 3 times too large. "Sans hésiter, on admit ..." (p. 75). Chaudesaigues's readings; the printed 64 and its two corrections. Mastic with Dabrowski. The drawings of the paths and what they leave out. The target of Langevin. Rotation of large spheres with inclusions. The Planté prize, 20 December 1909.

**Proofs and premises.** For one grain in the plane the mean of the squared segment is $2\langle x^2\rangle$; for a Gaussian law the mean segment is $\sqrt{\pi/2}\,\sqrt{\langle x^2\rangle}$: this gives Perrin's shortcut $\xi^2=(2/\pi)\bar r^2$. The target law: ring probability from the plane Gaussian. A path drawn through points each 30 s: with points each second, each segment becomes a line of 30 parts, and the length grows (exercise 7).

**The four items, twice.** *Displacement.* Equation $N=\dfrac{RT\,\tau}{3\pi a\zeta\,\xi^2}$; data: P09, p. 77, two series of 50 grains, and mastic, p. 80; about 3000 displacements; inference 71,5; uncertainty not stated. *Rotation.* Equation $N=\dfrac{RT\,\tau}{4\pi\zeta a^3\alpha^2}$; data: about 200 angles, spheres of about 13 µ diameter; 14,5 degrees per minute found, 14 calculated; inference 65; uncertainty not stated.

**Numbers.** Series 1, 120 s: 144 gives 91.4, the print has 89. Plain mean of the four: 69.25, print "exactement 70". 64 (November 1908), 70 (joint note of 6 September 1909), 68,7 (memoir, weighted). For the large spheres the printed calculated values 2,50 µ and 14 degrees need a viscosity near 0.0100; this book gets 2.32 and 13.3 at 25 degrees. Say that they do not follow from the printed data.

**Ends with.** 11 November 1909: Einstein to Perrin, "I thought it impossible to study Brownian motion so precisely" (secondary, English of the quoting paper). In the same letter a doubt about 70 against Planck's 61. Hand-over to 37.9; 37.8 stands between with another kind of count.

**Do not claim.** That Chaudesaigues made the first test of the formula: it is the first in Perrin's laboratory. That the drawn lines are the paths.

### 37.8 Manchester, June 1908. One alpha particle at a time

**Question.** Can single atoms be counted, and what charge does each carry?

**Persons.** Rutherford, Geiger (supporting); Regener (brief); Boltwood (input); Planck (cited).

**Sources.** RG1, RG2, all pages; Regener 1909, pp. 948, 964, 965. REPORT 42.3, parts A, B, D.

**Content.** Read on 18 June, received 17 July 1908. Ionization by collision, the throws of the needle, the long tube and the short one, the check by scintillations. Then the total charge, the magnetic field against slow electrons, and the question 2e or 3e. The footnote on Planck (RG2, p. 171). The alpha particle as an atom of helium.

**Proofs and premises.**
- Solid angle: $Q=4\pi r^2n/A$; premise: equal emission in all directions, tested on p. 155.
- *Law of chance (this book's step; the print quotes it without proof).* Independent decays: binomial to Poisson, mean equal to variance; waiting times with an exponential law, highest at zero. The printed Fig. 4 falls to zero at zero; the print gives no numbers for a test.
- $N_A$ from a charge: $N_Ae=\mathsf F$; premise: the ion of electrolysis and the unit of the alpha charge are the same.

**The four items.** Equation: $E=(i_1+i_2)/(2KQN)$, with the paper's $N$ the number of particles for one second and gram. Data: $3{,}4\cdot10^{10}$; 13 rows of p. 167; $K=0{,}0172$. Inference: $E=9{,}3\cdot10^{-10}$, then $E=2e$ by an argument, then $e=4{,}65\cdot10^{-10}$, and $6{,}2\cdot10^{23}$ atoms in 1 g of hydrogen (this book: 6.24 for one gram-molecule). Uncertainty: no total is printed; 1 percent for the activity, at most 3 percent for lost particles.

**Numbers.** $4\pi r^2/A$ at 350 cm: this book 1.295·10^8, print 1,25·10^8, cause not known. $2{,}88\cdot10^{14}$ printed as $9{,}6\cdot10^4$ electromagnetic units (must be $10^3$). Boltwood's road: 4,1. Regener: 4,79, "schätzungsweise auf 3 Prozent". The factor 2 rests on 4,1 and on a supposed evaporation of cloud drops.

**Ends with.** e = 4,65 stands beside Planck's 4,69 and Perrin's 4,11 of the next year. Einstein asks about the difference: 37.9.

**Do not claim.** That e was measured directly. That the paper tests the law of chance with numbers. That it names Perrin. A tie of Rutherford and Perrin before 1912 (none found).

### 37.9 Paris and Zurich, November 1909 to May 1911. The factor 2.5

**Question.** Why did the emulsion resist more than the formula of 1905 said?

**Persons.** Einstein, Hopf, Bancelin (brief), Perrin.

**Sources.** E11; T06, p. 296; Bancelin, C. R. 152, 1382–1383 (22 May 1911); the letters of 11 November 1909, 27 December 1910 and 12 January 1911 (secondary). REPORT 42.1, part 4 and "Sound modern proof"; REPORT 42.2, N12; REPORT 42.4.

**Content.** Einstein asks Perrin for a viscosity check of the grains (secondary). Bancelin measures and is surprised: "j'eus la surprise ...". The letter to Einstein, before 27 December 1910. Einstein to Hopf: "Either there is an error in the work, or ...". The note received on 21 January 1911, quoted: "Bacelin" as printed; "er fand in der Tat einen Rechenfehler". Which act started Bancelin's work has two accounts: Einstein in 1911, at Perrin's prompting; Perrin in 1913, Bancelin wished to verify the formula.

**Proofs and premises.**
- *The right stresses* from (37.121): $\sigma_{xy}$ at large $r$; the heat of one sphere is $+\delta^2\eta\Phi$ and not $-2\delta^2\eta\Phi$; with the mean strain of 37.3, $\eta^*(1-2\varphi)=\eta(1+\tfrac12\varphi)$, so $\eta^*=\eta(1+\tfrac52\varphi)$. Of the 5/2, 1/2 comes from the heat and 2 from the mean strain.
- *Where the error lies.* The print of 1906 has $10E_1$ where $5(E_1+E_2)$ must stand. That is what results if $\partial u/\partial y$ is set equal to $\partial v/\partial x$. This last statement is an inference; the note of 1911 says only that a differentiation was wrong.
- *Modern proof without the conditional integral.* Mean stress over the volume; the traction on the sphere is $5\eta\,\mathsf E\cdot\mathbf n$, so each sphere adds $5\eta\Phi\mathsf E$; $\eta^*=\eta(1+\tfrac52\varphi)$ to first order. Premises: rigid spheres, no slip, no inertia, dilute, mean strain equal to the far strain to first order. Equal radii are not needed.
- By (37.122) with $c=\tfrac52$: $4{,}15\sqrt{2.5}=6.56$. The new number uses no new data.

**The four items (Bancelin).** Equation: relative viscosity against volume fraction. Data: seven rows for 0,30 µ. Inference: 2,9 "en moyenne" over several sizes; this book's line through the origin for the seven rows gives 2.7. The content is printed as parts of volume ("en volumes"), and above 3 percent the viscosity rises faster. Uncertainty: none stated.

**Numbers.** 0,98 cm³ in place of 2,45; $6{,}56\cdot10^{23}$, 8.9 percent above the modern value. Bancelin's $N=70$ from sugar.

**Ends with.** 22 May 1911: two sheets in one session, Bancelin's 2,9 and Perrin's new 68,3 and 68,8. Three weeks before, Perrin had answered an American measurement.

**Do not claim.** That Hopf was Einstein's assistant in the words of the prints. That Einstein's letter of 1909 set Bancelin to work. That 2,9 confirms 2.5 within an error: no error is stated.

### 37.10 Chicago and Paris, 1909 to 1911. What the numbers share

**Question.** Do the methods give one number, and what would their agreement prove?

**Persons.** Millikan (supporting), Fletcher (tie: joint observation), Perrin, Ostwald (supporting).

**Sources.** M11, all pages; Perrin, C. R. 152, 1165–1168 (1 May 1911) and 1380–1382 (22 May 1911); P09, pp. 93–113 (table p. 111); Ostwald, *Outlines of General Chemistry*, 1912, preface dated November 1908. REPORT 42.3, part C and comparison table; REPORT 42.2, N11 to N13.

**Content.** Millikan's single drops; whole multiples of one charge; the failure of Stokes's law for small drops and the correction; 25 of 33 drops; three drops left out as probably double, with values 2 to 4 percent too low; Fletcher's part. Then Perrin, 1 May 1911: reserves against 4,9 "à 1/200 près" and against 4,65; "des concordances, je crois accidentelles". Then the table. Then Ostwald: the preface of November 1908 names first Thomson's ions and second the Brownian motion with Perrin; it is earlier than Perrin's memoir. Close with the limits of the agreement.

**Proofs and premises.**
- Charge of a drop from two speeds; premise: speed proportional to force. Radius from the fall by Stokes's law, so $e\propto\eta^{3/2}$.
- The correction: $e_1^{2/3}$ is linear in $\ell/a$ with intercept $e^{2/3}$; $A$ is empirical.
- How each method carries errors: $N\propto a^{-3}$ for heights and rotation; $a^{-1}\eta^{-1}$ for displacements; $\sqrt c$ and the data of others for sugar; $N=\mathsf F/e$ with $\eta^{-3/2}$ for the drops; the factor 2 for the alpha particles.

**The four items (Millikan).** Equations M11 (4) and (9). Data: Table XIII, 33 drops; Table XIV, 25 drops. Inference: 4,901, corrected to $e=4{,}891\cdot10^{-10}$, $N=5{,}922\cdot10^{23}$. Uncertainty: 0,04 percent probable error from the scatter; the viscosity limits the result, bound 0,5 percent, which is 0.75 percent in $e$. The value is 1.8 percent above the modern one, outside both.

**The table (this book's), papers printed before October 1911.** Columns: who and when; what was measured; $N$ in $10^{22}$; $e$; stated uncertainty; inputs shared with another row. Rows: Planck 1900 to 1901 (61.75; 4,69); Einstein 1905, 1906, 1911 (21; 41,5; 65,6); Perrin heights 1909 (70,5; 4,11); displacements 1909 (71,5); rotation 1909 (65); Rutherford and Geiger 1908 (62; 4,65); Boltwood's data (70,6 by Perrin's computation; 4,1 by Rutherford and Geiger's); Regener 1909 (4,79); Perrin 1911 (68,3; 68,8; 4,2); Bancelin 1911 (70); Millikan 1911 (59,2; 4,891). Shared inputs: Stokes's law (Perrin, Millikan, Einstein); $\mathsf F$ (each change between $e$ and $N$); the radius 0,212 (heights and first displacements); viscosity of water or of air; the radium standard.

**Ends with.** Perrin, May 1911: differences up to 20 percent remain. The table fixes the order of magnitude and a range of about 20 percent. The equal share that grains obey fails for solids in the cold: Chapter 38.

**Do not claim.** That Millikan names Planck or Perrin. That viscosity was "too low" as the cause of 4,891. That Millikan hid drops: the paper states the three excluded drops, and not their values. That Perrin alone changed Ostwald's view. That Perrin was right against 4,8: the modern value is 4,803. Nothing of the Brussels report.

## 6. Dependencies and the order of writing

| Section | Needs from this chapter |
|---|---|
| 37.1 | nothing |
| 37.2 | (37.1) |
| 37.3 | (37.1), (37.2) as a method (uniqueness proof) |
| 37.4 | (37.1), (37.61) |
| 37.5 | (37.2), (37.61) |
| 37.6 | (37.2), (37.182) |
| 37.7 | (37.61), (37.181), the grains of 37.6 |
| 37.8 | nothing |
| 37.9 | (37.121), (37.122), the mean strain of 37.3 |
| 37.10 | the final values of all sections |

With the fixed tags all needs up to 37.9 are known before the writing.
- Wave 1, in parallel: 37.1 with 37.2 (one writer); 37.3 with 37.9 (one writer: the same flow, and the wrong and the right factor); 37.4 with 37.5 (one writer); 37.6 with 37.7 (one writer); 37.8.
- Wave 2: 37.10, best by the writer of 37.8, after 37.6, 37.7 and 37.9 are saved.

## 7. Ties

| Tie | Kind | Document | Access | Section |
|---|---|---|---|---|
| Siedentopf informs Einstein, 1905 | information; form not stated | E06, p. 371 | page image | 37.4 |
| Einstein to Smoluchowski, 11 June 1908 | letter | Collected Papers 5, Doc. 105 | secondary | 37.5 |
| Smoluchowski to Perrin, 24 January 1909 | draft; sending not verified | quoted by Škvarla 2024 | secondary | 37.5 |
| Einstein to Perrin, 11 November 1909 | letter | Collected Papers 5, Doc. 186 | secondary | 37.7, 37.9 |
| Bancelin to Einstein, before 27 December 1910, and the answer | letters | E11, p. 591; C. R. 152, 1383 | page images of both prints | 37.9 |
| Einstein to Hopf, 27 December 1910; Hopf checks the calculation | letter; joint work | Doc. 239; E11, p. 591 | secondary; page image | 37.9 |
| Einstein to Perrin, 12 January 1911 | letter | Doc. 244 | secondary | 37.9 |
| Perrin with Chaudesaigues, Dabrowski, Bancelin | work in one laboratory | P09, pp. 76, 80, 114; *Les Atomes*, 1913 (Bancelin) | page images; secondary | 37.6, 37.7, 37.9 |
| Langevin and Perrin | theory made known; idea of the target | Notice of 1923; P09, p. 84 | recollection; page image | 37.6, 37.7 |
| Duclaux and Perrin | objection and answer in print | C. R. 147 (REPORT 42.2) | page images | 37.6 |
| Rutherford and Geiger | joint work at Manchester | RG1, RG2 | page images | 37.8 |
| Millikan and Fletcher | joint observation | M11, pp. 359, 366 to 375 | page images | 37.10 |
| Perrin and Roux | a doubt handed on | C. R. 152, p. 1168 | page image | 37.10 |
| Einstein and Grossmann | dedication | thesis, Bern 1905 | page image | 37.3 |

**Judgements in print, no contact shown:** Smoluchowski on Einstein (1906), Perrin on Einstein, Smoluchowski, Svedberg and V. Henri (1909), Perrin on Millikan and on Rutherford and Geiger (1911), Rutherford and Geiger on Planck (1908).

**No tie found (in the material read):** Einstein and Sutherland; Perrin and Rutherford before 1912; Einstein and Perrin in person before Brussels; Einstein and Smoluchowski in person before 1912; Millikan and Perrin.

## 8. Images

Page images of prints are the base. Each candidate below is a page that a task has opened. Rules: PIPELINE.md W1b (public domain by the death of the maker; no US-only status; no Gallica files; no CC licences).

| For | Image | Source | State |
|---|---|---|---|
| 37.1 | E05 p. 549 (title), p. 554 or 555 | archive.org, `sim_annalen-der-physik_1905_17_3`, leaf = p − 377 | usable |
| 37.1 | Dunedin report: title page, p. 119 | archive.org, `ReportTenthMeet00Thom` | usable (author died 1911) |
| 37.2 | E05 pp. 559, 560 | same volume | usable |
| 37.3 | T06 pp. 289, 296, 306 | `sim_annalen-der-physik_1906_19_2`, leaf = p − 207 | usable |
| 37.4 | E06 pp. 371, 376, 379 | same volume | usable |
| 37.5 | Sm06 pp. 756, 762, 772 | `sim_annalen-der-physik_1906_21_4`, leaf = p − 605 | usable (author died 1917) |
| 37.6, 37.7 | Perrin's Figs. 3 and 6 (grains; three paths) | `brownianmovement00perr`, leaves 45, 76 | crop to the figure: Perrin died 1942; the translator Soddy died 1956, so do not show translated text |
| 37.6, 37.7 | notes in the *Comptes rendus* 146, 147, 149 | archive.org volumes of REPORT 42.2 | usable for Perrin; Chaudesaigues's and Dabrowski's death years are not known: hold |
| 37.8 | RG1 Figs. 1 and 2, p. 141; RG2 p. 171 | `in.ernet.dli.2015.7543`, leaf = p + 10 | authors died 1937 and 1945: usable |
| 37.9 | E11 pp. 591, 592 | `sim_annalen-der-physik_1911_34_3`, leaf = p − 373 | usable |
| 37.10 | M11 Fig. 1 (p. 352), Fig. 3, Table XIII (p. 377) | `sim_physical-review_1911-04_32_4`, leaf = p − 347 | Millikan died 1953 (title of the Commons entry only): verify the year, then usable |
| 37.10 | Ostwald, *Outlines*: title page | `outlinesgeneral00taylgoog`, leaf 9 | title page only; the translator's death year is not known: do not show the preface |
| 37.1, head | Bern views and the telegraph building | already in `ch35/img` | cite Chapter 35; do not repeat |

**To look for (task `ch37-images`, section 13).** Photochrom views or old prints of Paris (Sorbonne), Manchester, Lemberg, Cracow, Melbourne, Dunedin, Chicago and Zurich; the Sorbonne laboratory; portraits of Perrin, Smoluchowski, Sutherland, Rutherford, Geiger, Millikan and Ostwald with a named maker who died before 1956. The search of the lives report was incomplete: the Commons server often answered "too busy".

**Figures to draw.** 37.1: streamlines round a sphere; force balance in a column. 37.2: spread of a Gaussian at three times. 37.3: the flow in a strain with and without the sphere. 37.4: $\langle x^2\rangle$ against $t$ from the short to the long limit, logarithmic. 37.5: the walk with small turns. 37.6: the four printed counts against the exponential. 37.7: a path at 30 s and the same path with finer points (a simulated path, labeled so). 37.8: Poisson counts and waiting times. 37.9: Bancelin's seven rows with the slopes 1, 2.5 and 2.7. 37.10: all values of $N$ on one line, with an error bar only where the print states one.

## 9. What must not be claimed

- That the motion of grains was discovered, or named, in May 1905.
- Priority for $D=RT/(6\pi\eta aN_A)$ beyond the printed dates; priority for the displacement law except in the words of the documents.
- That Perrin's counts came before the height law was in print (E06, p. 376; signed December 1905, printed 1906).
- One number for the thesis: there are three, with their dates.
- One number, or a mean, for Perrin: use the series and its date.
- "In agreement within the errors" where no error is stated.
- That the letters were opened: they are secondary, in English translation. A letter is not a visit.
- That the counts are independent of each other in every input.
- That the atoms were "proved" at a certain date. Quote who said what, and when.
- Any content of the Brussels report of 1911, of Millikan's later papers, or of Langevin's paper of 1908.

## 10. Worked exercises (one for each section)

1. (37.1) A sphere with perfect slip: show that the drag is $4\pi\eta aU$. Then show that the relation for $D$ changes only in this number.
2. (37.2) Steps with a memory: $\langle\Delta_i\Delta_{i+1}\rangle=q\sigma^2$ and no longer correlation. Find $D$ and the condition for (37.61).
3. (37.3) From $\eta^*/\eta=1{,}0245$ for 0.01 g sugar and $D=0{,}384$ cm²/day at 9.5°, find $a$ and $N_A$ for $c=1$ and $c=\tfrac52$. Results: 2.1 and $3.3\cdot10^{23}$.
4. (37.4) Mean square charge through a wire of resistance $\mathcal R$ in the time $t$ (Einstein's own remark, p. 380).
5. (37.5) The persistent walk: from the exact sum to $2n\ell^2/\delta$, and the quotient 64/27.
6. (37.6) $N$ from the counts 100, 47, 22,6, 12 by a fit; the change for 1 percent in $a$.
7. (37.7) Length of a path seen each 30 s and each second: the factor $\sqrt{30}$, and why no limit exists above the relaxation time.
8. (37.8) Expected scatter of the ten minutes of RG1, Table 1 (mean 3.5) against the observed scatter.
9. (37.9) Slope of Bancelin's seven rows; the result with and without a free value at zero.
10. (37.10) Two drops of M11 with different radius: find $e$ and $A$ from $e_1$ and $\ell/a$; the effect of 0.5 percent in $\eta$.

## 11. Comparison with the page images (S6c)

Done by the planner on the local scans, 2026-12-22.

| Item | Page | Result |
|---|---|---|
| Quote and factor: "im Verhältnis √27/64 kleiner"; the bar covers 27/64; (23), (24), (25) | Sm06, p. 772 | agrees |
| Tie: "Kurz nach dem Erscheinen meiner Arbeit ... teilte mir Hr. Siedentopf (Jena) mit" ; footnotes 1 and 2 | E06, p. 371 | agrees; no word for a letter |
| Numbers: 1 + 2,5 φ; 2,45 and 0,98; 4,15 and 6,56; "Zürich, Januar 1911", "Eingegangen 21. Januar 1911" | E11, p. 592 | agrees |
| Formula (6) $D=RT/6\pi\eta a$; $N$ in (5) is per cubic centimetre; Nernst named on p. 118 | S04, pp. 118–119 | agrees |
| Dates: "Dunedin, 1904"; contents "Tuesday, 12th January, 1904", No. 16, p. 117; imprint Wellington, 1905 | S04, title, verso, p. iv | agrees |
| Table: two series, 0,011 and 0,012, 94, 66, 80, 73, 68 | P09, p. 77 | agrees |
| Quote: "il devient assez difficile de nier la réalité objective des molécules"; it follows the first five series | P09, p. 61 | agrees |
| Table and formulas: 2,5; 2,9; seven rows, content "en volumes"; N = 70 | C. R. 152, p. 1383 | agrees |

Checked only through the scripts of the reports and not on an image by the planner: RG1, RG2, M11 and the other notes in the *Comptes rendus*.

## 12. Contradictions settled before the copy

| Report | Was | Now | Reason |
|---|---|---|---|
| Einstein, summary, flag 5, E24, pp. 777–778 | the factor as √(64/27) and as √(27/64) | Smoluchowski over Einstein: 64/27 for $D$ and the square, √(64/27) for the displacement; the print states the inverse | Sm06, p. 772 |
| Einstein, flag 1 | "Sutherland is earlier than the chapter entry says" | printed dates only; no priority | imprint 1905 without a month; paper of June 1905 |
| Einstein, example of E05 | viscosity at 17° from memory, 0.89 µm | 0,011 from P09, p. 77; 0.88 µm | an opened source |
| Einstein, E22, E23 | class "tie" | use of work, judgement in print | no contact shown |
| Einstein, E34 to E38 | type H | type D, access secondary | same letters in the other reports |
| Einstein, E38, episode 3 | Smoluchowski "wrote" to Perrin | drafted; sending not verified | lives, V07 |
| Perrin, flag 3 | 57, 60, 54 "after corrections" | 57 corrected first emulsion; 60 and 54 further emulsions | C. R. 147, 530 |
| Perrin, flag 5 | first test of the formula by Chaudesaigues | first in Perrin's laboratory; Svedberg and V. Henri before | P09, pp. 72 to 75 |
| Perrin, notes | 64, "right value 70" | 70 in the note of 1909; 68,7 weighted in the memoir | P09, p. 78 |
| Perrin, N11 | p. 1166 "not opened"; "the other methods were right" | read under N13; differences in percent | same report |
| Perrin, P13 | "No personal tie" with Smoluchowski | no meeting found; a draft letter of 1909 | lives, V07 |
| Perrin, N13 | "Congrès de Bruxelles (1910)" without comment | not the council of autumn 1911 | the note was printed in May 1911 |
| Counts, table | Perrin and Einstein rows "in work", "not opened" | filled; row of 1911 added; Perrin's printed dispute added | reports 42.1 and 42.2 |
| Lives, E3, tie heading, timeline | a letter of Siedentopf, 1906 | information, between the paper of 1905 and December 1905 | E06, pp. 371, 381 |
| Lives, images I3, I4, I7 | cleared | crop or title page only | death years of the translators |
| Lives, section 9 | dedication in the *Annalen* text "not checked" | the text has none | report 42.1, part 7 |
| Perrin, P13 | type H | type D | a print of 1909 |
| Lives, P21 | Planté prize 1909 or 1910 | 20 December 1909 | C. R. 149, 1207 |
| Lives, timeline | June 1908 before May; count of alpha particles without a day | in order; read 18 June, received 17 July 1908 | page images |
| Lives, sections 9 and 10 | introduction of 1905, RG and M11 "not opened" | read by the other tasks | reports 42.1 and 42.3 |

Old rows of step 5 with errors are listed in the introduction of PART 42. With Chapters 23, 29, 30 and 34 to 36 no contradiction in a number was found. Chapter 30 has $D=RT/f$ for one mole; (37.1) agrees with $f=N_A\Gamma$. Chapter 36 has $N=6{,}17$ and Chapter 34 has 6,175: both are as printed.

## 13. Gaps and decisions for the lead

**Gaps.** No task opened: the *Collected Papers* of Einstein (letters are secondary); the Cracow bulletin of 1906; the German preface of Ostwald, 1909 (REPORT 42.4 has a German text from the web, not from the print); Regener, pp. 950 to 963; Boltwood; Kirchhoff's lecture 26 (the proof in 37.1 is modern); Einstein's note of 1907 on Svedberg; Langevin 1908. Birth and death of Bancelin and Chaudesaigues are not found. No cleared portrait of Perrin, Smoluchowski, Rutherford, Geiger or Millikan.

**Decisions.**
1. *Ten sections.* Earlier chapters have eight or nine. Recommendation: ten. If nine are wanted, join 37.9 to 37.3; the story then loses its order in time. Cost of ten: the build and check scripts copied from Chapter 36 accept one digit for the section number and must be adapted (`assemble.py`, `chapter_checks.py`, `tag_check.py`).
2. *Images.* Recommendation: one task `ch37-images` (sonnet or haiku) for the list in section 8, with a new search for portraits and the death year of Millikan and of the translator Taylor. It can run beside the writing.
3. *Smoluchowski's exit* (death 1917). Recommendation: in 37.5, in two sentences labeled as later; Chapter 39 does not have this person. The same for Sutherland (5 October 1911) in 37.1. The exits of Perrin and Einstein stay in Chapter 39.
4. *"Depends on" and "persons" of the entry.* Recommendation: add 24 and 30 to "depends on"; add Chaudesaigues, Dabrowski, V. Henri, Regener, Fletcher and Siedentopf as brief persons. The lines are not changed.
5. *Reason for the core place of Perrin* in BOOK-SPEC.md section 5: the spec says that Einstein's formula gives no number without Perrin's measurement. Two facts limit this: the thesis gives $N$ without Perrin, and Perrin's first value (May 1908) and the preferred 70,5 come from the height law, not from the displacement formula. Recommendation: keep Perrin as core and correct the reason. The spec is not changed.
6. *No further source task is needed for the text.* Recommendation: quote the letters as secondary; do not wait for the *Collected Papers*.

**Decided on 2026-12-22 (main session):** yes to points 1 to 6. The lines "depends on" and "persons" of the entry and the reason in BOOK-SPEC.md section 5 are changed. Letters of Einstein: secondary works or open printings only; no archive copies (web.archive.org) of the Princeton database, until the user decides.
