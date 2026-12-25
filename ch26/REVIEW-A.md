> **Superseded draft.** The last chapter version committed before this file appeared was [`01bc327`](https://github.com/az9713/thermodynamics-and-its-history/blob/01bc327/ch26/chapter26.md). See the [repaired rewrite at `244dee8`](https://github.com/az9713/thermodynamics-and-its-history/blob/244dee8/ch26/chapter26.md) before acting on these findings.

# Chapter 26 review A — proofs, measurements and numbers

**Verdict on the frozen W4 manuscript — P3.** Seven proof or measurement gaps require repair for P4. The cubic, virial signs, saturation calculation and answers to all eight problems check out. The most consequential omission is the equilibrium premise behind the free-energy minimum. The clearest source error is a volume difference presented as a density difference.

## Scope and method

All line references are to the assembled `ch26/chapter26.md`, 1,101 lines, SHA-256
`e0c5c00f8a6c9a938a7e363f948e9eb65609c647093628d5d46c750e2d39ba12`.
The corresponding `chapter26.html` has SHA-256
`4dbf3a27d118ccf4ea9f5234b6612fcd1047dc25c26453ba6f6c4c69854548c1`.
I worked independently as a fresh Codex reviewer. A different model from the writing model was not established. I reviewed the plan, brief, frame, local Part 30 reports, all eight episodes, head, end matter and notes, then compared the assembly. All 61 displays agree between Markdown and decoded HTML after whitespace normalization. Every one of the 83 table rows in both versions agrees with the saved CSV.

I used the P criteria in BOOK-DESIGN §§2.4, 3.6 and 3.12. Rows below group connected steps of a single calculation. All 20 groups have a derivation or a measurement account, with seven gaps charged once at their source, so $r=20/20=1$ and $g=7/20=0.35$. I counted the calculation behind a historical estimate separately from whether the estimate was measured. The saved-code issue at the end is a further production requirement under §3.6.9.

## Results

| Group | Lines and equations | Independent check | Status |
|---|---|---|---|
| 1. Reference and comparator | 61–110, (26.1–4) | Means 0.3123 and 0.3095 cm³. A higher mercury column reduces the inferred CO₂ pressure. The 178 mm already includes the capillary correction. Air 48.03975433, corrected 47.80554380, reciprocal CO₂ fraction 77.09203277, ordinate 231.29887. | Correct |
| 2. Reading bounds | 112–122, (26.5) | The reciprocal is steepest on the low-volume side. The one-input changes in pressure units are 0.00880689 and 0.01538257. Neither includes compressed-air nonideality or capillary expansion. | Correct |
| 3. Isotherms and threshold | 131–225 | 67 plotted readings and 16 supplementary rows. Only 48.89 and 49.00 exceed 0.1 in ordinate discrepancy, by −0.149790 and +0.103692 calculated minus printed. The near-critical drop is 43.9742%. The optical threshold converts to 87.656°F. | B1 |
| 4. Water and ether | 236–264, (26.6–7) | Meniscus 0.0056475893 cm³, raw volume 1.9728926893, reduced 1.9793479. Ether 0.60852901 and 0.60817212 g/cm³. | B2 |
| 5. Finite-time virial | 285–330, (26.61–65) | For $D=\sum_i\mathbf r_i\cdot m_i\dot{\mathbf r}_i$, $\dot D=2K+\sum_i\mathbf r_i\cdot\mathbf F_i$ and $D=\dot I/2$. Thus the kinetic correction is $\Delta\dot I/(4\tau)$ and its magnitude is bounded by $\sum_i m_i L_iU_i/\tau$. The text correctly conditions equality of limits on convergence. | Correct |
| 6. Oscillator | 332–345, (26.66) | At the stated endpoint the mean of $\cos(2\omega s)$ is $2/\pi$. Kinetic minus virial is $-C_{\rm osc}/\pi$. | Correct |
| 7. Pairs and energy | 352–397, (26.67–70) | The unordered pair contributes $-r\phi$ before multiplication by $-1/2$, $\phi=u'$ and pair work is $-du$. The apparent printed $X\,dy$ is identified. | Correct |
| 8. Pressure | 399–430 and 530–543, (26.71–72, 181–182) | Uniform wall traction contributes $-p\int\nabla\cdot\mathbf r\,dV=-3pV$. An inward attraction reduces pressure at fixed kinetic energy. The text separates instantaneous sampling from a long-time identity. | Correct |
| 9. Stability and mixtures | 458–482, (26.121–123) | The reciprocal derivative, curvature sign and affine combination are right. The equilibrium criterion needs its thermodynamic justification. | B3 |
| 10. Extrapolated zeros | 486–507, (26.124–125) | Water 543.61702°C, ether 191.07143°C. Water rounding extremes 542.47788 and 544.76021°C. The extrapolation exceeds six fit spans beyond 80°C. The silicon comparison gives 23–28°C. | Correct |
| 11. Historical equation | 545–560, (26.183) | The density-squared argument, Celsius scale and amount conversion are consistent. The collision-to-pressure step is missing. | B4 |
| 12. Second virial | 564–587, (26.184–187) | Shell counting gives $2\pi/3$ and integration by parts gives $-2\pi\int r^2F\,dr$. Half the excluded ball gives $2\pi d^3/3$ per particle. The weak-tail term has the correct negative sign and two powers of $N_{\rm A}$ in $a$. | B5 |
| 13. Critical root | 610–629, (26.241–244) | The turning function $2a(v-b)^2/v^3$ peaks at $3b$. Substitution gives $C_c=8a/(27b)$, $p_c=a/(27b^2)$, $Z_c=3/8$. The cubic becomes $(v-3b)^3$, and $p'''_c=-a/(81b^5)$. | Correct |
| 14. Thesis numbers | 633–657, (26.245–247) | The two prefactors 1.006419898 and 1.0064400728 differ from 1.00646. At 13.2°C the recomputation is 92.021413−46.106853 = 45.914560 atm. Critical 32.443635°C and 61.191626 atm, reference volume 0.006590686. Turning maxima at 0 and −25.5°C are 43.473 and 33.564 atm using the reconstructed constants. | Correct |
| 15. Gas normalization | 682–728, (26.301–307) | The kg-molecule conversion gives 8.265964 and 8.28661925 J/(mol K). Hydrogen gives 16097.52020, input bounds 16097.13568–16097.90472, reciprocal reading 8.28189837 conditional on the reconstructed units. Equal-number mass ratio 1/22. | Correct |
| 16. Repulsive formulas | 732–755 and 947, (26.308–311) | Natural-log coefficients of orders one and two are −8 and −15. Maxwell's factor gives 16 and 30 against 4 and 16 for the thesis. The local notation contradicts the reduction. | B6 |
| 17. Mixture test | 765–772, (26.312) | Positive density and volume make the two inequalities equivalent under the stated independent saturation hypothesis. The letter supplies a proposed test. | Correct |
| 18. Coexistence | 795–829, (26.361–365) | Compression from gas to liquid gives the negative of the signed excess. Subtracting minimum values gives the same sign. Global support, negligible interfacial contribution and the lever rule establish the mixture construction once B3 is supplied. | Correct algebra |
| 19. Reduced calculation | 833–856 and 874–903, (26.366–367, 421–423) | The pressure primitive, cancellation of endpoint terms, scaling and critical derivatives all agree with the independent check below. | Correct |
| 20. Throttling and helium | 907–936, (26.424) | The derivative and nonideal bulb factor $Z_{\rm ref}/Z$ are correct. The pressure ceiling corresponds to 14.29 or 20 design estimates. Preparation to recognition took 13 h 45 min. | B7 |

## Blocking findings and repairs

**B1 — line 223, measurement uncertainty (f).** The “one-degree scale comparison” is unsupported by the apparatus description. Andrews p. 578 describes one of four thermometers graduated on an arbitrary scale, with close agreement after reduction to degrees. Page 583 reports three trials and 30.92°C. State the actual comparison and give a bound from the printed digits of ±0.005°C conditional on rounding to the nearest hundredth. Trial scatter, thermometer uncertainty and pressure calibration cannot be inferred from those digits. Keep the pressure proxy separate.

**B2 — line 262, wrong measured quantity (d).** The 1861 German print p. 8 says “in den Volumen nie eine größere Differenz als 0,0006”. Mendeleev reports a maximum difference **in volumes** of 0.0006 and an estimated maximum error of ±0.0020. The density difference of 0.000357 g/cm³ is the book's calculation from two ether trials at 99.3°C and 99.90°C. Give those temperatures and keep the volume check separate.

**B3 — lines 472–482 and 811–829, missing premise (b).** Establish why smaller $f+p_0v$ is favoured. For one mole in contact with a heat bath at $T>0$ and a constant load $p_0$, with only pressure work, the heat taken is $q=\Delta u+p_0\Delta v$. The bath contributes $-q/T$ and the ideal work store carries no entropy. Thus $\Delta S_{\rm total}=\Delta s-q/T=-\Delta(f+p_0v)/T$ for endpoints at the bath temperature. State the equilibrium postulate of maximal total entropy among admissible states, locally for the stability test and globally for equilibrium. Chapter 18 (18.550) gives monotonicity alone. Define $f=u-Ts$ here or explicitly flag the later differential proof.

**B4 — lines 549–553, historical reasoning (a).** Leiden pp. 50–53 and 55 supply the missing steps. In book notation the historical Clausius path is $\ell_1=3V/(4\pi Nd^2)$ and $b_1=N\pi d^3/6$, giving $d/\ell_1=8b_1/V$. Uniform hemisphere area gives mean axial loss $d\int_0^{\pi/2}\cos\theta\sin\theta\,d\theta=d/2$, hence $\ell_3/\ell_1=1-4b_1/V$. Page 53 assumes the pressure sum varies inversely with the path. This multiplies it by $V/(V-b)$, turning (13) into (β), $K=3(N'+N'_1)(V-b)/2$ in the historical pressure symbols. Setting the new sum to $p+a/V^2$ gives (γ), $(p+a/V^2)(V-b)=2K/3$. Keep the caveat about disk sampling and the range restriction.

**B5 — lines 564–570, density limit (b).** Pointwise $G_\varrho=e^{-\beta u}+o(1)$ and integrability at each density do not suffice to exchange the limit and force integral. For the smooth potentials state a density-independent integrable bound on $|r^3u'G_\varrho|$ at fixed positive $T$ for sufficiently low densities, or assume convergence in the corresponding weighted integral. The later steep-core limit already has its own bound.

**B6 — line 947, dimensional contradiction (d).** Maxwell p. 480 and line 741 both define $\sigma$ as the material density of a sphere. The table calls it a diameter, which would make $\rho/\sigma$ dimensional inside a logarithm. Label the two mass densities explicitly. Use $d$ for diameter as in the chapter head.

**B7 — lines 909–915, missing steady-flow balance (b).** State steady single-stream flow with no accumulation at the valve. For one mole the inlet does $p_1v_1$ work and the outlet requires $p_2v_2$. With the listed losses negligible, $u_2-u_1=p_1v_1-p_2v_2$, giving equal $h=u+pv$. From (18.547) in common energy units or equality of the mixed derivatives of smooth equilibrium $g(T,p)$, $dh=C_p\,dT+[v-T(\partial v/\partial T)_p]\,dp$. Set $dh=0$ with finite $C_p>0$ for (26.424). The sign test is local.

## Independent numerical tests and production checks

I solved $3Pv_r^3-(P+7.2)v_r^2+9v_r-3=0$ using polynomial roots, integrated the two lobes separately by adaptive quadrature and applied Brent's method. The signed areas at 0.64 and 0.65 are 0.01240232938 and −0.00520473579. The zero is 0.646998351872251, roots 0.603401903178, 1.090526632975, 2.348842376202. The lobe magnitudes are 0.0617526473994 with a net residual below $10^{-14}$. The two physical turning volumes are 0.718597189 and 1.528504964. Both calculated figures have the correct axes and the second distinguishes spinodals from the roots.

**Solutions, lines 974–981.** All eight pass independent recalculation. The results in order are 0.234210526 and 47.80578947 from the rounded air input, +1 J for an increase, 0.3 and an unstable stationary point, factors 8 and 4, ratios 1/2, 8, 4 and 1, then 8.28661925 J/(mol K), a unique pressure between 0.64 and 0.65, and reduced pressure 1 with derivative 0.

**Saved-code coverage.** I ran all eight episode programs, the four Step 6 programs, units.py, chapter_checks.py, check_links.py offline, add_figures.py --check and break_wide.py --check. All passed on the final files. The earlier spacing command in (26.3) that caused an undeclared symbol has been removed. The solution-list check counts entries only. Add a saved numerical test of all eight answers, especially the changed inputs of problems 1–5, for §3.6.9. No writing scripts were run.

**Precision and source notes.** Use approximate signs for rounded equalities in (26.4), (26.6) and (26.7). In (26.6) show the unrounded raw volume and identify 1.74 as 2.74−1 atm with compressibility 0.00004 per atm from p. 7. Starting with the rounded 1.9729 instead gives 1.9793552, which rounds to 1.9794. The unrounded reconstruction supports 1.9793. Retain the 1873 p. 77 versus p. 81 vapour-volume discrepancy, which the two page images confirm. Keep the 1874 transcription, 1875 fragment and 1877 journal print separate. For added context, Onnes p. 184 revises the earlier 5 or 7 atm design estimates to a conjectural 2 or 3 atm. Page 181 distinguishes recognition from first appearance and gives 60 cm³ remaining. His 4.3 reading and tentative 4.5 K correction on p. 184 are boiling-point estimates.
