# Assembly of Chapter 25

The completed manuscript source has eight sections, 50 tagged equations and 56 notes. The first assembly had 1,105 lines and about 21,000 whitespace-separated tokens including the tables, source notes and worked problems. The reader chapter is `chapter25.md`. Its frame supplies the introductory text. `END-MATTER.md` supplies the local symbols, unresolved-source record, and eight problems with solutions.

`code/ch25/assemble.py` removes each internal Notes heading, pools its definitions, and joins the eight proven-order sections with the head and end matter. It creates the chapter if absent or checks an identical rerun. Use `--preview` with a new file to compare versions. Figures, link corrections and review repairs belong to `chapter25.md` and its HTML rendering after assembly.

## Substantive findings added during writing

- The April 1862 additions attest a personal relation between de Chancourtois and Deville. The exchange and October receipt notice are sourced in the section. The separately printed plate and the journal text are different objects.
- Newlands's 1865 rank 38 cell appears as “Bd” in the consulted scan; his 1866 table has Cd. Neither reading changes the ordinal comparison. The criteria for matching chemical families are explicit because they do not follow from the numbered grid.
- The 1895 reprint supports the German table as printed and the two predictions near 68 and 72. A numerical linear interpolation across both vacant positions can reproduce both rounded values, with different estimates from the vertical comparisons. The paper did not print this simultaneous system of equations.
- Lecoq's 5.956 density is for the same combined gallium after further treatment and at a different temperature. Section 25.6 preserves this distinction and the reported early reference-water temperature.
- Direct examination of Nilson p. 647 reads 11 March 1879, upgrading the uncertain OCR in the first report. The writer transcribed the six oxide/sulfate conversions on p. 646 and Cleve's two pairs on p. 420. The mixture reconstruction gives about 13.20% scandia and leaves a difference from Cleve's rough “seven to eight” description.
- Winkler p. 203 prints an inconsistent first weighing row. The first pair implies 71.3327% chlorine, where the percentage column says 66.177%. The other three pairs average 72.3271 for inferred atomic weight. The paper's stated 72.32 is reproduced from its published weight column, and the unobserved cause of the first-row discrepancy stays open.

## Verification at assembly

`assemble.py`, `xref_check.py`, `symbol_scan.py`, `problems.py`, `units.py` and the eight section checkers run successfully. The proofs and evidence still receive the two independent review passes after the figure and HTML stage. Read the chapter's “Not found” section with any historical conclusion based on only a reprint, machine text, a later account or incomplete laboratory records.
