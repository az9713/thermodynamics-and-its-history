## 5. Chains of the result ids

Symbols of the modern text: T absolute temperature; R gas constant; k rate coefficient; E_a ≡ RT²·d ln k/dT (the modern definition of the activation energy; the word is not in Arrhenius 1889).

### E:Arrhenius:R5: the rate formula

Chain in the paper: (1) van 't Hoff's equilibrium law for k′/k″ (p. 231, his (3); proof in ch. 29 §29.4); (2) equilibrium fixes only the difference of the two temperature coefficients, a common function F(T) stays free (p. 231); (3) so the law of one rate needs a new input; the input of the paper is first empirical (p. 227, formula (1), seven reactions in eight tables) and then the hypothesis of R6 (pp. 232–234). Gap: (1) is not derived; it is a regularity plus a hypothesis. Label for the book: **measured finding** (tables, section 6) and **model of the time** (hypothesis), not theorem.

What the data support: ln ρ against 1/T is linear within the errors for Hood, Warder, Urech (except two rows), Spohr, Schwab's set 5. It is NOT for sets 4, 6, 7: a quadratic fit of ln ρ in 1000/T gives coefficients 2.43 ± 0.55, 6.24 ± 0.68, 3.74 ± 0.27 (all convex; script `modern_chains.py`; set 7 without its uncertain "15 environ" row: without it the coefficient is 2.68 ± 0.48). Arrhenius ascribes the misfit of 6 and 7 to experimental error (p. 230); the data alone cannot decide between that and a real curvature.

### E:Arrhenius:R6: "active" cane sugar

Chain (pages in section 4): H ions change too little with T (p. 233) → the other reactant is a hypothetical body formed from sugar with uptake of heat q (p. 233) → assumption: it is vanishingly small in amount (p. 233) → M_a = k·M_i (6) → van 't Hoff: d ln k/dT = q/(2T²) (7) → assumption: rate ∝ amounts of active bodies only → formula (1) with A = q/2.

Modern proof, each assumption named.
1. **A1** Species I (ordinary) and A (active), I ⇌ A, fast against the later step. Then [A]/[I] = K = exp(ΔS/R − ΔH/(RT)).
2. **A2** ΔH and ΔS independent of T.
3. **A3** A + H⁺ → products with rate coefficient k₂: rate = k₂[A][H⁺].
4. **A4** K ≪ 1, so [I] ≈ total sugar S. Then rate = k₂K·[S][H⁺]: k_obs = k₂K.
5. d ln k_obs/dT = d ln k₂/dT + ΔH/(RT²). So E_a = ΔH + RT²·d ln k₂/dT.
6. **A5** (the hidden one) k₂ independent of T. Then, and only then, E_a = ΔH, that is A = ΔH/R; with R = 2 cal/(mol·K), A = q/2.
If k₂ = c·Tⁿ·exp(−E₂/(RT)), then E_a = ΔH + E₂ + nRT: the measured slope does not give the heat of the activation step. Without A4: k_obs = k₂K/(1+K) and d ln K-part = ΔH/(RT²(1+K)): ln k is not linear in 1/T. (Script checks 1 and 2.)

For inversion: A = 12820 K (Spohr) gives q = 25,640 cal/mol with R = 2 and 25,474 cal/mol with R = 1.987.

### What exp(−E/RT) does and does not follow from (modern, agent)

- **Follows** (exact, canonical ensemble): the relative weight of one state of energy ε above another is exp(−ε/kT). Hence equilibrium constants carry exp(−ΔH/RT) (with constant ΔH, ΔS).
- **Does not follow**: that a rate is c·exp(−E/RT) with c and E constant. Exact statement (usually named after Tolman; the name is from memory, not checked): let states of energy E_i, weight g_i, react with coefficient k_i that does not depend on T, and keep thermal populations. Then k(T) = Σ g_i k_i e^{−βE_i}/Q(β), β = 1/(k_B T), Q = Σ g_i e^{−βE_i}. Differentiate: −d ln k/dβ = [Σ g_i k_i E_i e^{−βE_i}/Σ g_i k_i e^{−βE_i}] − [Σ g_i E_i e^{−βE_i}/Q] = ⟨E⟩_reacting − ⟨E⟩_all. So the activation energy per molecule is a difference of two mean energies, each a function of T in general. (Script check 4.)
- The fraction of molecules with translational energy above E₀ is NOT exp(−E₀/kT) in three dimensions: it is erfc(√x) + 2√(x/π)·e^{−x}, x = E₀/kT; ratio to e^{−x} is 1.56, 2.76, 5.17 at x = 1, 5, 20 (check 5).
- **Example, ln k not linear in 1/T:** two parallel channels, k = a₁e^{−E₁x} + a₂e^{−E₂x} (x = 1/(RT)): d² ln k/dx² = w(1−w)(E₁−E₂)² ≥ 0, w the share of channel 1. The plot is convex (check 3).

