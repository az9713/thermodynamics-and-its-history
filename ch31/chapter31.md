## Chapter 31. The second law: a principle or a probability

The equations of motion for the gas in Chapter 28 work equally well when time runs backward. Chapter 28 drew two conclusions. For each motion in which a gas becomes uniform there is another in which it separates again. And if states are counted by a measure that the motion preserves, the states that look uniform outnumber the others so far that a separation is not to be expected. What the count did not give is a law of approach. That needs “something more about the motion or about the start”.

The laws of heat had been stated without that reserve. In 1865 Clausius wrote that the entropy of the world strives toward a maximum (§18.10). Chapters 27, 29 and 30 used the entropy principle to find equilibria between phases, in reactions and in solutions. The principle itself names no molecule. In September 1891 Max Planck, professor in Berlin, told a joint session of physicists and chemists at Halle that the results of the kinetic theory did not stand in a desirable proportion to the skill spent on it. He also said that it was not unthinkable that the method of ideal processes, by which the second law is applied, would some day lead to a statement that experience contradicts. Such a result would open the prospect of finding how far the method of ideal processes holds, “und vielleicht auch” (“and perhaps also”, this book's translation) the second law itself.[^310-1]

> **Question.** Must the entropy of an isolated system increase or stay constant, or is a decrease merely very unlikely?

The words are this book's. In the seven years that follow the lecture, the question is put in many forms: to an editor who must defend a proof about colliding molecules, in letters to an English weekly, in a gymnasium at Lübeck, and through a theorem of mechanics that was made for the motion of three heavenly bodies. In 1896 Ludwig Boltzmann prints the sentence that the second law “erweist sich sonach als ein Wahrscheinlichkeitssatz” (“thus proves to be a theorem of probability”, this book's translation).[^310-2] In 1897 Planck prints that the law, stated in full generality, “ist entweder richtig oder falsch” (“is either right or wrong”, this book's translation).[^310-3]

The chapter asks of each argument what it assumes. One proof starts from an axiom of experience and, as far as it is carried out, reaches any body whose state two variables fix. Another starts from a rule for counting collisions and reaches a gas of hard spheres, of one kind or a mixture of two. A third starts from mechanics and shows that if the states of a system fill a finite volume, which the motion preserves, then from almost every starting state the system comes back close to that state. The three results can all be correct, because they are not about the same premises.

### Starting quantities

Chapter 22 gives Maxwell's two proofs of the law of the velocities. Chapter 18 gives entropy, the inequality of Clausius for a cycle (18.542), and the increase for a passage with a reversible return (18.550). Chapter 24 gives the equation for the distribution of velocities, the assumption on the number of collisions, and the decrease of Boltzmann's quantity of 1872 (§§24.5–24.6). Chapter 28 gives the reversal of velocities and what a count of states can say (§28.3), the count itself (§§28.4–28.6), and the conservation of volume in the space of states (§28.8).

| Symbol | Quantity | Meaning or units |
|---|---|---|
| $T$, $V$, $p$, $U$ | Absolute temperature; volume; pressure; energy | K; m³; Pa; J. Planck prints $\vartheta$ for $T$. |
| $S$ | Entropy | J/K. |
| $\delta Q$ | Heat taken in by the body | J. Positive when the body receives it. |
| $\mathbf v$, $\mathbf v_1$; $\mathbf v'$, $\mathbf v_1'$ | Velocities of two molecules before a collision; after it | m/s. |
| $\mathbf g=\mathbf v-\mathbf v_1$, $g$ | Relative velocity; its magnitude | m/s. |
| $f(\mathbf v,t)$, $F(\mathbf v,t)$ | Molecules of the first and of the second kind for each unit of volume and of velocity space | s³/m⁶. $f_1$ means $f(\mathbf v_1,t)$, and $f'$, $f_1'$ in the same way. |
| $\sigma$ | Distance of the centers of two spheres in contact | m. |
| $n$ | Molecules for each unit of volume | 1/m³. Some sections give the letter other meanings; the tables at the end of the chapter list them. |
| $N$ | Number of molecules, or of balls in a model | A pure number. In Boltzmann's estimate of §31.7 the number of molecules is $n$, as printed in 1896. |
| $H$ | $\int f\ln f\,d^3v$, summed over the kinds of molecule | For each unit of volume. The logarithm takes the number that $f$ has in stated units; a change of units adds a constant for fixed $n$. Chapter 28 writes $H$ for the Hamiltonian; the $H$ of this chapter is not that function. |
| $\Gamma$, $\mu$ | Set of allowed states of a mechanical system; its volume measure | Finite where stated. |
| $\Phi_t$ | Motion of the states during the time $t$ | As in Chapter 28. $\mathcal R$ reverses all velocities. |
| $r_0$, $v_0$, $\tau$ | Region of starting states; its volume; a step of time | Poincaré prints $v$ for the volume; Boltzmann prints $g_0$ and $\gamma$. |
| $N_{\rm cell}$, $a$, $b$ | Number of velocity cells; largest speed of one molecule; collisions in the gas for each second | Pure number; m/s; 1/s. Only in §31.7. Boltzmann prints $N$ for the first. |
| $k$, $\pi_k$ | Balls in the first urn; steady chance of $k$ | Pure numbers. Only in §§31.7 and 31.8. |
| $k_{\rm B}$, $R$ | Boltzmann's constant; gas constant | J/K; J/(mol K). In §31.1, $R$ is $pV/T$ of a fixed quantity of gas, in J/K. |

Three names need care. **Condition A** is Burbury's of 1894: after a collision all directions of the relative velocity are equally probable. **Assumption A** is Boltzmann's of December 1896: the world, or a large part of it, began in a very improbable state. **Molecular disorder** is the statement that the number of collisions of each kind is given by the product of the two densities, as in (31.61).

A German *Trillion* is $10^{18}$.

## 31.1 Halle, 24 September 1891. A limit sought in vain

### Situation

<figure id="fig31-1" class="fig gallery">
<a href="img/zpc-1891-p647-planck-halle.jpg"><img src="img/zpc-1891-p647-planck-halle.jpg" alt="Page 647 of the Zeitschrift für physikalische Chemie, 1891: the title of Planck’s lecture and the line that dates it, Halle, 24 September 1891." width="1252" height="1900"></a>
<figcaption><strong>Fig. 31.1.</strong> Page 647 of the <em>Zeitschrift für physikalische Chemie</em>, 1891: the title of Planck’s lecture and the line that dates it, Halle, 24 September 1891. <a href="https://archive.org/details/sim_zeitschrift_physikalische_chemie_1891_8">archive.org sim_zeitschrift_physikalische_chemie_1891_8, leaf 654</a></figcaption>
</figure>

On Thursday 24 September 1891 Max Planck addressed a joint session of the sections for physics and chemistry at the 64th assembly of the Gesellschaft deutscher Naturforscher und Ärzte in Halle. The printed title is “Allgemeines zur neueren Entwicklung der Wärmetheorie” (“General remarks on the recent development of the theory of heat”, this book's translation).[^311-1] Planck was 33. Born at Kiel on 23 April 1858, Planck had studied at Munich and Berlin, taken the doctorate at Munich in 1879, gone to Kiel as extraordinary professor in 1885, and moved to Berlin in the spring of 1889 to succeed Kirchhoff. The full professorship followed in 1892.[^311-2] Planck had by then published the memoirs of 1887 on the increase of entropy, which §30.4 read for their account of solutions.

The lecture begins with a division. Since the middle of the century, Planck said, research on heat had gone by “zwei deutlich voneinander getrennte Wege” (“two clearly separate roads”, this book's translation). One, opened by Carnot and William Thomson, starts from nothing but the two principal laws and gives up on principle every special picture of the form of energy called heat. The other, founded by Joule, Krönig and Clausius, aims at the molecular processes themselves and asks what forces and motions make up the internal energy. The first stands on a simple and broad base and must be content with less special results. The second builds on bold assumptions about a region that experiment cannot reach, and tries to get as far as the last questions of the mechanics of atoms.[^311-3]

Planck then gave a judgment on the second road. After its brilliant first results, the kinetic theory of gases did not seem to be meeting the hopes placed in it: “bei jedem Versuch, diese Theorie sorgfältiger auszubauen, haben sich die Schwierigkeiten in bedenklicher Weise gehäuft” (“with every attempt to build this theory out more carefully, the difficulties have piled up to a worrying degree”, this book's translation). No reader of Maxwell and Boltzmann, the speaker said, could avoid the impression that the admirable outlay of physical insight and mathematical skill “nicht im wünschenswerten Verhältnis steht zu der Fruchtbarkeit der gewonnenen Resultate” (“does not stand in a desirable proportion to the fruitfulness of the results obtained”, this book's translation).[^311-4]

A recent success made the contrast larger. The analogy between a substance dissolved in a dilute solution and a perfect gas (§§29.6, 29.7) had not been found by the kinetic theory, which had great trouble even in accounting for it afterward. The theory of solutions had been supported, and in part suggested, by the two principal laws. Planck put the puzzle as a question: how can the road that avoids all special pictures of molecules see “tiefer in die Welt der Moleküle” (“deeper into the world of the molecules”, this book's translation) than the theory that starts from such pictures? The two laws alone cannot do it, Planck answered. Something else must be added, and the lecture is about that addition.[^311-5]

The addition is a kind of process that nobody can carry out. To follow the argument, and to see what it claims for the second law, the section reads the lecture and then goes back twelve years to the dissertation in which Planck had stated the law in a general form.

### Work

#### 1. What an ideal process can prove

Planck began the technical part with an agreement. The second law had been written as a property of Gibbs's entropy, of Helmholtz's free energy, of Duhem's thermodynamic potential. These are “nur verschiedene Ausdrücke für eine und dieselbe Sache” (“only different expressions for one and the same thing”, this book's translation). Applied correctly to the same case they must agree. The theories of the authors differ only in the processes to which they apply the law.[^311-6]

Then came a comparison between the two principal laws. The strongest general proof of the first, in Planck's view, does not rest on the mechanical picture of nature. It rests on the fact that any experience contrary to the conservation of energy would at once offer mankind a way to create work from nothing, whatever heat and electricity may be. Is the second law protected in the same way? Suppose that one of its many consequences deviated even a little from experience. Could that deviation always be used to turn heat into work without compensation? (A “compensation” is a change left behind elsewhere that pays for the change in question.) Planck's answer is that the question, for all the consequences at issue “ohne alle Ausnahme — mit Nein zu beantworten” (“without any exception, is to be answered with no”, this book's translation). The reason is that the equations drawn from the second law rest on reversible processes, and every reversible process is only ideal.[^311-7]

The lecture goes through these ideal processes in the order of their distance from anything that can be done. The division into three groups is this book's.[^311-8]

- Some are ideal only because they would take an infinite time: a gas expanding against a pressure equal to its own, heat passing between bodies of equal temperature, a substance crystallizing from a just saturated solution. Each is the limit of a real process with a small excess of pressure, temperature or concentration.
- Some pass through states that cannot exist. The equation of state of van der Waals, Clausius and others contains, between the vapor and the liquid, states in which pressure and volume rise together. Maxwell and then Clausius obtained the theory of saturated vapor by applying the second law to an isothermal cycle through these states. The cycle can never be run, and its consequences nevertheless agreed with experience.
- Some need a wall with a property that may not exist. Gibbs's account of a dissociating gas such as N₂O₄ (§30.4) rests on the statement that the entropy of a mixture of gases is the sum of the entropies that each gas would have alone in the whole volume. The proof separates the mixture by walls that let one gas through and stop the others. For a few pairs such walls exist nearly enough: glowing platinum foil passes hydrogen and not oxygen.[^311-9]

On the third kind Planck gave the argument that carries a proof from one pair of gases to all. A theorem so basic cannot depend on whether a suitable wall happens to be at hand: “Entweder gilt das Gesetz überhaupt nicht, oder es gilt allgemein; giebt man dies zu, dann genügt offenbar der Beweis in einem einzigen Fall” (“Either the law does not hold at all, or it holds generally; if one grants this, then the proof in a single case evidently suffices”, this book's translation). The step is a premise about nature, namely that the law does not hold for some gases and fail for others, and Planck states it as something to be granted. For a gas that dissociates even the wall would not help, since the parts, once separated, would at once readjust their proportions on both sides.[^311-9]

The lecture follows the same road into solutions, to van 't Hoff's semipermeable walls and to the dissociation of dissolved salts. There Planck recalled having insisted, before the theory of electrolytic dissociation had spread, that thermodynamics requires a dissociation in such solutions, and added that Arrhenius published a first paper on it at almost the same time (§§30.4, 30.8).[^311-10] The ideal process behind that claim is to heat a dilute solution, its molecules unchanged, until it is a mixture of perfect gases; from the entropy of the mixture follows Avogadro's law for the dissolved substances.[^311-10] It closes the survey with one law: how the conductivity of an electrolyte depends on dilution. Ostwald was the one to derive it from theory, by means of Gibbs's account of dissociation, while the experimental confirmation had been ready for some time. The derivation cannot be turned into an experiment, because the separation that it imagines, of the ions from the whole molecules, is as impossible as the one in the gas. Yet Ostwald had often said, Planck reported, that before the theory of dissociation Ostwald had searched for years in vain for a formula that would reproduce the measurements.[^311-11]

What, then, is the standing of an argument that uses such processes? Planck called them a triumph of the human mind, and refused them any force of proof from the outset. Only a chain of thought that can be checked at each stage by perception has that force. The ideal process is a pathfinder, whose statements are simple, general and obtained with little effort, and which “bis jetzt noch in keinem einzigen Falle auf Irrwege geführt hat” (“has so far not led astray in a single case”, this book's translation).[^311-12] Planck added one rule of care. An ideal process must not contradict theorems already known. Nobody may assume one that turns heat into work without compensation, since that would amount to carrying heat from a colder to a warmer body without compensation, as Clausius had long since shown. Logically one must hold both processes to be possible, and then the second law falls with all its consequences, or deny both, and then it holds in its whole extent.[^311-13]

The last paragraph turns to what would happen if the method failed.

> “Sollte aber die Methode der idealen Prozesse wirklich einmal in die Irre führen, d. h. sollte man eines Tages auf dem eingeschlagenen Wege zu einem Satze gelangen, der der Erfahrung nachweisbar widerspricht, — was ich durchaus nicht als undenkbar hinstellen möchte, — so wäre das nicht als ein Nachteil, sondern erst recht als ein Gewinn von allerhöchster Bedeutung zu betrachten. Denn dadurch würde uns zum ersten Mal die Aussicht eröffnet, die so lange vergeblich gesuchte Grenze festzustellen, bis zu welcher die Gültigkeit der idealen Prozesse und vielleicht auch des zweiten Hauptsatzes überhaupt reicht.”[^311-14]

In English: should the method of ideal processes some day really lead astray, that is, should one some day reach by this road a proposition that demonstrably contradicts experience, which the speaker would by no means call unthinkable, that should be counted not as a loss but as a gain of the highest importance, since it would open for the first time the prospect of fixing the limit, so long sought in vain, up to which the validity of the ideal processes and perhaps of the second law itself extends (this book's translation).[^311-14]

The sentence is conditional. It names a way in which a limit could show itself, a derived proposition in conflict with an observation, and it says that no limit had been found. It speaks of no molecule and no probability. It does not call the law exact. A reader of 1891 learned that for Planck the law was a statement about experience, without a known exception, and open to correction by experience.[^311-14]

#### 2. Munich, 1879: nature's preference

<figure id="fig31-2" class="fig gallery">
<a href="img/planck-mueller-1885.jpg"><img src="img/planck-mueller-1885.jpg" alt="Max Planck, October 1885, aged 27. Photograph by Friedrich Müller, Munich, from the album given to Weierstrass." width="800" height="1230"></a>
<figcaption><strong>Fig. 31.2.</strong> Max Planck, October 1885, aged 27. Photograph by Friedrich Müller, Munich, from the album given to Weierstrass. <a href="https://commons.wikimedia.org/wiki/File:Das_Fotoalbum_f%C3%BCr_Weierstra%C3%9F_032_(Max_Planck).jpg">Commons, File:Das Fotoalbum für Weierstraß 032 (Max Planck).jpg</a></figcaption>
</figure>

To see what would be limited, one has to go back to the dissertation. It was printed in Munich in 1879 under the title *Über den zweiten Hauptsatz der mechanischen Wärmetheorie*. The introduction sets the second law against the first. The first treats a quantity that stays unchanged in all processes of nature. The second says that nature carries out its processes only in a certain sense, “so dass eine Rückkehr der Welt in einen schon früher einmal innegehabten Zustand unmöglich ist” (“so that a return of the world to a state that it once held is impossible”, this book's translation).[^311-15] Section 31.6 shows what mechanics says against such a sentence: a mechanical system whose states fill a finite volume comes back, from almost every starting state, as close as one likes to that state.

Clausius had reached the general form by sorting the changes in nature into kinds of transformation. Planck announced a road that does without the sorting. Take any process in nature, and count in the system every body that it changes. Either some second process, run by any means, can restore exactly the first state, or none can. Which of the two holds depends only on the initial and the final state. In the first case, Planck wrote, nature has the same preference (*Vorliebe*) for both states, and the process is *neutral*. In the second, nature prefers the final state, and the process is *natural*. A process that can be run backward along its own path is neutral. So is a frictionless fall, although its return needs a curved track and not the same path. Planck then assumed, for the time being as a hypothesis, that each state of a system has a value of a function $S$ that measures this preference: $S'-S=0$ for a neutral passage from the first state to the second, and $S'-S>0$ for a natural one.[^311-16]

The dissertation did not make its way. In an autobiography written in 1945 Planck says that it made no impression and that Helmholtz probably did not read it at all. Kirchhoff, Planck recalled, rejected its content, objecting that entropy can be measured, and therefore defined, only by a reversible process and may not be applied to irreversible ones. That is a memory set down 66 years afterward.[^311-17]

The function and its existence need an axiom. Planck's is about a gas and not about heat flowing between two bodies: “Ein vollkommenes Gas kann nicht ohne Compensation bei gleichbleibender Temperatur sein Volumen verkleinern” (“An ideal gas cannot reduce its volume at constant temperature without compensation”, this book's translation). The same footnote says that this and Clausius's principle of the passage of heat entail each other, and that Planck preferred the first because it concerns a single body.[^311-18]

From this axiom the dissertation reaches the statement: “Der Entropiewerth eines jeden Prozesses ist positiv oder auch = 0” (“The entropy value of every process is positive or else zero”, this book's translation). The *entropy value* is the sum $\sum(S'-S)$ over all the bodies. Planck paired it with a second statement, that a passage between two states that hold the same stock of matter and energy can be brought about in nature in both directions, in one only, or in the other only, according to whether this sum is zero, positive or negative. The part that says no process lowers the sum, Planck wrote, Clausius had already put in the words that the entropy of the world tends to a maximum (§18.10). The part that says a change of positive value *can* be brought about had, to Planck's knowledge, not yet been stated. And Planck set its limit: a positive value shows only that the change can be made by a suitable arrangement, and equilibria may exist short of the highest value.[^311-19] The last pages of the first part limit the proof. It covers only bodies whose state is fixed by temperature and volume and which press equally and positively on all sides, and the extension to all natural phenomena is at first only hypothetical.[^311-20]

Between the statement and its limit stands a sentence on real processes. Since presumably all of them involve heat conduction, friction or impact, neutral processes are ideal and never occur. “Die Natur schreitet also in allen ihren Prozessen einem bestimmten Ziele zu” (“Nature thus advances in all its processes toward a definite goal”, this book's translation), and the goal is to increase the sum of the entropies of all existing bodies.[^311-21] In 1891 the neutral processes are still ideal. The lecture asks what may be concluded from them.

#### 3. 1882 and 1887: atoms, and the law without them

<figure id="fig31-3" class="fig gallery">
<a href="img/clausius-vol3-1889-title.jpg"><img src="img/clausius-vol3-1889-title.jpg" alt="Title page of the third volume of Clausius’s mechanical theory of heat, edited by Max Planck and Carl Pulfrich, 1889–1891." width="1258" height="1900"></a>
<figcaption><strong>Fig. 31.3.</strong> Title page of the third volume of Clausius’s mechanical theory of heat, edited by Max Planck and Carl Pulfrich, 1889–1891. <a href="https://archive.org/details/diemechanischew04claugoog">archive.org diemechanischew04claugoog, leaf 9</a></figcaption>
</figure>

Two later prints show how far Planck was prepared to carry the law. A paper on evaporation, melting and sublimation, dated Munich, December 1881, ends with a fact that it calls already known: “Der zweite Hauptsatz der mechanischen Wärmetheorie, consequent durchgeführt, ist unverträglich mit der Annahme endlicher Atome” (“The second law of the mechanical theory of heat, carried through consistently, is incompatible with the assumption of finite atoms”, this book's translation). The footnote refers to two German translations of Maxwell's *Theory of Heat*. Planck foresaw a fight between the two hypotheses that would cost one of them its life. To predict the outcome would be premature, the paper says, but various signs seemed to point to the conclusion that the atomic theory, for all its successes, would one day be given up for continuous matter.[^311-22] That is a forecast, printed with its caveat. It says which of the two Planck expected to survive.

Five years later, at Kiel, Planck opened the first of the memoirs on the increase of entropy by stating a method. It was of interest, the memoir says, to learn as completely as possible what follows from a hypothesis so far confirmed by the most varied facts and refuted by none, before one fixes new and wider hypotheses. The memoir therefore draws conclusions from the Carnot–Clausius principle “ohne Rücksicht auf bestimmte Vorstellungen von dem Wesen der molecularen Bewegungen” (“without regard to definite pictures of the nature of the molecular motions”, this book's translation).[^311-23] The axiom now has a freer form. One may start from any one of three processes and suppose it to be natural: conduction from a warmer to a colder body, which Clausius had chosen; the making of heat by friction or impact; or the expansion of a body without external work. The proof that the function exists is not in the memoir. Planck refers to the dissertation.[^311-24]

The principle then reads: “Die Entropie eines materiellen Systems im Endzustand eines Prozesses ist stets grösser (im Grenzfall ebensogross) wie im Anfangszustand” (“The entropy of a material system in the final state of a process is always greater, in the limit just as great, as in the initial state”, this book's translation). The definition of the entropy covers only systems that can be brought by a reversible process to a chosen zero state, which, Planck noted, will in general not be so, for instance in electrical processes. The limit of equality is ideal. All bodies changed by the process must be counted, and the states compared must have the same energy.[^311-25] The memoir ends by saying that all its theorems stand on exactly the same ground as Clausius's principle of the passage of heat, “dass sie also sämmtlich zugleich mit diesem Grundsatz stehen und fallen” (“that they therefore all stand and fall together with that principle”, this book's translation).[^311-26]

In the same years Planck had a second task. Clausius had died in August 1888 with the third volume of the *Mechanische Wärmetheorie*, on the kinetic theory of gases, unfinished. About a quarter of the volume lay ready for the press, and the rest as a detailed draft. Planck and Carl Pulfrich, a long-time pupil and assistant of Clausius, prepared it for print, and their preface is dated Berlin and Bonn, November 1890. The editors refrained from criticism of the theory. They also wrote that any work in a field shot through with so many hypotheses, and opposing such enormous difficulties to analysis, as the kinetic theory of gases, is exposed from the outset to objections and doubts in a degree quite unlike a treatment of the two principal laws.[^311-27] Two dated facts stand side by side: Planck co-edited a book on the kinetic theory of gases that appeared from 1889 to 1891, and in September 1891 Planck doubted in public that the results of Maxwell and Boltzmann in that theory stood in proportion to the effort. No document used here gives a reason for joining them, and the second is not inferred from the first.

#### 4. From the axiom to every body

The general principle is a theorem. It follows from the exclusion of one kind of machine, together with premises about states and processes. Two forms of it are used in this chapter. Chapter 18 gives both, and they are not proved again here. Let a body or a set of bodies pass from an equilibrium state $A$ to an equilibrium state $B$, taking in the heat $\delta Q$ at boundary temperature $T$. If some reversible path joins $A$ and $B$, then by (18.542), as in (18.550),

$$S_B-S_A\ge\int_A^B\frac{\delta Q}{T}.\tag{31.1}$$

If no heat enters from outside, and if the entropy is additive over all the bodies that take part, then

$$\Delta\sum_iS_i\ge0,\tag{31.2}$$

with equality only for a reversible process. The premises are: no periodic machine only takes heat from one reservoir and does the equal work (no *perpetual motion of the second kind*); a temperature at each place where heat enters; equilibrium states that reversible paths can join; and additivity.[^311-28] The words about equality need more, which the end of this subsection supplies.

Planck's own road to (31.2), laid out in 1879 and again in the lectures of 1897, does not start from the inequality for cycles. It starts from a gas, goes to many gases, and reaches any body at the end. It is worth following, because each of its premises is visible. In modern symbols it runs as follows.[^311-29]

**The axiom, from the impossible machine.** In 1897 Planck starts from the exclusion of the perpetual motion of the second kind and derives the statement about gases. Suppose that some procedure could compress an ideal gas from volume $V_2$ to $V_1<V_2$ at temperature $T$ and leave no other change. Then let the gas expand again, reversibly and at the temperature $T$, while it lifts a weight and takes heat from a reservoir. The energy of an ideal gas depends on the temperature alone, so the heat taken equals the work done:

$$Q=W=R\,T\ln\frac{V_2}{V_1}>0,\qquad R=\frac{pV}{T}.\tag{31.3}$$

The gas is back where it started, a weight is higher and a reservoir has lost heat. Repeated, this is the excluded machine. So the procedure does not exist.[^311-30]

**Step 1: one gas.** Take a fixed quantity of an ideal gas with constant heat capacity $C$ at constant volume. In a reversible change $\delta Q=C\,dT+RT\,dV/V$. Without heat, $C\,dT/T+R\,dV/V=0$. Hence the states that a reversible adiabatic change can join are those with one value of

$$S=C\ln T+R\ln V+\text{const}.\tag{31.4}$$

Planck called this function the entropy of the gas. Now compare two states $A$ and $B$ with $S_B>S_A$. Bring the gas from $A$ reversibly and without heat to the temperature $T_B$. It arrives at the volume $V^*$ fixed by

$$C\ln T_B+R\ln V^*=C\ln T_A+R\ln V_A,\tag{31.5}$$

and $S_B>S_A$ gives $V^*<V_B$. Now open a valve and let the gas expand freely to $V_B$. No work is done and no heat passes, so the temperature stays $T_B$. The gas is in state $B$. So a change that raises $S$ can be made. It cannot be undone, even if a weight is allowed to rise or fall. Suppose that some procedure led from $B$ back to $A$ and changed nothing else but the height of the weight, and follow it with the reversible path from $A$ to $(T_B,V^*)$. The first and last temperatures are both $T_B$, so by conservation of energy the weight ends at its first height. The whole is a compression from $V_B$ to $V^*$ at one temperature with no other change. The axiom forbids it.[^311-31]

**Step 2: two gases, then any number.** Give each gas $i$ its constants $C_i$, $R_i$ and the entropy $S_i=C_i\ln T_i+R_i\ln V_i$. A weight may rise or fall to take up differences of energy. Let two states of two gases have the same sum $\Sigma=S_1+S_2$. Planck's construction joins them reversibly. Bring both gases reversibly and without heat to one temperature. Put them in contact through a wall that passes heat and does not move. Now move the piston of gas 1 slowly, with gas 2 at fixed volume. The temperatures stay equal, and the heat that one gas gains the other loses, $\delta Q_1=-\delta Q_2$, so

$$dS_1+dS_2=\frac{\delta Q_1}{T}+\frac{\delta Q_2}{T}=0.\tag{31.6}$$

Entropy passes from one gas to the other and the sum stays. Every split of the sum can be reached. To give gas 1 the value $\sigma_1$ while gas 2 stays at volume $V_2$, the common temperature and the volume of gas 1 must satisfy

$$\begin{gathered}\ln T=\frac{\Sigma-\sigma_1-R_2\ln V_2}{C_2},\\\ln V_1=\frac{\sigma_1-C_1\ln T}{R_1},\end{gathered}\tag{31.7}$$

and both equations have a solution for every $\sigma_1$, provided that the ideal gas law holds at all temperatures and volumes (a premise of the model). Separate the gases and bring each, without heat, to its final volume. For $N$ gases, repeat this for gases 1 and 2, then 2 and 3, and so on. After $N-1$ steps the first $N-1$ gases have their final entropies, and gas $N$ has its own because the sums are equal.[^311-31]

Now suppose that some process took the gases from a sum $\Sigma_A$ to a smaller sum $\Sigma_B$, with no change outside but the height of the weight. By the reversible steps just given, the gases can then be arranged so that gases 2 to $N$ are exactly in their first states and gas 1 alone holds the deficit $\Sigma_A-\Sigma_B$. Bring gas 1 without heat to its first temperature. Its volume is smaller than at the start. The energy of every gas depends on temperature alone and every temperature is the first one, so conservation of energy puts the weight back at its first height. The net result is a compression of one ideal gas at one temperature with no other change. Hence

$$\begin{gathered}\sum_iS_i\ \text{cannot decrease,}\\\text{if only ideal gases and a weight are changed.}\end{gathered}\tag{31.8}$$

A larger sum can be reached from a smaller one by the reversible steps followed by a free expansion, as in Step 1.

**Step 3: any body.** Let a body whose state is fixed by $T$ and $V$, under a uniform pressure $p$, run through any cycle, reversible or not. Let the heat come from many reservoirs, each an ideal gas at constant volume. Reservoir $i$, at temperature $T_i$ with heat capacity $C_i$, gives the body $\delta Q_i<C_iT_i$ and is then removed. Its entropy changes by $C_i\ln\bigl(1-\delta Q_i/(C_iT_i)\bigr)$. At the end the body is as before; only the reservoirs and the weight have changed. So (31.8) applies to the reservoirs. Since $\ln(1-x)\le-x$ for every $x<1$,

$$\begin{gathered}0\le\sum_iC_i\ln\Bigl(1-\frac{\delta Q_i}{C_iT_i}\Bigr)\le-\sum_i\frac{\delta Q_i}{T_i},\\\text{hence}\qquad\oint\frac{\delta Q}{T}\le0,\end{gathered}\tag{31.9}$$

where the integral is the limit for many small portions of heat, and $T$ is the temperature of the reservoir, not necessarily of the body. (The use of $\ln(1-x)\le-x$ is this book's shortening. Planck let each reservoir give a differential amount.) A reversible cycle can be run backward, which gives the opposite sign, so for it the integral is zero; in such a cycle the temperature of the reservoir is that of the body. Then $(dU+p\,dV)/T$ has zero integral around every closed path in the plane of states, and there is a function with

$$dS=\frac{dU+p\,dV}{T}.\tag{31.10}$$

The premises are that $U$ and $p$ are smooth functions on a connected region of states, and that the body can be led reversibly along every closed path in it. With (31.9) in hand, the step to (31.1), and to the inequality in (31.2), is the return by a reversible path, as in §18.10.[^311-32] In that step $T$ is the temperature of the reservoir that touches the boundary.

The words of (31.2) about equality need one more argument, which is this book's. Let the bodies be of the kind of Step 3, and let a reversible path join the two states of each. Let a process take the bodies from their first states to their last, with nothing else changed but the height of the weight, and let the sum of their entropies be the same at the end. Lead each body back by a reversible path, in contact with an ideal gas whose piston is moved so that the gas always has the temperature of the body. On such a path the gas gains the entropy that the body loses, and the bodies have the same sum at both ends of the process. So after the return the sum of the entropies of these gases is what it was at the start. By Step 2 the gases can then be brought reversibly to their first states. Bodies and gases are as they were, so by conservation of energy the weight is at its first height. The process has been completely undone. Hence a process that cannot be undone does not leave the sum unchanged, and since the sum cannot fall, it raises it.

**What is not reached.** The argument of 1879 covers bodies fixed by two variables with one pressure. In the lectures of 1897 the transfer to any system is said to present not the least difficulty, and its steps are indicated in a page and not written out. Reactions, mixtures and solutions need walls that pass one substance only, and the lecture at Halle says how little is known about such walls. The proof also takes for granted that ideal gases with constant heat capacities are available as reservoirs at every temperature that is needed. That is a property of the model gas, assumed and not proved.[^311-33]

#### 5. Which changes can happen

The principle as stated in 1887 runs in two directions. No process lowers the sum of the entropies, and a change that raises it, at equal energy, can be carried out “bei geeigneter Behandlung” (“by suitable treatment”, this book's translation), though it need not occur by itself. The first direction is (31.2). The second is asserted in 1887 and not derived there.[^311-34] In 1879 Planck had derived it for bodies fixed by temperature and volume, with an assumption stated for the purpose: a body that expands without overcoming any external pressure, at constant energy, performs a natural process. Reversible changes and such an expansion then supply the passage.[^311-38] The second direction cannot follow from a prohibition alone; it needs a supply of processes. For gases Steps 1 and 2 supply them. For a general body with two variables the following premises are sufficient, with a stirrer in place of the free expansion. This is this book's step, with two processes that are common in textbooks.

Let the body's equilibrium states be labeled by the energy $U$ and the volume $V$, and let $S(U,V)$ be smooth with $\partial S/\partial U=1/T>0$. Take two states $A$ and $B$ with $S_B>S_A$. Suppose that the reversible change without heat, starting at $A$, can be continued to the volume $V_B$, and arrives there at an energy $U^*$. It keeps $S$ fixed, so

$$\begin{gathered}S(U^*,V_B)=S(U_A,V_A)<S(U_B,V_B),\\\text{hence}\qquad U^*<U_B,\end{gathered}\tag{31.11}$$

because $S$ rises with $U$ at fixed volume. Suppose also that the states of volume $V_B$ with energies from $U^*$ to $U_B$ are equilibrium states of the body, and that at fixed volume the body can be stirred, which turns the fall of a weight into energy of the body. Stir until the energy has risen from $U^*$ to $U_B$. The body is now in state $B$. Outside it only the weight has moved, from the first step and the second together by $U_A-U_B$ in energy. If $U_A=U_B$, as Planck requires in 1887, the weight ends where it began and nothing outside has changed. Neither premise is automatic. A reversible path might leave the region of equilibrium states before it reaches $V_B$, and for a change of composition a piston and a stirrer are in general not enough.

#### 6. Two examples

**Free expansion.** One mole of an ideal gas at $300$ K fills a volume $V$ and expands into an empty space until it fills $2V$. No work is done and no heat passes, so $U$ and $T$ are unchanged. By (31.4), with $R$ the molar gas constant (the values in this paragraph are computed by this book),

$$\Delta S=R\ln2=5.763\ \mathrm{J/K}.\tag{31.12}$$

The sum of entropies has risen, so the expansion is natural in Planck's sense. To put the gas back one can compress it slowly, which takes the work $RT\ln2=1729$ J and passes as much heat to the surroundings. Something outside has then changed: a weight is lower and a reservoir is warmer. That is the compensation.

**Heat between two gases.** Let two ideal gases with constant heat capacities $C_1$, $C_2$ and temperatures $T_1>T_2$ exchange heat at fixed volumes, and let $Q$ pass from the first to the second. The dissertation writes the change of the sum for two gases:

$$\begin{aligned}\Delta S(Q)={}&C_1\ln\Bigl(1-\frac{Q}{C_1T_1}\Bigr)\\&+C_2\ln\Bigl(1+\frac{Q}{C_2T_2}\Bigr).\end{aligned}\tag{31.13}$$

Its derivative is $1/T_2'-1/T_1'$, where $T_1'=T_1-Q/C_1$ and $T_2'=T_2+Q/C_2$ are the temperatures after the passage. It is positive while the first body is still the warmer, zero when the two are equal and negative afterward. The single maximum lies at

$$\begin{gathered}Q^*=\frac{C_1C_2(T_1-T_2)}{C_1+C_2},\\T_1'=T_2'=\frac{C_1T_1+C_2T_2}{C_1+C_2},\end{gathered}\tag{31.14}$$

of which the first is Planck's equation (27).[^311-35] With $C_1=100$ J/K, $C_2=200$ J/K, $T_1=400$ K and $T_2=300$ K, numbers chosen by this book, $Q^*=6667$ J, the common temperature is $333.3$ K and $\Delta S=2.840$ J/K. Past the maximum the sum falls, and it returns to zero at $Q_0=12915$ J, where the first gas is at $270.8$ K and the second at $364.6$ K. A passage from the first state to any $Q$ between $0$ and $Q_0$ raises the sum and is allowed by (31.2), even a $Q$ beyond $Q^*$, which leaves the second gas the hotter. Planck says so, and adds that direct exchange of heat cannot reach such a state, because its path would lead through the maximum, from which no further change is possible. One would have to change the volume of one gas for a time, or bring in a third gas that ends as it began. For equal heat capacities, Planck notes, the second zero is the state in which the two temperatures are exactly exchanged.[^311-35] The principle says what can be arranged, not what a given arrangement does.

### Consequence

What Planck claims when claiming the second law can now be listed by year. In 1879 it is a statement about every process in nature. It is proved for bodies fixed by two variables, from the axiom about an ideal gas and, for bodies other than an ideal gas, from the further assumption that their expansion without external pressure is a natural process. To everything else it is extended only as a hypothesis. In December 1881 it is a law that, carried through consistently, excludes finite atoms. In 1887 it is a principle stated without exception (“stets”, “niemals”), drawn without any picture of molecules, and standing or falling with the principle of Clausius. In September 1891 it is a law of experience with no known exception, whose limit, if it has one, has to be found by experience.[^311-36]

Each of these statements is about processes and what can restore a state. None of them counts anything. No step of (31.3) to (31.10) uses a probability, and no step would change if a gas were not made of molecules at all. The conclusion is as secure as the exclusion of the perpetual motion of the second kind, together with the existence of the reversible processes that the proof arranges. A single observation against a consequence would show that the axiom or one of those processes fails, and the argument itself would not say which.

Planck's later account is firmer than the print of 1891. In the autobiography of 1945, writing of the disputes of 1895, Planck says that the principle of the increase of entropy then had, in the author's eyes, the same validity without exception as the conservation of energy.[^311-37] The lecture agrees that no exception was known and adds that one was not unthinkable. The words *exact* and *only very probable*, in which this chapter puts its question, are not taken from Planck.

The lecture also put Planck at a distance from two groups. It praised the method that had avoided molecules and doubted the return on the method that had used them. Arrhenius answered in print in 1892 that Planck had considerably overrated the contribution of that method, and Planck replied that such processes have only a heuristic value (§30.8). The gas theorists had another task with the second law: to derive it from the motions of molecules.

Less than three years after Halle, what a gas theorist has to assume came into dispute, in a proof that Planck had edited. Section 31.2 takes up that question.

## 31.2 Munich and Berlin, May 1894 to 1895. A proof that uses its result

### Situation

<figure id="fig31-4" class="fig gallery">
<a href="img/kirchhoff-waerme-1894-title.jpg"><img src="img/kirchhoff-waerme-1894-title.jpg" alt="Title page of Kirchhoff’s lectures on the theory of heat, edited by Max Planck, Leipzig, 1894." width="1198" height="1900"></a>
<figcaption><strong>Fig. 31.4.</strong> Title page of Kirchhoff’s lectures on the theory of heat, edited by Max Planck, Leipzig, 1894. <a href="https://archive.org/details/rcin.org.pl.WA35_14012_5266_Vorlesungen_73731">archive.org rcin.org.pl.WA35_14012_5266_Vorlesungen_73731, leaf 6</a></figcaption>
</figure>

Chapter 22 gave two proofs by Maxwell of the law of the velocities in a gas. The proof of 1860 assumes that the three components of a velocity are independent. The paper of 1866 rests on collisions, and on the statement that every exchange between two velocities is balanced by the reverse exchange (§§22.1 and 22.8). In 1872 Boltzmann started from an equation for the change of the distribution in time, built on a rule for counting collisions, and derived that a certain quantity cannot increase (§§24.5–24.6).

A lecture course has use for a shorter road. Kirchhoff, who had died in 1887,[^312-16] had lectured in Berlin on the theory of heat. The lectures appeared in Leipzig in 1894, edited by Max Planck, whose preface is dated Berlin, December 1893. It says that the text rests on Kirchhoff's own notebook for the lectures given in summer terms from 1876 to 1884.[^312-1] The fourteenth lecture contains a proof of Maxwell's law, on pages 145 to 148. The reports of the Bavarian Academy for 5 May 1894 carry a note by Ludwig Boltzmann which says that the proof does not hold.[^312-2]

> **Question.** What is needed to prove that Maxwell's distribution is the only one that collisions leave unchanged?

### Work

#### 1. The count that every argument needs

The molecules in this section are equal, smooth, elastic spheres whose centers are at the distance $\sigma$ when they touch. No force acts on them between collisions. The gas is dilute, so that the room which the spheres take from one another is neglected, and it is uniform in space. The distribution $f(\mathbf v,t)$ is then the number of molecules in a unit of volume and a unit of velocity space. It is assumed positive, and the number of molecules per unit volume, $n=\int f\,d^3v$, finite.

Two spheres with the velocities $\mathbf v$ and $\mathbf v_1$ touch. Let $\mathbf e$ be the unit vector from the center of the first to the center of the second at that moment, and let $\mathbf g=\mathbf v-\mathbf v_1$. They can strike only if $\mathbf g\cdot\mathbf e>0$. The angle $\vartheta$ between $\mathbf g$ and $\mathbf e$ is given by $\cos\vartheta=\mathbf g\cdot\mathbf e/g$.

To count such collisions, stand on one molecule of velocity $\mathbf v_1$. All molecules with velocities in $d^3v$ around $\mathbf v$ move toward it with the velocity $\mathbf g$. Those that will touch it during the time $dt$, with $\mathbf e$ inside the element of solid angle $d\lambda$, have their centers at the start of $dt$ in a slanted cylinder. Its base is $\sigma^2d\lambda$ and its height is $g\cos\vartheta\,dt$. A unit volume holds $f(\mathbf v_1)\,d^3v_1$ molecules of the second velocity, each with such a cylinder. If the density of molecules of the first velocity inside those cylinders is $f(\mathbf v)\,d^3v$, as it is in the gas at large, the number of collisions of this kind in unit volume is

$$f(\mathbf v)\,f(\mathbf v_1)\,\sigma^2g\cos\vartheta\;d\lambda\,d^3v\,d^3v_1\,dt .\tag{31.61}$$

The "if" is an assumption about the gas. It says that a molecule about to be struck finds partners of each velocity as often as any place in the gas does. Mechanics does not supply it. §31.4 gives Boltzmann's name for it and his definition. For like molecules an integral of (31.61) over all $\mathbf v$ and $\mathbf v_1$ counts each collision twice.

The dispute turns on one equation,

$$f(\mathbf v)\,f(\mathbf v_1)=f(\mathbf v')\,f(\mathbf v_1'),\tag{31.62}$$

where $\mathbf v'$ and $\mathbf v_1'$ are the velocities after the collision. Smooth spheres exchange the components of their velocities along $\mathbf e$:

$$\mathbf v'=\mathbf v-(\mathbf g\cdot\mathbf e)\,\mathbf e,\qquad\mathbf v_1'=\mathbf v_1+(\mathbf g\cdot\mathbf e)\,\mathbf e.\tag{31.63}$$

The sum $\mathbf v'+\mathbf v_1'$ equals $\mathbf v+\mathbf v_1$, the sum of the squares is unchanged, and the new relative velocity has $\mathbf g'\cdot\mathbf e=-\mathbf g\cdot\mathbf e$. For fixed $\mathbf e$ the passage from $(\mathbf v,\mathbf v_1)$ to $(\mathbf v',\mathbf v_1')$ is linear, it preserves the sum of the squares in six dimensions, and applied twice it restores the start. An orthogonal map preserves volume, so

$$d^3v'\,d^3v_1'=d^3v\,d^3v_1.\tag{31.64}$$

Now take the collision that starts with $\mathbf v'$, $\mathbf v_1'$ and the line of centers $-\mathbf e$. The spheres approach, since $\mathbf g'\cdot(-\mathbf e)=\mathbf g\cdot\mathbf e>0$; the factor $g\cos\vartheta$ is the same; and by (31.63) it ends with $\mathbf v$, $\mathbf v_1$. Call it the inverse of the first. By (31.61) and (31.64) its number is

$$f(\mathbf v')\,f(\mathbf v_1')\,\sigma^2g\cos\vartheta\;d\lambda\,d^3v\,d^3v_1\,dt .\tag{31.65}$$

If (31.62) holds, each kind of collision occurs as often as its inverse, every molecule taken out of a velocity is replaced, and $f$ does not change; (31.190) puts this as an equation. So (31.62) is sufficient for a steady state. The question is whether a steady state requires it. The Maxwell law satisfies it, also for a gas that drifts with a velocity $\mathbf u$: in $f=A\,e^{-\beta(\mathbf v-\mathbf u)^2}$ the exponent of the product contains only the sum of the velocities and the sum of their squares, and both are conserved.

A test of (31.62) must use an oblique collision. In a central one, with $\mathbf e$ along $\mathbf g$, (31.63) gives $\mathbf v'=\mathbf v_1$ and $\mathbf v_1'=\mathbf v$. The spheres exchange their velocities, and the two sides of (31.62) agree for every $f$.

#### 2. The proof in Kirchhoff's lectures

<figure id="fig31-5" class="fig gallery">
<a href="img/kirchhoff-waerme-1894-p145.jpg"><img src="img/kirchhoff-waerme-1894-p145.jpg" alt="Page 145 of the same book: the probability that two molecules are in a given region, written as a product of two values of f. The derivation that the dispute concerns begins here." width="1191" height="1900"></a>
<figcaption><strong>Fig. 31.5.</strong> Page 145 of the same book: the probability that two molecules are in a given region, written as a product of two values of <em>f</em>. The derivation that the dispute concerns begins here. <a href="https://archive.org/details/rcin.org.pl.WA35_14012_5266_Vorlesungen_73731">archive.org rcin.org.pl.WA35_14012_5266_Vorlesungen_73731, leaf 158</a></figcaption>
</figure>

The print writes the distribution as $f(\xi^2+\eta^2+\zeta^2)$, a function of the squared speed that integrates to 1 over the three velocity components, and writes $N$ for the number of molecules in a unit volume. Call this function $f_{\rm K}$ and let $u=v^2$. The distribution of this section is then $f(\mathbf v)=n\,f_{\rm K}(u)$, with $N=n$. Kirchhoff allows any forces between two molecules that have a potential depending on their positions, of which the contact of spheres is a limit.[^312-3]

He takes two molecules that are far apart compared with the range of the forces, yet both in a space so small that no third molecule is in it. Let $G$ be a small region of their twelve coordinates and velocity components, $\lvert G\rvert$ its volume, and $u_1$, $u_2$ the squared speeds in it. He computes the probability that two molecules lie in $G$ from the rule for independent events:

$$P_0(G)=n^2f_{\rm K}(u_1)\,f_{\rm K}(u_2)\,\lvert G\rvert .\tag{31.66}$$

He then follows the pair for a time $t$, long enough for the two to collide and short enough that no third molecule arrives. The motion carries $G$ into a region $G'$ of the same volume, and a pair is in $G'$ at time $t$ exactly when it was in $G$ at time 0. Energy is conserved, so the squared speeds before the collision are $u_1'+q$ and $u_2'-q$, where $u_1'$, $u_2'$ are those after it and $q$ is the amount that one molecule gives to the other. (The print writes $Q$, in units of velocity squared.) The region $G'$ may be chosen at will. Taking it equal to the former $G$ and dropping the accents, the page obtains for the probability of a pair in $G$ at time $t$, where $u_1$, $u_2$ are now the squared speeds after the collision,

$$P_t(G)=n^2f_{\rm K}(u_1+q)\,f_{\rm K}(u_2-q)\,\lvert G\rvert .\tag{31.67}$$

A footnote of the editor says that $t$ is a time after the end of the collision. The product in (31.67) is taken before the collision, between molecules that have not yet met. The page then compares (31.67) with (31.66) for the same region: “Sind diese beiden Ausdrücke einander gleich, so ist der Zustand des Gases ein stationärer” (“If these two expressions are equal to each other, the state of the gas is a steady one”, this book's translation). It continues that therefore it must be so, that

$$f_{\rm K}(u_1+q)\,f_{\rm K}(u_2-q)=f_{\rm K}(u_1)\,f_{\rm K}(u_2).\tag{31.68}$$

The sentence states equality as sufficient for a steady state, and the next words use it as necessary. That step is not the difficulty, since a steady distribution of pairs would indeed give the same probability for $G$ at both times. The difficulty is the value (31.66) for that probability (subsection 3). From (31.68) the rest follows, if $f_{\rm K}$ is positive and differentiable and $u_1$, $u_2$, $q$ can be chosen freely. Differentiate the logarithm with respect to $q$:

$$(\ln f_{\rm K})'(u_1+q)=(\ln f_{\rm K})'(u_2-q).$$

The two arguments are independent of one another, so the derivative is one constant, and

$$f_{\rm K}(u)=A\,e^{-u/\alpha^2},\qquad A=\bigl(\alpha\sqrt\pi\bigr)^{-3},\tag{31.69}$$

where the integral fixes $A$. This, the page says, is the expression found earlier in the lectures.[^312-4]

#### 3. 5 May 1894: the objection

Boltzmann's note begins by praising the section on gas theory as far above the usual textbooks. For that reason, he writes, its inaccuracies must be laid open, so that errors do not enter gas theory under cover of Kirchhoff's authority: “Denn selbst diejenigen, die wie der Herausgeber des in Rede stehenden Theiles der Kirchhoff'schen Vorlesungen die Gastheorie des auf sie aufgewandten Scharfsinnes unwerth achten, können und sollen nicht wünschen, dass, wer überhaupt über Gastheorie schreibt, es mit geringerem Scharfsinn thue.” (“For even those who, like the editor of the part of Kirchhoff's lectures in question, hold gas theory unworthy of the acuteness spent on it cannot and should not wish that anyone who writes on gas theory at all should do so with less acuteness.” This book's translation.)[^312-5] The opinion of the editor is stated here by Boltzmann. The note quotes no words of Planck for it.

The objection concerns the region $G$ in (31.67). It belongs to one value of $q$, the quantity with respect to which the page differentiates afterward. So its limits must be drawn so narrowly that it holds only pairs that have already collided, and in one definite way. That two molecules are found in such places together, Boltzmann writes, can never be brought about by their chance flight, in which they are independent of one another, “sondern nur durch einen vorhergehenden Zusammenstoss” (“but only by a preceding collision”, this book's translation). The probability of such a pair therefore cannot be computed as a product of two separate probabilities. It can be computed only from the states before the collision, which gives (31.67) and not (31.66).[^312-6]

In the letters of this section, let $f_2^{\rm out}(\mathbf v,\mathbf v_1)$ be the density of pairs that are just leaving a collision with the velocities $\mathbf v$, $\mathbf v_1$, for a given line of centers. These pairs are the ones that went in with $\mathbf v'$, $\mathbf v_1'$ along $-\mathbf e$. If pairs going in are independent, then by (31.64) and (31.65)

$$f_2^{\rm out}(\mathbf v,\mathbf v_1)=f(\mathbf v')\,f(\mathbf v_1').\tag{31.70}$$

Line (31.66), applied to the same pairs, says $f_2^{\rm out}=f(\mathbf v)f(\mathbf v_1)$. The two statements together are (31.62). Boltzmann's sentence is that only if one “bereits voraussetzt” (“already presupposes”) the equality does it follow that the pairs are as frequent as if the two molecules had reached their places independently. The proof presupposes what it is to show.[^312-6]

A number shows the size of what is presupposed. Take velocities in units of a fixed speed, $\mathbf v=(2,0,0)$, $\mathbf v_1=(0,0,0)$ and $\mathbf e=(1,1,0)/\sqrt2$, so that $\vartheta=45^\circ$. Then (31.63) gives $\mathbf v'=(1,-1,0)$ and $\mathbf v_1'=(1,1,0)$; the squares are $4+0$ before and $2+2$ after. For the Maxwell law $e^{-\beta v^2}$ both products in (31.62) are proportional to $e^{-4\beta}$. For the law $f\propto e^{-\alpha v^4}$ one product is proportional to $e^{-16\alpha}$ and the other to $e^{-8\alpha}$, so that

$$\frac{f(\mathbf v')\,f(\mathbf v_1')}{f(\mathbf v)\,f(\mathbf v_1)}=e^{8\alpha}=e^{2}\approx 7.39\qquad\text{for }\alpha=\tfrac14.\tag{31.71}$$

In such a gas, if the pairs going into a collision are independent, the pairs that leave a collision with the velocities $(2,0,0)$ and $(0,0,0)$ are 7.39 times as frequent as the product of the two densities says.

Boltzmann puts the point a second time with three cases for two molecules found in two small regions: they are heading into a collision with one another, they are just coming out of one, or neither. The book, he says, sets the product also in the second case, “was nur erlaubt ist, wenn man die Richtigkeit der zu erweisenden Gleichung … schon voraussetzt” (“which is allowed only if one already presupposes the correctness of the equation to be proved”, this book's translation). What the method can show is that collisions do not disturb the Maxwell law. That no other law is left undisturbed “kann auf diesem Wege überhaupt nicht bewiesen werden” (“cannot be proved in this way at all”, this book's translation). The note also turns against the first proof, that of 1860: it makes no use of collisions, so it would prove Maxwell's law for molecules that strike the walls and never one another, which is false.[^312-7]

#### 4. The editor answers

<figure id="fig31-6" class="fig gallery">
<a href="img/annalen-1895-p221-planck-admission.jpg"><img src="img/annalen-1895-p221-planck-admission.jpg" alt="Page 221 of the Annalen, 1895: Planck writes that he had made Boltzmann’s objection to himself at the time." width="1142" height="1900"></a>
<figcaption><strong>Fig. 31.6.</strong> Page 221 of the <em>Annalen</em>, 1895: Planck writes that he had made Boltzmann’s objection to himself at the time. <a href="https://archive.org/details/sim_annalen-der-physik_1895_55_5">archive.org sim_annalen-der-physik_1895_55_5, leaf 220</a></figcaption>
</figure>

Planck's note appeared in the fourth part of the same volume of the Academy's reports, which Boltzmann later dates November 1894, and again in the *Annalen der Physik und Chemie* in 1895.[^312-8] He answers, he writes, because the attack is aimed largely at the editor and brings even the editor's own stand on the kinetic theory into it. The manuscript gives more assurance for this passage than for any other that the lecture was given as printed. No slip of wording is at issue: “der Einwand trifft gerade den Kern des ganzen Beweises” (“the objection hits exactly the core of the whole proof”, this book's translation), and it cannot be met without cutting off the line of thought altogether. To ask the editor for a better proof is to ask for a new book. Then he turns to the content: “Den Boltzmann'schen Einwand habe ich mir seinerzeit ebenfalls gemacht” (“I too made Boltzmann's objection to myself at the time”, this book's translation), in a form that differs so little that he does not return to it and simply acknowledges that it is justified. On the opinion of gas theory that Boltzmann ascribed to him, the three pages neither agree nor disagree.

He then offers what he had added to the objection. He does not claim it as new: he is not certain, he says, that it has not been made before. He states the gap in his own words: after the collision the states of the two molecules “nicht mehr unabhängige Ereignisse sind” (“are no longer independent events”, this book's translation) in the sense that the rule of probability requires. Under Maxwell's law, and in his statement under no other, two molecules fly apart with given velocities as often as two meet with the same velocities. Now reverse the velocities of all molecules of a gas in complete equilibrium. Every pair just before a collision becomes a pair just flying apart, and the reverse. Under Maxwell's law the gas is still in equilibrium after the change, “gilt aber ein anderes Vertheilungsgesetz, so kann dies offenbar nicht mehr zutreffen” (“but if another law of distribution holds, this evidently can no longer be the case”, this book's translation). And a theorem of mechanics, which he says is to be derived from Hamilton's principle, states that a system of points with conservative forces in dynamical equilibrium is again in dynamical equilibrium after a sudden reversal of all velocities. Hence Maxwell's law is the only one compatible with that theorem. So far as he sees, this avoids the objection completely; whether such a reversal can be carried out physically does not matter here.[^312-9]

The word “offenbar” (evidently) stands where a proof is needed. Here is one, with two premises stated by this book.

- **(a)** The state is steady: the same function $f$ describes the gas at all times of an interval.
- **(c)** The count (31.61) holds in the motion of the gas before the instant of reversal, and it holds also in the reversed motion after that instant.

Reverse at $t=0$. The reversed gas at time $s>0$ has at the velocity $\mathbf v$ the density that the direct gas had at the velocity $-\mathbf v$ at time $-s$. By (a),

$$f_{\rm rev}(\mathbf v,s)=f(-\mathbf v,-s)=f(-\mathbf v).\tag{31.72}$$

A collision that took the direct gas from $(\mathbf v,\mathbf v_1)$ to $(\mathbf v',\mathbf v_1')$ with the line $\mathbf e$ appears in the reversed motion as a collision from $(-\mathbf v',-\mathbf v_1')$ to $(-\mathbf v,-\mathbf v_1)$. The centers are where they were, so the line is again $\mathbf e$, and the spheres approach, since their relative velocity $-\mathbf g'$ has $-\mathbf g'\cdot\mathbf e=\mathbf g\cdot\mathbf e>0$. The number of such collisions in $0<s<dt$ in the reversed gas is therefore the number of collisions $(\mathbf v,\mathbf v_1)$ in $-dt<t<0$ in the direct gas. Premise (c) evaluates each. The factor $\sigma^2g\cos\vartheta\,d\lambda\,d^3v\,d^3v_1\,dt$ is the same for both, by (31.64) and $-\mathbf g'\cdot\mathbf e=\mathbf g\cdot\mathbf e$. With it removed,

$$f_{\rm rev}(-\mathbf v')\,f_{\rm rev}(-\mathbf v_1')=f(\mathbf v)\,f(\mathbf v_1).\tag{31.73}$$

By (31.72) the left side is $f(\mathbf v')f(\mathbf v_1')$, and (31.73) is (31.62). Premise (a) puts the same function into both counts, one of which refers to the time before the reversal and one to the time after it. Premise (c) is used twice. Without its second half the number of collisions in the reversed gas is unknown, and (31.61) for the direct motion says nothing about it.

Boltzmann, whose reply is in subsection 6, asks in addition that opposite velocities be equally frequent, $f(\mathbf v)=f(-\mathbf v)$. Call this (b). With it the reversed gas has the same distribution as before, so that one state is compared with itself. The equality (31.62) does not need it: a gas that drifts as a whole is not even, and the argument above applies to it.

Premise (c) must cover a stretch of time, and an instant is not enough. Prepare a gas at $t=0$ with positions and velocities drawn independently, each velocity from the law $e^{-\alpha v^4}$. At that instant neither the gas nor its reversal has any correlation, yet the law is even and is not Maxwell's. Collisions that lie ahead occur at the rate $ff_1$. Trace the motion backward: the pairs that collided just before $t=0$ are those flying apart at $t=0$, and these are independent too, so their rate is computed from the velocities they fly apart with,

$$\begin{gathered}\text{rate just after }0\ \propto f(\mathbf v)\,f(\mathbf v_1),\\\text{rate just before }0\ \propto f(\mathbf v')\,f(\mathbf v_1').\end{gathered}\tag{31.74}$$

For the collision of (31.71) the two differ by the factor 7.39. This does not contradict (31.73), because the gas had not lasted in this state: in the motion before $t=0$ the pairs about to collide were correlated, so (31.61) failed there. The condition that closes the gap is that both halves of (c) hold over a stretch of time: (31.61) in the direct motion before the instant of reversal, and (31.61) in the reversed motion after it. Boltzmann's two later statements of the argument reverse only after the state has lasted, the one after an infinitely long time and the other after an arbitrarily long one.[^312-10]

Planck's appeal to mechanics can be completed in a few lines if “dynamical equilibrium” is read as follows: a probability law $P$ on the states of the whole system that does not change under the motion, $P(\Phi_t^{-1}A)=P(A)$ for every set of states $A$ and every $t$ of either sign. Let $\mathcal R$ reverse all velocities and let $P_{\mathcal R}(A)=P(\mathcal RA)$. By (28.121), $\mathcal R\Phi_t^{-1}=\mathcal R\Phi_{-t}=\Phi_t\mathcal R$, and therefore

$$\begin{aligned}P_{\mathcal R}(\Phi_t^{-1}A)&=P(\Phi_t\mathcal RA)\\&=P(\Phi_{-t}^{-1}\mathcal RA)\\&=P(\mathcal RA)=P_{\mathcal R}(A).\end{aligned}\tag{31.75}$$

So the reversed law does not change either. This step is this book's; it assumes that the motion is defined for all times on the states concerned. It does not show that $P_{\mathcal R}$ is the same law as $P$, which is the content of (b), and it says nothing about (c).

What has the reversal bought? Suppose (a), and (31.61) for the direct motion. If (31.62) holds, the reversed collisions, which are as many as the direct ones, also number $f(\mathbf v')f(\mathbf v_1')$ times the common factor, so the second half of (c) holds. The converse was just shown. The argument therefore does not make the assumption weaker than the conclusion. It states it in a form that does not mention Maxwell's law and treats both directions of time alike. That judgment is this book's.

The route also asks more than the theorem on the decrease does. In the modern form of that theorem (§31.4), if $f$ is steady, then $dH/dt=0$ for Boltzmann's $H=\int f\ln f\,d^3v$, and by (31.193) the integrand, which has one sign, must vanish, which is (31.62). That route needs (31.61) for the direct motion only, and says nothing about a reversed gas. It needs in return that the integrals converge and that $f$ is continuous.

#### 5. From the equality to the law

Once (31.62) is known, $\varphi=\ln f$ satisfies $\varphi(\mathbf v)+\varphi(\mathbf v_1)=\varphi(\mathbf v')+\varphi(\mathbf v_1')$ for every collision. Hard spheres give the new relative velocity every direction as $\mathbf e$ varies. By (31.194), proved in §31.4, a function with this property and a continuous gradient has the form $a+\mathbf b\cdot\mathbf v+c\,v^2$. If (b) is added, it says that $2\,\mathbf b\cdot\mathbf v=0$ for every $\mathbf v$, so $\mathbf b=0$. A finite $n$ requires $c<0$. With $\beta=-c$,

$$f(\mathbf v)=n\left(\frac{\beta}{\pi}\right)^{3/2}e^{-\beta v^2}.\tag{31.76}$$

Without (b) one obtains the drifting law, with $\mathbf b\ne0$. So (b) is not necessary for (31.62). It serves to select the law without drift. Note also what (b) does not assume: that $f$ depends on the speed only. Kirchhoff's page assumes that from the start, and then (24.313) is the corresponding step, written for the energy. In the argument by reversal the independence of direction is a result.

#### 6. The reply

Boltzmann answered in the same volume of the *Annalen*, on the pages that follow Planck's note. By the inaccuracy, he writes, he had not meant the editing but the content of the book, which, like all lectures, mainly sets out in a new form what others have found. “Die Spitze meiner Notiz war überhaupt nicht gegen eine Person, sondern lediglich gegen einen Beweis gerichtet” (“The point of my note was not directed against a person at all, but only against a proof”, this book's translation). And the proof had now received something: “Hr. Planck gab demselben nun durch Beiziehung eines oft verwendeten Princips eine vielversprechende Abänderung.” (“Mr. Planck has now given it, by calling in an often used principle, a promising modification.” This book's translation.)[^312-11]

The principle is reversal. Boltzmann says that it has lately been used to test what is needed for the other theorem, that a quantity of his related to entropy can only decrease. For that proof, he writes, one must assume “dass der Zustand des Gases molecular ungeordnet ist und bleibt, d. h. dass nicht die Molecüle von bestimmter Beschaffenheit immer oder doch vorwiegend in bestimmter Weise zusammenstossen, sondern dass die Häufigkeit jeder Gattung von Zusammenstössen nach den Wahrscheinlichkeitsgesetzen gefunden werden kann” (“that the state of the gas is and remains molecular-disordered, that is, that molecules of a definite kind do not always, or even predominantly, collide in a definite way, but that the frequency of each kind of collision can be found by the laws of probability”, this book's translation).[^312-11] This is the earliest printing of the name found for this book. Boltzmann refers in a footnote to a paper of 1878 for an earlier statement of the matter, which was not read for this book.

He then gives Planck's argument in two assumptions of his own. The first is that a distribution does not in general stay molecular-ordered for an arbitrarily long time. The second is that in a steady distribution each velocity is as probable as the equal and opposite one. A reversal made after an infinitely long time then carries every steady distribution into itself. After it as many collisions happen in the inverse way as happened before in the direct way, and since the two distributions are identical, direct and inverse collisions must be equally probable in each, “woraus sofort das Maxwell'sche Geschwindigkeitsvertheilungsgesetz folgt” (“from which Maxwell's law of the velocities follows at once”, this book's translation).[^312-10] His second assumption is (b). His first excludes a gas that stays ordered, which is what (c) requires of the reversed motion.

In the first volume of his lectures on gas theory, whose preface is dated September 1895, he returns to it (§31.4). He observes that Planck has not yet, to his knowledge, derived from Hamilton's principle that reversal turns every steady distribution into a steady one; the calculation (31.75) does so for the meaning of “steady” used there. He repeats the two assumptions and then names a limit: where one cannot assert beforehand that opposite velocities are equally probable, “z. B. auf den Fall, wo die Schwerkraft wirkt, scheint der Planck'sche Beweis nicht anwendbar zu sein, wogegen das Minimumtheorem gültig bleibt” (“for example the case in which gravity acts, Planck's proof seems not to be applicable, whereas the minimum theorem remains valid”, this book's translation). A long footnote lists cases that a proof would still have to exclude. One is that there are steady distributions that are molecular-ordered. That this case is impossible, he writes, cannot be proved by the minimum theorem either, and “lässt sich wahrscheinlich ohne gewisse Einschränkungen überhaupt nicht beweisen” (“probably cannot be proved at all without certain restrictions”, this book's translation).[^312-12]

#### 7. A collision that has no inverse

The second volume of 1898 returns to the reversal argument for molecules of any structure. It was, Boltzmann writes, first indicated by Maxwell and then developed somewhat further by Planck. It needs that states which differ only in the sense of all velocities are equally probable. That is self-evident, he says, for mass points and rigid bodies and in some other cases; “In anderen Fällen freilich bedarf sie noch des Beweises” (“In other cases, to be sure, it still needs to be proved”, this book's translation).[^312-13]

His last section does without it. For molecules of complicated structure the collision that undoes a given one need not exist (a modern remark). Boltzmann arranges the collisions in closed series: a collision takes a pair of states 1, 2 into the pair 3, 4, another takes 3, 4 into 5, 6, and so on until the last returns to 1, 2, all with one common coefficient $C$. Let $w_i>0$ be the number of molecules in state $i$ per unit volume, $W_k$ the product of the two numbers in the $k$th pair, and assume the product rule for every pair, so that the $k$th collision occurs at the rate $CW_k$. Boltzmann again imagines the whole motion reversed. The reversed motion is again steady, so, he says, the probability of each collision must be the same in the reversed sequence as in the original, and it follows that all $W_k$ are equal. The two pages do not say why the reversed steady state must be the same one, once the assumption has been dropped.[^312-14]

A modern argument needs no reversed motion. Put $H=\sum_iw_i\ln w_i$. The $k$th collision removes molecules from the pair $k$ and adds them to the pair $k+1$. Its contribution to $dH/dt$ is $CW_k\ln(W_{k+1}/W_k)$, the added constants canceling. Since $\ln x\le x-1$, with equality only for $x=1$,

$$\begin{aligned}\left.\frac{dH}{dt}\right|_{\rm cycle}&=C\sum_kW_k\ln\frac{W_{k+1}}{W_k}\\&\le\;C\sum_k\bigl(W_{k+1}-W_k\bigr)=0.\end{aligned}\tag{31.77}$$

A state may belong to several cycles, and then $dH/dt$ is the sum of their contributions, none of them positive. In a steady state the sum is zero, so each term is zero:

$$\begin{gathered}W_1=W_2=\dots=W_K\\\text{in every cycle of }K\text{ pairs}.\end{gathered}\tag{31.78}$$

For $K=2$ the two members of the cycle are a collision and its inverse, and (31.77) is the familiar term $-C(W_1-W_2)\ln(W_1/W_2)$. For $K=3$ a steady gas has $W_1=W_2=W_3$, yet the collision that takes pair 1 into pair 2 happens and the one that would take pair 2 back into pair 1 never does. The balance runs round the cycle. Equal products and a balance of each collision by its inverse are different statements where inverses are lacking. For spheres, where each collision has an inverse, (31.62) gives both. So for a steady gas of spheres the count (31.61) yields the balance that Maxwell's sentence of 1866 about cycles asserted and did not derive (22.430). Boltzmann ends the volume by saying that he has worked out the idea which Maxwell indicated in the passage that begins: “This is therefore a possible form of the final distribution of velocities; it is also the only form.”[^312-15]

### Consequence

The exchange settled one point at once. The proof in Kirchhoff's lectures does not show that a steady gas must obey (31.62), and its editor agreed. What the other arguments show are theorems about a gas of which the count (31.61) is assumed: through the decrease of $H$, for the motion in one direction; through reversal, for both directions of time. None of them is a theorem about the motion of $N$ spheres from a given start.

The assumption now had a name in print. The name does not say whether a gas that has it keeps it. A motion that satisfies (31.61) can be reversed, and §28.3 showed what such a reversal does to the increase of entropy. Boltzmann's reply points, for this discussion, to letters in an English weekly, in particular to one by Burbury of 22 November 1894 and one of his own of 28 February 1895.[^312-11] What can a theorem of decrease mean when every motion can run backward?

## 31.3 Oxford, Dublin and Vienna, August 1894 to July 1895. “What the H-theorem proves”

### Situation

<figure id="fig31-7" class="fig gallery">
<a href="img/dublin-meyers-map-1890.jpg"><img src="img/dublin-meyers-map-1890.jpg" alt="Plan of Dublin, the town from which Culverwell wrote, in Meyers Konversations-Lexikon, 1890." width="1900" height="1247"></a>
<figcaption><strong>Fig. 31.7.</strong> Plan of Dublin, the town from which Culverwell wrote, in <em>Meyers Konversations-Lexikon</em>, 1890. <a href="https://commons.wikimedia.org/wiki/File:Dublin_MKL_Bd._5_1890_(128667576).jpg">Commons, File:Dublin MKL Bd. 5 1890 (128667576).jpg</a></figcaption>
</figure>

The British Association for the Advancement of Science met at Oxford in August 1894. G. H. Bryan presented a report on thermodynamics, and Ludwig Boltzmann spoke in the discussion. A catalog of the University of Graz gives 15 August as the day of an honorary doctorate of laws that Oxford conferred on him.[^313-1]

The remarks of Boltzmann that were reported afterward concern another difficulty of the theory of gases, the equal division of energy and the ratios of the specific heats that follow from it. Two people who were present reported it in the weekly journal *Nature*, and they did not agree. Bryan wrote that the remarks were being quoted as an admission that the theory did not accord with the facts, and that they did not mean this: “Having had several conversations with him, both during and after the British Association meeting, I gather that his views are not nearly so pessimistic as the opponents of the kinetic theory would wish to maintain.” Edward P. Culverwell of Trinity College, Dublin, remembered that Boltzmann had answered a “very vigorous, if somewhat general, onslaught” by G. F. FitzGerald on the equal division of energy. In Culverwell's account Boltzmann “said that the theory as it left his hands was a mathematical theorem, a piece of pure mathematics, and that it was for physicists to say how far it applied to gases”.[^313-2]

Before either of those letters appeared, Culverwell had raised a question of another kind, about the theorem of §§24.5–24.6. Culverwell knew it from the proof in the second edition of H. W. Watson's book *Kinetic Theory of Gases*. The letter appeared on 25 October 1894.[^313-3]

The letters of the exchange write $H$. It is the quantity $E$ of (24.301), expressed with the velocity instead of the energy as the variable. For each unit of volume, and for one kind of molecule with velocity distribution $f(\mathbf v,t)$,

$$H=\int f\ln f\,d^3v .$$

When $f$ depends on the speed alone, as in (24.301), $E$ and $H$ differ by a fixed multiple of the number of molecules, which does not change, so their changes are equal. S. H. Burbury writes $\int f(\ln f-1)\,d^3v$ for one shell of velocities; the extra term is again a constant of the collisions. That this quantity cannot rise when the number of collisions of each kind is computed from the product of the two densities is the content of (24.307)–(24.316) for such distributions.

> **Question.** The equations of motion allow each motion to run backward. What can a theorem of decrease then mean?

### Work

#### 1. Culverwell's question

<figure id="fig31-8" class="fig gallery">
<a href="img/nature-1894-p617-culverwell-question.jpg"><img src="img/nature-1894-p617-culverwell-question.jpg" alt="Nature, 25 October 1894, p. 617: the letter of Edward P. Culverwell of Trinity College, Dublin, with the question what the H-theorem proves. Other letters on the page are by other writers." width="1280" height="1866"></a>
<figcaption><strong>Fig. 31.8.</strong> <em>Nature</em>, 25 October 1894, p. 617: the letter of Edward P. Culverwell of Trinity College, Dublin, with the question what the H-theorem proves. Other letters on the page are by other writers. <a href="https://archive.org/details/sim_nature-uk_1894-10-25_50_1304">archive.org sim_nature-uk_1894-10-25_50_1304, leaf 4</a></figcaption>
</figure>

Culverwell wrote that he had found in Watson's proof an assumption that was “palpably absurd”, probably through a slip, and then went further. Taken beforehand (a priori), he said, the only physical properties that the proof assumes are the invariance of a volume element under a collision and the form of the count of molecules, and therefore it “would, if true, apply to a system obtained by reversing the velocities when the permanent configuration had been very nearly reached. Such a system would retrace its path and go further and further from the permanent configuration.” He was careful about what he did not know: “I do not know Boltzmann's proof, but while I suppose it is all right, I find it very hard to understand how any proof can exist.”

The most that a proof could show, he suggested, is that if one takes the values of $dH/dt$ for all the configurations that approach the permanent state, and for all those obtained from them by reversing velocities, and strikes “some kind of average among them”, then “the average $dH/dt$ would be negative”. He ended: “Will some one say exactly what the H-theorem proves?”[^313-4]

The first part of the argument is the reversal of §28.3, and the theorem proved there settles what a dynamical theorem cannot say. Let the state $z$ of the whole gas be the positions and velocities of all molecules, $\Phi_t$ its motion and $\mathcal R$ the reversal of all velocities, so that (28.121) holds. To make $H$ a function of the state, count the molecules in cells of velocity space, and choose the cells so that the mirror image $-\mathbf v$ of every cell is again a cell. Then $H(\mathcal Rz)=H(z)$: the quantity is even. A theorem stating that $H$ never rises from any state would, by the theorem of §28.3 applied to $-H$, force $H$ to be constant along every history. So the H-theorem is not a statement of that kind. The count (28.125)–(28.127) adds how the exceptions are weighted: a transition and its reverse occupy sets of equal measure.

Culverwell's average can be tested as well. The test is this book's step, not a passage of the letters. Let $\mu$ be a measure on the states that the motion and the reversal preserve, finite on the set of allowed states, as in §28.3, and let $B$ be the set of states with $h\le H(z)<h+\delta$, a band of values of $H$. Because $H$ is even, $\mathcal R$ maps $B$ onto itself. Replace $z$ by $\mathcal Rz$ in an integral over $B$, and use (28.121):

$$\begin{aligned}\int_B\big[&H(\Phi_\tau z)-H(z)\big]\,d\mu\\&=\int_B\big[H(\Phi_{-\tau}z)-H(z)\big]\,d\mu .\end{aligned}\tag{31.121}$$

On the average over the states that have a given value of $H$, the change after a time $\tau$ is exactly the change that separates them from the time $\tau$ before. If the average is a fall toward the future, it is the same fall toward the past. Differentiate at $\tau=0$, for a quantity that changes smoothly enough for this: the left side gives the integral of $dH/dt$ over $B$, the right side gives its negative, and so the integral is zero. The average of $dH/dt$ over a band, with a state and its reverse given equal weight, is therefore zero and not negative. Over all states together even the finite change averages to nothing, because the motion only carries the measure into itself:

$$\int\big[H(\Phi_\tau z)-H(z)\big]\,d\mu=0 .\tag{31.122}$$

An average that treats a state and its reverse alike can therefore show a decrease only across a finite interval, and then equally toward the future and toward the past. A negative average of $dH/dt$ at an instant needs a choice of states that tells a state from its reverse. Equations (31.121) and (31.122) also do not say that the change in a band of high $H$ is negative. That needs a property of the motion.

#### 2. Burbury's condition A

Burbury replied from Lincoln's Inn on 12 November, and the reply was printed on the 22nd. He had used the theorem himself, he wrote, and would answer for equal elastic spheres. If the points at which the spheres strike each other are taken at random, “then the following condition holds, viz.:—For any given direction of R before collision, all directions after collision are equally probable. Call that condition A.” Here $R$ is half the relative velocity. From condition A he derived in a few lines that $H$ falls or stays. On reversal he wrote: “The objection is wrong because in your reverse motion condition A is not fulfilled. The proof (is not wrong but) ceases to be applicable by failure of the condition on which it is based.”[^313-5]

His count begins with the number of pairs that are about to collide in each direction, which he takes as the product of the two numbers of single spheres. That is a premise of its own, and it stands before condition A. The modern form of the proof keeps the two apart.

The notation is that of §31.2: spheres with centers $\sigma$ apart at contact, $\mathbf e$ the line of centers, $\vartheta$ its angle with $\mathbf g=\mathbf v-\mathbf v_1$, and $d\lambda$ the element of solid angle of $\mathbf e$. Put $\mathbf c=\tfrac12(\mathbf v+\mathbf v_1)$, $g=|\mathbf g|$, and let $\mathbf k=\mathbf g/g$ be the direction of the relative velocity. A collision leaves $\mathbf c$ and $g$ unchanged and turns $\mathbf k$ into $\mathbf k'=\mathbf k-2\cos\vartheta\,\mathbf e$. If $\chi$ is the angle between $\mathbf k$ and $\mathbf k'$, then $\chi=\pi-2\vartheta$, and the area of target offered by $d\lambda$ is

$$\begin{aligned}\sigma^2\cos\vartheta\,d\lambda&=\sigma^2\cos\vartheta\sin\vartheta\,d\vartheta\,d\phi\\&=\frac{\sigma^2}{4}\sin\chi\,d\chi\,d\phi\\&=\frac{\sigma^2}{4}\,d\Omega' ,\end{aligned}\tag{31.123}$$

where $\phi$ is the angle of $\mathbf e$ around $\mathbf k$ and $d\Omega'$ the element of solid angle of $\mathbf k'$. Equal areas of the target disk lead to equal solid angles of the outgoing direction. For smooth spheres condition A is therefore the statement that the collision points are spread evenly over the disk. The count (31.61) asserts both things at once, since it takes the partners in every part of the slanted cylinder to have the density found anywhere in the gas. The two premises are:

1. The pairs about to collide with a given $\mathbf c$ and $g$ are distributed over the directions $\mathbf k$ as the product $F(\mathbf k)=f(\mathbf c+\tfrac g2\mathbf k)\,f(\mathbf c-\tfrac g2\mathbf k)$.
2. Condition A: each colliding pair leaves in a direction $\mathbf k'$ distributed uniformly over the sphere, whatever $\mathbf k$ was.

Take $f$ positive, the gas uniform and the integrals finite. The number of molecules is fixed, so $dH/dt=\int\ln f\,\partial_tf\,d^3v$. Each collision removes one molecule from $\mathbf v$ and one from $\mathbf v_1$ and places two at the outgoing velocities, so it changes the integral by $\ln F(\mathbf k')-\ln F(\mathbf k)$. An integral over all $\mathbf v$ and $\mathbf v_1$ counts every collision twice. The change of variables has $d^3v\,d^3v_1=d^3c\,d^3g$ and $d^3g=g^2\,dg\,d\Omega$. With the total cross section $\pi\sigma^2$ and the factor $g$ for the rate,

$$\begin{aligned}\frac{dH}{dt}={}&\frac{\sigma^2}{8}\int d^3c\int_0^\infty g^3\,dg\iint F(\mathbf k)\\&\times\big[\ln F(\mathbf k')-\ln F(\mathbf k)\big]\,d\Omega\,d\Omega' .\end{aligned}\tag{31.124}$$

The names $\mathbf k$ and $\mathbf k'$ of the two integration variables can be exchanged. Half the sum of the two forms is

$$\begin{aligned}\frac{dH}{dt}={}&-\frac{\sigma^2}{16}\int d^3c\int_0^\infty g^3\,dg\iint\big[F(\mathbf k)-F(\mathbf k')\big]\\&\times\big[\ln F(\mathbf k)-\ln F(\mathbf k')\big]\,d\Omega\,d\Omega'\;\le 0 .\end{aligned}\tag{31.125}$$

The two brackets have the same sign, so the integrand is never negative. $dH/dt$ is zero only if $F$ is the same in all directions, which is $f(\mathbf v)f(\mathbf v_1)=f(\mathbf v')f(\mathbf v_1')$, equation (31.62). Both formulas give the rate just after an instant at which the two premises hold, since they count collisions still to come. Burbury's integral has the same structure as (31.125) and as (24.307).

#### 3. What holds in one direction only

The next letters divided over what Burbury had shown. H. W. Watson asserted that if every velocity were reversed, $H$ would by the same proposition go on falling during the reversed motion. J. Larmor, writing from Cambridge, took the theorem to be one about averages, with reversed motions as exceptions; he supposed, without proving it, that a reversed gas would return to its starting state and then approach the final state by another route. Bryan agreed that the reversed gas was possible but added that no one could in practice project the molecules accurately enough for them to retrace more than a very few collisions, and for the assumptions of the theorem he referred readers to a paper of H. A. Lorentz of 1887. Burbury restated condition A as an assumption about the collision coordinates, made without regard to the velocities.[^313-6]

In a letter printed on 10 January 1895 Culverwell used the reversal as a test of a particular proof: “I say that if that proof does not somewhere or other introduce some assumption about averages, probability, or irreversibility, it cannot be valid.” He also rejected Watson's answer. If $H$ decreased also in the reversed motion, while the gas was receding from its permanent state, the decrease would have nothing to do with the approach to that state.[^313-7]

Burbury then gave a second argument, printed on 31 January. Let condition A hold in the direct motion, so that after the collisions the directions are uniformly distributed. Reverse the velocities. If condition A holds in the reversed motion as well, the directions after the reversed collisions are uniform too, and these are the directions from which the direct collisions started. “If, therefore, condition A is fulfilled in the reverse motion as well as in the direct, that can only be because the distribution of R was uniform to begin with.” Then $H$ was a minimum to begin with, and $dH/dt=0$ throughout.[^313-8]

The same conclusion follows from (31.125), in a form that uses only the signs. Reversal replaces $f(\mathbf v)$ by $f_{\mathcal R}(\mathbf v)=f(-\mathbf v)$. This turns $F$ for the center velocity $\mathbf c$ into $F$ for $-\mathbf c$, so the triple integral in (31.125) has the same value for the reversed gas as for the direct one. Call it $D\ge0$. Exact mechanics turns the motion just before the instant of reversal into the motion of the reversed gas just after it. So the rate of the reversed gas just after the instant is the negative of the rate of the direct gas just before it. Now add a premise: $H$ has a derivative at the instant, so that its rate just before equals its rate just after. Then $(dH/dt)_{\mathcal R}=-dH/dt$. If both premises of section 2 held for the gas and also for its reversed copy, both rates would equal $-\sigma^2D/16$. A number that equals its own negative is zero:

$$\frac{dH}{dt}=-\frac{dH}{dt}=0,\qquad D=0 .\tag{31.126}$$

So premises 1 and 2 cannot describe both a gas and its reverse at an instant at which $H$ has a derivative that is not zero. Without the derivative they can. Give the molecules positions and velocities independently at one instant, with a law of the velocities that is even and is not Maxwell's (§31.2, (31.74)). Both premises then hold for the gas and for its reverse, and by (31.125) $H$ falls after the instant in both. For the one gas this means that $H$ rises up to the instant and falls after it: its graph has a summit with a corner. A gas that has been colliding for some time, with $H$ still falling, is different. In the direct motion the pairs that are about to collide have not yet acted on each other, and the product can be assumed for them. In the reversed motion the pairs about to collide are the ones that have just separated, run backward. They were prepared by their last collision, and their collision points are not spread at random over the target disks. §31.2 met the same asymmetry in the argument of Planck and Boltzmann.

#### 4. Boltzmann's answer: a theorem of probability, and a curve

Boltzmann's reply, printed on 28 February 1895, filled parts of three pages under the title “On Certain Questions of the Theory of Gases”. It begins with the standing of the theory of gases and with the specific heats, and then turns to Culverwell. The objections, he said, bear the closest connection to what he had pointed out in the second part of a paper of 1877: “There I pointed out that my Minimum Theorem, as well as the so-called Second Law of Thermodynamics, are only theorems of probability. The Second Law can never be proved mathematically by means of the equations of dynamics alone.”[^313-9]

He repeated the reversal of §28.3 and added a comparison. Let one half of a closed vessel hold oxygen and the other nitrogen. Let the gases diffuse for a time and reverse all velocities; they separate again. Culverwell's reasoning would prove that oxygen and nitrogen are as likely to separate as to mix. Then came the statement that answers the question of the title:

> It can never be proved from the equations of motion alone, that the minimum function H must always decrease. It can only be deduced from the laws of probability, that if the initial state is not specially arranged for a certain purpose, but haphazard governs freely, the probability that H decreases is always greater than that it increases.[^313-9]

To show what such a statement means he described a curve. Take a rigid vessel with smooth elastic walls and a given number of molecules moving for an indefinitely long time, leave out the regular motions, such as one with all molecules in a plane, and plot $H$ against time. During the greater part of the time $H$ is very near its smallest value. “But because greater values of H are not mathematically impossible, but only very improbable, the curve has certain, though very few, summits”. Choose an ordinate $H_1$ above the minimum at haphazard. It may stand near the top of a summit, or on the side of a higher one. Since higher summits are so much rarer, the first case is the more probable, and then “it will be not certain, but very probable, that the ordinate decreases if we go in either direction”.[^313-10]

The words “in either direction” agree with the equality (31.121). The statement that goes with them, that the change is downward, rests on the rarity of summits much higher than the ordinate chosen. Boltzmann argues it; (31.121) does not contain it. The reversal then loses its force as an objection. “If in an intermediate state we reverse all velocities, we get an exceptional case, where H increases for a certain time and then decreases again. But the existence of such cases does not disprove our theorem.” The theory of probability itself, he wrote, shows that the chance of such cases “is not mathematically zero, only extremely small”.

He drew the consequence against Burbury and Culverwell: “Hence Mr. Burbury is wrong, if he concedes that H increases in as many cases as it decreases, and Mr. Culverwell is also wrong, if he says that all that any proof can show is, that taking all values of dH/dt” over the approaching and the receding configurations, “and then striking some average, dH/dt would be negative.” Burbury's letter had put the equal numbers as something that “will be said” against him, and had answered it by appeal to disturbances from outside. Boltzmann then stated what he held to be proved: “It is extremely probable that H is very near to its minimum value; if it is greater, it may increase or decrease, but the probability that it decreases is always greater.” The condition “if it is greater” matters. The comparison of rise and fall is made among states that have a given value above the minimum, not among all states.

One sentence of the reply concerns $dH/dt$ itself. A value found for it “does not hold for every time-element $dt$, but is only an average value”, and the greater the number of molecules, the shorter is the interval for which the result holds good. To make that sentence precise, Boltzmann turned to dice.[^313-11]

#### 5. The dice

<figure id="fig31-9" class="fig drawn">
<a href="fig/dice-curve.svg"><img src="fig/dice-curve.svg" alt="Above, the mean ordinate falls from 1 on both sides of the starting point, near a dashed line of slope one third. Below, three bars: the ordinate rises with probability 1/9, stays with 11/18 and falls with 5/18." width="600" height="850"></a>
<figcaption><strong>Fig. 31.9.</strong> Modern reconstruction. Above: the mean of y, computed exactly for n = 30, after and before a place where the window of 180 throws holds 60 ones. It falls in both directions. Below: what one step of one throw does. These are probabilities for independent throws of a die, not for a gas. </figcaption>
</figure>

Throw a die an unlimited number of times. Let $A_1$ be the number of ones among the throws 1 to $6n$, $A_2$ the number among the throws 2 to $6n+1$, and so on. Plot points at the abscissas $0, 1/n, 2/n,\dots$ with the ordinates

$$y=\Big(\frac{A}{n}-1\Big)^2 ,\tag{31.127}$$

where $A$ is the number of ones in the window of $6n$ throws that begins at that point. Boltzmann calls the series the “P-curve”. For large $n$ most ordinates are very small, since $n$ ones are expected, but there are summits. Consider the points with $y=1$, which he calls the points B. “Since for each point $y=(A/n-1)^2$, therefore for the points B we have $A=2n$”: twice the expected number of ones has appeared. “If n is at all large, that is extremely improbable, but never absolutely impossible.”[^313-12]

A modern remark completes the step. The ordinate is also 1 when $A=0$. With independent throws of a fair die the two cases have the probabilities

$$\begin{gathered}\Pr(A=0)=\Big(\frac56\Big)^{6n}=e^{6n\ln(5/6)},\\\Pr(A=2n)\approx e^{-n(2\ln 2+4\ln(4/5))},\end{gathered}\tag{31.128}$$

the second up to a factor that varies only like a power of $n$. The two exponents per unit of n round to −1.09 and −0.49. The second exponent is $-6n\big[\tfrac13\ln 2+\tfrac23\ln\tfrac45\big]$. Among the points B the case $A=0$ is therefore rarer, to the same rounded exponential order, by about $e^{-0.60n}$, and for large $n$ a point B chosen at haphazard has $A=2n$, as Boltzmann says.

Now move from a point B by $6v$ throws, with $v$ much smaller than $n$. Boltzmann's count is this. The window loses $6v$ old throws and gains $6v$ new ones. Among those lost there are probably $2v$ ones, since a third of the window showed a one, and among those gained probably $v$. So $A$ probably falls by $v$. The same count holds for a move backward. “Whether we go in the positive or in the negative direction the ordinates will probably decrease.” He warned that reasoning “in the same manner as Mr. Culverwell” would lead one to expect higher ordinates backward, and that this inference is not correct.[^313-13]

As a statement about expected values the count is exact. Here $\mathsf E$ is the expected value over the throws, not the quantity $E$ of 1872, $\operatorname{Var}$ the variance and $\Pr$ a probability. The premise is that the throws are independent. Condition on $A=2n$. The $2n$ ones are then equally likely to stand at any of the $6n$ places of the window, so the $6v$ places that leave contain on the average $6v\cdot\frac{2n}{6n}=2v$ ones. The $6v$ new throws are independent of the window and contain on the average $v$. Hence

$$\begin{gathered}\mathsf E[A\text{ after a shift of }6v\text{ throws}\mid A=2n]\\=2n-v,\qquad 0\le v\le n,\end{gathered}\tag{31.129}$$

for a shift forward and for a shift back, because leaving places at one end and new throws at the other enter in the same way. At the expected value of $A$ the ordinate is $(1-v/n)^2$, and the distance moved along the axis is $6v/n$. So

$$\begin{gathered}\frac{\big(\mathsf E[A]/n-1\big)^2-1}{6v/n}=-\frac13+\frac{v}{6n}\\\longrightarrow\;-\frac13\quad(v/n\to0),\end{gathered}\tag{31.130}$$

in both directions. Boltzmann writes $dy/dx=-\tfrac13$ and adds at once: “But this is not an ordinary differential coefficient. It is only the average ratio of the increase of y to the corresponding increase of x for all points, whose ordinates are = 1.” The P-curve, he says, belongs to the curves that have nowhere a uniquely defined tangent, and the same applies to the H-curve.

One throw shows how far the average stands from any single case. Move a window with $A=2n$ forward by one place. The throw leaving is a one with probability $\tfrac13$ and the throw entering is a one with probability $\tfrac16$. Then $A$ falls with probability $\tfrac13\cdot\tfrac56=\tfrac5{18}$, rises with probability $\tfrac23\cdot\tfrac16=\tfrac19$, and stays with probability $\tfrac{11}{18}$. The ratio $\Delta y/\Delta x$ takes the values $-2+1/n$, $0$ and $2+1/n$. For large $n$ none of the three is near $-\tfrac13$. Their average is

$$\tfrac19\Big(2+\frac1n\Big)+\tfrac5{18}\Big(-2+\frac1n\Big)=-\frac13+\frac{7}{18n}.\tag{31.131}$$

Equation (31.130) takes the ordinate at the expected number of ones. The expected ordinate is slightly larger, by the variance of $A$ divided by $n^2$. The ones that stay follow the hypergeometric law and the new ones the binomial law, and the two variances add to

$$\operatorname{Var}A=\frac{8v(n-v)}{6n-1}+\frac{5v}{6}.$$

The average change of $y$ for each unit of distance is therefore

$$\frac{\mathsf E[y]-1}{6v/n}=-\frac13+\frac{v}{6n}+\frac{\operatorname{Var}A}{6vn},\tag{31.132}$$

which tends to $-\tfrac13$ when $n$ is large and $v/n$ small. For $n=1000$ it is $-0.3328$ at $v=1$ and $-0.3313$ at $v=10$. The probabilities of a fall and of a rise depend strongly on $v$. For $n=1000$ and $v=1$ the number $A$ falls with probability 0.64, rises with probability 0.15 and returns to $2n$ with probability 0.21. For $v=10$ the chance of a rise is 0.012, and for $v=100$ it is about $1.4\times10^{-12}$. Boltzmann wrote that the probability of meeting an ordinate above 1 is “extremely small, but not zero”. For $n=1000$ that describes the move with $v=100$ and not the move with $v=1$.

The dice show that a quantity can fall on the average in both directions from a high value, without any asymmetry in time and without a tangent. They do not show that a gas does so. Each new throw is independent of all the others by premise. A gas has no new throws: its state after a time $\tau$ is $\Phi_\tau z$, fixed by its state now. To treat the partners of the next collisions as new and independent is to assume something like condition A at every instant, which the exchange had yet to examine.

#### 6. April: the tree

Culverwell's answer is dated 6 March and was printed on 18 April. He was glad, he wrote, that Boltzmann put forward the view for which he had contended, but “it is a little hard that Dr. Boltzmann should represent me as endeavouring to disprove his theorem when I expressly stated that while I did not know his proof, I supposed that it was all right.” The agreed result, as he now put it, was that the theorem is not proved as a theorem of dynamics for configurations in general, but for those that are already average in one respect, a restriction that, he wrote, “comes to the same thing” as Boltzmann's statement, which Culverwell put in the words that the theorem “is not a dynamical theorem, but one in probabilities”.[^313-14]

Boltzmann had denied that there are as many states in which $H$ rises as states in which it falls. Culverwell replied that the bare meaning of the words is certainly true, and said what they do not mean. Let the minimum of $H$ be 10. It is not claimed that among the states with $H=50$ as many will turn into states with $H=60$ as into states with $H=40$. His illustration was a letter y turned upside down. Every path down, run backward, is a path up, and yet from the fork there are two ways down for one way up. “If in the reversibility argument one could assert, not merely that there are as many configurations for which H tends to increase as to decrease, but that for any given value of H there were as many configurations which tend to increase as to decrease, then the conclusion that H was as likely to increase as to decrease could be deduced. But the argument is quite invalid when we set off a configuration for which H increases against one for which it decreases, although the values of H for each are different.”[^313-14]

He then offered what he thought “a far better way of meeting the difficulty” than the dice. All that the dice showed, he said, was that from an exceptionally high ordinate one is likely to reach lower ones in either direction. An opponent might answer that from an exceptionally low ordinate one is likely to reach higher ones, so that from an arbitrary point one is as likely to go up as down. That appeared to him to be the case for the curve of the dice, and not for a tree or for a gas. His tree was turned upside down, with branches through every point of its substance, at every point more of them tending downward than upward.[^313-14]

The count of equal numbers holds for a gas as well. Take all states with an invariant measure. Reversal carries the set on which $H$ will be higher after a time $\tau$ onto the set on which it was higher a time $\tau$ ago. Taking each state of that second set at the earlier time gives the set on which $H$ falls during the coming interval $\tau$. Both steps preserve $\mu$, so from an arbitrary state a rise and a fall are equally probable, for a gas as for dice. Within a band of values of $H$ the second step is not available, because it carries states out of the band, and there the two probabilities need not be equal.

Boltzmann's reply, dated Paris, 6 April, was printed below it. It seemed to him that his meaning had not been expressed quite clearly. Not for every curve, he wrote, but only for the particular form of the H-curve, “disymmetrical in the upward and downward direction”, can it be proved that $H$ has a tendency to decrease, and Culverwell's tree illustrates that form very well:

> The H-curve is composed of a succession of such trees. Almost all these trees are extremely low, and have branches very nearly horizontal. Here H has nearly the minimum value. Only very few trees are higher, and have branches inclined to the axis of abscissæ, and the improbability of such a tree increases enormously with its height. The difficulty consists only in imagining all these branches infinitely short.

The disymmetry of which he speaks is between up and down. Forward and back the tree is the same.[^313-15]

#### 7. The weakest point

In a letter printed on 30 May Burbury took up the thread. He gathered that all might regard it as established that the proof depends on condition A among the coordinates and momenta of the molecules: the two functions must be independent, even for two spheres on the point of collision. A state with that property at $t=0$ is easy to make. Let Culverwell assign to each of the spheres its position, and Bryan assign independently to each its velocity. Then “when $t=0$ $dH/dt$ is negative, or, as Herr Boltzmann would have us say, is more likely to be negative than positive”.[^313-16]

He then asked: “Assuming our system to be finite, and to be left to itself unaffected by external disturbances, does it necessarily follow that condition A, being now satisfied, will continue to be satisfied for all time?” If it does, $H$ falls until it reaches its minimum and the gas has Maxwell's law. “I am not aware, however, that this doctrine of (so to speak) final perseverance has ever been proved to be true. I do not think it can be regarded as axiomatic.” His own way out was the one of November: disturbances from without keep condition A in working order. Otherwise the system must be treated as part of an infinitely extended one. Culverwell added, in a letter printed on 13 June, a second point of the same kind, that the calculation takes the actual distribution to be at every instant identical with the most probable one, which cannot be exactly true.[^313-17]

Boltzmann's answer is dated Vienna, 20 June, and was printed on 4 July. It opens with the concession:

> The last remark made by Mr. Burbury points out, indeed, the weakest point of the demonstration of the H-theorem. If condition (A) is fulfilled at $t=0$, it is not a mechanical necessity that it should be fulfilled at all subsequent times.

His reason for believing that it stays fulfilled was one of scale. Let the mean free path be very long compared with the average distance of two neighboring molecules. The place of one collision of a given molecule is then far from the place of its next. The molecules around the second place are therefore independent of what happened around the first, and so of the motion of the molecule itself, and their number can be found by multiplying the volume swept by the function $f$. “Condition (A) is simply this, that the laws of probability are applicable for finding the number of collisions.” Outside disturbances are not needed, he concluded, “provided that the given system is a very large one, and that the mean path is great in comparison with the mean distance of two neighbouring molecules”.[^313-18]

This is an argument about the order of magnitude of the distances, and the letter puts its conclusion with the words “I think”. It does not show from the equations of motion that the product form at one time implies the product form, in any stated limit, at a later time. By (31.126), a product form so established could not hold both for the gas and for its reverse at an instant at which $H$ has a derivative that is not zero.

#### 8. The idea of Dr. Schütz

<figure id="fig31-10" class="fig gallery">
<a href="img/nature-1895-p415-boltzmann-schuetz.jpg"><img src="img/nature-1895-p415-boltzmann-schuetz.jpg" alt="Nature, 28 February 1895, p. 415: Boltzmann’s dice, and the paragraph on an idea of his old assistant, Dr. Schütz." width="1336" height="1873"></a>
<figcaption><strong>Fig. 31.10.</strong> <em>Nature</em>, 28 February 1895, p. 415: Boltzmann’s dice, and the paragraph on an idea of his old assistant, Dr. Schütz. <a href="https://archive.org/details/sim_nature-uk_1895-02-28_51_1322">archive.org sim_nature-uk_1895-02-28_51_1322, leaf 6</a></figcaption>
</figure>

The long letter of February had ended with something else. “I will conclude this paper with an idea of my old assistant, Dr. Schuetz.” The idea, in five sentences, is this. Suppose that the whole universe is, and remains, in thermal equilibrium. The chance that one part of it, and only one, is in a given state is smaller the further that state is from equilibrium, but it is greater the larger the universe is. In a universe large enough the chance that some relatively small part is as far from equilibrium as our world can be made as great as we please. If this assumption were correct, Boltzmann writes, our world would return toward equilibrium, while at some later time another might depart from it as far. The H-curve would then represent what takes place in the universe, and, in the last words of the letter, “[t]he summits of the curve would represent the worlds where visible motion and life exist.”[^313-19]

The idea uses the rare high ordinates to account for the observed world. §31.8 takes it up, together with what can be said against it.

### Consequence

The question “what the H-theorem proves” received in eight months an answer with three parts. The theorem is not a consequence of the equations of motion alone, since a function that reversal leaves unchanged cannot fall from every state. It does follow for equal spheres, for the time just after an instant, from two statements about the pairs about to collide at that instant, their number given by the product and their exits spread uniformly. And its author held it to be a statement of probability, to be read as a fall of $H$ from a high value that is very probable toward either side.

What was left open was named by the same author. Nothing in the letters shows that the two statements, true of a gas now, remain true of it later. The exchange continued after 4 July. In a letter printed on 1 August Burbury agreed that for a gas of unlimited extent and long free paths condition A would always be satisfied, but held that for a dense medium it would have to be given up and replaced by a distribution in which the velocities of neighbors are correlated.[^313-20]

Two months after the letter of 4 July Boltzmann signed in Vienna the preface to the first part of his lectures on gas theory. What must a textbook assume to obtain the theorem, and where does the proof use the assumption? §31.4 takes up that question with the book.

## 31.4 Vienna, September 1895. The minimum theorem and its assumption

### Situation

<figure id="fig31-11" class="fig gallery">
<a href="img/boltzmann-stockmann.jpg"><img src="img/boltzmann-stockmann.jpg" alt="Ludwig Boltzmann. Studio card of N. Stockmann, Vienna, with a handwritten line that names the sitter. The lithograph of 1898 in Chapter 28 shows the same pose. The date of the card is not established." width="791" height="1298"></a>
<figcaption><strong>Fig. 31.11.</strong> Ludwig Boltzmann. Studio card of N. Stockmann, Vienna, with a handwritten line that names the sitter. The lithograph of 1898 in Chapter 28 shows the same pose. The date of the card is not established. <a href="https://commons.wikimedia.org/wiki/File:Ludwig_Boltzmann,_da_1855_a_1900_-_Accademia_delle_Scienze_di_Torino_0137.jpg">Commons, File:Ludwig Boltzmann, da 1855 a 1900 - Accademia delle Scienze di Torino 0137.jpg</a></figcaption>
</figure>

In September 1895 Ludwig Boltzmann signed in Vienna the preface to the first part of his *Vorlesungen über Gastheorie* (Lectures on gas theory). The title page of the volume, printed at Leipzig, carries the year 1896. In March 1896 Boltzmann himself cited a page of it with the year 1895. The day on which the volume was issued was not found.[^314-1]

The preface gives two reasons why the moment seemed less suited to a textbook than an earlier one. The first is that “ist in Deutschland die Gastheorie, ich möchte sagen, aus der Mode gekommen” (“in Germany gas theory has, I might say, gone out of fashion”, this book's translation). The second is that O. E. Meyer's textbook had just appeared in a second edition and that Kirchhoff's printed lectures gave the theory a long section. The first reason is the author's judgment about the reception of the field. The same preface names those from whom Boltzmann had learned. The content and the presentation, it says, owe much to what Boltzmann learned “auf der unvergesslichen Versammlung der British Association in Oxford” (“at the unforgettable meeting of the British Association in Oxford”) and from the letters of many English researchers that followed, some private and some printed in *Nature* (this book's translations).[^314-2]

Those letters are the subject of §31.3. On 4 July 1895, about two months before the preface, Boltzmann wrote in *Nature* that one remark of S. H. Burbury pointed to “the weakest point of the demonstration” of the theorem: a condition on the collisions that holds at one time is not forced by mechanics to hold at all later times.[^314-3]

The theorem was then almost twenty-three years old. The paper of October 1872 had derived an equation for the change of the velocity distribution and had shown that a certain quantity $E$ cannot rise under it (§§24.5–24.6). In 1877 Boltzmann had answered Loschmidt's reversal of all velocities by counting states (§28.3). The book of 1896 adds a sentence that states the assumption, a name for it, and a mark at the places in the proof that use it.

The section asks which assumption gives the decrease, and what the proof leaves open. It gives first the proof as the book prints it, then a modern proof with its conditions written out, and then the two things that the proof does not reach: the approach to Maxwell's law and the mechanics of the molecules.


<figure id="fig31-12" class="fig gallery">
<a href="img/gastheorie-1896-title.jpg"><img src="img/gastheorie-1896-title.jpg" alt="Title page of Boltzmann’s Vorlesungen über Gastheorie, Part I, Leipzig, 1896." width="1183" height="1900"></a>
<figcaption><strong>Fig. 31.12.</strong> Title page of Boltzmann’s <em>Vorlesungen über Gastheorie</em>, Part I, Leipzig, 1896. <a href="https://commons.wikimedia.org/wiki/File:Boltzmann,_Ludwig_–_Theorie_der_Gase_mit_einatomigen_Molekülen,_deren_Dimensionen_gegen_die_mittlere_weglänge_Verschwinden,_1896_–_BEIC_10990650.jpg">Commons, File:Boltzmann, Ludwig – Theorie der Gase mit einatomigen Molekülen, deren Dimensionen gegen die mittlere weglänge Verschwinden, 1896 – BEIC 10990650.jpg</a></figcaption>
</figure>
### Work

#### 1. What is assumed before any collision is counted

The gas of §3 of the book is a mixture of two kinds of molecule, of masses $m$ and $m_1$. The molecules are perfectly elastic spheres of diameters $s$ and $s_1$, so that at contact the centers of two unlike molecules are $\sigma=\tfrac12(s+s_1)$ apart. There are no external forces. The walls of the vessel are perfectly smooth and elastic. The number of molecules of the first kind for each unit of volume, with velocity in the element $d^3v$ about $\mathbf v$, is $f(\mathbf v,t)\,d^3v$; for the second kind it is $F(\mathbf v_1,t)\,d^3v_1$. Boltzmann writes $d\omega$ and $d\omega_1$ for the two elements.[^314-4]

One further premise is stated before any collision is counted. If the distribution of velocities is on the average the same at all places at the start, it stays so. The page gives the mirror image of the gas in the wall as a reason why the wall disturbs nothing, and then says of the persistence: “Wir nehmen dies an” (“We assume this”, this book's translation). The gas is uniform in space by assumption.[^314-5]

Take now one molecule of the first kind with velocity $\mathbf v$ and ask how many molecules of the second kind, with velocity near $\mathbf v_1$, it strikes in the time $dt$. Let $\mathbf g=\mathbf v-\mathbf v_1$ be the relative velocity, $g$ its magnitude, $\mathbf e$ the unit vector from the center of the first molecule to the center of the second at contact, $\vartheta$ the angle between $\mathbf g$ and $\mathbf e$, and $d\lambda$ the element of solid angle of $\mathbf e$. A contact with $\mathbf e$ in $d\lambda$ happens in $dt$ if the center of the partner lies in a slanted cylinder of base $\sigma^2d\lambda$ and height $g\cos\vartheta\,dt$, with $\cos\vartheta>0$. All molecules of the first kind with velocity in $d^3v$, in a unit of volume, sweep together the volume

$$\Phi=f\,d^3v\;\sigma^2g\cos\vartheta\,d\lambda\,dt .\tag{31.181}$$

The number of collisions equals the number of centers of the second kind that lie in this volume at the start of $dt$. Up to this point the argument is geometry.

#### 2. “A special assumption”

<figure id="fig31-13" class="fig gallery">
<a href="img/gastheorie-1896-p21.jpg"><img src="img/gastheorie-1896-p21.jpg" alt="Page 21 of the same volume: the definition of a molecular-disordered state, and the passage to disorder as very probable." width="1183" height="1900"></a>
<figcaption><strong>Fig. 31.13.</strong> Page 21 of the same volume: the definition of a molecular-disordered state, and the passage to disorder as very probable. <a href="https://archive.org/details/vorlesungenber01bolt">archive.org vorlesungenber01bolt, leaf 33</a></figcaption>
</figure>

The next line of the book sets that number equal to the volume times the mean density, $\Phi\,F\,d^3v_1$. It is formula 17. The sentence after it reads: “In dieser Formel liegt, wie namentlich Burbury klar hervorhebt, eine besondere Annahme.” (“In this formula there lies, as Burbury in particular clearly brings out, a special assumption”, this book's translation.) The footnote cites Burbury's letter of 22 November 1894 and then, “schon” (already), a paper of Boltzmann's own of June 1878.[^314-6]

The mean density is a statement about the whole vessel. The cylinders are special places: each lies just ahead of a molecule of the first kind, on the side toward which that molecule moves relative to its partners. Nothing in mechanics requires those places to hold partners as densely as the vessel does on the average. Boltzmann separates two ways in which a gas can be ordered. A distribution is *molar-geordnet* (molar-ordered) if a finite part of the gas behaves differently from another, as when the density is greater in one half of the vessel. The uniformity assumed above excludes this. But groups of neighbors can still show regularities while the gas as a whole shows none; the book calls such a distribution *molekular-geordnet* (molecular-ordered). It gives two examples. In one, each molecule flies head-on toward its nearest neighbor. In the other, each molecule slower than a certain limit has ten conspicuously slow molecules as its immediate neighbors. If such groups are spread evenly over the vessel, the count of molecules in any finite region is right and formula 17 is wrong.[^314-7]

The positive term is then defined through the formula itself: “Die Gültigkeit der Formel 17 und der beiden analogen für die Zusammenstösse der Moleküle $m$ untereinander, sowie der Moleküle $m_1$ untereinander kann daher als Definition des Ausdruckes betrachtet werden: die Zustandsvertheilung ist molekular-ungeordnet.” (“The validity of formula 17 and of the two analogous ones for the collisions of the molecules $m$ among themselves and of the molecules $m_1$ among themselves can therefore be regarded as the definition of the expression: the distribution of states is molecular-disordered”, this book's translation.)[^314-8]

This definition names the hypothesis; it does not prove it. In a disordered state formula 17 holds because that is what the word means. So the proof cannot be read as deriving the count of collisions from anything. In the symbols of this chapter, a molecular-disordered state is one in which the number of collisions of each kind is given by (31.61): the product of two densities and the volume swept.

Two further statements stand around the definition, and they are of different strength. The first concerns the passage from order to disorder. When the mean free path is long against the distance between neighbors, a molecule soon has other neighbors than before, and a molecular-ordered but molar-disordered distribution will “höchst wahrscheinlich” (very probably) pass in a short time into a disordered one. That is a claim of high probability, given with a reason and without proof.[^314-9] The second concerns persistence, and here Boltzmann claims no probability. A chosen grouping of the molecules can produce long-lasting regularities, or a nearly disordered state that becomes ordered later. “Denn man kann nicht beweisen, dass die Vertheilung auch immer molekular ungeordnet bleiben wird” (“For one cannot prove that the distribution will also always remain molecular-disordered”, this book's translation). The case given is the reversal: if Maxwell's state has arisen from another, the exact reversal of its velocities leads back to that other one.[^314-10] So the book makes an assumption: “Wir wollen nun ausdrücklich die Annahme machen, dass die Bewegung molar- und molekular-ungeordnet ist und auch in aller Folgezeit bleibt.” (“We now expressly make the assumption that the motion is molar- and molecular-disordered and also remains so for all following time”, this book's translation.)[^314-11]

The assumption is wider than the one theorem. Without it, Boltzmann writes, no theorem of gas theory can be proved at all, because no one can compute the positions of all molecules as an astronomer computes the planets; the calculations of viscosity and heat conduction make it, and so does the proof that Maxwell's law, once established, persists. The book also records when the point came to light: that it must be stated for the proof to be exact was noticed first in the discussion of the minimum theorem. Kirchhoff, it adds, puts the same assumption into the definition of probability (the proof of §31.2).[^314-12] The word “molecular-disordered” was already in print in the reply to Planck of the same year.[^314-13]

#### 3. The proof in the form given by Lorentz

With the assumption made, the direct collisions of unlike molecules number, for each unit of volume,

$$\begin{gathered}d\nu=fF_1\,dK\,dt,\\dK=\sigma^2g\cos\vartheta\,d\lambda\,d^3v\,d^3v_1 .\end{gathered}\tag{31.182}$$

Here $f=f(\mathbf v,t)$ and $F_1=F(\mathbf v_1,t)$, and $dK$ is an abbreviation of this book. **This is the first place where molecular disorder enters** (the book's formula 18).

Momentum and energy give the velocities after the impact:

$$\begin{gathered}\mathbf v'=\mathbf v-\frac{2m_1}{m+m_1}(\mathbf g\cdot\mathbf e)\,\mathbf e,\\
\mathbf v_1'=\mathbf v_1+\frac{2m}{m+m_1}(\mathbf g\cdot\mathbf e)\,\mathbf e .\end{gathered}\tag{31.183}$$

Subtracting, $\mathbf g'=\mathbf g-2(\mathbf g\cdot\mathbf e)\mathbf e$. So $g'=g$, and $\mathbf g'\cdot(-\mathbf e)=\mathbf g\cdot\mathbf e$. A pair that comes in with velocities $\mathbf v',\mathbf v_1'$ and line of centers $-\mathbf e$ therefore leaves with $\mathbf v,\mathbf v_1$, at the same $g\cos\vartheta$. This is the inverse collision. The map (31.183) from $(\mathbf v,\mathbf v_1)$ to $(\mathbf v',\mathbf v_1')$ is linear, and applied a second time with $\mathbf g'$ and $-\mathbf e$ it gives back $(\mathbf v,\mathbf v_1)$. A linear map whose square is the identity has a determinant of magnitude 1. Hence $d^3v'\,d^3v_1'=d^3v\,d^3v_1$, for unequal masses too. Boltzmann obtains the same equation from the symmetry of the collision figure and cites computations of the determinant.[^314-14]

The inverse collisions are counted by the same rule, now applied to the pairs with velocities $\mathbf v',\mathbf v_1'$:

$$d\nu'=f'F_1'\,dK\,dt .\tag{31.184}$$

**This is the second place where molecular disorder enters** (the book's formulas 22 and 23). It is a new use: the pairs counted here are other pairs, those about to make the inverse collision. Since the assumption holds at all times, both counts are available at every $t$.[^314-15]

Each direct collision removes a molecule from $f$ near $\mathbf v$; each inverse collision puts one there. With the like molecules treated in the same way, $\partial f/\partial t$ is the integral of $(f'F_1'-fF_1)$ over the unlike partners plus that of $(f'f_1'-ff_1)$ over the like ones, and $\partial F/\partial t$ is built in the same way.[^314-16] Now define, with $\ln$ the natural logarithm (Boltzmann writes $l$),

$$H=\int f\ln f\,d^3v+\int F\ln F\,d^3v .\tag{31.185}$$

The letter replaces the $E$ of 1872. The earliest use of $H$ that this book found is in E. P. Culverwell's letter to *Nature* of 25 October 1894; no print that introduces the letter was found, and the pages of the book of 1896 read here do not explain it.[^314-17]

The derivative of $f\ln f$ is $(\ln f+1)\,\partial f/\partial t$. The terms with the 1 add up to the rate of change of the number of molecules in a unit of volume, which is zero because the volume is fixed and the gas stays uniform. What remains can be read collision by collision. A direct collision of unlike molecules takes one molecule out of each of the velocities $\mathbf v,\mathbf v_1$ and puts one into each of $\mathbf v',\mathbf v_1'$, and so changes $H$ by $\ln f'+\ln F_1'-\ln f-\ln F_1$. Multiply by the number (31.182) and integrate; call the result the unlike part $(dH/dt)_1$:

$$\Bigl(\frac{dH}{dt}\Bigr)_1=\int\bigl[\ln(f'F_1')-\ln(fF_1)\bigr]\,fF_1\,dK .\tag{31.186}$$

Every collision is also the inverse of one. Counted in that way, with the number (31.184), each event has the opposite change:

$$\Bigl(\frac{dH}{dt}\Bigr)_1=\int\bigl[\ln(fF_1)-\ln(f'F_1')\bigr]\,f'F_1'\,dK .\tag{31.187}$$

The two expressions are equal, so $(dH/dt)_1$ is also their mean. In the mean the two integrands combine into a product of two differences, with the factor **½** of the first line below. For two like molecules the same steps apply, but an integral over all $\mathbf v$ and $\mathbf v_1$ now meets each collision twice, once with either molecule called the first. One more halving gives **¼**. The result is formula 33 of the book:[^314-18]

$$\begin{aligned}
\frac{dH}{dt}={}&-\frac12\int\bigl[\ln(f'F_1')-\ln(fF_1)\bigr]\\&\qquad\times(f'F_1'-fF_1)\,dK\\
&-\frac14\int\bigl[\ln(f'f_1')-\ln(ff_1)\bigr]\\&\qquad\times(f'f_1'-ff_1)\,dK_s\\
&-\frac14\int\bigl[\ln(F'F_1')-\ln(FF_1)\bigr]\\&\qquad\times(F'F_1'-FF_1)\,dK_{s_1}\ \le\ 0 .
\end{aligned}\tag{31.188}$$

Here $dK_s$ and $dK_{s_1}$ are $dK$ with $\sigma$ replaced by $s$ and by $s_1$. The logarithm increases with its argument, so the two factors in each integrand have the same sign, and $g\cos\vartheta$ is not negative. Hence $H$ cannot rise. It is constant at an instant only if the integrands vanish, which for continuous $f$ and $F$ means that $ff_1=f'f_1'$, $FF_1=F'F_1'$ and $fF_1=f'F_1'$ for all collisions.

The premises of this argument are: hard elastic spheres; no external force; smooth elastic walls; a uniform state that stays uniform; molecular disorder at the start and at all later times; $f>0$ and $F>0$, so that the logarithms exist; and integrals that converge, so that they may be rearranged. The last two are added by this book. Boltzmann states the statistical premise at the end of his proof: “Die einzige hierbei gemachte Voraussetzung ist die, dass die Geschwindigkeitsvertheilung zu Anfang molekular ungeordnet war und es auch blieb.” (“The only presupposition made here is that the distribution of velocities was molecular-disordered at the start and also remained so”, this book's translation.) As this book reads it, “the only” refers to what is assumed about probability, since the mechanical premises of the list stand on earlier pages.[^314-19]

The book does not claim this form of the proof as new. Boltzmann writes that the proof has what seems a relation of some interest to the entropy principle, and that for this reason it is given in the form that H. A. Lorentz gave it. The page names no publication of Lorentz's.[^314-20] A paper of Lorentz's, sent to the Vienna Academy on 20 January 1887, proves for one monatomic gas, with the product form for the number of collisions, that $\int f\ln f\,d^3v$, which the paper calls $E$, can only decrease. It counts the direct and the inverse collisions and gives each collision the factor ¼. That the page of 1896 means this paper is an inference of this book.[^314-21]

The paper of 1887 was also a criticism. Its first part disputes a premise that Boltzmann had used for molecules of several atoms, that every collision has an inverse. Lorentz had sent the manuscript to Boltzmann before it was printed, and reports in it that Boltzmann answered by letter with new proofs, which Lorentz judged free of objection.[^314-21] What the form does is visible against 1872. There the sum of four equal expressions for $dE/dt$ was formed in an integral over energies (24.307). Here the change is attached to the single collision, and the inverse collision stands beside it as a second count of the same events. The decrease is the same as that of (24.307)–(24.316), and the proof of 1872 is not repeated here. To see that $E$ and $H$ are the same quantity, note that 1872 used the number of molecules $f_x\,dx$ with kinetic energy $x=\tfrac12mv^2$ in $dx$, and $E=\int f_x[\ln(f_x/\sqrt x)-1]\,dx$. For a distribution that depends on the speed only, $f_x\,dx=4\pi v^2f\,dv$ and $dx=mv\,dv$, so that $f_x=4\pi vf/m$ and $f_x/\sqrt x=4\pi\sqrt2\,f/m^{3/2}$. Therefore

$$E=H+n\Bigl[\ln\frac{4\pi\sqrt2}{m^{3/2}}-1\Bigr],\tag{31.189}$$

with $n=\int f\,d^3v$. For fixed $n$ the two differ by a constant.[^314-22] The inequality of 1896 is that of 1872. The addition is the statement of the assumption at the two counts where it is used.

#### 4. A modern proof, with its conditions

Boltzmann's footnote gives a second proof, shorter and “more analytical”, which differentiates $H$ under the integral sign. The footnote remarks that it seems to depend on mathematical conditions, “der Erlaubtheit der Differentiation unter dem Integralzeichen u. s. w.” (“the permissibility of differentiation under the integral sign, and so on”, this book's translation), and holds that these affect the force of the proof and not the truth of a theorem that concerns very large and not infinite numbers.[^314-23] The modern proof, given here for one kind of molecule, states such conditions. It is not in the source.

**The equation.** With one kind of molecule of diameter $\sigma$, the two counts give

$$\frac{\partial f}{\partial t}=\int(f'f_1'-ff_1)\,\sigma^2g\cos\vartheta\,d\lambda\,d^3v_1 ,\tag{31.190}$$

with $d\lambda$ taken over the directions for which $\mathbf g\cdot\mathbf e>0$. Molecular disorder, uniformity and the absence of forces are all used in writing this equation, and molecular disorder is used nowhere after it. Everything that follows is a statement about solutions of (31.190). It is not yet a statement about $N$ spheres.

**Conditions.** (i) $f(\mathbf v,t)$ solves (31.190), is positive, and has a continuous gradient in $\mathbf v$. (ii) The integral

$$H=\int f\ln f\,d^3v\tag{31.191}$$

is finite, as are the integrals of $f$ and of $fv^2$. (iii) The integrals below converge absolutely, and $d/dt$ may pass under the integral. A sufficient condition for (ii) and (iii) on a time interval is that $f$ lie between two Gaussians, $c_1e^{-\alpha v^2}\le f\le c_2e^{-\beta v^2}$ with positive constants, and that $|\partial f/\partial t|$ be at most a polynomial in $v$ times $e^{-\beta v^2}$. Then $|\ln f|$ grows at most like $v^2$, and because $v'^2+v_1'^2=v^2+v_1^2$, the product $f'f_1'$ falls off in $\mathbf v$ and $\mathbf v_1$ as fast as $ff_1$ does. The condition is not claimed to be necessary.

**A weak form.** Let $\varphi(\mathbf v)$ be a continuous function that grows at most like $v^2$, and write $Q$ for the right side of (31.190) and $dK$ for $\sigma^2g\cos\vartheta\,d\lambda\,d^3v\,d^3v_1$. Then

$$\int\varphi\,Q\,d^3v=\int\varphi\,(f'f_1'-ff_1)\,dK .$$

Exchange the names of the two molecules, $\mathbf v\leftrightarrow\mathbf v_1$ together with $\mathbf e\to-\mathbf e$. Then $\mathbf g$ changes sign, $\mathbf g\cdot\mathbf e$ does not, and $\mathbf v'\leftrightarrow\mathbf v_1'$. So $\varphi$ may be replaced by $\varphi_1$. Next change variables from $(\mathbf v,\mathbf v_1,\mathbf e)$ to $(\mathbf v',\mathbf v_1',-\mathbf e)$. By subsection 3 above this leaves $dK$ unchanged, and it reverses the sign of $f'f_1'-ff_1$. So $\varphi$ may be replaced by $-\varphi'$, and likewise by $-\varphi_1'$. The mean of the four forms is

$$\begin{aligned}\int\varphi\,Q\,d^3v={}&\frac14\int(f'f_1'-ff_1)\\&\times(\varphi+\varphi_1-\varphi'-\varphi_1')\,dK .\end{aligned}\tag{31.192}$$

**The theorem.** With $\varphi=1$ the last bracket is zero, so the number of molecules is constant. Then $dH/dt=\int(\ln f+1)\,Q\,d^3v=\int Q\ln f\,d^3v$. Put $\varphi=\ln f$ into (31.192):

$$\begin{aligned}\frac{dH}{dt}={}&-\frac14\int(f'f_1'-ff_1)\,\ln\frac{f'f_1'}{ff_1}\\&\times\sigma^2g\cos\vartheta\,d\lambda\,d^3v\,d^3v_1\ \le\ 0 .\end{aligned}\tag{31.193}$$

The sign rests on one inequality. For positive $x,y$, $(x-y)(\ln x-\ln y)\ge0$, with equality only for $x=y$, because $(t-1)\ln t$ has the second derivative $(t+1)/t^2>0$ and its minimum, zero, at $t=1$. Since $f$ is continuous and positive, $dH/dt=0$ only if $f'f_1'=ff_1$ for every pair of velocities and every line of centers.

#### 5. Which states are steady

The equality says that $\varphi=\ln f$ satisfies $\varphi+\varphi_1=\varphi'+\varphi_1'$ in every collision. Boltzmann postpones the solution of these equations; §7 of the book assumes without proof that neither the shape of the vessel nor any other circumstance affects the distribution, so that $f$ and $F$ depend on the speed alone, reaches Maxwell's law from there, and refers the general proof to §18.[^314-24] Chapter 24 solved the case of a function of the speed alone (24.313). The general statement is this.

**Theorem.** Let the molecules have equal mass, let the velocity space have at least two dimensions, and let every direction of $\mathbf g'$ occur. If $\varphi$ has a continuous gradient and $\varphi+\varphi_1=\varphi'+\varphi_1'$ in every collision, then

$$\varphi(\mathbf v)=a+\mathbf b\cdot\mathbf v+c\,v^2\tag{31.194}$$

with constants $a$, $\mathbf b$, $c$.

**Proof** (this book's). Put $\mathbf V=\tfrac12(\mathbf v+\mathbf v_1)$. For equal masses (31.183) keeps $\mathbf V$ and reflects $\mathbf g$, so $\mathbf v'=\mathbf V+\tfrac12\mathbf g'$ and $\mathbf v_1'=\mathbf V-\tfrac12\mathbf g'$ with $g'=g$. Hard spheres give every direction of $\mathbf g'$: $\mathbf g'$ is the mirror image of $\mathbf g$ in the plane normal to $\mathbf e$, and as $\mathbf e$ runs over its hemisphere this image runs over the whole sphere, apart from the grazing direction, which continuity supplies. So $\varphi(\mathbf V+\tfrac12\mathbf g)+\varphi(\mathbf V-\tfrac12\mathbf g)$, at fixed $\mathbf V$, takes one value on each sphere $|\mathbf g|=$ const. Its gradient with respect to $\mathbf g$ is therefore radial:

$$\nabla\varphi(\mathbf v)-\nabla\varphi(\mathbf v_1)=\kappa\,(\mathbf v-\mathbf v_1),\tag{31.195}$$

where the number $\kappa$ may at first depend on the pair. Let $\mathbf D(\mathbf v)=\nabla\varphi(\mathbf v)-\nabla\varphi(\mathbf 0)$. The choice $\mathbf v_1=\mathbf 0$ gives $\mathbf D(\mathbf v)=\mu(\mathbf v)\,\mathbf v$ for a number $\mu(\mathbf v)$, for every $\mathbf v\ne\mathbf 0$. Now take two linearly independent velocities $\mathbf v,\mathbf w$. Equation (31.195) reads $\mu(\mathbf v)\mathbf v-\mu(\mathbf w)\mathbf w=\kappa(\mathbf v-\mathbf w)$, or $(\mu(\mathbf v)-\kappa)\mathbf v=(\mu(\mathbf w)-\kappa)\mathbf w$. Independence forces both coefficients to vanish, so $\mu(\mathbf v)=\mu(\mathbf w)$. Two velocities on one line through the origin are each independent of a third one off that line, which exists because the space has at least two dimensions. So $\mu$ is one constant, $2c$, and $\nabla\varphi=\mathbf b+2c\,\mathbf v$. Integration gives (31.194). $\square$

The premise on the dimension cannot be dropped. On a line, equal masses in an elastic collision exchange their velocities, so $\varphi+\varphi_1$ is unchanged for every function $\varphi$ whatever.

With $\varphi=\ln f$, the theorem gives $f=\exp(a+\mathbf b\cdot\mathbf v+c\,v^2)$. A finite number of molecules requires $c<0$, and completing the square gives Maxwell's law about a mean velocity. So the only states of the class (i) to (iii) in which $H$ stops falling are Maxwell's, and each of them is steady, since $f'f_1'-ff_1$ vanishes identically. For two kinds of unlike mass the statement that both gases then have one mean velocity and one temperature needs the mass-weighted form of the theorem, which is not proved here.

#### 6. A floor, and what a floor does not give

Let $M$ be the Maxwell law that has the same number of molecules, the same total momentum and the same total kinetic energy as $f$. It exists under the conditions above, and $\ln M$ is a combination of $1$, $\mathbf v$ and $v^2$. Hence $\int f\ln M\,d^3v=\int M\ln M\,d^3v$, and

$$\begin{aligned}H(f)-H(M)&=\int f\ln\frac{f}{M}\,d^3v\\&=\int\Bigl(f\ln\frac{f}{M}-f+M\Bigr)d^3v\ \ge\ 0,\end{aligned}\tag{31.196}$$

because $\int f=\int M$ and $x\ln x-x+1\ge0$ for $x>0$. The minimum of $H$ at given number, momentum and energy is therefore taken by $M$ and by no other continuous $f$. Equation (31.192), with $\varphi$ a component of $\mathbf v$ or with $\varphi=v^2$, gives zero, because collisions conserve momentum and kinetic energy. So $M$ is the same at all times. An example: two streams of equal strength with velocities $\pm2s$ along one axis, each with the Gaussian spread $s$ in every direction. The Maxwell law with the same number and energy has the spread $\sqrt{7/3}\,s$ in every direction, and its $H$ is lower by $0.638$ for each molecule.[^314-25]

The book concludes from the decrease that the distribution “nothwendig immer mehr der Maxwell'schen nähern muss” (“must necessarily come ever closer to Maxwell's”, this book's translation). This is the gap in the argument. A quantity that falls and is bounded below tends to a limit, but the limit need not be the bound. The function $H(M)+\delta+e^{-t}$, with a constant $\delta>0$, falls forever and stays at least $\delta$ above $H(M)$. To exclude this behavior for (31.190) a further argument is needed. It would be sufficient to show that $dH/dt$ cannot come close to zero while $f$ stays away from Maxwell's law. The pages of §§5 and 6 of the book do not give it, and it is not given here. Problem 31.4 treats a gas of four velocities in which the approach can be proved by solving the equations.[^314-26]

#### 7. $H$, probability and entropy

What is $H$? §6 of the book divides the space of velocities into equal small cells and counts the ways of placing the molecules that give one set of cell numbers. That count is the subject of §§28.4–28.6. With Stirling's formula the logarithm of the count is, apart from constants, minus the sum that becomes $\int f\ln f\,d^3v$. So, Boltzmann says, the theorem of §5 states nothing else than that collisions bring the distribution ever closer to the most probable one, “sobald der Zustand molekular ungeordnet ist, also die Wahrscheinlichkeitsrechnung Platz greift” (“as soon as the state is molecular-disordered, that is, the calculus of probability applies”, this book's translation). For the full argument the book refers to the paper of October 1877. The statement about the approach carries the same condition as the proof.[^314-27]

The link with heat is made in §8 of the book for one gas of smooth spheres. In the steady state $f=a\,e^{-hmv^2}$, and Boltzmann finds, apart from a constant, $H=n\ln(\rho T^{-3/2})$, where $\rho$ is the mass density and $n$ the number of molecules in a unit of volume.[^314-28] The steps are short. The integral $\int f\ln f\,d^3v$ is $n\ln a-hm\int v^2f\,d^3v=n(\ln a-\tfrac32)$, since the mean of $v^2$ is $3/(2hm)$. The mean kinetic energy $\tfrac32k_{\rm B}T$ gives $hm=m/(2k_{\rm B}T)$, and normalization gives $a=n\,(hm/\pi)^{3/2}$. Hence $H=n\ln(nT^{-3/2})+{\rm const}\cdot n$. With $N=nV$ molecules in the volume $V$,

$$S=-k_{\rm B}VH+{\rm const},\tag{31.197}$$

since $-k_{\rm B}VH=Nk_{\rm B}\ln(VT^{3/2})+$ terms that depend on $N$ alone, and these have the derivatives $\tfrac32Nk_{\rm B}/T$ in $T$ and $Nk_{\rm B}/V$ in $V$ of the entropy of a monatomic ideal gas. The premises are: a monatomic ideal gas, equilibrium, and a fixed number of molecules. The relation of 1872 between $E^*$ and the entropy (24.321) is the same one.[^314-29]

Chapter 18 defines the entropy of equilibrium states. The book says that the entropy principle has in one respect been generalized, “indem wir auch die Entropie eines nicht im stationären Zustande befindlichen Gases zu definiren vermögen” (“in that we are able to define also the entropy of a gas that is not in the steady state”, this book's translation).[^314-30] The conclusion of §8 is one sentence: “Der zweite Hauptsatz erweist sich sonach als ein Wahrscheinlichkeitssatz.” (“The second law thus proves to be a theorem of probability”, this book's translation.) Its limits follow in the next sentence. So far it has been shown only “in einem ganz speciellen Falle” (“in a quite special case”), and the proof for several gases of any volume is only indicated.[^314-31] The same page draws an inference from experience back to the hypothesis. That entropy in nature strives to a maximum proves, it says, that the molecules of real gases interact according to the laws of probability, “oder wenigstens, dass sich die wirklichen Gase stets wie die von uns fingirten molekular ungeordneten Gase verhalten” (“or at least that real gases always behave like the molecular-disordered gases that we have imagined”, this book's translation).[^314-32] The inference runs from the second law to the assumption. It cannot then serve as a proof of the second law from mechanics, and the page does not offer it as one.

#### 8. The reversed gas

<figure id="fig31-14" class="fig drawn">
<a href="fig/reversed-gas.svg"><img src="fig/reversed-gas.svg" alt="H against time. It falls until the velocities are reversed, climbs back to its starting value and falls again. A run with slightly turned velocities stays low." width="600" height="600"></a>
<figcaption><strong>Fig. 31.14.</strong> Modern reconstruction, this book’s computation with 400 disks in a square, not Boltzmann’s spheres. H is taken over rings in the velocity plane. All velocities are reversed at t = 0.2. The values return to the start at t = 0.4 and then fall again. When each reversed velocity is also turned by a random angle of about 0.01 rad, the value at t = 0.4 stays low. </figcaption>
</figure>

The remark that tests the assumption is Loschmidt's, and the book calls it one made long ago.[^314-33] Boltzmann's version puts a gas in perfectly smooth elastic walls, starts it in an improbable but molecular-disordered state, for instance with every molecule at the same speed $c$, waits until the distribution is nearly Maxwell's, and then reverses every velocity. The gas runs back through its states, and $H$ rises. “Es widerspricht dies keineswegs dem im § 5 bewiesenen; denn die dort gemachte Annahme, dass die Zustandsvertheilung eine molekular ungeordnete sei, ist hier nicht erfüllt” (“This in no way contradicts what was proved in § 5; for the assumption made there, that the distribution of states is molecular-disordered, is not satisfied here”, this book's translation).[^314-34]

The book shows what the order consists of. After each molecule has collided once on the average, many have a new speed $\gamma$. Apart from the few that have collided more often, each of these got it in a collision whose other partner left with $\sqrt{2c^2-\gamma^2}$, as conservation of energy requires for equal masses. In the reversed gas, therefore, almost every molecule of speed $\gamma$ is about to meet precisely a partner of speed $\sqrt{2c^2-\gamma^2}$. That is a regularity of pairs, invisible in $f$.[^314-35] The example (28.132) shows the same loss for one pair of balls.

The equation (31.190) cannot produce the return. The collision rule commutes with $\mathbf v\to-\mathbf v$, so if $f(\mathbf v,t)$ solves (31.190), then $f(-\mathbf v,t)$ solves it too. Start the equation from the reversed distribution $f(-\mathbf v,t_1)$. A solution with that start is $f(-\mathbf v,t_1+s)$, and where the solution is unique it is the only one. Its $H$ is $H(t_1+s)$, which does not rise. In Boltzmann's case the reversed gas has the same distribution at $s=0$ and a rising $H$. So the two part at once, and the premise that failed is the one used to write (31.190).

Mechanics can be run to see this. The following computation is this book's and uses disks in a plane, not Boltzmann's spheres. It puts 400 disks of radius $0.0063$ in a square of side 1 with elastic walls, all with speed 1 and random directions, and follows every collision. To give $H$ a finite value the velocity plane is divided into rings of equal area, $2/9$ wide in $v^2$, and the quantity recorded is $H_{\rm d}=\sum_kp_k\ln p_k$, where $p_k$ is the fraction of disks in ring $k$. It is $0$ at the start, when all disks are in one ring. For Maxwell's law in the plane with mean $v^2$ equal to 1 the same sum is $-2.506$. At the time $t_1=0.20$, after $2.50$ collisions per disk, every velocity is reversed.[^314-36]

| Time | $H_{\rm d}$ |
|---|---|
| $0$ | $0$ |
| $0.05$ | $-1.367$ |
| $0.10$ | $-1.947$ |
| $0.15$ | $-2.257$ |
| $0.20$ | $-2.357$ |
| $0.25$ | $-2.257$ |
| $0.30$ | $-1.947$ |
| $0.35$ | $-1.367$ |
| $0.40$ | $0.000$ |
| $0.45$ | $-1.357$ |
| $0.60$ | $-2.372$ |

At $t=0.40$ every disk is back at its starting place with its velocity reversed; the largest error in a velocity component is $3\cdot10^{-9}$, from the arithmetic of the computer. Then $H_{\rm d}$ falls a second time. In a second run the velocities at $t_1$ are reversed and each is also turned by a random angle of about $0.01$ rad. After a further $0.20$ the value is $-2.410$ instead of $0$: the return does not occur.[^314-36]

Boltzmann adds two limits on what the reversal proves. An increase of $H$ does not contradict the laws of probability, from which follows “nur die Unwahrscheinlichkeit, nicht die Unmöglichkeit einer Zunahme von $H$” (“only the improbability, not the impossibility of an increase of $H$”, this book's translation). And it would be a fallacy to conclude, from the fact that each falling motion has a rising partner, that both are equally probable. Let $H$ fall from $t_0$ to $t_1$. Reversing the velocities of the time $t_0$ does not give a motion on which $H$ must rise; it would probably fall again. Only the velocities of the time $t_1$, reversed, give a rise, and after it probably a fall. The fall of $H_{\rm d}$ from $t=0.40$ to $t=0.60$ in the table is an instance of the last step.[^314-37]

The summary in the book speaks of motions, not of the equation. Motions in which $H$ stays near its minimum are by far the most probable; “weiss man aber, dass $H$ zu einer bestimmten Zeit einen viel grösseren Werth hat, so wird es höchst wahrscheinlich abnehmen” (“but if one knows that $H$ has a much greater value at a certain time, it will very probably decrease”, this book's translation).[^314-38] Three sentences of the book must be kept apart. Order very probably passes into disorder (p. 21). Disorder persists, by assumption (p. 23). A large value of $H$ very probably decreases (p. 44). The first and the third are supported by reasons about probability and not proved; the second is what the proof of §5 of the book uses. In the pages that follow, Boltzmann also answers Planck's use of reversal to fix the steady state (§31.2).[^314-39]

### Consequence

The book of 1896 contains a theorem and states the assumption on which it rests. For solutions of the equation (31.190), and of its two-gas form, $H$ does not rise. For hard spheres in a uniform state without forces the equation follows from the count of collisions, and the count follows from molecular disorder, which is assumed at every time. Mechanics does not give it: a reversed gas obeys the same equations of motion and can violate the count. For one particular gas of $N$ spheres the theorem applies only so far as a smooth $f$ describes its counts and the assumption holds for that gas at all times; the pages read give no condition on the initial positions and velocities that would ensure this. A modern theorem, which this book does not prove, supplies such a condition for a short time. O. E. Lanford stated it in this form in 1976. It concerns hard spheres of diameter $d$ and a family of probability distributions over their positions and velocities, in the limit in which the number $n$ of spheres grows, $d$ tends to zero and $nd^2$ tends to a finite limit that is not zero. Assume that the initial density of one sphere tends to a continuous $f_0$; that the initial joint densities of any $j$ spheres are bounded by a constant times those of one equilibrium state without interaction; and that they tend to the products $f_0(x_1)\cdots f_0(x_j)$, uniformly on bounded sets in which no two of the positions coincide, where $x$ stands for a position and a velocity. Then, up to one fifth of a mean free time of that equilibrium state, the densities in the limit are given by the solution, starting at $f_0$, of the equation of this section with a term added for the motion from place to place. For a uniform gas that equation is (31.190).[^314-40] The theorem speaks of probability distributions and a limit, not of one given gas. It does not cover later times, and so it says nothing about the approach to Maxwell's law.

Boltzmann had judged gas theory out of fashion in Germany. To that public the book offers a statement with its limits. The second law, shown so far for a monatomic gas, is a theorem of probability, and the probability enters through one hypothesis about pairs about to collide. A reader who holds that the second law admits no exception cannot take the gas of spheres as a complete picture of nature, because that gas has the reversed motions. Section 31.5 turns to those who wished to do without the molecules.

## 31.5 Lübeck, September 1895. Energy without atoms

### Situation

<figure id="fig31-15" class="fig gallery">
<a href="img/luebeck-meyers-map-1890.jpg"><img src="img/luebeck-meyers-map-1890.jpg" alt="Plan of Lübeck in Meyers Konversations-Lexikon, 1890. It shows the town, not the halls of the meeting." width="1536" height="1231"></a>
<figcaption><strong>Fig. 31.15.</strong> Plan of Lübeck in <em>Meyers Konversations-Lexikon</em>, 1890. It shows the town, not the halls of the meeting. <a href="https://commons.wikimedia.org/wiki/File:Lübeck_MKL_Bd._10_1890_(128444154).jpg">Commons, File:Lübeck MKL Bd. 10 1890 (128444154).jpg</a></figcaption>
</figure>

In the month of the preface of §31.4, the Society of German Scientists and Physicians met in Lübeck, from 16 to 21 September 1895. The daily sheet of the meeting announced among the talks one “Ueber Energie” (On energy) by Professor Georg Helm of Dresden. A public lecture by Wilhelm Ostwald of Leipzig followed later in the week.[^315-1]

Both speakers belonged to a school that called itself energetics. Boltzmann described it that autumn in one sentence. Some researchers had believed that they could do without the complications of theoretical physics and state its laws in a simpler form, and, “Da sie schliesslich zur Consequenz gelangten, dass die Energie das eigentlich Existirende sei, nannten sie sich Energetiker” (“Since they finally arrived at the conclusion that energy is what really exists, they called themselves energeticists”, this book's translation).[^315-2] The name was older. Max Planck traced it to a paper that the physicist W. J. M. Rankine published in 1853.[^315-3]

The school matters to the question of this chapter because it offered a way around it. If the laws of heat are statements about quantities of energy and their changes, then they need no molecules. No collisions have to be counted, no assumption about disorder has to be made, and the conflict between reversible equations and one-way processes does not arise from inside the theory. The price is that the direction of natural processes must then be put in as a law of its own, or obtained from the energy law in some other way.

Boltzmann and Ostwald were not strangers to each other. Ostwald wrote in 1896 that in 1892 Boltzmann had invited him to prepare a sketch of energetics for the catalog of an exhibition of mathematical instruments in Munich. Boltzmann wrote in November 1895 that he hoped to count the scholars whom he was about to criticize among his best friends.[^315-4] Planck belonged to neither camp. The Halle lecture of §31.1 had dwelt on the difficulties of kinetic gas theory, and the paper of December 1895 was directed against energetics.

The section asks whether the laws of heat can be had from energy alone, with no molecules and no direction in time put in. It reports the meeting and the two printed attacks that followed it, and then tests four statements with proofs: that volume has its own energy, that mechanics cannot account for one-way processes, that the energy law yields the equations of motion, and that Helm's inequality holds.


<figure id="fig31-16" class="fig gallery">
<a href="img/ostwald-1903.jpg"><img src="img/ostwald-1903.jpg" alt="Wilhelm Ostwald at a desk, with his signature: the portrait printed with volume 46 of the Zeitschrift für physikalische Chemie, 1903, eight years after Lübeck. No photographer is named." width="1163" height="1900"></a>
<figcaption><strong>Fig. 31.16.</strong> Wilhelm Ostwald at a desk, with his signature: the portrait printed with volume 46 of the <em>Zeitschrift für physikalische Chemie</em>, 1903, eight years after Lübeck. No photographer is named. <a href="https://commons.wikimedia.org/wiki/File:Wilhelm_Ostwald_01.jpg">Commons, File:Wilhelm Ostwald 01.jpg</a></figcaption>
</figure>
### Work

#### 1. Three days in a gymnasium

<figure id="fig31-17" class="fig gallery">
<a href="img/tageblatt-1895-p105.jpg"><img src="img/tageblatt-1895-p105.jpg" alt="Page 105 of the daily paper of the Lübeck meeting, 1895: Helm’s talk on energy on Tuesday 17 September, and the continuation of the discussion." width="1459" height="1900"></a>
<figcaption><strong>Fig. 31.17.</strong> Page 105 of the daily paper of the Lübeck meeting, 1895: Helm’s talk on energy on Tuesday 17 September, and the continuation of the discussion. <a href="https://epub.ub.uni-muenchen.de/11458/">LMU Munich, epub 11458, PDF page 53, right half</a></figcaption>
</figure>

The order of the days can be read from the daily sheet. On Tuesday 17 September, from nine o'clock, the sections for mathematics, physics and chemistry met together in the large gymnasium. Helm spoke there, and the discussion was not finished. On Thursday 19 September, again from nine, the same sections met in the same hall, and the program was the continuation of the discussion on Helm's talk, with Professor von Oettingen in the chair. Ostwald's lecture was given on Friday 20 September, in the third public session.[^315-5] The lecture therefore did not open the debate; it came after two sessions of it. The sheet prints the program and not the words that were spoken.

What was said is known from letters of the week and from later memory, and these two kinds of source do not have the same weight. Helm wrote to his wife during the week. According to these letters, as W. Höflechner quotes them, Boltzmann began in a friendly way and then attacked the work of Helm and of Ostwald; Felix Klein, Walther Nernst and Oettingen also spoke; Boltzmann and Ostwald clashed hard; a few hundred people were present on Tuesday and about 150 on Thursday; and on Thursday Helm opened with a protest, after which Boltzmann asked his pardon and praised the work. The protest said that Boltzmann was the man who had caused Helm to give the report. Höflechner writes that Boltzmann had been firmly resolved to provoke a debate after the manner of the British Association.[^315-6] Arnold Sommerfeld, who was on the program of the meeting, recalled in 1944, forty-nine years later, that Boltzmann was the opponent, with Klein as a second, and compared the contest of Boltzmann and Ostwald to that of a bull with an agile fencer, which the bull won. In the same recollection, the younger mathematicians stood with Boltzmann because it seemed evident to them that from the one equation of energy the equations of motion of even a single point could not follow.[^315-7] Ostwald, writing in 1927, recalled that he had faced a closed front of opponents, with Helm as his one comrade, and that the two sides parted without either having convinced the other.[^315-8]

Two statements in print of the months after the meeting fix one point of content. Helm had prepared a survey of energetics for the meeting. In 1896 Helm wrote that on handing it over in Lübeck he had expressly pointed out an error in it, an integration that carried an inequality for a small step over to a series of states.[^315-9] Boltzmann wrote in November 1895 that Helm had, “wie ich glaube” (“as I believe”), withdrawn the corresponding claim in the Lübeck talk, but that the details had not been clear to Boltzmann when they were spoken and the talk was not yet in print.[^315-10] The principal opponent thus states that the details had escaped him by ear. A reader should be careful with any account that reproduces the debate argument by argument.

Was Planck there? Höflechner states that he was. No document of 1895 that places Planck in the room was found, and the items of the daily sheet cited here do not name Planck.[^315-11] Schütz of Göttingen, whom Boltzmann had called “my old assistant” when closing a letter to *Nature* with an idea of Schütz about the universe (§31.3), had announced two talks and is listed among the speakers of 17 September.[^315-12]

#### 2. Ostwald's lecture: the tree and the seed

<figure id="fig31-18" class="fig gallery">
<a href="img/zpc-1895-p305-ostwald-lecture.jpg"><img src="img/zpc-1895-p305-ostwald-lecture.jpg" alt="Page 305 of the Zeitschrift, 1895: the opening of Ostwald’s Lübeck lecture of 20 September on overcoming scientific materialism." width="1287" height="1900"></a>
<figcaption><strong>Fig. 31.18.</strong> Page 305 of the <em>Zeitschrift</em>, 1895: the opening of Ostwald’s Lübeck lecture of 20 September on overcoming scientific materialism. <a href="https://archive.org/details/sim_zeitschrift_physikalische_chemie_1895_18">archive.org sim_zeitschrift_physikalische_chemie_1895_18, leaf 314</a></figcaption>
</figure>

Ostwald's title was “Die Überwindung des wissenschaftlichen Materialismus” (The overcoming of scientific materialism). By this Ostwald meant the assumption that the last goal of the explanation of nature is to resolve the phenomena into a system of moving mass points. The lecture had a destructive part and a constructive part.

The destructive part rested on two claims. One was a record of failure: no one had represented the processes of heat, radiation, electricity, magnetism or chemical action by a mechanical system without a remainder. The other was a claim of principle, and it is the one that bears on this chapter. The claim that all natural phenomena reduce to mechanical ones, Ostwald said, is not even a usable working hypothesis: “sie ist ein blosser Irrtum” (“it is a plain error”). The reason follows.[^315-13]

> Die mechanischen Gleichungen haben alle die Eigenschaft, dass sie die Vertauschung des Zeichens der Zeitgrösse gestatten. Das heisst, die theoretisch vollkommenen mechanischen Vorgänge können ebenso gut vorwärts, wie rückwärts verlaufen. In einer rein mechanischen Welt gäbe es daher kein Früher oder Später im Sinne unserer Welt; es könnte der Baum wieder zum Reis und zum Samenkorn werden, der Schmetterling sich in die Raupe, der Greis in ein Kind verwandeln.

In this book's translation: “The mechanical equations all have the property that they allow the sign of the time to be exchanged. That is, the theoretically perfect mechanical processes can run backward as well as forward. In a purely mechanical world there would therefore be no earlier or later in the sense of our world; the tree could turn again into the sapling and the seed, the butterfly into the caterpillar, the old man into a child.” Ostwald drew the conclusion at once. The mechanical view has no explanation for the fact that this does not happen and, because of the property just named, can have none; so there are processes that mechanical equations cannot represent.[^315-14]

The premise is the one that Loschmidt had brought into gas theory in 1876, and that Boltzmann had answered in 1877 with a count of states (§§28.2 and 28.3). The conclusion is different. Ostwald took reversal as a refutation of the whole mechanical view.

The constructive part put energy in the place of matter. We learn of the outer world, Ostwald said, through sense organs that respond to differences of energy between themselves and their surroundings. If everything that we learn is a relation of energies, there is no ground for assuming a carrier behind them; matter is a “Gedankending”, a thing of thought, built to represent what lasts through the changes, and “das Prädikat der Realität nur der Energie zugesprochen werden kann” (“the predicate of reality can be granted to energy alone”).[^315-15] Against the question of what picture of the world remains when the moving atoms are taken away, Ostwald answered with the commandment: “Du sollst Dir kein Bildnis oder irgend ein Gleichnis machen!” (“Thou shalt not make unto thee any graven image or any likeness!”). Science should relate measurable quantities to each other and add no hypothetical picture.[^315-16]

#### 3. “A word of mathematics”

<figure id="fig31-19" class="fig gallery">
<a href="img/annalen-1896-p39-boltzmann-energetik.jpg"><img src="img/annalen-1896-p39-boltzmann-energetik.jpg" alt="Page 39 of the Annalen, 1896: Boltzmann’s “A word of mathematics to energetics”." width="1162" height="1900"></a>
<figcaption><strong>Fig. 31.19.</strong> Page 39 of the <em>Annalen</em>, 1896: Boltzmann’s “A word of mathematics to energetics”. <a href="https://archive.org/details/sim_annalen-der-physik_1896_57_1">archive.org sim_annalen-der-physik_1896_57_1, leaf 50</a></figcaption>
</figure>

Boltzmann's answer is dated Vienna, 2 November 1895, and fills thirty-three pages of the *Annalen der Physik und Chemie* under the title “Ein Wort der Mathematik an die Energetik” (A word of mathematics to energetics). It goes through mechanics, the theory of heat, and at the end the Lübeck lecture.[^315-17]

On mechanics Boltzmann examines the claim that all equations of motion follow from the constancy of energy, and finds a gap in the derivation that Helm had printed in 1890. On heat Boltzmann lists places where Ostwald's formulas contradict each other or differ from measured values, and objects to an inequality of Helm's. On the lecture Boltzmann takes up the reversal argument directly:[^315-18]

> Dabei scheint mir übersehen zu sein, dass die mechanischen Vorgänge nicht bloss durch die Differentialgleichungen, sondern auch durch die Anfangsbedingungen bestimmt sind.

“Here it seems to me to have been overlooked that mechanical processes are determined not by the differential equations alone but also by the initial conditions.” Boltzmann continues that, in direct opposition to Ostwald, he had called it one of the most brilliant confirmations of the mechanical view that it gives an extraordinarily good picture of the dissipation of energy, as soon as one assumes that the world started from a state that satisfies certain conditions, a state that he had called improbable. The footnote refers to §§8 and 19 of the lectures on gas theory.[^315-19] The sentence has an “as soon as” in it. The one-way behavior is obtained from mechanics together with an assumption about the start, and not from mechanics alone.

Boltzmann also declines to claim that the atomic picture is final. The atomic picture, he writes, “ist uns nur ein Bild, das wir nicht anbeten” (“is for us only a picture, which we do not worship”). It may be capable of completion, or may one day have to be given up entirely; for the present it is the one picture carried through consistently that agrees with experience in many important features.[^315-20] The paper ends by granting that energetics may still prove of great use to science, provided that it is not developed as some had recently tried to do.[^315-21]

#### 4. Berlin, December 1895: a quantity that is no quantity

<figure id="fig31-20" class="fig drawn">
<a href="fig/carnot-work.svg"><img src="fig/carnot-work.svg" alt="Pressure against volume for a Carnot cycle of one mole of gas. Two isotherms and two adiabats enclose a narrow hatched area of 576.3 J." width="600" height="600"></a>
<figcaption><strong>Fig. 31.20.</strong> Modern reconstruction. A Carnot cycle of one mole of a monatomic ideal gas between 373.15 K and 273.15 K, with an isothermal volume ratio of 2. The hatched area is the integral of p dV around the cycle, 576.3 J. It is not zero. </figcaption>
</figure>

<figure id="fig31-21" class="fig gallery">
<a href="img/annalen-1896-p72-planck-energetik.jpg"><img src="img/annalen-1896-p72-planck-energetik.jpg" alt="Page 72 of the same volume: Planck’s paper against the newer energetics." width="1151" height="1900"></a>
<figcaption><strong>Fig. 31.21.</strong> Page 72 of the same volume: Planck’s paper against the newer energetics. <a href="https://archive.org/details/sim_annalen-der-physik_1896_57_1">archive.org sim_annalen-der-physik_1896_57_1, leaf 83</a></figcaption>
</figure>

Planck's paper is dated Berlin, December 1895, and is called “Gegen die neuere Energetik” (Against the newer energetics). It is seven pages long. Planck limits the aim at the start: “Ich beabsichtige an dieser Stelle nicht, für die mechanische Naturanschauung in die Schranken zu treten” (“It is not my intention here to enter the lists for the mechanical view of nature”). That would need deep and in part very difficult investigations. The question here is an elementary one, whether the newer energetics is mathematically justified at all.[^315-22]

The test case is the term “Volumenenergie”, volume energy, which by Planck's account occurred so often in the writings of the school that physicists and chemists outside it had grown used to it. A quantity of energy, Planck argues, must be fixed by the state of the system: if the system returns to an earlier state after any changes, the quantity returns to its earlier value, since otherwise the energy principle would lose its meaning. For a gas of pressure $p$ and volume $v$, energetics gives the change of the volume energy as $\int p\,dv$. Take the gas through a Carnot cycle. It returns to its old state, so the integral would have to vanish. But it is well known, Planck writes, that the gas does positive or negative work in such a cycle according to the circumstances. “Daher hat es überhaupt gar keinen Sinn, von einer Volumenenergie des Gases zu reden, als von einer physikalischen Grösse, mit der gerechnet werden kann” (“There is therefore no sense at all in speaking of a volume energy of the gas as a physical quantity with which one can calculate”).[^315-23]

Planck relies on the value of the integral as known. Here it is computed, with the premises written out. Let $n$ be the amount of gas in mol, $p=nRT/V$, and let the energy $U$ depend on $T$ alone, with heat capacity $C_V(T)=dU/dT>0$. Let $T_2>T_1>0$ and $r>1$. The four steps are reversible: an isothermal expansion at $T_2$ from $V_1$ to $V_2=rV_1$, an adiabatic expansion to $T_1$ and volume $V_3$, an isothermal compression at $T_1$ to $V_4$, and an adiabatic compression back. On an adiabat no heat enters, so $p\,dV=-dU=-C_V\,dT$. The integral of $p\,dV$ along the first adiabat is $U(T_2)-U(T_1)$ and along the second its negative; they cancel. The same equation, divided by $T$, reads $nR\,dV/V=-C_V\,dT/T$. Both adiabats join the same two temperatures, so $V_3/V_2=V_4/V_1$, and hence $V_3/V_4=V_2/V_1=r$. The two isotherms give $nRT_2\ln r$ and $-nRT_1\ln r$. Therefore

$$\oint p\,dV=nR\,(T_2-T_1)\ln r\neq0. \tag{31.241}$$

For one mole between 373.15 K and 273.15 K with $r=2$ the value is 576.3 J.[^315-24] The conclusion needs one cycle with a nonzero integral and no more: there is no function $E_{\rm vol}(T,V)$ with $dE_{\rm vol}=p\,dV$ on every reversible path. The local form of the same fact is the test of Schwarz for a differential $0\cdot dT+p\,dV$:

$$\left(\frac{\partial p}{\partial T}\right)_V=\frac{nR}{V}\neq0=\left(\frac{\partial\,0}{\partial V}\right)_T. \tag{31.242}$$

Planck then turns to Clausius, who in 1864 had put before the collected papers on heat a mathematical introduction on differential equations that are not integrable in the ordinary sense, because a wrong view of such equations had caused a violent attack on that theory. The expression $p\,dv$ is of this kind, and Clausius had pointed to the matter again in 1876, and Planck remarks that it had evidently not received the needed attention everywhere.[^315-25]

How far does the argument reach? It excludes a function of state whose change equals the work on arbitrary paths. It does not exclude such a function on a restricted family of paths. The next statement is modern notation for results of Chapter 18. For a fluid with two variables and reversible changes, $dU=T\,dS-p\,dV$. With the free energy $F=U-TS$ (here $F$ is Helmholtz's function and not a distribution of velocities),

$$dU=T\,dS-p\,dV,\qquad dF=-S\,dT-p\,dV. \tag{31.243}$$

At fixed temperature the work done by the fluid is $-\Delta F$, and at fixed entropy it is $-\Delta U$. So there is a “volume energy” for isothermal changes and there is one for adiabatic changes, and they are two different functions. One mole of a monatomic gas at 300 K shows it. Let the volume double and the temperature be 300 K again at the end. Along the isotherm the work is $RT\ln2=1728.9$ J. Along an adiabat to 188.99 K, followed by heating at constant volume back to 300 K, the work is 1384.5 J.[^315-26] The end states agree and the works differ by 344 J.

Ostwald answered this argument in 1896, and part of the answer is correct. Replace the words “volume energy” in Planck's paragraph by “heat energy”, Ostwald wrote, and the reasoning runs as before, since $dQ=dE+p\,dv$ treats $dQ$ and $p\,dv$ alike: the integral of $dQ$ around a Carnot cycle does not vanish either. Ostwald then adds that with the same right with which Clausius had defined the quantity of heat contained in a body, one can define a volume energy contained in a body, different from $\int p\,dv$, that depends on the state alone.[^315-27]

The first remark is correct and is no defense. Because $U$ is a function of state, $\oint\delta Q=\oint p\,dV$, and in the example both are 576.3 J. The argument shows that neither heat taken in nor work given out is a stored quantity, which is what the theory of Clausius says (Chapter 18). The second remark is correct as logic and changes what is claimed. Boltzmann's paper records one such choice from Ostwald's textbook: a volume energy $E_{\rm vol}=C-RT\ln(v/v_0)$ for one mole of an ideal gas, with constants $C$ and $v_0$, and as heat energy the rest of the total.[^315-28] This is a function of state. But

$$dE_{\rm vol}=-R\ln\frac{v}{v_0}\,dT-p\,dv, \tag{31.244}$$

so its change is minus the work only where $dT=0$ (or along the single line $v=v_0$). Ostwald's sign is the opposite of the one in Planck's account: the energy falls when the gas does work. It is the part of the free energy that depends on the volume. In the example above it changes by $-1728.9$ J on both paths, while the work is 1728.9 J on one and 1384.5 J on the other. One may give the name volume energy to a function of state, or one may give it to the work; no function has both properties for arbitrary changes. This is the conclusion of this book from the two papers.

#### 5. What mechanics forbids, and what it leaves open

The argument of this subsection is modern. It is not in the papers of 1895 and 1896 in this form.

Ostwald's premise can be turned into a theorem. Consider $N$ mass points with masses $m_i$, positions $\mathbf x_i(t)$ and forces $\mathbf F_i$ that depend on the positions and on nothing else. So there is no friction and no magnetic field. Suppose that $\mathbf x(t)$ solves the equations of motion for $-\tau<t<\tau$ and set $\mathbf y(t)=\mathbf x(-t)$. Differentiating twice gives two minus signs, which cancel:

$$\begin{aligned}m_i\,\ddot{\mathbf y}_i(t)&=m_i\,\ddot{\mathbf x}_i(-t)\\&=\mathbf F_i\big(\mathbf x(-t)\big)\\&=\mathbf F_i\big(\mathbf y(t)\big).\end{aligned} \tag{31.245}$$

The reversed history is a motion, with the positions run backward and the velocities reversed. Now let $Z(\mathbf x,\mathbf v)$ be a differentiable quantity of the state that does not change when all velocities are reversed, $Z(\mathbf x,-\mathbf v)=Z(\mathbf x,\mathbf v)$, and suppose that through every state there passes a motion. If $Z$ never decreases along any motion, then $Z$ is constant along every motion. The proof is one line: along $\mathbf y$ the quantity takes at time $t$ the value that it has along $\mathbf x$ at time $-t$, so its rate of change has the opposite sign; both rates must be nonnegative, hence both vanish. This is this book's formulation of what Ostwald's sentence establishes. Both premises are needed. A quantity that changes sign with the velocities can rise in every motion: for one free particle, $Z=m\,\mathbf x\cdot\mathbf v$ has $dZ/dt=mv^2\ge0$ always. And with friction, $m\ddot{\mathbf x}=-\gamma\dot{\mathbf x}$ with a constant $\gamma>0$, the negative of the kinetic energy is even in the velocities and never decreases, yet it changes.[^315-29]

Two pieces of apparatus show the difference that Planck had in mind. Planck wrote that the leveling of a heavy liquid in two communicating tubes is something basically different from the leveling of the temperatures of two bodies in direct exchange of heat, that energetics does not express the difference, or does so as a side matter, and that it can therefore never derive new consequences from it.[^315-30] Take a tube bent into a U, of uniform cross section, holding a column of incompressible liquid of length $L$ without friction, and let $h$ be the difference of the two levels. Take also two bodies of equal constant heat capacity $C$, each at a uniform temperature, joined by a contact that passes heat at the rate $K(T_1-T_2)$ with a constant $K>0$, and put $\Delta=T_1-T_2$. With $g_{\rm e}$ the acceleration of gravity,

$$\ddot h=-\frac{2g_{\rm e}}{L}\,h,\qquad\qquad \dot\Delta=-\frac{2K}{C}\,\Delta. \tag{31.246}$$

The first equation follows because the whole column, of mass proportional to $L$, moves by $h/2$ under the weight of an excess column of height $h$. The liquid does not settle: it swings past the level position and back, with a period of $2\pi\sqrt{L/2g_{\rm e}}$, which is 1.419 s for a column of 1 m, and the reversed swing is again a swing. The temperatures approach each other as $e^{-2Kt/C}$ and do not cross. The reversed function $\Delta(-t)$ satisfies $\dot\Delta=+(2K/C)\Delta$, which is another equation. The energy $C(T_1+T_2)$ is constant in the process and would be constant in its reverse. What tells the two apart is the entropy, whose rate is

$$\frac{dS}{dt}=C\left(\frac{\dot T_1}{T_1}+\frac{\dot T_2}{T_2}\right)=\frac{K\,\Delta^2}{T_1T_2}\ge0. \tag{31.247}$$

Passing 100 J from a large body at 400 K to a large body at 300 K raises the total entropy by 0.0833 J/K. Passing 100 J the other way would lower it by the same amount, and the balance of energy would be equally good.[^315-31]

So the energy law alone assigns no direction. A theory without molecules needs the second law beside it, as Planck had it from an axiom of experience (§31.1). A theory with molecules has a different task, since by (31.245) its equations assign no direction either. It needs a premise that does not treat every motion alike. In Boltzmann's case it is a statement about the states from which the motion starts.

#### 6. One equation or many

The mechanical part of the quarrel turns on a count. The motion of a point has three unknown functions. The constancy of energy, or its balance $d(\tfrac12mv^2)=\mathbf F\cdot d\mathbf x$, is one equation. Let $\mathbf b(\mathbf x,\mathbf v,t)$ be any vector field and suppose that

$$\begin{gathered}m\,\dot{\mathbf v}=\mathbf F+\mathbf b\times\mathbf v\\\Longrightarrow\quad\frac{d}{dt}\Big(\tfrac12mv^2\Big)=\mathbf F\cdot\mathbf v,\end{gathered} \tag{31.248}$$

because $(\mathbf b\times\mathbf v)\cdot\mathbf v=0$. Every choice of $\mathbf b$ gives motions that obey the energy balance. With $\mathbf F=0$, a point that moves on a circle at constant speed obeys it as well as a point that moves in a straight line. The one equation does not determine the motion.

One may require more: that the balance hold for each coordinate direction separately, $d(\tfrac12m\dot x^2)=X\,dx$, with $X$ the component of the force. Boltzmann mentions that Planck had given such a derivation in 1887.[^315-32] Written with derivatives,

$$\dot x\,\big(m\ddot x-X\big)=0. \tag{31.249}$$

This yields $m\ddot x=X$ wherever $\dot x\ne0$, and, if $\ddot x$ and $X$ are continuous, also at instants that are limits of such times. It yields nothing on an interval of rest. A particle that stays at rest forever in a uniform field, $X=mg_{\rm e}$, satisfies (31.249) at every instant and violates Newton's law at every instant. A related objection is Boltzmann's against Helm's derivation of 1890, which set the other two displacements to zero and thereby, Boltzmann argued, proved the law for the times of vanishing $\dot y$ and $\dot z$ and for no others.[^315-33]

Helm replied in 1896 that the equation was meant for any direction of a possible motion, distinct from the direction of the actual one.[^315-34] For a point free to move in all directions this reads

$$m\,\ddot{\mathbf x}\cdot\delta\mathbf x=\mathbf F\cdot\delta\mathbf x\quad\text{for every }\delta\mathbf x, \tag{31.250}$$

and it gives $m\ddot{\mathbf x}=\mathbf F$ at all times, moving or at rest, since a vector orthogonal to every vector vanishes. It is complete. It is also Newton's law written as a statement about work, the form that mechanics knew as the principle of d'Alembert; the judgment that energy adds nothing here is this book's. Boltzmann wrote that the matter now seemed fully cleared: Planck and Helm had shown, at the same time, that the usual equations of motion can be had from the energy principle on the assumption that it holds separately for each point in each coordinate direction, or for each arbitrary direction. Boltzmann added at once that to obtain the rest of mechanics in this way presupposes that bodies are systems of material points, which “versetzt uns offenbar wieder ganz auf den Boden der alten Atomistik” (“evidently puts us back entirely on the ground of the old atomism”).[^315-35]

The inequality of Helm that Boltzmann attacked can be settled by one example. In Boltzmann's notation a body's energy $E$ changes by $T\,dS+\sum J\,dM$, with intensities $J$ (a pressure with its sign, for instance) and parameters $M$ (a volume). That is an equality between neighboring equilibrium states. Helm had written $dE<T\,dS+\sum J\,dM$ for changes that are not reversible. Boltzmann objected with an ideal gas that is suddenly joined to a vacuum, in a vessel that lets no heat through: the gas does no work, so $dE=0$; its temperature stays; its entropy rises by $R\,dv/v$ per mole; and therefore $T\,dS-p\,dv=0=dE$. The process is irreversible and the equality holds.[^315-36] Helm then said that $J$ stands for the intensity of the counteraction from outside. Modern notation shows that both statements are right about different quantities. For a closed body whose end states are at rest, with external pressure $p_{\rm ext}$ and heat drawn from surroundings at temperature $T_{\rm e}$, the first law and (31.1) give

$$dU=\delta Q-p_{\rm ext}\,dV\le T_{\rm e}\,dS-p_{\rm ext}\,dV. \tag{31.251}$$

In the free expansion $p_{\rm ext}=0$, and the statement reads $0\le T\,dS=p\,dV$, strictly. With the gas pressure $p$ in the place of $p_{\rm ext}$ the right side is $T\,dS-p\,dV=0$. For one mole that doubles its volume at 300 K the two right sides are 1728.9 J and 0.[^315-37] Boltzmann accepted Helm's reading in 1896, “wodurch der Satz, wenigstens wenn J den Druck darstellt, klar und verständlich wird” (“whereby the proposition, at least when $J$ represents the pressure, becomes clear and intelligible”), and remarked that in other places Helm still seemed to mean the pressure inside.[^315-38]

#### 7. The drum of the lottery

To Ostwald's tree Boltzmann opposed a lottery drum. White and black balls lie in it in order, the white on top and the black below. A machine turns the drum for as long as one likes. No one will doubt, Boltzmann writes, that this is a purely mechanical process, and yet the balls become more and more mixed; in the same way a world that started with certain regularities in the positions and velocities of its atoms will by preference undergo changes that destroy them. “Wie diese Regelmässigkeiten entstanden sind” (how these regularities arose) is as little in question, he adds, as how the atoms and their laws of motion arose.[^315-39]

Boltzmann offers the drum to give an idea of the reasoning, and it is not a proof. Two things are needed to make it one. The machine must actually stir: balls held rigidly in place in a turning drum are as ordered after one revolution as before. And one must say which starts are considered, because by (31.245), for balls without friction, the motion that unmixes is also a motion. A count shows why the choice of start carries the weight. Take 50 white and 50 black balls and 100 places, 50 of them in the upper half, and assume (the drum does not say it) that each choice of places for the white balls is equally probable. There are $\binom{100}{50}\approx1.009\cdot10^{29}$ choices. With $k$ the number of white balls in the upper half,

$$P(k)=\binom{50}{k}\binom{50}{50-k}\Big/\binom{100}{50}. \tag{31.252}$$

One choice has $k=50$. The chance of $20\le k\le30$ is 0.973.[^315-40] An arrangement drawn at random is therefore mixed with high probability, and the ordered start is one choice in about $10^{29}$. It is a count of the kind that §28.4 made for seven molecules. It says where a stirring is likely to lead from an ordered start. It does not say why the start was ordered.

### Consequence

Ostwald's reply, printed in the *Annalen* in 1896, begins with the statement that the Lübeck proceedings had seemed to produce no agreement but a certain settlement, and that Boltzmann's paper had destroyed that appearance completely. Ostwald accepted part of the objections and traced a larger part to misunderstandings. A full answer was not possible for him at present, in part because of a necessity, brought about by causes independent of him, to restrict his work.[^315-41] In the memoirs of 1927 Ostwald gives the cause as a breakdown at the end of 1895, with sleeplessness and inability to work, followed by leave in the summer semester of 1896.[^315-42]

The reply names Planck in a footnote as “another opponent” who was content with general assurances that all energetics was worthless, offers the exchange of words discussed above, and ends by waiting “mit Heiterkeit das Urtheil der Geschichte ab” (“with serenity for the judgment of history”).[^315-43] No answer by Planck to this was found in the tables of contents of volumes 58 and 59 of the *Annalen*. Boltzmann's second paper opened by saying that such a discussion is not undertaken in the expectation that one side will prove right and the other wrong, but so that the views of all may be clarified.[^315-44] Helm, in the passage already cited, gave up one of the sentences of the survey. In the same paper Helm also withdrew the treatment of generalized coordinates in the earlier derivation, a correction of form that Helm reports having conceded at Lübeck, and held to the claim that the equations of motion follow from the energy principle.[^315-49]

Planck's paper does not name Ostwald, Helm, Boltzmann or Mach on any of its seven pages. It does not defend atoms. It grants the school a sound core, its link to the conservation of energy, and holds that a corrected energetics would be confined to processes that can run exactly backward. Its main charge is that energetics had veiled “des principiellen Gegensatzes zwischen reversibeln und irreversibeln Processen” (the basic opposition between reversible and irreversible processes), on whose working out, in Planck's conviction, all progress of thermodynamics depends.[^315-45] The last sentence protests against a direction that can only lead the young to amateurish speculation and leave a wide field of theoretical physics fallow for years. Planck also announced a full account of thermodynamics for the next year.[^315-46]

It would be a mistake to read Planck and Boltzmann as allies here. Their papers stand next to each other in the first issue of the volume for 1896, and they argue from different grounds. In a recollection written in 1945 Planck says that in the controversy, in which Boltzmann and Ostwald faced each other, he could play no more than “die Rolle eines Sekundanten von Boltzmann” (the role of a second to Boltzmann), whose services Boltzmann did not acknowledge and did not even welcome. The reason given is that Boltzmann knew their positions to differ, and was annoyed in particular that Planck was then not only indifferent but even somewhat dismissive toward atomic theory. Planck traces that attitude to holding the increase of entropy to be valid without exception, as the energy principle is, while for Boltzmann it was a law of probability that admits exceptions.[^315-47] The passage was written half a century later and does not mention Lübeck. The documents of the time show a dispute between Planck and energetics, and a difference between Planck and Boltzmann that the paper passes over in silence.

What had the autumn decided? Three results of this section are theorems, each with its premises. Work is not the change of a function of state on arbitrary paths, so there is no stored volume energy in that sense. The equations of a mechanical system whose forces depend on the positions alone admit every motion reversed, so a differentiable quantity of positions and velocities that is even in the velocities and never decreases in any motion is constant in every motion. The balance of energy alone fixes neither the equations of motion nor the direction of a process. Two questions were left as they had been. Whether there are atoms was not at issue in any of the proofs. And whether the increase of entropy is exact depends on what is assumed beyond them: an axiom of experience in Planck's theory, a statement about the start in Boltzmann's.

Planck's paper is dated Berlin, December 1895. In the same month and the same city Planck's assistant Ernst Zermelo dated another, “Ueber einen Satz der Dynamik und die mechanische Wärmetheorie” (On a theorem of dynamics and the mechanical theory of heat), which was aimed at the mechanical view.[^315-48] It takes a theorem that Henri Poincaré had proved in a study of the problem of three bodies and turns it against the theory of Boltzmann. The question that it raises is the next one: can any quantity of a bounded mechanical system grow forever?

## 31.6 Paris, 1889–1890, and Berlin, December 1895. Almost every motion returns

### Situation

<figure id="fig31-22" class="fig gallery">
<a href="img/poincare-pirou-1887.jpg"><img src="img/poincare-pirou-1887.jpg" alt="Henri Poincaré, photograph by Eugène Pirou, 1887." width="283" style="max-width:283px" height="388"></a>
<figcaption><strong>Fig. 31.22.</strong> Henri Poincaré, photograph by Eugène Pirou, 1887. <a href="https://commons.wikimedia.org/wiki/File:Poincare.jpg">Commons, File:Poincare.jpg</a></figcaption>
</figure>

A gas that has become uniform can separate again. Section 28.3 showed this with reversed velocities, and proved that no function of the state that is unchanged by reversal can rise on every history. Chapter 28 also counted states by a volume that the motion preserves (§28.8), so that states from a set of small volume are not to be expected at a given time. Neither result says what a single history does in the long run. A history could still leave an unusual start, approach the uniform state, and stay near it forever. The increase of entropy would then hold without exception from that start onward.

> **Question.** Can any quantity grow forever in a bounded mechanical system?

The words are this book's. The answer used here was made for another subject. Its author, Henri Poincaré, born at Nancy on 29 April 1854, had in view the motion of heavenly bodies under their attractions. In a note of 1889 the same author had already denied that Hamiltonian mechanics can yield the increase of entropy, by an argument of a different kind.[^316-1] Six years after the note, in December 1895, a mathematician in Berlin, Ernst Zermelo, took the theorem on the heavenly bodies and applied it to the molecules of a gas. Zermelo, born on 27 July 1871, was then 24 years old and held the post of assistant to Planck.[^316-2]

### Work

#### 1. A note of March 1889

<figure id="fig31-23" class="fig gallery">
<a href="img/comptes-rendus-1889-p550-poincare.jpg"><img src="img/comptes-rendus-1889-p550-poincare.jpg" alt="Page 550 of the Comptes rendus, 1889. Poincaré’s note on mechanical explanations of thermodynamics begins in the lower half." width="1346" height="1900"></a>
<figcaption><strong>Fig. 31.23.</strong> Page 550 of the <em>Comptes rendus</em>, 1889. Poincaré’s note on mechanical explanations of thermodynamics begins in the lower half. <a href="https://archive.org/details/comptes-rendus-hebdomadaires-academie-des-sciences_1889-03-18_108_11">archive.org comptes-rendus-hebdomadaires-academie-des-sciences_1889-03-18_108_11, leaf 8</a></figcaption>
</figure>

The session of the Paris Academy of Sciences on 18 March 1889 received Poincaré's note “Sur les tentatives d'explication mécanique des principes de la Thermodynamique” (on the attempts at a mechanical explanation of the principles of thermodynamics). Its target is a theory of Helmholtz, set out in a memoir on monocyclic systems and a memoir on the principle of least action. Poincaré finds the theory satisfactory for reversible phenomena. The next question is about the others. Can one, by picturing the world as made of atoms with attractions that depend only on distances, “expliquer pourquoi la chaleur ne peut jamais passer d'un corps froid sur un corps chaud? Je ne le crois pas” (“explain why heat can never pass from a cold body to a hot one? I do not believe it”, this book's translation).[^316-3]

The argument runs as follows. A system has parameters $p_a$, momenta $s_a$ and an energy $E(p,s)$. (The letters are Poincaré's; $a$ numbers the degrees of freedom. The letter $H$ in the note denotes Helmholtz's kinetic potential and not the quantity of this chapter.) For a system without external action the equations are $dp_a/dt=\partial E/\partial s_a$ and $ds_a/dt=-\partial E/\partial p_a$. If the increase of entropy follows from mechanics, there is a function $S(p,s)$ that grows continually:

$$\frac{dS}{dt}=\sum_a\left(\frac{\partial S}{\partial p_a}\frac{\partial E}{\partial s_a}-\frac{\partial S}{\partial s_a}\frac{\partial E}{\partial p_a}\right)>0. \tag{31.301}$$

Poincaré then supposes a system whose entropy has a maximum at a state of stable equilibrium, expands $S$ and $E$ about that state, and keeps the terms of the second degree. The form $S$ is negative definite. The bracket in (31.301) is again a quadratic form, and it would have to be positive definite. The note says of this: “or il est aisé de s'assurer que cela est impossible si l'une des deux formes S et E est définie, ce qui a lieu ici” (“now it is easy to satisfy oneself that this is impossible if one of the two forms S and E is definite, which is the case here”, this book's translation). The conclusion follows at once: the two principles of the increase of entropy and of least action in Hamilton's sense “sont inconciliables” (“are irreconcilable”, this book's translation). The explanation of irreversible phenomena will probably have to be sought elsewhere.[^316-4]

The page gives no proof of the sentence that is called easy. Here is a proof; it is this book's step. Put $z=(p-p^0,s-s^0)$, where $(p^0,s^0)$ is the equilibrium, and write $E=\tfrac12z^{\mathsf T}Az$ and $S=\tfrac12z^{\mathsf T}Bz$ with symmetric matrices $A$ and $B$. Hamilton's equations become $\dot z=JAz$, where $J$ has the block rows $(0,I)$ and $(-I,0)$. Then $\dot S=z^{\mathsf T}BJAz$. Two premises are sufficient: the dynamics is the linear one that belongs to the quadratic energy, and one of $B$ and $A$ is definite.

*The entropy form is definite.* Suppose $\dot S>0$ for all $z\ne0$, and let $S$ be negative definite first. The function $V=-S$ is then a positive definite form whose rate $\dot V$ is a negative definite form. On the unit sphere the ratio $-\dot V/V$ has a positive minimum $c$, so $\dot V\le-cV$ everywhere. Hence $V(z(t))\le V(z(0))\,e^{-ct}$, every solution tends to zero, and the matrix $\exp(tJA)$ tends to the zero matrix. But the trace of $JA$ vanishes, since $J$ is antisymmetric and $A$ symmetric: $\operatorname{tr}(JA)=\operatorname{tr}\bigl((JA)^{\mathsf T}\bigr)=\operatorname{tr}(AJ^{\mathsf T})=-\operatorname{tr}(JA)$. Therefore

$$\det\exp(tJA)=\exp\bigl(t\,\operatorname{tr}JA\bigr)=1 \tag{31.302}$$

at all times. A matrix that tends to zero cannot keep the determinant 1. If $B$ is positive definite, the same argument with $V=S$ and the time reversed gives the contradiction.

*The energy form is definite.* The flow keeps $z^{\mathsf T}Az$, so the matrices $\exp(tJA)$ remain in a bounded set. From the sequence with $t=1,2,3,\dots$ choose a convergent subsequence. Quotients of its members give times $t_k\to\infty$ at which $\exp(t_kJA)$ tends to the identity matrix. Then $S(z(t_k))\to S(z(0))$. If $S$ rose strictly, $S(z(t_k))\ge S(z(1))>S(z(0))$ for all $t_k\ge1$, which is a contradiction. This half of the proof already uses a return of the motion to the neighborhood of its start.

Definiteness cannot be dropped. For one degree of freedom take $E=ps$ and $S=p^2-s^2$, neither of them definite. Then $\dot p=p$, $\dot s=-s$, and $\dot S=2(p^2+s^2)>0$ away from the origin.

One gap remains, and it lies before the sentence that is called easy. If the exact $\dot S$ is positive, its quadratic part need not be positive definite; it only cannot be negative anywhere, and it may vanish in some directions or altogether. The argument from the quadratic terms therefore does not by itself decide the full system. The theorem of 1890 supplies the means to decide it, and the case is taken up again below.

#### 2. What the motion preserves

The second text is a memoir of 1890 in *Acta mathematica* on the problem of three bodies and the equations of dynamics. Its title page states that it was awarded the prize of King Oscar II on 21 January 1889, and Zermelo was later to call it the prize essay. The text read here is the print of 1890; whether it differs from the entry that received the prize was not examined. It treats a system of equations $dx_i/dt=X_i(x_1,\dots,x_n)$ whose right sides do not contain the time. An “invariant intégral” is an integral over a moving set of points that keeps its value. If the divergence $\sum_i\partial X_i/\partial x_i$ vanishes, the volume of a set is such an invariant, and Hamilton's equations are of this kind.[^316-5]

The modern statement is (28.421) with the determinant argument of §28.8. Let $X$ be a continuously differentiable field with zero divergence whose motion $\Phi_t$ is defined for all times, let $\Gamma$ be a set of states that the motion carries into itself, and let $\mu$ be its volume. Then for every measurable set $A$ in $\Gamma$

$$\mu(\Phi_tA)=\mu(A). \tag{31.303}$$

As in §28.8, hard walls and hard spheres give a motion that is not smooth. Its preservation of volume needs a separate proof, which is not given here; a steep smooth repulsion in place of the contact satisfies the premises.

Poincaré's memoir distinguishes two meanings of stability. A moving point $P$ may stay at a finite distance. Or it may also have to come back: “Pour qu'il y ait stabilité, il faut que le point $P$ revienne au bout d'un temps suffisamment long sinon à sa position initiale, du moins dans une position aussi voisine que l'on veut de cette position initiale” (“for there to be stability, the point $P$ must return after a sufficiently long time, if not to its initial position, at least to a position as near to this initial position as one wishes”, this book's translation). Poincaré ascribes the second meaning to Poisson. The same pages warn that not every solution has this property: solutions that approach another motion asymptotically show that a suitably chosen start will not come back infinitely often.[^316-6]

#### 3. Theorem I

<figure id="fig31-24" class="fig drawn">
<a href="fig/region-images.svg"><img src="fig/region-images.svg" alt="Eleven rows show an interval of length 0.1 and its ten images on a circle of length 1. The fifth image is the first that overlaps the starting interval." width="600" height="600"></a>
<figcaption><strong>Fig. 31.24.</strong> Modern reconstruction. A motion that keeps length: each step moves a point by 0.618… around a circle of length 1. Eleven pieces of length 0.1 cannot all be separate, so two of them must overlap. Here the fifth image already meets the starting interval. </figcaption>
</figure>

<figure id="fig31-25" class="fig gallery">
<a href="img/acta-1890-p69-theorem.jpg"><img src="img/acta-1890-p69-theorem.jpg" alt="Page 69 of the memoir in Acta Mathematica, 1890: Theorem I and its proof by the volumes of the regions." width="1436" height="1900"></a>
<figcaption><strong>Fig. 31.25.</strong> Page 69 of the memoir in <em>Acta Mathematica</em>, 1890: Theorem I and its proof by the volumes of the regions. <a href="https://archive.org/details/actamathematica13upps">archive.org actamathematica13upps, leaf 79</a></figcaption>
</figure>

> “Supposons que le point $P$ reste à distance finie, et que le volume $\int dx_1dx_2dx_3$ soit un invariant intégral; si l'on considère une région $r_0$ quelconque, quelque petite que soit cette région, il y aura des trajectoires qui la traverseront une infinité de fois.”

In this book's translation: suppose that the point $P$ stays at a finite distance and that the volume is an integral invariant; if one considers any region $r_0$, however small, there will be trajectories that cross it infinitely often.[^316-7] The statement speaks of three variables and of *some* trajectories. It contains no time.

The proof begins with a count of volumes. The point never leaves a bounded region $R$ of volume $V$. Follow all points of the small region $r_0$, of volume $v$: at time $\tau$ they fill a region $r_1$, at time $2\tau$ a region $r_2$, and at time $n\tau$ a region $r_n$. Poincaré adds that one may take $\tau$ large and $r_0$ small enough that $r_0$ and $r_1$ have no point in common. All the regions have the volume $v$. If no two of them had a common point, their total volume would exceed $nv$; but all lie in $R$. So for $n>V/v$ two of them, $r_p$ and $r_q$ with $q>p$, have a part in common, and then $r_0$ and $r_{q-p}$ have a part in common.[^316-8] (The page counts the $n+1$ regions $r_0,\dots,r_n$ and compares only $nv$ with $V$, which asks for one region more than is needed.)

In the letters of this chapter, with $r_j=\Phi_{j\tau}r_0$ and $v_0$ the volume of $r_0$: of the regions

$$\begin{gathered}r_0,\ \Phi_\tau r_0,\ \dots,\ \Phi_{m\tau}r_0:\\\text{two overlap in a set of positive volume}\\\text{if }(m+1)\,v_0>\mu(\Gamma).\end{gathered}\tag{31.304}$$

The premises are (31.303), that all regions stay in $\Gamma$, and that $0<v_0$ and $\mu(\Gamma)<\infty$. *Proof.* If all overlaps of two regions had volume zero, the volume of the union would be the sum $(m+1)v_0$. The union lies in $\Gamma$, so its volume is at most $\mu(\Gamma)$. Hence some $r_p$ and $r_q$, $q>p$, overlap in positive volume. The motion $\Phi_{-p\tau}$ carries this overlap, without change of volume, into the overlap of $r_0$ and $r_{q-p}$.

The same count gives more. Let $c(x)$ be the number of the regions $r_0,\dots,r_m$ that contain the point $x$. Its integral over $\Gamma$ is $(m+1)v_0$. If $c$ were at most $k-1$ almost everywhere, the integral would be at most $(k-1)\mu(\Gamma)$. So

$$\begin{gathered}(m+1)\,v_0>(k-1)\,\mu(\Gamma)\ \Longrightarrow\\ \text{some }k\text{ of the regions have}\\ \text{a common part of positive volume}. \end{gathered}\tag{31.305}$$

Poincaré prints the condition as $n>(k-1)V/v$.[^316-9]

The second half of the proof builds a single region that comes back again and again. Let $r_p$ be the first of the later images of $r_0$ that meets $r_0$, call the common part $r_0'$, and let $s_0'$ be the set that the motion carries in $p$ steps onto $r_0'$. Then $s_0'$ lies in $r_0$, and so does its image after $p$ steps. Next apply the same to $r_0'$: its first image to meet it, after $p_1$ steps, gives a common part $r_0''$, and the set $s_0''$ that arrives in $r_0''$ after $p+p_1$ steps lies inside $s_0'$. Its images after $p$ and after $p+p_1$ steps lie in $r_0$. Repeating this gives regions $r_0\supset s_0'\supset s_0''\supset\cdots$, and the points of $s_0^{(n)}$ visit $r_0$ at $n$ later times. Then comes the decisive sentence:

> “Il y aura alors des points qui appartiendront à la fois aux régions $r_0, s_0', s_0'', \dots, s_0^{n}, s_0^{n+1},\dots$ ad. inf. L'ensemble de ces points formera une région $\sigma$ qui pourra d'ailleurs se réduire à un ou à plusieurs points.”

In this book's translation: there will then be points that belong at once to all these regions without end; the set of these points will form a region $\sigma$, which may moreover reduce to one point or to several points.[^316-10] Each trajectory from $\sigma$ crosses $r_0$ infinitely often.

#### 4. The step that needs closed sets

<figure id="fig31-26" class="fig drawn">
<a href="fig/closed-balls.svg"><img src="fig/closed-balls.svg" alt="Above, open intervals from 0 to 1/j with no common point. Below, three stages of closed intervals, each magnified, each chosen inside the overlap of the one before with its image." width="600" height="900"></a>
<figcaption><strong>Fig. 31.26.</strong> Modern reconstruction. Above: nested open intervals need not have a common point. Below: the repair on the circle of the text. Each closed interval K is the middle half of the overlap W found for the one before. Each row is magnified to the width of its own K. </figcaption>
</figure>

The sentence asserts that infinitely many regions, each inside the one before, have a common point. That does not follow from the nesting alone. The open intervals

$$\left(0,\tfrac1j\right),\qquad j=1,2,3,\dots \tag{31.306}$$

are nonempty, each lies inside the one before, and no number belongs to all of them: a number $x>0$ is missing from every interval with $1/j<x$. The page does not say whether a region includes its boundary. If all the regions are closed and bounded, nested nonempty ones do have a common point. But then the common part of two regions may have no volume, as for two disks that touch, and the count (31.304) cannot start again from it. So the inference lacks a premise under either reading. This does not say that the sets in a particular motion are empty.

The gap can be closed by choosing closed balls. The following step is this book's. Let $r_0$ be open and not empty, and let each $\Phi_t$ be continuous with a continuous inverse, in addition to the premises of (31.304). Take a closed ball $K_0$ of positive radius inside $r_0$ and set $m_0=0$. Suppose a closed ball $K_j$ and a whole number $m_j$ have been chosen. Apply (31.304) to the inside of $K_j$ with the longer step $(m_j+1)\tau$. It gives a number $\ell\ge1$ for which the inside of $K_j$ and its image after $\ell$ steps overlap. Put $m_{j+1}=\ell\,(m_j+1)$, which exceeds $m_j$. The set $W_j$ of points inside $K_j$ whose position at time $m_{j+1}\tau$ is again inside $K_j$ has positive volume, so it is not empty, and it is open, because the motion is continuous. Choose a closed ball $K_{j+1}$ of positive radius inside $W_j$.

The balls $K_0\supset K_1\supset K_2\supset\cdots$ are closed, bounded and not empty. They have a common point $x$. For every $j\ge1$ the point $x$ lies in $K_j$, which lies in $W_{j-1}$, so $\Phi_{m_j\tau}x$ lies in $K_{j-1}$ and hence in $r_0$. The numbers $m_j$ increase. Therefore the history of $x$ is in $r_0$ at infinitely many times. $\square$

This is Poincaré's theorem, proved along the lines of the memoir with one premise made explicit. Because $K_0$ may be placed anywhere inside $r_0$, such points are found in every ball in $r_0$, however small.

The construction can be followed in the simplest example of a motion that preserves length: a circle of length 1 on which every point advances by $(\sqrt5-1)/2=0.618\ldots$ in each step. Start with the interval from 0.2 to 0.3, and take at each stage the middle half of the overlap as the next closed interval. The first three return numbers that result are $m_1=5$, $m_2=144$ and $m_3=122\,380$. Other choices of the balls give other numbers. They show what the proof does not control. The number $m_1$ can always be chosen at most $\mu(\Gamma)/v(K_0)$, where $v(K_0)$ is the volume of the first ball. The later numbers depend on the volumes of the later balls, for which the proof gives no lower bound.

Poincaré's added assumption that $r_0$ and $r_1$ do not meet is not used here. With it, two visits to $r_0$ at whole multiples of $\tau$ are two separate passages. It cannot be arranged for a region that contains a state of rest. Section 31.7 needs it for a bound on the time of a return.

#### 5. The exceptional trajectories

Theorem I leaves open how many starts in $r_0$ fail to come back. The memoir grants that there may be trajectories that cross $r_0$ only a finite number of times, and proposes to explain why they can be regarded as exceptional. “Cette expression n'ayant par elle-même aucun sens précis, je suis obligé d'abord d'en compléter la définition” (“since this expression has by itself no precise sense, I must first complete its definition”, this book's translation). The completion is a definition of probability: the probabilities that the initial position lies in one region or in another are in the ratio of the volumes. Then the claim is that the probability that a trajectory from a point of $r_0$ does not cross $r_0$ more than $k$ times “est nulle, quelque grand que soit $k$ et quelque petite que soit la région $r_0$” (“is zero, however large $k$ and however small the region $r_0$”, this book's translation).[^316-11]

The proof is short and complete. Let $\sigma_0$ be the part of $r_0$ whose trajectories are not found in $r_0$ at $k+1$ of the times $0,\tau,\dots,m\tau$, and let $w$ be its volume. Suppose $(m+1)\,w>k\,\mu(\Gamma)$. By (31.305), some $k+1$ of the images $\Phi_{a_i\tau}\sigma_0$, with $a_0<a_1<\dots<a_k$, have a common part of positive volume. Carry that part back by $a_k\tau$. It becomes a part of $\sigma_0$ whose points are in $\sigma_0$, and so in $r_0$, at the $k+1$ times $(a_k-a_i)\tau$. This contradicts the definition of $\sigma_0$. Hence $(m+1)\,w\le k\,\mu(\Gamma)$, and

$$\frac{w}{v_0}\le\frac{k\,\mu(\Gamma)}{m\,v_0}. \tag{31.307}$$

The memoir prints the bound as $w<kV/n$ and lets $n$ grow.[^316-12] A start that visits $r_0$ at most $k$ times in all the future belongs to $\sigma_0$ for every $m$. The volume of such starts is therefore smaller than any positive number: it is zero.

Two things should be kept apart. The result for one value of $k$ follows from the count, as above. To say that the starts with finitely many visits, for all values of $k$ together, have volume zero needs one more property of volume: that countably many sets of volume zero have together volume zero. The pages do not state it. And “probability zero” here means a ratio of volumes. That the volume is the right weight for the starts is a definition in the memoir, and it becomes a premise as soon as the theorem is applied to a gas.

#### 6. The theorem in its modern form

<figure id="fig31-27" class="fig gallery">
<a href="img/poincare-manuel.jpg"><img src="img/poincare-manuel.jpg" alt="Henri Poincaré, photograph by Henri Manuel. The date of the photograph is not established." width="1297" height="1900"></a>
<figcaption><strong>Fig. 31.27.</strong> Henri Poincaré, photograph by Henri Manuel. The date of the photograph is not established. <a href="https://commons.wikimedia.org/wiki/File:Henri_Poincaré_sitting.jpg">Commons, File:Henri Poincaré sitting.jpg</a></figcaption>
</figure>

The statement that is used today needs no open sets and no balls. It is later mathematics.

**Theorem.** Let $\Gamma$ be a set with a measure $\mu$ for which $\mu(\Gamma)<\infty$. Let $T$ map $\Gamma$ into $\Gamma$, with $\mu(T^{-1}A)=\mu(A)$ for every measurable set $A$, where $T^{-1}A$ is the set of points that $T$ carries into $A$. Then

$$\begin{gathered}\text{almost every point of }A\text{ returns}\\\text{to }A\text{ infinitely often.}\end{gathered}\tag{31.308}$$

“Almost every” means all but a set of measure zero. A *measure* is a volume that is defined on a family of sets closed under countable operations and that adds over countably many disjoint sets. A motion with (31.303) on a set of finite volume satisfies the premises with $T=\Phi_\tau$.

**Proof.** Let $Z$ be the set of points of $A$ that never return:

$$Z=A\setminus\bigcup_{n\ge1}T^{-n}A. \tag{31.309}$$

For $m<n$ the sets $T^{-m}Z$ and $T^{-n}Z$ have no common point. A common point $x$ would give $y=T^mx$ in $Z$, and $T^{n-m}y=T^nx$ in $Z$, which lies inside $A$; so $y$ would return. All the sets $T^{-n}Z$ have the measure $\mu(Z)$. Since $N$ of them are disjoint, $N\mu(Z)\le\mu(\Gamma)$ for every $N$. Hence $\mu(Z)=0$. A point of $A$ that visits $A$ only finitely often has a last visit, at some step $m\ge0$, and then $T^mx$ is in $Z$. So all such points lie in the union of the sets $T^{-m}Z$, $m=0,1,2,\dots$, a countable union of sets of measure zero. $\square$

Both premises on the measure are needed. On the whole line, the shift $x\to x+1$ preserves length, and no point of the interval from 0 to 1 ever returns to it; the total length is infinite. On the interval from 0 to 1, the map $x\to x/2$ has a finite total length but does not preserve it, and no point above $\tfrac12$ returns above $\tfrac12$.

**Return near the start.** A return to a large set $A$ is not yet a return to the neighborhood of the start. Let $\Gamma$ lie in a space of $d$ dimensions. The balls with rational centers and rational radii can be listed as $U_1,U_2,\dots$; this is a *countable cover* of $\Gamma$ by sets as small as one likes. Apply (31.308) to the part of $\Gamma$ in each $U_i$ and remove all the exceptional sets, which together still have measure zero. Each remaining point returns infinitely often to every listed ball that contains it. For almost every $x$, therefore, $|T^nx-x|$ comes below any positive number for infinitely many $n$.

#### 7. No function rises

The return answers the question of this section. Let $S$ be a real function of the state, continuous or merely measurable, on a set $\Gamma$ with the premises of (31.308) for the steps of the motion. Suppose that $S(\Phi_tx)\ge S(x)$ for every $x$ in $\Gamma$ and every $t\ge0$. Then

$$\begin{gathered}S(\Phi_tx)=S(x)\quad\text{for all }t\ge0,\\\text{for almost every }x.\end{gathered} \tag{31.310}$$

**Proof.** For each rational number $c$ let $A_c$ be the set of states with $S<c$. By (31.308) almost every point of $A_c$ returns to $A_c$ infinitely often. Remove the exceptional sets for all rational $c$; their union has measure zero. Take a remaining $x$, a time $t\ge0$, and any rational $c>S(x)$. There is a step number $n$ with $n\tau>t$ and $\Phi_{n\tau}x$ in $A_c$. The function has not fallen between the times $t$ and $n\tau$, so $S(\Phi_tx)\le S(\Phi_{n\tau}x)<c$. This holds for every rational $c$ above $S(x)$, hence $S(\Phi_tx)\le S(x)$. The hypothesis gives the opposite inequality. $\square$

The theorem of §28.3 used reversal. It needed a function that reversal leaves unchanged, and it reached every history. The present theorem needs a finite measure that the motion preserves, asks nothing about reversal, and reaches almost every history. It covers any measurable function of the positions and velocities of the molecules, including a count of molecules in cells, which jumps and is not continuous.

Its premises mark out what escapes. In unbounded space the sum $\sum_i\mathbf q_i\cdot\mathbf p_i$ rises for free particles that move, as §28.3 noted; the measure there is not finite. A single exceptional history may rise forever: a pendulum started at its lowest point with exactly the energy of the highest one creeps toward the top and never comes back near its start, but such states fill a curve, of area zero, in the plane of angle and momentum. And the theorem speaks of functions of the state. The quantity $H$ of (31.191) is computed from a density $f$, which obeys an equation of its own. That equation is not a motion of points that preserves a volume, and (31.310) says nothing about it.

**The note of 1889, completed.** The gap left in the first subsection can now be closed; this is this book's step. Take Hamilton's equations, or any smooth field of zero divergence, and a state $x_0$ at which a continuous function $S$ has a strict local maximum. Suppose that $S$ does not decrease along the motion in a neighborhood of $x_0$. Choose a closed ball $D$ about $x_0$, inside that neighborhood, in which $S(x)<S(x_0)$ for $x\ne x_0$, and let $S(x_0)-\delta$ be the largest value of $S$ on the boundary of $D$, so that $\delta>0$. Let $L$ be the set of points of $D$ with $S\ge S(x_0)-\delta/2$. A history that starts in $L$ cannot reach the boundary of $D$, because $S$ would there have to fall by at least $\delta/2$. So it stays in $L$. The set $L$ has a positive and finite volume. The map $\Phi_\tau$ carries $L$ into itself without change of volume, hence $\Phi_\tau L$ fills $L$ up to volume zero, and the premises of (31.308) hold on $L$. By (31.310) $S$ is constant on almost every history from $L$, and by continuity on every history from the inside of $L$. No increase is possible at all. No quadratic approximation and no property of the energy has been used. Under equations of this kind a continuous entropy with a strict maximum at an equilibrium cannot both never decrease nearby and sometimes increase.

#### 8. Berlin, December 1895

<figure id="fig31-28" class="fig gallery">
<a href="img/annalen-1896-p485-zermelo.jpg"><img src="img/annalen-1896-p485-zermelo.jpg" alt="Page 485 of the Annalen, 1896: the opening of Zermelo’s paper, with the theorem in italics." width="1173" height="1900"></a>
<figcaption><strong>Fig. 31.28.</strong> Page 485 of the <em>Annalen</em>, 1896: the opening of Zermelo’s paper, with the theorem in italics. <a href="https://archive.org/details/sim_annalen-der-physik_1896_57_3">archive.org sim_annalen-der-physik_1896_57_3, leaf 88</a></figcaption>
</figure>

Zermelo's paper “Ueber einen Satz der Dynamik und die mechanische Wärmetheorie” (on a theorem of dynamics and the mechanical theory of heat) is dated “Berlin, im December 1895” and stands in volume 57 of the *Annalen der Physik und Chemie*, of 1896. Its author had a stated doubt about mechanical explanation before this: according to a biography, one of the theses defended at Zermelo's doctorate, on 6 October 1894, said that physics is wrongly given the task of reducing all natural phenomena to the mechanics of atoms.[^316-13] Planck wrote in 1945 that the paper had appeared with Planck's approval.[^316-14]

The paper opens with the theorem. It says:

> “dass in einem System von materiellen Punkten unter Einwirkung von Kräften, die allein von der Lage im Raume abhängen, im allgemeinen ein einmal angenommener durch Configuration und Geschwindigkeiten charakterisirter Bewegungszustand im Laufe der Zeit, wenn auch nicht genau, so doch mit beliebiger Annäherung noch einmal, ja beliebig oft wiederkehren muss, vorausgesetzt, dass die Coordinaten, sowie die Geschwindigkeiten nicht ins Unendliche wachsen.”

In this book's translation: in a system of material points under forces that depend only on position in space, a state of motion once taken, characterized by configuration and velocities, must in general come back in the course of time, if not exactly, yet with any closeness, once more and indeed as often as one likes, provided that neither the coordinates nor the velocities grow without limit. Zermelo adds that Poincaré used the theorem for the stability of the solar system and seems not to have noticed that it applies to systems of molecules or atoms, and so to the mechanical theory of heat.[^316-15] A footnote on the next page cites the note of 1889.

The paper then proves the theorem anew, so that the reader need not study the long memoir. Zermelo writes the equations of $N$ points as $dx_\mu/dt=X_\mu$ for the $6N$ coordinates and velocity components. (In this subsection $\mu$ is Zermelo's index, not the volume.) Because the forces depend on position alone, no $X_\mu$ contains its own variable $x_\mu$, so the divergence vanishes, and Liouville's theorem gives the constancy of volume. Take a region $g_0$ of states. Let $G_0$ collect all states that ever arise from $g_0$, its “future”, and let $G_t$ be the future of the region $g_t$ into which $g_0$ has moved at time $t$. The hypothesis is that $G_0$ lies within finite limits. Now $G_t$ is a part of $G_0$, and by Liouville's theorem it has the same volume. So the states that leave, “niemals Gebiete von endlicher Ausdehnung erfüllen” (“can never fill regions of finite extension”, this book's translation). The states of $g_0$, which lie in $G_0$, therefore lie with few exceptions in $G_\tau$ for every $\tau$: states of $g_0$ come back to $g_0$ after a time $\tau$.[^316-16]

The core of this argument is sound: the set of states of $G_0$ outside $G_\tau$ has volume zero, since the two volumes are equal and finite. Three steps are weaker than the theorem that they are to carry. First, a set can contain no region and still have a positive volume. Such is the set that remains of the interval from 0 to 1 when an interval about each rational number is removed, with lengths that add to less than 1. The wording “no region of finite extension” is therefore less than “volume zero”, although the equality of volumes gives the stronger statement at once. Second, the paper argues that the returning states are found in every small part of $g_0$, and with each of them its neighborhood, and concludes that they fill $g_0$ up to a set of total extension zero. Being found everywhere is not enough: the union of the removed intervals in the example is open and found in every part of the interval, and its length is less than 1. Third, a return after every time $\tau$, and infinitely often, needs the exceptions for countably many $\tau$ to be collected, which is the countable step of the last two subsections. The proof of (31.308) supplies all three.

The consequence is the sentence for which the paper was written. There can be no single-valued continuous function $S$ of the state “die für alle Anfangszustände eines noch so kleinen Gebietes beständig zunähme” (“that would increase continually for all initial states of any region, however small”, this book's translation).[^316-17] Zermelo gives two proofs. One uses the return: a function that has grown from below a value to above it must fall again when a neighboring state comes back. The other uses no return. If $S$ rose from every start in the region, it would rise on the whole future $G$, and so would the integral of $S$ over $G$; but $G$ changes only by states of no extension, so the integral is constant. In the modern form this is one line, under the added premise that $S$ is integrable over $\Gamma$: preservation of the measure gives $\int_\Gamma(S\circ\Phi_t-S)\,d\mu=0$, and a function that is nowhere negative and has the integral zero vanishes almost everywhere.

The paper states what this means for a gas. Walls that are elastic and pass no heat keep the molecules in the vessel, and the conservation of energy bounds their velocities. (The bound on the velocities needs a potential energy that has a lower bound; this condition is added here.) Zermelo's conclusion, printed in italics, is that in a system of any number of material points whose accelerations depend only on their positions there are no irreversible processes “für alle Anfangszustände, die ein noch so kleines Gebiet von endlicher Ausdehnung erfüllen” (“for all initial states that fill a region of finite extension, however small”, this book's translation), if coordinates and velocities stay within finite limits.[^316-18] The sentence does not exclude single starts from which something changes forever. Zermelo grants them and takes up the defense that they offer: one could assume that nature has realized just those rare starts that lead to irreversible processes, and not the others, which are mathematically more probable. “So unwiderleglich eine solche Annahme auch wäre, so wenig entspräche sie unserem Causalitätsbedürfniss und jedenfalls dem Geiste der mechanischen Naturbetrachtung selbst” (“however irrefutable such an assumption would be, it would answer just as little to our need for causality and, in any case, to the spirit of the mechanical view of nature itself”, this book's translation). Zermelo does not believe that it could satisfy anyone for long.[^316-19]

The paper also refers to the reversal argument and to the discussion in *Nature* in the winter of 1894 to 1895, which in Zermelo's view had not reached a satisfactory solution. The choice that remains is stated thus: one must give “entweder dem Carnot-Clausius'schen Princip oder aber der mechanischen Grundansicht eine principiell andere Fassung” (“either to the principle of Carnot and Clausius or else to the basic mechanical view a form different in principle”, this book's translation). The choice stands, the paper adds, “sofern man sich immer noch nicht entschliessen kann, die letztere überhaupt endlich aufzugeben” (“as long as one still cannot decide to give up the latter altogether at last”, this book's translation), the latter being the mechanical view.[^316-20] At the end the paper goes one step further: without a restriction of the initial states it is impossible on the theory as it then stood to derive the second law, and equally impossible to show that the velocity distribution of Maxwell and Boltzmann is the stationary final state that regularly sets in after some time. A detailed examination of the derivations of Boltzmann and Lorentz is left aside for the present.

#### 9. How soon?

None of the statements above names a time for a given state. The circle shows how much is missing. Take again the step $(\sqrt5-1)/2$ and the interval $I$ from 0 to $\varepsilon$. By (31.304), with $\mu(\Gamma)=1$ and $v_0=\varepsilon$, some points of $I$ are back in $I$ within $1/\varepsilon$ steps. It does not follow that a given point is. For $\varepsilon=0.1$ a computation of all first returns gives

$$\text{first return after }5,\ 8\text{ or }13\text{ steps}, \tag{31.311}$$

and the points from about 0.0098 to 0.0557, which make up 45.9 percent of the interval, need 13 steps, more than $1/\varepsilon=10$. For $\varepsilon=0.01$ the first returns take 55, 89 or 144 steps, and 31.6 percent of the interval needs more than 100. In both cases the average of the first return over the interval comes out as $1/\varepsilon$, namely 10 and 100. That the average is fixed by the volume, under a further condition on the motion, is a theorem that M. Kac proved in 1947 (§31.7); here it is a computed fact about two intervals.

### Consequence

Under three premises, a finite volume of states, a motion that preserves it and, for the statement about returns near the start, a space with a countable cover, almost every state is revisited as closely as one likes, without end. A quantity that is a function of the state and never falls must then be constant on almost every history. A finite mechanical gas in a perfect vessel is such a system, if its motion preserves volume, which for hard spheres is assumed here and not proved. Its entropy, if it is a function of the positions and velocities, cannot increase without exception.

The theorem gives a return and names no time for a given state. The count (31.304) does yield a time within which some states of a region come back, and it says nothing about which. The paper dated in Berlin in December 1895 asked for a choice between the second law and the mechanical picture. Boltzmann dated an answer in Vienna on 20 March 1896, and the answer takes up the question that the theorem leaves open: if the state returns, why has nobody seen it?

## 31.7 Vienna and Berlin, 1896. How long is a return?

### Situation

In December 1895 Ernst Zermelo had put a choice to the mechanical theory of heat. A gas in a vessel is a mechanical system with a bounded set of states if its potential energy has a lower bound, and almost every state of such a system returns as closely as one likes, provided that the motion preserves volume (§31.6, (31.308); for hard spheres this is assumed and not proved). A quantity that depends continuously on the state and never decreases along the motion is therefore constant for almost every start ((31.310)). Zermelo concluded that either the second law in its usual form or the mechanical picture had to be given up or changed.

Boltzmann's reply is dated at Vienna, 20 March 1896, and was printed in the same journal. It accepts the theorem and rejects the conclusion. A main part of the defense is a number, the time that a return takes.

> **Question.** If the state returns, why has nobody seen it?

The words are this book's. Three kinds of sentence have to be kept apart in what follows. The theorem on the fall of $H$ is a theorem about an equation for the distribution $f$ of velocities. The recurrence theorem is a theorem about the mechanical motion itself. Between them stands a statement of probability, which says how the motion behaves for the great majority of its states. Boltzmann's answer is of this third kind, and most of it is argument and estimate, not proof. The section separates what Boltzmann computed from what can be proved.

### Work

#### 1. The theorem is granted

The reply opens with older warnings by others, “Schon Clausius, Maxwell u. A.”, that the theorems of gas theory have the character of statistical truths. Boltzmann had often stressed this of Maxwell's law of velocities and had stressed in the same places that the second law, seen from the molecular theory, “ein blosser Wahrscheinlichkeitssatz ist” (“is a mere theorem of probability”, this book's translation). Papers of 1877 and 1878, a lecture of 1886, the letter to *Nature* of 1895 and the *Lectures on Gas Theory* are listed in a footnote. Zermelo's paper, he writes, shows that these works have still not been understood; he nevertheless welcomes it, as in his words the first proof that they have received any attention in Germany. Then comes the verdict on the mathematics:[^317-1]

> “Der von Hrn. Zermelo zu Anfang auseinander gesetzte Satz Poincaré's ist selbstverständlich richtig, aber dessen Anwendung auf die Wärmetheorie ist es nicht.”

In this book's translation: Poincaré's theorem, set out at the start by Mr. Zermelo, is of course correct, but its application to the theory of heat is not.

So there is no dispute about (31.308). The dispute is about what a return would look like and when it would come.

#### 2. The curve with rare humps

Boltzmann takes the quantity $H$ of the gas, subtracts its smallest value, and plots the difference against the time. The result is the “$H$-curve”. The quantity is the one of this chapter: it is large for a gas far from Maxwell's distribution and falls toward its smallest value as the gas approaches that distribution (§31.4).

Two orders of taking limits give two different curves. The distinction is stated as follows.[^317-2]

First, let the number of molecules become infinite, and let the time of the motion become very large only afterward. This is what the proof in the *Lectures* does, expressly. In the great majority of cases the curve then approaches the axis asymptotically. Poincaré's theorem is then not applicable. Boltzmann says that one sees this easily and gives no proof. This book reads the reason as follows: the theorem needs a set of states with a finite volume and a fixed number of dimensions, and infinitely many molecules provide neither.

Second, let the time become infinite while the number of molecules stays very large but finite. Then the curve has another character. It runs almost always very close to the axis. Only very rarely does it rise higher above it. Such a rise Boltzmann calls a “Buckel”, a hump, and the probability of a hump falls rapidly as its height grows.

For a finite gas the second description applies, and recurrence is part of it. If the gas starts on an enormously high hump, far from Maxwell's distribution, it will with enormous probability approach that distribution and stay very close to it for an enormously long time. If the motion is continued long enough, the curve will rise to a great hump again, and even the old state must return. In a mathematically infinite duration it returns infinitely often. Boltzmann then states a conclusion about Zermelo:[^317-3]

> “Hr. Zermelo hat daher vollständig recht, wenn er behauptet, dass die Bewegung im mathematischen Sinne eine periodische ist, aber, weit entfernt meine Sätze zu widerlegen, ist diese Periodicität vielmehr in vollster Harmonie mit denselben.”

(This book's translation: Mr. Zermelo is therefore entirely right in asserting that the motion is periodic in the mathematical sense, but this periodicity, far from refuting my theorems, is on the contrary in the fullest harmony with them.) The word “periodic” is loose. Recurrence in the sense of (31.308) means that the state comes back near its start infinitely often. It does not mean that the motion repeats itself exactly after a fixed time.

The argument needs one distinction, and Boltzmann states it. Maxwell's distribution is not a state. A state gives each molecule a definite place and a definite velocity. A distribution says how many molecules have velocities in each range, and an enormous number of states have the same one. With finitely many molecules the distribution holds only approximately. It is, however, what the far greater number of all possible states show, while the states that differ from it appreciably are a vanishing fraction. Zermelo, as Boltzmann reports the argument, holds that the number of states that finally lead to Maxwell's distribution is vanishing. Boltzmann answers that the states that *are* Maxwellian form the far greater part of all equally possible states.[^317-4] Return of one state and persistence of one distribution can both hold, because one distribution contains a huge set of states and the gas can stay inside that set for very long stretches while its state changes all the time.

A die gives a still simpler example. In 6000 throws one will get roughly 1000 of each face. The order in which they happened to come is not more probable than a run of 6000 ones. There are just many more orders with nearly equal numbers. For the same reason, says Boltzmann, the calculus of probability itself leads to the conclusion that a return of the original state is not excluded, and is even to be expected if the time is long enough, since the probability of a state very near the initial one is very small but not zero.[^317-4] Boltzmann concludes that the return of a state very near the start, again and again, apart from a few singular cases, agrees fully with the theorems of gas theory.

#### 3. Why nobody has seen it

Agreement is not yet an answer. A theory that implies that the gas will gather again in a corner of its vessel must also say why this has not been observed. Boltzmann writes that the conclusion that the mechanical foundations must be changed would be justified only if they led to some consequence that contradicts experience. For that Zermelo would have to prove that the period within which the old state must recur has an observable length. Boltzmann finds it evident in advance that this cannot be done. Take a trillion tiny balls, in the German count $10^{18}$, each moving fast, all together at the start in one corner of a vessel with perfectly elastic walls. They will in a short time be spread fairly evenly, and the time at which all their collisions have so compensated that they meet again in the same corner must be so great that nobody can live to see it.[^317-5]

The claim is modest. An appendix gives a calculation, of which Boltzmann says that it can make no claim to accuracy. What it shows is this: from Poincaré's theorem it cannot be proved that the existence in theory of a period after which the same state returns involves any contradiction with experience, because the length of that period defies every possibility of observation. The states that are observed all lie in the interval between the beginning and the end of the period, where the theorem does not forbid states that come as close as one likes to Maxwell's.[^317-5]

Other cases of the same kind stand beside Zermelo's. A mixture of hydrogen and oxygen at ordinary temperature must turn into water, since now and then two or three fast molecules will meet. A piston might for a full second not be struck by a single molecule. Neither is impossible; both are very improbable; and the waiting time for a measurable amount of water, or for a measurably lower pressure on a piston that is not too small, though far shorter than Zermelo's period, is still long enough to exclude observation.

Boltzmann adds that such effects would count against gas theory only if they failed to appear where the calculation puts them within observable times, and holds that this seems not to be so. Traces of chemical change have been found below the usual temperature of reaction, and very small bodies in a gas have been seen to move, which can come from a pressure that is now a little larger and now a little smaller on a part of their surface.[^317-25]

Boltzmann draws the comparison with a gambler:[^317-6]

> “so gleicht er einem Würfelspieler, welcher berechnet hat, dass die Wahrscheinlichkeit 1000mal hintereinander ein Auge zu werfen nicht gleich Null ist und nun schliesst, dass seine Würfel falsch sein müssen, weil ihm dieser Fall noch nie vorgekommen ist.”

In this book's translation: he is then like a dice player who has calculated that the probability of throwing an ace 1000 times in succession is not zero, and now concludes that his dice must be false, because this case has never yet happened to him. The sentence is aimed at Zermelo, who concludes from the bare necessity of a return, without computing how long it takes, that the hypotheses of gas theory must be given up or changed. The chance in the example is $6^{-1000}$. The player is wrong because the number of throws made is far below the number needed to expect such a run. To transfer the argument to a gas one needs to know that the waiting time of the gas is far longer than any observation. That is what the estimate is for.

#### 4. What Boltzmann computed

<figure id="fig31-29" class="fig gallery">
<a href="img/annalen-1896-p783-boltzmann-number.jpg"><img src="img/annalen-1896-p783-boltzmann-number.jpg" alt="Page 783 of the Annalen, 1896: Boltzmann’s integral for the number of combinations, and the remark that the time for all of them to be passed through has many “Trillionen” of digits, a trillion being 10¹⁸ here." width="1254" height="1900"></a>
<figcaption><strong>Fig. 31.29.</strong> Page 783 of the <em>Annalen</em>, 1896: Boltzmann’s integral for the number of combinations, and the remark that the time for all of them to be passed through has many “Trillionen” of digits, a trillion being 10¹⁸ here. <a href="https://archive.org/details/sim_annalen-der-physik_1896_57_4">archive.org sim_annalen-der-physik_1896_57_4, leaf 194</a></figcaption>
</figure>

The appendix takes a vessel of 1 cm³ containing air of ordinary density, about a trillion molecules. Call their number $n$, as Boltzmann does. Every molecule starts with a speed of 500 m/s. The mean distance between the centers of neighboring molecules is then about $10^{-6}$ cm. Around each center is drawn a cube of side $10^{-7}$ cm, and in the space of velocities the whole space is cut into cubes of side 1 m/s. A return is defined generously: every molecule comes back into its cube, and each component of its velocity differs from the original by not more than 1 m/s.[^317-7]

Each molecule suffers $4\cdot10^9$ collisions a second, so the gas as a whole has about $b=2\cdot10^{27}$ collisions a second. (The number of collisions is half the sum of the collisions of the single molecules, since each collision involves two.) Each collision in general moves two velocity points into other cubes. The argument then runs: by Poincaré's theorem the original state need not return before the velocity points have passed through all possible combinations of cubes.

The number of combinations is computed as a volume. The energy of the gas is fixed, so the largest speed that one molecule can have, when all the energy is on it, is $a=500\cdot10^9$ m/s. The first molecule can have any speed from 0 to $a$; the second any speed from 0 to $\sqrt{a^2-v_1^2}$; and so on to molecule $n-1$. The last molecule takes the rest of the energy and its speed is fixed. Boltzmann's $N$, which this book writes $N_{\rm cell}$, is

$$\begin{aligned}N_{\rm cell}={}&(4\pi)^{n-1}\int_0^a v_1^2\,dv_1\\&\times\int_0^{\sqrt{a^2-v_1^2}}v_2^2\,dv_2\cdots\\&\times\int_0^{\sqrt{a^2-v_1^2-\cdots-v_{n-2}^2}}v_{n-1}^2\,dv_{n-1},\end{aligned}$$

in units of one velocity cube of $(1$ m/s$)^3$ for each molecule. Two closed forms are printed, one for odd $n$ and one for even $n$. Each combination, he writes, changes on the average after $1/b$ seconds, so all will have been passed through in $N_{\rm cell}/b$ seconds. After that time all molecules but one would have their original velocities in the sense defined. The direction of the last one is not restricted, nor is the position of any center. For the state to be the old one, every center would have to return to its cube as well, so that the number would have to be multiplied by a second number of similar order of magnitude.[^317-8]

Of the size of $N_{\rm cell}/b$ the appendix states that it has “viele Trillionen Stellen” (many trillions of digits, a trillion being here $10^{18}$), and it adds a comparison. Let every fixed star visible in the best telescope have as many planets as the sun, let each planet have as many people as the earth, and let each person live a trillion years. Then the number of seconds that all of them together experience would not yet have fifty digits.[^317-8]

#### 5. The volume of the ball, and the count of digits

Both closed forms are one formula. The integral is the volume of the region $|v_1|^2+\cdots+|v_{n-1}|^2\le a^2$, a ball of radius $a$ in $d=3(n-1)$ dimensions. The computation of §28.8 gave the derivative of the volume of a ball in $d$ dimensions with respect to the square $\epsilon$ of its radius, namely $\pi^{d/2}\epsilon^{d/2-1}/\Gamma_{\rm E}(d/2)$, where $\Gamma_{\rm E}$ is Euler's gamma function. Integrating from $\epsilon=0$ to $a^2$ and using $\Gamma_{\rm E}(d/2+1)=(d/2)\,\Gamma_{\rm E}(d/2)$ gives

$$N_{\rm cell}=\frac{\pi^{d/2}a^d}{\Gamma_{\rm E}(d/2+1)},\qquad d=3(n-1), \tag{31.361}$$

with $a$ in units of 1 m/s. For odd $n$ the exponent $d/2$ is an integer and $\Gamma_{\rm E}(d/2+1)=(d/2)!$, which is Boltzmann's first form. For even $n$ the half-integer value of $\Gamma_{\rm E}$ brings in the product of the odd numbers up to $3(n-1)$, which is the second. Both forms agree with (31.361).

The number of digits follows from the logarithm. Stirling's formula, $\ln\Gamma_{\rm E}(x+1)=x\ln x-x+O(\ln x)$, applied to (31.361) with $x=d/2$, gives for large $n$

$$\begin{aligned}\log_{10}N_{\rm cell}&\simeq\frac{3n}{2}\log_{10}\!\Bigl(\frac{2\pi e\,a^2}{3n}\Bigr)\\&=\frac{3n}{2}\log_{10}\!\Bigl(\frac{2\pi e}{3}\,500^2\Bigr),\end{aligned} \tag{31.362}$$

since $a^2=n\,(500)^2$. Each molecule contributes 9.230 digits, and with $n=10^{18}$ this is $\log_{10}N_{\rm cell}\approx9.23\cdot10^{18}$. The value is this book's; the appendix, pp. 782–784, prints no such figure. Dividing by $b$ removes $\log_{10}b\approx27.3$ from the logarithm, that is, 27.3 digits out of $9.2\cdot10^{18}$. The waiting time, in seconds or in years, has $9.2\cdot10^{18}$ digits to the accuracy shown. The positions add more. If each center may be anywhere in the vessel, each must hit its cube of $10^{-21}$ cm³ out of 1 cm³, and the further factor has $2.1\cdot10^{19}$ digits, about 2.3 times as many as the velocity factor. This too is this book's estimate, in the sense of Boltzmann's “similar order of magnitude”.

One more figure gives the other end of the scale. If the gas starts with every molecule at the same speed and spread fairly evenly, then, Boltzmann states, Maxwell's distribution is very nearly reached after a hundred millionth of a second, in which each molecule has had $4\cdot10^9\cdot10^{-8}=40$ collisions.[^317-9] The estimated approach takes $10^{-8}$ s. The estimated return takes a number of seconds so long that the count of its digits is itself a number of 19 digits. Boltzmann ends the appendix with the two sides together: such theorems have in theory only the character of theorems of probability, and are in practice the same as laws of nature (“praktisch mit Naturgesetzen gleichbedeutend”, this book's translation).[^317-26]

#### 6. What the estimate assumes, and Zermelo's answer

<figure id="fig31-30" class="fig gallery">
<a href="img/annalen-1896-p793-zermelo-reply.jpg"><img src="img/annalen-1896-p793-zermelo-reply.jpg" alt="Page 793 of a later volume of the Annalen, 1896: the opening of Zermelo’s answer to Boltzmann." width="1198" height="1900"></a>
<figcaption><strong>Fig. 31.30.</strong> Page 793 of a later volume of the <em>Annalen</em>, 1896: the opening of Zermelo’s answer to Boltzmann. <a href="https://archive.org/details/sim_annalen-der-physik_1896_59_4">archive.org sim_annalen-der-physik_1896_59_4, leaf 122</a></figcaption>
</figure>

The quotient $N_{\rm cell}/b$ is not a theorem about the time of a return. It rests on three suppositions. The motion passes through every combination of cubes before it repeats any. It reaches a new combination once in every $1/b$ seconds. And only velocities count. Poincaré's theorem gives none of this. It says that a state returns; it does not say that the state has first visited every other. A motion can have an enormous number of states and return quickly. In the ring of 12 cells of §28.3, with 100 balls, there are $120^{100}$ states, a number of 208 digits, and every one of them returns after exactly 12 ticks. The number of states alone therefore fixes no time of return. What the estimate shows is narrower. The theorem by itself cannot yield a contradiction with observation, because it names no time, and the picture behind the estimate, in which collisions carry the gas from combination to combination without system, gives a time beyond any observation. That is a ground for not rejecting the mechanical picture. It is not a proof that the gas takes so long.

Zermelo's reply is dated at Berlin, 15 September 1896. It reads Boltzmann's as a confirmation more than a refutation, since the theorem and its application to a closed gas are both admitted. It also grants the long period: with the enormous number of molecules in a finite volume, the mean duration of Poincaré's periods will be too great for direct observation of the periodicity to be expected. But the number in the appendix is not accepted as decisive:[^317-10]

> “Nur seine numerische Abschätzung (p. 782—784), der er einen einzelnen exceptionellen Anfangszustand, eine ganz bestimmte Combination der Molecüle zu Grunde legt, kann ich hier nicht für maassgebend halten; handelt es sich doch in der Praxis immer nur um den „physikalischen Zustand“, der durch sehr viel verschiedene Combinationen verwirklicht werden und darum auch sehr viel früher wiederkehren kann.”

In this book's translation: only the numerical estimate, which rests on one single exceptional initial state, one perfectly definite combination of the molecules, can I not regard here as decisive; in practice it is always only a matter of the “physical state”, which can be realized by very many different combinations and therefore can also recur much earlier. Zermelo adds that for the purpose of the paper it was already enough to show the return of any other state with the same or a smaller value of the entropy.

Part of the objection can be computed. A physical state is a set of exact states. On Boltzmann's account the far greater number of states are Maxwellian, so that the exact state changes with each collision while the distribution stays the same for enormously long times. For an uneven physical state it is otherwise. Take as the set all states with every molecule in one half of the vessel. If the positions of the molecules are spread evenly and independently over the vessel, this set has the fraction $2^{-n}$ of the volume, and $2^n$ has $3.0\cdot10^{17}$ digits. The number of digits of $N_{\rm cell}/b$ is about 31 times as large, and yet $3.0\cdot10^{17}$ digits, read as a time in any unit, would still lie beyond observation. Zermelo's reply also separates probability from duration: “nach meiner Auffassung” they are “nicht identisch” (in the author's view, probability and duration of a state are not the same thing; this book's translation).[^317-11] Here too the figure is a ratio of volumes and not a time. To read it as a waiting time one needs the premise that the share of time which the gas spends in a set equals the share of volume of the set, which has not been proved here. How long a return takes depends on which return is meant, and Zermelo's reply names the sharper question: the return not of the old exact state but of a state with the same or a smaller entropy.

Zermelo goes further. Some functions of the state may have periods that still escape every observation, and the entropy function may well be one of them. Such a function may *seem* to increase steadily, because its descending branch, which exists in theory, begins so late that it does not count in practice. It does not yet follow, Zermelo continues, that there are functions for which always the rising part alone shows, as a mechanical counterpart of the entropy would require.[^317-10]

#### 7. A bound, January 1897

Boltzmann returned to the theorem in a paper presented to the Vienna Academy at its session of 7 January 1897. It is read here in the reprint of 1909; the first printing was not opened. The paper grants the theorem again and takes care over the proof:[^317-12]

> “Natürlich habe ich damit keineswegs dem von Hrn. Zermelo am zitierten Orte gegebenen Beweise des Poincaréschen Satzes zugestimmt.”

(Naturally I have by no means thereby assented to the proof of Poincaré's theorem given by Mr. Zermelo in the place cited; this book's translation.) The premises are stated: the equations of motion have one and only one solution from each start, the motion can be run backward, and Liouville's theorem holds. The result is then given in a form that names a time. Let the starts be all points of a finite region $g_0$, of volume $\gamma$, and let no coordinate or momentum of any of them ever become infinite, so that there is a finite volume $V$ outside which no later state lies. In the first of two cases the states of infinitely many of the systems lie in $g_0$ at every later moment. In the second, that ceases after a finite time $\tau$, by which all the states have left $g_0$, and then states must be in $g_0$ again after a time shorter than $V\tau/\gamma$.[^317-13]

The paper proves this by a count of the same kind as that of §31.6 (reprint, pp. 588–591). Boltzmann takes the first whole number above $V/\gamma$ and follows $g_0$ through that many steps of length $\tau$. The regions reached cannot lie in the volume $V$ without two of them sharing a part. Liouville's theorem moves those two back in time until one of them is $g_0$, which gives states of $g_0$ that return. The bound so reached on p. 591 is that whole number times $\tau$; the statement on p. 592 has $V\tau/\gamma$. The proof below follows the same steps with the premises and letters of §31.6. Write $\Gamma$ for the region outside which no state lies, $r_0$ for the region of starts, $v_0=\mu(r_0)>0$ for its volume, and suppose that the motion $\Phi_t$ is defined for all times, can be inverted, and preserves volume (31.303). Suppose also that $\mu(\Gamma)$ is finite and that the overlap $r_0\cap\Phi_\tau r_0$ has volume zero. Let $m$ be the largest whole number not above $\mu(\Gamma)/v_0$. Then $(m+1)v_0>\mu(\Gamma)$, and by (31.304) two of the $m+1$ regions $r_0,\Phi_\tau r_0,\dots,\Phi_{m\tau}r_0$ overlap in a set of positive volume, say those with the numbers $i<j$. Apply $\Phi_{-i\tau}$, which preserves volume. With $k=j-i\le m$,

$$\mu\bigl(r_0\cap\Phi_{k\tau}r_0\bigr)>0,\qquad k\tau\le\frac{\tau\,\mu(\Gamma)}{v_0}. \tag{31.363}$$

Each state in this overlap has come from a state of $r_0$ in the time $k\tau$. So the states $\Phi_{-k\tau}(r_0\cap\Phi_{k\tau}r_0)$, a set of the same positive volume, start in $r_0$ and are in $r_0$ again after the time $k\tau$. The premise on $r_0\cap\Phi_\tau r_0$ forces $k\ge2$ and means that all of these states, apart from a set of volume zero, were outside $r_0$ at time $\tau$: they have come back and have not merely stayed. Boltzmann's condition, that after $\tau$ no state of the region is any longer in it, gives this premise.

The statement on p. 592 has “kürzer als”, shorter than. The count (31.363) gives “at most”, and equality can occur: an arc of length $1/10$ of a circle, turned by $1/10$ at each step, has images that fill the circle without gaps, and its points return after exactly 10 steps.

The bound has three limits. First, it is a bound for *some* states of the region, a set of positive volume, and not for one given state or one given gas. The circle of §31.6 shows the difference in numbers: there part of an arc needs more steps for its first return than the bound allows to the states of which the theorem speaks. Second, the bound is only as good as the premises: the region must be bounded and the volume conserved. Third, the estimate of 1896 has the form of this bound and is not proved by it. Take for $r_0$ one velocity cube for each molecule, with positions unrestricted. Then $\mu(\Gamma)/v_0$ is of the size of $N_{\rm cell}$ (the exact ratio depends on how volume is measured on the surface of fixed energy), and (31.363) reads $k\tau\lesssim N_{\rm cell}\,\tau$. The quotient $N_{\rm cell}/b$ results for $\tau=1/b$. But $1/b$ is the mean time between collisions in the whole gas, not a time after which every state of $r_0$ has left it, so the premise is not established. Boltzmann's own comment calls his number of 1896 a numerical upper limit for the return time in one particular case, and adds that Zermelo's argument gives no such limit, because it contains no time $\tau$ after which the states have left the region.[^317-13] The two descriptions of the number differ. The appendix of 1896 says that the state need not return before all combinations have been passed through; the paper of 1897 calls the number an upper limit.

The paper also disputes Zermelo's argument from the volumes of regions, and says that there can be no doubt that Zermelo's proof can be completed, since the theorem is correct.[^317-14] §31.6 gives a proof with every premise, which does not rest on either text.

#### 8. An urn of 1907: the curve made into theorems

The curve with rare humps was a description. Eleven years after the exchange, in 1907, P. and T. Ehrenfest gave a model in which such behavior follows from a rule of chance, leaning, as they note, on Boltzmann's letters to *Nature*. Balls numbered 1 to $N$ are shared between two urns, and a sack holds $N$ lots with the same numbers. After each unit of time a lot is drawn and put back, and the ball with that number jumps to the other urn.[^317-15] The mechanics is replaced by the draw. Let $k$ be the number of balls in the first urn. Then

$$\begin{gathered}P(k\to k-1)=\frac kN,\\P(k\to k+1)=\frac{N-k}{N},\\\pi_k=2^{-N}\binom Nk .\end{gathered} \tag{31.364}$$

The third expression is the chance of $k$ when each ball is in one urn or the other with probability $\tfrac12$, independently of the rest. A step leaves this law unchanged, and more is true. Since $\binom Nk(N-k)=\binom N{k+1}(k+1)$,

$$\pi_k\,P(k\to k+1)=\pi_{k+1}\,P(k+1\to k). \tag{31.365}$$

If $k$ has the law $\pi_k$, a step up across one boundary is exactly as probable as a step down across it. Summing (31.365) over the two neighbors of $k$ shows that a chain started with the distribution $\pi_k$ keeps it. This is the *steady chain*, and the statements below on visits refer to it. The difference between the numbers in the two urns, $|2k-N|$, plays the part of $H$: it is zero for an even split and largest with all balls in one urn. It is the quantity that the authors plot, under the letter $\Delta$.

**The two directions of time.** Apply (31.365) once for each step of a path $k_0,k_1,\dots,k_L$. Then

$$\begin{aligned}&\pi_{k_0}P(k_0\to k_1)\cdots\\&\qquad P(k_{L-1}\to k_L)\\&=\pi_{k_L}P(k_L\to k_{L-1})\cdots\\&\qquad P(k_1\to k_0).\end{aligned} \tag{31.366}$$

A record of the steady chain run backward has the same chance as the record run forward. The steady chain has no direction in time.

**Humps.** Take $k>N/2$ and ask what a visit to $k$ looks like. The next step goes down with chance $k/N$. By (31.366) the step that led there came from below with the same chance. Given the present number, the past and the future of the chain are independent. Therefore the chance that a visit to $k$ is a top, with both neighbors lower, is

$$\Bigl(\frac kN\Bigr)^2, \tag{31.367}$$

the chance that it is a bottom is $(1-k/N)^2$, and the chance that the chain is on the way up or down is $2(k/N)(1-k/N)$. For $N=100$ and $k=75$ the three are $9/16$, $1/16$ and $6/16$.


<figure id="fig31-31" class="fig drawn">
<a href="fig/urn-peak.svg"><img src="fig/urn-peak.svg" alt="Above, the mean number of balls before and after a visit to 75 falls toward 50 on both sides, inside a band. Below, the chance that a visit to a height is a top rises with the height and is 9/16 at 75." width="600" height="900"></a>
<figcaption><strong>Fig. 31.31.</strong> Modern reconstruction. The steady urn model with 100 balls, not a gas. Above: mean and range from 10% to 90% at each step before and after a visit to k = 75, computed exactly. The two sides are mirror images. Below: the chance that a visit to height k is a top, a bottom or a point on a slope. </figcaption>
</figure>
Here a difficulty that Zermelo had raised can be worked out in numbers. Boltzmann's view, as Zermelo understood it, was that a start with a large value of $H$ is as a rule a maximum of the curve. But any state reached later can be made a new start. The curve would then have to consist from some height upward of maxima only, “was widersinnig ist” (“which is absurd”, this book's translation).[^317-16] Boltzmann's answer of 16 December 1896 was that the small ordinates, which are almost all there are, are of course not maxima by preference. Ordinates of quite unusual size are mostly maxima, and the more probably the larger they are, because humps become so much rarer as their height grows.[^317-17] The urn shows the same thing exactly: the chance $(k/N)^2$ of a top grows with the height and never reaches 1 short of $k=N$. At $k=75$ the top is therefore the usual case without being the only one. The authors of the model computed these proportions in 1907 and drew two conclusions, set as theses:[^317-18]

> “I. Die Δ-„Kurve“ geht von jedem ihrer höher gelegenen Punkte in der Regel abwärts. II. Diese Aussage gilt — und das klingt zunächst besonders paradox — ebensowohl, wenn man die fertige „Kurve“ von links nach rechts, als wenn man sie von rechts nach links durchläuft.”

(The Δ “curve” goes downward as a rule from each of its higher points. This statement holds, and this sounds particularly paradoxical at first, just as well when one runs through the finished “curve” from left to right as from right to left; this book's translation.)

The same model shows what Zermelo's other remark gets right. To every increase, Zermelo wrote, there corresponds a later decrease, so that the two are equally probable.[^317-19] In the urn that is exactly true, by (31.365). It is also true that a chain found at $k=75$ takes its next step down with the chance $3/4$. The two agree because the chain is at $k=74$ about 2.9 times as often as at $k=75$. It rises from 74 with the chance $26/100$ and falls from 75 with the chance $75/100$, and the two passages are equally frequent. A statement about all steps and a statement about the steps from a high state are different statements.

**Rare humps.** How rarely is the chain far from the even split? The variance of $k$ under $\pi_k$ is $N/4$, as a sum of $N$ independent choices of $0$ or $1$. Hence, for every $\lambda>0$,

$$\sum_{|k-N/2|\ge\lambda}\pi_k\;\le\sum_k\frac{(k-N/2)^2}{\lambda^2}\,\pi_k=\frac{N}{4\lambda^2}. \tag{31.368}$$

For $N=10^{18}$ balls the chance of a departure of one part in a thousand, $\lambda=10^{15}$, is at most $2.5\cdot10^{-13}$. The bound is far above the true chance. For $N=100$ and $\lambda=25$ it gives $0.04$, while the exact sum is $5.6\cdot10^{-7}$.

**The return time.** The model also gives the time of return, and here a proof replaces an estimate. The mean number of steps from $k$ back to $k$ is

$$r_k=\frac1{\pi_k}. \tag{31.369}$$

A general form of this rule, for stationary random sequences under a condition that the chain here meets, was proved by M. Kac in 1947.[^317-20] For the urn it needs only a few lines.

*Proof.* Fix the target $k$, and let $u_j$ be the mean number of steps from $j\ne k$ until the chain first reaches $k$; put $u_k=0$. These means are finite, because from every $j$ the chance of reaching $k$ within $N$ steps is at least $N^{-N}$. Looking at the first step gives, for $j\neq k$, $u_j=1+\sum_lP(j\to l)\,u_l$. For $j=k$ the same right side is the mean return time $r_k$. Both cases are contained in

$$u_j+r_k\,\delta_{jk}=1+\sum_lP(j\to l)\,u_l ,$$

where $\delta_{jk}$ is 1 for $j=k$ and 0 otherwise. Multiply by $\pi_j$ and add over $j$. On the right, $\sum_j\pi_jP(j\to l)=\pi_l$, so the right side is $1+\sum_l\pi_lu_l$. On the left, the sum is $\sum_j\pi_ju_j+\pi_kr_k$. The two sums over $u$ cancel, and $\pi_kr_k=1$. ∎

For $N=100$ the two cases that stand for Zermelo's two kinds of return are these. The state with all balls in one urn, $k=100$, returns after $2^{100}\approx1.27\cdot10^{30}$ steps on the average. The even split, $k=50$, returns after $2^{100}/\binom{100}{50}\approx12.6$ steps. The extreme state returns so seldom because its weight is small, and the common state returns so soon because its weight is large. Every state returns, with certainty, and the humps are rare. These are theorems about the model. Two features of it are worth keeping in view. The number $k$ changes parity at each step, so the chance of $k$ at step $t$ does not tend to $\pi_k$; $\pi_k$ is the law that one step leaves unchanged and the reciprocal of the mean return time. And the rule that a ball is chosen afresh at each step is put in, not derived from any motion. The urn is not a gas.


<figure id="fig31-32" class="fig drawn">
<a href="fig/urn-returns.svg"><img src="fig/urn-returns.svg" alt="Mean return time against number of balls on a logarithmic scale. The state with all balls in one urn climbs along a straight line to 1.27·10³⁰ steps; the even split stays below 13 steps." width="600" height="600"></a>
<figcaption><strong>Fig. 31.32.</strong> Modern reconstruction. The urn model, not a gas: the mean number of steps until a state returns, 1/πₖ, where πₖ is the steady chance of the state, for the state with all balls in one urn and for the even split, computed for N from 4 to 100. </figcaption>
</figure>
#### 9. Boltzmann's own finite model, 1898

In 1898 Boltzmann gave a finite model in the *Mathematische Annalen*, in order to treat the properties of the curve “unabhängig von ihrer wärmetheoretischen Bedeutung” (independently of their thermal meaning, this book's translation). It starts from an elementary problem of chance. An urn holds equal numbers of white and black balls. Make $2N+1$ draws, returning the ball each time. Choose an even number $n$ smaller than $2N+2$, and let $a_k$ be the number of white balls in the $n$ draws beginning with draw $k$. Plot, over the point $x=k/n$, the ordinate

$$y=\Bigl|1-\frac{2a_k}{n}\Bigr| .$$

It is near zero for an even mixture and equal to 1 for a run of one color. Both $n$ and $N/n$ are to be very large. Then almost everywhere $y$ is close to zero, but there are places where the curve stands a finite distance above the axis, which Boltzmann again calls humps.[^317-21]

The number of these places can be counted. With $N=1000\cdot2^n$, a window of $n$ black draws is expected about 2000 times among all the draws, and a window of $n$ white draws about 2000 times. Boltzmann concludes that the greatest hump, of height 1, occurs about 4000 times. The count is of points with $y=1$. A longer run of one color, of length $n+j$, gives $j+1$ neighboring points, and the average length of such a stretch of points is 2. So by this book's count the 4000 points form about 2000 separate humps.[^317-21]

The shape of a hump is then computed. The curve jumps by $2/n$ at most from one point to the next, over a step of $1/n$, so that it has no tangent in the strict sense. Over $l$ steps, with $l$ large compared with 1 and smaller than $n$, it has a mean direction, which Boltzmann calls the “Quasitangente”. From a point with $y=1$ the window loses $l$ black draws and gains $l$ new ones, of which about half are white, so that the ordinate falls by about $l/n$ while the abscissa grows by $l/n$: a line at 45 degrees. Boltzmann states that other heights can be treated in a similar way. The computation is this book's. Given $a_k=a$, the $l$ draws that leave the window are any $l$ of its draws with equal chance and hold $la/n$ white balls on the average; the $l$ new draws are independent of the window and hold $l/2$. Hence

$$\begin{gathered}\mathsf E\Bigl[1-\frac{2a_{k+l}}{n}\,\Big|\,a_k=a\Bigr]\\=\Bigl(1-\frac{2a}{n}\Bigr)\Bigl(1-\frac ln\Bigr),\\0\le l\le n.\end{gathered} \tag{31.370}$$

As long as the fluctuations do not carry the signed ordinate of (31.370) across zero, which for a finite height and large $n$ is very improbable, the mean direction of $y$ has the slope $-y$. The same computation holds for a step $l$ toward smaller $k$, with the draws at the two ends of the window exchanging their parts. So the curve descends on the average in both directions from a point of height $y$. Boltzmann states the symmetry in words:[^317-22]

> “Es kann nicht möglich sein zu beweisen, dass sie eine Eigenschaft für wachsende Abscissen, nicht aber eben so gut für abnehmende besitze.”

(It cannot be possible to prove that it has a property for increasing abscissas but not just as well for decreasing ones; this book's translation.)

A point of given height can then lie in three positions, and the paper lists them. It can be on the top of a hump. It can be so near a top that the curve still rises for a few steps on one side or both, but falls over the larger distance. Or it can lie on a hump that rises, a finite distance away, to the same height or higher. Because humps become rare so fast with their height, the third case is vanishingly rare.[^317-22] Zermelo had asked how a maximum is to be understood, and had observed that one must give the maxima a certain width. In this model the answer is that almost every high point is at a top or within a short distance of one, on a scale large compared with one step. Zermelo had gone on to say that a top of some width would mean a value that stays nearly unchanged for a while, whereas in experience an equalization starts the faster, the larger the difference. By (31.370) the tops of the lottery curve are not flat on that scale: the higher the point, the steeper the mean fall. This last remark is this book's.

### Consequence

Both sides granted Poincaré's theorem. What is left of the objection from recurrence is above all a question of size. Boltzmann's number, about $9\cdot10^{18}$ digits in this book's computation, is a count of combinations of velocities divided by a rate of collisions; it is an estimate with suppositions and not a theorem. The bound of January 1897 is a theorem, about some states of a region and not about a given one. The urn of 1907 shows that a curve with rare humps and a fall from its high points toward the minimum can be derived in full once a rule of chance replaces the mechanics. What is missing for a real gas is a proof that the mechanics behaves like the rule of chance.

Another objection of Zermelo's is of a different kind, and a count of states does not answer it. It is put toward the end of the reply of September 1896: the concept of probability contains nothing about time, so that nothing about the direction of a process can be drawn from it. Any such derivation can be applied with the same right to the reversed process, by exchanging the initial and the final state.[^317-23] The steady urn agrees: by (31.366) its records have no direction. Earlier in the same reply the question is put directly. Why, in a system left to itself, does one see only the increase of entropy and the leveling of differences of temperature and concentration, and never the opposite?[^317-19] Zermelo offers, in place of Boltzmann's one player, a pair of players. Both notice that their dice favor the ace in the first 600 throws and behave normally later. One finds this in order, because the laws of chance take effect only in the long run. The other says the dice must be loaded and wear themselves normal by use. Zermelo sides with the second.[^317-24] For Zermelo an improbable beginning is not explained by probability; it has to be put in as a new assumption.

## 31.8 Vienna and Berlin, 1896–1898. The improbable beginning

### Situation

Boltzmann dated a second reply to Zermelo at Vienna on 16 December 1896. The *Annalen* printed it in volume 60, of 1897, on pages 392 to 398.[^318-1]

One question, which Zermelo had pressed in the reply of September 1896, leads back to the start: why does a system left to itself show the increase of entropy and never the decrease (§31.7)? Why should the state be improbable there? A count of states does not answer this. The urn of §31.7 shows the difficulty in a model: by (31.366) the records of the steady chain have no direction. A direction of time therefore has to come from a statement that the count does not contain.

Planck, at Berlin, held the other position. §31.1 showed how Planck obtained the second law from one proposition of experience, without atoms, and stated it for every natural process. The questions of this section are two. Where does the direction of time come from, if the laws of the motion have none? And who, at the end of these years, holds the law without exception, and on what ground?

### Work

#### 1. The assumption called A

<figure id="fig31-33" class="fig gallery">
<a href="img/annalen-1897-p392-boltzmann-assumption.jpg"><img src="img/annalen-1897-p392-boltzmann-assumption.jpg" alt="Page 392 of the Annalen, 1897: Boltzmann’s reply, with his assumption A." width="1182" height="1900"></a>
<figcaption><strong>Fig. 31.33.</strong> Page 392 of the <em>Annalen</em>, 1897: Boltzmann’s reply, with his assumption A. <a href="https://archive.org/details/sim_annalen-der-physik_1897_60_2">archive.org sim_annalen-der-physik_1897_60_2, leaf 201</a></figcaption>
</figure>

The first section of the reply states an assumption.[^318-2]

> Der 2. Hauptsatz wird mechanisch durch die natürlich unbeweisbare Annahme *A* erklärt, dass das Universum, wenn man es als mechanisches System auffasst, oder wenigstens ein sehr ausgedehnter, uns umgebender Theil desselben von einem sehr unwahrscheinlichen Zustande ausging und sich noch in einem solchen befindet.

(This book's translation: The second law is explained mechanically by the assumption *A*, which of course cannot be proved, that the universe, if one regards it as a mechanical system, or at least a very extensive part of it which surrounds us, started from a very improbable state and is still in such a state.)

The assumption is applied to a smaller system of bodies which is suddenly cut off from the rest of the world, in the state in which it then is. By virtue of assumption A, the cut-off system is often in a very improbable state at the beginning. As long as it stays closed, it passes into more and more probable states. The opposite history, a closed system which is in thermal equilibrium at the start and then moves perceptibly away from it, has according to Boltzmann an improbability that borders on impossibility.[^318-2]

The assumption answers one of Zermelo's arguments. Zermelo had reasoned that any possible state can be produced and then made the initial one by isolating the system. What an argument from probability says of the initial state must then hold of every state of the curve of *H* that lies as high, and all of these would have to be maxima. Boltzmann's answer is that the system in question is not an arbitrary one. It is taken from the present state of the world, and by assumption A this gives its initial state an advantage over its later states.[^318-3]

The assumption also has a stated status. It is, the reply says,

> die nach den Gesetzen der Mechanik begreifliche physikalische Erklärung der Besonderheit der Anfangszustände [...] oder besser ein einheitlicher, diesen Gesetzen entsprechender Gesichtspunkt, der die Art der Besonderheit des Anfangszustandes in jedem speciellen Falle voraussagen lässt; denn niemand wird verlangen, dass man das letzte Erklärungsprincip selbst wieder erkläre.

(This book's translation: the physical explanation, intelligible according to the laws of mechanics, of the special character of the initial states [...] or better a unifying point of view, in agreement with these laws, which allows one to predict in each particular case in what way the initial state is special; for no one will demand that the last principle of explanation be itself explained in turn.)[^318-4]

Three statements have to be kept apart. Assumption A is a statement about the world, and Boltzmann calls it unprovable. The passage of a closed system to more probable states is asserted as its consequence. That A may stand as the last principle of an explanation is Boltzmann's judgment about what an explanation may end in. The letter is the reply's own label; this assumption A is not the Condition A of §31.3, which concerns the directions of two molecules after a collision.

#### 2. Without the assumption: both directions of time

The reply next says what would happen without assumption A. Suppose that nothing is assumed about the present state of the universe. Then one should expect the cut-off system to be in thermal equilibrium already at the moment of separation. Some cases remain in which it is not.[^318-5]

> Unter den wenigen Fällen, wo dies nicht eintreffen würde, wären solche am häufigsten, wo der Zustand des Systems, wenn man ihn in der Zeit (immer im abgetrennten Zustande) vor- oder rückwärts verfolgt, sich fast augenblicklich einem wahrscheinlicheren nähert.

(This book's translation: Among the few cases in which this would not occur, the most frequent would be those in which the state of the system, if one follows it forward or backward in time (always in the separated condition), almost instantly approaches a more probable one.)

The statement is symmetric: forward or backward. It is made about a mechanical system, and these pages give no proof of it. A footnote of the appendix refers to Boltzmann's papers of 1868 to 1877 for proofs of propositions stated above without proof, and names Liouville's theorem as the tool; whether the two-sided statement is among those propositions is left open here.[^318-6] In the urn of §31.7 the corresponding statement can be proved in a few lines. This proof is modern, and it is a proof about the urn and not about a gas.

The premises are these. There are $N\ge2$ balls in two urns, the number $k$ in one urn changes by the rule (31.364), and the chain is the steady one, in which $k$ has the distribution $\pi_k$ at every time. Let $k_t$ be the number after $t$ steps, and let $\mathsf E[\,\cdot\mid k_t=k]$ be the mean over all histories of the steady chain that have the value $k$ at time $t$. One step forward changes $k$ by $-1$ with chance $k/N$ and by $+1$ with chance $(N-k)/N$. Therefore

$$\begin{aligned}\mathsf E\bigl[k_{t+1}-\tfrac N2\,\big|\,k_t=k\bigr]&=k-\frac{N}{2}+\frac{N-k}{N}-\frac kN\\&=\Bigl(1-\frac2N\Bigr)\Bigl(k-\frac N2\Bigr).\end{aligned}$$

The distance from $N/2$ is multiplied in the mean by $1-2/N$ at each step, whatever the present value is. The next step depends only on the present number, so the same factor applies again at each later step. For the past one uses (31.366): a path of the steady chain is exactly as probable as the same path run backward. Hence the numbers before time $t$, given $k_t=k$, are distributed like the numbers after it. Both cases are contained in one formula, for every $m\ge0$:

$$\begin{gathered}\mathsf E\bigl[k_{t\pm m}\,\big|\,k_t=k\bigr]-\frac N2\\=\Bigl(1-\frac2N\Bigr)^{m}\Bigl(k-\frac N2\Bigr).\end{gathered}\tag{31.421}$$

For $N\ge3$ the factor lies between 0 and 1. A present value away from $N/2$ is therefore surrounded, in the mean, by values nearer to $N/2$, both later and earlier. With $N=100$ and $k=75$ the mean is 70.4 ten steps away and 53.3 a hundred steps away, on either side.

Equation (31.421) speaks of a mean over histories. It does not say that a particular history was nearer to $N/2$ before. It needs the steady chain for its backward half.

#### 3. What an improbable start gives, and what it does not

How much does an improbable start prove for a mechanical system? Let the motion $\Phi_t$ be defined for all times and preserve a weight $\mu$ on the possible states, with total weight 1, as volume is preserved in (31.303). Let $\mathcal N$ be a set of states of low entropy, so that $\mu(\mathcal N)$ is very small. The starts whose state at time $t$ lies in $\mathcal N$ form the set $\Phi_t^{-1}\mathcal N=\Phi_{-t}\mathcal N$. Preservation of the weight gives, for every $t$ of either sign, as in (28.126),

$$\mu\bigl(\Phi_t^{-1}\mathcal N\bigr)=\mu(\mathcal N).\tag{31.422}$$

A rare set is as rare at each time. At any fixed moment only a share $\mu(\mathcal N)$ of all starts shows low entropy. In the urn with 100 balls, the set of numbers that differ from 50 by 25 or more has the weight $5.6\times10^{-7}$ in the steady chain, at every time.

Equation (31.422) contains no direction. It reads the same for $t$ and for $-t$. A direction enters with a further premise, that the actual start lies in $\mathcal N$. Assumption A is a premise of this kind.

In the urn the effect of such a premise can be computed. Put all $N$ balls into one urn at time 0 and let the chain run. Nothing is then defined before time 0, and the same one-step factor gives

$$\begin{gathered}\mathsf E[k_t\mid k_0=N]=\frac N2\Bigl[1+\Bigl(1-\frac2N\Bigr)^{t}\Bigr],\\t\ge0.\end{gathered}\tag{31.423}$$

For $N=100$ the mean is 56.6 after 100 steps, and it falls at every step. This history has a direction, and the direction comes from the prescribed start. In the terms of the model, a prescribed start does what assumption A is meant to do for the world. This comparison is this book's use of the urn; the reply of 1896 does not mention the urn.

What follows from that premise? One would like to show that a system which starts in $\mathcal N$ is, after a time $t$, very probably outside $\mathcal N$. The quantity wanted is the share, among the starts in $\mathcal N$, of those which are outside at time $t$. Equation (31.422) does not fix it. The starts in $\mathcal N$ are a share $\mu(\mathcal N)$ of all starts, and a statement about all starts allows any behavior on so small a share. The example of §28.3, of balls that all move parallel to a partition and do not act on one another, preserves the weight and never leaves its state of low entropy. Two further premises are therefore added here. Together they are sufficient for the conclusion, and either can fail.

First, the actual start must be typical among the starts in $\mathcal N$, as measured by $\mu$, and not one specially arranged, such as a state obtained by reversing all velocities (§28.3). Secondly, the motion of the system in question must carry most of the starts in $\mathcal N$ out of $\mathcal N$ within the time of observation. The second is a property of the particular motion. The reply asserts that the cut-off system passes to more probable states; it proves this for no motion of molecules, and (31.422) cannot supply the proof. That is the exact gap between assumption A and the law of experience.

#### 4. The chances, and the order of the limits

All of this uses probabilities for one world and for one vessel of gas. What justifies that? The second section of the reply begins with the answer that nothing proves it: “Die Anwendbarkeit der Wahrscheinlichkeitsrechnung auf einen bestimmten Fall kann natürlich niemals exact bewiesen werden” (this book's translation: the applicability of the calculus of probability to a particular case can of course never be proved exactly). The comparison that follows is taken from insurance. If of 100,000 objects of a kind about 100 are destroyed by fire each year, one cannot conclude with certainty that the same will happen next year. If the same conditions lasted for $10^{10^{10}}$ years, it would often happen that all 100,000 burn on one day, and often that not one is damaged in a whole year. Yet every insurance company trusts the calculus.[^318-7]

The claim can be checked in a model. Let the 100,000 objects burn independently, each with the chance $1/1000$ in a year, spread evenly over 365 days. Independence is a premise of this model; the reply does not state one. The chance that all of them burn on a given day is then about $10^{-556{,}229}$, and the chance that none burns in a given year is about $10^{-43}$. In $10^{10^{10}}$ years the mean number of days on which all burn is about $10^{9{,}999{,}443{,}773}$. The word “often” is justified in the model, and in a century of it neither event is to be expected. These figures are this book's.

For molecules the reply draws the same conclusion with a reservation:[^318-8]

> Die Annahme, dass diese seltenen Fälle in der Natur nicht zur Beobachtung kommen, ist nicht strenge beweisbar (strenge beweisbar ist das ganze mechanische Bild nicht)

(This book's translation: The assumption that these rare cases do not come under observation in nature cannot be proved rigorously (the whole mechanical picture cannot be proved rigorously).) Boltzmann holds the assumption to be natural and in agreement with experience of probabilities. That is a judgment, and the sentence quoted says that it is not a theorem.

The appendix of the reply ends with a statement about limits.[^318-9]

> Auf einen in unseren Händen befindlichen irdischen Körper ist natürlich der Poincaré'sche Satz niemals anwendbar, weil kein solcher ganz abgeschlossen ist, ebensowenig auf ein ganz abgeschlossenes Gas der kinetischen Theorie, wenn man zuerst die Anzahl der Moleküle, dann erst den Quotienten der Zwischenzeit zwischen zwei benachbarten Zusammenstössen in die Beobachtungszeit unendlich werden lässt.

(This book's translation: To an earthly body in our hands Poincaré's theorem is of course never applicable, because no such body is completely closed; nor is it applicable to a completely closed gas of the kinetic theory, if one lets first the number of molecules, and only then the quotient of the time of observation by the time between two successive collisions, become infinite.)


<figure id="fig31-34" class="fig gallery">
<a href="img/annalen-1897-p398-h-curve.jpg"><img src="img/annalen-1897-p398-h-curve.jpg" alt="From page 398 of the same reply: the printed figure of the H-curve with the level H₀, and the words that the figure is to be taken “sehr cum grano” (with much reserve)." width="910" height="450"></a>
<figcaption><strong>Fig. 31.34.</strong> From page 398 of the same reply: the printed figure of the H-curve with the level H₀, and the words that the figure is to be taken “sehr cum grano” (with much reserve). <a href="https://archive.org/details/sim_annalen-der-physik_1897_60_2">archive.org sim_annalen-der-physik_1897_60_2, leaf 207</a></figcaption>
</figure>
The order of the two limits carries the content. In the urn the mean time of return to the state with all balls in one urn is $1/\pi_N=2^N$ steps, by (31.369). For any fixed number of observed steps, this mean exceeds it without bound as $N$ grows. The statement concerns a mean: from $k=N$ the chain is back after two steps with chance $1/N$, so a single early return is not excluded at finite $N$. If instead $N$ is held fixed and the time of observation grows, returns occur. The same page of the appendix prints a drawing of the curve of *H* with a level $H_0$ and warns that it is to be taken “sehr cum grano” (with much reserve). §31.7 has used what the reply says there about the maxima of the curve.[^318-9]

#### 5. Two pictures of the universe

Where does the improbable start come from? The fourth section of the reply opens with a warning: “Ich habe selbst wiederholt gewarnt, einer Ausdehnung unserer Gedankenbilder über die Erfahrung hinaus zu sehr zu vertrauen” (this book's translation: I have myself warned repeatedly against trusting too much an extension of our thought pictures beyond experience). Under that reserve, whoever likes may form ideas about the universe, and there is then a choice between two. One may assume that the whole universe is at present in a very improbable state. Or one may think of a universe very much larger and longer-lived than our region of the stars, which is almost everywhere in thermal equilibrium, “also todt” (and so dead). Here and there occur regions of the size of our space of stars, called *Einzelwelten* (single worlds), which for the comparatively short time of eons depart considerably from equilibrium. Worlds in which the probability of the state is just rising are as frequent as worlds in which it is falling.[^318-10]

> Für das Universum sind also beide Richtungen der Zeit ununterscheidbar, wie es im Raum kein Oben oder Unten giebt.

(This book's translation: For the universe the two directions of time are therefore indistinguishable, just as in space there is no above or below.)

The direction is then local. As we call the direction toward the center of the earth “down” at a given place on its surface,

> so wird ein Lebewesen, das sich in einer bestimmten Zeitphase einer solchen Einzelwelt befindet, die Zeitrichtung gegen die unwahrscheinlicheren Zutände [sic] anders als die entgegengesetzte (erstere als die Vergangenheit, den Anfang, letztere als die Zukunft, das Ende) bezeichnen

(This book's translation: so a living being that finds itself in a certain phase of time of such a single world will designate the direction of time toward the less probable states differently from the opposite one (the former as the past, the beginning, the latter as the future, the end).)[^318-11]

By this naming, a small region that the being cuts off from the universe is always in an improbable state “at the beginning”. The idea of a universe in equilibrium with worlds at the summits of the curve had been printed in Boltzmann's letter to *Nature* of 1895, where Boltzmann ascribed it to Dr. Schütz, and §31.3 quotes it. The sentences quoted there contain no rule for the words past and future. The reply of December 1896 does not name Schütz.[^318-11]

Equation (31.421) shows what the second picture delivers and what it does not. For a present value far from equilibrium, the steady chain puts both the mean future and the mean past nearer to equilibrium. A being that finds itself, in the model, on a flank of a fluctuation, with less probable states behind and more probable states ahead, can use this naming there. A being who knows the present value and nothing else has no ground in the model for supposing that the past was further from equilibrium than the present. If records show a past of lower entropy, they are a further datum, and conditioning on it is once more a prescribed start. This reading of (31.421) is this book's; the reply does not discuss records.

How firm is this meant to be? The reply says of the second picture:[^318-12]

> Diese Methode scheint mir die einzige, wonach man den 2. Hauptsatz, den Wärmetod jeder Einzelwelt ohne eine einseitige Aenderung des ganzen Universums von einem bestimmten Anfangs- gegen einen schliesslichen Endzustand denken kann.

(This book's translation: This method seems to me the only one by which one can conceive the second law, the heat death of each single world, without a one-sided change of the whole universe from a definite initial state toward a final end state.) The claim is that this is the only way to think the law under one condition, that the universe as a whole does not change one-sidedly, and it carries the words “seems to me”. The objection that so much dead universe is a wasteful means of explaining so little life is rejected, with the story of a person who would not believe the sun to be as far off as it is. The fifth section then begins: “Ob man sich in solchen Speculationen ergehen will, ist natürlich Geschmackssache” (this book's translation: whether one wishes to indulge in such speculations is of course a matter of taste).[^318-12]

The choice between the mechanical picture and the form of the law due to Carnot and Clausius is, the same section says, no matter of taste. Boltzmann does not dispute that the latter is the simplest expression of the facts so far observed, and claims: “Ich behaupte nur, dass das mechanische Bild in allem wirklich Beobachteten damit übereinstimmt” (this book's translation: I assert only that the mechanical picture agrees with it in everything actually observed). The picture differs where no check is possible, such as the behavior of a perfectly closed system for an unlimited time. And it points to new observations, among them the motion of small bodies in liquids and gases, and friction and heat conduction in very dilute gases.[^318-13] A picture that names such observations can be tested by them, although assumption A itself is not tested in this way.

#### 6. Berlin, April 1897: the law without exception

<figure id="fig31-35" class="fig gallery">
<a href="img/planck-thermodynamik-1897-title.jpg"><img src="img/planck-thermodynamik-1897-title.jpg" alt="Title page of Planck’s Vorlesungen über Thermodynamik, Leipzig, 1897." width="1160" height="1900"></a>
<figcaption><strong>Fig. 31.35.</strong> Title page of Planck’s <em>Vorlesungen über Thermodynamik</em>, Leipzig, 1897. <a href="https://archive.org/details/vorlesungenbert00plangoog">archive.org vorlesungenbert00plangoog, leaf 7</a></figcaption>
</figure>

Planck's lectures on thermodynamics carry a preface dated Berlin, April 1897. It separates three ways of working. The first builds heat on definite motions of molecules and atoms. The kinetic theory of gases, Planck writes, has been greatly extended and deepened by Maxwell and Boltzmann, but[^318-14]

> scheint aber in ihrer weiteren Entwicklung auf vorläufig unüberwindliche Hindernisse zu stossen, die nicht nur in der hochgradig complicirten mathematischen Durchführung der angenommenen Hypothesen, sondern vor allen Dingen in principiellen, hier nicht näher zu erörternden Schwierigkeiten bei der mechanischen Deutung der thermodynamischen Hauptsätze begründet sind.

(This book's translation: but in its further development it seems to run into obstacles that for the present cannot be overcome, which are grounded not only in the highly complicated mathematical working out of the assumed hypotheses, but above all in difficulties of principle, not to be discussed further here, in the mechanical interpretation of the two laws of thermodynamics.)

The second way, developed by Helmholtz, assumes of the mechanical picture only that heat rests on motion. The book takes the third way, which starts from the two laws as very general facts of experience. The preface does not present this way as final: it is “kaum als die abschliessende zu betrachten, sondern wird wahrscheinlich künftig einmal einer mechanischen oder vielleicht auch einer elektromagnetischen Betrachtungsweise Platz machen müssen” (hardly to be regarded as the concluding one, but will probably some day have to make way for a mechanical or perhaps an electromagnetic way of looking at things).[^318-14]

The second law is stated in §133:[^318-15]

> Jeder in der Natur stattfindende physikalische und chemische Prozess verläuft in der Art, dass die Summe der Entropieen sämmtlicher an dem Prozess irgendwie betheiligten Körper vergrössert wird. Im Grenzfall, für reversible Prozesse, bleibt jene Summe ungeändert.

(This book's translation: Every physical and chemical process taking place in nature proceeds in such a way that the sum of the entropies of all bodies taking part in the process in any way is increased. In the limiting case, for reversible processes, that sum remains unchanged.)

§136 closes the proof with the question of where the law could have limits. A limit, Planck argues, can come only from an error in the starting point, the impossibility of a perpetual motion of the second kind, or from a defect in the proof. The first objection was admitted at the outset, in §116, and “lässt sich durch keine Argumentation beseitigen” (cannot be removed by any argument). The second usually grants that such a machine is impossible in practice and denies that it is impossible absolutely, because our experiments cannot always carry out the ideal processes of the proof. Planck rejects this: the law has nothing to do with the skill of experimenters. In short it says that there is in nature a quantity which in all changes taking place in nature changes always in the same sense.[^318-16]

> Dieser Satz, in dieser Allgemeinheit ausgesprochen, ist entweder richtig oder falsch; aber er bleibt das, was er ist, ohne Rücksicht darauf, ob auf der Erde denkende und messende Wesen existiren

(This book's translation: This proposition, stated in this generality, is either true or false; but it remains what it is without regard to whether thinking and measuring beings exist on the earth.) Its limits, if it has any, “können nothwendig nur auf demselben Gebiete liegen, wo auch sein Inhalt liegt: in der beobachteten Natur, und nicht im beobachtenden Menschen” (can necessarily lie only in the same domain in which its content lies: in the nature observed, and not in the observing human being). Until experience decides, Planck asks supporters and opponents alike to follow the law to its furthest consequences and to bring each of them “vor den Richterstuhl der höchsten Instanz, der Erfahrung” (before the judgment seat of the highest court, experience).[^318-16]

§136 names no person, and the words probability, atom and molecule do not occur in it. It should not be read as a documented answer to Boltzmann. What it fixes is the logical kind of Planck's law: a universal proposition, true or false as a whole, resting on an axiom against which, Planck grants, no argument can secure it.


<figure id="fig31-36" class="fig gallery">
<a href="img/planck-thermodynamik-1897-p95.jpg"><img src="img/planck-thermodynamik-1897-p95.jpg" alt="Page 95 of the same book: § 136 begins at the foot, with the question of the limits of the second law." width="1160" height="1900"></a>
<figcaption><strong>Fig. 31.36.</strong> Page 95 of the same book: § 136 begins at the foot, with the question of the limits of the second law. <a href="https://archive.org/details/vorlesungenbert00plangoog">archive.org vorlesungenbert00plangoog, leaf 109</a></figcaption>
</figure>
#### 7. Volosca, August 1898: the second volume

<figure id="fig31-37" class="fig gallery">
<a href="img/gastheorie-1898-title.jpg"><img src="img/gastheorie-1898-title.jpg" alt="Title page of the Vorlesungen über Gastheorie, Part II, 1898." width="1167" height="1900"></a>
<figcaption><strong>Fig. 31.37.</strong> Title page of the <em>Vorlesungen über Gastheorie</em>, Part II, 1898. <a href="https://archive.org/details/vorlesungenber02bolt">archive.org vorlesungenber02bolt, leaf 7</a></figcaption>
</figure>

The second part of Boltzmann's lectures on gas theory has a preface signed at Volosca in August 1898. At its head stands a sentence of Gibbs, in English: “The impossibility of an incompensated decrease of entropy seems to be reduced to an improbability”. The preface says that attacks on gas theory increased at the time when the first part was printed, and that they rest entirely on misunderstandings.[^318-17]

> Es wäre daher meines Erachtens ein Schaden für die Wissenschaft, wenn die Gastheorie durch die augenblicklich herrschende ihr feindselige Stimmung zeitweilig in Vergessenheit geriethe, wie z. B. einst die Undulationstheorie durch die Autorität Newton's.

(This book's translation: It would therefore in my opinion be a loss to science if the theory of gases were for a time to fall into oblivion through the mood hostile to it that prevails at the moment, as once, for example, the wave theory did through the authority of Newton.) The hostile mood is Boltzmann's assessment of the state of opinion.

Near its end the book takes up the second law. It states first that the sign of time is not what distinguishes an ordered state from a disordered one. Reverse all velocities in the initial state, and one again passes from improbable to more probable states. Then:[^318-18]

> Nur in derjenigen Zeitstrecke, welche von einem sehr unwahrscheinlichen Anfangszustande bis zu einem weit wahrscheinlicheren späteren Zustande führt, verändern sich die Zustände in der positiven Zeitrichtung anders als in der negativen.

(This book's translation: Only in that stretch of time which leads from a very improbable initial state to a far more probable later state do the states change in the positive direction of time differently from in the negative.) The book had already said what it requires of the start: “Unsere Theorie erfordert nämlich nichts, als dass jedesmal, wo Körper in Wechselwirkung treten, der Anfangszustand des von ihnen gebildeten Systemes ein durch besonders hervorragende Eigenschaften ausgezeichneter (geordneter, unwahrscheinlicher) sei” (for our theory requires nothing but that, every time bodies come into interaction, the initial state of the system which they form be one distinguished by special, outstanding properties (ordered, improbable)).[^318-19] The sentence on the stretch of time says of a mechanical system what (31.423) shows in the urn: a direction belongs to the stretch that leads away from an improbable start. About a gas in a vessel of a tenth of a liter the book says that a noticeable unmixing would come only after a time enormously long even compared with $10^{10^{10}}$ years.[^318-20]

The same pages put the two forms of the law side by side. General thermodynamics, Boltzmann writes, “formulirt [...] den zweiten Hauptsatz zunächst so, dass die unbedingte Irreversibilität aller Naturvorgänge als sogenanntes Axiom aufgestellt wird” (formulates the second law in the first place by setting up the unconditional irreversibility of all natural processes as a so-called axiom).[^318-21] General thermodynamics, the book goes on, “hält [...] an der unbedingten ausnahmslosen Irreversibilität aller Naturvorgänge fest” (holds fast to the unconditional, exceptionless irreversibility of all natural processes).[^318-21] The formulas of that thermodynamics will remain the basis of the description of large groups of phenomena, and no one thought of demanding that they be given up in favor of the molecular theory. “Aber auch das entgegengesetzte Extrem, das Dogma von der allein seligmachenden Phänomenologie, ist zu vermeiden” (but the opposite extreme, the dogma that phenomenology alone brings salvation, is also to be avoided).[^318-22]


<figure id="fig31-38" class="fig gallery">
<a href="img/gastheorie-1898-p256.jpg"><img src="img/gastheorie-1898-p256.jpg" alt="Page 256 of the same volume: the irreversibility without exception of general thermodynamics, and the heading of § 90 on the universe." width="1167" height="1900"></a>
<figcaption><strong>Fig. 31.38.</strong> Page 256 of the same volume: the irreversibility without exception of general thermodynamics, and the heading of § 90 on the universe. <a href="https://archive.org/details/vorlesungenber02bolt">archive.org vorlesungenber02bolt, leaf 274</a></figcaption>
</figure>
The following §90 asks whether the one-sidedness of all known processes is compatible with a course of nature without bounds in time. It repeats, almost word for word, the sentences of December 1896 about the single worlds. It then returns to the start:[^318-23]

> Dass sich in der Natur der Uebergang von einem wahrscheinlichen zu einem unwahrscheinlichen Zustande nicht ebenso oft vollzieht als der umgekehrte, dürfte durch die Annahme eines sehr unwahrscheinlichen Anfangszustandes des ganzen uns umgebenden Universums genügend erklärt sein

(This book's translation: That in nature the transition from a probable to an improbable state does not take place as often as the reverse one may well be sufficiently explained by the assumption of a very improbable initial state of the whole universe surrounding us.) In the universe as a whole, the text continues, reversed processes do occur; the beings who observe them count time from their improbable states, and no one can find this out, because they are separated from us by eons in time and by $10^{10^{10}}$ times the distance of Sirius in space. “Man belächelt dies, gut; aber man muss zugeben, dass das hier entwickelte Weltbild ein mögliches, von inneren Widersprüchen freies und auch ein nützliches ist” (one smiles at this, very well; but one must admit that the picture of the world developed here is a possible one, free from internal contradictions, and also a useful one).[^318-23]

The claim made for the picture is that it is possible, consistent and useful. The pages do not claim that it is shown to be the case. The next section, on probability in molecular physics, begins its argument with the admission that the applicability of the calculus to molecular motion “kann natürlich nicht streng aus den Differentialgleichungen für die Bewegung ihrer Moleküle hergeleitet werden” (can of course not be derived rigorously from the differential equations for the motion of the molecules).[^318-24] The section after it derives thermal equilibrium by reversing the order of time, a method which Boltzmann credits to an indication by Maxwell and a further development by Planck in 1894.[^318-24]

#### 8. The other results of the volume

The volume is mostly about matter, and each of its main results rests on a premise of its own. Four are collected here.

**The equation of state.** Boltzmann derives the pressure of a gas whose molecules have a finite size and attract one another, from the virial theorem. Only molecules at molecular distances contribute to the attraction, so that it enters through a constant $a$ of the substance. With $v$ the volume of unit mass, $T$ the absolute temperature, $r$ the gas constant of the substance and $b$ the constant that measures the size of the molecules, the result to the second order in $b/v$ is[^318-25]

$$p+\frac{a}{v^2}=\frac{rT}{v}\Bigl(1+\frac bv+\frac{5b^2}{8v^2}\Bigr).\tag{31.424}$$

The equation of van der Waals has $rT/(v-b)$ on the right, whose expansion is $(rT/v)(1+b/v+b^2/v^2+\dots)$. The two agree to the first order. “Allein schon die Glieder von der Grössenordnung $b^2/v^2$ stimmen nicht mehr überein” (already the terms of the order $b^2/v^2$ no longer agree). The difference of the coefficients is $3/8$; at $v=10b$ it amounts to 0.4 percent of the leading term.[^318-25]

**The specific heats.** Let $\mu$ be, in this paragraph only, the number of variables fixing the position of one molecule whose motion the collisions can change, and $\varepsilon$ the ratio of the heat that goes into the potential of the forces within the molecule to the heat that goes into the motion of the center of mass. Premises: an ideal gas, and the equal share of kinetic energy among the coordinates (§28.8). The ratio of the two specific heats is then[^318-26]

$$\kappa=1+\frac{2}{\mu+3\varepsilon}.\tag{31.425}$$

For point molecules or smooth symmetric spheres $\mu=3$ and $\varepsilon=0$, so $\kappa=1\tfrac23$; for smooth rigid bodies of revolution $\mu=5$ and $\kappa=1.4$; for general rigid bodies $\mu=6$ and $\kappa=1\tfrac13$. The share $\varepsilon$ cannot be computed without an assumption about the forces. The book compares the first value with mercury vapor and with gases examined by Ramsay, among them helium and argon, and then says: “Damit ist freilich die Frage noch lange nicht erledigt” (with this, to be sure, the question is far from settled).[^318-26]

**Dissociation.** The formulas for the dissociation of a gas rest on a model in which each atom has a small sensitive region on its surface, and two atoms are bound when these regions meet. Boltzmann warns against reading the model as a claim about chemical force: “Man möge das Folgende nicht missverstehen und etwa meinen, ich sei der Ansicht, dass die chemische Anziehung genau nach den Gesetzen wirkte, wie die im Folgenden angenommenen Kräfte” (let no one misunderstand what follows and suppose that I hold that chemical attraction acts exactly according to the same laws as the forces assumed below). Of the formulas the book then says that they agree with experience as far as observations so far reach; no table of data stands with that sentence.[^318-27] It defends the model for a reader who doubts molecules: “Es ist keine Frage, dass zur Berechnung der Naturvorgänge die blossen Gleichungen ohne deren Begründung ausreichen” (there is no question that for the calculation of natural processes the bare equations without their grounding are sufficient), but the mechanical grounding helps one to see what the equations say.[^318-27]

**Equilibrium of compound molecules.** For monatomic gases the lectures had proved, with the premise of molecular disorder, that Maxwell's distribution is the only stationary one. For gases of compound molecules the book shows that the distribution of the corresponding general form meets the conditions, and adds: “Die vollständige Durchführung des Beweises jedoch, dass es die einzige ist, die diesen Bedingungen genügt, ist bisher in vollkommener Allgemeinheit nicht gelungen” (the complete proof, however, that it is the only one which satisfies these conditions has so far not been achieved in full generality).[^318-28] The book adds that in the simplest cases, which are the most important in practice, the proof can be carried out. In full generality the uniqueness is open.

### Consequence

Two sentences can now be set side by side. The first is that no natural process lowers the sum of the entropies. The second is that a state of low entropy is found, at any time, with the weight that belongs to it, as in (31.422). One exception would show the first to be false. One exception does not contradict the second; a frequency of exceptions at variance with the weights would. This comparison is this book's.

| | Planck, April 1897 | Boltzmann, December 1896 and August 1898 |
|---|---|---|
| Assumed | No perpetual motion of the second kind (§116) | The mechanical picture; an improbable start (assumption A); the calculus of probability applies to the particular case |
| Proved, as set out in this book | On the axiom, the sum of the entropies never falls; the step to an arbitrary system is indicated and not written out (§31.1) | On a preserved weight, a rare set is as rare at each time (31.422); in the steady urn, (31.421). Not proved: that a gas which starts improbable approaches equilibrium |
| Kind of statement | A principle, from a proposition of experience | An assumption (A); a theorem on mechanical motion (31.422); theorems on a model of chance (31.421), (31.423) |
| What would refute it | One process that lowers the sum | Not one exception; a disagreement between observed frequencies and the count, or a failure of the observations that the picture predicts |

The claims of this section sort into three kinds. Assumed, and said to be assumed: that the world around us started from a very improbable state; that probabilities apply to the single case; that the rare cases are not observed. Proved, by this book, under the premises stated: (31.422) for any motion that preserves a weight; (31.421) and (31.423) for the urn. Held as Boltzmann's opinion: that assumption A may serve as a last principle of explanation; that the picture of single worlds is the only way to think the second law in a universe without one-sided change; that whether to speculate at all is a matter of taste. In the second list nothing says that a real gas must approach equilibrium. The two premises of section 3 would give, for a given time, that such a gas has very probably left its set of low entropy. The first is a premise about the start. The second is a property of the motion, which these pages do not prove.

So the direction of time, in Boltzmann's account, comes from an improbable state at one end of the stretch observed and not from the laws of the motion. The account explains why a direction can be there although the laws have none, at the price of a premise about that state which it does not prove. The law without exception is held by the other side of the table, at the price of an axiom whose truth, its author grants, no argument can secure.

Planck was also asking for a process that would give the one-sidedness which gas theory, in Planck's view, did not give. On 4 February 1897, before the preface of the lectures was dated, Planck presented to the Berlin Academy a first communication on irreversible processes of radiation. It set the task of reducing one-sided changes to conservative actions, and said that to Planck's knowledge the task had not been completely solved in a single case. Of the kinetic theory of gases it said that the motions of the molecules assumed there do not run one-sidedly at all, since a state once reached must in general recur, and that a strict theory of friction on that basis could be carried through only with a further hypothesis.[^318-29] Then:

> Einen lediglich aus conservativen Wirkungen bestehenden und dennoch einseitig verlaufenden Vorgang glaube ich erblicken zu müssen in den Wirkungen, welche ein ohne inneren Reibungs- oder Leitungswiderstand schwingender Resonator auf die ihn erregende Welle ausübt.

(This book's translation: A process consisting solely of conservative actions and nevertheless running one-sidedly I believe I must see in the actions which a resonator, oscillating without any internal resistance of friction or of conduction, exerts on the wave that excites it.)[^318-30] The words are “I believe”. On these two pages Planck proposes a process and gives no proof that it is one-sided and no function that would play the part of the entropy. Whether an undamped resonator can give the second law what the molecules, in Planck's view, had not given it is the question with which Chapter 33 begins.

## Symbols used in individual sections

A letter can change its meaning from one section to another.

### §31.1

| Symbols | Meaning in this section |
|---|---|
| $\delta Q$, $Q$, $W$, $A$, $B$ | Heat taken in (J); heat passed between two bodies, or taken from a reservoir (J); work done by a gas (J); two equilibrium states. |
| $R$, $R_i$, $C$, $C_i$, $S$, $S_i$, $S'$ | The constant $pV/T$ of a fixed quantity of an ideal gas, for one mole the molar gas constant (J/K; J/(mol K)); heat capacity at constant volume (J/K); entropy (J/K); $S'$ is the entropy at the second state. |
| $V_1$, $V_2$, $V^*$, $U^*$ | Two volumes of one gas; volume reached without heat at the temperature $T_B$ (m³); energy reached without heat at the volume $V_B$ (J). |
| $\Sigma$, $\Sigma_A$, $\Sigma_B$, $\sigma_1$, $N$ | Sum of the entropies of several gases and the value set for the first (J/K); number of gases. Here $\sigma_1$ is not the distance of two spheres. |
| $T_1$, $T_2$, $T_1'$, $T_2'$, $Q^*$, $Q_0$ | Temperatures before and after the passage of heat (K); heat at the maximum of the entropy sum and at its second zero (J). |
| $d$, $i$, $x$ | Sign of a differential; index of a body or a reservoir; a number below 1 in an inequality for the logarithm. |
| $T_i$ | Temperature of reservoir $i$ (K). |

### §31.2

| Symbols | Meaning in this section |
|---|---|
| $\mathbf e$, $\vartheta$, $d\lambda$, $n$ | Unit vector from the center of one molecule to the center of its partner at contact; angle between $\mathbf g$ and $\mathbf e$; element of solid angle of $\mathbf e$; molecules for each unit of volume (1/m³). |
| $\mathbf u$, $u$, $u_1$, $u_2$, $q$ | Drift velocity (m/s); squared speeds (m²/s²); change of a squared speed in a collision (Kirchhoff's $Q$). |
| $f_{\rm K}$, $N$, $G$, $G'$, $P_0$, $P_t$, $t$ | Kirchhoff's distribution of the squared speed, with $f=nf_{\rm K}$, and his $N=n$; regions of the states of a pair; probability that a pair lies in $G$; time (s). |
| $\alpha$, $\beta$, $A$, $a$, $b$, $\mathbf b$, $c$ | In (31.69) $\alpha$ is a speed, and in (31.71) the factor of $v^4$; factor of $v^2$ in the Maxwell law; normalizing constant; constants of (31.194). |
| $f_2^{\rm out}$, $f_{\rm rev}$, $s$, $P$, $P_{\mathcal R}$, $A$ | Density of pairs just leaving a collision; distribution of the reversed gas; time after the reversal (s); probability laws on the states of the whole system and a set of such states. |
| $\varphi$, $w_i$, $W_k$, $C$, $H$, $K$ | $\ln f$; molecules in state $i$ for each unit of volume (1/m³); product of the two numbers of the $k$th pair; coefficient of a cycle (m³/s); in subsection 7, $H=\sum w\ln w$; number of pairs in a cycle. |
| $i$, $x$ | Index of a state; argument of an inequality for the logarithm. |

### §31.3

| Symbols | Meaning in this section |
|---|---|
| $E$, $z$, $\mathcal R$, $\mu$, $B$, $h$, $\delta$, $\tau$ | The quantity of 1872; state of the whole gas; reversal of velocities; measure on states that the motion and the reversal preserve; band of states with $h\le H<h+\delta$; time interval (s). |
| $\mathbf e$, $\vartheta$, $d\lambda$, $\chi$, $\phi$, $\mathbf c$, $\mathbf k$, $\mathbf k'$, $d\Omega$, $d\Omega'$ | Line of centers and its angle with $\mathbf g$; angle of deflection; azimuth; velocity of the center of mass (m/s); directions of the relative velocity before and after; elements of solid angle. |
| $R$, $F$, $D$, $f_{\mathcal R}$ | In the words of Burbury, $R$ is half the relative velocity (m/s); $F(\mathbf k)$ is the product of two densities at fixed center velocity; $D$ is the triple integral of (31.125); distribution of the reversed gas. |
| $A$, $A_1$, $A_2$, $n$, $y$, $v$, $x$, $\Delta$ | Number of ones in a window of $6n$ throws of a die; one sixth of the window length; ordinate $(A/n-1)^2$; shift in units of six throws; throw number divided by $n$; change. All pure numbers. |
| $c$ | Variable of the integration over the velocity of the center of mass, in $d^3c$ (m/s). |
| $\mathsf E[\,\cdot\,]$, $\operatorname{Var}$, $\Pr$ | Expected value, variance and probability for the throws of the die. |
| $H_1$ | The chosen ordinate of the curve of $H$. |

### §31.4

| Symbols | Meaning in this section |
|---|---|
| $m$, $m_1$, $s$, $s_1$, $\mathbf e$, $\vartheta$, $d\lambda$ | Masses (kg) and diameters (m) of the two kinds of molecule; line of centers; its angle with $\mathbf g$; element of solid angle. |
| $\Phi$, $d\nu$, $d\nu'$, $F_1$, $F'$, $F_1'$, $dK$, $dK_s$, $dK_{s_1}$ | Volume swept in $dt$ (31.181); numbers of direct and inverse collisions; second distribution at the velocities named; $\sigma^2g\cos\vartheta\,d\lambda\,d^3v\,d^3v_1$ and the same with the diameter $s$ or $s_1$. |
| $E$, $f_x$, $x$, $n$, $Q$, $\varphi$, $\varphi_1$, $\varphi'$, $\varphi_1'$ | The quantity of 1872, its distribution in kinetic energy $x$ (J); molecules for each unit of volume; right side of (31.190); a test function or a quantity conserved in collisions. |
| $c_1$, $c_2$, $\alpha$, $\beta$, $\mathbf V$, $\kappa$, $\mu$, $\mathbf D$, $\mathbf w$ | Constants of two Gaussian bounds; center velocity, only in the proof of (31.194); factors, the difference of gradients and a second velocity in that proof. |
| $a$, $\mathbf b$, $c$, $M$, $\delta$, $s$, $t$ | Constants of (31.194); Maxwell law with the number, momentum and energy of $f$; constant of the counterexample; spread of one stream (m/s) in subsection 6; time (s). |
| $h$, $a$, $\rho$, $k_{\rm B}$, $N$ | In subsection 7, Boltzmann's $h=1/(2k_{\rm B}T)$ and amplitude $a$; mass density (kg/m³); Boltzmann's constant; number of molecules. |
| $c$, $\gamma$, $s$, $t_0$, $t_1$, $H_{\rm d}$, $p_k$, $v$ | In subsection 8: molecular speeds; time after the reversal; times; $\sum p_k\ln p_k$ over rings in the velocity plane and the fraction of disks in ring $k$. |
| $d$, $f_0$, $x_j$, $j$, $n$ | In the statement of Lanford's theorem: diameter of a sphere; initial density of one sphere; position and velocity; index; number of spheres. |
| $\mathbf e_x$, $\mathbf e_y$, $c$, $n_i$, $K$, $p$, $q$, $D$, $s$, $H$ | In Problem 31.4: unit vectors; speed; molecules of velocity $i$ for each unit of volume; rate constant; $n_1-n_2$; $n_3-n_4$; $n_3n_4-n_1n_2$; $n_1+n_2$; $\sum n_i\ln n_i$. |
| $\omega$, $l$, $x$, $y$ | Boltzmann's $d\omega$ for an element of the space of velocities; Boltzmann's letter for $\ln$; two positive numbers in an inequality. |

### §31.5

| Symbols | Meaning in this section |
|---|---|
| $n$, $p$, $v$, $T_1$, $T_2$, $T_{\rm e}$, $r$, $V_1$, $V_2$, $V_3$, $V_4$ | Amount of gas (mol); pressure (Pa); volume, per mole where the formulas of Ostwald and Boltzmann are quoted (m³); temperatures (K), $T_{\rm e}$ that of the surroundings; ratio of two volumes. |
| $U$, $E$, $C_V$, $F$, $S$, $Q$, $E_{\rm vol}$, $C$, $v_0$ | Energy (J; $E$ in the notation of 1895); heat capacity at constant volume (J/K); free energy $U-TS$ (J); entropy; heat (J); a “volume energy” (J); constants of Ostwald's formula. |
| $J$, $M$, $p_{\rm ext}$, $R$ | An intensity and its parameter in Boltzmann's notation, $J\,dM$ an energy; external pressure (Pa); gas constant (J/(mol K)). |
| $N$, $m$, $m_i$, $\mathbf x$, $\mathbf x_i$, $\mathbf y$, $\mathbf v$, $t$, $\tau$, $\mathbf F$, $\mathbf F_i$, $Z$, $\gamma$ | Number of mass points; masses (kg); positions (m); velocity (m/s); time and half-length of a time interval (s); forces (N); a differentiable quantity of the state; friction constant (kg/s). |
| $h$, $L$, $g_{\rm e}$, $C$, $K$, $\Delta$ | Difference of levels and length of the liquid column (m); acceleration of gravity (m/s²); heat capacity of each body (J/K); thermal conductance (W/K); temperature difference (K). |
| $\mathbf b$, $X$, $x$, $y$, $\delta\mathbf x$ | In subsection 6: a vector field (kg/s); a force component (N); positions; virtual displacement (m). |
| $k$, $P(k)$ | White balls in the upper half of the drum and the probability of that number. |
| $d$, $z$ | Sign of a differential; third position coordinate of a particle (m). |

### §31.6

| Symbols | Meaning in this section |
|---|---|
| $p_a$, $s_a$, $p$, $s$, $E$, $S$, $a$ | Parameters and momenta in the note of 1889; energy and entropy function; index of a degree of freedom. |
| $z$, $p^0$, $s^0$, $A$, $B$, $J$, $I$, $V$, $c$, $t_k$ | Displacement from equilibrium; the equilibrium; the matrices of the two quadratic forms; the matrix with the block rows $(0,I)$ and $(-I,0)$ and the unit matrix $I$; $-S$ in one half of the proof; a positive constant; a sequence of times. |
| $x_i$, $X_i$, $n$, $P$, $R$, $V$, $v$, $\tau$, $r_j$, $m$, $c(x)$ | Variables and rates of the memoir of 1890; the moving point; Poincaré's bounded region, its volume and that of $r_0$; time step (s); images of the region $r_0$; number of images; number of images that contain $x$. |
| $k$, $p$, $p_1$, $q$, $r_0'$, $r_0''$, $s_0'$, $s_0''$, $\sigma$ | Step numbers; the regions of Poincaré's second construction. Here $\sigma$ is his region, not the distance of two spheres. |
| $K_j$, $W_j$, $m_j$, $\ell$, $x$, $T$, $Z$, $N$, $d$, $U_i$, $A_c$, $c$ | Closed balls of the repair, open sets and return step numbers; a map of $\Gamma$ into itself; points of $A$ that never return; a number of sets; dimension; balls with rational centers; states with $S<c$. |
| $\sigma_0$, $w$, $a_i$, $k$ | The part of $r_0$ that visits at most $k$ times, its volume, and step numbers. |
| $x_0$, $D$, $L$, $\delta$ | In the completion of the note of 1889: a state, a closed ball, a level region and a drop of $S$. |
| $g_0$, $g_t$, $g_\tau$, $G_0$, $G_t$, $G_\tau$, $G$, $x_\mu$, $X_\mu$, $N$ | Zermelo's regions and their futures, variables and rates; here $\mu$ is Zermelo's index and $N$ his number of points. |
| $\mathbf q_i$, $\mathbf p_i$, $\varepsilon$ | Positions and momenta of free particles; length of an interval on a circle of length 1. |
| $j$, $y$ | Index of an interval; a state of $\Gamma$. |

### §31.7

| Symbols | Meaning in this section |
|---|---|
| $n$, $a$, $b$, $v_1$, $v_2$, $v_{n-1}$, $N$ | Number of molecules in Boltzmann's estimate; largest speed of one molecule (m/s); collisions in the gas each second (1/s); speeds (m/s); Boltzmann's letter for $N_{\rm cell}$. |
| $d$, $\Gamma_{\rm E}$, $\epsilon$, $x$, $e$ | Dimension $3(n-1)$; Euler's gamma function; square of the radius of a ball; variable of Stirling's formula; base of the natural logarithm. |
| $g_0$, $\gamma$, $V$, $\Gamma$, $\tau$, $m$, $i$, $j$, $k$ | Boltzmann's region of starts, its volume and the outer volume; region of states; time step (s); step numbers. |
| $N$, $k$, $\pi_k$, $k_j$, $L$, $\Delta$, $\lambda$ | Balls in two urns; number in the first; its steady chance; numbers along a path of $L$ steps; the difference $\lvert 2k-N\rvert$; distance from $N/2$. |
| $u_j$, $u_l$, $r_k$, $\delta_{jk}$, $t$ | Mean number of steps from $j$ to $k$; mean return time to $k$; 1 for $j=k$ and 0 otherwise; a step number. |
| $N$, $n$, $a_k$, $a$, $k$, $x$, $y$, $l$, $\mathsf E$ | In subsection 9: $2N+1$ draws; window length; white balls in the window that begins at draw $k$; abscissa $k/n$; ordinate; shift in draws; mean. |
| $P$ | Probability of one step of the urn. |

### §31.8

| Symbols | Meaning in this section |
|---|---|
| $N$, $k$, $k_t$, $\pi_k$, $m$, $t$, $\mathsf E$ | Balls in the urn model; number in one urn, after $t$ steps; its steady chance; numbers of steps; mean over histories. In subsection 3, $t$ is also a time of the motion. |
| $\mu$, $\mathcal N$, $H_0$ | A weight on the states that the motion preserves, total 1; a set of states of low entropy; a level drawn on the curve of $H$. |
| $p$, $a$, $b$, $v$, $r$, $T$ | In (31.424): pressure (Pa); constant of attraction (Pa m⁶/kg²); constant of molecular size (m³/kg); volume of unit mass (m³/kg); gas constant of the substance (J/(kg K)); temperature (K). |
| $\mu$, $\varepsilon$, $\kappa$ | In (31.425): number of position variables of one molecule; ratio of two shares of heat; ratio of the specific heats. |

## Not found

- **The lecture and the dissertation.** No print read here has Planck call the second law exact, or only very probable. No document explains why Planck doubted the yield of gas theory in 1891. The pages of Maxwell's book that Planck cites in 1882 were not read.
- **The dispute on Maxwell's proof.** The Bavarian Academy's printing of the two notes was not opened; reprints were read. Boltzmann's paper of June 1878 was not read for this book.
- **The letters in Nature.** Watson's book, Bryan's report of 1894 and the diploma of the Oxford doctorate were not inspected. No print that introduces the letter $H$ was found.
- **The book of 1896.** The day of issue of the first volume was not found. Lorentz's paper of 1887 was read in the reprint of 1938, and the page of 1896 names no publication. The outline of the proof of Lanford's theorem was not opened.
- **Lübeck.** The words spoken in the discussion are known from letters and from later memory. No report of Helm's talk as printed in the proceedings was found, and no document of 1895 that places Planck in the room. No answer of Planck to Ostwald was found in volumes 58 and 59 of the *Annalen*.
- **Recurrence.** No answer of Poincaré to Zermelo was found. The first printing of Boltzmann's paper of January 1897 was not opened. The comparison with the stars in the appendix of 1896 prints no inputs.
- **The persons.** No letter between Planck and Boltzmann of these years was found.
- **Proofs that this chapter does not give.** That the motion of hard spheres preserves volume in the space of states; that a solution of (31.190) approaches Maxwell's law in general; that a given gas which starts from an improbable state approaches equilibrium; that the form of the count of collisions, true at one time, stays true.

## Problems

Each problem states its data and assumptions. Where a problem takes a formula from a section, it says so. The numbers are set for the exercises; they are not measurements and are not claims about the past. Unless a problem says otherwise, $R=8.314462618\,\mathrm{J/(mol\,K)}$ and temperatures are absolute.

**Problem 31.1. Two bodies and the sum of their entropies (§31.1).** Two bodies with constant heat capacities $C_1=200\,\mathrm{J/K}$ and $C_2=100\,\mathrm{J/K}$, at the temperatures $T_1=500\,\mathrm K$ and $T_2=200\,\mathrm K$, exchange heat at fixed volumes. Let $Q$ be the heat that passes from the first body to the second, and take the entropy of each body as $C_i\ln T$ plus a constant. (a) Find the $Q$ that makes the sum of the entropies largest, the common temperature and the gain of entropy. (b) Find the other $Q$ at which the sum has its first value again, and the two temperatures there.

**Problem 31.2. One oblique collision (§31.2).** Two equal smooth spheres with velocities $\mathbf v=(3,0,0)$ and $\mathbf v_1=(-1,0,0)$, in a fixed unit of speed, collide with the line of centers $\mathbf e=(1/2,\sqrt3/2,0)$. (a) Find the angle $\vartheta$ and the velocities after the collision. (b) Test (31.62) for the law $f\propto e^{-\beta v^2}$ with any $\beta>0$, and for the law $f\propto e^{-\alpha v^4}$ with $\alpha=0.1$ in the same unit of speed. (c) Do the same for $\mathbf e=(1,0,0)$.

**Problem 31.3. The dice, forward and back (§31.3).** A fair die is thrown without limit, and the throws are independent. A window of $6n$ throws holds $A=2n$ ones. (a) Prove that after a shift of $6v$ throws, $0\le v\le n$, forward or back, the expected number of ones is $2n-v$. (b) For $n=100$ and $v=10$ give that number, the ratio (31.130) and the ratio (31.132). Take from §31.3 that the variance of the new number of ones is $8v(n-v)/(6n-1)+5v/6$.

**Problem 31.4. A gas of four velocities (§31.4).** A uniform gas has only the velocities $c\,\mathbf e_x$, $-c\,\mathbf e_x$, $c\,\mathbf e_y$, $-c\,\mathbf e_y$, with $n_1$, $n_2$, $n_3$, $n_4$ molecules for each unit of volume. The only collisions that change velocities are the head-on collisions $(1,2)\leftrightarrow(3,4)$. Their number for each unit of volume and time is $Kn_1n_2$ in the direction from $(1,2)$ to $(3,4)$ and $Kn_3n_4$ in the other, with $K>0$; this is molecular disorder for this gas. (a) Write the equations for the $n_i$. (b) Show that $H=\sum_in_i\ln n_i$ does not rise. (c) Find the conserved quantities and all steady states. (d) Solve the equations. (e) What happens if every velocity is reversed? (f) Take $K=1$ and the start $n_1,n_2,n_3,n_4=0.55,\,0.25,\,0.15,\,0.05$, in the units that $K$ implies. Find $H$ at $t=0$ and at $t=3$, and the $n_i$ at $t=3$.

**Problem 31.5. A second cycle (§31.5).** One mole of a monatomic ideal gas is taken round a cycle of two isotherms and two lines of constant volume: heated at the volume $V_1$ from $T_1$ to $T_2$, expanded at $T_2$ to $rV_1$, cooled at $rV_1$ to $T_1$, and compressed at $T_1$ to $V_1$. Take $T_1=273.15\,\mathrm K$, $T_2=373.15\,\mathrm K$ and $r=2$, and suppose that the heat given off at constant volume is not stored. (a) Compute $\oint p\,dV$ and compare it with that of the Carnot cycle of (31.241) for the same temperatures and the same $r$. (b) Compare the heat drawn and the efficiency of the two cycles.

**Problem 31.6. Nested sets with nothing in common (§31.6).** (a) Give an infinite sequence of open sets, none of them empty, each inside the one before, with no point in all of them. (b) Now let the open sets be chosen in turn. A rule gives, for each closed interval $K$ of positive length, a nonempty open set $W(K)$ inside $K$. Choose $K_1$, and then each $K_{j+1}$ as a closed interval of positive length inside $W(K_j)$. Show that one point lies in every $K_j$ and in every $W(K_j)$. (c) Why is it not enough to close the sets of (a) afterward?

**Problem 31.7. An urn with four balls (§31.7).** For the urn of (31.364) with $N=4$, (a) compute $\pi_k$ and the mean return times $1/\pi_k$, and (b) check $1/\pi_k$ for $k=2$ and for $k=4$ from the mean numbers of steps.

**Problem 31.8. Before and after (§31.8).** The urn of (31.364) has $N=10$ balls and the chain is the steady one. At the time $t$ one urn holds $k=8$ balls. (a) Find the distribution of the number one step before and one step after. (b) Find the mean number two steps before and two steps after.

## Solutions

**Solution 31.1.** (a) By (31.13),

$$\begin{aligned}\Delta S(Q)={}&C_1\ln\Bigl(1-\frac{Q}{C_1T_1}\Bigr)\\&+C_2\ln\Bigl(1+\frac{Q}{C_2T_2}\Bigr).\end{aligned}$$

The derivative $1/T_2'-1/T_1'$ vanishes for $T_1'=T_2'$, so by (31.14) $Q^*=C_1C_2(T_1-T_2)/(C_1+C_2)=20000\,\mathrm J$ and $T=400\,\mathrm K$, and $\Delta S=200\ln0.8+100\ln2=24.69\,\mathrm{J/K}$. The second derivative is negative everywhere, so this is the only maximum.

(b) Put $x=Q/(C_1T_1)=Q/(100000\,\mathrm J)$. Then $Q/(C_2T_2)=5x$, and $\Delta S=0$ means $(1-x)^2(1+5x)=1$, that is, $x(3-9x+5x^2)=0$. The root $x=0$ is the start. Of the other two, $x=(9-\sqrt{21})/10=0.4417$ keeps both temperatures positive; the other exceeds 1. So $Q_0=44174\,\mathrm J$, and the temperatures are then $279.1\,\mathrm K$ and $641.7\,\mathrm K$.

**Solution 31.2.** (a) $\mathbf g=(4,0,0)$ and $\mathbf g\cdot\mathbf e=2$, so $\cos\vartheta=1/2$ and $\vartheta=60^\circ$. By (31.63), $\mathbf v'=(2,-\sqrt3,0)$ and $\mathbf v_1'=(0,\sqrt3,0)$.

(b) The squared speeds are 9 and 1 before and 7 and 3 after; each pair sums to 10. For the Maxwell law both products are proportional to $e^{-10\beta}$, so (31.62) holds. The fourth powers of the speeds sum to $81+1=82$ before and $49+9=58$ after, so

$$\frac{f(\mathbf v')f(\mathbf v_1')}{f(\mathbf v)f(\mathbf v_1)}=e^{24\alpha}=e^{2.4}=11.02 .$$

(31.62) fails.

(c) With $\mathbf e=(1,0,0)$ the spheres exchange their velocities, and (31.62) holds for either law.

**Solution 31.3.** (a) Let $I_j$ be 1 if throw $j$ of the window shows a one and 0 otherwise. Given $A=2n$, all sets of $2n$ places among the $6n$ are equally probable, because independent throws of one die give every such set the same probability. So $\mathsf E[I_j\mid A=2n]=1/3$. A shift forward removes the first $6v$ places and adds $6v$ throws that follow the window. The removed places hold on the average $2v$ ones. The added throws are independent of the window, so they hold on the average $v$. Hence the expected number is $2n-2v+v=2n-v$. A shift back removes the last $6v$ places and adds $6v$ throws that precede the window, with the same two means.

(b) $\mathsf E[A]=200-20+10=190$. The ordinate at the expected number is $(1.9-1)^2=0.81$, and the distance along the axis is $6v/n=0.6$. The ratio (31.130) is $(0.81-1)/0.6=-0.3167=-1/3+v/(6n)$. The variance is

$$\frac{8\times10\times90}{599}+\frac{50}{6}=12.02+8.33=20.35,$$

so the ratio (31.132) is $-0.3167+20.35/(6\times10\times100)=-0.3133$.

**Solution 31.4.** (a) With $D=n_3n_4-n_1n_2$, $dn_1/dt=dn_2/dt=KD$ and $dn_3/dt=dn_4/dt=-KD$.

(b) For all $n_i>0$,

$$\begin{aligned}\frac{dH}{dt}&=\sum_i(\ln n_i+1)\,\frac{dn_i}{dt}\\&=-K\,(n_3n_4-n_1n_2)\\&\quad\times[\ln(n_3n_4)-\ln(n_1n_2)]\le0,\end{aligned}$$

with equality only for $n_1n_2=n_3n_4$.

(c) Conserved are $n=n_1+n_2+n_3+n_4$, $p=n_1-n_2$ and $q=n_3-n_4$; with one reaction among four numbers these are all the linear invariants, and the energy $nmc^2/2$ gives nothing new. In a steady state $n_1n_2=n_3n_4$. With $s=n_1+n_2$ this is $(s^2-p^2)/4=((n-s)^2-q^2)/4$, so $s=n/2+(p^2-q^2)/(2n)$, $n_{1,2}=(s\pm p)/2$ and $n_{3,4}=(n-s\pm q)/2$. All four are positive when $\lvert p\rvert+\lvert q\rvert<n$; for example $s-\lvert p\rvert=[(n-\lvert p\rvert)^2-q^2]/(2n)>0$. So each set $n,p,q$ with that property has one steady state with all $n_i$ positive. On the boundary $\lvert p\rvert+\lvert q\rvert=n$ there are steady states with one of $n_1,n_2$ and one of $n_3,n_4$ equal to zero.

(d) The equations give

$$\frac{dD}{dt}=-KD\,(n_1+n_2+n_3+n_4)=-KnD,$$

so $D(t)=D(0)e^{-Knt}$. Then $n_1(t)=n_1(0)+D(0)(1-e^{-Knt})/n$, the same increment for $n_2$ and the opposite one for $n_3$ and $n_4$. As $t$ grows, the state approaches the steady state of (c).

(e) Reversal exchanges $n_1$ with $n_2$ and $n_3$ with $n_4$. $D$ is unchanged, so the equations relax the reversed state by the same law, and $H$ falls again. The solutions never run back.

(f) $D(0)=-0.1300$ and $H(0)=-1.1097$. At $t=3$ the $n_i$ are $0.4265$, $0.1265$, $0.2735$, $0.1735$, and $H(3)=-1.2835$.

**Solution 31.5.** (a) No work is done at constant volume. The two isotherms give $RT_2\ln r$ and $-RT_1\ln r$, so $\oint p\,dV=R(T_2-T_1)\ln r=576.3\,\mathrm J$, as in (31.241).

(b) The Carnot cycle draws $RT_2\ln r=2150.5\,\mathrm J$, and its efficiency is $576.3/2150.5=0.268=1-T_1/T_2$. The second cycle draws in addition $\tfrac32R(T_2-T_1)$ during the heating, in all $3397.7\,\mathrm J$, and its efficiency is $0.170$. Equal work integrals do not make equal heats, and neither integral is the change of a function of state.

**Solution 31.6.** (a) The intervals $I_j=(0,1/j)$, $j=1,2,3,\dots$, are open, not empty, and $I_{j+1}$ lies in $I_j$. A number $x\le0$ lies in none of them, and a number $x>0$ lies outside $I_j$ when $j>1/x$.

(b) Each $W(K_j)$ is open and not empty, so it contains a closed interval of positive length, and $K_{j+1}$ exists. Since $W(K_j)$ lies in $K_j$, the intervals are nested. They are closed, bounded and not empty. Their left ends increase and are bounded by every right end, so the limit $x$ of the left ends lies in every $K_j$. For every $j$ the point $x$ lies in $K_{j+1}$ and hence in $W(K_j)$. In §31.6 the balls $K_j$ and the sets $W_j$ play these two parts. The sets of (a) are not of this kind: they are fixed in advance and are not formed inside the last closed interval.

(c) The closures $[0,1/j]$ meet in the point 0, which belongs to none of the $I_j$.

**Solution 31.7.** (a) $\pi_k=(1,4,6,4,1)/16$ for $k=0,\dots,4$, so the mean return times are $16$, $4$, $8/3$, $4$ and $16$ steps.

(b) For the target $k=2$ let $u_j$ be the mean number of steps from $j$ to 2, with $u_2=0$; by symmetry $u_3=u_1$. Then $u_0=1+u_1$ and $u_1=1+u_0/4$, so $u_0=8/3$ and $u_1=5/3$. The return time is $1+(u_1+u_3)/2=8/3$. For the target $k=4$, $u_4=0$, $u_0=1+u_1$, $u_1=1+u_0/4+3u_2/4$, $u_2=1+u_1/2+u_3/2$ and $u_3=1+3u_2/4$. The solution is $u_0=64/3$, $u_1=61/3$, $u_2=56/3$, $u_3=15$. From 4 the step goes to 3, so the return time is $1+15=16$.

**Solution 31.8.** (a) After: from 8 the number goes to 9 with chance $2/10$ and to 7 with chance $8/10$. Before: by Bayes' rule,

$$\begin{aligned}P(k_{t-1}=7\mid k_t=8)&=\frac{\pi_7P(7\to8)}{\pi_8}\\&=\frac{120\times3/10}{45}=0.8,\end{aligned}$$

and in the same way

$$P(k_{t-1}=9\mid k_t=8)=\frac{10\times9/10}{45}=0.2 .$$

The two distributions agree, with the mean 7.4.

(b) By (31.421) with $m=2$ the mean is $5+(0.8)^2\times3=6.92$, both before and after. Both lie nearer to $N/2=5$ than 8 does.

[^310-1]: Type D. M. Planck, “Allgemeines zur neueren Entwicklung der Wärmetheorie”, [*Zeitschrift für physikalische Chemie* 8](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1891_8) (1891), 647–656, lecture at Halle, 24 September 1891; pp. 648 and 656.

[^310-2]: Type D. L. Boltzmann, [*Vorlesungen über Gastheorie*, I. Theil](https://archive.org/details/vorlesungenber01bolt/page/60) (Leipzig: Barth, 1896; preface dated September 1895), p. 60. The same page says that this is shown there in a very special case only.

[^310-3]: Type D. M. Planck, [*Vorlesungen über Thermodynamik*](https://archive.org/details/vorlesungenbert00plangoog) (Leipzig: Veit, 1897; preface dated April 1897), § 136, p. 96.

[^311-1]: Type D. M. Planck, “Allgemeines zur neueren Entwicklung der Wärmetheorie”, [*Zeitschrift für physikalische Chemie* 8](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1891_8/page/n654/mode/1up) (1891), 647–656. The heading on p. 647 names the sections, the assembly, the town and the day.

[^311-2]: Type H. D. Hoffmann, “Planck, Max”, [*Neue Deutsche Biographie* 20](https://www.deutsche-biographie.de/gnd118594818.html). Type R for the call to Berlin after Kirchhoff's death, Planck, [*Vorträge, Reden, Erinnerungen*](https://archive.org/details/MaxPlanckVortraegeRedenErinnerungen), “Wissenschaftliche Selbstbiographie”, written 1945, p. 59 (extraordinary professor in 1889, full professor from 1892). Other accounts differ on the rank of 1889.

[^311-3]: Type D. [Planck 1891, p. 647](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1891_8/page/n654/mode/1up).

[^311-4]: Type D. [Planck 1891, pp. 647–648](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1891_8/page/n655/mode/1up). Both quotations are on p. 648.

[^311-5]: Type D. [Planck 1891, p. 648](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1891_8/page/n655/mode/1up).

[^311-6]: Type D. [Planck 1891, pp. 648–649](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1891_8/page/n656/mode/1up).

[^311-7]: Type D. [Planck 1891, pp. 649–650](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1891_8/page/n656/mode/1up). The quoted words are on p. 650. The gloss on “compensation” is this book's.

[^311-8]: Type D. [Planck 1891, pp. 650–651](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1891_8/page/n657/mode/1up) for the slow processes and the states of the equation of state; the grouping in three is this book's.

[^311-9]: Type D. [Planck 1891, pp. 651–652](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1891_8/page/n659/mode/1up). The quotation and the platinum foil are on p. 652.

[^311-10]: Type D. [Planck 1891, pp. 652–654](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1891_8/page/n660/mode/1up).

[^311-11]: Type D. [Planck 1891, p. 655](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1891_8/page/n662/mode/1up). The statement about Ostwald's search is Planck's report of what Ostwald had said.

[^311-12]: Type D. [Planck 1891, pp. 655–656](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1891_8/page/n662/mode/1up). The quotation is on p. 656.

[^311-13]: Type D. [Planck 1891, p. 656](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1891_8/page/n663/mode/1up).

[^311-14]: Type D. [Planck 1891, p. 656](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1891_8/page/n663/mode/1up). The reading of the sentence after the translation is this book's.

[^311-15]: Type D. M. Planck, [*Über den zweiten Hauptsatz der mechanischen Wärmetheorie*](https://edoc.hu-berlin.de/bitstream/handle/18452/734/planck.pdf#page=2) (München: Ackermann, 1879), p. 1.

[^311-16]: Type D. [Planck 1879, pp. 2–5](https://edoc.hu-berlin.de/bitstream/handle/18452/734/planck.pdf#page=3).

[^311-17]: Type R. Planck, “Wissenschaftliche Selbstbiographie”, written 1945, in [*Vorträge, Reden, Erinnerungen*](https://archive.org/details/MaxPlanckVortraegeRedenErinnerungen), p. 57.

[^311-18]: Type D. [Planck 1879, footnote on pp. 10–11](https://edoc.hu-berlin.de/bitstream/handle/18452/734/planck.pdf#page=7). The quotation is on p. 10.

[^311-19]: Type D. [Planck 1879, pp. 36–37](https://edoc.hu-berlin.de/bitstream/handle/18452/734/planck.pdf#page=20). The quotation is on p. 37, as are the remarks on Clausius, on novelty and on equilibria short of the maximum.

[^311-20]: Type D. [Planck 1879, p. 43](https://edoc.hu-berlin.de/bitstream/handle/18452/734/planck.pdf#page=23).

[^311-21]: Type D. [Planck 1879, p. 42](https://edoc.hu-berlin.de/bitstream/handle/18452/734/planck.pdf#page=23).

[^311-22]: Type D. M. Planck, “Verdampfen, Schmelzen und Sublimiren”, [*Annalen der Physik und Chemie* 15](https://archive.org/details/sim_annalen-der-physik_1882_15_3) (1882), 446–475, at pp. 474–475; dateline on p. 475. The pages of Maxwell's book that the footnote cites were not read for this section.

[^311-23]: Type D. M. Planck, “Ueber das Princip der Vermehrung der Entropie. Erste Abhandlung”, [*Annalen der Physik und Chemie* 30](https://archive.org/details/sim_annalen-der-physik_1887_30_4/page/n17/mode/1up) (1887), 562–582, at p. 562; dateline on p. 582, Kiel, December 1886. In the copy read the word “Bewegungen” has letters set upside down.

[^311-24]: Type D. [Planck 1887, p. 564 and footnote 1 of p. 565](https://archive.org/details/sim_annalen-der-physik_1887_30_4/page/n19/mode/1up).

[^311-25]: Type D. [Planck 1887, pp. 565–566](https://archive.org/details/sim_annalen-der-physik_1887_30_4/page/n20/mode/1up). The quotation is on p. 565.

[^311-26]: Type D. [Planck 1887, p. 582](https://archive.org/details/sim_annalen-der-physik_1887_30_4/page/n37/mode/1up).

[^311-27]: Type D. R. Clausius, [*Die kinetische Theorie der Gase*](https://archive.org/details/diemechanischew04claugoog), ed. M. Planck and C. Pulfrich (Braunschweig: Vieweg, 1889–1891), the editors' preface; the date of Clausius's death, the state of the manuscript and Pulfrich's tie to Clausius pp. V–VI, the remarks on criticism and hypotheses p. VIII.

[^311-28]: Not a claim about the past. (31.1) is (18.542) and (18.550) restated with their premises.

[^311-29]: Type D. [Planck 1879, pp. 8–36](https://edoc.hu-berlin.de/bitstream/handle/18452/734/planck.pdf#page=6); M. Planck, [*Vorlesungen über Thermodynamik*](https://archive.org/details/vorlesungenbert00plangoog) (Leipzig: Veit, 1897), §§ 116–133, pp. 80–93. The order of the steps below follows these; the notation and the completions are this book's.

[^311-30]: Type D. [Planck 1897](https://archive.org/details/vorlesungenbert00plangoog), § 116, p. 80 (the exclusion, as a proposition of experience), and § 118, p. 81 (the argument for the gas). The name of the machine is given there as Ostwald's proposal.

[^311-31]: Type D for the constructions: [Planck 1879, pp. 8–19](https://edoc.hu-berlin.de/bitstream/handle/18452/734/planck.pdf#page=6), and Planck 1897, §§ 119–126, pp. 82–87. The formulas (31.5) and (31.7) and the argument from conservation of energy are written out by this book.

[^311-32]: Type D for the construction with reservoirs and the two results: [Planck 1879, pp. 28–31](https://edoc.hu-berlin.de/bitstream/handle/18452/734/planck.pdf#page=16), equations (32)–(37); Planck 1897, §§ 128–131, pp. 88–92. The inequality for the logarithm is this book's.

[^311-33]: Type D. [Planck 1879, p. 43](https://edoc.hu-berlin.de/bitstream/handle/18452/734/planck.pdf#page=23); [Planck 1897](https://archive.org/details/vorlesungenbert00plangoog), § 132, pp. 92–93; Planck 1891, pp. 651–653. The remark on heat capacities is this book's.

[^311-34]: Type D. [Planck 1887, p. 566](https://archive.org/details/sim_annalen-der-physik_1887_30_4/page/n21/mode/1up).

[^311-35]: Type D. [Planck 1879, pp. 22–25](https://edoc.hu-berlin.de/bitstream/handle/18452/734/planck.pdf#page=13), equations (24)–(28). The numbers are chosen and computed by this book.

[^311-36]: Type D. The sources are those of notes [^311-14], [^311-19], [^311-22], [^311-25] and [^311-26]. The list is this book's summary.

[^311-37]: Type R. Planck, “Wissenschaftliche Selbstbiographie”, written 1945, in [*Vorträge, Reden, Erinnerungen*](https://archive.org/details/MaxPlanckVortraegeRedenErinnerungen), p. 63.

[^311-38]: Type D. [Planck 1879, pp. 32–37](https://edoc.hu-berlin.de/bitstream/handle/18452/734/planck.pdf#page=18); the assumption is on p. 33, and its general form is in the footnote on p. 10.

[^312-1]: Type D. G. Kirchhoff, [*Vorlesungen über die Theorie der Wärme*](https://archive.org/details/rcin.org.pl.WA35_14012_5266_Vorlesungen_73731), ed. M. Planck (Leipzig: Teubner, 1894), editor's preface; read in the machine text of the scan.

[^312-2]: Type D. L. Boltzmann, “Ueber den Beweis des Maxwell'schen Geschwindigkeitsvertheilungsgesetzes unter Gasmolecülen”, [*Annalen der Physik und Chemie* 53](https://archive.org/details/sim_annalen-der-physik_1894_53_12) (1894), 955–958, a reprint from the *Sitzungsberichte* of the Bavarian Academy, vol. 24. The reprint was read; the Academy's printing was not. The date 5 May 1894 is given by Planck (note 8 below), p. 220. The head of the reprint cites part 3 of the volume, Boltzmann's later footnote part 2.

[^312-3]: Type D. Kirchhoff, pp. 145–146. The book's $N$ and $f$ are on p. 145, the potential $V$ on p. 146.

[^312-4]: Type D. Kirchhoff, pp. 145–148. Equations (31.66)–(31.69) rewrite the page in the letters of this section; the quoted sentence and “so muss also sein” are on p. 148, the editor's footnote on $t$ on p. 146.

[^312-5]: Type D. Boltzmann 1894, pp. 955–956.

[^312-6]: Type D. Boltzmann 1894, pp. 956–957. Equations (31.70) and (31.71) and the numbers are this book's.

[^312-7]: Type D. Boltzmann 1894, pp. 957–958. The quotation on the second case is on p. 958; the sentence on other laws is on p. 957.

[^312-8]: Type D. M. Planck, “Ueber den Beweis des Maxwell'schen Geschwindigkeitsvertheilungsgesetzes unter Gasmolecülen”, [*Annalen der Physik und Chemie* 55](https://archive.org/details/sim_annalen-der-physik_1895_55_5) (1895), 220–222, a reprint from the same *Sitzungsberichte*, vol. 24, part 4. The month November 1894 is in Boltzmann's footnote 2 on p. 223 of the same *Annalen* volume.

[^312-9]: Type D. Planck 1895, pp. 220–222: the defense and the admission on pp. 220–221, the reasoning on independence on p. 221, the reversal and the theorem of mechanics on pp. 221–222.

[^312-10]: Type D. Boltzmann, “Nochmals das Maxwell'sche Vertheilungsgesetz der Geschwindigkeiten”, *Annalen der Physik und Chemie* 55 (1895), 223–224, p. 224 (same scan as note 8), and [*Vorlesungen über Gastheorie*, I](https://archive.org/details/vorlesungenber01bolt/page/44) (Leipzig: Barth, 1896), p. 44. The premises (a) and (c), equations (31.72)–(31.74) and the example are this book's.

[^312-11]: Type D. Boltzmann 1895, p. 223. The paper of 1878 that he cites is “Weitere Bemerkungen über Wärmetheorie”, Vienna *Sitzungsberichte* 78 (June 1878).

[^312-12]: Type D. Boltzmann, *Gastheorie*, I, pp. 44–45; the list is the footnote on p. 45.

[^312-13]: Type D. Boltzmann, [*Vorlesungen über Gastheorie*, II](https://archive.org/details/vorlesungenber02bolt) (Leipzig: Barth, 1898), § 92, pp. 260–263.

[^312-14]: Type D. Boltzmann, *Gastheorie*, II, § 93, pp. 264–265. The section takes its cycles and notation from § 81, which is not reported here.

[^312-15]: Type D. Boltzmann, *Gastheorie*, II, p. 265, quoting Maxwell from the *Philosophical Magazine*, series 4, vol. 35 (1868), p. 187. The argument (31.77)–(31.78) is a modern proof.

[^312-16]: Type H. [*Neue Deutsche Biographie* 11](https://www.deutsche-biographie.de/gnd118723146.html), “Kirchhoff, Gustav Robert”: died at Berlin on 17 October 1887.

[^313-1]: Type H. W. Höflechner (ed.), University of Graz [exhibition catalog, 2006, p. 46](https://static.uni-graz.at/fileadmin/Wissenschaftsgeschichte/katalog.pdf#page=46), for the honorary doctorate and Boltzmann's part in the discussion. The diploma was not inspected. In the quotations from the letters in *Nature* the italics of the print are omitted.

[^313-2]: Type D, recollections written within three months. G. H. Bryan, “Prof. Boltzmann and the Kinetic Theory of Gases”, [*Nature* 51](https://archive.org/details/sim_nature-uk_1894-11-08_51_1306) (8 November 1894), p. 31; E. P. Culverwell, “The Kinetic Theory of Gases”, [*Nature* 51](https://archive.org/details/sim_nature-uk_1894-11-22_51_1308) (22 November 1894), pp. 78–79. Culverwell writes “as far as I recollect”.

[^313-3]: Type D. Culverwell, “Dr. Watson's Proof of Boltzmann's Theorem on Permanence of Distributions”, [*Nature* 50](https://archive.org/details/sim_nature-uk_1894-10-25_50_1304) (25 October 1894), p. 617, dated Trinity College, 12 October. He cites Watson's second edition, p. 43; the book itself was not read for this section. The statement that $E$ and $H$ differ by a constant multiple of the number of molecules is this book's.

[^313-4]: Type D. Culverwell, *Nature* 50, p. 617 (note 3). The words are Culverwell's English.

[^313-5]: Type D. S. H. Burbury, “Boltzmann's Minimum Function”, [*Nature* 51](https://archive.org/details/sim_nature-uk_1894-11-22_51_1308) (22 November 1894), p. 78. Equations (31.123)–(31.126) are a modern proof.

[^313-6]: Type D. Letters in *Nature* 51: H. W. Watson, [29 November 1894](https://archive.org/details/sim_nature-uk_1894-11-29_51_1309), p. 105; J. Larmor, [13 December](https://archive.org/details/sim_nature-uk_1894-12-13_51_1311), pp. 152–153; Burbury and Bryan, [20 December](https://archive.org/details/sim_nature-uk_1894-12-20_51_1312), pp. 175–176. Bryan cites Lorentz, Vienna *Sitzungsberichte*, 1887, p. 115, which is not reported here.

[^313-7]: Type D. Culverwell, “Boltzmann's Minimum Theorem”, [*Nature* 51](https://archive.org/details/sim_nature-uk_1895-01-10_51_1315) (10 January 1895), p. 246.

[^313-8]: Type D. Burbury, “Boltzmann's Minimum Function”, [*Nature* 51](https://archive.org/details/sim_nature-uk_1895-01-31_51_1318) (31 January 1895), p. 320.

[^313-9]: Type D. L. Boltzmann, “On Certain Questions of the Theory of Gases”, [*Nature* 51](https://archive.org/details/sim_nature-uk_1895-02-28_51_1322) (28 February 1895), pp. 413–415; the quotation is on p. 414. The paper of 1877 is the subject of §28.3.

[^313-10]: Type D. Boltzmann 1895, pp. 414–415. The comparison with oxygen and nitrogen is paraphrased from p. 414.

[^313-11]: Type D. Boltzmann 1895, p. 415; Burbury's words are in the letter of note 5.

[^313-12]: Type D. Boltzmann 1895, p. 415. The letter has “abscissæ” and writes the ordinates $y_1$, $y_2,\dots$ for the successive windows.

[^313-13]: Type D. Boltzmann 1895, p. 415. Equations (31.128), (31.129), (31.131), (31.132) and the numbers for $n=1000$ are modern.

[^313-14]: Type D. Culverwell, “Professor Boltzmann's Letter on the Kinetic Theory of Gases”, [*Nature* 51](https://archive.org/details/sim_nature-uk_1895-04-18_51_1329) (18 April 1895), p. 581, dated 6 March. The argument with $\mu$ on the two sets is this book's.

[^313-15]: Type D. Boltzmann, second letter under the same title, *Nature* 51, p. 581 (note 14), signed Paris, 6 April.

[^313-16]: Type D. Burbury, “Boltzmann's Minimum Function”, [*Nature* 52](https://archive.org/details/sim_nature-uk_1895-05-30_52_1335) (30 May 1895), pp. 104–105. He refers to Culverwell's letter of 18 April and to one of Bryan's of 9 May.

[^313-17]: Type D. Burbury, *Nature* 52, pp. 104–105 (note 16); Culverwell, [*Nature* 52](https://archive.org/details/sim_nature-uk_1895-06-13_52_1337) (13 June 1895), p. 149, paraphrased.

[^313-18]: Type D. Boltzmann, “On the Minimum Theorem in the Theory of Gases”, [*Nature* 52](https://archive.org/details/sim_nature-uk_1895-07-04_52_1340) (4 July 1895), p. 221.

[^313-19]: Type D. Boltzmann, *Nature* 51, p. 415 (note 9). Apart from the two quotations the five sentences are a paraphrase.

[^313-20]: Type D. Burbury, [*Nature* 52](https://archive.org/details/sim_nature-uk_1895-08-01_52_1344) (1 August 1895), pp. 316–317, paraphrased.

[^314-1]: Type D. L. Boltzmann, [*Vorlesungen über Gastheorie*, I. Theil](https://archive.org/details/vorlesungenber01bolt) (Leipzig: J. A. Barth, 1896), title page; preface, pp. v–vi, signed “Wien, im September 1895”. A footnote that cites “Vorlesung über Gastheorie p. 42. 1895, Leipzig bei J. A. Barth” is in L. Boltzmann, [*Annalen der Physik und Chemie* 57](https://archive.org/details/sim_annalen-der-physik_1896_57_4) (1896), p. 773, in a paper dated Vienna, 20 March 1896. That the day of issue was not found is this book's statement about its search.

[^314-2]: Type D. Boltzmann, [*Gastheorie* I](https://archive.org/details/vorlesungenber01bolt), preface, pp. v–vi.

[^314-3]: Type D. L. Boltzmann, letter in [*Nature* 52](https://archive.org/details/sim_nature-uk_1895-07-04_52_1340) (issue of 4 July 1895), p. 221. The words in quotation marks are Boltzmann's English; the description of Burbury's condition after the colon is this book's summary.

[^314-4]: Type D. [*Gastheorie* I](https://archive.org/details/vorlesungenber01bolt), § 3, pp. 15–17, head of the section and eqs. 9 and 12. The letters $d^3v$, $\mathbf v$, $\mathbf e$ are this book's; the source writes components and $d\omega$.

[^314-5]: Type D. [*Gastheorie* I](https://archive.org/details/vorlesungenber01bolt), § 3, p. 17.

[^314-6]: Type D. [*Gastheorie* I](https://archive.org/details/vorlesungenber01bolt), § 3, p. 20, eqs. 16 and 17 and footnote 1. The footnote cites *Nature*, vol. 51, p. 78, and Boltzmann's “Weitere Bemerkungen über Wärmetheorie”, Vienna *Sitzungsberichte* vol. 78, June 1878.

[^314-7]: Type D. [*Gastheorie* I](https://archive.org/details/vorlesungenber01bolt), § 3, pp. 20–21. The sentence on where the cylinders lie is this book's explanation.

[^314-8]: Type D. [*Gastheorie* I](https://archive.org/details/vorlesungenber01bolt), § 3, p. 21.

[^314-9]: Type D. [*Gastheorie* I](https://archive.org/details/vorlesungenber01bolt), § 3, p. 21.

[^314-10]: Type D. [*Gastheorie* I](https://archive.org/details/vorlesungenber01bolt), § 3, p. 22.

[^314-11]: Type D. [*Gastheorie* I](https://archive.org/details/vorlesungenber01bolt), § 3, p. 23.

[^314-12]: Type D. [*Gastheorie* I](https://archive.org/details/vorlesungenber01bolt), § 3, p. 22, with a footnote to Kirchhoff's lectures on the theory of heat, lecture 14, § 2, p. 145.

[^314-13]: Type D. L. Boltzmann, [*Annalen der Physik und Chemie* 55](https://archive.org/details/sim_annalen-der-physik_1895_55_5) (1895), p. 223: “molecular ungeordnet ist und bleibt” (“is and remains molecular-disordered”, this book's translation).

[^314-14]: Type D for the collision figure and the equality of the elements: [*Gastheorie* I](https://archive.org/details/vorlesungenber01bolt), § 4, pp. 24–27. Equations (31.183) in vector form and the argument from the square of the map are this book's.

[^314-15]: Type D. [*Gastheorie* I](https://archive.org/details/vorlesungenber01bolt), § 4, p. 29, eqs. 22 and 23.

[^314-16]: Type D. [*Gastheorie* I](https://archive.org/details/vorlesungenber01bolt), § 4, pp. 30–31, eqs. 25 and 26.

[^314-17]: Type D. [*Gastheorie* I](https://archive.org/details/vorlesungenber01bolt), § 5, pp. 32–33, eq. 28; the footnote on p. 34 refers to the paper of October 1872. E. P. Culverwell, letter in [*Nature* 50](https://archive.org/details/sim_nature-uk_1894-10-25_50_1304) (25 October 1894), p. 617. The statement on earlier uses is limited to the pages read.

[^314-18]: Type D. [*Gastheorie* I](https://archive.org/details/vorlesungenber01bolt), § 5, pp. 35–38, eqs. 31a, 32 and 33. Boltzmann counts the change for the direct and for the inverse collisions and takes the mean; (31.186) and (31.187) are those two counts.

[^314-19]: Type D. [*Gastheorie* I](https://archive.org/details/vorlesungenber01bolt), § 5, p. 38; the premises on forces, walls and uniformity are on p. 17 and in the head of § 3 on p. 15. The list of premises is this book's.

[^314-20]: Type D. [*Gastheorie* I](https://archive.org/details/vorlesungenber01bolt), § 5, p. 32.

[^314-21]: Type D for the paper: H. A. Lorentz, “Über das Gleichgewicht der lebendigen Kraft unter Gasmolekülen”, Vienna *Sitzungsberichte* vol. 95 (1887), pp. 115–152, §§ 11–14. Read in the reprint in Lorentz, [*Collected Papers* 6](https://lorentz.leidenuniv.nl/IL-publications/sources/Lorentz_SKAW_1887.pdf) (1938), pp. 85–91, page images of pp. 89–91 and machine-read text for the rest; the printing of 1887 was not opened. The identification with the page of 1896 is this book's inference. The criticism is in § 1, p. 74 of the reprint (machine-read text), and the report of Boltzmann's letter on p. 103 (page image). Boltzmann's paper of the same volume, “Neuer Beweis zweier Sätze über das Wärmegleichgewicht unter mehratomigen Gasmolekülen”, pp. 153–164, was not opened. The date of submission, 20 January 1887, is that of A. J. Kox's [bibliography of Lorentz](https://lorentz.leidenuniv.nl/IL-publications/Lorentz_bibliography.pdf).

[^314-22]: Not a claim about the past. The paper of 1872 is that of §24.6, with (24.301). The relation (31.189) is this book's computation; it takes $f$ in 1896 as a density in the three velocity components.

[^314-23]: Type D. [*Gastheorie* I](https://archive.org/details/vorlesungenber01bolt), § 5, footnote on pp. 33–34, eqs. 29–31.

[^314-24]: Type D. [*Gastheorie* I](https://archive.org/details/vorlesungenber01bolt), § 5, p. 32, and § 7, p. 47.

[^314-25]: Not a claim about the past. A computation of this book for the stated example. Along the axis, $f$ has the mean of two Gaussians of spread $s$ centered at $\pm2s$, so the mean square of that component is $5s^2$; across the axis it is $s^2$ in each direction. The sum $7s^2$ fixes the spread $\sqrt{7/3}\,s$ of $M$.

[^314-26]: Type D for the quoted conclusion: [*Gastheorie* I](https://archive.org/details/vorlesungenber01bolt), § 5, p. 38. The example of the bounded function and the statement of what is missing are this book's.

[^314-27]: Type D. [*Gastheorie* I](https://archive.org/details/vorlesungenber01bolt), § 6, pp. 39–42, eq. 35. The paper cited there is Vienna *Sitzungsberichte* vol. 76, 11 October 1877.

[^314-28]: Type D. [*Gastheorie* I](https://archive.org/details/vorlesungenber01bolt), § 8, p. 59.

[^314-29]: Type D. The steps after the quoted form of $H$ are written here with $k_{\rm B}$; Boltzmann uses a gas constant $R$ and the mass $M$ of the hydrogen molecule, pp. 59–60.

[^314-30]: Type D. [*Gastheorie* I](https://archive.org/details/vorlesungenber01bolt), § 8, p. 61.

[^314-31]: Type D. [*Gastheorie* I](https://archive.org/details/vorlesungenber01bolt), § 8, pp. 60–61; the fuller proof is announced for the end of § 19.

[^314-32]: Type D. [*Gastheorie* I](https://archive.org/details/vorlesungenber01bolt), § 8, p. 60. The remark on the direction of the inference is this book's.

[^314-33]: Type D. Loschmidt's reversal and Boltzmann's reply of 1877 are told in §§28.2–28.3. The page of 1896 introduces it as made “schon längst einmal” (long ago): [*Gastheorie* I](https://archive.org/details/vorlesungenber01bolt), § 6, p. 42.

[^314-34]: Type D. [*Gastheorie* I](https://archive.org/details/vorlesungenber01bolt), § 6, p. 42.

[^314-35]: Type D. [*Gastheorie* I](https://archive.org/details/vorlesungenber01bolt), § 6, pp. 42–43.

[^314-36]: Not a claim about the past. A computation of this book, not a measurement and not in any source. Disks move freely, reflect elastically at the walls and, when two touch, exchange the velocity components along the line of centers. The rings are $[0,2/9)$, $[2/9,4/9)$ and so on in $v^2$, so that the starting value $v^2=1$ is the middle of a ring. The value $-2.506$ is $\sum p_k\ln p_k$ for $p_k=(1-q)q^k$ with $q=e^{-2/9}$. The run uses 400 disks; its sum is a sample value and not that of a density $f$.

[^314-37]: Type D. [*Gastheorie* I](https://archive.org/details/vorlesungenber01bolt), § 6, p. 43.

[^314-38]: Type D. [*Gastheorie* I](https://archive.org/details/vorlesungenber01bolt), § 6, p. 44, with a footnote to *Nature* of 28 February 1895, vol. 51, p. 413.

[^314-39]: Type D. [*Gastheorie* I](https://archive.org/details/vorlesungenber01bolt), § 6, pp. 44–45.

[^314-40]: Type D. O. E. Lanford III, “On a derivation of the Boltzmann equation”, [*Astérisque* 40](https://www.numdam.org/article/AST_1976__40__117_0.pdf) (1976), pp. 117–137: introduction, p. 117 (machine-read text), and theorem, p. 131 (page image). The article does not give the proof; it refers to an outline in Lecture Notes in Physics 38 (1975), pp. 1–111, which was not opened for this book.

[^315-1]: *Tageblatt der 67. Versammlung der Gesellschaft deutscher Naturforscher und Aerzte in Lübeck vom 16. bis 21. September 1895*, pp. 20–21, [online](https://epub.ub.uni-muenchen.de/11458/1/4H.lit.2300_67.pdf). Type D.

[^315-2]: L. Boltzmann, “Ein Wort der Mathematik an die Energetik”, *Annalen der Physik und Chemie* 57 (1896) 39–71, at p. 39, [online](https://archive.org/details/sim_annalen-der-physik_1896_57_1). Type D.

[^315-3]: M. Planck, “Gegen die neuere Energetik”, *Annalen der Physik und Chemie* 57 (1896) 72–78, at p. 72, [online](https://archive.org/details/sim_annalen-der-physik_1896_57_1). Type D.

[^315-4]: W. Ostwald, “Zur Energetik”, *Annalen der Physik und Chemie* 58 (1896) 154–167, at p. 159, [online](https://archive.org/details/sim_annalen-der-physik_1896_58_1); Boltzmann (note 2), p. 40. Type D (Ostwald's statement about 1892 is made four years after the event). Ostwald writes on the same page that Boltzmann agreed to accept the manuscript, and that after what Ostwald believed to be a delay in the printing of the catalog Ostwald printed the paper elsewhere and gave up its place in the catalog. W. Höflechner states instead that Boltzmann and Walther Dyck gently turned the manuscript down, as not fitting the scope of the volume: *Ludwig Boltzmann 2006* (exhibition catalog, Graz), [online](https://static.uni-graz.at/fileadmin/Wissenschaftsgeschichte/katalog.pdf), PDF p. 47. Type H. The two accounts do not agree.

[^315-5]: *Tageblatt* (note 1), pp. 20–21, 69, 105, 125 and 143; the date of the lecture is in the heading of the printed text (note 13). Type D.

[^315-6]: Two letters of Georg Helm to Elise Helm from Lübeck, as quoted by Höflechner (note 4), PDF pp. 55–56. Type D for the letters and Type H for the edition used; paraphrase. The count of hearers is Helm's estimate. The statement about the British Association is Höflechner's, p. 54, with words that Höflechner quotes from a source not opened here. Type H.

[^315-7]: A. Sommerfeld's recollection of 1944, as quoted by Höflechner (note 4), PDF p. 54, who does not name the place of print there. The reference *Wiener Chemiker-Zeitung* 47 (1944) 25 is taken from R. Deltete, *Synthese* 119 (1999) 45–68. Neither article was opened. Type R; paraphrase.

[^315-8]: W. Ostwald, *Lebenslinien*, part II (1927), pp. 180–181, read in a transcription with page marks, at zeno.org under Naturwissenschaften, Ostwald, *Lebenslinien*, Zweiter Teil (the site has no secure address). Type R; paraphrase.

[^315-9]: G. Helm, “Zur Energetik”, *Annalen der Physik und Chemie* 57 (1896) 646–659, at p. 656, [online](https://archive.org/details/sim_annalen-der-physik_1896_57_4). Type D.

[^315-10]: Boltzmann (note 2), p. 60. Type D.

[^315-11]: Höflechner (note 4), PDF p. 54. Type H. The daily sheet pages used are those of notes 1 and 5.

[^315-12]: *Tageblatt* (note 1), pp. 20–21 and 105; L. Boltzmann, “On certain Questions of the Theory of Gases”, *Nature* 51 (1895) 413–415, at p. 415, [online](https://archive.org/details/sim_nature-uk_1895-02-28_51_1322). Type D.

[^315-13]: W. Ostwald, “Die Überwindung des wissenschaftlichen Materialismus”, lecture of 20 September 1895, *Zeitschrift für physikalische Chemie* 18 (1895) 305 ff., at pp. 305–306, 310 and 312, [online](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1895_18). Type D.

[^315-14]: Ostwald (note 13), pp. 312–313. Type D.

[^315-15]: Ostwald (note 13), p. 315. Type D.

[^315-16]: Ostwald (note 13), p. 313. Type D. The English of the commandment is this book's rendering of Ostwald's wording.

[^315-17]: Boltzmann (note 2), pp. 39–71; date on p. 71. Type D.

[^315-18]: Boltzmann (note 2), pp. 40–41, 57–61 and 68. Type D.

[^315-19]: Boltzmann (note 2), p. 68. Type D.

[^315-20]: Boltzmann (note 2), p. 64. Type D.

[^315-21]: Boltzmann (note 2), p. 71. Type D.

[^315-22]: Planck (note 3), p. 73. Type D.

[^315-23]: Planck (note 3), pp. 73–74. Type D.

[^315-24]: This book's computation, with $R=8.314462618$ J/(mol K). Not a claim about the past.

[^315-25]: Planck (note 3), pp. 74–75. Type D.

[^315-26]: This book's computation; monatomic ideal gas, $C_V=\frac32R$. Not a claim about the past.

[^315-27]: Ostwald (note 4), pp. 165–167. Type D; paraphrase.

[^315-28]: Boltzmann (note 2), pp. 48–49, citing Ostwald's *Lehrbuch der allgemeinen Chemie*, vol. II. Type D. Boltzmann writes $\Phi=C-RT\ln(v/v_0)$ for the volume energy.

[^315-29]: This book's statement and proof. Not a claim about the past.

[^315-30]: Planck (note 3), p. 77. Type D; paraphrase.

[^315-31]: This book's computation. The period follows from the first equation of (31.246) with $g_{\rm e}=9.80665$ m/s². Not a claim about the past.

[^315-32]: Boltzmann (note 2), p. 45, citing M. Planck, *Das Princip der Erhaltung der Energie* (1887), p. 148. Type D.

[^315-33]: Boltzmann (note 2), pp. 40–41. Type D; paraphrase. The paper of Helm is in *Zeitschrift für Mathematik und Physik* 35 (1890) 307, as cited by Helm (note 9), p. 646; it was not opened.

[^315-34]: Helm (note 9), pp. 646–649. Type D; paraphrase.

[^315-35]: L. Boltzmann, “Zur Energetik”, *Annalen der Physik und Chemie* 58 (1896) 595–598, at p. 595, [online](https://archive.org/details/sim_annalen-der-physik_1896_58_3). Type D.

[^315-36]: Boltzmann (note 2), pp. 57–59. Type D; paraphrase.

[^315-37]: This book's computation; the inequality (31.251) is modern notation. Not a claim about the past.

[^315-38]: Boltzmann (note 35), p. 597. Type D.

[^315-39]: Boltzmann (note 2), pp. 68–69. Type D.

[^315-40]: This book's example and computation. Not a claim about the past.

[^315-41]: Ostwald (note 4), p. 154. Type D; paraphrase.

[^315-42]: Ostwald, *Lebenslinien* II (note 8), pp. 213–220. Type R; paraphrase.

[^315-43]: Ostwald (note 4), pp. 165 and 167. Type D.

[^315-44]: Boltzmann (note 35), p. 595; the contents of *Annalen* volumes 58 and 59 (1896), searched for a second paper of Planck on the subject. Type D.

[^315-45]: Planck (note 3), pp. 75–77. Type D.

[^315-46]: Planck (note 3), pp. 75 and 77–78. Type D.

[^315-47]: M. Planck, “Wissenschaftliche Selbstbiographie” (written 1945), in *Vorträge, Reden, Erinnerungen*, p. 63, [online](https://archive.org/details/MaxPlanckVortraegeRedenErinnerungen). Type R.

[^315-48]: E. Zermelo, “Ueber einen Satz der Dynamik und die mechanische Wärmetheorie”, *Annalen der Physik und Chemie* 57 (1896) 485–494, [online](https://archive.org/details/sim_annalen-der-physik_1896_57_3). Type D. That Zermelo was Planck's assistant rests on V. Peckhaus, *Neue Deutsche Biographie* 28 (2024) 659–660, [online](https://www.deutsche-biographie.de/sfz143025.html). Type H.

[^315-49]: Helm (note 9), p. 652. Type D; paraphrase.

[^316-1]: Type H for the birth date: [MacTutor History of Mathematics, “Jules Henri Poincaré”](https://mathshistory.st-andrews.ac.uk/Biographies/Poincare/). The note of 1889 is cited below.

[^316-2]: Type H. V. Peckhaus, [“Zermelo, Ernst”, *Neue Deutsche Biographie* 28](https://www.deutsche-biographie.de/sfz143025.html) (2024), 659–660: “1894–97 war er Assistent von Max Planck”.

[^316-3]: Type D. H. Poincaré, [*Comptes rendus* 108](https://archive.org/details/comptes-rendus-hebdomadaires-academie-des-sciences_1889-03-18_108_11), 550–553 (session of 18 March 1889), p. 550.

[^316-4]: Type D. The same note, pp. 550–553. The quoted sentences stand on p. 552; the remark that the explanation must be sought elsewhere runs from p. 552 to p. 553. The equations are printed with $d$ where this book writes $\partial$.

[^316-5]: Type D. H. Poincaré, “Sur le problème des trois corps et les équations de la dynamique”, [*Acta mathematica* 13](https://archive.org/details/actamathematica13upps) (1890), 1–270, pp. 52–57. Zermelo calls it the “Preisschrift”, *Annalen* 57, p. 485.

[^316-6]: Type D. [*Acta* 13](https://archive.org/details/actamathematica13upps), pp. 67–68.

[^316-7]: Type D. [*Acta* 13](https://archive.org/details/actamathematica13upps), p. 69.

[^316-8]: Type D. [*Acta* 13](https://archive.org/details/actamathematica13upps), p. 69.

[^316-9]: Type D for the printed condition, [*Acta* 13](https://archive.org/details/actamathematica13upps), p. 69. The argument with the function $c$ is this book's wording of it.

[^316-10]: Type D. [*Acta* 13](https://archive.org/details/actamathematica13upps), p. 70.

[^316-11]: Type D. [*Acta* 13](https://archive.org/details/actamathematica13upps), p. 71.

[^316-12]: Type D. [*Acta* 13](https://archive.org/details/actamathematica13upps), pp. 71–72. The memoir also extends the theorem to any number of variables and to a positive invariant of finite total value, p. 73.

[^316-13]: Type H. H.-D. Ebbinghaus, *Ernst Zermelo* (Berlin: Springer, 2007), section 1.2, read in the [publisher's sample](https://download.e-bookshelf.de/download/0000/0114/21/L-G-0000011421-0002344702.pdf), which quotes the printed dissertation. The dissertation was not opened.

[^316-14]: Type R. M. Planck, “Wissenschaftliche Selbstbiographie” (written 1945), in [*Vorträge, Reden, Erinnerungen*](https://archive.org/details/MaxPlanckVortraegeRedenErinnerungen), p. 63.

[^316-15]: Type D. E. Zermelo, [*Annalen der Physik und Chemie* 57](https://archive.org/details/sim_annalen-der-physik_1896_57_3) (1896), 485–494, p. 485.

[^316-16]: Type D. [Zermelo, pp. 486–488](https://archive.org/details/sim_annalen-der-physik_1896_57_3). The quoted words are on p. 488.

[^316-17]: Type D. [Zermelo, p. 489](https://archive.org/details/sim_annalen-der-physik_1896_57_3), which prints the words in italics as part of a longer sentence.

[^316-18]: Type D. [Zermelo, pp. 490–491](https://archive.org/details/sim_annalen-der-physik_1896_57_3). The quoted words are on p. 490. The same page prints Hamilton's equations with the two signs exchanged against the usual convention; the divergence vanishes with either.

[^316-19]: Type D. [Zermelo, p. 492](https://archive.org/details/sim_annalen-der-physik_1896_57_3).

[^316-20]: Type D. [Zermelo, pp. 493–494](https://archive.org/details/sim_annalen-der-physik_1896_57_3).

[^317-1]: Type D. L. Boltzmann, [“Entgegnung auf die wärmetheoretischen Betrachtungen des Hrn. E. Zermelo”](https://archive.org/details/sim_annalen-der-physik_1896_57_4), *Annalen der Physik und Chemie* 57 (1896), 773–784 (dated Vienna, 20 March 1896, p. 784), p. 773. All three quotations and the list of earlier papers are on this page.

[^317-2]: Type D. The same paper, pp. 773–774. The vessel is at rest and the gas in it at rest as a whole.

[^317-3]: Type D. The same paper, p. 775.

[^317-4]: Type D. The same paper, pp. 775–776; the example of the die is on p. 776, and the conclusion on return runs to p. 777.

[^317-5]: Type D. The same paper, p. 777.

[^317-6]: Type D. The same paper, pp. 777–778. The number $6^{-1000}$ is this book's reading of the example.

[^317-7]: Type D. The same paper, appendix, p. 782.

[^317-8]: Type D. The same paper, pp. 782–783. The integral and the two closed forms are on p. 783, where the number of combinations is printed as $N$.

[^317-9]: Type D. The same paper, p. 784: “einhundertmilliontel Secunde”. The page concerns molecules that all have the same speed and are spread fairly evenly. The count of 40 collisions is this book's.

[^317-10]: Type D. E. Zermelo, [“Ueber mechanische Erklärungen irreversibler Vorgänge. Eine Antwort auf Hrn. Boltzmann's ‘Entgegnung’”](https://archive.org/details/sim_annalen-der-physik_1896_59_4), *Annalen der Physik und Chemie* 59 (1896), 793–801 (dated Berlin, 15 September 1896), pp. 793–795.

[^317-11]: Type D. Zermelo's reply of 1896, p. 796: “da nach meiner Auffassung Wahrscheinlichkeit und Dauer eines Zustandes nicht identisch sind”.

[^317-12]: Type D. L. Boltzmann, “Über einen mechanischen Satz Poincaré's”, *Wiener Berichte* 106 (1897), in [*Wissenschaftliche Abhandlungen*](https://archive.org/details/wissenschaftliche-abhandlungen), vol. III (Leipzig, 1909), pp. 587–595, p. 587. Read in this reprint only.

[^317-13]: Type D. The same paper in the reprint: the theorem on p. 592, the remarks on Zermelo's argument and on the number of 1896 on pp. 594–595. The letters $g_0$, $\gamma$, $V$ and $\tau$ are Boltzmann's.

[^317-14]: Type D. The paper of 1897 in the reprint: the proof on pp. 588–591, the theorem on p. 592, the remarks on Zermelo's text on pp. 594–595; the time $\tau$ is discussed again on p. 595.

[^317-15]: Type D. P. and T. Ehrenfest, [“Über zwei bekannte Einwände gegen das Boltzmannsche H-Theorem”](https://www.ilorentz.org/IL-publications/sources/Ehrenfest_07b.pdf), *Physikalische Zeitschrift* 8 (1907), 311–314 (received 10 March 1907), § 6, p. 312. The reference to *Nature* is in a footnote on the same page.

[^317-16]: Type D. Zermelo's reply of 1896, pp. 797–799; the quoted words are on p. 799. Zermelo cites p. 44 of Boltzmann's *Lectures* for the view in question.

[^317-17]: Type D. L. Boltzmann, [“Zu Hrn. Zermelo's Abhandlung ‘Ueber die mechanische Erklärung irreversibler Vorgänge’”](https://archive.org/details/sim_annalen-der-physik_1897_60_2), *Annalen der Physik und Chemie* 60 (1897), 392–398 (dated Vienna, 16 December 1896): the remark on maxima is on p. 398, the turn to the initial state on p. 392.

[^317-18]: Type D. P. and T. Ehrenfest, the paper of 1907, p. 313. The proportions are its equation (7), in which $\Delta=|2k-N|$; for $\Delta/N=\tfrac12$ they give 9, 3, 3 and 1 parts of 16.

[^317-19]: Type D. Zermelo's reply of 1896, p. 795.

[^317-20]: Type D. M. Kac, [“On the notion of recurrence in discrete stochastic processes”](https://doi.org/10.1090/s0002-9904-1947-08927-8), *Bulletin of the American Mathematical Society* 53 (1947), Theorem 2, read in the machine text. The condition is that with certainty the state does not stay absent forever. This book applies the theorem also to the circle of §31.6: with an irrational step every point's path enters every arc, so the condition holds, and the theorem gives the averages 10 and 100 found there.

[^317-21]: Type D. L. Boltzmann, [“Ueber die sogenannte H-Curve”](https://archive.org/details/sim_mathematische-annalen_1898_50), *Mathematische Annalen* 50 (1898), 325–332, pp. 325–327. The quoted phrase on p. 325 reads “unabhängig von ihrer wärmetheoretischen Bedeutung”. Page 326 prints the number of points once as $2N-n+2$ and once as $2N-n+1$; the difference does not affect the counts here.

[^317-22]: Type D. The same paper, pp. 327–330. The quoted sentence is on p. 329; the passage on symmetry begins on p. 328; the three cases are on pp. 329–330. Zermelo's remarks on the width of a maximum and on the speed of equalization are in the reply of 1896, p. 798.

[^317-23]: Type D. Zermelo's reply of 1896, p. 799.

[^317-24]: Type D. The same reply, pp. 799–800.

[^317-25]: Type D. Boltzmann's reply of March 1896, *Annalen der Physik und Chemie* 57, p. 778.

[^317-26]: Type D. Boltzmann's reply of March 1896, *Annalen der Physik und Chemie* 57, p. 784.

[^318-1]: Type D. L. Boltzmann, [“Zu Hrn. Zermelo's Abhandlung ‘Ueber die mechanische Erklärung irreversibler Vorgänge’”](https://archive.org/details/sim_annalen-der-physik_1897_60_2), *Annalen der Physik und Chemie* 60 (1897), 392–398, dated “Wien, den 16. December 1896” (p. 398). The title cites Zermelo, vol. 59, p. 793.

[^318-2]: Type D. Boltzmann, [reply of December 1896](https://archive.org/details/sim_annalen-der-physik_1897_60_2), p. 392, § 1. The translation of the quotation is this book's.

[^318-3]: Type D. E. Zermelo, [reply of September 1896](https://archive.org/details/sim_annalen-der-physik_1896_59_4), *Annalen* 59, p. 798; Boltzmann's answer to it, [p. 392](https://archive.org/details/sim_annalen-der-physik_1897_60_2) of the reply of December 1896.

[^318-4]: Type D. Boltzmann's reply of December 1896, pp. 392–393. The omission is a page reference to Zermelo's reply.

[^318-5]: Type D for the statement and the quotation: the same, p. 393. The proof for the urn and the numbers are this book's.

[^318-6]: Type D. The same, p. 397, footnote to § 6.

[^318-7]: Type D. The same, p. 393, § 2. The model and the figures that follow are this book's: $10^5\log_{10}(0.001/365)=-556{,}229$; $365\times10^5\log_{10}(1-0.001/365)=-43.4$.

[^318-8]: Type D. The same, pp. 393–394; the quoted sentence is on p. 394.

[^318-9]: Type D. The same, p. 398, the end of the appendix.

[^318-10]: Type D. The same, pp. 395–396, § 4. “Sirius distances” and eons are the units used there for the size and duration that a single world is small against.

[^318-11]: Type D. The same, p. 396, where the word is printed “Zutände” for “Zustände”. For Dr. Schütz: Boltzmann's letter to *Nature* of 1895, quoted with its source in §31.3.

[^318-12]: Type D. The same, pp. 396–397.

[^318-13]: Type D. The same, p. 397, § 5.

[^318-14]: Type D. M. Planck, [*Vorlesungen über Thermodynamik*](https://archive.org/details/vorlesungenbert00plangoog) (Leipzig, 1897), preface, pp. III–VI, dated “Berlin, im April 1897”; the quotations are on pp. IV and V. The translations are this book's.

[^318-15]: Type D. [Planck 1897](https://archive.org/details/vorlesungenbert00plangoog), § 133, p. 93.

[^318-16]: Type D. [Planck 1897](https://archive.org/details/vorlesungenbert00plangoog), § 136, pp. 95–97; the quotations are on pp. 96 and 97.

[^318-17]: Type D. L. Boltzmann, [*Vorlesungen über Gastheorie*, II. Theil](https://archive.org/details/vorlesungenber02bolt) (Leipzig, 1898), preface, pp. V–VI, dated at Volosca in August 1898. The sentence of Gibbs is quoted there from the *Transactions* of the Connecticut Academy 3 (1875), p. 229.

[^318-18]: Type D. [Boltzmann, *Gastheorie* II](https://archive.org/details/vorlesungenber02bolt), § 88, p. 253, point 1.

[^318-19]: Type D. [Boltzmann, *Gastheorie* II](https://archive.org/details/vorlesungenber02bolt), § 87, p. 252. The translation is this book's.

[^318-20]: Type D. The same, § 88, p. 254. The book refers there to the estimate of 1896 (§31.7).

[^318-21]: Type D. The same, § 89: the first quotation is on p. 255, the second on p. 256. The omitted words are “daher die allgemeine Thermodynamik” in the first and “die allgemeine Thermodynamik” in the second; both are moved before the quotation.

[^318-22]: Type D. The same, § 89, p. 255.

[^318-23]: Type D. The same, § 90, pp. 256–258. The comparison with the reply of December 1896, p. 396, is this book's.

[^318-24]: Type D. The same, § 91, p. 259, and § 92, p. 260.

[^318-25]: Type D. The same, pp. 152–153, equation 156). The expansion of the van der Waals term and the percentage are this book's.

[^318-26]: Type D. The same, pp. 128–130, §§ 43–45, equation 138). The letters $\mu$ and $\varepsilon$ are the book's.

[^318-27]: Type D. The same, p. 177, § 62, for the model and the warning; p. 211 for the agreement with experience; p. 212 for the last quotation.

[^318-28]: Type D. The same, § 74, p. 218.

[^318-29]: Type D. M. Planck, “Über irreversible Strahlungsvorgänge. Erste Mittheilung”, [*Sitzungsberichte* of the Berlin Academy 1897](https://archive.org/details/sitzungsberichte1897deutsch), pp. 57–68, session of 4 February 1897; here pp. 57–58. The footnote to the sentence on recurrence cites Zermelo and Boltzmann, the reply of December 1896 among them.

[^318-30]: Type D. The same, p. 58, § 3.
