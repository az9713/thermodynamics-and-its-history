## 9. Images (nothing copied into ROOT)

### Cleared (public domain)
| id | item | date | maker (died) | holder, URL | licence as stated | identity |
|---|---|---|---|---|---|---|
| I1 | Nernst, three-quarter portrait (viewed) | 1906 | Nicola Perscheid (1930) | Commons "File:Walther Nernst by Nicola Perscheid 1906.jpeg"; source nernst.de | Public domain | Commons title; nernst.de calls it Perscheid 1906 |
| I2 | Nernst, painting | 1912 | Max Liebermann (1935) | Commons "File:Nernst, Walther 1912.jpg" (uploader's "own work" photograph of the painting: check) | Public domain | Commons; picture not viewed |
| I3 | Einstein, studio portrait | 1912 (one year after the chapter) | Jan F. Langhans (1928) | IAS, https://albert.ias.edu/entities/archivalmaterial/5311b8ee-95d9-4156-9ef2-f555ea0136c1 | Public Domain Mark | archive record |
| I4 | Einstein's curve with Weber's diamond points | 1907 | Einstein (1955); public domain in life+70 countries since 1 Jan 2026 | https://archive.org/details/sim_annalen-der-physik_1907_22_1 , p. 186, leaf 195 (heats task read it) | by age and death | page of the paper |
| I5 | First page of Einstein 1907 | 1907 | same | same item, p. 180, leaf 189 | same | page |
| I6 | Koref dissertation title leaf and Lebenslauf | 1910 | printed text | https://archive.org/details/IA41533914_0137 | text page | page |

### Candidates, not cleared
| item | reason |
|---|---|
| Weber, ETH-BIB Portr 16191-071 (c. 1886) and Portr 00930 (c. 1890), Zipfel | Commons/ETH say Public domain; death year of Louis (Ludwig) Zipfel not found. Active in Zurich in the 1870s and 1880s; decide whether age is enough |
| Calorimeter figure, Sitzungsber. 1910, Figs 1 and 2, p. 248 (leaf 290 of sitzungsberichte1910deutsch) | US public domain by date; co-authors Lindemann (d. 1957; life+70 ends 31 Dec 2027) and Koref (d. 1969; 2039). Does not meet the brief's two-part rule. Take a figure from a paper by Nernst alone (Part II, p. 263 ff., leaf 305) if it has one |
| Eucken, "File:Arnold Eucken.jpg" (c. 1905) | maker unknown |
| Haber portraits (Karlsruhe 1906, 1891, Nobel 1918, BASF c. 1914) | maker unknown; Bundesarchiv CC BY-SA |
| Debye ETH-BIB 00836 (Schmelhaus, CC BY-SA), 11793 (unknown, c. 1930) | licence or maker |
| Nernst, Smithsonian SIL portrait | maker unknown |
| Solvay 1911 group (Couprie) | death year of Couprie not found; belongs to chapter 39 |
| Zurich old physics building, ETH-BIB Ans 05436 (1930s) | maker unknown, later date |

Not found: Lindemann or Koref portrait; a photograph of the Berlin institute (Bunsenstrasse) or the Göttingen institute (a ground plan is named on nernst.de, Z. Elektrochem. 15 (1909) 229, not opened); a Zurich physics building photograph of 1890 to 1910; Weber's calorimeter figure (the heats task has the Annalen 154 scans).

## 10. Usual stories tested

| story | result |
|---|---|
| "Haber was humiliated by Nernst in 1907" | The sharp words are in print ("stark unrichtig"). Haber answered in the same discussion and could revise it. Haber's letter speaks of a "Krach". "Humiliation" is a reading of historians; Johnson (2022) disputes it. Write the words, not the feeling. |
| "Nernst went to Zurich to test Einstein's formula" | Not supported as a motive. The agreement was in a paper submitted 17 February 1910, before the visit. No document states a purpose. CPAE: visit on the way to Lausanne. "Goes to see him in 1910" holds. |
| "Lindemann was Nernst's student" | Supported (R/H): Thomson, Jones, catalogue. The thesis was not opened. CHAPTER-LIST "doctoral student" holds at that level. |
| "Weber held Einstein back" | Einstein's belief in 1901 letters only. |
| "Nernst was rich from the lamp" | Patent sold to AEG in 1898; sum not found. |
| "Nernst was the first to take Einstein's specific heats seriously" | not tested. |

## 11. Not found or not opened

- German (or original) text of Nernst to Schuster, 17 March 1910: Barkan 1993 (Science in Context 6, 62) and Barkan 1999 not opened.
- Nernst to Haber, autumn 1906; Haber's letters to Abegg in the archive (only through Johnson). Stoltzenberg 1994 and Szöllösi-Janze 1998 not opened.
- Page image of CPAE pages (Wayback has the text, image 404).
- Lindemann's and Eucken's dissertations (not on archive.org by two searches); Lindemann memoir full text (PDF only); Nuffield papers.
- Cahan 2000 on Weber; HLS was read as a search extract.
- Haber NDB and Deutsche Biographie pages: search extracts (direct fetch timed out for Haber).
- The sum for the lamp patent; family events of Nernst 1905 to 1911.
- Einstein-Haber contact before 1911.

## 12. Sites and tools

Exa search and fetch. archive.org (Koref dissertation, Sitzungsberichte). Wayback Machine copies of the Princeton CPAE database pages (the live addresses now redirect to a new portal; no refusal). OAPEN (Johnson). nernst.de. Wikimedia Commons API (one HTTP 429; waited, one query lost: "Bunsenstrasse 1"). A background download of CPAE pages was stopped early (about 16 pages). No Gallica.

Note: BRIEF-common.md asks for "STATUS: PARTIAL" until complete; the team lead asked for "STATUS: IN WORK". The lead's wording was used.

## Script

`code/ch38/step6-checks/lives/check_lives.py` (ledger numbering, a quote in each tie or motive entry, weekdays, 70-year terms; writes nothing). `commons.py` and `cpae_fetch.py` in the same folder are fetch helpers, not checks.
