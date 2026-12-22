# Task nernst (chapter 30): diffusion and the concentration cell

Read `BRIEF-common.md` and `BRIEF-paper.md` in this folder first.

Result ids: **E:Nernst:R1, E:Nernst:R2, E:Nernst:R3** (and no other id).

## Outputs
- Report: `~/Downloads/my_history_book/.ignore/step6/ch30/ch30-nernst.md`
- Parts: `~/Downloads/my_history_book/.ignore/step6/ch30/parts-nernst/`
- Scripts: `~/Downloads/my_history_book/code/ch30/step6-checks/nernst/`
- Scratch: `~/AppData/Local/Temp/claude/s/ch30/nernst/`
- Ledger prefix: `L30-N`

## Primary sources (read both whole: 25 + 53 pages)
1. W. Nernst, "Zur Kinetik der in Lösung befindlichen Körper. Erste Abhandlung: Theorie der Diffusion" (confirm the exact title), Z. phys. Chem. 2 (1888) 613–637, dated Leipzig, July 1888. https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2 ; p. 613 = leafNum 628, p. 637 = leafNum 652 (page_numbers.json; test).
2. W. Nernst, "Die elektromotorische Wirksamkeit der Jonen", Z. phys. Chem. 4 (1889) 129–181, dated Leipzig, May 1889. https://archive.org/details/sim_zeitschrift_physikalische_chemie_1889_4 ; p. 148 = leafNum 161, p. 181 = leafNum 194; p. 129 has no entry in the json (about leaf 142: find it).
3. Inputs, open the pages that Nernst uses: Fick's law and the diffusion measurements that he compares (take the citations from his footnotes); Kohlrausch's ionic mobilities; Hittorf's transport numbers; Helmholtz's theory of the concentration cell (section 9 of the 1889 paper). Not located yet.

## Questions the chapter must answer
- Diffusion: the force from the osmotic pressure gradient, the friction of each ion, the electric field that keeps neutrality; the diffusion coefficient D = 2uvRT/(u+v) in his units; which factor and unit conventions he prints. Recompute every row of his comparison of computed and measured D, with temperatures, and name each measurer.
- The cell: eq. (7) p. 148, E = 0.860·T·ln(P/p)×10⁻⁴ V; what "electrolytische Lösungstension" P is; the liquid junction and the concentration cell (eqs. (3)–(5), (9)–(10), pp. 138–155; step 5 did not check their exact forms). Recompute the numeric test (step 5: 0.0608 V) and every table of section 8 with observed against computed; say who measured.
- Confirm on the pages that no standard potential E° and no activity occur.
- Modern proof: Nernst–Planck flux, zero current, the junction potential for a 1:1 electrolyte with its assumption (constant mobility ratio, local neutrality), and the reversible-work derivation of the cell from the chemical potential (chapter 27 gives electrical work). Valence general case. State where the 1889 result is exact and where approximate.
- What does Nernst say about Arrhenius, Ostwald, van 't Hoff, Planck (class of each)? What does the later Annalen paper of Planck on diffusion potential (1890) add? Only name it, with its bibliographic data if you find them; it is outside the ids.
- Tie to record: thanks in either paper to Ostwald, Arrhenius, Kohlrausch or others (quote).
