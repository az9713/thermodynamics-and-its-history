## 5. Chain of each result id

### B:Rayleigh:R3. Density of argon from the oxygen (sparking) method

Steps of the paper: (1) sparking air with oxygen over alkali leaves a residue (pp. 197-200, 214-220); (2) residue volume gives the fraction α in atmospheric nitrogen: 65 cm3 from 7925 cm3 of air (September 8), 75·0 cm3 from 7308 cm3 of atmospheric nitrogen (January 1895); (3) the mixture law gives d = D + (D′ − D)/α = **20·6** (p. 221), which the authors call too high because α is too small (argon dissolves and is lost); (4) direct weighing of an argon and oxygen mixture gives **19·45**; (5) an allowance for 4 or 5 per cent nitrogen, estimated by eye from the spectrum, gives **19·7** (p. 221 and footnote).

Modern derivation of (3). Assume ideal gases at one T and p, the same globe, and that atmospheric nitrogen is the chemical nitrogen plus one gas at volume fraction α. Equal volumes hold equal numbers of molecules, so the weight in the globe is linear in the fractions: D′ = αd + (1 − α)D. Solve: d = D + (D′ − D)/α. Then density on the O = 16 scale = 14 d/D if D is pure N2 = 28. Sensitivity: d − D = (D′ − D)/α, so a relative error in α gives the same relative error in (d − D). With the paper's numbers, α = 0·0104 gives d = 3·378 (20·6); the value 19·9 needs d = 19·9 D/14 = 3·268, so α = 0·0112/0·969 = 0·0116, 1·16 per cent (mine). Gaps in the paper: [p220-a] is printed without the prime on D; α is not corrected for dissolved argon.

The step 5 row "20.6 if O2 = 16 (first estimate)" is correct as a first estimate; the paper's own value for this method is **19·7**.

### B:Ramsay:R2. Density of argon from the magnesium method

Steps: (1) hot magnesium takes nitrogen (3 Mg + N2 → Mg3N2); (2) first residue, weighed in the 162·843 cm3 globe: 19·086, or 20·0 after allowing for 15·4 per cent nitrogen found by sparking (p. 206; 20·01 on p. 221); (3) seven weighings (a) to (g), pp. 221-223: 19·63, 20·38, 20·28, 19·49, 19·90, 19·82, 19·82; (b) and (c) rejected for an uncertain empty-globe weight, (a) and (d) held nitrogen; mean of (e), (f), (g) printed 19·88 (correct mean 19·85), adopted 19·9; (4) addendum, six weighings: 19·900, or 19·941 without (2) and (3) (p. 238).

Measurement equation: ρ0 = (w/V)(760/p)(1 + t/273) g/litre; density (O = 16) = 16 ρ0/1·42961. Assumptions: ideal gas; the globe volume does not change with the vacuum (the shrinkage 0·000026 g is not applied, p. 205); the weighed gas is pure.

Correction to the step 5 row: it names 19·63 and 20·38 as "single determinations"; they are (a) and (b), and the authors used neither.

### B:Ramsay:R1. Ratio of specific heats, and one atom in the molecule

Chain of the paper: (1) v² = γ e/d with the temperature factor (p. 229); (2) comparison with air at γ = 1·408 by dust figures; (3) γ = 1·644 (2 mm), 1·61 (8 mm), later 1·641, 1·629, 1·659; (4) "practically 1·66" (p. 231); (5) Clausius: K/H = 3(C_p − C_v)/(2C_v), so K = H (p. 235); (6) no internal energy, so one atom; the only alternative (atoms in a molecule with no relative motion, even rotation) is "improbable"; (7) one atom and density about 20 give atomic weight 40; an element or a mixture of elements (pp. 235-236).

Modern derivation, each step with its assumptions.

**Step A, the speed of sound.** Assume a fluid at rest (p0, ρ0), small disturbances in one dimension, no viscosity, no heat conduction. Let u be the gas velocity, ρ1 and p1 the changes of density and pressure. Mass: ∂ρ1/∂t + ρ0 ∂u/∂x = 0. Momentum: ρ0 ∂u/∂t + ∂p1/∂x = 0. Compression without heat exchange: p = p(ρ, s) at constant entropy s, so p1 = v² ρ1 with v² = (∂p/∂ρ)_s. Differentiate the first equation by t and the second by x and subtract: ∂²ρ1/∂t² = v² ∂²ρ1/∂x². So v is the speed.

