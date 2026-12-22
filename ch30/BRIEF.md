# Chapter 30: rules for the writers

Read first, in this order: `CH30-PLAN.md` (your section, and sections 4 to 9), `ch30/CH30-FRAME.md` (symbols and fixed tags), then your report in `EVIDENCE.md` Part 34. REPORT 34.1 serves 30.1, 30.2, 30.3, 30.5. REPORT 34.2 serves 30.4, 30.8. REPORT 34.3 serves 30.6, 30.7. REPORT 34.4 has the lives, the ties and the images. Read the end of `ch29/ep298.md` for the tone and the join. The ledger entries are L30-D, R, N, V in `LEDGER.md`.

The scans are in `~/AppData/Local/Temp/claude/s/ch30/` (folders dissociation, rate, nernst, lives). The check scripts in `code/ch30/step6-checks/` hold the tables. Warning: `dissociation/join_parts.py` writes the report again from its parts. Do not edit the reports; the copy script then refuses to run.

## Form

- About 5,000 words an episode where the content supports it. No text for length alone.
- File `ch30/ep30k.md`. Heading `## 30.k Place, years. Title` (no full stop after the number), then `### Situation`, `### Work`, `### Consequence`, `### Notes` with ids `[^30k-n]`.
- Tags only from your own range. Use the fixed tags of the frame for the shared results.
- One script for each episode, `code/ch30/ep30k_name.py`, with the name in the plan. It computes every number of the text and ends with `PASS`.
- Give the original argument, name its gap, then give the modern proof and label it as modern.
- Each episode begins at a dated act and ends at one, with the question that the next section takes up.

## Rules from the Chapter 29 reviews

1. **Premises.** State every premise of a proof before the step that uses it, also the ones that look evident: fixed $T$ and $p$, a non-empty interval, a sign, a small quantity, independence, constant coefficients. Say "sufficient" where a condition is not shown to be necessary.
2. **Limits.** For "becomes as large as one likes", "is always" and "cannot", test an example against the sentence in your script.
3. **Alternatives.** Before you write that data exclude another law, fit that law and print both deviations. A good fit is not a proof.
4. **Names.** No name, forename, title or office without a source. Use the form that the source prints (John J. Hood).
5. **Absolute words.** No "first", "never", "none", "only", "all" for a historical fact without proof. Write "the earliest printing found" or "not found in the pages read".
6. **Ties.** A citation is not a meeting. Do not deny a tie because one report did not find it; look in `LIVES.md` and in the other reports.
7. **Quotations.** Word for word, in the original language, with page and link, then the English with "this book's translation". Keep the spelling of the print. If the access is OCR, look at the image before you quote; if you cannot, paraphrase and say so in the note.
8. **Notes.** Each quotation and each number from a source has a note in its paragraph. The note must support the sentence that carries it. Mark the type D, R or H.
9. **Printed numbers.** Give a number as printed. If it does not recompute, state the recomputed value and the difference, and say whether it is a misprint, a rounding or an error of the author, or that the page does not decide.
10. **Whose number.** Say who measured, who averaged, who computed. A mean by this book is called this book's.
11. **Measured findings.** Give four things: the equation that turns the reading into the quantity, the data, the inference, the uncertainty. If no uncertainty is printed, say so.
12. **Later knowledge.** Label it as later. Debye and Hückel (1923), Einstein (1905) and the modern activity get one labeled sentence each time, with no proof, except where the plan gives a general form.
13. **Reader text.** No file names, ledger ids, script names or script results. No words of our work process: frame, agent, ledger, evidence file, OCR, IMG, and "report", "brief" or "step" when they mean our files or stages. For machine-read pages write "read in the machine text of the scan" in the note.
14. **Spelling.** US spelling in the book's own text and in its translations (sulfate, vapor, liter, neutralization). Keep the original spelling in quotations and titles.
15. **Filler.** Delete a sentence that states only that something is clear, plain or important. Replace an impression with the two numbers.
16. **Pronouns.** Prefer the name or "the paper". Use a pronoun for a person only as the source does.

## Traps of this chapter

- $\alpha$ is a fraction split. It is not the modern activity coefficient, although Arrhenius and Nernst call it one.
- Arrhenius's $k$ of 1887 is $g$. The letter $k$ is a rate constant, and only in §30.8. Nernst's $k$ is a diffusion coefficient in cm² per day.
- $K_f$ is not $K$. Nernst's $P$ is a potential in 1888 and a solution tension in 1889.
- Nernst's $u$ and $v$ are cation and anion. The units of the 1888 and 1889 tables differ.
- $A$ of 1889 is a temperature. 1 calorie and $R=2$ belong to the prints; state the modern value beside them.
- ZPC 1, p. 633 has a unit error by a factor of 10. Quote the sentence only with the correction.
- Dates: presented, dated, issued and title year are four things.
- 0.0235 V holds at 0 °C; 0.860·10⁻⁴ $T$ V holds at $T$.
- *Annalen* 32, p. 503: Planck cites Arrhenius. ZPC 1, 577–582: Planck does not.

## Images

Rules in `PIPELINE.md` W1b; candidates in the plan, section 6. Give for each: file page, maker, date, licence as stated, size, and one sentence on what the reader must see. Names of sitters that rest on a caption of Commons are marked so.

## Before you report

Run your script. Search your text for the words of rules 5 and 13. Check each note against its page. Save after each part. Report what is not done.
