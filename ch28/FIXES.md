# Chapter 28 review repairs

The repairs are in the episode files, END-MATTER.md and the scripts. The reading manuscript is reassembled from them after the last review file.

## Review A1 (head and §§28.1 to 28.4)

All seven blocking items were confirmed and repaired. The page images were read for A1 (II 75, p. 71), A5 (II 76, p. 225) and the "printed fraction" item (II 76, p. 384). The other items were confirmed by calculation.

| Item | Decision | Repair |
|---|---|---|
| A1 | Confirmed on the p. 71 image. | §28.3 now quotes the whole sentence, with the half on a start that becomes uniform again, in German and in translation. It states which half is (28.126) and which half the count does not supply. |
| A2 | Confirmed: an off-center collision of elastic balls turns a velocity across the partition. | §28.3 uses points without mutual action in a rectangular box, with velocities parallel to the partition. It states that the example does not decide the case of Boltzmann's balls. |
| A3 | Confirmed: two upper bounds do not compare two probabilities. | §28.1 proves the lower bound $2^{-h}$ and the ratio $4e^{-0.0534N}$. The script checks the exponents and the bound on its test energies. |
| A4 | Confirmed: three values do not prove a limit. | §28.4 proves that the share at zero tends to one. The script checks the lower bound at the grid sizes 100 and $10^4$. The proof needs $p\ge8$. |
| A5 | Confirmed on the p. 225 image: the footnote is about neighbouring molecules. | §28.3 gives Loschmidt's reason and the page. The pointer to §28.2 is removed. |
| A6 | Confirmed. | §28.2 derives the limit of the momentum density at a fixed height from (28.75). |
| A7 | Confirmed: $\sum\mathbf q_i\cdot\mathbf p_i$ never decreases for free particles. | §28.3 states that this escape exists and that the two remaining escapes are for even functions. |

| Non-blocking item | Repair |
|---|---|
| "Among them" read as a total | §28.1 gives the reading with totals before the reading for each molecule. |
| $r$ used twice | The number of exchanges is $\ell$ in (28.15). |
| Limit of the tail bound | §28.1 states the limit of the exponent divided by $N$. |
| "Over and over" | §28.1 applies (28.18) to every $\mathcal T^k$. |
| Errors in rounded decimals | §28.2 writes "can be expected to grow". |
| Irreversible open process | §28.3 states that its replay also breaks the bound. |
| "Reciprocal fraction" | §28.4 writes "printed fraction". |
| Symbol $c$ | Added to the §28.1 table, with the new local symbols of A3 and A4. |
| Meyer probabilities without assert | Asserts added to `ep284_counts.py`. |
| `check_paths` runs no reversed motion | Not changed. The reversed motion is run exactly by the two-atom replay in `ep282_gravity.py`. |

Checks after A1: the eight episode scripts and `solutions.py` pass, and `chapter_checks.py` passes on a preview. No equation is wider than the column at 1400 px. The figure part of the render check was not run, because the preview has no figures.

## Review A2 (§§28.5 to 28.8)

Both blocking items were confirmed and repaired.

| Item | Decision | Repair |
|---|---|---|
| A51 | Confirmed: the bound was proved only for equally spaced levels. The supplied proof holds at each step. | §28.5 proves concentration for unequal energies with every $g_i=1$, in a window of width $KD/n$ on the mean energy. The end of §28.5 states the claim for a prescribed mean energy and says which words are admissible in each case. `ep285_optimizer.py` enumerates a case with unequal energies. §§28.6 to 28.8 and the solutions do not use the claim. |
| A52 | Confirmed by the definition $K=\tfrac12p^{\mathsf T}Ap$. | The notation table says that $A(q)$ is the inverse of the mass matrix. |

