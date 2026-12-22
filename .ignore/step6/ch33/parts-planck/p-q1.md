## Question 1: resonator energy U and radiation density u_nu (for chapters 34 and 36)

Result: u_ν = (8πν²/c³) U, Gaussian units, u_ν = energy per volume per unit frequency (all directions, both polarisations), U = mean energy of one linear resonator of frequency ν. The damping decrement σ drops out.

### A. Planck's route (communication 5; same in Ann. 1, §§ 1-10 and following)
| step | content | equation, page | assumption |
|---|---|---|---|
| 1 | resonator f'' + 2σν f' + 4π²ν² f = (3c³σ/(4π²ν)) Z | (1), p. 441 | dipole small against the wavelength; damping only by radiation; σ small |
| 2 | energy U = K f²/2 + L f'²/2, K = 16π⁴ν³/(3c³σ), L = 4π²ν/(3c³σ) | (2)-(3), p. 441-442 | |
| 3 | Z as Fourier integral on 0<t<T, forced solution with phase γ, cot γ ≈ 2π(ν0-ν')/(σν0) | (5)-(6), OCR | narrow resonance |
| 4 | U0 as a double integral over pairs of partial waves; unmeasurable products replaced by their means | pp. 451-453 | natural radiation |
| 5 | dU/dt + 2σνU = (3c³σ/(16π²ν)) 𝔍 | (22), p. 455 (IMG) | 𝔍 "slowly variable" |
| 6 | constant 𝔍: U = 3c³𝔍/(32π²ν²) | p. 455 | stationary |
| 7 | unpolarised isotropic field: 𝔍 = (32π²/(3c)) 𝔎, 𝔎 = intensity of one polarised ray | p. 460 (IMG) | ∫sin²ϑ dΩ = 8π/3 |
| 8 | 𝔎 = ν²U/c²; u_ν = 8π𝔎/c | (34) p. 461, (49) p. 470; pp. 471 | |
Together: U = c²𝔎/ν² = c³u_ν/(8πν²). Every step follows; step 4 is a hypothesis, not a result.

### B. Modern derivation (by the agent; NOT from the source)
Assumptions: (1) the dipole model of step 1 (first-order damping; the Abraham-Lorentz third derivative is reduced to it for σ << 1); (2) Z(t) is a zero-mean, wide-sense stationary random process with one-sided spectral density S(ν), continuous at ν0 and nearly constant over the width σν0/(2π); ensemble means equal time means (ergodicity, an assumption); (3) the field is isotropic and unpolarised; (4) the transient has decayed (t >> 1/(σν0)).
1. Linear response: f has spectrum |H(ν)|² S(ν), H = (3c³σ/(4π²ν0)) / (4π²(ν0²-ν²) + 4πiσν0ν).
2. U = ∫0^∞ dν (K + L(2πν)²)/2 · |H|² S.
3. ∫0^∞ dx/((a²-x²)² + b²x²) = π/(2a²b) and ∫0^∞ x² dx/(...) = π/(2b). With a = ν0, b = σν0/π: ∫|H|² dν = 9c⁶σ/(512π⁶ν0⁵) and <f'²> = 4π²ν0² <f²> (exact for constant S).
4. σ → 0: |H|² acts as a delta function at ν0, so U = K<f²> = 3c³ S(ν0)/(32π²ν0²).
5. Isotropy: <Z²> = <E²>/3 per frequency. With <E²> = <H²>, u_ν = <E²>_ν/(4π), so S = 4πu_ν/3.
6. U = c³u_ν/(8πν²). QED in the limit σ → 0, with these assumptions.
What an exact proof adds to Planck's: a probability model for the field (stationarity gives uncorrelated Fourier components, which is what "natural radiation" assumes), and the limit σ → 0 with a stated condition on S.

Check: code/ch33/step6-checks/planck/resonator.py, PASS. Flat S: ratio to the formula within 2e-3 for σ = 0.5, 0.05, 0.005. Curved S: relative error 2.1e-2, 2.1e-3, 2.1e-4 for σ = 0.1, 0.01, 0.001 (error proportional to σ).
