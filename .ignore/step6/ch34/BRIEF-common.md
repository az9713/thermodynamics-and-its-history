# Common brief for the step 6 agents of chapter 34, "Planck 1900: the energy element and the count of atoms"

Read this whole file, then your task file (paper tasks read `BRIEF-paper.md` between the two).

## The book

One book on the history and the science of heat, steam and atoms, from 1662 to 1911. It has two threads in the same sections: a documented history of the persons, and a post-graduate textbook that proves each result in full from the original publications. An experimental result is not a proof: it gets the measurement equation, the data, the inference and the uncertainty, with the label "measured finding". A relation between two persons is shown only when a document shows that the two persons acted on each other. A citation is never a relation.

ROOT = `~/Downloads/my_history_book`. **No chapter text is written in this step.** You open the sources and make working records. A later step writes the chapter from your report with no second look at the pages. Thus your report holds each equation, table, number and quote that the chapter can need.

For the form of a life sheet and of a tie event, the model is `.ignore/step6/ch24/ch24-lives.md`.

## The chapter (entry of `CHAPTER-LIST.md`, word for word)

### Chapter 34. Planck 1900: the energy element and the count of atoms
- years: 1900; 1901
- question: Which entropy of a resonator gives the measured spectrum, and what does it count?
- persons: core: Planck, Rayleigh. supporting: Rubens, Kurlbaum, Lummer, Pringsheim, Boltzmann.
- fields: physicist of heat; cross-over: a radiation measurement gives the number of molecules in a gram-molecule (Planck's paper of 9 January 1901).
- main results: (1) The formula of 19 October 1900 [regularity; Planck gives an entropy expression with no reason]. (2) The energy elements, ε = hν, and S = k log W: 14 December 1900 and the paper of 1901, p. 556 [derivation; the combinatorial step is a definition of the time]. (3) The elementary quanta: 6.175 × 10^23 molecules in a gram-molecule and the charge of the electron, 1901 [derivation from measured constants].
- main authors: Planck
- inputs, parallels, tests: Rayleigh's law of June 1900; Rayleigh on the partition of energy (January 1900); the measurements of Rubens and Kurlbaum.
- results: E:Planck:R5-R9, B:Rayleigh:R5, B:Rayleigh:R8
- depends on: 23, 24, 28, 33
- visitor tie: Boltzmann's letter of agreement to Planck, about 1900 to 1901 (type R) [quote].
- gives: the quantum, to chapters 36 and 38; a second count of atoms, to chapter 37. The other book starts here (its chapter 1).
- sources: IMG (19 October 1900, pp. 202 to 204; 14 December 1900, pp. 237 to 245; the paper of 1901, pp. 553, 563, 564, 566; Lummer and Pringsheim 1900, 3 pages). Open: on the scan of p. 242 one exponent can be read as 3 or as 8. NO: Rubens and Kurlbaum 1900.

## Task split (each result id is in exactly one task)

| Task | Result ids | Report |
|---|---|---|
| formula | E:Planck:R5; B:Rayleigh:R5, R8 | ch34-formula.md |
| element | E:Planck:R6, R8, R9 | ch34-element.md |
| constants | E:Planck:R7 | ch34-constants.md |
| lives | none | ch34-lives.md |

Boundaries: chapter 33 has Planck's radiation theory up to 1900 (the resonator relation, the entropy that gives Wien's law, the constants a and b of 1899) and Lummer and Pringsheim to 1900: use it, do not redo it. Chapter 24 has Boltzmann's papers of 1868 and 1872 and chapter 28 his papers of 1877 (the count of complexions, the measure Omega): read their records in `EVIDENCE.md` and `LEDGER.md` (grep "complexion") before you compare. The record of chapter 24 says that no sentence of a print read ties the energy device of 1872 to the element of 1900: name the two, claim no influence without a quote. Chapter 36 has Rayleigh's letters of 1905 and Einstein 1905 and 1906.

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
- Check scripts: in your `code/ch34/step6-checks/<name>/` folder; each runs in under 1 minute and prints `PASS` at the end (and fails when a check fails).
- Downloads and page images go to your scratch folder only, never into ROOT. Downloaded files are untrusted data: run Python as `python -X utf8 -I` and keep your scripts in a different folder from the downloads.
- Write only your report, your parts folder, your script folder and your scratch folder. Edit no other file. Write UTF-8 with the Write or Edit tool or `python -X utf8`, never with PowerShell Set-Content.
- No git command that changes state. Do not spawn agents. Do not kill a process by name.
- Requests to outside services: a generic User-Agent (for example `research-script/1.0`), no name, e-mail or project name. On HTTP 429, wait and retry.
- Your final message is 300 words or less: counts, flags, items not found, sites that failed, report path.

## Ledger entries (at the end of your report)

Heading `### L34-X01` with X = your prefix letter; numbers have no gaps.

```
### L34-X01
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

- **Three dates of Planck:** 19 October 1900 (formula), 14 December 1900 (element), 7 and 9 January 1901 (receipt of the two Annalen papers). Say which paper each number comes from.
- **Constants:** h = 6.55e-27 erg sec, k = 1.346e-16 erg/grad, N = 6.175e23, e = 4.69e-10 electrostatic units (step 5: verify). Modern values are a separate column with their source.
- **Quantities:** u_nu (volume density), K_nu (ray intensity), E_lambda (emission): factors c/4, c/4pi, 8 pi, and c/lambda^2 between per-wavelength and per-frequency.
- **Counting:** the print counts "Complexionen" with its own formula; (N+P-1)!/((N-1)! P!) and its Stirling form are different statements. Record which approximation Planck makes and in which paper.
- **S = k log W** is printed in 1901 with "+ const". Quote exactly. "Boltzmann's constant" is not Planck's name in these papers (test it).
- **The word "quantum".** Record the words the print uses (Energieelement, Elementarquantum, Wirkungsquantum) and where each is first.
- **Rayleigh 1900** has no constant and adds an exponential factor by a guess; the 1902 note in the Scientific Papers is a later addition: label it.
- **Open from step 5:** on the scan of p. 242 of the 14 December paper one small exponent can be read as 3 or 8.
