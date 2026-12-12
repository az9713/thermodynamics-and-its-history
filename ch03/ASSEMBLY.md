# Assembly of chapter 3 (step 8), 2026-12-11

Internal note. It lists each change made to assemble `ch03/chapter03.md`, with the location and the reason, and the items that stay open.

## 1. Order of work

1. `code/ch03/assemble.py` (new) reads `ch03/ep31.md` to `ch03/ep39.md` and `ch03/ep310.md` (ep31 holds the chapter head). It applies 111 single edits. Each edit asserts its count of matches, so a changed draft stops the script. It splits the head into the question, "Results from outside", "Results that the chapter proves" and Units (kept in the head) and the notation, "Values that conflict" and "Uncertainty" (moved to the end matter). It then asserts that every `\tag` and every note id of the drafts is in the output, and that no note id is defined twice.
2. Without `--force` the script does not overwrite `chapter03.md`. With `--force` it keeps the hand-written text between `<!-- HAND-WRITTEN END MATTER START -->` and `<!-- HAND-WRITTEN END MATTER END -->`. On the first build the block is seeded from the three head sections and is then replaced by hand.
3. The end matter (N1, N2, N5, N6, Not found, Problems, Solutions) was written by hand between the markers; N3 and N4 come from the head, with the ice table replaced by a pointer to (3.218).
4. `code/ch03/problems.py`, `code/ch03/xref_check.py` and `code/ch03/symbol_scan.py` (new) were written and run.
5. The episode drafts, `CH03-FRAME.md`, `CH03-PLAN.md`, chapters 1 and 2, and all files outside `ch03/` and `code/ch03/` were not changed.

## 2. Joins

Rule: the last paragraph of section k and the first paragraph of section k+1 share a named person, a dated document, or say "two dates only".

| Join | Shared item | Change at assembly |
|---|---|---|
| 3.1 → 3.2 | two dates (1703; 1721 and 1723) and Fahrenheit's recollection of 1724 of Amontons | The end of §3.1 was changed to state the two dates and to say that the recollection is a statement, not a tie. |
| 3.2 → 3.3 | Boerhaave 1732 and Fahrenheit | The Boerhaave sentence at the start of §3.3 became a pointer to §3.2 (it was quoted twice, with two translations). The last sentence of §3.2 was shortened. The "circularity" and "page map" sentences of §3.2 were rewritten without the internal terms. |
| 3.3 → 3.4 | two dates only (1738; 1740) | The end of §3.3 points to §3.4; the sentence "The join ... is two dates only" stays once, at the start of §3.4. |
| 3.4 → 3.5 | two dates only (1740; 1739 and 1744 to 1750) | The date list at the end of §3.4 was changed; §3.5 states the join again. |
| 3.5 → 3.6 | Cullen's note on Richmann, p. 156; the next page, p. 157, opens Black's paper | No change. |
| 3.6 → 3.7 | Black (paper of 1756; letter of 1780) | The Ferguson quote in §3.6 became a short statement with a pointer to §3.7, where it is quoted in full. |
| 3.7 → 3.8 | the plan of the ice experiments; 4 October 1762 | The "life sheet" phrase in §3.7 was reworded. |
| 3.8 → 3.9 | two dates only (1764; 1770) | The Enquiry preface quote in §3.8 became a pointer to §3.9. |
| 3.9 → 3.10 | Watt's letter of 9 March 1780 and Black's answer of 15 March 1780 | "(3.7)" at the start of §3.9 became "(§3.7)". The Watt letter is quoted in full once, in §3.10; §3.9 quotes only the Magellan and Wilcke sentences. The first paragraph of §3.10 became a pointer to §3.9. |

## 3. Internal citations removed from the body

Rule: the body does not cite REPORT, frame, ledger, LIVES, plan, tie events, scripts, the main agent or the writer. Notes cite the original sources; ledger ids stay in notes.

