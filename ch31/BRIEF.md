# Chapter 31: rules for the writers

Read first, in this order: `CH31-PLAN.md` (your section, and sections 4 to 9), `ch31/CH31-FRAME.md` (symbols and fixed tags), then your report in `EVIDENCE.md` Part 35. REPORT 35.1 (planck) serves 31.1, 31.2, 31.5, 31.8. REPORT 35.2 (recurrence) serves 31.3, 31.6, 31.7, 31.8. REPORT 35.3 (gastheory) serves 31.4, 31.8 and the end of 31.2. REPORT 35.4 (lives) has the lives, Lübeck, the ties and the images. Read the end of `ch28/ep288.md` for the tone and the join, and the end of `ch30/ep308.md` for the hand-over to 31.1. The ledger entries are L31-P, R, G, V in `LEDGER.md`.

The scans are in `~/AppData/Local/Temp/claude/s/ch31/` (folders planck, recurrence, gastheory, lives). They are temporary files; if one is gone, open the page at the link of the report. The check scripts in `code/ch31/step6-checks/` hold the numbers.

**Warning.** `gastheory/assemble.py` in that folder writes a report again from its parts. Do not run it. Do not edit the reports; the copy script then refuses to run.

`BRIEF-common.md` in Part 35 was written before the research. Two of its lines are out of date; the introduction of Part 35 says which.

## Form

- About 5,000 words an episode where the content supports it. No text for length alone.
- File `ch31/ep31k.md`. Heading `## 31.k Place, date. Title` (no full stop after the number), then `### Situation`, `### Work`, `### Consequence`, `### Notes` with ids `[^31k-n]`.
- Tags only from your own range. Use the fixed tags of the frame for the shared results.
- One script for each episode, `code/ch31/ep31k_name.py`, with the name in the plan. It computes every number of the text and ends with `PASS`.
- Give the original argument, name its gap, then give the modern proof and label it as modern. If this book closes a gap, say "this book's step".
- Each episode begins at a dated act and ends at one, with the question that the next section takes up.

## Rules from the Chapter 29 reviews

1. **Premises.** State every premise of a proof before the step that uses it, also the ones that look evident: a bounded region, a positive volume, a conserved measure, a positive density, a finite integral, independence. Say "sufficient" where a condition is not shown to be necessary.
2. **Limits.** For "becomes as large as one likes", "is always" and "cannot", test an example against the sentence in your script.
3. **Alternatives.** Before you write that a result excludes another view, state what the other view assumes. Show which premise fails.
4. **Names.** No name, forename, title or office without a source. Use the form that the source prints. *Nature* prints "Schuetz"; the book writes Schütz outside quotations.
5. **Absolute words.** No "first", "never", "none", "only", "all" for a historical fact without proof. Write "the earliest printing found" or "not found in the pages read".
6. **Ties.** A citation is not a meeting. Do not deny a tie because one report did not find it; look in `LIVES.md` and in the other reports.
7. **Quotations.** Word for word, in the original language, with page and link, then the English with "this book's translation". Keep the spelling of the print. If the access is OCR, look at the image before you quote; if you cannot, paraphrase and say so in the note.
8. **Notes.** Each quotation and each number from a source has a note in its paragraph. The note must support the sentence that carries it. Mark the type D, R or H.
9. **Printed numbers.** Give a number as printed. If it does not recompute, state the recomputed value and the difference, and say whether it is a misprint, a rounding or an error of the author, or that the page does not decide.
10. **Whose number.** Say who computed. A value that the source does not print is called this book's.
11. **Measured findings.** This chapter has no measurement of its own. If you use a measured value, give the equation that turns the reading into the quantity, the data, the inference and the uncertainty, or cite the chapter that does.
12. **Later knowledge.** Label it as later, with one sentence and no proof, except where the plan gives a general form. Print a later name and year only if a source was opened (plan, section 7, point 7).
13. **Reader text.** No file names, ledger ids, script names or script results. No words of our work process: frame, agent, ledger, evidence file, OCR, IMG, and "report", "brief" or "step" when they mean our files or stages. For machine-read pages write "read in the machine text of the scan" in the note.
14. **Spelling.** US spelling in the book's own text and in its translations (vapor, center, molecule). Keep the original spelling in quotations and titles (Molecül, Moleküle, Theil).
15. **Filler.** Delete a sentence that states only that something is clear, plain or important. Replace an impression with the two numbers.
16. **Pronouns.** Prefer the name or "the paper". Use a pronoun for a person only as the source does.

## Traps of this chapter

- **Three kinds of sentence.** A principle from an axiom of experience, a theorem on the equation for $f$, and a theorem on mechanical motion. Say for each result which kind it is. A theorem on the equation is not a theorem on $N$ spheres.
- **Recurrence.** Theorem I of 1890 speaks of some trajectories. The corollary gives probability zero for the exceptions. Neither gives a time. The nested step needs the repair with closed balls; mark it as this book's.
- **"Höchst wahrscheinlich"** (Gastheorie I, p. 21) is said of the passage from order to disorder. The persistence of disorder is an assumption (p. 23).
- **"Extremely improbable, but never absolutely impossible"** is about dice.
- **Condition A, assumption A** and the "Annahme A" of Gastheorie II, p. 263, are three different statements. Do not use the third name in the text.
- **The letters.** $H$ is Boltzmann's quantity, and the Hamiltonian is $\mathcal H$. Poincaré's $S$ and $H$, Planck's $\vartheta$ and $R/m$, Boltzmann's $n$, $\gamma$, $N$ have other meanings in the sources. Boltzmann's $l$ is the natural logarithm. In his geometry of 1896 $\vartheta$ is an angle; Planck's $\vartheta$ is a temperature.
- **Sign.** The $H$ of the paper of 1898 rises. The $H$ of this chapter falls.
- **Trillion** is $10^{18}$. The long numbers of 1896 are counts of digits, not of seconds: $N/b$ has about $9.2\cdot10^{18}$ digits, a value of this book.
- **Printed slips.** Ann. 30, pp. 570 and 578: $\vartheta$ for $1/\vartheta$, corrected by Planck in Ann. 31, p. 189, note 1. Gastheorie II, p. 253: "unwahrscheinlich" where the sense needs "wahrscheinlich". Quote neither without the remark.
- **Dates.** Preface, dateline, session, issue and title year are different things. Gastheorie I: preface September 1895, title page 1896. Ann. 57, 72: dated December 1895, volume of 1896. Ann. 60, 392: dated 16 December 1896, volume of 1897. The Bavarian notes: 1894; reprints in the Annalen 1894 and 1895.
- **Reprint.** The Vienna paper of January 1897 was read in the edition of 1909 only. Say so in the note.
- **Recollections.** Planck wrote in 1945, Sommerfeld in 1944, Ostwald in 1927. State the year in the text when the sentence rests on one of them.
- **No motive** for Planck's judgement of gas theory, for Zermelo's paper or for the turn to radiation, except in the words of a document.
- **Not opened is not missing.** For a source that nobody here read, write nothing about its content.

## Images

Rules in `PIPELINE.md` W1b; candidates in the plan, section 6. Give for each: file page, maker, date, licence as stated, size, and one sentence on what the reader must see.

## Before you report

Run your script. Search your text for the words of rules 5 and 13. Check each note against its page. Save after each part. Report what is not done.
