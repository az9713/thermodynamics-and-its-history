# Chapter 34: rules for the writers

Read first, in this order: `CH34-PLAN.md` (your section, and sections 4 to 10), `ch34/CH34-FRAME.md` (symbols and fixed tags), then your report in `EVIDENCE.md` PART 40. REPORT 40.1 (formula) serves 34.1 to 34.4. REPORT 40.2 (element) serves 34.5 and 34.6. REPORT 40.3 (constants) serves 34.7 and 34.8. REPORT 40.4 (lives) has the sheets, the ties and the images for all sections. The ledger entries are L34-F, E, N, V in `LEDGER.md`. Read §33.9 before all sections, §28.4 before 34.5, §33.8 before 34.7 and §28.6 before 34.8.

The scans are in `~/AppData/Local/Temp/claude/s/ch34/` (folders formula, element, constants, lives). They are temporary files; if one is gone, open the page at the link of the report. The check scripts in `code/ch34/step6-checks/` and `code/ch34/plan_numbers.py` hold the numbers.

Do not edit the reports; the copy script then refuses to run. The briefs at the end of PART 40 were written before the research and can be wrong; the reports and the plan are right. Where the plan and a report differ, follow section 10 of the plan.

## Form

- About 5,000 words a section where the content supports it. No text for length alone.
- File `ch34/ep34k.md`. Heading `## 34.k Place, date. Title` (no full stop after the number), then `### Situation`, `### Work`, `### Consequence`, `### Notes` with ids `[^34k-n]`.
- Tags only from your own range, **in reading order**. Six tags are fixed in the frame: (34.1), (34.61), (34.121), (34.241), (34.242), (34.361). Each is the first numbered display of its section; (34.242) is the second of 34.5. Number every other display after them as it comes.
- To cite a display of another section of this chapter that is not fixed, write the section and the content ("the second integration in §34.3"), with no number. Displays of finished chapters are cited by number.
- One script for each section, `code/ch34/ep34k_name.py`, with the name in the plan. It computes every number of the text and ends with `PASS`.
- Give the original argument, name its gap, then give the modern proof and label it as modern. If this book closes a gap, say "this book's step".
- Each section begins at a dated act and ends at one, with the question that the next section takes up. A section that goes back in time says so in its first sentence (34.7, 34.8).

## Rules from the earlier reviews

1. **Premises.** State every premise of a proof before the step that uses it, also the ones that look evident: a large number of resonators, a continuous variable in place of a whole number, independence, a positive constant, the sign of a constant, a convergent sum. Say "sufficient" where a condition is not shown to be necessary.
2. **Limits.** For "becomes as large as one likes", "is always" and "cannot", test an example against the sentence in your script.
3. **Alternatives.** Before you write that a result excludes another view, state what the other view assumes. Show which premise fails.
4. **Names.** No name, forename, title or office without a source. Use the form that the source prints. The prints of the time put "Hr." before a name; do not turn it into a title.
5. **Absolute words.** No "first", "never", "none", "only", "all" for a historical fact without proof. Write "the earliest printing found" or "not found in the pages read".
6. **Ties.** A citation is not a meeting. Do not deny a tie because one report did not find it; look in `LIVES.md` and in the other reports.
7. **Quotations.** Word for word, in the original language, with page and link, then the English with "this book's translation". Keep the spelling of the print. If the access is OCR, look at the image before you quote; if you cannot, paraphrase and say so in the note.
8. **Notes.** Each quotation and each number from a source has a note in its paragraph. The note must support the sentence that carries it. Mark the type D, R or H.
9. **Printed numbers.** Give a number as printed. If it does not recompute, state the recomputed value and the difference, and say whether it is a misprint, a rounding or an error of the author, or that the page does not decide.
10. **Whose number.** Say who computed. A value that the source does not print is called this book's.
11. **Measured findings.** For each measurement (34.2, 34.4, 34.7) give four items: the equation that turns the reading into the quantity, the printed data, the inference, and the uncertainty. If the authors state no uncertainty, say so.
12. **Later knowledge.** Label it as later, with one sentence and no proof, except where the plan gives a proof. Print a later name and year only if a source was opened (plan, section 9).
13. **Reader text.** No file names, ledger ids, script names or script results. No words of our work process: frame, agent, ledger, evidence file, OCR, IMG, and "report", "brief" or "step" when they mean our files or stages. For machine-read pages write "read in the machine text of the scan" in the note.
14. **Spelling.** US spelling in the book's own text and in its translations. Keep the original spelling in quotations. German prints use a decimal comma or a raised point: keep it in quotations and in tables of printed numbers; the book's own numbers have a low point.
15. **Filler.** Delete a sentence that states only that something is clear, plain or important. Replace an impression with the two numbers.
16. **Pronouns.** Prefer the name or "the paper". Use a pronoun for a person only as the source does.