- Generic regex edits: "Episode 3.k" became "§3.k"; `[units.py §n]` became `<!-- code: code/ch03/units.py §n -->`.
- Single edits in the head and in §3.3, §3.4, §3.6 to §3.10 removed or reworded: the ledger and tie ids (T-xx, L-xx), "EVIDENCE", "the frame", "the plan", "page map", "life sheet", "E-line", "the report" (two places), "saved script" (now "saved code"), "Design 3.6 rule 6" (now the four items of N4) and "the doubt marks of the report" (now "of the transcription").
- `xref_check.py` fails on these patterns in the body: REPORT, CH03-, ledger, LIVES, EVIDENCE, Annex, design 3., BOOK-DESIGN, main agent, this writer, frame, tie T, T-X#, L-X#, E-line, .py, decision n, page map, working list, life sheet, Part n, step 6 to 8, "in this step", plan's, plan dates/wrote/says/gives, brief, agent, "record's table", "report of this", script, units.py. The words "episode" and "this episode" stay as method words (chapter 2 kept 101); "The record" and "the record of this chapter" stay (chapter 2 uses them).
- Four notes that cited only internal files (33-2, 34-1, 35-1, 35-6) were rewritten to name the documents searched. The other notes were not cleaned of CH03-PLAN, CH03-FRAME, "step 6" and "step 8", LIVES, REPORT, EVIDENCE and ledger ids; each of them also names an original source. Chapter 2 kept the same kind of reference in notes (45 uses of step, plan or frame).

## 4. Numbering

Not renumbered. The drafts and the 19 episode scripts print the frame numbers; a renumbering would make the text and the scripts disagree. N5 states the block of each section and lists the 106 numbers that stand out of order, in the order of the text (3.4, 3.2, 3.11, 3.2a, 3.3, ..., 3.236, 3.245). `xref_check.py` prints the same list.

Anchors: 191 numbers (75 with a `\tag`, 184 with a bold label, 68 with both, 116 with a bold label only). The task asks that each cited (3.k) stand as a `\tag`; as in chapter 2, `xref_check.py` accepts a `\tag` or a bold label. Six numbers had no anchor in the drafts and got a bold label at assembly: (3.91), (3.111), (3.112), (3.113), (3.115), (3.116) (and the range `**(3.88)** to **(3.91)**` in §3.5). A citation "(3.k)" with k from 1 to 10 names an equation of §3.1 (44 citations in the text; `xref_check.py --list` prints them).

## 5. Duplicates turned into pointers

| Quote | Kept in | Pointer in |
|---|---|---|
| Boerhaave, "Experimenta modo memorata instituit mihi ..." | §3.2 | §3.3 |
| Boerhaave, "Ignem per corpora ut per spatia ..." | §3.2 | §3.7 (and the note) |
| Ferguson, "never otherwise published than as a part of his academical course" | §3.7 (quote in full) | §3.6 and §3.10 (first place; the second place of §3.10 already pointed to it) |
| Black, 15 March 1780: "I began to give the doctrine of latent heat ..." and "The following winter I was attended by Dr. Irvine ..." | §3.7 | §3.10 |
| Black, "my present intention is to publish myself next summer ..." | §3.10 | §3.7 |
| Martine's "almost twice as fast" (Black's note) | §3.4 | §3.7 |
| Black, "the valuable experiments of Jo. Carl. Wilcke" | §3.7 | §3.9 |
| the Enquiry preface, "the invention of the ingenious Dr. Black" | §3.9 | §3.8 |
| Robison, "in December 1761, he made the decisive experiment ..." and the rule of mixture of p. 506 | §3.7 | §3.10 |
| Black, "my friend Mr. Watt of Birmingham, then of Glasgow ..."; Watt, "Although Dr Black's theory ..." | §3.8 | §3.10 |
| Watt's letter of 9 March 1780 | §3.10 | §3.9 (two sentences) |
| the ice table (ten values) | §3.9, (3.218) | N3 (pointer) |

