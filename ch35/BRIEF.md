# Chapter 35: rules for the writers

Read first, in this order: `CH35-PLAN.md` (your section, and sections 3, 6 to 12), `ch35/CH35-FRAME.md` (symbols and fixed tags), then your report in `EVIDENCE.md` PART 39. REPORT 39.1 (lives) has the sheets, the ties and the images. REPORT 39.2 (Gibbs) serves 35.1 to 35.6. REPORT 39.3 (Einstein, Hertz, the Ehrenfests) serves 35.7 to 35.9 and the later comment in 35.5. The ledger entries are L35-V, G, E in `LEDGER.md`. Read §28.8 before 35.1, 35.4 and 35.7; §§31.6 to 31.8 before 35.5; §27.7 before 35.6.

The scans are in `~/AppData/Local/Temp/claude/s/ch35/` (folders gibbs, einstein, lives). They are temporary files; if one is gone, open the page at the link of the report. Page p of Gibbs is image n(p+23); preface page n is image n(roman+5). The check scripts in `code/ch35/step6-checks/` hold the numbers.

Do not edit the reports; the copy script then refuses to run. **Do not run `code/ch35/step6-checks/gibbs/assemble_and_check.py`:** it writes the report again from the folder `parts-gibbs` and removes the corrections. Do not use the folders `parts-*` in `.ignore/step6/ch35/`. The briefs in PART 39 were written before the research and can be out of date; the reports and the plan are right.

## Form

- About 5,000 words a section where the content supports it. 35.6 and 35.8 can be shorter. No text for length alone.
- File `ch35/ep35k.md`. Heading `## 35.k Place, date. Title` (no full stop after the number), then `### Situation`, `### Work`, `### Consequence`, `### Notes` with ids `[^35k-n]`.
- Tags only from your own range, **in reading order**. Six tags are fixed in the frame: (35.1), (35.61), (35.121), (35.181), (35.241), (35.361). Each is the first numbered display of its section. Number every other display after it as it comes.
- To cite a display of another section of this chapter that is not fixed, write the section and the content ("the relation of the two indices in §35.6"), with no number. Displays of finished chapters are cited by number. Chapter 34 has no numbers yet: cite it by content.
- Gibbs's own equation numbers go with a page: "Gibbs's (205), p. 72".
- One script for each section, `code/ch35/ep35k_name.py`, with the name in the plan. It computes every number of the text and ends with `PASS`.
- Give the original argument, name its gap, then give the modern proof and label it as modern. If this book closes a gap, say "this book's step".
- Do not prove again what Chapters 24, 27, 28 and 31 have proved (plan, section 3). State it, cite the number, and give what is new.
- Each section begins at a dated act and ends at one, with the question that the next section takes up.

## Rules from the earlier reviews

1. **Premises.** State every premise of a proof before the step that uses it, also the ones that look evident: a finite normalization, a positive density, a conserved measure, differentiation under the integral, no energy of interaction, independence. Say "sufficient" where a condition is not shown to be necessary.
2. **Limits.** For "becomes as large as one likes", "is always" and "cannot", test an example against the sentence in your script. Say in which order two limits are taken.
3. **Alternatives.** Before you write that a result excludes another view, state what the other view assumes. Show which premise fails.
4. **Names.** No name, forename, title or office without a source. The prints put "Hr." before a name; do not turn it into a title.
5. **Absolute words.** No "first", "never", "none", "only", "all" for a historical fact without proof. Write "the earliest printing found" or "not found in the pages read".
6. **Ties.** A citation is not a meeting. Do not deny a tie because one report did not find it; look in `LIVES.md`.
7. **Quotations.** Word for word, in the original language, with page and link, then the English with "this book's translation". Keep the spelling of the print. If the access is OCR, look at the image before you quote; if you cannot, paraphrase and say so in the note.
8. **Notes.** Each quotation and each number from a source has a note in its paragraph. The note must support the sentence that carries it. Mark the type D, R or H. Say "secondary" for a letter that was read in another person's book.
9. **Printed numbers.** Give a number as printed. If it does not recompute, state the recomputed value and the difference, and say whether it is a misprint, a rounding or an error of the author, or that the page does not decide.
10. **Whose number.** Say who computed. A value that the source does not print is called this book's.
11. **Later knowledge.** Label it as later, with one sentence and no proof, except where the plan gives a general form.
12. **Reader text.** No file names, ledger ids, script names or script results. No words of our work process: frame, agent, ledger, evidence file, OCR, IMG, and "report", "brief" or "step" when they mean our files or stages. For machine-read pages write "read in the machine text of the scan" in the note.
13. **Spelling.** US spelling in the book's own text and in its translations (color, behavior, center). Keep the original spelling in quotations. German prints use a decimal comma: keep it in quotations; the book's own numbers have a low point.
14. **Filler.** Delete a sentence that states only that something is clear, plain or important. Replace an impression with the two numbers.
15. **Pronouns.** Prefer the name or "the paper". Use a pronoun for a person only as the source does.

