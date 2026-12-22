# Chapter 32: rules for the writers

Read first, in this order: `CH32-PLAN.md` (your section, and sections 4 to 9), `ch32/CH32-FRAME.md` (symbols and fixed tags), then your report in `EVIDENCE.md` PART 36. REPORT 36.1 (nitrogen) serves 32.1, 32.2, 32.8. REPORT 36.2 (argon) serves 32.3 to 32.6. REPORT 36.3 (companions) serves 32.7 and 32.8. REPORT 36.4 (lives) has the letters, the ties and the images; it serves 32.1, 32.3, 32.5, 32.6 and 32.8. The ledger entries are L32-N, A, C, V in `LEDGER.md`. Read §28.7 before 32.5, §6.8 before 32.3, §25.8 before 32.6.

The scans are in `~/AppData/Local/Temp/claude/s/ch32/` (folders nitrogen, argon, companions, lives). They are temporary files; if one is gone, open the page at the link of the report. The check scripts in `code/ch32/step6-checks/` hold the numbers.

Do not edit the reports; the copy script then refuses to run. The folders `parts-*` hold older text: do not use them.

The briefs in PART 36 were written before the research. One line is out of date; the introduction of PART 36 says which.

## Form

- About 5,000 words a section where the content supports it. No text for length alone.
- File `ch32/ep32k.md`. Heading `## 32.k Place, date. Title` (no full stop after the number), then `### Situation`, `### Work`, `### Consequence`, `### Notes` with ids `[^32k-n]`.
- Tags only from your own range, **in reading order**. Three tags are fixed in the frame: (32.1), (32.121), (32.301). Each is the first numbered display of its section. Number every other display after it as it comes.
- To cite a display of another section of this chapter that is not fixed, write the section and the content ("the bound for pairs in §32.5"), with no number. Displays of finished chapters are cited by number.
- One script for each section, `code/ch32/ep32k_name.py`, with the name in the plan. It computes every number of the text and ends with `PASS`.
- Give the original argument, name its gap, then give the modern proof and label it as modern. If this book closes a gap, say "this book's step".
- Each section begins at a dated act and ends at one, with the question that the next section takes up.

## Rules from the Chapter 29 reviews

1. **Premises.** State every premise of a proof before the step that uses it, also the ones that look evident: a bounded region, a positive volume, a conserved measure, a positive density, a finite integral, independence. Say "sufficient" where a condition is not shown to be necessary.
2. **Limits.** For "becomes as large as one likes", "is always" and "cannot", test an example against the sentence in your script.
3. **Alternatives.** Before you write that a result excludes another view, state what the other view assumes. Show which premise fails.
4. **Names.** No name, forename, title or office without a source. Use the form that the source prints. The paper of 1911 prints "Whytlaw Gray"; the book writes Whytlaw-Gray outside quotations. *Nature* prints "Mendeléeff"; the book writes Mendeleev.
5. **Absolute words.** No "first", "never", "none", "only", "all" for a historical fact without proof. Write "the earliest printing found" or "not found in the pages read".
6. **Ties.** A citation is not a meeting. Do not deny a tie because one report did not find it; look in `LIVES.md` and in the other reports.
7. **Quotations.** Word for word, in the original language, with page and link, then the English with "this book's translation". Keep the spelling of the print. If the access is OCR, look at the image before you quote; if you cannot, paraphrase and say so in the note.
8. **Notes.** Each quotation and each number from a source has a note in its paragraph. The note must support the sentence that carries it. Mark the type D, R or H.
9. **Printed numbers.** Give a number as printed. If it does not recompute, state the recomputed value and the difference, and say whether it is a misprint, a rounding or an error of the author, or that the page does not decide.
10. **Whose number.** Say who computed. A value that the source does not print is called this book's.
11. **Measured findings.** This chapter lives from measurements. For each one give four items: the equation that turns the reading into the quantity, the printed data, the inference, and the uncertainty. If the authors state no uncertainty, say so. A standard error computed here is this book's, and it holds the scatter only.
12. **Later knowledge.** Label it as later, with one sentence and no proof, except where the plan gives a general form. Print a later name and year only if a source was opened (plan, section 7, point 10).
13. **Reader text.** No file names, ledger ids, script names or script results. No words of our work process: frame, agent, ledger, evidence file, OCR, IMG, and "report", "brief" or "step" when they mean our files or stages. For machine-read pages write "read in the machine text of the scan" in the note.
14. **Spelling.** US spelling in the book's own text and in its translations (vapor, sulfur, center). Keep the original spelling and the raised decimal point in quotations. In the book's own text write numbers of the prints as printed (1·644) when you quote the value, and with a low point (1.644) in calculations.
15. **Filler.** Delete a sentence that states only that something is clear, plain or important. Replace an impression with the two numbers.
16. **Pronouns.** Prefer the name or "the paper". Use a pronoun for a person only as the source does.

