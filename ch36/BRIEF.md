# Chapter 36: rules for the writers

Read first, in this order: `CH36-PLAN.md` (your section, and sections 3, 6 to 13), `ch36/CH36-FRAME.md` (symbols and fixed tags), then your report in `EVIDENCE.md` PART 41. REPORT 41.1 (modes) serves 36.2, 36.3 and 36.7. REPORT 41.2 (quanta) serves 36.1, 36.4 and 36.5. REPORT 41.3 (later) serves 36.6, 36.8 and 36.9. REPORT 41.4 (lives) has the sheets, the letters and the images. REPORT 40.2 has Planck's book, pp. 177-179, for 36.3. The ledger entries are L36-M, Q, F, V in `LEDGER.md`. Read the displays of Chapters 33 to 35 that the frame lists before you cite them.

The scans are in `~/AppData/Local/Temp/claude/s/ch36/` (folders modes, quanta, later, lives). They are temporary files; if one is gone, open the page at the link of the report. Einstein 1905: page p is image n(p+11). `code/ch36/plan_numbers.py` holds the numbers of the plan; the scripts in `code/ch36/step6-checks/` hold those of the reports.

Do not edit the reports in `.ignore/step6/ch36/`; the copy script then refuses to run. Do not use folders `parts-*` there. Do not run `code/ch35/step6-checks/gibbs/assemble_and_check.py`; it writes a file of Chapter 35. The briefs in PART 41 were written before the research and can be out of date; the reports and the plan are right. The introduction of PART 41 lists old rows with errors.

## Form

- About 5,000 words a section where the content supports it. 36.1 can be about 3,500. No text for length alone.
- File `ch36/ep36k.md`. Heading `## 36.k Place, date. Title` (no full stop after the number), then `### Situation`, `### Work`, `### Consequence`, `### Notes` with ids `[^36k-n]`.
- Tags only from your own range, **in reading order**. Five tags are fixed in the frame: (36.1), (36.61), (36.181), (36.301), (36.421). Each is the first numbered display of its section. Number every other display after it as it comes.
- To cite a display of another section of this chapter that is not fixed, write the section and the content ("the friction of the mirror in §36.9"), with no number. Displays of finished chapters are cited by number. Section 35.9 is not ready: cite it by content.
- An equation number of a print goes with its page: "Rayleigh's (9), p. 55".
- One script for each section, `code/ch36/ep36k_name.py`, with the name in the plan. It computes every number of the text and ends with `PASS`.
- Give the original argument, name its gap, then give the modern proof and label it as modern. If this book closes a gap, say "this book's step".
- A measured finding has four items: the measurement equation, the data, the inference, the uncertainty. If the print gives no uncertainty, say so.
- Do not prove again what Chapters 33 to 35 have proved (plan, section 3). State it, cite the number, and give what is new.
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

- **α, β, R/N.** Einstein's $\beta$ is $h/k$; it is not $1/kT$ and not the $\beta$ of Chapters 33 to 35. $h$ here is Planck's; in Chapter 35 it is a function of the temperature. Einstein writes $R/N$ and $R\beta/N$ in 1905 and 1906; "= h" is this book's identification.
- **Letters of the prints.** $L$ is the speed of light in 1905 and 1906. $\varepsilon$ is an energy, a charge or a deviation. $P$ is a work in 1905 and a friction in 1909. $\Delta$ is called a speed in January 1909 and a momentum in September. Use the frame.
- **Two origins of the infinite total.** Einstein: resonators and (33.421). Rayleigh: modes. Einstein's paper counts no modes and names neither Rayleigh nor Jeans.
- **Dates of 1905.** 17 March signed, 18 March received, 9 June issued (Einstein). 13 April, 27 April, 18 May, 1 June, 13 July, 27 July: issues of *Nature*. The letter of 18 May is signed 6 May. Jeans's postscript is of 7 June, in the issue of July; the main text is of March. No priority in either direction.
- **May, not July.** The infinite total and "the failure of the law of equipartition" stand in the letter signed 6 May. The letter of 7 July admits the factor 8 and speaks of "some limitation".
- **The factor 8.** It comes from counting negative integers as well as positive ones. The polarizations were counted correctly.
- **Jeans.** "millions of years would hardly suffice for any perceptible change" is not "it takes millions of years". Jeans holds the law true and the equilibrium not reached.
- **The central sentence of 1905.** Quote it with its limit to Wien's range and with "so, wie wenn". Section 2 of the paper is independent of Planck's theory only "bis zu einem gewissen Grade".
- **Fixed frequency.** The change of volume in (36.181) is no compression by walls; walls that move change $\nu$.
- **Printed errors of 1905.** Five are known: p. 135, note; p. 136, exponent −56 for −57; p. 144, "Bezeichnung"; p. 146, 10^7 for 10^-8; p. 147, "PE". Mention them in a note or where a number needs it. Do not correct a quotation without a word.
- **Lenard.** No measured frequency on the pages read. The data test an order of magnitude. Lenard reads the independence of the intensity in another way: the light triggers. The photoelectric line is a prediction of 1905.
- **1906.** Sufficient, not necessary, although the print says "müssen". The proof of necessity in 36.6 is modern and has its own premises.
- **The letter of 1907.** Secondary, with variants ("an der Stelle", "an den Stellen"; with or without "Lichtquants"). Name the source and build nothing on that word.
- **Steel.** Lummer and Pringsheim use steel only for the temperature of 1700 degrees (melting). The bodies that would have to glow at 300 degrees are soot and platinum black.
- **Lorentz.** Rome, April 1908: no decision. Acceptance: 19 July 1908, after Lummer and Pringsheim and a letter of Wien. Lorentz does not accept light quanta that keep their individuality.
- **Two formulas of 1909.** Energy: January only. Momentum: January and Salzburg. Neither uses the formula of 1904. The friction is derived in neither print; the derivation is this book's.
- **Two terms.** They have the form of two independent causes; this proves no two causes. Einstein writes in January that other interpretations are not excluded (p. 191).
- **Salzburg.** Tuesday, 21 September 1909, 3 p.m., chair Voigt. Planck speaks for quanta in matter, against quanta in free radiation. Do not write that the two met here for the first time.
- **6,5·10^7.** Printed twice at Salzburg; its inputs give 2.87·10^7. The origin is unknown.
- **Later words.** Do not use "photon", "ultraviolet catastrophe", "wave-particle duality" or "Rayleigh-Jeans law" as words of the prints: they are not in the pages read. A later name can be given once, labeled as later.
- **Later acts.** At most one labeled sentence on Lenard, with the source of REPORT 41.4, in 36.5 only. Nothing on Stark's later acts.
- **Other chapters.** No solids and no specific heats (Chapter 38). No count of molecules from Brownian motion (Chapter 37). No proof of 1911 or 1912 (Chapter 39).
- **No motive** for any person, except in the words of a document.
- **Not opened is not missing.** For a source that nobody here read, write nothing about its content.

## Images

Rules in `PIPELINE.md` W1b; candidates in the plan, section 8. Give for each: file page, maker, date, licence as stated, size, and one sentence on what the reader must see.

## Before you report

Run your script. Check that your tags rise in reading order. Search your text for the words of rules 5 and 12. Check each note against its page. Save after each part. Report what is not done.
