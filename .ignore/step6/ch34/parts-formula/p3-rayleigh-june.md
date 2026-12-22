## P3. Rayleigh, June 1900 (B:Rayleigh:R5)

### Head
- Lord Rayleigh, F.R.S., "LIII. Remarks upon the Law of Complete Radiation." Phil. Mag. (5) 49 (January to June 1900), pp. 539-540. "Communicated by the Author." No date of signature or receipt printed. First printing: https://archive.org/details/londonedinburgh549190lond , p. 539 = n554, p. 540 = n555; both IMG 2026-12-22. June issue: month from REC (Crossref DOI 10.1080/14786440009463878, not re-fetched); the pages do not print it.
- Reprint: Scientific Papers vol. 4, art. 260, pp. 483-485, `scientificpapers04rayliala`; pp. 484 (n503) and 485 (n504) IMG. It adds a footnote dated "[1902."; p. 483 not read on the image.

### Symbols
| Symbol | Meaning (print) | Unit (print) | First page | Modern symbol |
|---|---|---|---|---|
| θ | absolute temperature | centigrade degrees, absolute | 539 | T |
| λ | wave-length | μ | 539 | λ |
| φ | unknown function | none printed | 539 | φ |
| c1, c2 | constants | none printed | 539 | c1, c2 |
| k | reciprocal of λ, "representing the frequency" | none printed | 540 | 1/λ |
| p, q, r | integers, numbers of subdivisions | none printed | 540 | mode numbers n_x, n_y, n_z |
In the cube count k² = p²+q²+r² is a mode number, proportional to 1/λ.

### Page map
**p. 539.** Complete radiation: that of an ideally black body, "according to Stewart and Kirchhoff is a definite function of the absolute temperature θ and the wave-length λ" (footnote: "Stewart's work appears to be insufficiently recognized upon the Continent."). (1) $\theta^5\phi(\theta\lambda)\,d\lambda$ (Boltzmann, W. Wien; footnote: Phil. Mag. xlv, p. 522, 1898). (2) Wien: $c_1\lambda^{-5}e^{-c_2/\lambda\theta}d\lambda$; "viewed from the theoretical side the result appears to me to be little more than a conjecture. It is, however, supported upon general thermodynamic grounds by Planck" (footnote: Wied. Ann. vol. i. p. 74 (1900)). Paschen: c2 = 14,455 (μ, centigrade degrees absolute). Objection: "the implication that as the temperature is raised, the radiation of given wave-length approaches a limit"; at λ = 60 μ (Rubens, rays reflected from sylvin) "for temperatures over 1000° (absolute) there would be but little further increase of radiation". (Agent: c2/(λθ) = 0.241 at 1000°, so the limit is 1.27 times the value at 1000°.) "The question is one to be settled by experiment; but in the meantime I venture to suggest a modification of (2), which appears to me more probable à priori. Speculation upon this subject is hampered by the difficulties which attend the Boltzmann-Maxwell doctrine of the partition of energy."
**p. 540.** "According to this doctrine every mode of vibration should be alike favoured; and although for some reason not yet explained the doctrine fails in general, it seems possible that it may apply to the graver modes." One dimension: stretched string, frequencies as 1, 2, 3, ...; energy between k and k + dk "(when k is large enough) represented by dk simply". Three dimensions: "cubical mass of air" ('Theory of Sound,' § 267): [p540-a] $k^2 = p^2+q^2+r^2$; points (p,q,r) on a cubic array; number with k in (k, k+dk) "proportional to the volume of the corresponding spherical shell, may be represented by $k^2dk$". "If we apply this result to radiation, we shall have, since the energy in each mode is proportional to θ," (3) $\theta k^2 dk$, or (4) $\theta\lambda^{-4}d\lambda$. "It may be regarded as some confirmation of the suitability of (4) that it is of the prescribed form (1)." "The suggestion is that (4) rather than, as according to (2), (5) $\lambda^{-5}d\lambda$ may be the proper form when λθ is great." (6) $c_1\theta\lambda^{-4}e^{-c_2/\lambda\theta}d\lambda$; (7) $c_1\theta k^2e^{-c_2k/\theta}dk$ ("as is probably to be preferred"). "Whether (6) represents the facts of observation as well as (2) I am not in a position to say. It is to be hoped that the question may soon receive an answer at the hands of the distinguished experimenters who have been occupied with this subject."

### Chain
1. Premise A: each mode of vibration gets equal energy, proportional to θ (Boltzmann-Maxwell doctrine). Premise B, a hope and not a proof: the doctrine "may apply to the graver modes".
2. Premise C: radiation may be treated like the vibrations of air in a cube (analogy; no electromagnetic cavity, no walls, no polarisation).
3. Count: lattice points in a shell, ∝ k² dk. Product with θ: (3). Change of variable k = 1/λ, |dk| = λ^-2 dλ: (4). Exact.
4. Check: θλ^-4 = θ^5 (θλ)^-4, form (1). Exact.
5. Guess: the factor e^{-c2/λθ} "If we introduce the exponential factor". No argument is given for it in (6); it tends to 1 for λθ large, so (4) is kept there.
No constant: the print writes proportionalities; (6) and (7) carry a free c1. The energy per mode is never written as a number times θ, and the lattice count is not normalised.
Modern proof (modern, not from the source): cube of side L, perfectly reflecting; standing waves with positive p,q,r, |n| = 2L/λ; only one octant of the shell, times 2 polarisations: 8πL³λ^-4 dλ modes; kθ each gives u_λ dλ = 8πkθλ^-4 dλ. A modern reader must add the boundary problem, the two polarisations and the energy kθ per mode. Class of the 1900 text: derivation (of the θλ^-4 form, under premise A limited by B) plus a guess (exponential).

### The note of 1902 (reprint, p. 485; a later addition, type R of the author)
"* [1902. This is what I intended to emphasize. Very shortly afterwards the anticipation above expressed was confirmed by the important researches of Rubens and Kurlbaum (Drude Ann. iv. p. 649, 1901), who operated with exceptionally long waves. The formula of Planck, given about the same time, seems best to meet the observations. According to this modification of Wien's formula, $e^{-c_2/\lambda\theta}$ in (2) is replaced by $1\div(e^{c_2/\lambda\theta}-1)$. When λθ is great, this becomes λθ/c2, and the complete expression reduces to (4).]"
The note is attached to "when λθ is great", not to (6). The reduction is correct: (2) then gives (c1/c2) θλ^-4.

### Persons and links
Planck: named once, p. 539 (judgement in print, one way). Stewart, Kirchhoff, Boltzmann, Wien, Paschen, Rubens: named. No letter.

### Step 5 row B:Rayleigh:R5
Confirmed at the first printing (values: (3), (4), (6), (7); "graver modes"; no constant; guess). Refinement: Rayleigh states two things: the suggestion proper is λ^-4 against λ^-5 at large λθ (the 1902 note says "This is what I intended to emphasize"); the exponential is added "If we introduce". "Rayleigh's law of June 1900" with an infinite total: (6) has a finite integral over λ (c1θ∫λ^-4 e^{-c2/λθ}dλ = 2c1θ^4/c2^3); only (4) alone diverges (agent's algebra). Do not say that the 1900 paper found an ultraviolet divergence: the paper says nothing on the total.

### Step 5 row 13 ("Rayleigh, 1900, corrected by Jeans 1905")
The June 1900 text has no coefficient: confirmed. Jeans 1905 and Einstein 1905 not opened here (chapter 36).