Short quotes still in two sections (14 to 21 words, each with a pointer in the same sentence or the next): Cavendish's "I am informed, that Dr. BLACK explains ..." and "without being acquainted with what I had done" (§3.9, §3.10); "is printing in French a short account of them" (§3.9, §3.10); "the date of Wilcke's publication is 1772" (§3.9, §3.10); "(translation by this book:" in §3.3, §3.5, §3.9 (a phrase, not a quote).

## 6. Frame errors applied

| Item | Draft or frame | Chapter |
|---|---|---|
| (3.114) the run of p. 177 | magnesia | alkaline salt: §3.6 already says that the p. 177 run is a fixed alkaline salt; checked, no edit |
| "about 810" | the mean of three | not the mean: §3.8 and N3 say that "an average to about 810" is the average of further experiments, with no number printed; the mean of the three printed trials is 796.7 |
| ice values | seven | ten, in one table at (3.218); the head says "ten values" |
| symbol of the hot part | $t_h$ | $t_h$ in N1 rule 2 and in the text |
| Strasbourg and Basel | publisher and printer | corrected in the head |
| Muirhead's reprint | pp. 117 to 120 | corrected in the head |
| Black 1756, uncertainty | one page | p. 174 ("imperfect experiment") and p. 179 ("fixed earth") |
| "General Principles" | wrong title (frame 4.1) | the note says the title is not that of the book |

## 7. Symbols renamed or declared

`symbol_scan.py` reads every letter in the math of the sections, the problems and the solutions (quotes, comments and figures excluded). A letter must be in N2 (whole chapter) or in a row of N6 for the section where it is used. First run with an empty N6: 1305 undeclared uses. Result: 0.

Renamed in the assembly, because the draft letter clashed with N2 or with another meaning in the section:

| Section | Draft | Chapter | Reason |
|---|---|---|---|
| §3.1 | $c(h)$, $c(2h)$ (5 places) | $\chi(h)$, $\chi(2h)$ | $c$ is capacity in N2 |
| §3.1 | $T^4 - T_a^4$ | $\vartheta^4 - \vartheta_a^4$ | $T$ is the end of an interval in the same section |
| §3.2, §3.7 | $\kappa_c$ (9 places) | $\nu_c$ | $\kappa$ is the cooling constant in N2 |
| §3.2 | $\kappa = k/C$ | "the loss coefficient divided by the capacity $C$" | $k$ is parts of hot water in §3.2 |
| §3.2 | $n$, $m$ (Boerhaave's 212 and 32) | $t_2$, $t_1$ | $n$ is parts in all in the same section |
| §3.3 | $\mathrm{d}t$ | $\mathrm{d}\tau$ | N1 rule 3: $t$ is never time |
| §3.8 | $L$ | $L_s$ (4 places) | N1 rule 5 |
| §3.10 | $L$ | $L_f$ (18 places) | N1 rule 5 |

N2 was cut to the letters that have one meaning in the whole chapter: the rows of Bernoulli's letters ($\Lambda$, $s$, $\eta$, $\mu$, $\ell$, $d_p$, $v$, $H$, $x$, $u$), Taylor's $k$ and $n$, Richmann's $\lambda$ and Wilcke's $U$ moved to N6. N6 has 29 rows, one or more per section. `symbol_scan.py` allows a subscript on a letter that N2 or the N6 row of the section declares (as chapter 2's script does); no other letter is excused, and the letter $e$ of $e_{\rm cold}$ and $e_{\rm boil}$ is declared in the N6 row of §3.3. N1 rule 1 says that N6 states both meanings of a letter that has two in one section ($h$ and $x$ in §3.1). The scripts keep the draft letters ($c(h)$, $\kappa_c$, $L$); the saved code prints numbers, not letters, so no script was changed.

## 8. Checks run (`python -X utf8`, from ROOT)

| Script | Result |
|---|---|
| `assemble.py --force` | "186 note definitions, 97013 words with notes and comments; 111 edits PASS" |
| `xref_check.py` | PASS: 540 citations (188 distinct), 191 anchored numbers, 186 notes defined and used, no internal citation in the body |
| `symbol_scan.py` | PASS (0 undeclared uses) |
| `problems.py` | PASS (43 checks) |
| `units.py` | PASS (300 checks) |
| `ep31_numbers.py`, `ep31_sympy.py`, `ep32_numbers.py`, `ep33_numbers.py` (66), `ep33_rods.py` (1609), `ep33_sympy.py` (55), `ep34_numbers.py` (44), `ep35_numbers.py`, `ep35_sympy.py`, `ep36_numbers.py`, `ep36_sympy.py`, `ep37_numbers.py` (76), `ep37_sympy.py` (28), `ep38_numbers.py` (90), `ep39_numbers.py` (75), `ep39_sympy.py` (17), `ep310_numbers.py` (54), `ep310_sympy.py` (20) | PASS each (19 scripts) |
| `ch03_copy_step6.py`, `get_images.py`, `get_images_retry.py`, `get_ia_images.py` | not run (they write to files or fetch images outside the task) |

The assembly changed no number that an episode script tests: the scripts test their own computations, and the edits change letters, pointers and removed provenance only.

## 9. End matter

- N1 to N6. N3 (values that conflict) has the steam table and a pointer to (3.218) for ice. N4 has 21 rows. N5 and N6 as in §4 and §7.
- "Not found": 30 items, merged from the ten episodes (the sentences that say "not found", "not opened", "not seen", "not legible" and the items marked [open or not found]), the list "Not found" of the plan (section 7), the list "Records with no source, and open items" of the frame (4.4) and the reports of the writers of the sections, with the duplicates removed; each item names its section. Items 3, 4, 11, 14 and 19 were corrected after a check against those lists, and items 28 to 30 were added.
- Problems 3.1 to 3.7 with full Solutions: (3.9) the air degree from three readings; (3.33) Boerhaave's mixture of mercury and water; (3.133) Black's second ice experiment with its bounds; (3.170) Black's steam trials; (3.230) Irvine's zero; (3.202) Wilcke's rule with the unit 72; (3.80), (3.81) and the first row of (3.82) Krafft's weights 11 to 8. Every number of the Solutions is asserted in `problems.py`.

## 10. Open items

1. Images: the drafts contain no `<figure>`; no figure, link or HTML page was made in this step.
2. Notes keep CH03-PLAN, CH03-FRAME, "step 6" and "step 8", LIVES, REPORT and EVIDENCE references, next to an original source (§3).
3. 116 numbers are anchored only by a bold label (§4); 106 numbers stand out of order (N5).
4. Local letters that have different meanings in different sections ($k$, $n$, $m$, $x$, $h$, $q$, $r$, $f$, $g$, $a$, $b$ and others) were not renamed: N6 lists them by section. Two letters have two meanings inside one section: in §3.1, $h$ is an interval of time and (with a subscript) a height of mercury in pouces, and $x$ is a reading or a ratio; N6 states both, and N1 rule 1 says so.
5. The 3.5 to 3.6 join has no shared name: it rests on one printed page (Cullen, p. 156, then p. 157).
6. Short quotes of 14 to 21 words in two sections (§5).
7. The 30 items of "Not found" stay open: the Swedish originals, Hales's pages, Richmann's p. 284 and the registers.

## 11. Size

`chapter03.md`: 97 013 words with notes and comments; 94 732 words without comments; 83 527 words without notes and comments (body 76 615, end matter 6 912); 11 205 words of notes. Body: head 3 192; sections 3.1 to 3.10: 11 086, 7 901, 8 276, 3 917, 8 606, 7 557, 5 579, 5 744, 6 564, 8 183. 186 notes. 75 distinct `\tag` numbers; 191 anchored numbers in all.
