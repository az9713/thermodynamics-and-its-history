## The count of modes in a cube: derivation for the chapter

Symbols: cube side L, volume V = L³, speed of light c, frequency ν, wave-length λ = c/ν, energy per volume and per unit frequency u_ν, per unit wave-length u_λ, Boltzmann constant k_B (k in the 1905 letters).

1. Perfectly conducting walls (tangential E = 0). Standing waves E_x ∝ cos(n1πx/L) sin(n2πy/L) sin(n3πz/L) and cyclic, n_i = 0, 1, 2, ... (Lorentz (11), Jeans (5)). The wave equation gives ν = c|n|/(2L) (Rayleigh (6)).
2. div E = 0 gives n·E0 = 0: two independent polarisations when all n_i ≥ 1; one when exactly one n_i = 0; none when two or three are 0.
3. Changing the sign of an n_i gives the same standing wave. So only the positive octant counts. THIS is Rayleigh's error: 4πR²dR is the whole shell, 8 octants.
4. Modes below ν: 2 × (1/8)(4π/3)R³ with R = 2Lν/c, plus terms of lower order: N(ν) = 8πVν³/(3c³). The terms of order R² from the octant boundary and from the faces cancel: 2(πR³/6 − 3πR²/8) + 3πR²/4 = πR³/3 (leading terms; check by exact count, ratio 0.999973 at R = 400).
5. dN/dν = 8πVν²/c³. With mean energy k_B T per mode (two squares, k_B T/2 each): u_ν = 8πν² k_B T/c³. With |dν| = c dλ/λ²: u_λ = 8π k_B T λ⁻⁴. Total: ∫u_ν dν diverges.

Rayleigh's chain: string (1)-(5) correct (positive ξ only, factor 2 potential, factor 2 planes). Cube (6)-(9): (7) 4π·8L³λ⁻⁴dλ is 8 times too large; (8) 32πeλ⁻⁴dλ; (9) 128πeλ⁻⁴dλ with e = kinetic energy of one mode = k_Bθ/2, so (9) = 64πk_Bθλ⁻⁴ = 8 × (11). Corrected: (9) is 16πeλ⁻⁴dλ.

Steps a reader can check: all, with calculus and Maxwell's equations. Gaps in the 1905 texts: (a) Rayleigh and Jeans give no boundary condition analysis of polarisations; (b) the lattice count replaces the number of points by the volume, with no bound on the error; (c) equipartition is assumed, not proved (Jeans p. 94: "we may assume that no integrals are left").

Weyl-type statement (modern, not from the source): for a bounded cavity of volume V with perfectly conducting walls and sufficiently regular boundary, the number of electromagnetic eigenfrequencies not above ν, counted with multiplicity, is N(ν) = 8πVν³/(3c³) + o(ν³) as ν → ∞, independent of the shape. Conditions: vacuum inside, ideal walls, leading term only; it says nothing about small ν (λ comparable with the cavity). First proofs: H. Weyl, Math. Ann. 71, 441-479 (1912, DOI 10.1007/bf01456804) and J. reine angew. Math. 141, 163-181 (1912, "Über das Spektrum der Hohlraumstrahlung", DOI 10.1515/crll.1912.141.163): REC only, not opened; both after the end year 1911. An exact proof needs: self-adjoint Maxwell operator with compact resolvent on divergence-free fields, then min-max comparison with cubes.

## Answers to the task questions

1. Count: above. Factor 8 = negative integers. Correct count with two polarisations: 8πV/λ⁴ per dλ.
2. Who wrote what: Jeans, postscript dated 7 June 1905 (Phil. Mag. July), first statement of the error among the items read; Rayleigh, letter signed 7 July 1905 (Nature 13 July): "I hasten to admit the justice of this correction."
3. Rayleigh: "we must admit the failure of the law of equipartition in these extreme cases" (6 May); "there must be some limitation on the principle of equi-partition" (7 July); on Planck: "not having succeeded in following Planck's reasoning" and the question of an affinity with Jeans. Jeans: equipartition is the true final state but short waves get energy very slowly ("millions of years"); h = 0; the spectrum at short waves depends on the time of closure.
4. Lorentz: Gibbs ensemble + electron theory gives 8πkT/λ⁴ at all wave-lengths (April 1908); accepts failure after Wien's letter and Lummer-Pringsheim (letter of 19 July 1908; added note in the Atti).

## Step 5 rows

