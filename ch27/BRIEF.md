# Chapter 27: rules for the writers (rewrite of 2026-12-22)

The first version of this chapter was short. The rewrite brings it to the depth of Chapters 28 to 39. Section numbers, subjects and order stay.

Read first, in this order: `CH27-PLAN.md`, last part "Rewrite of 2026-12-22": the page rules, your section in full, then overlaps, symbols, traps, source work and faults; then `ch27/CH27-FRAME.md` (symbols), your section in `ch27/chapter27.md` (the present reader text), then the rows of the reports that the plan names. The reports are `.ignore/step6/ch27/ch27-surfaces.md`, `ch27-equilibrium.md`, `ch27-mixing.md`, `ch27-lives.md`. Where the plan and a report differ, follow the plan. Defects that the reviews found (`ch27/REVIEW-A.md`, `REVIEW-B.md`, `FIXES.md`) must not return.

The scans are in `~/AppData/Local/Temp/claude/s/ch27/`; the plan has the file and the page offset of each source. If a page is gone, open it at the link of the report. If a site refuses a request, or a book is only on loan, do not go around it. No Gallica pictures.

Source work of your section in the plan is yours. Write what you found, with page, link and access (image or machine text), in `.ignore/step6/ch27/late-27k.md`. If you cannot open a source, leave the claim out and say so in your report. Do not edit the four reports.

## Eight frozen displays

Chapters 29, 35 and 38 cite these numbers: (27.242) dF, dH, dG; (27.244) the four forms of the chemical potential; (27.245) F, H, G through the sum of mu m; (27.254) the inequality at fixed T and p; (27.361) Gibbs's entropy of the mixture; (27.363) the entropy of mixing; (27.423) Helmholtz's dF and U; (27.424) the ratio of reversible heat to electrical work. Keep number, content and symbols. Put other displays between them with letters, as (27.242a). The plan has the full list of tags for 27.5, 27.7 and 27.8. Chapter 29 also cites this chapter for the condition $\sum_j\nu_j\mu_j=0$ (proof in 27.4) and for the Gibbs–Helmholtz relation (27.5).

## Form

- The plan gives the expected length. No text for length alone, and no proof step left out to save length.
- Write `ch27/ep27k.md` new (it replaces the old file). Keep good sentences and all correct numbers of the present text; you are not bound to its order. Heading `## 27.k Date, place. Title` (no full stop after the number), then `### Situation`, `### Work` with numbered `#### 1. Heading`, `### Consequence`, `### Notes` with ids `[^27k-n]`.
- Do not write figure blocks. The images are placed later. You may name a picture's content in the text.
- Tags `\tag{27.n}` only from the range of your section (60 numbers: 27.1 has 1 to 60, 27.2 has 61 to 120, and so on), consecutive in reading order. Number each display that the text uses again.
- To cite a display of another section of this chapter, write the section and the content ("the reaction condition in §27.4"), with no number. Displays of finished chapters are cited by number.
- One script, `code/ch27/ep27k_name.py` (keep the present file name; rewrite the file). It computes every number of the text, writes no file, runs in less than 60 seconds and ends with `PASS`. No absolute path in it.
- Do not touch `code/ch27/check_links.py`, `render_check.py`, `add_figures.py`: later chapters load the first two.
- Give the original argument, name its gap, then the modern proof, labeled as modern. If this book closes a gap, say "this book's step".
- A measured finding has four items: the measurement equation, the data, the inference, the uncertainty. If the print gives no uncertainty, say so.
- Do not prove again what finished chapters have proved.
- Each section begins at a dated act and ends at one, with the question that the next section takes up.
- Wide tables: at most 5 or 6 narrow columns; the page must work at 390 px. Long displays: break with `aligned`.
- Add nothing about your work process to the reader text. Notes for the assembler go into one `<!-- ... -->` comment at the end of the file: symbols used with meaning, one proposed problem with its solution, what you could not verify, and which image belongs before which heading.

## Rules from the earlier reviews

