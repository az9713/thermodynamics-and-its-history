# Common brief for the step 6 agents: chapter 31, "The second law: a principle or a probability"

You do source research (stage S6b of `PIPELINE.md`). You write no chapter text. ROOT = `~/Downloads/my_history_book`.
Read this file first, then `BRIEF-paper.md` (paper tasks only), then your `TASK-<name>.md`, all in `ROOT/.ignore/step6/ch31/`. Read `ROOT/HANDOFF.md` lines 1 to 75 (the rules of the book) and the Chapter 31 entry in `ROOT/CHAPTER-LIST.md`.

## The book

One book on the history and the science of heat, steam and atoms, 1662 to 1911, with two threads in the same sections: a documented history of the persons (lives, joint work, letters, quarrels), and a post-graduate textbook that proves each result in full from the original publications. An experimental result is not a proof: it gets the measurement equation, the data, the inference and the uncertainty, with the label "measured finding". A relation between two persons is shown only when a document shows that the two persons acted on each other. A citation is never a relation.

## The chapter

Chapter 31, "The second law: a principle or a probability" (1887; 1879, 1889, 1890, 1894, 1895, 1896, 1897, 1898). Question: is the increase of entropy exact, or only very probable?
- Core persons: Planck, Boltzmann. Supporting: Ostwald, Zermelo, Poincaré, Culverwell, Burbury, Helmholtz, Kirchhoff. Brief: Helm, Schütz.
- Main results: (1) Planck's statement of the second law and his entropy principle, 1879 to 1897. (2) Boltzmann's answers of 1895 to 1897: the H-curve, the "molecular-disordered" state, the improbable start of the world. (3) The H-theorem of the Lectures on Gas Theory, 1896 and 1898, under a stated assumption.
- Inputs: Poincaré's recurrence theorem (1890) and Zermelo's objection (1896); the letters in Nature of 1894 and 1895; Clausius's last gas theory, edited by Planck.
- Depends on chapters 18 (entropy), 24 (H-theorem of 1872), 26, 28 (Loschmidt's reversal, Thomson 1874, complexions of 1877). Do not redo them: grep `ch24/` and `ch28/` and `EVIDENCE.md` Parts for these chapters and take only the reference.
- Gives: Planck's wish for an exact second law, to chapter 33.

| Task | Result ids (each id is in one task only) | Report | Ledger |
|---|---|---|---|
| planck | E:Planck:R1, D:Clausius:R11 | ch31-planck.md | L31-P |
| recurrence | D:Boltzmann:R14, D:Boltzmann:R15, D:Boltzmann:R16, D:Boltzmann:R17 | ch31-recurrence.md | L31-R |
| gastheory | D:Boltzmann:R18, D:Boltzmann:R19, D:Boltzmann:R20, D:Boltzmann:R21 | ch31-gastheory.md | L31-G |
| lives | none | ch31-lives.md | L31-V |

The step 5 rows are in `EVIDENCE.md` `## REPORT 4.2` (Planck, from line 1915) and `## REPORT 4.7` (Boltzmann, Clausius, from line 3992); grep the ids' person and `R14 |` to `R21 |`.

A later step writes the chapter from your report with no second look at the pages. Your report must hold each table, number, equation and quote that the chapter can need.

## Lessons from chapters 28 and 29 (each one is a rule)

1. Read the WHOLE of each main memoir of your task, not only the pages that the inventory names. A proof was missed in chapter 29 because only the known pages were read.
2. Quote in the original language, word for word, with the printed page and the image (item and leaf). Give an English translation marked "translation by the agent".
3. Mark the access of each item: `IMG` (compared with the page image, word for word or symbol for symbol), `OCR` (machine-read text only), `REC` (catalogue record), `SEC` (secondary page or search extract), `NO` (not opened). Never present OCR as read on the image. The OCR damages formulas and numbers (example: it gave "27/64" where the page has "√(27/64)").
4. Recompute each printed table, row by row. Separate three cases: a misprint, a rounding, an error of the author. Say what decides the case.
5. Give the primary data (who measured, when, in which print) apart from the averages and normalizations (who computed them).
6. A citation is not a meeting. A printed use of a number is "use of work", not a tie.
7. Save the report in parts, in `parts-<name>/`, as you go, so that a stop loses nothing. Then merge the parts into the report file.
8. Ledger entries are headings `### L31-X01`, `### L31-X02`, ... (X = the letter of your task), two digits, no gaps, no repeats.
9. The FIRST line of the report file is `STATUS: PARTIAL` (no heading above it). Change it to `STATUS: COMPLETE` only at the end.
10. Each check script runs in less than one minute, needs no network, and ends by printing `PASS`.
11. Web requests use a generic User-Agent (`research-client`). Put no name, e-mail address or project name of the user in a request. On HTTP 429 wait (20 s or more) and try again.

## Labels for each claim in the report

definition; model of the time; exact theorem (with its conditions); approximation (with its range); measured finding; historical claim; open / not found. For a historical claim add the type: D (document of the time), R (later recollection), H (historian's argument).

## Rules

1. Try to refute. Test each usual statement, each row of the step 5 inventory and each line of the chapter entry at the page. A wrong entry has a higher cost than an empty entry.
2. Invent nothing. No page number, date, equation, number or quote from memory. Write "not found".
3. Copy each table and equation from the page image. Define each symbol at its first use. A later edition or a translation is a distinct witness: name it.
4. Do not edit any file other than your report, your parts folder and your script folder. Downloads and page images go to your scratch folder, never into ROOT.
5. No git command that changes state. Do not start agents. Do not kill a process by name.
6. Write UTF-8 with the Write or Edit tool, or with `python -X utf8`. Never with PowerShell Set-Content.
7. Final message: 400 words or less: counts, flags, items not found, sites that failed, path and size of the report.

## Traps of this period

- **"Probability" and "disorder" are words of the time.** "molekular-ungeordnet" is defined by Boltzmann through the validity of the collision formula (Gastheorie I, pp. 20–22): quote, and do not replace it with "molecular chaos" without saying so.
- **The name H.** Boltzmann wrote E in 1872; the letter H and the "H-curve" come later. Date each name from a page.
- **Entropy.** Planck's entropy principle of 1887 to 1897 is phenomenological; do not put Planck's counting of 1900 into these texts.
- **Recurrence.** Poincaré's theorem needs a bounded phase space and a measure-preserving flow; it says "almost every" initial state and gives no time. A time estimate is a separate calculation with its own assumptions.
- **English letters.** Nature letters are short and answer each other: record each letter's date of writing, date of issue, and the letter that it answers.
- **Reprints.** Boltzmann, Wissenschaftliche Abhandlungen vol. 3 (1909), Planck, Physikalische Abhandlungen und Vorträge (1958, in copyright) are later witnesses: name them.
- **Step 5 traps.** The archive.org record for Nature 51 p. 78 (`paper-doi-10_1038_051078b0`) is Culverwell's letter; Burbury's letter on p. 78 was not found. In the OCR of Planck's "Gegen die neuere Energetik" (1896) no living opponent is named: a two-way dispute with Ostwald is not yet shown.
- **Dates.** A volume year, an issue date, a dateline and a date of reading are four different things.

## Access route

- archive.org: metadata `https://archive.org/metadata/ID` (`access-restricted-item` must not be true); text `https://archive.org/download/ID/ID_djvu.txt`; page image `https://archive.org/download/ID/page/leafN_w1000.jpg` (save it, then open it with the Read tool).
- Page to leaf: `https://archive.org/download/ID/ID_page_numbers.json` gives `leafNum` for each printed page where the scan was indexed. The leaf numbers in your task come from this file, NOT from a page image. Test the rule on one known page of each item before you rely on it. `leafN` and `nN` in a URL can differ (skipped leaves).
- **Leaf numbers.** The leaf numbers of `page_numbers.json` were checked on images for items `sim_zeitschrift_physikalische_chemie_1888_2` (p. 613 = leaf 628), `..._1889_4` (p. 148 = leaf 161), `..._1895_18` (p. 305 = leaf 314) and `..._1887_1` (p. 642 = leaf 647). The position of a page in `hocr_pageindex.json.gz` is NOT the image leaf in these items (it differs by 11 to 29): do not use it in an image URL.
- Where no json exists (items `paper-doi-...` and `philtrans...`), the article is a file of its own: render the PDF of the item with PyMuPDF (`import fitz`) and read the images. These items are JSTOR scans: read them; never take a book image from them.
- Find an item: `https://archive.org/advancedsearch.php?q=title:(...)&fl[]=identifier&fl[]=title&fl[]=volume&fl[]=date&rows=50&output=json`. Titles are often generic ("Annalen der Physik und Chemie 1896: Vol 57 Iss 1"): search by `identifier:sim_...*`.
- Refused plain requests in step 5: Gallica pages, BHL, HathiTrust, royalsocietypublishing.org, Google Books. Gallica images open on `openapi.bnf.fr` IIIF. Exa search helps to find other copies (ToolSearch `select:mcp__claude_ai_Exa__web_fetch_exa,mcp__claude_ai_Exa__web_search_exa`); what it returns is SEC or OCR, not IMG.
- When a site refuses a request, do not go around the refusal with another fetch tool: look for the item in another library, or record it as not opened.
- Run Python as `python -X utf8 -I`. Keep your scripts in a folder that holds no downloaded file.

## Ledger entry

```
### L31-X01
- claim: one sentence.
- class: act | date | tie | motive | quote | content of a paper | cross-over
- source: author, title in the original language, journal or book, volume, year, page or date of the letter; first printing or reprint.
- type: D | R | H
- quote: "…" (original language, word for word)
- translation: "…" (translation by the agent | name of the translator)
- edition opened: URL, leaf, IMG | OCR | REC | SEC | NO
- limits: competing account, inference, or "none".
```

A tie claim or a motive claim without a quote is not valid: write "quote not obtained".

## The three classes that join two persons

| Class | Definition |
|---|---|
| Tie | The two persons act on each other: teaching, employment, money, joint work, a visit, letters, a quarrel. A dispute in print is a tie only if A writes against B by name and B answers in a document. |
| Judgement in print | A writes about the work of B by name; no answer was found. |
| Use of work | A uses a paper, a table or a machine of B. |
