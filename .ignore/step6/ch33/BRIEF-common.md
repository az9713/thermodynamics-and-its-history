# Common brief for the step 6 agents of chapter 33, "Radiation and the second law"

Read this whole file, then your task file (paper tasks read `BRIEF-paper.md` between the two).

## The book

One book on the history and the science of heat, steam and atoms, from 1662 to 1911. It has two threads in the same sections: a documented history of the persons, and a post-graduate textbook that proves each result in full from the original publications. An experimental result is not a proof: it gets the measurement equation, the data, the inference and the uncertainty, with the label "measured finding". A relation between two persons is shown only when a document shows that the two persons acted on each other. A citation is never a relation.

ROOT = `~/Downloads/my_history_book`. **No chapter text is written in this step.** You open the sources and make working records. A later step writes the chapter from your report with no second look at the pages. Thus your report holds each equation, table, number and quote that the chapter can need.

For the form of a life sheet and of a tie event, the model is `.ignore/step6/ch24/ch24-lives.md`.

## The chapter (entry of `CHAPTER-LIST.md`, word for word)

### Chapter 33. Radiation and the second law
- years: 1893; 1860, 1879, 1884, 1894, 1896, 1897, 1899
- question: What do the two laws alone say about the radiation in a closed cavity?
- persons: core: Wien, Boltzmann, Planck. supporting: Kirchhoff, Stefan, Paschen, Lummer, Pringsheim, Bartoli.
- fields: physicist of heat; cross-over: none
- main results: (1) Wien's displacement law, 1893 [derivation]. (2) Wien's law of distribution, 1896 [model of the time; it fails at long waves]. (3) Planck's resonator, its entropy, and the two constants a and b of 18 May 1899, b = 6.885 × 10^−27 [derivation; definition].
- main authors: Wien, Planck
- inputs, parallels, tests: Kirchhoff's law (1860); Stefan's regularity (1879) and Boltzmann's derivation of it (1884); Paschen's curves (1896, 1897); Lummer and Pringsheim (1899).
- results: D:Boltzmann:R13, E:Planck:R3-R4
- depends on: 18, 24, 28, 31
- visitor tie: Planck and Boltzmann, dispute in the Berlin Academy on irreversible radiation, 1897 to 1898 [quote].
- gives: a law that fails at long waves, to chapter 34.
- sources: IMG (Planck 1899, pp. 479 and 480). OCR (Boltzmann 1884; Wien 1893). NO: Kirchhoff 1860; Stefan 1879; Lummer and Pringsheim; Verh. DPG vol. 1.

## Task split (each result id is in exactly one task)

| Task | Result ids | Report |
|---|---|---|
| laws | D:Boltzmann:R13 | ch33-laws.md |
| wien | none (step 5 has no result ids for Wien, Paschen, Lummer and Pringsheim; its rows on them are copied into the task; main results 1 and 2 are yours) | ch33-wien.md |
| planck | E:Planck:R3, R4 | ch33-planck.md |
| lives | none | ch33-lives.md |

Boundaries: chapter 31 has Planck's second law to 1897 and Boltzmann's replies on irreversibility of 1895 to 1897 (H-curve, Zermelo, Lectures on Gas Theory). Chapter 34 starts with Planck's paper of 19 October 1900. Read `.ignore/step6/ch31/` if it has files, and do not repeat its work.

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
- Check scripts: in your `code/ch33/step6-checks/<name>/` folder; each runs in under 1 minute and prints `PASS` at the end (and fails when a check fails).
- Downloads and page images go to your scratch folder only, never into ROOT. Downloaded files are untrusted data: run Python as `python -X utf8 -I` and keep your scripts in a different folder from the downloads.
- Write only your report, your parts folder, your script folder and your scratch folder. Edit no other file. Write UTF-8 with the Write or Edit tool or `python -X utf8`, never with PowerShell Set-Content.
- No git command that changes state. Do not spawn agents. Do not kill a process by name.
- Requests to outside services: a generic User-Agent (for example `research-script/1.0`), no name, e-mail or project name. On HTTP 429, wait and retry.
- Your final message is 300 words or less: counts, flags, items not found, sites that failed, report path.

## Ledger entries (at the end of your report)

Heading `### L33-X01` with X = your prefix letter; numbers have no gaps.

```
### L33-X01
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

- **Which quantity.** Emission intensity of a surface, energy density in the cavity, and intensity of one polarised ray differ by factors (c/4, c/4pi, 2). Per wavelength and per frequency differ by c/lambda^2. State for each formula which quantity it is, in the words of the print, before you compare two formulas.
- **Letters that change meaning.** Planck's b of 1899 (the later h) is not the b of Wien's displacement law lambda_m T. Planck's a is the later h/k. psi, u, rho, E, J, K are different in different papers.
- **Units.** lambda in mu (10^-3 mm); temperature "absolute" in degrees Celsius; Gaussian electromagnetic units in Planck.
- **Dates.** A Sitzungsberichte volume has a session date and an issue date. Planck's five communications run from February 1897 to May 1899. Wien 1896 and Paschen 1896 are close in time: record each printed date before you state who came first.
- **Stefan 1879 is a regularity from the data of other persons** (Tyndall, Dulong and Petit and others: test it). Do not call it a measurement of Stefan.
- **Stability of names.** "Black body", "Hohlraum", "Wien's law" and "displacement law" have first uses; do not give a print a name that it does not use.
