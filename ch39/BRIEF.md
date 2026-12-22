# Chapter 39: rules for the writers

Read first, in this order: `CH39-PLAN.md` (your section, and sections 1 to 3, 6 to 13), `ch39/CH39-FRAME.md` (symbols and fixed tags), then your report in `EVIDENCE.md` PART 44. REPORT 44.1 (radiation, Planck, Poincaré) serves 39.2 to 39.5 and 39.8. REPORT 44.2 (Jeans, Perrin, Nernst, Einstein) serves 39.3, 39.5, 39.6 and 39.7. REPORT 44.3 (room) serves 39.1, 39.7 (Kamerlingh Onnes) and 39.9. REPORT 44.4 (lives) serves 39.1 and 39.9 and has the ties and the images. The ledger entries are L39-R, M, O, V in `LEDGER.md`. Read the displays of finished chapters that the frame lists before you cite them.

The page images are in `~/AppData/Local/Temp/claude/s/ch39/` (`matter/pages/pNNN.jpg` for pp. 53–456 of the proceedings; `room/img/lN.jpg` by leaf; `radiation/br/N.jpg` by leaf; `radiation/pl` for Planck; `radiation/po` and `radiation/jp` for Poincaré; `plan/`). They are temporary files; if one is gone, open the page at the link of the report. Page rules: proceedings, leaf = p + 16; Planck February 1911, leaf = p + 17; July 1911, leaf = p − 704; *Annalen* 37, leaf = p − 597; Poincaré's note, leaf = p + 10; memoir, PDF page = p − 4. `code/ch39/plan_numbers.py` holds the numbers of the plan; the scripts in `code/ch39/step6-checks/` hold those of the reports. None of them writes a file.

Do not edit the reports in `.ignore/step6/ch39/`; the copy script then refuses to run. Do not use folders `parts-*` there. Do not run `code/ch35/step6-checks/gibbs/assemble_and_check.py`; it writes a file of Chapter 35. The briefs in PART 44 were written before the research; the reports and the plan are right. The introduction of PART 44 lists old rows with errors. If you find an error in a report, put it in your final message; do not change the shared files.

## Form

- About 5,000 words a section where the content supports it; the plan (section 4) gives the expected lengths. No text for length alone.
- File `ch39/ep39k.md`. Heading `## 39.k Place, date. Title` (no full stop after the number), then `### Situation`, `### Work`, `### Consequence`, `### Notes` with ids `[^39k-n]`.
- Tags only from your own range, **in reading order**. Five tags are fixed in the frame: (39.61), (39.62), (39.181), (39.421), (39.422). They are the first one or two numbered displays of their sections. Number every other display after them as it comes.
- To cite a display of another section of this chapter that is not fixed, write the section and the content ("the accumulation time of §39.5"), with no number. Displays of finished chapters are cited by number. For Chapter 38 cite only its eight fixed tags by number, until the chapter is assembled.
- An equation number of a print goes with its page: "Planck's (18), p. 111".
- One script for each section, `code/ch39/ep39k_name.py`, with the name in the plan. It computes every number of the text and ends with `PASS`.
- Give the original argument, name its gap, then give the modern proof and label it as modern. If this book closes a gap, say "this book's step".
- A measured finding has four items: the measurement equation, the data, the inference, the uncertainty. If the print gives no uncertainty, say so.
- Do not prove again what finished chapters have proved (plan, section 3).
- Each section begins at a dated act and ends at one, with the question that the next section takes up. 39.9 ends the book: it hands over to no section. The print gives no day for the reports and discussions, so 39.3 to 39.7 open with the days of the sessions, 30 October to 3 November 1911 (title page), and with the report as a printed act. Pp. 436–450 have two owners: 39.5 has pp. 436–444 on probability; 39.7 has Einstein's first remark on p. 436 and pp. 445–450.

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

