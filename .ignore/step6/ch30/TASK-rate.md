# Task rate (chapter 30): the rate formula of 1889, and Planck 1887 on dilute solutions

Read `BRIEF-common.md` and `BRIEF-paper.md` in this folder first.

Result ids: **E:Arrhenius:R5, E:Arrhenius:R6, E:Planck:R2** (and no other id).

## Outputs
- Report: `~/Downloads/my_history_book/.ignore/step6/ch30/ch30-rate.md`
- Parts: `~/Downloads/my_history_book/.ignore/step6/ch30/parts-rate/`
- Scripts: `~/Downloads/my_history_book/code/ch30/step6-checks/rate/`
- Scratch: `~/AppData/Local/Temp/claude/s/ch30/rate/`
- Ledger prefix: `L30-R`

## Part A. Arrhenius 1889 (R5, R6)
S. Arrhenius, "Über die Reaktionsgeschwindigkeit bei der Inversion von Rohrzucker durch Säuren", Z. phys. Chem. 4 (1889) 226–248. Scan: https://archive.org/details/sim_zeitschrift_physikalische_chemie_1889_4 ; p. 226 = leafNum 239, p. 248 = leafNum 261 (page_numbers.json; test). Read all 23 pages.
- Formula (1), p. 227: ρ(t1) = ρ(t0)·exp[A(T1 − T0)/(T0·T1)]. Recompute all data sets (step 5 counts 8; count them): observed, computed, residual, your own least-squares A for each. Name who measured each set, with the citation as printed: Hood (Phil. Mag. (5) 20, 1885, claim), Warder (Berl. Ber. 14, 1365, 1881, claim), Urech, Spohr, van 't Hoff (Études 1884 pp. 112–114, https://archive.org/details/etudesdedynamiqu00hoff , already in chapter 29: use `.ignore/step6/ch29/ch29-dynamics.md`).
- Open Hood's paper and confirm his data (he is a supporting person of the chapter). Not located: the archive.org queries `identifier:sim_philosophical-magazine_1885*` and title "philosophical magazine" + year 1885 + volume 20 gave 0 hits; step 5 used ids of the form `londonedinburghd05lond` for series 4, so try `identifier:londonedinburgh*` and check the volume on the title leaf; else Exa. Record what Hood proposed (his own formula for the temperature dependence) word for word.
- pp. 232–234: "active" cane sugar in equilibrium with inactive. Reproduce the argument, state the hypothesis, show why A = half the heat of conversion in units of R ≈ 2; what he says about B and about van 't Hoff (chapter 29 §29.4 already used p. 231: do not duplicate its proof).
- Modern: what exp(−E/RT) does and does not follow from; a two-state pre-equilibrium derivation with each assumption; an example where ln k is not linear in 1/T. Do not attribute "activation energy" or "Boltzmann factor" to the paper unless it prints them.

## Part B. Planck 1887 (E:Planck:R2)
1. M. Planck, "Über die molekulare Konstitution verdünnter Lösungen", Z. phys. Chem. 1 (1887) 577–582; https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1 ; p. 577 = leafNum 582, p. 582 = leafNum 587. Confirm first and last page on the image. Read whole.
2. M. Planck, "Ueber das Princip der Vermehrung der Entropie" (Annalen der Physik und Chemie, 1887). You own the **Zweite Abhandlung** (vol. 31, pp. 189–203, dissociation) and the **Dritte** (vol. 32, pp. 462–503) as far as they treat dilute solutions: read both whole. Scans (metadata and page_numbers.json opened): https://archive.org/details/sim_annalen-der-physik_1887_31_6 (p. 189 = leafNum 44, p. 203 = leafNum 58); https://archive.org/details/sim_annalen-der-physik_1887_32_11 (p. 462 = leafNum 125, p. 503 = leafNum 166). The **Erste Abhandlung** (vol. 30, pp. 562–582) belongs to chapter 31 (id E:Planck:R1); read in it only what parts 2 and 3 take from it, and cite it. The chapter entry says "NO: Planck 1887": you close that.
- Questions: the dates (dateline, receipt, issue) against Arrhenius's paper; does Planck conclude that molecules of dissolved salts are split, in which words, with which data (Raoult)? Does he name ions, charge, Arrhenius, van 't Hoff? Is the step 5 statement "independent of Arrhenius" supported? Derive his conditions of equilibrium and freezing lowering from the entropy principle, each step, with his assumptions; check against the modern chemical-potential derivation.
- Tie: any letter or reply between Planck, Arrhenius, Ostwald on this, in print (report to the lives task).
