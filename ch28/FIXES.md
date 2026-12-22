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
