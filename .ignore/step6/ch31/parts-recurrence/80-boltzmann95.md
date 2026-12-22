## Boltzmann 1895, "On Certain Questions of the Theory of Gases", read whole, IMG (D:Boltzmann:R14, R15)

### Head
- Nature 51 (issue of 28 February 1895), pp. 413-415. In English. Signed "Ludwig Boltzmann. Imperial University of Vienna." No dateline.
- Later letters: 51, p. 581 (issue 18 April; "Paris, April 6"); 52, p. 221 (issue 4 July; "9 Tuerkenstrasse, Vienna, June 20").

### Page map
- p. 413: two questions: is the theory of gases a true physical theory; what can we demand from a theory. Refers to Lord Salisbury's presidential address at Oxford.
- p. 414: specific heats and the ether. § 2: "Mr. Culverwell's objections against my Minimum Theorem bear the closest connection to what I pointed out in the second part of my paper, 'Bemerkungen über einige Probleme der mechanischen Wärmetheorie,' Sitz. ber. der k. Wien. Acad. vol. lxxv. 1877. There I pointed out that my Minimum Theorem, as well as the so-called Second Law of Thermodynamics, are only theorems of probability. The Second Law can never be proved mathematically by means of the equations of dynamics alone." Reversal; if the objection held it would also prove "that oxygen and nitrogen do not diffuse". "It can never be proved from the equations of motion alone, that the minimum function H must always decrease. It can only be deduced from the laws of probability, that if the initial state is not specially arranged for a certain purpose, but haphazard governs freely, the probability that H decreases is always greater than that it increases." H-curve: gas in a rigid smooth elastic vessel for an indefinitely long time, regular motions excluded; H very nearly H(min.) most of the time; "because greater values of H are not mathematically impossible, but only very improbable, the curve has certain, though very few, summits or maximum ordinates which rise to a greater height than H (min.)."
- pp. 414-415: at a chosen ordinate H1 > H(min.): either near the top of a summit (decrease both ways) or on the flank of a higher summit; "because higher summits are so extremely improbable, the first case will be the most probable".
- p. 415: from a given state with H > H(min.) it is "not certain, but very probable" that H decreases, at all later instants. A velocity reversal gives an exceptional case; its probability "is not mathematically zero, only extremely small". "Hence Mr. Burbury is wrong, if he concedes that H increases in as many cases as it decreases, and Mr. Culverwell is also wrong" (in the step that averages dH/dt over approaching and receding configurations). "It is extremely probable that H is very near to its minimum value; if it is greater, it may increase or decrease, but the probability that it decreases is always greater." A value of dH/dt is only an average; "the greater the number of molecules, the smaller is the time-interval dt for which the result holds good".
- p. 415, dice: A_k = number of ones in the 6n throws that start at throw k; points at abscissae 0, 1/n, 2/n, ...; ordinates y_k = (A_k/n - 1)^2: the "P-curve". Points B: y = 1, "therefore for the points B we have A = 2n"; "If n is at all large, that is extremely improbable, but never absolutely impossible." Going 6v/n forward or backward from a point B (v much smaller than n) the ordinate probably falls; A probably falls by v, y by 2v/n, "dy/dx = -1/3", which "is only the average ratio". The P-curve, and "the same applies to the H-curve", has no uniquely defined tangent (cites Dini 1892 § 126 and Weierstrass, Crelle 79).
- p. 415, § 3: Culverwell's dissipation argument supports the theorem; why the state of equal vis viva is not yet reached is "a 'Salisburian mystery.'" Then the idea of "my old assistant, Dr. Schuetz" (quoted in the ledger, L31-R03).

### Own check of the dice argument (script dice_pcurve.py)
- y = 1 holds also for A = 0; the letter omits it. P(A = 0) is about e^(-1.09 n), P(A = 2n) about e^(-0.49 n): negligible.
- Expected value after a shift of 6v throws, given A = 2n: E[A] = 2n - (6v/6n) 2n + 6v/6 = 2n - v, exactly (all positions of the 2n ones in the window are equally likely). The same holds backward. Slope -1/3 is right for the expected A; y of the expected A differs from the expected y by variance/n^2.
- This is a proof of the hump behaviour for independent dice, not for a gas. The dice model has no dynamics: independence of the throws is its probability model.

### Chain of R14

Label: model of the time (H-curve for a gas: asserted, not proved); the dice computation is exact for independent throws.
1. Reversibility gives, from the equations alone: for each history with falling H there is one with rising H. So no proof of monotonic fall from dynamics (p. 414). 2. A probability rule on initial states (haphazard, later the collision condition A, Nature 52 p. 221) is needed. 3. H-curve shape: asserted; shown only on the dice model. 4. Conclusion: from a high value, H very probably falls in both time directions.
- What follows from reversibility alone: time symmetry of the set of histories; nothing about which direction is probable.
- What needs a probability model: that H is near its minimum for most of the time; that summits are rare and rarer with height; that a given high value is usually near a top.
- Gap: no proof for the gas. Time averages and probability are identified without proof.

### Chain of R15

Label: model of the time (hypothesis with no computation and no test).
1. The whole universe is and stays in equilibrium (assumption). 2. In a large enough universe some small part is in any state with probability as near to certain as one likes. 3. Our world is such a part. 4. It returns toward equilibrium; other parts deviate later. 5. H-curve summits are "the worlds where visible motion and life exist". Status in his words: "an idea", "If this assumption were correct".
- Gap: no computation; no argument why an observer's world is as large as ours.

### Step 5 rows
- R14 MISQUOTE: the row gives "extremely improbable, but never absolutely impossible" as said of the higher summits of the H-curve. The image (p. 415) says it of the dice event A = 2n (points B of the P-curve). For H the words are "not mathematically impossible, but only very improbable" (p. 414).
- R15: content confirmed (Nature 51 p. 415). The words "Repeated in P11 § 1" are wrong: the fluctuation picture is in § 4 (pp. 395-396); § 1 states assumption A; Schuetz is not named in 1897. Gastheorie II § 90 not opened in this task.
