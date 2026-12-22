## 5. Chains of the main results

Notation as in the memoir: A = maximum work done by the reaction, U = heat given out at constant volume (decrease of internal energy), Q = heat given out as Nernst uses it in (4)-(8), T absolute temperature. Modern: A = -ΔF, U = -ΔE.

### 5.1 The equation A - U = T dA/dT (memoir eq.(1), pp.1-2)
The memoir quotes it from the two laws. Agent's step (cycle proof): let the reaction run reversibly and isothermally at T + dT; it does the work A + dA. Run it backwards at T; this costs A. By the first law the heat taken in at T + dT is the work done minus the fall of internal energy: A - U. By Carnot, net work = heat taken in times dT/T. So dA = (A - U) dT/T, which is (1). Condition: reversible paths exist at both temperatures. The cycle as told omits the two legs that change the temperature. Exact proof (agent's step): with A = -ΔF, U = -ΔE, F = E - TS and ∂F/∂T = -S (eq.(27.242)), dA/dT = ΔS and A - U = -ΔF + ΔE = TΔS = T dA/dT. Earlier in the book: chapter 27 (Gibbs-Helmholtz) and chapter 29 (van 't Hoff, W = q (T_tr - T)/T_tr, eq.(29.241)).

### 5.2 Integration, with the constant shown
Divide: d(A/T)/dT = (T dA/dT - A)/T^2 = -U/T^2. So

A(T) = -T ∫ U/T^2 dT + B T.

B is arbitrary: two laws and all calorimetry (which gives U at every T) leave it free. The memoir says this on p.2: "so ist A = f(T) + BT, worin B eine beliebige Konstante bedeutet, ebenfalls eine Lösung".

With the memoir's series, U = U0 + aT + bT^2 (a = Σνα0, b = Σνβ0):

A = U0 - aT ln T - bT^2 + BT,  so  dA/dT = -a ln T - a - 2bT + B,  dU/dT = a + 2bT.

This is memoir eqs.(11), (12) with B = -R(J - Σνi). J is the constant of the mass-action law (7), i the constant of each vapour-pressure curve.

### 5.3 The postulate and what it does (pp.5-6)
Words and formula: part p2 (p.5). Eq.(8): lim dA/dT = lim dQ/dT for T = 0, for reactions among pure solids and liquids only.

Steps: (i) If a ≠ 0, dA/dT grows like -a ln T while dU/dT tends to a; the limits cannot agree. So a = 0 (memoir eq.(13)). (ii) Then dU/dT → 0 and dA/dT → B; (8) gives B = 0, that is J = Σνi (eq.(14)). (iii) So the unknown constant of a gas equilibrium is a sum of constants, one per substance, each found from that substance's vapour pressure.

Gap: (i) uses the series (5) down to T = 0, which p.4 leaves open. Without the series the printed postulate states only that the two limits are equal; "both are zero" also needs U'(T) → 0.

Route from the condensed reaction to the gas (pp.5-6): each reactant evaporates reversibly; the vapours react in an equilibrium box; the products condense. This gives eq.(9), A = RT(Σν ln ξ - ln K), ξ = vapour concentration. Inserting the integrated forms of ln ξ (7a) and ln K (7) gives (11).

### 5.4 From the theorem to numbers (pp.9-28)
1. Vapour-pressure curve of each substance, eq.(15): ln p = -λ0/RT + ((R + α - α0)/R) ln T + ((β - β0)/R) T + i + ln R (p.8).
2. Gas heat at zero minus condensed: R + α - α0 = 3.5 cal, "nur eine vorläufige Annahme" (p.11), and α0 = 1.5 cal per atom for solids (p.12).
3. Chemical constant C = (i + ln R)/2.302 (p.22), from curves or, where data are poor, from C = 1.1 a (p.21).
4. Approximate gas formula with Q' constant: log K = -Q'/(4.571 T) + Σν 1.75 log T + ΣνC (pp.23-28).
5. Comparisons: part p4. Errors found in print: parts p3, p4.

A PhD-mathematics reader can follow 1, 4, 5. Steps 2 and 3 are empirical rules; no proof exists and none is claimed.

### 5.5 What the theorem says about specific heats at T = 0

**1906.** The memoir does not say that specific heats vanish. It says the atomic heat of every solid at T = 0 is 1.5 cal (p.12; marked "provisorische", p.22). Agent's step: then the entropy of each body alone tends to minus infinity like α0 ln T; only the differences in a reaction stay finite, because Σνα0 = 0 (Kopp's additivity taken as strict at zero, p.6).

**Modern statement (agent's step).** For any two states x, y in internal equilibrium, S(T,x) - S(T,y) → 0 as T → 0.

**What follows from C → 0 (agent's step).** Let ΔC = dΔE/dT and let ∫0 ΔC/T dT converge (true if each C falls as a power of T). Then ΔS(T) = ΔS(0+) + ∫0^T ΔC/T dT has a finite limit ΔS(0+). Hence dA/dT = ΔS → ΔS(0+) and dU/dT = -ΔC → 0.

So C → 0 gives: dU/dT → 0, and dA/dT has a finite limit.

**What does not follow.** That the limit ΔS(0+) is zero. Proof: replace one body's free energy F by F - kT, k a constant. Then E and every specific heat are unchanged, the two laws still hold, and ΔS(0+) moves by k. This is exactly Nernst's BT. So the theorem is a separate postulate, and vanishing specific heats do not replace it.

### 5.6 "A = U at absolute zero" is not the theorem (agent's step)
From (1), A - U = T dA/dT. If T dA/dT → 0, then A → U. This holds even with a term -aT ln T in A, because T ln T → 0. So equality of A and U at T = 0 needs no new postulate. The postulate is about the slopes: dA/dT and dU/dT have the same limit (p.5), and the curves "tangieren" (p.39). Nernst's own report of Richards (Silliman lectures, p.56, IMG leaf 72) already has "above absolute zero (where A = Q)".

### 5.7 Two later printed forms
- Haber, 1908 (English edition, Appendix to Lecture III, p.84 footnote, IMG leaf 106): Haber rewrites Nernst's limit with the entropy of reaction, "[S0] = [σ']", and "from the later explanations in the text [S0] = 0 = [σ']". So the form "the entropy change of a reaction between solids vanishes at zero" is in print in 1908. Haber's Q has the opposite sign to the Q Haber ascribes to Nernst.
- Planck, lecture of 16 December 1911, Ber. 45 (1912) 5 (MT, https://doi.org/10.1002/cber.19120450103): "die Entropie eines kondensierten (d. h. festen oder flüssigen) chemisch einheitlichen Stoffes beim Nullpunkt der absoluten Temperatur den Wert Null besitzt". This is the absolute form, for each pure substance; C_p → 0 then follows. Planck adds that for a solution the entropy at zero depends on the concentrations. The 3rd edition of the Thermodynamik (1911) was not opened.

### 5.8 When specific heats go to zero (from `ch38-coldmeasure.md`, the other task's pages, not re-read here)
- Nernst, Sitzungsber. Berlin 1910, p.276 (read 17 February 1910): the curves give the impression "als ob die spezifischen Wärmen bei sehr tiefer Temperatur null werden oder wenigstens sehr kleine Werte annehmen".
- Nernst, Ann. Phys. 36 (1911), p.396: at the time of the theorem 1.5 was assumed as expressly provisional; zero seemed "nicht unwahrscheinlich". p.435: Nernst says the fall was suspected from the vapour-pressure curves before Einstein's theory.
- So a statement of zero is not later than February 1910 in Nernst's print; the first one was not searched for here.