## Traps of this chapter

- **What Planck believed.** The pages do not say that one resonator has only the energies $0, h\nu, 2h\nu$. They say that the energy of a group is a whole number of elements, and they round if it is not. Write what is printed. Name no historian and no dispute until the plan's decision 3 has a source.
- **"S = k log W".** Not on 14 December 1900: that print has $k\log\mathfrak R_0$, the entropy of the system of resonators. The paper of 1901 has $S_N=k\log W+\text{const.}$
- **Definition and hypothesis.** Entropy proportional to the logarithm: Planck's definition of the probability. Equal probability of the complexions: Planck's hypothesis.
- **Prescribed and derived.** $\varepsilon=h\nu$ is prescribed on 14 December 1900 and derived in the paper received 7 January 1901.
- **Three dates of 1900–1901.** 19 October: formula, no reason. 14 December: elements, count, law, constants, atoms. January 1901: derivation, longer account. The calculation that leads to the law is not printed on 14 December ("durchaus mühelos").
- **The data and the formula.** The two physicists finished their measurements before the formula. "Im wesentlichen" stands in 1901 only. The formula was given in the discussion of a session. Do not write that it was fitted to the numbers of Rubens.
- **Two accounts of Rubens's visits.** Hettner 1922: Sunday 7 October, postcard the same evening, agreement one or two days later. Planck 1943: the morning after 19 October. Each account has its teller. Do not merge them.
- **Rayleigh.** January 1900: partition of energy, no radiation. June 1900: a form for long waves, no constant, an exponential factor without a reason, a finite total. No "catastrophe". No "Rayleigh–Jeans" in the text of 1900.
- **"Vollständig versagt".** Printed after 18 September 1900, not said on 2 February.
- **Exponents on p. 242.** They look like 8 on the one scan. One note; the algebra and p. 241 have 3.
- **Meyer's number.** 6.40·10²³ is for one gram of hydrogen. Planck compared it with a gram-molecule. Do not write "close agreement".
- **Kurlbaum.** 0,0731 is printed; the same page's 5,32 gives 0.0734. Do not correct Planck's input. The factor 0.951 has three parts; the prints give no reason for two of them.
- **Rounding.** Compute the constants with no rounding between the steps; rounded steps give 6.5495 and 1.3460 in place of 6.5485 and 1.3458.
- **Boltzmann's letter.** Planck's lecture of 1920 is the only witness. No date, no title, no text.
- **"Boltzmann-Drude'sche Constante"** is $\alpha=\frac32k$. The constant $k$ has no person's name in these prints.
- **Letters that change meaning.** See the frame, second table. The worst: $c$ in the formula of October is $c_2$; $N$ counts resonators, not molecules; $S_{100}-S_0$ in Kurlbaum is an emission; $\alpha$ has three uses.
- **Boundary to Chapter 35.** No ensemble, no sum over states. Prove with counts and concavity.
- **Boundary to Chapter 36.** No factor 8 of the modes, no infinite energy, no light quanta, no Jeans, no Einstein, except one labeled sentence.
- **Dates.** Session, signature, receipt and issue are different things. Say which one.
- **No motive** except in the words of a document. Do not quote the letter of 1931 or the walk with the son.
- **Not opened is not missing.** For a source that nobody here read, write nothing about its content.

## Images

Rules in `PIPELINE.md` W1b; candidates in the plan, section 6. Give for each: file page, maker, date, licence as stated, size, and one sentence on what the reader must see.

## Before you report

Run your script. Check that your tags rise in reading order. Search your text for the words of rules 5 and 13. Check each note against its page. Save after each part. Report what is not done.
