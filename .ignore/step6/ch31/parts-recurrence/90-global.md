## Modern derivations (not Boltzmann's, not Poincaré's)

### Recurrence theorem, modern form

Label: exact theorem (finite measure, measure-preserving map); modern, not from the sources.
Theorem. Let (X, mu) be a measure space with mu(X) finite. Let T: X -> X be measurable with mu(T^-1 A) = mu(A) for each measurable A. Then almost every point of A returns to A infinitely often.

Proof.
1. Let B be the set of points of A that never return: B = A minus the union over n >= 1 of T^-n A. B is measurable.
2. For 0 <= m < n, T^-m B and T^-n B have no common point: a point in both has y = T^m x in B and T^(n-m) y in B, a part of A. This contradicts y in B.
3. The sets T^-n B all have measure mu(B). N of them are disjoint, so N mu(B) <= mu(X) for each N. Thus mu(B) = 0.
4. A point of A with a last visit to A at time m >= 0 lies in T^-m B. So the points with finitely many visits lie in the union of all T^-m B. This union is countable, so its measure is 0. End.

Return near the start. Let X also be a metric space with a countable base U_1, U_2, ... of open sets. Apply the theorem to each U_j and remove the union of the exceptional sets (measure 0). Each remaining x returns infinitely often to each U_j that holds x. Thus liminf d(T^n x, x) = 0.

Flow. For a measure-preserving flow Phi_t, apply the theorem to T = Phi_tau with a fixed tau > 0.

Mechanics. For dx/dt = X(x) with smooth X, let J(t) = det(d Phi_t / dx). Then dJ/dt = J (div X)(Phi_t x) and J(0) = 1. If div X = 0, then J = 1, so the volume of Phi_t A is the volume of A. For Hamilton's equations div X = 0. A finite measure needs an invariant set of finite volume, for example the states with E_1 < energy < E_2 when this set is bounded.

Limits.
- The theorem gives no time of return.
- "Almost every" permits exceptions of measure 0. It does not permit a statement about one given state.
- Hard walls and hard spheres give a motion that is not smooth. The measure-preservation of that motion needs its own proof. It is not given here.
- The mean return time 1/mu(A) (ergodic case) is a later result, ascribed to Kac (from memory, not checked).

### A finite model for the H-curve: the Ehrenfest urn

Label: later model (1907); exact results for the model only, no statement about a gas.
This model is P. and T. Ehrenfest's, 1907 (year as given in the task file; paper not opened). Boltzmann did not have it. His own lottery model of 1898 (section 5c) slides a window over independent draws; it is a different model. The computation is the agent's (script urn.py).

Model. N balls are in two urns. At each step one ball, chosen with equal chance 1/N, moves to the other urn. The state k is the number of balls in urn 1. P(k -> k-1) = k/N, P(k -> k+1) = (N-k)/N. Take as analogue of H the quantity H(k) = -ln C(N,k).

1. Stationary law. pi_k = C(N,k)/2^N satisfies pi_k k/N = pi_(k-1) (N-k+1)/N (detailed balance). So pi is stationary.
2. Reversal. Detailed balance gives the same probability to a path and to its reverse. So the model has no direction of time: this is the analogue of reversibility.
3. Fall in both directions. Take the stationary chain, X_n = k > N/2. By step 2, P(X_(n-1) = k-1) = P(X_(n+1) = k-1) = k/N. Past and future are independent when X_n is given (Markov property). Thus P(peak) = (k/N)^2, P(trough) = (1 - k/N)^2, P(on a slope) = 2 (k/N)(1 - k/N). For N = 100, k = 75: 9/16, 1/16, 6/16.
4. Rare high humps. H(k) is large when k is far from N/2, and pi_k is then small. Variance of k is N/4, so P(|k - N/2| > eps N) <= 1/(4 eps^2 N) (Chebyshev).
5. Recurrence with a time. The mean number of steps from k back to k is 1/pi_k = 2^N / C(N,k) (solved exactly in the script for N = 4, 10, 50). For N = 100 and k = 100 it is 2^100, about 1.27 x 10^30 steps.

What needs the probability model: steps 3, 4 and 5. What follows from time symmetry alone: only that rise and fall have equal weight over all histories. The model proves nothing about a gas: its chance rule is put in, not derived from dynamics. That the time fraction in state k equals pi_k is the ergodic theorem for finite Markov chains: standard, not proved here.

## Where Zermelo and Boltzmann differ

