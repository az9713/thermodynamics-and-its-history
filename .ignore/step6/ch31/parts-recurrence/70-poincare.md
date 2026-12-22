## Poincaré 1890, the recurrence theorem (IMG: pp. 52, 54, 55, 57, 67-74; other pages of the memoir not read)

### Head
- H. Poincaré, "Sur le problème des trois corps et les équations de la dynamique", Acta Mathematica 13, pp. 1-270 (volume of 1890). The title and first page were not re-opened in this stage; Zermelo and the running heads give the title.
- Scan: https://archive.org/details/actamathematica13upps ; printed p = leaf p + 10 for this memoir (p. 69 = leaf 79, p. 72 = leaf 82; tested).
- Sheet signatures: p. 57 "Imprimé le 7 juillet 1890"; p. 73 "Imprimé le 2 août 1890".

### What the theorem needs from earlier sections
- p. 52, § 6: equations dx_i/dt = X_i(x_1, ..., x_n), X_i given functions of the x (time does not appear).
- pp. 54-55: an "invariant intégral" is an integral over a moving set of points that keeps its value. If sum dX_i/dx_i = 0, the "volume" int dx_1 ... dx_n is one (fluid picture: incompressibility). This holds for the equations of dynamics dx_i/dt = dF/dy_i, dy_i/dt = -dF/dx_i.
- p. 57 (and end of p. 56): a "positive" invariant is int M dx_1 ... dx_n with M positive, finite and single-valued in the domain. Proof of the volume invariant starts on p. 57.
- pp. 67-68, § 8: two meanings of stability: the point P stays at finite distance; or P comes back, after a long enough time, as near as one wishes to its initial position (Poisson's meaning). He announces that exceptional solutions can be regarded as exceptional and says he will give the word a precise sense.

### Theorem I (p. 69), words
"Supposons que le point P reste à distance finie, et que le volume int dx_1 dx_2 dx_3 soit un invariant intégral; si l'on considère une région r_0 quelconque, quelque petite que soit cette région, il y aura des trajectoires qui la traverseront une infinité de fois."

Exact hypotheses: n = 3 (in this statement); autonomous equations; volume invariant; the motion never leaves a bounded region R of volume V; r_0 a region of positive volume v.
Exact conclusion: SOME trajectories from r_0 cross r_0 infinitely often. No time is given.

### Proof (pp. 69-70) and own check

Label: Theorem I is an exact theorem (autonomous equations, invariant volume, bounded motion, region of positive volume); the conclusion is for some trajectories, with no time.
1. Images r_0, r_1, ..., r_n of r_0 at times 0, tau, ..., n tau all have volume v and lie in R. If n > V/v, two overlap; pulling back, r_0 and r_(q-p) overlap. Sound.
2. If no point lay in more than k - 1 of the images, their union would exceed nv/(k-1); so for n > (k-1)V/v some k images overlap. Sound.
3. Nested parts s_0', s_0'', ... of r_0 whose later images return to r_0; "Il y aura alors des points qui appartiendront à la fois aux régions r_0, s_0', s_0'', ... ad. inf."
- Gap in step 3 (own finding): a nested sequence of open regions can have an empty intersection. Choose at each step a closed ball inside the common part; bounded closed nested sets have a common point. With this repair the proof holds.

### Corollary (pp. 71-72): the exceptional trajectories have probability zero
- Definition (p. 71): the probabilities that the initial position lies in r_0 or in r_0' are in the ratio of the volumes. He says that "exceptionnelles" has "par elle-même aucun sens précis" and defines it.
- Claim: "la probabilité pour qu'une trajectoire issue d'un point de r_0 ne traverse pas cette région plus de k fois est nulle, quelque grand que soit k et quelque petite que soit la région r_0."
- Proof: let sigma_0 be the part of r_0 whose trajectories do not cross r_0 at least k + 1 times between 0 and n tau; w its volume. Step 2 applied to sigma_0 gives w < kV/n; probability < kV/(nv), which tends to 0 as n grows (p. 72).
- Own check: sound (the bound is w <= kV/n). "Probability zero" here is a limit of volume ratios for each k. "Almost every trajectory returns infinitely often" for all k together, and "returns near its own start", need countable additivity and a countable base of small regions; the pages do not state these.

### Extension (pp. 72-73)
- True if a positive invariant int M dx exists instead of the volume, for n > 3, with all x bounded.
- True also without bounds on x if the positive invariant over the whole space is finite (p. 73). This is the form closest to the modern "finite invariant measure".
- True on a shell C_1 < F < C_2 of an integral F if the invariant over the shell is finite, even if the surfaces F = const are not closed. Example (p. 74): Hill's lunar equations.

### Use by Zermelo
- Theorem with bounded coordinates AND velocities, forces from position only; reproved by Zermelo (his pp. 486-488). Zermelo states it for "im allgemeinen" all states (that is the corollary, not Theorem I alone).
- 1896 reply: the volume definition of probability, Acta p. 71.
