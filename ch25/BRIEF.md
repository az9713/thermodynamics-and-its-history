# Chapter 25: rules for the writers (rewrite of 2026-12-22)

The first version of this chapter was short. The rewrite brings it to the depth of Chapters 28 to 39. Section numbers, subjects and order stay.

Read first, in this order: `CH25-PLAN.md` section 11 (your section 11.k in full, then 11.9 to 11.13), section 4 of the same file, `ch25/CH25-FRAME.md` (symbols), your section in `ch25/chapter25.md` (the present reader text, with all repairs; the old files `ep25k.md` do not have them), then the rows of the reports that the plan names. The reports are `.ignore/step6/ch25/ch25-forerunners.md` (F), `ch25-table.md` (T), `ch25-predict.md` (P), `ch25-lives.md` (L). Where the plan and a report differ, follow the plan. Defects that the reviews found (`ch25/REVIEW-A.md`, `REVIEW-B.md`, `FIXES.md`) must not return.

The scans are in `~/AppData/Local/Temp/claude/s/ch25/` (folders forerunners, table, predict, lives). If a page is gone, open it at the link of the report. If a site refuses a request, do not go around it with another tool. No Gallica pictures.

New source work: item 11.13 "needed" of your section is yours. Write what you found, with page, link and access (image or machine text), in `.ignore/step6/ch25/late-25k.md`. If you cannot open a page, leave the claim out and say so in your report. Do not edit the four reports.

## Form

- The plan gives the expected length. No text for length alone, and no proof step left out to save length.
- Write `ch25/ep25k.md` new (it replaces the old file). Keep good sentences and all correct numbers of the present text; you are not bound to its order. Heading `## 25.k Date, place. Title` (no full stop after the number), then `### Situation`, `### Work` with numbered `#### 1. Heading`, `### Consequence`, `### Notes` with ids `[^25k-n]`.
- Do not write figure blocks. The images are placed later. You may name a picture's content in the text.
- Tags `\tag{25.n}` only from the range of your section (60 numbers: 25.1 has 1 to 60, 25.2 has 61 to 120, and so on), consecutive in reading order. Number each display that the text uses again.
- To cite a display of another section of this chapter, write the section and the content ("the relation of weight and valence in §25.3"), with no number. Displays of finished chapters are cited by number.
- One script, `code/ch25/ep25k_name.py` (keep the present file name; rewrite the file). It computes every number of the text, writes no file, runs in less than 60 seconds and ends with `PASS`. No absolute path in it.
- Do not touch `code/ch25/build_html.py`, `xref_check.py` and `symbol_scan.py`: later chapters load them.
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

## Decisions for this rewrite

- The full table of 1869 (Russian form, p. 70) is in §25.3, with tellurium 128 (question mark) before iodine 127 and the recurrence along the list of weights. Chapters 32 and 39 cite §25.3 for these facts. §25.4 prints only the differences of the German form and the count of inversions.
- One owner for each subject: table 11.9 of the plan. The other sections only recall it.
- Valence, the multiplier in $A=zE$, is $z$ in all sections. $E$ is only the equivalent. The height on the cylinder in §25.1 is $y$. The set of entries in §25.3 gets another letter. Temperatures in degrees Celsius are $t$.
- §25.8 carries the question to Chapter 26: when do two distinct appearances belong to one substance. The present closing join stays true.
- Argon and the later group without compounds: no hint in the voice of 1869 to 1889. One labeled later sentence is allowed in §25.8.

## Source and data conflicts

- The sheet and its attribution to 17 February OS, the meeting on 6 March OS, and the German abstract belong to separate events.
- The German and Russian 1869 versions differ in wording and in entries. The 1889 lecture is later testimony. Preserve the difference between the three records.
- Keep ordinals, counts of occupied cells, counts of element symbols, and values of atomic weights distinct. In particular, 66 printed cells include four anonymous numbers and one double entry.
- Newlands's 1864 value 73 survives in the 1884 reprint consulted in OCR. Treat the 1866 Chemical Society discussion as a documented encounter among participants. Characterizations of the reception require their own evidence.
- The K68 reprint of Meyer and Mendeleev supplies image readings. The earlier Annalen readings in the existing reports came from HathiTrust text view. Keep the editions distinct in each note.
- The gap weight and a numerical estimate produced by an explicit interpolation model are two different data columns. Mendeleev supplied a chemical judgment involving several analogues.
- Gallium 4.7 and 5.935 are separated by two published determinations. Predictions 6.0 and 5.9 are from different publications. Use true mass, density, temperature and chemical-form units from each print.
- In the germanium comparison, 1.9 at 0 °C and 1.887 at 18 °C are measurements or predictions with different reference conditions. The 100 °C estimate was qualified in the prediction. Preserve 86 °C and the difference of 14 °C.

## Traps

Section 11.11 of the plan. They bind all writers.

## Before you report

Run your script and `python -X utf8 -B code/ch25/tag_check.py`. Search your text for the words of rules 5 and 12. Check each quotation against its page image and each note against its page. Save after each part. Final message, at most 15 lines: word count, tags, notes, what is not done, what another section must know.
