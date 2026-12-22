# Chapter 38: rules for the writers

Read first, in this order: `CH38-PLAN.md` (your section, and sections 3, 6 to 13), `ch38/CH38-FRAME.md` (symbols and fixed tags), then your report in `EVIDENCE.md` PART 43. REPORT 43.1 (Nernst's memoir, ammonia) serves 38.2, 38.3, 38.5 and 38.9. REPORT 43.2 (Weber, Einstein) serves 38.1, 38.4, 38.7 and 38.9. REPORT 43.3 (Nernst, Eucken, Koref, Lindemann) serves 38.6 to 38.9. REPORT 43.4 (lives) has the sheets, the ties and the images. The ledger entries are L38-T, H, M, V in `LEDGER.md`. Read the displays of finished chapters that the frame lists before you cite them.

The scans are in `~/AppData/Local/Temp/claude/s/ch38/` (folders theorem, coldmeasure, heats, lives). They are temporary files; if one is gone, open the page at the link of the report. Page rules: memoir of 1906, leaf = p + 6; Weber part 1, leaf = p − 321; *Annalen* 22, leaf = p + 9; 34 (pp. 170–174), leaf = p + 11; 35, leaf = p − 613; 36, leaf = p − 205; Berlin academy 1910, leaf = p + 42; 1911: lecture of January, leaf = p + 16, paper III, leaf = p + 30, paper V, leaf = p + 48; Eucken, leaf = p − 569; Lindemann 1910, leaf = p − 609. `code/ch38/plan_numbers.py` holds the numbers of the plan; the scripts in `code/ch38/step6-checks/` hold those of the reports. None of them writes a file.

Do not edit the reports in `.ignore/step6/ch38/`; the copy script then refuses to run. Do not use folders `parts-*` there. Do not run `code/ch35/step6-checks/gibbs/assemble_and_check.py`; it writes a file of Chapter 35. The briefs in PART 43 were written before the research; the reports and the plan are right. The introduction of PART 43 lists old rows with errors.

## Form

- About 5,000 words a section where the content supports it; the plan (section 4) gives the expected lengths. No text for length alone.
- File `ch38/ep38k.md`. Heading `## 38.k Place, date. Title` (no full stop after the number), then `### Situation`, `### Work`, `### Consequence`, `### Notes` with ids `[^38k-n]`.
- Tags only from your own range, **in reading order**. Eight tags are fixed in the frame: (38.61), (38.62), (38.121), (38.181), (38.301), (38.361), (38.362), (38.421). They are the first one or two numbered displays of their sections. Number every other display after them as it comes.
- To cite a display of another section of this chapter that is not fixed, write the section and the content ("the error at the midpoint in §38.1"), with no number. Displays of finished chapters are cited by number.
- An equation number of a print goes with its page: "Einstein's (8), p. 186".
- One script for each section, `code/ch38/ep38k_name.py`, with the name in the plan. It computes every number of the text and ends with `PASS`.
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

- **Signs.** Nernst's $A$ and $U$ are given out: $A=-\Delta F$, $U=-\Delta E$. Then $dU/dT=-\Delta C$. In Chapters 27 and 29 $U$ is the internal energy, and van 't Hoff's work is $W$. Nernst's $K$ of 1905 is left side over right side.
- **Per what.** Say each time: per gram (Weber's $\gamma$, Nernst's $c$), per gram-atom ($C$), per gram-molecule. For KCl and NaCl the printed atomic heat is half of the molar heat. Weber's $\gamma$ times 12 is Einstein's $c$.
- **$\beta$.** In the prints of 1907 to 1911 it is $h/k$. Use $\theta=\beta\nu$. $1/(kT)$ is never written $\beta$ in this chapter. In the memoir of 1905 $\beta$ is a coefficient of a heat; write $\beta_1$.
- **$C$.** Heat capacity here; Nernst's chemical constant is $C_i$; Einstein's pure number of 1911 (p. 687) needs its own words.
- **The postulate.** (8), p. 5, sets two limits equal. It does not say "= 0". Both zeros follow with the two laws; the proof without a power series is this book's step, with its premise. $A=U$ at zero is not the postulate.
- **"= 0" by year.** 1905: not in (8); pp. 6-7 of the memoir draw both zeros from (8) and the power series, in words (corrected 2026-12-22 from the page images). II, p. 276 (February 1910): both limits "= 0". *Annalen* 36, p. 435 (1911): (6) = 0 as a fact, (7) as an equality with a high probability.
- **1,5 cal.** The memoir gives every solid 1,5 cal at the absolute zero, as provisional. In 1911 Nernst writes that zero seemed "nicht unwahrscheinlich" at that time. Report the second as a statement of 1911.
- **Two directions.** Vanishing heats do not give the theorem ($F-kT$). The theorem does not give vanishing single heats (1,5 cal and additivity). It gives $\Delta C\to0$.
- **Tests of 1905.** They test the postulate together with estimated constants. Printed values that do not follow: ammonia 893 (871), nitric oxide 1624 and 1898 (1526 and 1770).
- **Diamond.** Print: 11,0 µm. $\theta$ is about 1325 K, and this number is the book's. "1300 K" is not printed. "9,6638" is a misprint for 0,6638. Weber's 247 degrees is 257; so Einstein's 520,0 K is 530 K. The numbers came through Landolt and Börnstein.
- **The correction of March 1907** withdraws an unconditional absorption at 11 µm. It does not withdraw the formula or the fit.
- **Ammonia.** Volume percent, fraction and $K_p$ are three things. The dispute has Haber, Le Rossignol, Nernst and Jost. Who reached equilibrium stays open. "Humiliation" is a word of historians, and it is disputed. The four papers are known from machine text: numbers and paraphrase only, until the lead says that the page images are read.
- **Motive.** Nernst names the heat theorem as the occasion (*Annalen* 36, p. 395, print of 1911; II, p. 276, print of 1910 for the test). Give each with its year. Not "to test Einstein".
- **The visit.** March 1910, before the 16th, after the paper of 17 February. No document states a purpose. Einstein writes "glänzend" in the letter; Nernst prints "qualitativ". The letter: only the open printing of Eckert and Pricha 1984. The letter to Schuster: "March 1910".
- **HOLD.** Any text in `LEDGER.md` or `LIVES.md` with "HOLD: archive copy" is not used, not quoted and not paraphrased.
- **1910 and 1911.** One lead run, two values: 5,61 (rise 1,195°) and 5,50 (1,219°). The thermometer changed. Never put values of the two years in one table column.
- **Lead is weak.** One frequency misses the coldest lead point by a factor 1.07, copper by 8.5. Do not use lead as the example of the failure.
- **Two-term formula.** Found "durch Probieren" (V, p. 496); then an assumption of half quanta (p. 500) that the authors do not derive from mechanics. First print not settled. KCl at 26,9 K: print 0,70, formula 0.95. NaCl at 83,4 K: print 3,61, formula 3.55. Do not reprint these two without a note.
- **1911, p. 688.** $N^{1/3}$ is printed 1,9·10⁷; for $N=7\cdot10^{23}$ it is 8.9·10⁷. The page does not decide between misprint and slip.
- **Sum over the neighbors.** 26/3 in the first paper of 1911, 10 in the second. The ratio is 0.70 with 10 and 0.75 with 26/3.
- **Priority.** Madelung, as Einstein's own note states it. Sutherland's calculated wavelengths are 8 times the measured ones.
- **Lindemann.** The doctorate with Nernst rests on later sources. Say so.
- **Nernst asserts.** For (6) and (7) as results of quantum theory the print cites three papers that nobody here read.
- **Later words.** "Third law", "Debye temperature", "phonon", "zero-point energy": not in the voice of 1905 to 1911. Debye 1912 and Planck of 16 December 1911: one labeled sentence each, in 38.9 only.
- **Other chapters.** §36.6 owns the mean energy and the uniqueness of the weights. Chapter 39 owns Brussels, its reports, and $h\nu/2$. Do not name that term in 38.4.
- **No motive** for any person, except in the words of a document.
- **Not opened is not missing.** For a source that nobody here read, write nothing about its content.

## Images

Rules in `PIPELINE.md` W1b; candidates in the plan, section 8. No Gallica files, no US-only status, no CC licences. Give for each: file page, maker, date, licence as stated, size, and one sentence on what the reader must see.

## Before you report

Run your script. Check that your tags rise in reading order. Search your text for the words of rules 5 and 12. Check each note against its page. Save after each part. Report what is not done.
