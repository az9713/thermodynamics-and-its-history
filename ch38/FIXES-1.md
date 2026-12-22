# Chapter 38 repairs, part 1: head, 38.1 to 38.4

## For the other two

Files named here are not mine; I did not touch them.

### For ch38-fix-3 (END-MATTER.md, FIGURES.md, img/MANIFEST.md, ep389.md, figures.py, add_figures.py)

1. A1-A7. END-MATTER.md:18, row of $A$, $B$, $q$, $h$: "| $A$, $B$, $q$, $h$ | Constants of Weber's formula: $A$ and $B$ in cal/(g deg), $q$ and $h$ in 1/deg. $h$ is not Planck's constant |".
2. A1-A6. END-MATTER.md:10, row of $T$: "| $T$ | Absolute temperature, as in (38.5) and (38.6) |". In 38.1, (38.4) and the text now write $t$ for Weber's Celsius temperature (the print's $T$). The row of $t$ (line 9) already names Weber's $T$. Also check that the symbol rows of 38.1 do not need $t_0$ (Weber's $T_0$ is now written $t_0$ in 38.1, part 5).
3. A1-B8. END-MATTER.md:55: "$\sum\nu\alpha_0$, $\sum\nu\beta_{10}$; also constants of a vapor pressure curve where said". New row of the 38.3 table: "| $C_p$, $T_0$, $\lambda'$ | Heat of a gas at constant pressure; boiling point, or in part 8 the temperature of the heats; heat of evaporation at the boiling point |".
4. A1-B12. END-MATTER.md, symbol table of 38.4 (about lines 72-80): "$E$ | Energy of one oscillator; in the proof of (38.181), of one gram-atom (erg)"; "$U$ | Mean energy of one oscillator, the letter of (36.301) (erg)" (line 76 now says "the internal energy"); add "$A$; $\lambda$ | Total weight of a band; in one theorem a scale factor". In the theorem of part 5, $Q$ is now also "continuous".
5. A1-B13. END-MATTER.md:192, Problem 38.4: "compare it with 1325 K, which §38.4 computes from the paper's wavelength of 11,0 µm."
6. A1-B6. END-MATTER.md, Solution 38.2(c): "Then $A=q$, which for $q\ne0$ never vanishes."
7. A1-B14. Fig. 38.14, alt text and caption (add_figures.py, img/MANIFEST.md:54): "Ammonia: 893 degrees absolute as the page computes from its formula (this book finds 871), 1293 from Haber (p. 28)."
8. B1-N5. Fig. 38.5 caption and MANIFEST row diamond-meyers-plate-c1885: "Precious stones in an encyclopedia plate of about 1885; number 7 is a diamond in its rock."
9. B1-N6. Fig. 38.1 caption: "Heinrich Friedrich Weber, in a portrait by the Zurich photographer Ludwig Zipfel."
10. B3-12. Fig. 38.17 caption, add: "The rise of the dashed curve in the cold belongs to the formula with bands (see the text); none of the twelve values lies there."
11. A1-A4 (short form of the theorem of 38.4). ep389.md:108 says "every system with a quadratic energy, coupled or not, has the classical heat $3R$ per gram-atom". The premise is all $3N$ coordinates and $3N$ momenta. Proposed: "§38.4 showed that under the canonical law, with a constant weight, a solid whose energy is a quadratic function of all $3N$ coordinates and $3N$ momenta of its atoms, coupled or not, has the classical heat $3R$ per gram-atom." ep389.md:427 ("Consequence") does not state the short form: no change needed there.

### For ch38-fix-2 (ep385.md to ep387.md)

1. (38.147) and (38.247) are the same equation. Both tags stay. The words now stand at (38.147) in 38.3 ("It returns in §38.5 as (38.247)."). No change needed in 38.5.
2. B3-13. 38.2 now paraphrases Haber's first sentence and quotes the second. The proposed lead-in for ep385.md ("§38.2 gave the second sentence of the passage, and here it stands with the first") still fits.

## Items

Line numbers are of the section files. "Passed" means: the text is in "For the other two".

### REVIEW-A1.md

