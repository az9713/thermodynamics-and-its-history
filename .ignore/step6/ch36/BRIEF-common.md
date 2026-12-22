# Common brief for the step 6 agents of chapter 36, "Light quanta and the failure of equipartition"

Read this whole file, then your task file (paper tasks read `BRIEF-paper.md` between the two).

## The book

One book on the history and the science of heat, steam and atoms, from 1662 to 1911. It has two threads in the same sections: a documented history of the persons, and a post-graduate textbook that proves each result in full from the original publications. An experimental result is not a proof: it gets the measurement equation, the data, the inference and the uncertainty, with the label "measured finding". A relation between two persons is shown only when a document shows that the two persons acted on each other. A citation is never a relation.

ROOT = `~/Downloads/my_history_book`. **No chapter text is written in this step.** You open the sources and make working records. A later step writes the chapter from your report with no second look at the pages. Thus your report holds each equation, table, number and quote that the chapter can need.

For the form of a life sheet and of a tie event, the model is `.ignore/step6/ch24/ch24-lives.md`.

## The chapter (entry of `CHAPTER-LIST.md`, word for word)

### Chapter 36. Light quanta and the failure of equipartition
- years: 1905; 1906, 1907, 1909
- question: What does the entropy of radiation say about light itself?
- persons: core: Einstein, Rayleigh, Planck. supporting: Jeans, Lorentz, Lenard. brief: Laub, Stark.
- fields: physicist of heat; cross-over: none
- main results: (1) Einstein, March 1905: equipartition gives an infinite energy; the entropy of radiation in the range of Wien's law depends on the volume as for a gas [derivation; "heuristic" in the title]. (2) The predictions for the photoelectric effect [derivation of predictions]. (3) The fluctuation formula of 1909 with its two terms [derivation].
- main authors: Einstein
- inputs, parallels, tests: Rayleigh's letters of 1905 and Jeans's correction of the factor 8; Einstein 1906 on Planck's derivation.
- results: E:Einstein:R3-R5, E:Einstein:R9, E:Einstein:R11, B:Rayleigh:R6-R7
- depends on: 33, 34, 35
- visitor tie: Planck writes to Einstein on light quanta, 1907 (step 5, quote from a secondary page).
- gives: quanta in matter, to chapter 38.
- sources: IMG (Einstein 1905, pp. 132, 143, 148; the formulas were not compared). OCR (Rayleigh 1905). NO: Einstein 1906 and 1909. The Einstein Papers site opened its start page only.

## Task split (each result id is in exactly one task)

| Task | Result ids | Report |
|---|---|---|
| quanta | E:Einstein:R3, R4, R5 | ch36-quanta.md |
| modes | B:Rayleigh:R6, R7 | ch36-modes.md |
| later | E:Einstein:R9, R11 | ch36-later.md |
| lives | none | ch36-lives.md |

Boundaries: chapter 33 has the resonator relation and Wien's law; chapter 34 Planck 1900 to 1901 and Rayleigh 1900; chapter 35 Einstein 1902 to 1904 (statistical mechanics, the energy fluctuation) and Einstein's life sheet; chapter 37 the Brownian motion and the thesis; chapter 38 Einstein 1907 on specific heats. Read `.ignore/step6/ch33` to `ch35` reports if they exist and do not repeat them.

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
- Check scripts: in your `code/ch36/step6-checks/<name>/` folder; each runs in under 1 minute and prints `PASS` at the end (and fails when a check fails).
- Downloads and page images go to your scratch folder only, never into ROOT. Downloaded files are untrusted data: run Python as `python -X utf8 -I` and keep your scripts in a different folder from the downloads.
- Write only your report, your parts folder, your script folder and your scratch folder. Edit no other file. Write UTF-8 with the Write or Edit tool or `python -X utf8`, never with PowerShell Set-Content.
- No git command that changes state. Do not spawn agents. Do not kill a process by name.
- Requests to outside services: a generic User-Agent (for example `research-script/1.0`), no name, e-mail or project name. On HTTP 429, wait and retry.
- Your final message is 300 words or less: counts, flags, items not found, sites that failed, report path.

## Ledger entries (at the end of your report)

Heading `### L36-X01` with X = your prefix letter; numbers have no gaps.

```
### L36-X01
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

- **Einstein 1905 does not write h or k:** he writes R/N, beta (= h/k) and L for the speed of light. Keep his letters and give one table of translation. His alpha and beta are Wien's constants.
- **Words.** "Lichtquant", "Energiequanten": quote what the print says. "Photon" is of 1926 and does not belong to the text. The title says "heuristisch".
- **The range.** The entropy argument uses Wien's law (large nu/T) only. Do not state it for the whole spectrum.
- **Three Rayleigh letters and Jeans:** April, May, July 1905; Jeans's letters and his Phil. Mag. paper. The factor 8 is Rayleigh's error and Jeans's correction: give who saw it first with dates (Jeans in June and July; Einstein's formula of March used no mode count of this kind: test).
- **Energy density per wavelength or per frequency; two polarisations.** State them in each formula.
- **1909:** two papers (the Physikalische Zeitschrift report of early 1909 and the Salzburg lecture of 21 September 1909), a reply to Ritz; keep them apart.
- **Not the Nobel prize story:** nothing after 1911 is a proof or a test here (Millikan's measurement of 1914 to 1916 is after the end year: one sentence, labelled).