## Traps of this chapter

- **η is not the entropy.** It is $\log P$. Entropy stands beside $-\bar\eta$. In Chapter 27 and in Gibbs's (115) and (116) the print has η for the entropy: write $S$.
- **ψ, Θ, ε, V.** ψ and Θ are energies. $V$ is an extension of phases; a volume in space is $v$. Einstein's ε has three meanings in three papers.
- **p and q.** In Einstein's paper of 1902, $p$ is a coordinate and $q$ a momentum.
- **h and κ.** $h=1/4\kappa T$ is a function of the temperature. κ is one half of the later $k_B$. Never write "Boltzmann's constant" for a letter of these prints.
- **Two starts.** Gibbs: canonical, postulated (p. 33), later argued from a bath (pp. 179–183). Einstein: infinitely many systems with energies between two near values (1902, p. 418), then a small part. Einstein also uses an ensemble; do not write "one system".
- **Three papers, three dates, three contents.** 1902: equilibrium, no increase of entropy, κ without a number. 1903: any equations with one integral; the increase with an assumption (p. 184). 1904: κ with a number, the spread, radiation, and a second derivation of the second law, again with an assumption.
- **The fluctuation formula.** Gibbs, March 1902, (205), p. 72. Einstein, March 1904, p. 360. No priority for Einstein and no borrowing.
- **October 1910.** The note of Einstein is signed "Zürich, Oktober 1910", received 30 November 1910 and printed in 1911. The footnote with the papers of 1902 and 1903 stands on p. 175, at the sentence on the equilibrium of temperature. The words "jene Arbeiten" on p. 176 have no footnote. That they mean these two papers is a reading; the note also mentions the "zweite Ableitung", which is of 1904. Write "the papers of 1902 and 1903 are named in the note", not "Einstein would have withheld these two and no other". It is type R for what it says of those years. The numbers of the two footnotes on p. 175 are exchanged in the print.
- **"Zweite Ableitung"** in that note is section 2 of the paper of 1904.
- **Fine and coarse.** The fine index is constant. The coarse index is not greater than the fine one at the same time. From this, "it decreases from hour to hour" does not follow. An approach to a limit needs mixing. The limit keeps the distribution of the energies, so it is in general not canonical.
- **Three statements on Chapter XII.** Gibbs, the Ehrenfests, P. Hertz: side by side, with dates. Do not write that the critics found the difference of fine and coarse, and do not write that Gibbs's text has no gap.
- **The Ehrenfests.** "Closed in December 1909, with additions of September 1911". It is later comment, not a source of anyone in 1902 to 1904. The year of issue was not checked.
- **Exact and large.** The equations (35.61) and (35.121) hold for each number of degrees of freedom. "Large" enters only where the ensembles are compared, or where a spread is called small.
- **Specific heats.** Six against five is stated by Gibbs and not solved. No quantum explanation.
- **Generic phases.** Gibbs's reasons are convenience and the entropy of like fluids. No quantum reason; "paradox" is not a word of the pages read.
- **The estimate of 1904.** Orders of magnitude, with the author's doubt (p. 361). The $1/T$ follows for each fixed ratio of spread to energy. 0,293 has no source in the print.
- **Meyer's number.** 6,4·10²³ is, on Meyer's page, the number for one gram of hydrogen. Use the wording that Chapter 34 uses.
- **Boltzmann 1884.** Not read here. Write nothing on its content unless the source task of the plan (decision 3) has reported.
- **No quanta.** No energy element, no light quantum, no formula of 1905 or 1909, except the hand-over at the end of 35.9, which names only the question.
- **No motive** for the work of Einstein or of Gibbs, except in the words of a document.
- **Not opened is not missing.** For a source that nobody here read, write nothing about its content.

## Images

Rules in `PIPELINE.md` W1b; candidates in the plan, section 8. Give for each: file page, maker, date, licence as stated, size, and one sentence on what the reader must see.

## Before you report

Run your script. Check that your tags rise in reading order. Search your text for the words of rules 5 and 12. Check each note against its page. Save after each part. Report what is not done.
