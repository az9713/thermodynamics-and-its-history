# Chapter 37: rules for the writers

Read first, in this order: `CH37-PLAN.md` (your section, and sections 3, 6 to 13), `ch37/CH37-FRAME.md` (symbols and fixed tags), then your report in `EVIDENCE.md` PART 42. REPORT 42.1 (Einstein, Sutherland, Smoluchowski) serves 37.1 to 37.5 and 37.9. REPORT 42.2 (Perrin) serves 37.6, 37.7, 37.9 and 37.10. REPORT 42.3 (counts) serves 37.8 and 37.10. REPORT 42.4 (lives) has the sheets, the letters and the images. The ledger entries are L37-E, P, C, V in `LEDGER.md`. Read the displays of finished chapters that the frame lists before you cite them.

The scans are in `~/AppData/Local/Temp/claude/s/ch37/` (folders einstein, perrin, counts, lives). They are temporary files; if one is gone, open the page at the link of the report. Page rules: *Annalen* 17, leaf = p − 377; 19, leaf = p − 207; 21, leaf = p − 605; 34, leaf = p − 373; Perrin's memoir, view = p + 6; Rutherford and Geiger, leaf = p + 10; *Physical Review* 32, leaf = p − 347. `code/ch37/plan_numbers.py` holds the numbers of the plan and checks the three flows; the scripts in `code/ch37/step6-checks/` hold those of the reports.

Do not edit the reports in `.ignore/step6/ch37/`; the copy script then refuses to run. Do not use folders `parts-*` there. Do not run `code/ch35/step6-checks/gibbs/assemble_and_check.py`; it writes a file of Chapter 35. The briefs in PART 42 were written before the research; the reports and the plan are right. The introduction of PART 42 lists old rows with errors.

## Form

- About 5,000 words a section where the content supports it; the plan (section 4) gives the expected lengths. No text for length alone.
- File `ch37/ep37k.md` (the last is `ch37/ep3710.md`). Heading `## 37.k Place, date. Title` (no full stop after the number), then `### Situation`, `### Work`, `### Consequence`, `### Notes` with ids `[^37k-n]`.
- Tags only from your own range, **in reading order**. Seven tags are fixed in the frame: (37.1), (37.2), (37.61), (37.121), (37.122), (37.181), (37.182). They are the first one or two numbered displays of their sections. Number every other display after them as it comes.
- To cite a display of another section of this chapter that is not fixed, write the section and the content ("the mean strain in §37.3"), with no number. Displays of finished chapters are cited by number.
- An equation number of a print goes with its page: "Millikan's (9), p. 378".
- One script for each section, `code/ch37/ep37k_name.py`, with the name in the plan. It computes every number of the text and ends with `PASS`.
- Give the original argument, name its gap, then give the modern proof and label it as modern. If this book closes a gap, say "this book's step".
- A measured finding has four items: the measurement equation, the data, the inference, the uncertainty. If the print gives no uncertainty, say so.
- Do not prove again what finished chapters have proved (plan, section 3).
- Each section begins at a dated act and ends at one, with the question that the next section takes up.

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

## Traps of this chapter