Both accept: Poincaré's theorem is correct; a closed bounded system of the mechanical theory returns; the motion is quasi-periodic (Boltzmann 1896, p. 775). They differ on the proof: in January 1897 Boltzmann rejected Zermelo's proof of the theorem as incomplete (section 5c).

| point | Zermelo | Boltzmann |
|---|---|---|
| status of the second law | a principle of experience, to be kept exact; so change the mechanics or the principle (1896a p. 493; 1896b pp. 793-794) | a probability theorem (1896 p. 773) |
| observable return | the printed number is for one exact state; a physical state has many microstates and can return much sooner (1896b p. 794) | periods are far beyond observation (1896 pp. 777, 782-784) |
| meaning of probability | volume in phase (Poincaré p. 71), constant in time; so no prevailing direction (1896b pp. 795-796, 799) | volume gamma of a state's region (1897 pp. 397-398); direction comes from assumption A (p. 392) |
| the H-curve | not shown; probability is not duration (p. 796) | hump curve; most time near the minimum (1896 pp. 774-775; 1897 p. 398); lottery model (1898, section 5c) |
| special initial state | an extra assumption that presupposes the result (pp. 798-799) | unprovable assumption A, a unifying view (1897 p. 392) |
| order of limits | not treated in the two papers | infinite number of molecules first removes Poincaré (1896 p. 774; 1897 p. 398) |

Zermelo's objection of 1896b p. 794 applies to the estimate of 1896: the number counts velocity cells for one microstate, not the return of a macroscopic state. The urn gives the two times: the mean return to one microstate (which ball is in which urn) is 2^N steps; the mean return to the macrostate k = N/2 is about sqrt(pi N/2) steps (N = 100: 1.27 x 10^30 against 12.6).

## Is "the second law is only probable" new in 1895 to 1897?

No, by Boltzmann's own printed statements.
- Nature 51, p. 414 (1895): his paper of 1877 (Sitz. ber. vol. 75) already said that the Minimum Theorem and the Second Law "are only theorems of probability".
- Annalen 57, p. 773 (1896): footnote cites II 75 p. 67 (1877), 76 p. 373 (1877), 78 p. 740 (1878), the lecture of 29 May 1886, Nature 51 p. 413, Gastheorie p. 42 (1895). The text credits "Clausius, Maxwell u. A." with the statistical character of gas theory.
- p. 779: quotes Gibbs 1875.
For 1877 see §28.4 (ch28/ep284.md). For the reversal argument before 1877 see §28.1 (ch28/ep281.md). Maxwell 1871: by reference only; not opened in this stage.

Present in 1895-1897 and not in the chapter 28 sections that I read (§28.1 and §28.4): the H-curve as a described figure; the fluctuation picture of the universe (from Schuetz); assumption A on the initial and present state; the naming of the direction of time by a living being in a fluctuation (1897, p. 396). This comparison covers those two sections only.

## Ties (proved or refuted)

