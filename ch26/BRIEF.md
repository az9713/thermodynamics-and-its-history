# Chapter 26: rules for the writers (rewrite of 2026-12-23)

The first version of this chapter was short. The rewrite brings it to the depth of Chapters 25 and 27 to 39. Section numbers, subjects and order stay.

Read first, in this order: `CH26-PLAN.md`, sections 1 to 10 for the background, then the plan of the rewrite in `CH26-REWRITE-A.md` (26.1 to 26.4 and page rules) or `CH26-REWRITE-B.md` (26.5 to 26.8, overlaps of the whole chapter): the page rules, your section in full, overlaps, symbols, traps, drawings and faults; then `ch26/CH26-FRAME.md` (symbols), your section in `ch26/chapter26.md` (the present reader text), then the rows of the reports that the plan names. The reports are `.ignore/step6/ch26/ch26-equation.md`, `ch26-coexistence.md`, `ch26-mendeleev.md`, `ch26-lives.md`. New reports of the rewrite: `.ignore/step6/ch26/late-waals.md`, `late-andrews.md`, `late-science.md`. Where the plan and a report differ, follow the plan. Defects that the reviews found (`ch26/REVIEW-A.md`, `REVIEW-B.md`, `FIXES.md`) must not return.

The scans are in the temporary folder `claude/s/ch26/`; the plan has the file and the page offset of each source. If a page is gone, open it at the link of the report. If a site refuses a request, or a book is only on loan, do not go around it. No Gallica pictures.

Source work of your section in the plan is yours. Write what you found, with page, link and access (image or machine text), in `.ignore/step6/ch26/late-26k.md`. If you cannot open a source, leave the claim out and say so in your report. Do not edit the reports of others.

**Not permitted as a source:** text from `dwc.knaw.nl` (the site refused a request), also when a search tool shows it; this includes van Delft, *Freezing Physics*, and the scan of the 1880 treatise. Name the gap or use another source. Text from other sites that was read through a search tool may be used for life facts only, as "secondary, read through a search service", never as a word-for-word quotation. A value marked EST in the plan needs a source, or the text calls it an assumed value. A quotation marked MT needs the page image.

## What later chapters cite

- (26.122) and (26.243) keep number, content and symbols: the test $g'(v)=p_0-p$, $g''(v)=-(\partial p/\partial v)_T$ of §26.3, and the vanishing second derivative at the critical point of §26.5. Copy the source from `ch26/chapter26.md`. Put other displays between them with letters, as (26.122a).
- Chapter 27 cites §26.3 for James Thomson's surface, for the stability test and for its premise from the second law; §26.5 for the van der Waals fluid in units of the critical values; §26.7 for the common tangent, the equal areas, the letter $f$ for the free energy, and Maxwell's lecture of 18 February 1875. Chapter 29 cites §26.3 for stability with $F_\xi=0$, $F_{\xi\xi}>0$. Chapter 39 cites §26.4 for volume and attraction, "proved for hard spheres at low density, and not further". Each of these must stay true.
- Chapters 14, 17, 18, 20, 22, 23, 24 and 25 are finished. Cite them by section or number after you look at the number in the file. Chapter 25 is new since the first version of this chapter: check each reference to it.

## Form

- The plan gives the expected length. No text for length alone, and no proof step left out to save length.
- Write `ch26/ep26k.md` new (it replaces the old file). Keep good sentences and all correct numbers of the present text; you are not bound to its order. Heading `## 26.k Date, place. Title` (no full stop after the number), then `### Situation`, `### Work` with numbered `#### 1. Heading`, `### Consequence`, `### Notes` with ids `[^26k-n]`.
- Do not write figure blocks. The images are placed later. You may name a picture's content in the text.
- Tags `\tag{26.n}` only from the range of your section (60 numbers: 26.1 has 1 to 60, 26.2 has 61 to 120, and so on), consecutive in reading order. Number each display that the text uses again.
- To cite a display of another section of this chapter, write the section and the content ("the reaction condition in §26.4"), with no number. Displays of finished chapters are cited by number.
- One script, `code/ch26/ep26k_name.py` (keep the present file name; rewrite the file). It computes every number of the text, writes no file, runs in less than 60 seconds and ends with `PASS`. No absolute path in it.
- Do not touch `code/ch26/chapter_checks.py`, `assemble.py`, `ch26_copy_step6.py`, `check_links.py`, `render_check.py`: later chapters load the first three. Never run `ch26_copy_step6.py`.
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

## Evidence distinctions

- Andrews's 30.92°C comes from three unspecified trial readings on p. 583. His working atmospheres use the air comparator and do not give the modern critical pressure as a separately calibrated measurement. The printed 13.22°C worked example is distinct from Table I's first row.
- Clausius states (3pV/2) on p. 128 and proves the boundary-term statement on pp. 129–130. His p. 126 work differential contains apparent (X,dy) error. State the extra conditions for statistical averaging and the separate surface theorem used to derive the external term.
- Eq. (δ) prints (R(1+alpha t)), with (t) on the Celsius scale and the author's fixed-amount coefficient. Modern (RT) uses absolute temperature and molar normalization. The pressure, attraction correction, effective (b), and physical particle volume are distinct quantities.
- The 1873 thesis p. 52 explicitly restricts the fourfold-volume argument. The dilute pair-exclusion derivation is modern and cannot validate extrapolation. The effective (b) varies across p. 77 fits. Distinguish that table's .012933 from p. 81's .012333 and a typo from a computed residual. The 32.5° and 61 atm comparison is in the model, not a measured pressure result of the Andrews paper.
- Isotherms are drawn with exchanged axes by different authors. A horizontal coexistence line means a pressure-horizontal line in the book's (p)-vertical, (v)-horizontal convention. Compare the curves once in their original orientations. Argue for the pressure criterion with a supporting tangent rather than a real quasistatic traverse of the forbidden branch.
- Andrews's 5 February and 16 April 1874 letters document reading the Dutch paper. Maxwell's “What you told us at Belfast” is a separate November letter with year and month given by the editors, associated with the August BA meeting and with no known exact day. Van der Waals's direct tie to Rijke is in the 1873 preface. Onnes's use of the theory is in Com. 108, with the joint photograph (if used) carrying a date uncertainty unrelated to the independently dated helium experiment.
- Keep the 1874 minutes, 1875 book and 1877 letter distinct. `APV=KM(C+T)` is the later transcript of the 17 September note, whereas `K₀ Aᵢ P V=M(C₀+T)` is a reproduced original fragment from §20 of the 1875 book. `apv=845(273+t)m` is directly checked on 1877 Nature p. 499. Treat normalization by molecular rather than atomic amount with the historical terminology caveat on that last page. The comparison with the 1873 Horstmann case removes any exclusive priority language.

## Traps

The list "Traps" at the end of the plan binds all writers.

## Before you report

Run your script and `python -X utf8 -B code/ch26/tag_check.py`. Search your text for the words of rules 5 and 12. Check each quotation against its page image and each note against its page. Save after each part. Final message, at most 15 lines: word count, tags, notes, what is not done, what another section must know.