- **Letters.** Einstein's $k$ is the viscosity and $P$ the radius. This book's $k$ is $R/N_A$. Smoluchowski's $R$ is a radius. $N$ is per gram-molecule in Einstein, Perrin and Millikan, per cubic centimeter in Sutherland and Smoluchowski, and a rate in Rutherford and Geiger's second paper. Their $P$ is a number of atoms. $D$ has three meanings in Einstein's prints. Use the frame.
- **Units of Perrin.** $70{,}5\cdot10^{22}$ is $7.05\cdot10^{23}$. Do not mix the two forms in one table column. "µ" is a micron. Radius, not diameter: 0,212.
- **May and December 1905.** In May: "possible", "no judgement". In December: Brownian motion by name, after Siedentopf. Siedentopf "teilte mir ... mit": no letter is named, and the date lies between the print of the May paper and December 1905.
- **Sutherland.** Listed for 12 January 1904; imprint 1905, month not known; *Phil. Mag.* June 1905, signed March. No priority in either direction. Presence at Dunedin is not shown. In the report $N$ is per cubic centimeter and no number per gram-molecule stands in the formula. Neither text solves for the number.
- **Three numbers of the thesis.** 2,1 (April 1905), 4,15 (January 1906), 6,56 (January 1911), all times $10^{23}$. 6,56 is 4,15 times $\sqrt{2.5}$: no new data.
- **The error.** Factor 1 in both printings of the thesis text. Found by Hopf between 27 December 1910 and 12 January 1911. Which derivative was wrong is an inference; label it. Hopf and Einstein met at Salzburg in 1909, not at Innsbruck (secondary). "Assistant" is not in the prints; the letter says "a friend of mine" (secondary). The print has "Bacelin".
- **Bancelin's start.** Two accounts: Einstein 1911 (at Perrin's prompting) and Perrin 1913 (Bancelin wished to verify). Do not join Einstein's proposal of 1909 to Bancelin's work.
- **Smoluchowski's factor.** Smoluchowski over Einstein: 64/27 for $D$ and for the mean square, $\sqrt{64/27}=1.54$ for the displacement. The print has the inverse, $\sqrt{27/64}$, for the displacement. Say each time which quantity stands over which.
- **Mean square.** $\langle x^2\rangle$ along one line, $2\langle x^2\rangle$ in the plane, $3\langle x^2\rangle$ in space. Perrin's $\xi^2$ is the first; Smoluchowski's $\Lambda^2$ is the third.
- **The height law.** In a paper signed in December 1905 and printed in 1906 (p. 376), before the counts. Perrin: "J'ai su depuis" concerns this law only. The note of May 1908 names Einstein and Langevin for the equal share.
- **Perrin's sequence.** 67; 57 (first emulsion corrected), 60, 54 (two others); 71; 70,5; in 1911 68,3 and 68,8. 70,5 is one series, no mean, no stated uncertainty.
- **Printed values that do not follow.** Memoir pp. 77, 78, 80, 90, 91, 94 and 107; the note of September 1908 has 40 µ for 30. Give both numbers; do not guess a cause.
- **64, 70, 68,7.** November 1908 prints 64. The joint note of September 1909 has 70. The memoir, p. 78, has 70 as plain mean and 68,7 weighted.
- **Tests before Chaudesaigues.** Svedberg 1906 to 1907, taken by Svedberg as a confirmation and rejected by Perrin; V. Henri, May and July 1908, unfavorable. Chaudesaigues made the first test in Perrin's laboratory.
- **"Bruxelles (1910)".** Perrin's note of 1 May 1911 has these words. It is not the council of autumn 1911. Do not explain which congress it is.
- **Rutherford and Geiger.** Measured: 9,3. Inferred: two units, so 4,65. The factor 2 leans on Boltwood's 4,1 and on a supposed evaporation. They cite Planck and not Perrin. The paper has no numerical test of the law of chance.
- **Millikan 1911.** 4,891 is 1.8 percent too **high**. Do not use the usual story of a low value. 25 of 33 drops carry the value; three more drops were excluded and are named. The viscosity is a choice among values of others. The paper names neither Planck nor Perrin.
- **"Accidentelles".** Perrin's word of 1 May 1911 for the agreement of other methods near 4,8. The modern value is 4.803. Report it without triumph over either side.
- **Ostwald.** November 1908, before Perrin's memoir. Thomson's ions stand first, Brownian motion with Perrin second. The English text is a translation of 1912.
- **Letters.** Einstein to Perrin, Hopf and Smoluchowski: secondary, in English. Quote the English of the quoting paper and say so. The draft of 24 January 1909 was perhaps not sent.
- **Friction and random force.** The modern derivation in 37.4 is later than the papers of 1905 and 1906. Do not give content of Langevin's paper of 1908; nobody here read it.
- **Other chapters.** No specific heats (Chapter 38). No Brussels report, no meeting of Einstein and Perrin (Chapter 39). One sentence on radiation in 37.4 (Chapter 36).
- **No motive** for any person, except in the words of a document.
- **Not opened is not missing.** For a source that nobody here read, write nothing about its content.

## Images

Rules in `PIPELINE.md` W1b; candidates in the plan, section 8. No Gallica files, no US-only status, no CC licences. Give for each: file page, maker, date, licence as stated, size, and one sentence on what the reader must see.

## Before you report

Run your script. Check that your tags rise in reading order. Search your text for the words of rules 5 and 12. Check each note against its page. Save after each part. Report what is not done.
