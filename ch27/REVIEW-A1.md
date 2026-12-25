> **Rewrite review before repairs.** The last chapter version committed before this file appeared was [`77999f0`](https://github.com/az9713/thermodynamics-and-its-history/blob/77999f0/ch27/chapter27.md). See the [repaired rewrite at `ea784ca`](https://github.com/az9713/thermodynamics-and-its-history/blob/ea784ca/ch27/chapter27.md) before acting on these findings.

STATUS: COMPLETE
Verdict: 2 blocking, 7 non-blocking.

# Chapter 27, Review A1 (proof and numbers): head, §§27.1 to 27.4, their symbols, problems, solutions and drawings

## Blocking

**1. Head, table "Results": the row for §27.3 says that light and shade show the contacts of the plane.**
`CH27-FRAME.md:36`; `chapter27.md:34`.
Wrong: light traces lines of equal pressure or of equal temperature (equal slope). It does not show a common tangent plane. §27.3, heading 3, says so: "Light finds equal slopes. It does not find a common plane."
Evidence: on (27.127) the lines p = 10 and T = 20 cross at v = 1, 2, 3. The intercepts are 7, 8, 7. The point at v = 2 has equal slopes and is not a contact of the plane.
Replacement row:
`| Lines of equal pressure and of equal temperature appear on a solid model as the edge of light and shade. Two contacts of one plane need in addition equal intercepts. | A geometrical theorem for a smooth surface without thrown shadows. | 27.3 |`

**2. §27.2, heading 9: "Both lengths vanish together" needs a premise and is false without it.**
`ep272.md:265`; `chapter27.md:607`.
Evidence: on the chapter's own surface (27.77) at v = 2 the largest entropy is s = 4 (|y| ≤ 1). Take the equilibrium state at (s,v) = (4,2) and give it kinetic energy K > 0. Then AB = K > 0. No state at this volume has a larger entropy, so σ_f(U_A,2) = 4 and AC = 0.
Replacement for "Both lengths vanish together.":
"If the states of this volume reach entropies larger than $S_A$, both lengths vanish together."
(Then f, convex and finite, is continuous and strictly increasing at S_A, which gives both directions.)

## Non-blocking

**3. §27.4, heading 3: (P1) is stated only for motions that start at z0; the stability corollary uses motions that start at a disturbed state.**
`ep274.md:132`; `chapter27.md:999`.
Replacement: "Call a function $\tau\mapsto z(\tau)$ in $Z$ with $U$ constant a motion; it starts at $z(0)$. The premise drawn from the second law (chapter 18; §26.3) is" and, in the sufficiency theorem, "then under (P1) each motion that starts at $z_0$ stays at $z_0$."

**4. §27.4, heading 5: the wall that passes some substances must also pass heat; T' = T'' needs it.**
`ep274.md:283`; `chapter27.md:1160`.
Replacement for "and lets through some components, his indices $h$, and not others.": "conducts heat, and lets through some components, his indices $h$, and not others."

**5. §27.4, heading 9, theorem (b): the two halves y ± εw must be admissible densities.**
`ep274.md:482`; `chapter27.md:1359`. A density that is zero cannot be varied with both signs (possible component).
Replacement for "(b) If some direction $w$ has": "(b) Let $y$ be an interior point of the region where $e$ is defined, so that every density can be varied with both signs. If some direction $w$ has".

**6. §27.1, heading 4, triple state: "give each of its triple states its own region of the page with positive area" does not say what is proved.** A single state cannot have a region. The proof shows that the triple states cannot fill any region of positive area.
`ep271.md:130`; `chapter27.md:228`.
Replacement for the second sentence: "In a diagram of constant scale the triple states cannot fill a region of the page with positive area."
And for "Suppose a diagram gives these states a region of the page with positive area, one point for each state.": "Suppose that in some diagram the points of a region of positive area all stand for triple states."

**7. §27.1, heading 7: "The signs in the last column below are those of his figure." The last column has line names, no signs.**
`ep271.md:204`; `chapter27.md:307`.
Replacement: "The words rise and fall in the two middle columns follow the directions of his figure."

**8. Symbols of §27.2 and §27.4.**
(a) `END-MATTER.md:20`; `chapter27.md:2642`. $L$ is not "the energy difference of a two-state trial". In (27.63) it is the energy of the two states minus the multiplier terms of the two constraints. Replace with "the expression with multipliers whose variations vanish".
(b) `END-MATTER.md:43`; `chapter27.md:2665`. $N$ is also the neighborhood of $z_0$ in (27.188). Replace the meaning with "Size of a variation; a small number; a neighborhood of $z_0$, and in the separation proof a normal vector."

**9. §27.2, van der Waals check: "with c_v = 3/2" in units of the critical values.**
`ep272.md:241`; `chapter27.md:578`. In these units the gas constant is 8/3, so c_v = 3/2 is 9/16 of the gas constant, not the value of a monatomic gas. The table and the direction (4,1) do not depend on c_v.
Replacement: "and with $c_v=3/2$ in the unit $p_cv_c/T_c$ (the direction and the table do not depend on this value)".

## Checked and found correct

- §27.1: (27.1) to (27.18); Green's theorem with the clockwise sign; numbers 0.693a, 2, 1.17, 0.351, 0.141; (27.15) and (27.17) line by line; the four rectangles of Maxwell's figure and the four products.
- §27.2: envelope theorem; entropy form and the two-sheet example; lemma on three states; attainment theorem; the example without attainment (27.69); supporting-plane converse (i) to (iv); tests by second derivatives; (27.75), (27.76); all numbers of (27.77) to (27.79); critical-point theorem and (27.81), including the constant-pressure case; the van der Waals table, recomputed; (27.83) to (27.86) and the numbers 1, 0.04988, 20.05, 20.10. The counterexample works.
- §27.3: (27.121) to (27.134); the angles 26.57 and 45 degrees and the sense of both tilts; crossings at v = 1, 2, 3 with intercepts 7, 8, 7; extremes 8.4604 and 11.5396; existence and uniqueness of the equal-area pressure; A = -4, energy 67 and the three sets of fractions.
- §27.4: both directions of the equivalence, complete and first order; model (27.186); (27.188), (27.189); exchange theorem; inequality for a possible component and the numbers 10 J and -1/30 J/K; (27.199); (27.200); reaction theorem in both directions; absent product; blocked reaction; (27.205); (27.207) to (27.209); separation theorem and the closedness of a finitely generated cone, line by line (both correct and complete); the infinite counterexample; leading-minor theorem, principal-minor theorem, adjugate theorem; the misprint matrix; (27.220) and -1/216000 J/K.
- Problems and solutions 27.1 to 27.4: data complete, numbers correct.
- Drawings cell-two-diagrams, supporting-plane, grazing-ray, two-criteria: rendered from the SVG files and looked at; they agree with the text and captions.

## Not checked

- Quotations, page numbers, dates, persons and image rights (reviewer B).
- The pages of chapters 18 and 28 and §29.6 that the text cites; chapter 17 and 26 displays were checked for (17.62), (17.64), (26.122), (26.243) only.
- The drawings were not viewed inside `chapter27.html` at 390 px; the chapter scripts were not run.
