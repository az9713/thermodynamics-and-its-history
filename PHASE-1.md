# Phase 1 • Scientific checks and corrections

This pass began at revision `afcfae9`. It covers all 39 chapters, with **selected independent calculations in each chapter**. The book still needs a line-by-line review of the remaining proofs, source data, assumptions, units and experimental uncertainties. No subject expert signed off on this pass.

## What passed

- All 533 selected repository scripts exited successfully, including a problem or solution script for each chapter. These are entry points, some of which share code, run other scripts or simply print results. This count is not a count of independent proofs.
- The [independent checks](code/independent_science.py) import no chapter calculation code. They use exact arithmetic, symbolic manipulation, numerical quadrature, enumeration and direct substitution. The table below names the selections. Some exercises use illustrative inputs to test a relationship. Most inputs are manually transcribed, so these checks alone cannot detect every subsequent manuscript change.
- All 3,305 tagged displays matched between the Markdown and HTML copies. This checks the order, uniqueness within a chapter and formula text after decoding HTML, with the documented bold-Greek rendering substitution in two Chapter 37 formulas. Nine additional literal tag examples in the notation guides explain the earlier count of 3,314. Display agreement does not establish mathematical truth.
- The chapter planning inventory accounts for 338 result IDs. WebKit tests at seven widths found no page overflow, missing images or MathJax error markers.

## Corrections