| Non-blocking item | Repair |
|---|---|
| N1, $T$ in §28.6 | §28.6 states that $T$ is there the mean kinetic energy and gives the kelvin factor. |
| N2 | §28.5 adds $\mu>\tfrac m2|\mathbf V|^2$. |
| N3 | §28.7 derives the wave equation for $u_1$. |
| N4 | §28.8 and Solution 28.8 no longer assert that the irrational path is dense. |
| N5 | §28.8 states the continuity in $t$. |
| N6, N7 | §28.8 requires a regular energy for the area estimate and states that the limit of infinite steepness is not proved. |
| N8 | Confirmed on the p. 391 image ("ausserordentlich gross"). §28.5 adds the weaker condition that Boltzmann states. |
| Wall pointer (line 193) | §28.1 adds "with free motion near them". |
| Solution 28.7 test of $\gamma$ | `solutions.py` now counts the terms from the number of atoms and asserts 7, 13 and 12. |
| 1720 m line in `ep288_shell.py` | Not changed. §28.8 attributes the height to Maxwell's page; the script only converts it into a time. |

Checks after A2: the eight episode scripts, `solutions.py` and `chapter_checks.py` on a preview pass.

## Review B1 (head, §§28.1 to 28.4, "Not found")

All six blocking items were confirmed and repaired. The head of the review counts 17 non-blocking items; its body has 19. All 19 are listed and applied. Page images opened for this repair: memorial address pp. 230–231; Loschmidt 1870, pp. 367 and 373; Loschmidt 1876, pp. 137–140; minutes II 75, p. 59; II 75, pp. 73 and 100; II 76, p. 360; Nature 8, p. 528; Nature 9, p. 443; Strutt biography p. 47.

| Item | Decision | Repair or remark |
|---|---|---|
| 2A | Done. The p. 231 image records the idea of reversal and the quarrel. | §28.2 tells both, as separate occasions. The friendship and the banknote sketch are now short, with a pointer to §23.8, which does not tell the reversal or the quarrel. The closing sentence is limited to the passage read; the rest of the address was not searched (the scan has no text layer). The claim that the idea was printed before Theory of Heat is not repeated. LIVES.md, section on Loschmidt, has no row for p. 231. |
| 2B | Done. p. 373 is body text. | "Below the table of its trial runs". Title from p. 367. "appears to read" is now "reads". |
| 2C | Done. | Note [^282-11] replaced. |
| 2D | Done. Nature p. 528 gives "Phil. Trans." 1866 for this paper. | §28.2 and "Not found" (fifth entry) give 1866–67 and the 1868 printing. The 1868 printing rests on note [^282-8] (Loschmidt p. 136), which was not reopened. |
| 3A | Done. p. 59 is headed "II. Sitzung". | §28.3 sentence replaced. |
| 3B | Done. The paper ends on p. 100 and section III begins on p. 73. | Note [^283-1]. |
| H1 | Done. | Frame head. |
| H2 | Done. | Note [^280-2]. |
| 1a | Done. | §28.1. |
| 1b | Done. Checked on p. 47. | §28.1, with note marker [^281-1]. |
| 1c | Done. Checked on Nature p. 443. | §28.1. |
| 1d | Done. Checked on Nature pp. 442–443. | §28.1. |
| 1e | Done, adapted. | "In his example just one of them starts at the top of a vessel." The first sentence of §28.2 agrees with it. |
| 1f | Done. | Sentences on the pencil comment removed from note [^281-2]. |
| 1g | Done. | Note [^281-1]. |
| 2a | Done. Checked on p. 138. | §28.2. |
| 2b | Done. | §28.2, last paragraph. |
| 2c | Done. | §28.2. |
| 2d | Done. Checked on p. 140. | §28.2. |
| 3a | Done. | §28.3. |
| 4a | Done. Checked on p. 360. | Note [^284-1]. |
| 4b | Done. | §28.4. |
| N1 | Done. | "Not found", second entry. |
| N2 | Done. Checked in the text layer of Annalen 157 (machine text, not the image). | "Not found", seventh entry. |
| N3 | Done. | "Not found", first entry, with Knott p. 214 and Chapter 24, §24.1. |

