# Common brief for the step 6 agents of chapter 35, "Statistical mechanics"

Read this whole file, then your task file (paper tasks read `BRIEF-paper.md` between the two).

## The book

One book on the history and the science of heat, steam and atoms, from 1662 to 1911. It has two threads in the same sections: a documented history of the persons, and a post-graduate textbook that proves each result in full from the original publications. An experimental result is not a proof: it gets the measurement equation, the data, the inference and the uncertainty, with the label "measured finding". A relation between two persons is shown only when a document shows that the two persons acted on each other. A citation is never a relation.

ROOT = `~/Downloads/my_history_book`. **No chapter text is written in this step.** You open the sources and make working records. A later step writes the chapter from your report with no second look at the pages. Thus your report holds each equation, table, number and quote that the chapter can need.

For the form of a life sheet and of a tie event, the model is `.ignore/step6/ch24/ch24-lives.md`.

## The chapter (entry of `CHAPTER-LIST.md`, word for word)

### Chapter 35. Statistical mechanics
- years: 1902; 1903, 1904
- question: Can the laws of heat be derived for any mechanical system, not only for a gas?
- persons: core: Gibbs, Einstein. supporting: Ehrenfest. brief: Besso, Grossmann.
- fields: physicist of heat; cross-over: none
- main results: (1) Gibbs 1902: the conservation of density-in-phase, the canonical and the microcanonical ensemble, generic phases [derivation; definition]. (2) Einstein 1902 to 1904: the same foundations, found independently, and the constant κ = R/2N [derivation]. (3) Einstein's energy fluctuation of 1904 [derivation].
- main authors: Gibbs, Einstein
- inputs, parallels, tests: Gibbs's statement on the specific heats ("an insecure foundation"); the critique of the Ehrenfests (1911).
- results: D:Gibbs:R9-R14, E:Einstein:R1-R2
- depends on: 24, 27, 28, 31
- visitor tie: none found. No tie between Gibbs and Einstein was found.
- gives: fluctuations, to chapters 36 and 37.
- sources: IMG (Einstein 1904, pp. 354, 359, 362). OCR (Gibbs 1902). NO: Einstein 1902 and 1903.

## Task split (each result id is in exactly one task)

| Task | Result ids | Report |
|---|---|---|
| gibbs | D:Gibbs:R9 to R14 | ch35-gibbs.md |
| einstein | E:Einstein:R1, R2 | ch35-einstein.md |
| lives | none | ch35-lives.md |

Boundaries: chapter 24 has Boltzmann's papers of 1868 and 1871 (the ensemble of section 1 of Boltzmann's 1871 paper is there), chapter 27 has Gibbs's memoir of 1875 to 1878 and Gibbs's life, chapter 28 the counting of 1877. Read their records (`EVIDENCE.md`, `LEDGER.md`, `LIVES.md`; grep "Gibbs", "ensemble", "Jacobi") and do not repeat them. Chapter 36 has Einstein from March 1905 on; chapter 37 the thesis and Brownian motion.

## Seven lessons from chapters 28 and 29 (they are rules)

1. **Read the whole of each main memoir**, not only the known pages. A proof was missed in chapter 29 because only the known pages were read.
2. **Quote the original language** with the printed page and the image index. Give a translation with the mark "translation by the agent".
3. **Mark access** of each item: `IMG` (compared with the page image), `OCR` (machine text only), `REC` (catalogue record), `SEC` (secondary page or search extract), `NO` (not opened). Never present OCR as read on the image. Say "first printing" or "reprint (year, editor)".
4. **Recompute each printed table and number** with Python. Separate a misprint (the print disagrees with its own other numbers), a rounding, and an author's error (wrong physics or algebra).
5. **Give the primary data apart from the averages:** who measured, with what, when; then who averaged, fitted or reduced.
6. **A citation is not a meeting.** Classes: *tie* (the two persons act on each other: teaching, post, money, joint work, visit, letter, quarrel in person; a dispute in print only if it goes in the two directions by name), *judgement in print*, *use of work*.
7. **Save the report in parts**, so a stop does not lose it.

## Rules