| Chapters | What changed |
|---|---|
| 2–4 | Carry the cylinder load, fitted cooling slopes and engine dimensions at full precision. The ice-to-water capacity ratio rounds to 0.4993. Its unrounded value gives 279.63 in the historical model. The chapter, graph and graph source agree. |
| 6–8 | Retain the unrounded mass and volume inputs in the solutions and ice example. Correct the phosphorus ratios to 2.3266 and 2.3229. |
| 10–12 | Use the initial gas ratio in Solution 10.7. Correct the sound calculation, baseline comparison and work ratio. |
| 14–15 | Distinguish the barometer, steam and expansion calculations made with full precision from calculations made with printed intermediate values. Preserve the documented historical misprint in the weighted mean. |
| 17–18 | Use the exact upper-temperature factor in Solution 17.4 and carry unrounded quantities in 17.6. The quotient of 4.967 and 3.833 rounds to 1.2959. |
| 19–20 | 402.624 divided by 1398 equals 0.288 exactly. Multiplying 8.2075 by 49.055 gives 402.6189125. Correct the steam constants and the comparisons of speeds and specific heats. |
| 26 | Explain the difference between the reported volume and the calculation from the stated inputs. Both checker entry points now test the current manuscript format. |
| 29 | Mark the rounded logarithm conversion as approximate. Carry the freezing-point coefficient through the molecular mass calculation. Recompute both the fraction and rate in each of the 18 observed rows, plus the mean rate. |
| 32 | The ammonia fraction is 14/93, approximately 0.15054. |
| 33 | Distinguish emission per unit wavelength from the contribution over a wavelength interval. Identify the differential operator and classify the modern calculation in note 333-25. Check the radiation constant using [NIST’s Stefan–Boltzmann value](https://physics.nist.gov/cgi-bin/cuu/Value?sigma) and compare with the integrated spectrum in Chapters 34 and 36. |

Historical discrepancies remain visible where the book quotes a source and explains the difference. For example, in §15.8 the printed input 733.136 yields 756.60. Substituting the summary table’s 773.136 recovers 773.467.

## Independent selections

The equation column gives the suffix after the chapter number. These are reference points for the checks, not a claim that every step in each surrounding argument was proved. The last column counts existing script invocations.

| Chapter | Equation suffixes | Method | Scripts |
|---|---|---|---:|
| [1](ch01/chapter01.md) | 41, 42, 43 | Boyle: reconstruct constant pressure × column length at 25 settings | 16/16 |
| [2](ch02/chapter02.md) | 44, 45, 46, 47 | Integrate the piston force and locate the work maximum | 19/19 |
| [3](ch03/chapter03.md) | 59, 60, 153 | Isotropic momentum flux and heat balance of two bodies | 22/22 |
| [4](ch04/chapter04.md) | 1, 2 | Integrate the cylinder area and recompute the steam ratio | 19/19 |
| [5](ch05/chapter05.md) | 70, 71 | Volume loss and mass per displaced volume | 16/16 |
| [6](ch06/chapter06.md) | 43, 44, 46 | Recover mass from the ratio and invert the mass difference | 16/16 |
| [7](ch07/chapter07.md) | 70, 72, 73, 74 | Calibrate the thermometer at both endpoints and check ice fractions | 15/15 |
| [8](ch08/chapter08.md) | 30, 31, 33, 34 | Solve the calorimeter balance and recompute heat and mass ratio | 15/15 |
| [9](ch09/chapter09.md) | 5b, 60, 61 | Invert exponential cooling and check pressure and scale ratios | 14/14 |
| [10](ch10/chapter10.md) | 2, 10, 195 | Correct residual gas for loss and compare oxygen to nitrogen volumes | 14/14 |
| [11](ch11/chapter11.md) | 43, 91e, 91f | Differentiate the pressure law at the reference density | 12/12 |
| [12](ch12/chapter12.md) | 1, 7 | Infer the inverse expansion coefficient from column heights | 14/14 |
| [13](ch13/chapter13.md) | 2, 3, 3b | Convert duty per mass and reconstruct swept volume | 14/14 |
| [14](ch14/chapter14.md) | 1, 2, 4 | Solve the linear gas law for its zero and compare expansions | 14/14 |
| [15](ch15/chapter15.md) | 11, 134 | Integrate the falling-body work and eliminate the second heat capacity | 12/12 |
| [16](ch16/chapter16.md) | 3c, 3d, 302 | Check additive scale differences and 1851 duty ratios | 10/10 |
| [17](ch17/chapter17.md) | 32, 66 | Integrate liquid heat capacity and subtract it from total steam heat | 27/27 |
| [18](ch18/chapter18.md) | 244, 245, 391 | Recover the Fahrenheit offset and check a reversible reservoir pair | 14/14 |
| [19](ch19/chapter19.md) | 127, 302 | Integrate expansion work and test the temperature ratio | 14/14 |
| [20](ch20/chapter20.md) | 247, 312 | Compute pressure by collision rate, impulse and area, then recover speed | 13/13 |
| [21](ch21/chapter21.md) | 129, 184, 364 | Check carbon multiples, heat scaling and equivalent-weight totals | 13/13 |
| [22](ch22/chapter22.md) | 22, 64 | Normalize the Maxwell density and integrate its second moment | 13/13 |
| [23](ch23/chapter23.md) | 3b, 4, 126 | Derive the mean relative speed from the half-angle chord | 12/12 |
| [24](ch24/chapter24.md) | 68, 376 | Gaussian equipartition and detailed balance for the geometric stationary family | 16/16 |
| [25](ch25/chapter25.md) | 126, 188 | Enumerate distinct valence sequences without the factorial formula | 11/11 |
| [26](ch26/chapter26.md) | 370, 371 | Differentiate equal-area integral including both moving endpoints | 11/11 |
| [27](ch27/chapter27.md) | 315, 316 | Solve phase equilibrium from the three chemical potentials | 11/11 |
| [28](ch28/chapter28.md) | 85 | Recompute oblique collision, test conservation and time reversal | 11/11 |
| [29](ch29/chapter29.md) | 3, 6, 7 | Change log base, differentiate the rate, recompute the titration discrepancy | 11/11 |
| [30](ch30/chapter30.md) | 5, 70 | Remove solvent conductance and compare two dissociation estimates | 10/10 |
| [31](ch31/chapter31.md) | 12, 71, 76 | Integrate the reversible entropy increment and normalize the velocity density | 10/10 |
| [32](ch32/chapter32.md) | 3, 6 | Recompute displaced air mass and undo the volume correction | 10/10 |
| [33](ch33/chapter33.md) | 138, 304 | Solve pressure scaling, check spectral Jacobian and radiation at 300 K | 12/12 |
| [34](ch34/chapter34.md) | 369 | Reduce the fourth zeta value and evaluate with SI constants | 11/11 |
| [35](ch35/chapter35.md) | 73, 74 | Recover pressure and entropy from independent free-energy derivatives | 12/12 |
| [36](ch36/chapter36.md) | 129 | Quadrature of the spectral integral independently of the zeta sum | 12/12 |
| [37](ch37/chapter37.md) | 181, 307 | Recover diffusion variance and solve buoyancy against viscous drag | 13/13 |
| [38](ch38/chapter38.md) | 184 | Differentiate the thermal oscillator energy and expand the heat capacity | 12/12 |
| [39](ch39/chapter39.md) | 374, 375 | Generate weighted geometric sums by repeated differentiation and sum directly | 12/12 |

## Reproduce the checks

From the repository root, use a clean Python 3.12 environment with SymPy 1.14.0, mpmath 1.3.0, NumPy 2.5.5, SciPy 1.18.1 and Markdown 3.11.5. Keep assertions enabled.

~~~sh
python3 check_chapters.py
python3 code/independent_science.py
python3 code/verify_book.py
~~~

For rendering checks, use a checkout without an existing _site directory. With Node.js, Playwright and its WebKit browser installed, run the following.

~~~sh
python3 code/build_pages.py
node code/check_mobile.cjs
~~~

The next scientific review should extend the independent selections to the remaining derivations, including domain restrictions, changes of variables, convergence conditions and propagation of measurement uncertainty. Keep a record of the assumptions verified for each result. The planned historical-source review is a separate task.