| pair | class | evidence | verdict |
|---|---|---|---|
| Boltzmann - Culverwell | Tie (dispute in print, both directions) | N1, N12, N13, N14 | proved. Both were in the Oxford discussion (Culverwell's recollection, p. 78); no talk or private letter between them found |
| Boltzmann - Burbury | Tie (exchange in print) | N12, N16, N18 | proved. No meeting found; Burbury's presence at Oxford not found |
| Boltzmann - Bryan | Tie (conversations, visit) | Bryan, Nature 51 p. 31 | proved. This pair is not in the task or the chapter entry |
| Boltzmann - Oxford BA meeting 1894 | act | Bryan p. 31; Culverwell pp. 78-79 | proved |
| Boltzmann - Schuetz | Tie (assistant) | Nature 51 p. 415, "my old assistant" | proved. Ignaz Robert Schütz, 1868 (GND: 1867) to 1927, assistant 1891-94: see ch31-lives (SEC) |
| Zermelo - Planck | Tie (assistant) | NDB 28 (2024) pp. 659-660; Ebbinghaus 2007 quoting Zermelo to Klein, 19 July 1897; MacTutor | H; no primary document opened. Neither Zermelo paper read here names Planck |
| Zermelo - Boltzmann | Tie (dispute in print, both directions) | 57, 485; 57, 773; 59, 793; 60, 392 | proved. No private letter searched |
| Boltzmann - Zermelo | Judgement in print (Boltzmann on Zermelo's proof, by name) | Wien. Ber. 106; reprint pp. 587, 594-595 | proved from the reprint |
| Zermelo - Poincaré | Use of work | 1896a p. 485 | proved |
| Poincaré - Helmholtz | Judgement in print (Poincaré on Helmholtz by name) | Compt. rend. 108 p. 550 | an answer was not searched |
| Boltzmann - Gibbs | Use of work (a quotation) | 1896 p. 779 | proved |

## Measured findings
None in these texts.

## Inputs from other persons
| datum or theorem | user | citation as printed | opened |
|---|---|---|---|
| recurrence theorem | Zermelo 1896a | Acta Mathematica 13, pp. 1-270, theorem pp. 67-72 | yes, IMG |
| note of 1889 | Zermelo 1896a p. 486 | Compt. rend. 108, pp. 550-552 | yes, IMG (pp. 550-553) |
| lectures | Zermelo 1896a p. 486 | Poincaré, Vorles. über Thermodynamik, pp. 294-296 | no |
| volume theorem (Liouville) | Zermelo 1896a p. 487 | Jacobi, Dynamik p. 93; Kirchhoff, Wärme pp. 142-144 | no |
| probability by volume | Zermelo 1896b p. 795 | Poincaré, Acta p. 71 | yes, IMG |
| entropy and probability | Boltzmann 1896 p. 779 | Gibbs, Trans. Conn. Acad. 3, p. 229 (1875) | no |
| mechanical theory of irreversibility | Boltzmann 1896 p. 779 | Helmholtz, Berl. Ber. 17, p. 172 (1884); p. 34 (1882), as printed | no |
| assumptions of the theorem | Bryan 1894 (N7) | Lorentz, Wiener Sitzungsberichte 1887, p. 115 | no |
| curves without tangent | Boltzmann 1895 p. 415 | Dini 1892 § 126; Weierstrass, Crelle 79, p. 29 | no |

## Flags and corrections
1. Step 5 R14, MISQUOTE: "extremely improbable, but never absolutely impossible" is printed for the dice event A = 2n (Nature 51 p. 415), not for the summits of the H-curve. For H: "not mathematically impossible, but only very improbable" (p. 414).
2. Step 5 row P6 (EVIDENCE.md, Boltzmann): the citation on p. 773 reads "76. p. 373. 1877", not "p. 378" (compared with the image).
3. Step 5 R6: "Objections: ... Culverwell and Burbury": Burbury defended the theorem and did not object to it.
4. Step 5 Poincaré R1: Theorem I says that SOME trajectories cross a region infinitely often. "Almost all" comes from the corollary (probability zero, pp. 71-72). "Return near to themselves" for almost all states needs one more step (countable base). Access is now IMG, not C.
5. Step 5 Zermelo R1: too strong. Zermelo's conclusion is that no function increases for ALL initial states of any region, with bounded coordinates and velocities and forces that depend on position only. He grants exceptional states with lasting change (1896a p. 492).
6. Step 5 R16, R17: confirmed. R16 addition: the time estimate covers velocity cells only. R15: content confirmed, but "Repeated in P11 § 1" is wrong; the fluctuation picture is in § 4 (pp. 395-396), where Schuetz is not named.
7. Burbury's letter on p. 78 of Nature 51, recorded as not found, is found (issue of 22 November 1894, IMG). It states "condition A". The letter at pp. 175-176, which step 5 assigns to Burbury, is Burbury's.
8. Chapter entry: "NO: Poincaré 1890" is out of date (IMG). "OCR (Boltzmann 1895 to 1897; Zermelo 1896)" is now IMG.
9. Chapter entry: the exchange in Nature begins in vol. 50 (Culverwell, 25 October 1894).
10. Chapter entry, main result 2: the texts of this task give the H-curve and the improbable start; they do not define "molecular-disordered" (Zermelo 1896b p. 800 cites Gastheorie p. 21; see task gastheory). The fluctuation universe (1895) is absent from the entry.
11. Chapter entry, persons: add Bryan (brief). Larmor, FitzGerald and Watson also wrote in the exchange.
12. New for the chapter: Poincaré's note of 1889 argued that entropy increase and Hamiltonian mechanics cannot both hold.
13. Misprints: Boltzmann 1897 p. 395 "vermischter" (sense needs unmixed); p. 397 "l. c. p. 791" (is p. 793). Zermelo 1896a p. 490 prints Hamilton's equations with the signs exchanged.
14. Boltzmann accepted Poincaré's theorem, not Zermelo's proof of it (Wien. Ber. 106, 1897; reprint p. 587). A sentence "Boltzmann accepted the theorem" must not imply that he accepted the proof.
15. R16: in 1897 Boltzmann calls his number of 1896 a "numerische obere Grenze" (reprint p. 595). It is a count of cells times the time per cell, not a computed return time of a given gas state.