Checks after B1: `ep281_reversal.py`, `ep282_gravity.py`, `ep283_paths.py`, `ep284_counts.py`, `solutions.py` and `chapter_checks.py` on a preview pass. All heading and equation anchors of `add_figures.py` are present in the preview.

## Review B2 (§§28.5 to 28.7)

No blocking item. All eight non-blocking items were checked and applied.

| Item | Decision | Repair or remark |
|---|---|---|
| 28.5, 1 | Done. p. 404 gives the product of six as the reason. | The slip rule is for equal velocity volumes. |
| 28.5, 2 | Done. Title checked on p. 403. | "the thermal equilibrium of gases". |
| 28.5, 3 | Done. | Opening sentence on the rows. |
| 28.5, 4 | Done. p. 393 prints 3.4535, 0.0599, 0.0304. | Sentence added after the list of occupations. |
| 28.6, 1 | Done. | §28.6 opens on the comparison with heat. The notice of 4 April 1878 stays in note [^286-1]. |
| 28.7, 1 | Done. §28.8 cites no document that calls Maxwell's paper a reply. | Last sentence of §28.7. |
| 28.7, 2 | Done. The nomination text rests on the review. | "for membership of the Berlin Academy"; "one agreement". |
| 28.7, 3 | Done. p. 356 reads "nach der von einem von uns früher angegebenen Methode", with a note citing Kundt's two papers. | The method is named as Kundt's. |

Checks after B2 (28.5 to 28.7): `ep285_optimizer.py`, `ep286_measure.py`, `ep287_mercury.py`, `solutions.py` and `chapter_checks.py` on a preview pass.

## Review B2 (§28.8)

The blocking item was confirmed and repaired. All four non-blocking items were applied. Pages opened: Maxwell, first print, pp. 547 and 570; Watson p. 12; II 76, p. 405; Watson's preface in the text layer of the scan.

| Item | Decision | Repair or remark |
|---|---|---|
| Blocking, Maxwell, Watson and Boltzmann | Confirmed: p. 547 takes up Boltzmann's theorem of 1868 on the distribution of energy, not the theorem on volumes. | Paragraph end replaced. |
| 1 | Done, adapted. p. 570 gives times computed from Loschmidt's experiments, not a measured rate on the page. | "ends with a calculation of times that rests on Loschmidt's diffusion experiments". |
| 2 | Done. 29.1 follows a reaction in time. | Join to Chapter 29. |
| 3 | Done. The preface reads "I felt some difficulty in following Dr. Boltzmann's reasoning". | §28.8, first paragraph. |
| 4 | Done. | "548 days after the reading" deleted. |

Checks after B2 (28.8): `ep288_shell.py`, the scripts for 28.5 to 28.7, `solutions.py` and `chapter_checks.py` on a preview pass.

## Review B2 (end matter and captions)

The blocking item was confirmed on the plate image and repaired. All four non-blocking items were applied.

| Item | Decision | Repair or remark |
|---|---|---|
| Blocking, caption of Plate VI | Confirmed: the image also shows drawings numbered 7 to 11 and an unnumbered crank. | New caption, adapted: Figs. 1 and 2 continue on the facing leaf; "the other drawings, among them those numbered 7 to 11". That they belong to other articles rests on the Kundt and Warburg text citing Figs. 1 to 3 only, as the review reports. |
| 1 | Done. | Katherine Maxwell caption. |
| 2 | Done, and also "saturated vapor" in §28.3. | US spelling in our own text. |
| 3 | Done. | Problem 28.6: densities relative to dry air. |
| 4 | Done. | §28.8. |

Checks after B2 (end matter and captions): `ep283_paths.py`, `ep286_measure.py`, `ep288_shell.py`, `solutions.py` and `chapter_checks.py` on a preview pass. `add_figures.py` parses; it was not run.
