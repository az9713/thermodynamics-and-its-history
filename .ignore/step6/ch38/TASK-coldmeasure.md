# TASK-coldmeasure: Nernst's low-temperature measurements and the Nernst-Lindemann formula (E:Nernst:R5 to R8)

Read `BRIEF-common.md`, then `BRIEF-paper.md`, in `~/Downloads/my_history_book/.ignore/step6/ch38/`, before this file.

- Report: `~/Downloads/my_history_book/.ignore/step6/ch38/ch38-coldmeasure.md`
- Parts folder: `~/Downloads/my_history_book/.ignore/step6/ch38/parts-coldmeasure/`
- Script folder: `~/Downloads/my_history_book/code/ch38/step6-checks/coldmeasure/`
- Scratch folder: `~/AppData/Local/Temp/claude/s/ch38/coldmeasure/`
- Ledger prefix: `L38-M01`, `L38-M02`, ...

You own **E:Nernst:R5, R6, R7, R8** (step 5: OCR headings or recollection).

## Questions that the chapter must answer
1. The two calorimeters: the copper vacuum calorimeter of Nernst and Lindemann (mean heats) and the method of Eucken and Nernst with the platinum wire as heater and thermometer (true heats). Measurement equation of each, corrections (heat leak, the change of resistance, C_p - C_v), uncertainty stated.
2. The tables: for the elements that the chapter can use (Pb, Ag, Cu, Al, Zn, diamond, KCl, NaCl at least) each observed atomic heat with T, as printed, from 1910 II, 1911 III and 1911 V and the Annalen paper. Say which value of a substance is repeated between the papers and whether it changed.
3. The fall toward zero and the comparison with Einstein: recompute Table I of V (copper, beta*nu = 240, seen on p. 494: T = 88, 33.4, 23.5) and the others; show where the deviation is larger than the stated uncertainty.
4. The formula (3R/2)[f(beta nu/T) + f(beta nu/2T)] (step 5: recollection): find the first print with the formula, quote it, how nu is chosen (fit, or Lindemann's melting-point formula: record Lindemann 1910 if it is used), the argument offered for it (a half quantum?), and fit it yourself to the copper and diamond data. Label: regularity with no derivation.
5. The link to the heat theorem: where does Nernst say that the vanishing of the specific heats supports the theorem (Annalen 36, Festvortrag, Z. Elektrochem.)? Quote it. State what follows mathematically and what does not (agent's step; the theorem task owns the statement of the theorem).
6. Lindemann's part IV (electrons in metals, p. 316): read it and say in ten lines what it does; it is not a main result.

## Sources
| Paper | Scan | Leaf rule (tested 2026-12-21) |
|---|---|---|
| Nernst, Koref, Lindemann, "Untersuchungen über die spezifische Wärme bei tiefen Temperaturen. I", Sitzungsber. Berlin 1910, 247-261; "Vorgetragen am 17. Februar 1910" | archive.org `sitzungsberichte1910deut` | p. 247 = leaf 289 (seen), leaf = page + 42 |
| Nernst, II, 262-282 | same | p. 262 = leaf 304 (seen) |
| Nernst, III, 306-315 (lecture 23 February 1911; session 9 March) | `sitzungsberichte1911deut` | p. 306 = leaf 336 (seen; the page_numbers file says 334, which is wrong) |
| Lindemann, IV, 316 ff. | same | p. 316 = leaf 346 (seen) |
| Nernst and Lindemann, V, 494 ff.; "Gesammtsitzung vom 27. April 1911. Mittheilung vom 6. April" | same | p. 494 = leaf 542 (seen) |
| Nernst, "Über neuere Probleme der Wärmetheorie", Festvortrag, 26 January 1911, Sitzungsber. 1911, 65 ff. | same | p. 65 = leaf 81 (seen). Read it in full: a public statement of the state of the question before Brussels |
| Nernst, "Der Energieinhalt fester Stoffe", Ann. Phys. (4) 36, 395-439 (1911) | `sim_annalen-der-physik_1911_36_12` | p. 395 = leaf 190 (seen). The paper says that part of the measurements is in the Sitzungsber. of 1910 and speaks of the theorem "more than 5 years" back |
| Nernst, "Zur Theorie der spezifischen Wärme und über die Anwendung der Lehre von den Energiequanten auf physikalisch-chemische Fragen überhaupt", Z. Elektrochem. 17, 265-275; Nernst and Lindemann, "Spezifische Wärme und Quantentheorie", ibid. 817-827 (1911) | not found on archive.org in this search (no vol. 17). Try Exa and Google Books; else REC (Crossref 10.1002/bbpc.19110170704 and .19110171809) | - |
| Eucken, Physikalische Zeitschrift 10, 586 (1909): the method | find (`per_physikalische-zeitschrift_...1909` items on archive.org) | input |

**Read the five communications and the Annalen paper in full.** Recompute each table that the chapter can use; make one data file (CSV) in your script folder with element, T, C, source, page.

## Ties to prove or refute
Nernst with Lindemann, Koref, Eucken, Pollitzer (p. 262 names them) and with Wiener and Lilienfeld (p. 306: liquid hydrogen supplied). Quote the printed thanks and give the class; a citation is not a tie.
