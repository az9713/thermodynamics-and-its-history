## Modern proof of the colligative count and the dilution law (agent's derivation; algebra checked by `modern.py`, PASS)

Notation: n formula moles of electrolyte M(ν+)X(ν−) in n_w moles of water; k = ν+ + ν−; α the fraction split; c = n/V.

Assumptions: A1 ideal dilute solution (solute particles act on one another only through the reaction); A2 no association (no double molecules) and no intermediate ion such as HSO4−; A3 ions of water neglected; A4 ice is pure water; A5 latent heat constant and ΔT ≪ T0.

1. Particle count. M(ν+)X(ν−) ⇌ ν+ M^(z+) + ν− X^(z−). Charge neutrality: ν+ z+ = ν− z−; with one electrolyte it fixes [M]:[X] = ν+:ν−. Particles: undissociated n(1 − α), ions n α (ν+ + ν−). Total n[1 + (k − 1)α] = n i. (This step is exact counting; p. 633.)
2. Chemical potentials. Solute particle j: μj = μj°(T,p) + RT ln(nj/n_w). Water: μw = μw*(T,p) + RT ln x_w, x_w = n_w/(n_w + Σ nj). The second follows from the first by the Gibbs-Duhem relation in the dilute limit (−ln x_w ≈ Σ nj/n_w).
3. Freezing. Equilibrium with ice: μ_ice(T) = μw*(T) + RT ln x_w. d(μw* − μ_ice)/dT = −(S_liquid − S_ice) = −L/T0. Hence ΔT = (R T0²/L)(−ln x_w) ≈ K_f · i · m, K_f = R T0² M_w/L (m molality of formula units). Numbers (modern constants: R = 8.3145, T0 = 273.15 K, L = 6009.5 J/mol, M_w = 0.018015 kg/mol): K_f = 1.860 K·kg/mol = 18.60 per 100 g, against 18·5 (p. 633). van 't Hoff's own formula 100 W t/T = 2T (p. 503) with T = 273, W = 79 gives t = 18.87. So i = t/18.5 with t the MOLECULAR lowering per 100 g of water (confirmed by Raoult's footnote; p. 633 of Arrhenius says "in einem Liter").
4. Osmotic pressure: the same ln x_w gives Π V̄_w = −RT ln x_w, so Π ≈ i c R T.
5. Dilution law. At fixed T, p the Gibbs energy is stationary in α: μ(MX) = ν+ μ(M) + ν− μ(X). With step 2 and ions ν+αc, ν−αc:
   (ν+αc)^ν+ (ν−αc)^ν− / ((1 − α)c) = K(T), that is K = ν+^ν+ ν−^ν− α^k c^(k−1)/(1 − α).
   Binary electrolyte: α² c/(1 − α) = K, or with V = 1/c: α²/((1 − α)V) = K (Ostwald's form). Limits: α → 1 as c → 0; α ≈ √(K/c) for small α.
6. Conductivity (model assumption A6, not thermodynamics): Λ = α F (ν+ z+ u+ + ν− z− u−) with mobilities u independent of c, so α = Λ/Λ0. Arrhenius takes this for "not too concentrated solutions" (p. 632-633).

Why electrolytes break A1: ions interact by the Coulomb force, which falls as 1/r² (energy as 1/r). The Bjerrum length e²/(4πε0 εr kT) in water at 25 °C is 0.715 nm; the screening length is 9.6, 3.0 and 0.96 nm at 0.001, 0.01 and 0.1 mol/L (1:1), against ion spacings 9.4, 4.4 and 2.0 nm. The sum over many distant ions gives corrections proportional to √c, not to c, so no power series of the kind A1 assumes is valid. In strong electrolytes Λ also falls through the slowing of the ions, so Λ/Λ0 is not the split fraction. Later repair (one sentence): Debye and Hückel 1923 and Onsager.

What the 1887 to 1889 authors knew: see the Ostwald section.

The alpha column: at which concentration? p. 633 says all numbers are for 1 g in 1 litre of water. Modern dissociation constants (NOT a source of 1887; agent's check): acetic acid 1.75e-5 gives α = 0.032 at 1 g/L and 0.010 at 1 g per 100 cm³; printed 0·01. Formic acid 1.77e-4 gives 0.086 and 0.028; printed 0·03. The α column fits 1 g per 100 cm³ (or 100 g), not 1 g per litre.