1. **Premises.** State every premise of a proof before the step that uses it, also the ones that look evident: a finite normalization, a positive density, differentiation under the integral, no interaction, independence, no slip. Say "sufficient" where a condition is not shown to be necessary.
2. **Limits.** For "becomes as large as one likes", "is always" and "cannot", test an example against the sentence in your script. Say in which order two limits are taken.
3. **Alternatives.** Before you write that a result excludes another view, state what the other view assumes. Show which premise fails.
4. **Names.** No name, forename, title or office without a source. The prints put "Hr." or "M." before a name; do not turn it into a title.
5. **Absolute words.** No "first", "never", "none", "only", "all" for a historical fact without proof. Write "the earliest printing found" or "not found in the pages read".
6. **Ties.** A citation is not a meeting. A letter is not a visit. Do not deny a tie because one report did not find it; look in `LIVES.md`.
7. **Quotations.** Word for word, in the original language, with page and link, then the English with "this book's translation". Keep the spelling of the print. If the access is OCR, look at the image before you quote; if you cannot, paraphrase and say so in the note.
8. **Notes.** Each quotation and each number from a source has a note in its paragraph. The note must support the sentence that carries it. Mark the type D, R or H. Say "secondary" for a letter that was read in another person's book.
9. **Printed numbers.** Give a number as printed. If it does not recompute, state the recomputed value and the difference, and say whether it is a misprint, a rounding or an error of the author, or that the page does not decide.
10. **Whose number.** Say who computed. A value that the source does not print is called this book's.
11. **Later knowledge.** Label it as later, with one sentence and no proof, except where the plan gives a general form.
12. **Reader text.** No file names, ledger ids, script names or script results. No words of our work process: frame, agent, ledger, evidence file, OCR, IMG, and "report", "brief" or "step" when they mean our files or stages. For machine-read pages write "read in the machine text of the scan" in the note.
13. **Spelling.** US spelling in the book's own text and in its translations (color, center). Keep the original spelling in quotations. German and French prints use a decimal comma: keep it in quotations and for printed values; the book's own numbers have a low point.
14. **Filler.** Delete a sentence that states only that something is clear, plain or important. Replace an impression with the two numbers.
15. **Pronouns.** Prefer the name or "the paper". Use a pronoun for a person only as the source does.

## Evidence decisions

- The geometrical paper cites Andrews and makes a coordinate comparison with James Thomson. Use these as documented uses of work. Maxwell’s November 1874 and July 1875 correspondence supplies person-to-person acts. His Christmas 1876 letter names Gibbs in discussing clay work. Bumstead’s statement that Maxwell sent Gibbs a plaster model “very shortly before his death” is a later report. It leaves both shipping and receipt dates open. The replica in the Peabody record is the 1909 Beach object.
- Gibbs’s letter of 11 December 1891 distinguishes 1873 private copies, dated folios and publication of the collected parts, gives June 1876 and July 1878 publication, and recalls an advance sheet at South Kensington in May 1876. Attribute this timeline to his later report and do not supply exact days where we have only months. The `1874` catalogue date of some scanned copies does not control the chapter.
- Massieu’s October 1869 paper already has both characteristic functions. The November paper develops their use. Gibbs credits Massieu on p. 142. Keep separate credit, mathematical equivalence and any inference of broader influence. On Massieu p. 860 successive cases both print “surchauffées” even though one has linked variables. State the reading and give an explicit reason for the proposed emendation.
- Original Gibbs pp. 142–143 give a printed $m_2$ where a chemical potential belongs in (88) and an extra `=0` in (98). The 1906 reprint corrects both. Cite the versions separately and show why the corrected expressions follow mathematically. The 1906 editorial preface says small print errors were silently corrected. No individual proof-correction record was found for these equations.
- The chapter uses the term chemical potential in the modern notation and quotes the historical symbols in their contexts. The independent increments can have physical composition constraints and cannot all be varied with both signs when a constituent is present only potentially. A phase count is a rank result at regular points. At a rank-deficient point the rank calculation and higher-order geometry need separate treatment.
- Helmholtz’s p. 26 lists the Clark comparison and his own percentages. Planck’s later edition supplies 298 for the calculation. State the sign convention explicitly and use the rounding interval 0.2235–0.2533 only under the stated nearest-digit assumption. The original voltage series and temperature calibration were unavailable.
- Ostwald follows up his invitation with requests for the original articles and later acknowledges corrections. Use the modern edition of the signed letters and the verified *Nature* notice, separately. The 1892 title image and the precise issue day remain unavailable. Do not date the photograph from its publisher credit.

## Traps

The list "Traps" at the end of the plan binds all writers.

## Before you report

Run your script and `python -X utf8 -B code/ch27/tag_check.py`. Search your text for the words of rules 5 and 12. Check each quotation against its page image and each note against its page. Save after each part. Final message, at most 15 lines: word count, tags, notes, what is not done, what another section must know.