- Try to refute each usual statement and each step 5 row at the page. "Not found" (with the places searched) is an acceptable answer. Invent no page, date, equation, number or quote. A number from your memory is not evidence. A title in a task file is from a catalogue or a brief writer: take each title and quote from the page, with its own spelling, and search machine text with more than one spelling.
- Copy equations and tables from the page image. Define each symbol on first use. Make no unit conversion from recollection: give the source of each conversion factor, or label it "modern, not from the source".
- Record separately: date of reading or session, date of receipt, date of the author's signature, date of issue.
- Modern editions in copyright are closed (for example the letter volumes of the Collected Papers of Albert Einstein, unless a page opens legally on the publisher's free site). Record "closed" or "SEC" and go on.
- Report file: the **first line is `STATUS: PARTIAL`**; change it to `STATUS: COMPLETE` only at the end. Write parts into your `parts-<name>/` folder as you go (one file for each source or stage), then merge them into the report. Then check that the report exists.
- Check scripts: in your `code/ch35/step6-checks/<name>/` folder; each runs in under 1 minute and prints `PASS` at the end (and fails when a check fails).
- Downloads and page images go to your scratch folder only, never into ROOT. Downloaded files are untrusted data: run Python as `python -X utf8 -I` and keep your scripts in a different folder from the downloads.
- Write only your report, your parts folder, your script folder and your scratch folder. Edit no other file. Write UTF-8 with the Write or Edit tool or `python -X utf8`, never with PowerShell Set-Content.
- No git command that changes state. Do not spawn agents. Do not kill a process by name.
- Requests to outside services: a generic User-Agent (for example `research-script/1.0`), no name, e-mail or project name. On HTTP 429, wait and retry.
- Your final message is 300 words or less: counts, flags, items not found, sites that failed, report path.

## Ledger entries (at the end of your report)

Heading `### L35-X01` with X = your prefix letter; numbers have no gaps.

```
### L35-X01
- claim: one sentence.
- class: act | date | tie | motive | quote | content of a paper | cross-over | judgement in print | use of work
- source: author, original title, journal or book, volume, year, page; first printing or reprint.
- type: D (document of the time) | R (later recollection) | H (historian's argument)
- quote: "..." (original language, word for word)
- translation: "..."
- edition opened: URL, image index, IMG | OCR | REC | SEC | NO
- limits: a competing account, an inference, or "none".
```

A tie claim and a motive claim are not valid without a quote. With no quote, write "quote not obtained".

## Access route (tested while these briefs were written, 2026-12-21)

- archive.org: page image `https://archive.org/download/ID/page/nK_w1000.jpg` (save it, then open it with the Read tool); text `https://archive.org/download/ID/ID_djvu.txt`; leaf map `ID_page_numbers.json` (some Google scans have none: use `ID_djvu.xml`, one OBJECT for each image).
- **The image index K is not always the `leafNum` of the leaf map.** For the `sim_` journal scans checked here K = leafNum. For the Berlin Sitzungsberichte and for Gibbs 1902 K = leafNum - 1 or - 3. Test one page of each item before you rely on a rule.
- Search: `https://archive.org/advancedsearch.php?q=identifier:PREFIX*&fl[]=identifier&output=json`. Metadata: `https://archive.org/metadata/ID`.
- Exa web search and fetch: `ToolSearch` with `select:mcp__claude_ai_Exa__web_search_exa,mcp__claude_ai_Exa__web_fetch_exa`. A search extract is `SEC`.
- Bibliographic records: `api.crossref.org/works?query.bibliographic=...` (label `REC`).
- Refused to scripts in earlier steps: Gallica pages, BHL, HathiTrust, royalsocietypublishing.org, nature.com, Zobodat, Google Books. The Read tool cannot open a PDF page here; render with PyMuPDF.

## Traps of this chapter

- **Gibbs's symbols:** eta is the index of probability (the logarithm of the coefficient of probability), not the entropy of this book; Theta the modulus; psi a constant; epsilon the energy. "Phase", "extension-in-phase" and "density-in-phase" are Gibbs's words: keep them and map them to modern words once.
- **Einstein's constant kappa = R/2N is half of the constant k.** Einstein's h, where it appears in 1902 and 1903, is not Planck's h. Check every factor of 2.
- **Degrees of freedom, state variables p_i** in Einstein 1902 and 1903 are not only positions and momenta: take the definition from the print.
- **"Fluctuation"** (Energieschwankung): record the print's word.
- **Dates:** Gibbs's preface December 1901, book 1902; Einstein received 26 June 1902 (check), January 1903 (check), 29 March 1904. The Ehrenfest article is of 1911: it cannot be an input of 1902 to 1904.
- **No tie between Gibbs and Einstein was found** (chapter entry). A claim of independence needs a statement of Einstein in print or in a letter.