- B:Rayleigh:R6: CONFIRMED, with refinements. Nature 72, pp. 54-55: (8), (9), e, and "eight times as large as that found by Planck" are as printed (IMG). "18 May" is the issue date; the letter is signed 6 May. Error: factor 8 too large (confirmed). Method is a lattice count with equipartition, not a proof of equipartition.
- B:Rayleigh:R7: CORRECTED. The quote is right (pp. 243-244, IMG; signed 7 July; "redundant factor 8"; the row's "July [1905]" bracket is from the reprint, the first printing has "(Phil. Mag., July)"). But the July letter does NOT say that the total is infinite, and does not say that equipartition fails: it says "there must be some limitation on the principle of equi-partition" for waves that are not long. The infinite total and "failure of the law of equipartition" are in the May letter, p. 55.
- P7: CORRECTED: title of the third letter is "The Constant of Radiation as Calculated from Molecular Data" (row agrees); 13 July is the issue date (row: "recollection for the day" can be dropped: seen on the page head).
- EVIDENCE line 2272, item 13 ("Rayleigh 1900, corrected by Jeans 1905"): CONFIRMED with two refinements. Jeans corrects the COEFFICIENT of Rayleigh's May 1905 letter (June 1900 had no coefficient: ch34-formula). Jeans does not assert the law for all wave-lengths at finite time ((8), p. 98). The [R] job (Einstein, March 1905, § 1): confirmed by the quanta task on the page images (parts-quanta/p1, pp. 135-136): ρ = (R/N)8πν²T/L³, integral infinite, from Planck's resonator relation, no mode count, neither Rayleigh nor Jeans named on pp. 132-137. Not reopened here.

## Persons and classes

- Rayleigh and Jeans: dispute in print in both directions by name (Nature April-July 1905): class tie. No letter or meeting between them was looked for in archives.
- Jeans on Planck: judgement in print (July 1905). Rayleigh on Planck: judgement in print.
- Wien → Lorentz: letter, reported by Lorentz (tie). Wien → Lummer and Pringsheim: gave them knowledge of the lecture (tie, reported by them).
- Lummer-Pringsheim and Lorentz: dispute in print in both directions (tie).
- Larmor communicated Jeans's Royal Society paper (act).

## Episode proposals

1. The factor 8. Situation: 13 April 1905, Rayleigh's letter on Jeans's book. Work: 6 May, the lattice count (Nature 72, pp. 54-55), result 8 times Planck's. Consequence: 7 June Jeans's postscript; 7 July Rayleigh's admission.
2. Lorentz at Rome. Situation: 8 April 1908, lecture. Work: ensemble and mode count to (16), pp. 155-159. Consequence: Lummer and Pringsheim (received 1 June), Wien's letter, Lorentz's letter of 19 July and the added note.
3. h = 0. Situation: Rayleigh twice asks for a comparison (18 May, 13 July). Work: Jeans, 27 July, Planck's formula with ε → 0. Consequence: in April 1908 Lorentz still gives no decision between Planck and Jeans (Atti p. 163).

## Not found, not opened, doubts

Not opened: Jeans, Proc. Roy. Soc. A 76, 296-311 (1905; REC DOI 10.1098/rspa.1905.0029; only the Nature abstract read); Jeans, Dynamical Theory of Gases, 1904 (§§ 130, 211, 236-247); Maxwell, Collected Works ii, 433; Lorentz's earlier long-wave derivation from electrons in metals (named on Atti p. 161); Nuovo Cimento 16 (a Zenodo record 1598390 and a Wikisource transcription appear in a search) and the Revue générale reprint; Lorentz Collected Papers vol. 7 (lending copy on archive.org, not borrowed); Wien's letter to Lorentz; Weyl's papers. The left column only of Nature p. 262 was read; the abstract may run further.
Not found: an earlier statement of the factor 8 than 7 June (searched: machine text of the Nature issues of 20 April to 31 August 1905 and the Jeans paper; not Phil. Mag. as a whole, not archives).
Doubts: the text of Nuovo Cimento may differ from the Atti ("slightly revised", Kox, SEC). Whether Lorentz's note was written before or after the letter of 19 July is not printed.

## Sites and tools

archive.org (page images, machine text, search): all answered; one n6 request returned status 302 with no body and succeeded on the second try. mathunion.org: PDF open, rendered with PyMuPDF. api.crossref.org: records. Exa search: found the Atti scan and the Kox bibliography. No site refused a request. Nothing from nature.com, royalsocietypublishing.org, Gallica, HathiTrust or BHL was requested.

Script: code/ch36/step6-checks/modes/check_modes.py (runs in 2 s, ends PASS).
