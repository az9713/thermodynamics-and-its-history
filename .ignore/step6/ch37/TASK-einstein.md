# TASK-einstein: Einstein on molecular size and Brownian motion (E:Einstein:R6 to R8)

Read `BRIEF-common.md`, then `BRIEF-paper.md`, in `~/Downloads/my_history_book/.ignore/step6/ch37/`, before this file.

- Report: `~/Downloads/my_history_book/.ignore/step6/ch37/ch37-einstein.md`
- Parts folder: `~/Downloads/my_history_book/.ignore/step6/ch37/parts-einstein/`
- Script folder: `~/Downloads/my_history_book/code/ch37/step6-checks/einstein/`
- Scratch folder: `~/AppData/Local/Temp/claude/s/ch37/einstein/`
- Ledger prefix: `L37-E01`, `L37-E02`, ...

You own **E:Einstein:R6, R7, R8**. The step 5 rows are claims of one agent: test each at the page. R8 was not opened.

## Questions that the chapter must answer
1. Which two equations give N and the radius P of the sugar molecule from viscosity and diffusion, and which assumptions do they need (dilute solution, spheres large against solvent molecules, no slip, Stokes drag, van 't Hoff's law)?
2. Why is the factor 5/2 and not 1? Give the whole hydrodynamic calculation (the flow round one sphere, the dissipation in a large sphere, the averaging over many spheres) with no step left out. Find the wrong derivative on p. 296 of 1906 and show it line by line against the 1911 correction. Check by SymPy that the corrected velocity field solves the Stokes equations and gives 5/2. Note that the averaging step has a known subtlety (a conditionally convergent integral); say what Einstein does, and give a sound modern proof marked "agent's step".
3. How does the displacement law mean(x^2) = 2Dt follow in May 1905? Record the osmotic-pressure argument from the statistical-mechanical integral (pp. 550 to 553 ff.), the diffusion argument, the jump-probability (integral) equation, the assumption of independent time intervals, and the numerical example. Name each gap (the expansion to second order; existence of the time tau).
4. What did Einstein know of the observed Brownian motion in May 1905 (quote of p. 549), and what changes in 1906 (the first page of the 1906 paper, p. 371, already seen: a letter from Siedentopf about Gouy; quote it)?
5. R8: the general theory of 1906 (a parameter alpha), rotation of a sphere, the limit at short times. Derive it.
6. How does Sutherland's result differ (slip term; 4 pi to 6 pi; only the diffusion relation)? How does Smoluchowski's differ (collision argument, factor sqrt(27/64)), and where exactly is his approximation?

## Sources (first printings)
| Paper | Scan | Leaf rule (tested 2026-12-21) |
|---|---|---|
| Einstein, "Über die von der molekularkinetischen Theorie der Wärme geforderte Bewegung von in ruhenden Flüssigkeiten suspendierten Teilchen", Ann. Phys. (4) 17, 549-560 (1905); dated Bern, May 1905, received 11 May | archive.org `sim_annalen-der-physik_1905_17_3` | p. 549 = leaf 172 (seen) |
| Einstein, "Eine neue Bestimmung der Moleküldimensionen", Ann. Phys. (4) 19, 289-306 (1906), with "Nachtrag" pp. 305-306 | `sim_annalen-der-physik_1906_19_2` | p. 289 = leaf 82 (seen); p. 305 = leaf 98 |
| Einstein, "Zur Theorie der Brownschen Bewegung", Ann. Phys. (4) 19, 371-381 (1906) | same item | p. 371 = leaf 164 (seen) |
| Einstein, "Berichtigung zu meiner Arbeit: Eine neue Bestimmung der Moleküldimensionen", Ann. Phys. (4) 34, 591-592 (1911), received 21 January 1911 | `sim_annalen-der-physik_1911_34_3` | p. 591 = leaf 218 (seen) |
| The separate thesis (Bern, K. J. Wyss, 1905) | ETH Research Collection, `https://doi.org/10.3929/ethz-a-000565688` (the DOI answered HTTP 200; the PDF was not opened) | find the PDF; compare its pages and dedication with the Annalen text |
| Sutherland, "A dynamical theory of diffusion for non-electrolytes and the molecular mass of albumin", Phil. Mag. (6) 9, 781-785 (June 1905); signed "Melbourne, March 1905" | `https://zenodo.org/records/1430774/files/article.pdf?download=1` (HTTP 200, PDF of the publisher's pages); also `https://www.damtp.cam.ac.uk/user/gold/pdfs/teaching/old_literature/Sutherland1905.pdf` | PDF, not yet rendered |
| Smoluchowski, "Zur kinetischen Theorie der Brownschen Molekularbewegung und der Suspensionen", Ann. Phys. (4) 21, 756-780 (1906), received 7 September 1906; the print says that it was worked from a paper presented to the Krakow Academy on 9 July 1906 and to appear in the Bulletin international (so the Bull. Int. Crac. is the earlier printing: find it; else REC) | `sim_annalen-der-physik_1906_21_4` | p. 756 = leaf 151 (seen); p. 772 = leaf 167 |

Not found in this search: a free scan of the Dunedin report of 1904 (Sutherland, Report of the Australasian Association for the Advancement of Science, p. 117 ff.); try once, else REC. Online edition of Einstein's papers: `https://einsteinpapers.press.princeton.edu/vol2-doc/` (the site answers; the volume-2 editorial notes are secondary, type H).

## Data and calculations to recheck
- Landolt and Boernstein inputs that Einstein uses (Thovert's diffusion coefficient of sugar, Hosking's viscosity): record the citation as printed; open the table if a scan exists.
- Recompute: p. 305 (P = 9.9e-8 cm, N = 2.1e23), Nachtrag (P = 0.78e-6 mm, N = 4.15e23), 1911 (N = 6.56e23; the volume of 1 g of dissolved sugar 0.98 cm3 against 2.45 cm3). Solve the two equations from the raw data yourself. Test whether 6.56e23 follows from the printed inputs exactly or with rounding.
- 1905 example: particle of 1 micrometre diameter, water, 17 C: recompute the displacement in 1 s and in 1 minute from the printed N and viscosity (step 5 numbers 0.8 and 6 micrometres are recollection).

## Ties to prove or to refute
Einstein with Smoluchowski (letters after 1906: CPAE vol. 5), Sutherland (none expected), Hopf (assistant; correction of 1911), Perrin and Bancelin (the viscosity letter, quoted on p. 591). Report to the lives task by a note in your report; the lives task owns the tie entries, you own the quotes from your papers.
