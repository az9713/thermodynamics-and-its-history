# Chapter 33: rules for the writers

Read first, in this order: `CH33-PLAN.md` (your section, and sections 4 to 10), `ch33/CH33-FRAME.md` (symbols and fixed tags), then your report in `EVIDENCE.md` PART 37. REPORT 37.1 (lives) has the sheets, the ties and the images for all sections. REPORT 37.2 (laws) serves 33.1 to 33.3. REPORT 37.3 (Wien and the measurements) serves 33.4 to 33.6 and the meeting in 33.9. REPORT 37.4 (Planck) serves 33.7 to 33.9. The ledger entries are L33-K, W, P, V in `LEDGER.md`. Read §18.10 before 33.3, §22.1 (the law of speeds, (22.20)) before 33.5, and §28.1 and `CH31-PLAN.md` (31.8) before 33.7.

The scans are in `~/AppData/Local/Temp/claude/s/ch33/` (folders laws, lives, planck, wien). They are temporary files; if one is gone, open the page at the link of the report. The check scripts in `code/ch33/step6-checks/` hold the numbers.

Do not edit the reports; the copy script then refuses to run. The folders `parts-*` in `.ignore/step6/ch33/` hold older text: do not use them. The briefs in PART 37 were written before the research and can be out of date; the reports and the plan are right.

## Form

- About 5,000 words a section where the content supports it. No text for length alone.
- File `ch33/ep33k.md`. Heading `## 33.k Place, date. Title` (no full stop after the number), then `### Situation`, `### Work`, `### Consequence`, `### Notes` with ids `[^33k-n]`.
- Tags only from your own range, **in reading order**. Five tags are fixed in the frame: (33.1), (33.121), (33.181), (33.241), (33.421). Each is the first numbered display of its section. Number every other display after it as it comes.
- To cite a display of another section of this chapter that is not fixed, write the section and the content ("the balance of a resonator in §33.8"), with no number. Displays of finished chapters are cited by number.
- One script for each section, `code/ch33/ep33k_name.py`, with the name in the plan. It computes every number of the text and ends with `PASS`.
- Give the original argument, name its gap, then give the modern proof and label it as modern. If this book closes a gap, say "this book's step".
- Each section begins at a dated act and ends at one, with the question that the next section takes up.

## Rules from the Chapter 29 reviews

1. **Premises.** State every premise of a proof before the step that uses it, also the ones that look evident: a bounded region, a positive volume, a conserved measure, a positive density, a finite integral, independence. Say "sufficient" where a condition is not shown to be necessary.
2. **Limits.** For "becomes as large as one likes", "is always" and "cannot", test an example against the sentence in your script.
3. **Alternatives.** Before you write that a result excludes another view, state what the other view assumes. Show which premise fails.
4. **Names.** No name, forename, title or office without a source. Use the form that the source prints. The prints of the time put "Hr." before a name; do not turn it into a title.
5. **Absolute words.** No "first", "never", "none", "only", "all" for a historical fact without proof. Write "the earliest printing found" or "not found in the pages read".
6. **Ties.** A citation is not a meeting. Do not deny a tie because one report did not find it; look in `LIVES.md` and in the other reports.
7. **Quotations.** Word for word, in the original language, with page and link, then the English with "this book's translation". Keep the spelling of the print. If the access is OCR, look at the image before you quote; if you cannot, paraphrase and say so in the note.
8. **Notes.** Each quotation and each number from a source has a note in its paragraph. The note must support the sentence that carries it. Mark the type D, R or H.
9. **Printed numbers.** Give a number as printed. If it does not recompute, state the recomputed value and the difference, and say whether it is a misprint, a rounding or an error of the author, or that the page does not decide.
10. **Whose number.** Say who computed. A value that the source does not print is called this book's.
11. **Measured findings.** For each measurement (33.2, 33.6, 33.8) give four items: the equation that turns the reading into the quantity, the printed data, the inference, and the uncertainty. If the authors state no uncertainty, say so. A standard error computed here is this book's, and it holds the scatter only.
12. **Later knowledge.** Label it as later, with one sentence and no proof, except where the plan gives a general form. Print a later name and year only if a source was opened (plan, section 9).
13. **Reader text.** No file names, ledger ids, script names or script results. No words of our work process: frame, agent, ledger, evidence file, OCR, IMG, and "report", "brief" or "step" when they mean our files or stages. For machine-read pages write "read in the machine text of the scan" in the note.
14. **Spelling.** US spelling in the book's own text and in its translations (color, center, polarized). Keep the original spelling in quotations, with ſ written as s and a note only if it matters. German prints use a decimal comma or a raised point: keep it in quotations; the book's own numbers have a low point.
15. **Filler.** Delete a sentence that states only that something is clear, plain or important. Replace an impression with the two numbers.
16. **Pronouns.** Prefer the name or "the paper". Use a pronoun for a person only as the source does.