- A1 done: ep383.md:36 (also: the quotient of part 2 is read the same way; CH38-FRAME.md:90).
- A2 done: ep383.md:86. Searched 38.2 and 38.3 for the same slip: none other ($RT\ln c_i$ in 38.2 part 4 is correct for the free energy of a gas).
- A3 done, merged with B1-N13: ep383.md:376, 408.
- A4 done: ep384.md:129 (item 3), 123. The pairs counterexample gives $2.5R$, asserted in ep384_oscillator.py.
- A5 done: ep384.md:115, 121. The proof says "between two positive constants times $|z|^2$", since the derivative under the integral needs the upper bound too.
- A6 done: ep381.md:170-180 ($t$ in (38.4)); also $\Delta\gamma/\Delta t$ (line 204) and Weber's $T_0$ now $t_0$ (line 224). Quotations keep their letters. Symbol row passed.
- A7 passed (END-MATTER.md).
- B1 done, in other words: ep381.md:82. The proposed "within 0.001" is not true for the two-decimal line 32,41 (115.44/3.562 = 32.4088). The text says "within one unit of the last printed decimal"; the column of $C_{0-t}$ "at most 0.0001".
- B2 done: ep381.md:130, 150. The factor of about five needs the last value at 257.0°, and the text says so.
- B3 done: ep381.md:246.
- B4 done: ep382.md:315.
- B5 done: ep382.md:218.
- B6 done for 38.2 (ep382.md:136 and the exercise block, 396); Solution 38.2(c) passed.
- B7 done: ep383.md:293.
- B8 passed (symbol table); done in the comment block of ep383.md:462.
- B9 done: ep384.md:123.
- B10 done: ep384.md:27.
- B11 done: ep384.md:177.
- B12, B13, B14 passed.
- B15 done, by deletion (the next sentences state the same count; the proposal would repeat them): ep383.md:394.

### REVIEW-B1.md (page images opened again for N1, N3, N4, N7-N11, N14, N15, N17)

- N1 done: ep381.md:58.
- N2 done: ep381.md:188.
- N3 done, merged with A1-A6: ep381.md:180.
- N4 done: ep381.md:22.
- N5, N6 passed (captions).
- N7 done: ep382.md:130, note 382-7.
- N8 done: ep382.md:112, note 382-4.
- N9 done: ep382.md:206.
- N10 done: note 382-12 (ep382.md:360).
- N11 done: ep382.md:333.
- N12 done: ep382.md:339.
- N13 done: ep383.md:376.
- N14 done: CH38-FRAME.md:59. The quotation has the form on the page, "des neuen Wärmesatzes"; "the prints read for this chapter".
- N15 done, placed at the value 1,5 of p. 12: ep382.md:238.
- N16 done: note 382-23 (ep382.md:371).
- N17 done: ep382.md:202.

### REVIEW-B2.md (38.4; page images of pp. 185, 188, 189 opened again)

- B1 done, merged with N24: ep384.md:224.
- N1 done: ep384.md:43 ($n$ is now defined at its first use).
- N2 done: ep384.md:232.
- N3 done: ep384.md:248. The second sentence follows Haber 1908, p. 202, footnote ("privately", "high pressures").
- N24 done: ep384.md:224. The spelling "Roscoe" rests on the reviewer's web search summaries; no page was opened for it (main session to decide).
- B2, N4-N23: not mine (38.5, 38.6).

### REVIEW-B3.md

- 12: passed (caption of Fig. 38.17).
- 13: not mine (the words go in ep385.md); passed to ch38-fix-2 with a note.
- 1-11: not mine (38.5, 38.7 to 38.9, their captions). Nothing else touches the head or 38.1 to 38.4.

### Decisions of the main session

- (38.147)/(38.247): both tags stay; the words stand at ep383.md:349.
- Short form of the theorem of 38.4: the head (CH38-FRAME.md:15; no review asked for it) now states the premise, a sum of squares, six for each atom; ep389.md:108 passed.

### Checks

ep381_diamond.py, ep382_constant.py, ep383_gases.py, ep384_oscillator.py (new assertions in each) and tag_check.py: PASS.
