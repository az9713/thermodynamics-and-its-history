# Task `einstein` of chapter 35 (read BRIEF-common.md and BRIEF-paper.md first, in this folder)

Report: `~/Downloads/my_history_book/.ignore/step6/ch35/ch35-einstein.md`
Parts: `~/Downloads/my_history_book/.ignore/step6/ch35/parts-einstein/`
Scripts: `~/Downloads/my_history_book/code/ch35/step6-checks/einstein/`
Scratch: `~/AppData/Local/Temp/claude/s/ch35/einstein/`
Ledger prefix: `L35-E` (`### L35-E01`, ...)
Result ids that you own: E:Einstein:R1, E:Einstein:R2

## Step 5 rows to test (copied word for word; each label is a claim of one agent)

Labels of step 5: [S] seen on the page image; [S-ocr] machine text only; [C] catalogue record; [R] recollection. **Each [R] and [S-ocr] item in these rows is a named job: verify it on the image or write "not found".**

- **E:Einstein:R1** (EVIDENCE.md line 2167): R1 | from P1, P2 | Statistical mechanics from the equations of motion: canonical distribution; equipartition; temperature and entropy as mechanical quantities; the second law as a statement about probable distributions | derivation | Einstein did not know Gibbs's book of 1902 (`[R]`). Overlap with Boltzmann and Gibbs is an attribution matter for the group of those persons | `[R]`
- **E:Einstein:R2** (EVIDENCE.md line 2169): R2 | from P3 | The constant κ of the theory is universal: κ = R/2N; numeric value κ = 6.5 × 10⁻¹⁷ (`[S]`, p. 359, with O. E. Meyer's N = 6.4 × 10²³). Energy fluctuation of a system in a heat bath: mean(ε²) = 2κT²·dE/dT. Applied to radiation in a cavity: the wavelength of maximum energy must be of the order 0.42/T cm, against the measured 0.293/T | derivation | The radiation argument is an order-of-magnitude argument | `[S]` for κ; `[S-ocr]` for the terms "Energieschwankung"; formula and the two numbers `[R]`

### The publications that the P numbers name

- **E:Einstein P1** (EVIDENCE.md line 2139): P1 | 1902 | Kinetische Theorie des Wärmegleichgewichtes und des zweiten Hauptsatzes der Thermodynamik | Annalen der Physik (4) 9, 417–433 | no scan opened | title `[S-ocr]` ADP-TOC-9; pages `[C]` Crossref 10.1002/andp.19023141007
- **E:Einstein P2** (EVIDENCE.md line 2141): P2 | 1903 | Eine Theorie der Grundlagen der Thermodynamik | Annalen der Physik (4) 11, 170–187 | no scan opened | title `[S-ocr]` ADP-TOC-11; pages `[C]` Crossref 10.1002/andp.19033160510
- **E:Einstein P3** (EVIDENCE.md line 2143): P3 | 1904 (dated Bern, 27 March 1904; received 29 March 1904) | Zur allgemeinen molekularen Theorie der Wärme | Annalen der Physik (4) 14, 354–362 | https://archive.org/details/sim_annalen-der-physik_1904_14_2 | `[S]`; pages `[C]` Crossref 10.1002/andp.19043190707

## Persons

Einstein; Boltzmann as input; P. Hertz, P. and T. Ehrenfest as later comment.

## Sources (checked links)

1. **Einstein 1902**, "Kinetische Theorie des Wärmegleichgewichtes und des zweiten Hauptsatzes der Thermodynamik", Ann. d. Phys. (4) 9, pp. 417 to 433: `sim_annalen-der-physik_1902_9_2`, p. 417 = n172 (IMG). Never opened before.
2. **Einstein 1903**, "Eine Theorie der Grundlagen der Thermodynamik", Ann. (4) 11, pp. 170 to 187: `sim_annalen-der-physik_1903_11_1`, p. 170 = n177 (IMG). Never opened before.
3. **Einstein 1904**, "Zur allgemeinen molekularen Theorie der Wärme", Ann. (4) 14, pp. 354 to 362: `sim_annalen-der-physik_1904_14_2`, p. 354 = n149 (IMG).
4. **Einstein 1911**, "Bemerkungen zu den P. Hertzschen Arbeiten", Ann. (4) 34, pp. 175 to 176: `sim_annalen-der-physik_1911_34_1`, p. 175 = n186 (IMG). The usual statement that Einstein did not know Gibbs's book in 1902 (step 5 [R]) is tested here. The machine text of the scan (image n187, p. 176) has: "Wenn mir das Gibbssche Buch damals bekannt gewesen wäre, hätte ich jene Arbeiten überhaupt nicht publiziert" (OCR, found while this brief was written): compare it with the image, quote the whole passage, and label it type R (1910 or 1911, about 1902 to 1903).
5. **Paul Hertz 1910**, "Ueber die mechanischen Grundlagen der Thermodynamik", Ann. (4) 33, pp. 225 to 274 and 537 to 552 (REC: DOI 10.1002/andp.19103381202 and .19103381305; volume 33 issues are `sim_annalen-der-physik_1910_33_12` and following: locate): only the places that Einstein answers.
6. **P. and T. Ehrenfest 1911**, "Begriffliche Grundlagen der statistischen Auffassung in der Mechanik", Encyklopädie der mathematischen Wissenschaften IV 2, ii, art. 32: in `p4encyklopdieder04akaduoft` (OCR finds the article; find the image index): only the sections on Gibbs (and on ensembles): their critique of chapter XII.

## Questions

1. The full chain of 1902 and 1903: assumptions (the state equations, the integrals of motion, the role of the "only integral" hypothesis, the time averages against ensembles), the canonical law, temperature, equipartition, entropy, the second law. Name each gap. Note where 1903 replaces 1902 and why (quote).
2. R2: kappa = R/2N = 6.5e-17 on p. 359 (check with R and N used); the derivation of mean square energy fluctuation = 2 kappa T^2 dE/dT; step 5 has the formula and the two radiation numbers 0.42/T and 0.293/T as [R]: verify on pp. 361 to 362 and recompute both.
3. Modern proof route: for the canonical ensemble var(E) = k T^2 C; assumptions.
4. Compare with Gibbs chapter VII: is the energy fluctuation formula the same? (The other agent gives Gibbs's formula; you derive the relation between the two.)
5. The Ehrenfests' critique: state it with page; which of Gibbs's and Einstein's steps does it hit?
