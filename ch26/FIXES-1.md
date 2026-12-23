# Chapter 26, repair pass 1: §§26.1 to 26.4

Every item was checked by derivation or on the page image before it was applied. All 28 items are applied.

## Review A1

- A1 (blocking): applied. `ep261.md`, Consequence, first two sentences: what the disappearance of the surface marks at the critical filling and at every other filling. The results-table row of §26.1 agrees and is unchanged.
- A2 (blocking): applied. `ep264.md`, part 5, premises of Theorem 2: the integral of f^2 Pi must also be finite. Counterexample e^(-f)/f^4 checked; the f^3 integral follows by Cauchy-Schwarz.
- B1: applied. `ep261.md`, Consequence: the cause of the slope is Andrews's ascription; the calculation gives the order, not each row.
- B2: applied. `ep261.md`, part 6: l = 125.5 added (observed 0.19 against 0.09 and 0.17). New check in `ep261_measurements.py`, `check_trace_air`.
- B3: applied. `ep261.md`, part 7: 0.57 is reached somewhere between two neighboring rows; at least 2.71 is reached somewhere between each two neighboring rows. No claim of a separation.
- B4: applied. `ep261.md`, theorem on closed tubes, case (iii) and its proof: every T in [T_0,T_c). Cases (i) and (ii) now place T* between T_0 and T_c.
- B5: applied. `ep262.md`, part 4: the identity (26.64) with its endpoint term remains true of each window.
- B6: applied. `ep262.md`, part 4, example: one fixed joining curve, mirrored where A falls. The script already did this.
- B7: applied. `ep262.md`, premises of (26.72): no other forces, weight neglected.
- B8: applied. `ep262.md`, Consequence: the pressure p, not the wall term, is what the air manometer indicated approximately; uniform pressure on the wall.
- B9: applied. `ep263.md`, Theorem 2: both halves at the bath temperature.
- B10: applied. `ep263.md`, sentence before Theorem 3: fixed volume and constant load are separated.
- B11: applied. `ep264.md`, Theorem 4, proof and (26.182n): mean of |V|^2 with bold V for the velocity; premise names both letters. The thesis's own sum with V^2 stays.
- B12: applied. `ep264.md`, part 10: why f goes to 0 at zero density.
- B13: applied. `ep264.md`, part 10: the cutoff goes to infinity in the formula (26.185); Theorem 5 does not cover this limit.
- B14: applied. `END-MATTER.md`, symbols of §26.2 (N, ds, dk) and of §26.4 (row of f_j and the constants of Theorem 5).
- B15: applied. `END-MATTER.md`, Solution 26.3: share sigma in place of x.
- B16: applied. `END-MATTER.md`, new row in the table of §26.2; mean range, angle and velocity V added in the table of §26.4.
- B17: applied with change. `FIGURES.md`, caption of `three-loads.svg`: names the van der Waals isotherm at 0.9 of the critical temperature; "Modern reconstruction." stays first; no formula code.

## Review B1

The reviewer's file was corrected while this pass ran: the former item B9 was withdrawn and B10 became B9. The numbers below are those of the present file.

- B1 (blocking): applied. `ep261.md`, part 7 and Consequence: the evidence is what Andrews saw and his report on the pressure (pp. 585 and 587, images). Marks [^261-23] and [^261-28].
- B2 (blocking): applied with change. `ep261.md`, part 1, and note 261-6: "The observation pleased him" removed; the letter is placed as the memoir places it (pp. xxx and xxxi, images). The letter has no printed date, so none is implied. `END-MATTER.md`, list of what was not found: the letter is no longer in the machine-text group.
- B3: applied. `ep261.md`, part 6: the volume of the first point was calculated (p. 581, image). The pressure 48.89 is still called a reading; §§26.6 and 26.7 use it unchanged.
- B4: applied. `ep261.md`, part 8, and note 261-11: the four thermometers (p. 578, image).
- B5: applied. `ep263.md`, part 1: quotation completed (p. 323, image); lead-in changed to "He left open whether an experimenter could follow this course".
- B6: applied. `ep263.md`, part 1: the reason rests on Andrews's experiments (p. 324, image).
- B7: applied with change. `ep263.md`, part 3 and note 263-27: *Scientific Papers*, pp. 333 and 340 (images). The text says that the model "was exhibited at the lecture"; the source does not say by whom. `END-MATTER.md`, list of what was not found: discourse removed.
- B8: applied. `ep264.md`, part 11: van der Waals's own answer (p. 103, image). The next paragraph now begins "Equation (26.182g) gives another answer."
- B9: applied with change, by decision of the lead: both pictures stay. `FIGURES.md`: the captions of `leiden-laboratory-1859.jpg` and `waals-young.png` now state what the Commons pages say, attributed to Commons (pages read on 2026-12-23). "Right wing" is removed. The Commons page of the portrait contradicts itself (around 35 years old; about 1882), and the caption says so. `img/MANIFEST.md` was not edited.
- Withdrawn item on the Nobel lecture: the leaf numbers were correct (leaf N is address n(N-1)). Notes 264-5, 264-12, 264-14 and 264-21 now link directly to the pages; the leaf numbers of note 264-5 stay. The address of p. 3 was counted, not looked at. The leaf numbers in `ep268.md` need no change.

## Reviews A2 and B2

No item of these reviews requires a change in §§26.1 to 26.4.

## Checks

- `tag_check.py`, the four section scripts and `solutions.py`: PASS.
- Scratch render of the four sections and `END-MATTER.md` at 390 px: no MathJax error; largest scroll of a display 14 px. The chapter was not built.
- The 24 picture anchors of §§26.1 to 26.4 each occur once.
- (26.122) and (26.243) were not touched. (26.121a), (26.121b), (26.182), (26.183) and the statement of §26.4 that Chapter 39 cites are unchanged.