**Step B, ideal gas.** For n moles, dU = n c_v dT = −p dV without heat, and pV = nRT. Then n c_v dT = −(nRT/V) dV. Also dp/p = dT/T − dV/V. Put dT/T = −(R/c_v) dV/V. Then dp/p = −(1 + R/c_v) dV/V = γ dρ/ρ, with c_p = c_v + R and γ = c_p/c_v. So p ∝ ρ^γ and **v² = γp/ρ = γRT/M**, M the molar mass.

**Step C, the dust tube.** A standing wave has nodes half a wavelength h apart. With one frequency n (the rod), v = 2nh. Divide the law for gas x by that for air: **γ_x = γ_air (h_x/h_air)² (M_x/M_air)(T_air/T_x)**. n cancels. At equal T this is the paper's proportion λ²d : λ′²d′ :: γ_air : γ_x. Every argon value is therefore a ratio to the assumed air value: with 1·405 in place of 1·408, each γ falls by 0·2 per cent. Premises: the frequency is the same in both fillings; tube corrections (viscosity, heat exchange with the wall) cancel; the second premise is not proved and the narrow and wide tubes differ by 2 per cent (1·644 against 1·61).

**Step D, γ and the number of energy terms.** Premise (classical equipartition): in equilibrium each quadratic term in the energy of a molecule holds RT/2 per mole. With f such terms, U = f nRT/2, c_v = fR/2, c_p = c_v + R, so **γ = 1 + 2/f**. A point particle: f = 3 (translation), γ = 5/3. Rigid two-atom molecule: f = 3 + 2 rotations = 5, γ = 7/5. Two atoms that also vibrate: f = 7 (one kinetic and one potential term more), γ = 9/7. **The premise fails for the vibration:** N2, O2 and H2 measure about 1·40, not 9/7; the vibration does not take its classical share at room temperature. In 1895 this was an unresolved contradiction (chapter 28, sections on specific heats); the modern reason is quantization of the vibration. So the rule γ = 1 + 2/f cannot be used without stating which motions take energy.

**Step E, Clausius's ratio.** With K = 3nRT/2 (translation) and H = n c_v T (all the energy, c_v constant): K/H = 3R/(2c_v) = 3(c_p − c_v)/(2c_v). K = H exactly when γ = 5/3.

**Step F, what γ near 5/3 proves.** Exact statement, for an ideal gas: γ = 5/3 if and only if c_v = 3R/2, that is, when the gas is heated, all the energy goes to the translation of the molecules (dU/dT = dK/dT).

It does **not** prove:
1. **That the molecule has one atom.** The step needs the premise that every molecule of two or more atoms has at least rotation that takes energy. A body with energy that does not change with temperature (motion inside an atom, or a frozen motion) is not seen. FitzGerald and Armstrong said this on 31 January 1895; the paper names it "improbable". The premise is supplied for atoms (no rotational heat) only by quantum mechanics.
2. **That there is one species.** A mixture of two gases of one-atom molecules also gives 5/3. The density then gives only the mean atomic weight (p. 236 says this).
3. **The atomic weight.** γ contains no mass. The weight 40 needs both: density on the O = 16 scale about 20, so molecular weight about 40; γ, so one atom in the molecule.
4. **That no molecules of two atoms are present.** For a mole fraction x of rigid two-atom molecules, γ = (5 + 2x)/(3 + 2x), so x = (5 − 3γ)/(2γ − 2). The measured values allow x = 13·9 per cent (1·61), 9·0 (1·629), 6·0 (1·641), 5·3 (1·644), 1·7 per cent (1·659) (mine). p. 240 needs x = 4·74 per cent to move the atomic weight to 38. **The sound data alone do not exclude that case.** Ramsay wrote that the second decimal is doubtful and "The question must therefore for the present remain open."
5. What speaks against it is a different measurement: pv/T constant from −88° to +250° (pp. 238-239), so no change in the number of molecules inside about 1 per cent. An association that did not change in that range would not be seen.

Scatter check (mine): the 11 air and 11 argon readings of March 19 have standard deviations 0·197 and 0·144 mm; the standard error of γ from reading scatter alone is 0·007 (0·44 per cent). This is not a total uncertainty; the authors give none. 1·659 is within one such error of 1·667; 1·61 is not.

Gaps: no uncertainty; the air density used is not printed; no correction for viscosity or wall heat; the Dec. 6 inputs differ between p. 230 and p. 239.
