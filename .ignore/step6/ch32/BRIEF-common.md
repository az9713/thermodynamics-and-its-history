# Common brief for the step 6 agents: chapter 32, "Argon"

You do source research (stage S6b of `PIPELINE.md`). You write no chapter text. ROOT = `~/Downloads/my_history_book`.
Read this file first, then `BRIEF-paper.md` (paper tasks only), then your `TASK-<name>.md`, all in `ROOT/.ignore/step6/ch32/`. Read `ROOT/HANDOFF.md` lines 1 to 75 (the rules of the book) and the Chapter 32 entry in `ROOT/CHAPTER-LIST.md`.

## The book

One book on the history and the science of heat, steam and atoms, 1662 to 1911, with two threads in the same sections: a documented history of the persons (lives, joint work, letters, quarrels), and a post-graduate textbook that proves each result in full from the original publications. An experimental result is not a proof: it gets the measurement equation, the data, the inference and the uncertainty, with the label "measured finding". A relation between two persons is shown only when a document shows that the two persons acted on each other. A citation is never a relation.

## The chapter

Chapter 32, "Argon" (1892; 1785, 1876, 1893, 1894, 1895, 1898, 1903, 1911). Question: why is nitrogen from the air heavier than nitrogen from ammonia?
- Core persons: Rayleigh, Ramsay. Supporting: Travers, Soddy, Mendeleev, Thomson (identify which Thomson the entry means; do not guess). Brief: Dewar, Crookes, Whytlaw-Gray.
- Main results: (1) The two densities of nitrogen, 1892 to 1894. (2) Argon: the separation, the density and the ratio of specific heats, 1895. (3) Helium, neon, krypton, xenon and a new group of the periodic system, 1895 to 1901; Travers co-author from 1898.
- Inputs: Cavendish's bubble of 1785 (chapter 6); Kundt and Warburg 1876; helium from radium (1903); the density of the emanation (1911).
- Depends on chapters 6, 20 (kinetic theory, specific heats), 25 (periodic table), 28. Take from them by reference; do not redo.
- Gives: a gas of single atoms, to chapters 35 and 38.

| Task | Result ids (each id is in one task only) | Report | Ledger |
|---|---|---|---|
| nitrogen | B:Rayleigh:R1, B:Rayleigh:R2, B:Rayleigh:R4, B:Rayleigh:R9 | ch32-nitrogen.md | L32-N |
| argon | B:Rayleigh:R3, B:Ramsay:R1, B:Ramsay:R2 | ch32-argon.md | L32-A |
| companions | B:Ramsay:R3, B:Ramsay:R4, B:Ramsay:R5, B:Ramsay:R6 | ch32-companions.md | L32-C |
| lives | none | ch32-lives.md | L32-V |

The step 5 rows are in `EVIDENCE.md` `## REPORT 4.4` (from line 2873; grep "## Lord Rayleigh" and "## William Ramsay"). Several of them are labelled R (recollection): treat each as a claim to test.

A later step writes the chapter from your report with no second look at the pages. Your report must hold each table, number, equation and quote that the chapter can need.

## Lessons from chapters 28 and 29 (each one is a rule)

1. Read the WHOLE of each main memoir of your task, not only the pages that the inventory names. A proof was missed in chapter 29 because only the known pages were read.
2. Quote in the original language, word for word, with the printed page and the image (item and leaf). Give an English translation marked "translation by the agent".
3. Mark the access of each item: `IMG` (compared with the page image, word for word or symbol for symbol), `OCR` (machine-read text only), `REC` (catalogue record), `SEC` (secondary page or search extract), `NO` (not opened). Never present OCR as read on the image. The OCR damages formulas and numbers (example: it gave "27/64" where the page has "√(27/64)").
4. Recompute each printed table, row by row. Separate three cases: a misprint, a rounding, an error of the author. Say what decides the case.
5. Give the primary data (who measured, when, in which print) apart from the averages and normalizations (who computed them).
6. A citation is not a meeting. A printed use of a number is "use of work", not a tie.
7. Save the report in parts, in `parts-<name>/`, as you go, so that a stop loses nothing. Then merge the parts into the report file.
8. Ledger entries are headings `### L32-X01`, `### L32-X02`, ... (X = the letter of your task), two digits, no gaps, no repeats.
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

- **Density scales.** H = 1, O = 16, air = 1, or grams in Rayleigh's globe: record the scale of every number; 2.3103 g is a weight of the globe contents, not a density. "Atomic weight = twice the density" holds for a diatomic reference and a monatomic gas needs the argument about γ.
- **Impure samples.** Early argon densities are corrected for residual nitrogen: give the raw number, the correction and who computed it.
- **Corrections of weighing.** The contraction of the evacuated globe (Agamennone; Rayleigh 1888 to 1892) and buoyancy: check whether the printed tables include it.
- **γ.** Kundt's dust figures give a ratio of wavelengths; γ = 1.66 needs the sound formula, temperature and the density of the gas. 5/3 = 1.667.
- **Names of gases.** Niton, emanation, radon; "companions"; helium as D3 before 1895. Use the name of the time and say the modern one once.
- **Reprints.** Rayleigh, Scientific Papers vols. 4 and 5 are later witnesses of the author; Ramsay's "The Gases of the Atmosphere" has editions of 1896, 1902, 1905, 1915: name the edition.
- **Dates.** Date of reading, of receipt and of issue differ. Phil. Trans. vol. 186 (1895) prints "Received and Read January 31, 1895" on p. 187 (OCR).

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
### L32-X01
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