## Traps of this chapter

- **What the two laws give.** Universality (33.1) and the scaling (33.4). The fourth power needs also the pressure $u/3$, which is from Maxwell's theory. The spectrum needs more than all of this. Keep the three levels apart in every section.
- **Two laws of Wien.** 1893: displacement, a derivation. 1896: distribution, two added hypotheses. Never write "Wien's law" alone.
- **Letters that change meaning.** Planck's $a$ and $b$ of 1899 are the later $h/k$ and $h$. Wien's $c$ of 1896 is the constant of the exponent, not the speed of light. $T$ is a period in Wien 1893 and the time $2R/c$ in Planck 1897. $\varphi$ and $\psi$ have three uses. Planck's $K$ is an intensity and also a coefficient of the resonator. Use the letters of the frame; name the letter of the print once.
- **Per frequency or per wavelength.** State it for each density. The two maxima differ: $c_2/3$ and $c_2/5$.
- **Density, intensity, emission.** $u=4\pi B/c$; emission of a surface $=cu/4$. Planck's $\mathfrak K$ is for one polarized ray. Boltzmann 1884, p. 35, prints πφ/c for 4φ/c: do not quote it without the remark.
- **Stefan 1879** is a regularity in other persons' data. "Stefan–Boltzmann law" is a later name.
- **Boltzmann 1884**: the proof is on p. 292. The false conjecture on the spectrum is on pp. 293–294.
- **Wien 1893** prints the rule in words and with $\vartheta$. It does not print the form $T^5\psi(\lambda T)$ (Thiesen does, in 1900), and it does not use the name of the law. Its footnote prints volume 32 for 22.
- **Paschen and Wien.** Each puts the other first or independent. Print both; decide nothing.
- **Values of the constant.** 13510 to 18500 (L&P, single wavelengths), 14395 (5 × 2879), 14455 (Paschen, April 1899), 2940 (L&P, November 1899). Say whose, when, and from which test.
- **Necessity.** Claimed on 18 May 1899; corrected in March 1900, with a new argument; its premise doubted on 19 October 1900. Three dates, three statements. The paper of March 1900 still keeps Wien's distribution law.
- **2 February 1900.** The lecture is of that day. The text with "vollständig versagt" is later than 18 September 1900 and belongs to Chapter 34. The minutes are in machine text: view the image or paraphrase.
- **Boltzmann's three notes**, not one: 17 June 1897, 18 November 1897, 3 March 1898. Planck's paper of 16 December 1897 does not name Boltzmann.
- **Concession of 7 July 1898**: Planck concedes that the proof of impossibility has a gap and that the theorem is wrong in its general form. Planck does not concede that radiation has no irreversible process.
- **Natural radiation** is a hypothesis. No print read says that it came from Boltzmann.
- **No quanta.** No energy element, no $h$, no count of states before the last sentence. Later names in one labeled sentence.
- **Chapter 34 owns** the formula of October 1900, Rayleigh, Rubens and Kurlbaum, Lummer and Jahnke. Do not explain the drift with the later formula.
- **First.** The cavity of 1895 was not the first use of a hole: Boltzmann used one in 1884. Do not name anyone as the first.
- **Dates.** Session, signature, receipt and issue are different things. Say which one.
- **Recollections.** Wien 1927 and Planck 1943 to 1945 are type R. A letter that only a recollection names is not a letter that we have.
- **No motive** for Planck's turn to radiation, Boltzmann's notes or Helmholtz's hesitation, except in the words of a document.
- **Not opened is not missing.** For a source that nobody here read, write nothing about its content.

## Images

Rules in `PIPELINE.md` W1b; candidates in the plan, section 6. Give for each: file page, maker, date, licence as stated, size, and one sentence on what the reader must see.

## Before you report

Run your script. Check that your tags rise in reading order. Search your text for the words of rules 5 and 13. Check each note against its page. Save after each part. Report what is not done.