### E:Planck:R2: dissolved molecules are split (from freezing points)

Chain in the Dritte and in the Z. phys. Chem. paper:
1. Entropy principle with a reservoir: Σ δS − δQ/ϑ > 0, δQ = Σ(δU + pδV) (p. 468).
2. Φ = S − (U+pV)/ϑ; equilibrium: Φ maximal at fixed ϑ, p: (I) Σν ∂Φ/∂n = 0 (pp. 469–472). Modern: Φ = −G/ϑ, (I) is Σν_i μ_i = 0.
3. **P1** dilute: n_solvent ≫ all n_i; U and V linear in the n_i (pp. 485–486).
4. S = Σ n_i(s_i(ϑ,p) + N_i); **P2** N_i found by taking the system, at fixed numbers, to high ϑ and low p until it is a perfect-gas mixture: N_i = −log C_i (pp. 487–488). **P3** perfect gases mix without work and Avogadro holds (p. 479).
5. ∂Φ/∂n_i = φ_i − log C_i (p. 489; check 6).
6. **P4** ice is pure solvent. (I) for one molecule freezing: n₁/n = φ′ − φ; expand about ϑ₀: n₁/n = (ϑ₀−ϑ)Q₀/ϑ₀² (p. 499), with **P5** ϑ₀−ϑ small.
7. **P6** the only unknown is the number of molecules: replace n₁ by n₁+n₂+… = i·(nominal number) (pp. 501–502). Data: Raoult's molecular lowering for water, 37 against 18.5 → i ≈ 2 (Z. phys. Chem. p. 581).

**Gaps.** (a) Step 4: that N_i keeps its value needs the linear forms of step 3 along the whole path from the liquid to the gas; a path that crosses a phase change or leaves the dilute form is not covered. Planck states that reachability by experiment does not matter (p. 488) but proves nothing about the path. (b) P6 excludes other causes of an abnormal lowering (solvent bound by the solute, non-ideality at the measured concentrations, mixed crystals); he names insufficient dilution and pure ice (Z. phys. Chem. pp. 581–582). (c) Nothing says what the parts are.

**Modern proof (copyable).**
(i) Assume a solution of N_w solvent molecules and N_s solute particles, N_s ≪ N_w, solute particles not interacting with each other. Each solute particle then has a partition function proportional to the volume, V ≈ N_w v: Z = Z_w(N_w)·(N_w v q(T))^{N_s}/N_s!.
(ii) G = −k_BT ln Z + pV, with Stirling: G = N_w g_w(T,p) + N_s g_s(T,p) + k_BT (N_s ln(N_s/N_w) − N_s).
(iii) μ_w = ∂G/∂N_w = g_w − k_BT·N_s/N_w.
(iv) Equilibrium with pure ice: μ_ice(T) = μ_w(T). Put g_w(T) − μ_ice(T) = Δ(T), Δ(T₀) = 0, dΔ/dT = −(s_liq − s_ice) = −L/T₀ per molecule.
(v) −(L/T₀)(T − T₀) = k_BT₀·N_s/N_w, so T₀ − T = (k_BT₀²/L)·(N_s/N_w).
(vi) If each dissolved formula unit gives i particles, N_s = i·N_salt: T₀ − T is i times the value for unsplit molecules. In the exact ideal-solution form −ln x_w = (L/k_B)(1/T − 1/T₀), x_s = 1 − x_w; to first order x_s = L(T₀−T)/(k_B T₀²) (check 7).
Uncertainty of i from one freezing point: i absorbs non-ideality; for salts at the concentrations of the time it is not an integer. (Later theory, 1923, is outside the book.)