- **Time of the text.** The volume was printed in 1912. The reports have no printed date; Nernst says at the meeting that the reports have been in the members' hands for some time (p. 11). The discussions are edited, and some notes are later (list in the plan, section 9, item 2). Write "in the print of 1912" or "the printed discussion has". Do not write a dialogue as if it were a transcript.
- **Days.** Sessions 30 October to 3 November (title page). Invitation and Rutherford: 29 October to 4 November. Dated on the page: only Solvay's two addresses (30 October, 3 November). Do not give a day to a report or to a discussion.
- **Agreement.** Name the speaker and the page. No vote, no resolution. No camps of chemists and physicists.
- **Three laws of emission.** February 1911: one quantum, rate $\eta n$. July 1911: the whole energy, only at $U=n\varepsilon$, probability $\eta$. January 1912: the law of July, no damping, and $(1-\eta)/\eta=pJ$. The letter $\eta$ is a rate in February and a probability later. The report at Brussels describes a chance of emission and states (18) with no derivation.
- **"Restenergie".** Planck's word of February 1911. "Zero-point energy" is a later name.
- **Which $u$.** First theory: $u=\frac{8\pi\nu^2}{c^3}\bar U$. Second theory: $u=\frac{8\pi\nu^2}{c^3}(\bar U-\frac{\varepsilon}{2})$ (note 2, p. 111). Einstein's (1), p. 409, has three degrees of freedom: $\bar E=\frac{3c^3u}{8\pi\nu^2}$. The print calls this "énergie cinétique moyenne"; it is the whole energy.
- **Letters with two meanings.** $h$ is an edge of Lorentz's box and Planck's constant; in Poincaré it is the total energy. $V$ is the speed of light in several reports. $\sigma$ is the damping decrement in Planck, the constant of total radiation in Warburg, a fluctuation in Einstein. $\eta$ is an energy in Poincaré. $N$ is a molecular field in Langevin. $c$ in Warburg is $c_2$.
- **Lorentz's (39), p. 37.** The print has $\frac52$; the stated premises give $\frac12$. Say what is certain and what is not (plan, section 12, item 1).
- **Einstein, pp. 412–413.** Quote both sentences. Name the premise: (1) with a measured $u$. The theorem of §36.6 has the canonical law as a premise. Neither statement cancels the other.
- **Nernst's report.** "Verification" is Nernst's word (p. 283); "empirically" too (p. 264). The tables from p. 269 were added at the wish of members. Copper: the row printed 22,5 K fits 23,5 K.
- **Theorem debate.** pp. 302–303. Do not prove the counterexamples of §38.2 again.
- **Perrin.** Table on p. 249. Three preferred values in one report: 68,2; 68,5; 67. The diffusion value 69 rests on an approximate step; the exact step gives a factor $8/\pi$; if it applies is not decided by the pages read. One factor of the formula on p. 250 is inverted in print. The thirteen numbers share inputs.
- **Warburg and Rubens.** No uncertainty is printed. Warburg's verdict has two halves; give both. The label "36" on p. 90 is 31,6 µm.
- **Rayleigh.** The letter has no date and no reason for the absence.
- **Poincaré.** Discussion at Brussels, note of 4 December 1911, memoir of January 1912, note on p. 453: four texts. The proof is after the meeting. A finite total gives a point weight at zero energy and nothing more.
- **Letters.** All from secondary pages: write "as quoted by" and name the page. No text of the edition of Einstein's papers in an archive copy.
- **Sommerfeld.** Quote only from pages that were read as images (plan, section 9, item 8). For all other pages: open the image first, or paraphrase and say in the note that the page was read in the machine text of the scan.
- **Not opened is not missing.** German edition of 1914, L. Brillouin's paper, letters on the server at Brussels: write nothing about their content.
- **Later words.** "Third law", "superconductor", "photon", "zero-point energy", "Bohr": not in the voice of 1911. Later knowledge: at most two marked sentences in 39.9.
- **39.9.** Open each cited section of Chapters 1 to 38 before you write its row. Do not write a result that the chapter limits without its limit. No survey, no forecast, no praise.
- **No motive** for any person, except in the words of a document.

## Images

Rules in `PIPELINE.md` W1b; candidates in the plan, section 8. Not allowed: title page and participants page of the proceedings, the group photograph, any portrait of Solvay without a cleared maker, Gallica files, US-only status, CC licences. Allowed: pages of the proceedings whose author died before 1956. Give for each: file page, maker, date, licence as stated, size, and one sentence on what the reader must see.

## Before you report

Run your script. Check that your tags rise in reading order. Search your text for the words of rules 5 and 12. Check each note against its page. Save after each part. Report what is not done.