## Traps of this chapter

- **1·66.** It is 5/3, the theoretical ratio, and the printed conclusion ("practically 1·66 : 1", p. 231). Measured: 1·644 (2 mm tube), 1·61 (8 mm tube); later 1·641, 1·629, 1·659. The mean 1·643 is of 1·644 and the three later values. The Abstract and the lecture of April print 1·65.
- **Three sentences, not one.** (a) The ratio shows that the heat goes to translation. (b) One atom needs also: a molecule of two atoms would rotate. (c) The weight 40 needs (b) and the density.
- **Ammonia.** The question names it. The first number is 1 in 1000, because only about one seventh of that nitrogen came from ammonia. With pure oxygen it is about 1/2 per cent. No table of ammonia weights is in print. 2·3102 and 2·2990 compare air with nitric oxide, nitrous oxide, ammonium nitrite and urea.
- **Origin of the ammonia method.** Ramsay told Rayleigh; Vernon Harcourt originated it; "Lupton's method" is the name of 1894.
- **Weights and densities.** 2·3102 is grams in one globe. 1·2572 is grams in a liter. 19·9 is a density with oxygen 16. State the unit each time.
- **Shrinkage.** The tables of 1894 omit the 0·0006 g; the paper of 1895 says to add it. The correction cancels in a difference.
- **Densities of argon.** 19·086 (first residue, with nitrogen), 20·0, 20·6 (first estimate), 19·45 and 19·7 (sparks), 19·9 (magnesium). Say which sample and which correction.
- **Two letters $\alpha$.** In the argon paper it is a share of volume; in the paper of 1905 it is a coefficient of pressure. Use the letters of the frame.
- **Mixtures.** Heat capacities add. Ratios of heat capacities do not.
- **Scale.** "Hydrogen = 1" in the papers often means oxygen = 16. The difference is 0.8 per cent.
- **Mendeleev and Ramsay.** A letter known from its recipient, and a judgement in print, later withdrawn. Not a public dispute. "The 29th" of February 1895 is printed and impossible.
- **Metargon** was retracted by its authors in 1901.
- **Neon, krypton, xenon.** The ratios of 1898 (1·666, 1·660, 1·655) are of impure samples; the 1·660 is of "metargon". None for xenon.
- **Helium by sound.** The printed 1·863 and 1·74 do not follow from the printed data.
- **222·4** is radium minus helium. The five weighings have the mean 223.
- **Printed slips.** Paper p. 215–216, "70 : 96" for 79 : 96; p. 230, 1·399 for 1·39 (probable); p. 223, 19·88 where the mean is 19·85; p. 238, row 4; Proc. R. Soc. 53, p. 142, row of 27 September; Proc. R. Soc. A 84, p. 550, 222·4 for radium. Do not quote one without the remark.
- **Dates.** Received, read, sheet and issue are different things. The letter of 1892 is dated 24 September and printed on 29 September. Volume A 186 is of 1895; volume A 197 is of 1901.
- **Letters.** Strutt 1924 and Tilden 1918 print them; say "printed in" and give type D for the letter. A memory of the son is type R.
- **No motive** for Dewar, for Ramsay's silence or for Mendeleev's N3, except in the words of a document.
- **Not opened is not missing.** For a source that nobody here read, write nothing about its content.

## Images

Rules in `PIPELINE.md` W1b; candidates in the plan, section 6. Give for each: file page, maker, date, licence as stated, size, and one sentence on what the reader must see.

## Before you report

Run your script. Check that your tags rise in reading order. Search your text for the words of rules 5 and 13. Check each note against its page. Save after each part. Report what is not done.
