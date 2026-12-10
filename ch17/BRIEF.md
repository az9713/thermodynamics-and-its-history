# Shared brief for the chapter 17 agents (step 8)

Folder: `~\Downloads\my_history_book` (call it ROOT). You write only the files your task names.

## The book
One book on heat, steam and atoms, 1662 to 1911. Two threads woven in the same sections: a documented history of the people (ties, rivalry, lives) and a rigorous post-graduate textbook with every step of every proof. The user's words: "the textbook sections should be theoretical and mathematical with every step of every proof worked out. there wont be any qualitative, handwaving description of the science involved. original papers published by the mentioned scientists should be cited." Reader: PhD-level mathematics and classical mechanics; has heard the names of the laws of thermodynamics, but no proof relies on that.

Chapter 17 "Two laws" (1850 to 1851): Rankine, Clausius, Thomson. Plan: `ROOT/CH17-PLAN.md` (read it all; section 3 = the 8 episodes, section 5 = the proofs to add, section 10 = continuity rules). Frame: `ROOT/ch17/CH17-FRAME.md` (the opening question, the notation of the chapter, the results taken from earlier chapters, the numbering). Read it all before you write.

## Sources (do not load whole files; grep, then read line ranges)
- `ROOT/EVIDENCE.md` Part 5: REPORT 5.1 Clausius = lines 5080 to 6288 (symbol table from 5184); REPORT 5.2 Thomson = lines 6289 to 7425 (symbols from 6357); REPORT 5.3 Rankine = lines 7426 to 8769 (symbols from 7514); REPORT 5.4 lives = lines 8770 to 9477. The reports hold page maps: the content of each page of the original paper, with quotes word for word. Find a page with e.g. `grep -n "p\. 503" EVIDENCE.md`.
- `ROOT/LEDGER.md`: ledger rows (claim, class, source, location, type D/R/H, quote) and the 19 tie events E1 to E19. `ROOT/LIVES.md`: life sheets.
- `ROOT/BOOK-DESIGN.md` sections 3.4 (episode), 3.6 (proofs), 3.7 (evidence), 3.11 (template), 3.12 (acceptance check); Part 2 axes P, E, W, O (lines 80 to 196).
- `ROOT/BOOK-SPEC.md` sections 6, 7, 10 (mathematical contract, historical contract, voice).
- Checks of the step 6 agents: `ROOT/code/ch17/step6-checks/`.

## Hard rules
1. Every claim about the past has a note marker `[^n]` adjacent to it. Each note gives: source with original-language title, journal, volume, page (or letter date); type letter **D** (document of the time), **R** (later recollection) or **H** (historian's argument); the ledger row or tie event id if one exists. Only claims with a source and a location in the reports/ledger go into the text. If the record has nothing, write that nothing was found.
2. A tie (two persons act on each other) is shown as an event with date, place and a word-for-word quote. A citation is never shown as a tie. "X read Y's paper" is use of work: say "No personal contact between X and Y was found" where the record says so.
3. No invented dialogue, thought, feeling or motive. A motive only as a quote. Quotes: original language first, then "(translation by this book)" English. English originals need no translation. Quote the first printing, not a reprint (CH17-PLAN section 6).
4. Voice: third person in the history, past tense, with dates; "we" only in proofs; mathematics in present tense; plain US English; no adjective that a document does not support; no hype; no rhetorical phrasing (state numbers, not impressions). No idioms.
5. Every result has a status label in square brackets on its statement line: [definition], [model of the time, later rejected], [axiom], [assumption], [exact theorem with its conditions], [approximation with its range], [derivation inside the model], [derivation with data of other persons], [measured finding], [historical claim], [open or not found], [comparison by this book].
6. Proof standard: every step that a PhD reader cannot do in one elementary operation is written out. Each lemma, assumption and domain condition is stated before use. Forbidden: "it can be shown", "it is easy to see", "obviously", "see another book", exercises that carry a step of a main proof. Two layers: Layer 1 = the original argument with page numbers, in the chapter's notation, each gap named at the step ("Gap: ..."); Layer 2 = the modern proof with each assumption stated, only where Layer 1 has a gap.
7. Every printed number comes from a script you save in `ROOT/code/ch17/` and run. Name the script in a comment `<!-- code: code/ch17/xxx.py -->` next to the number. Each derivation you write gets a SymPy check in the same folder where SymPy can check it; run it; the script must assert and print PASS.
8. Use only the chapter notation of CH17-FRAME.md. Show each original equation once in the author's symbols (with its number and page), then in the chapter's symbols. Number the chapter's equations (17.k) in the block given to you in CH17-FRAME.md; cite earlier results by number. A term or result used before it is defined or proved in this chapter gets a flag: "(proved in chapter n)" or "(defined in §17.k)".
9. Episode form (design 3.4): heading `## 17.k Title`, then the three blocks as running prose with sub-headings `### Situation`, `### Work`, `### Consequence`. No boxes, no separate life pages. The life events of a person go into Situation or Consequence, in the same prose.
10. Markdown with LaTeX: inline `$...$`, display `$$ ... $$` on their own lines, with `\tag{17.k}` for numbered equations. No HTML except comments.

## Your report
End your work with a short report (under 300 words) as your final message: files written, word count, the scripts and whether each printed PASS, each place where the record had no source (what you left out or marked "not found"), and any doubt about a reading.
