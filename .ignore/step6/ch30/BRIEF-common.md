# Common brief for the step 6 agents: chapter 30, "Ions"

You do source research (stage S6b of `PIPELINE.md`). You write no chapter text. ROOT = `~/Downloads/my_history_book`.
Read this file first, then `BRIEF-paper.md` (paper tasks only), then your `TASK-<name>.md`, all in `ROOT/.ignore/step6/ch30/`. Read `ROOT/HANDOFF.md` lines 1 to 75 (the rules of the book) and the Chapter 30 entry in `ROOT/CHAPTER-LIST.md`.

## The book

One book on the history and the science of heat, steam and atoms, 1662 to 1911, with two threads in the same sections: a documented history of the persons (lives, joint work, letters, quarrels), and a post-graduate textbook that proves each result in full from the original publications. An experimental result is not a proof: it gets the measurement equation, the data, the inference and the uncertainty, with the label "measured finding". A relation between two persons is shown only when a document shows that the two persons acted on each other. A citation is never a relation.

## The chapter

Chapter 30, "Ions" (1884; 1887, 1888, 1889). Question: why do salts count for more molecules than they contain?
- Core persons: Arrhenius, Nernst, Planck. Supporting: Ostwald, Kohlrausch, Raoult, Hood. Brief: Cleve.
- Main results: (1) Arrhenius 1887: i = 1 + (k − 1)α, with the comparison of freezing-point and conductivity data. (2) Arrhenius 1889: the rate formula with the constant A (van 't Hoff printed the differential form in 1884). (3) Nernst 1888 to 1889: diffusion of an electrolyte and the electromotive force of a concentration cell (the paper has no E°).
- Inputs: Arrhenius's thesis of 1884; Ostwald's dilution law (1888); Planck 1887 on dilute solutions.
- From chapter 29 (`CH29-PLAN.md`, `ch29/ep298.md`, `ch29/ep294.md`): van 't Hoff's empirical factor i in PV = iRT, which needs a reason; the model i = 1 + (g − 1)α is only named there and its test belongs here; the equilibrium law weighted by i and its seven tests; the rate constant, whose temperature dependence equilibrium leaves open (Arrhenius 1889 p. 231: the common term can be any function of T). Chapter 27 gives the chemical potential and electrical work.
- Gives: free energy from electrical measurement, to chapter 38.
- To check before use (`HANDOFF.md`, from the writer of §29.8): full splitting predicts the coefficient 1 for BaSO4/K2CO3 (the printed weighting of van 't Hoff gives 1.07), and 1/3 for calcium bicarbonate (printed weighting 0.391, found 0.379).

| Task | Result ids (each id is in one task only) | Report | Ledger |
|---|---|---|---|
| dissociation | E:Arrhenius:R1, E:Arrhenius:R2, E:Arrhenius:R3, E:Arrhenius:R4 | ch30-dissociation.md | L30-D |
| rate | E:Arrhenius:R5, E:Arrhenius:R6, E:Planck:R2 | ch30-rate.md | L30-R |
| nernst | E:Nernst:R1, E:Nernst:R2, E:Nernst:R3 | ch30-nernst.md | L30-N |
| lives | none | ch30-lives.md | L30-V |

The step 5 rows of these ids are in `EVIDENCE.md` `## REPORT 4.2` (lines 1915 to about 2368; grep the person's name).

A later step writes the chapter from your report with no second look at the pages. Your report must hold each table, number, equation and quote that the chapter can need.

## Lessons from chapters 28 and 29 (each one is a rule)

1. Read the WHOLE of each main memoir of your task, not only the pages that the inventory names. A proof was missed in chapter 29 because only the known pages were read.
2. Quote in the original language, word for word, with the printed page and the image (item and leaf). Give an English translation marked "translation by the agent".
3. Mark the access of each item: `IMG` (compared with the page image, word for word or symbol for symbol), `OCR` (machine-read text only), `REC` (catalogue record), `SEC` (secondary page or search extract), `NO` (not opened). Never present OCR as read on the image. The OCR damages formulas and numbers (example: it gave "27/64" where the page has "√(27/64)").
4. Recompute each printed table, row by row. Separate three cases: a misprint, a rounding, an error of the author. Say what decides the case.
5. Give the primary data (who measured, when, in which print) apart from the averages and normalizations (who computed them).
6. A citation is not a meeting. A printed use of a number is "use of work", not a tie.
7. Save the report in parts, in `parts-<name>/`, as you go, so that a stop loses nothing. Then merge the parts into the report file.
8. Ledger entries are headings `### L30-X01`, `### L30-X02`, ... (X = the letter of your task), two digits, no gaps, no repeats.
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

- **i and the number of ions.** Arrhenius writes i = 1 + (k − 1)α with k the number of ions; chapter 29 writes g for that number. α in 1887 is an "activity coefficient" = ratio of conductivities, not the modern activity coefficient. In 1884 the "activity coefficient" is defined without free ions. Do not put a modern meaning on a word of the time.
- **Freezing data.** i = t/18.5 uses a mean molecular lowering. Record the concentration unit of each source (grams of substance per litre, per 100 g of water, gram-equivalents per litre) and who reduced the data. Raoult calls 18.5 abnormal and 37 normal (chapter 29).
- **Conductivity.** Kohlrausch's units are relative to mercury; "molecular" and "equivalent" conductivity differ by the valence. Ostwald's and Arrhenius's units differ. Write each unit as printed; take each conversion from a source.
- **Temperature.** Celsius against absolute temperature (273 as printed); calories small and large; R ≈ 2 cal/(mol·K) as printed; the volt and the factor 0.860 × 10⁻⁴ V/K of Nernst.
- **Strong electrolytes.** The dilution law fails for them and α from conductivity is not the degree of dissociation there. Say what the 1887 to 1889 authors knew; a later repair (Debye and Hückel, 1923) is after the book and gets one labelled sentence at most.
- **Two volume numbers.** Annalen der Physik und Chemie vol. 30 to 32 (1887) are the series "Neue Folge"; record both numberings where printed.
- **Dates.** A volume year, an issue date, a dateline and a date of reading are four different things. Chapter 29 found the van 't Hoff paper issued 21 October 1887 and Arrhenius's paper (ZPC 1, p. 631) issued 27 December 1887.
- **Already done in chapter 29** (EVIDENCE.md Part 33, ledger L29-V06 to V10 and V26; grep them): the sentence of van 't Hoff on a letter of Arrhenius (no date, no wording printed); Arrhenius in Amsterdam from late January to April 1888; his two printed thanks; van 't Hoff and Reicher's test of the dilution law (September 1888); a letter of Arrhenius of 30 March 1887 known only SEC. Do not redo these. Still open: the original letter.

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
### L30-X01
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
