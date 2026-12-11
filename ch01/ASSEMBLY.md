# Assembly of chapter 1 (step 8), 2026-12-11

Internal note. It lists each change made to assemble `ch01/chapter01.md`, with the location and the reason.

## 1. Order of work

1. The value conflicts (a) to (d) were fixed first in the source files: the frame, the episode drafts, the scripts, `LEDGER.md`, `EVIDENCE.md`.
2. All scripts were run again.
3. `code/ch01/assemble.py` (new, adapted from `code/ch17/assemble.py`) made `chapter01.md` from frame Part 1, `ep11.md` to `ep18.md`, and the notes: `[^10-n]` of frame Part 6, then `[^1k-n]` of each episode. It asserts that every note id is defined once and is referenced. Result: 200 notes, PASS. It refuses to overwrite `chapter01.md` without `--force`, because the edits of sections 3 to 6 below are made in `chapter01.md` only.
4. The joins, the duplicate removals, the symbol changes and the chapter-end sections were then made in `chapter01.md` only. The episode drafts keep the draft text for those items.

## 2. Value conflicts (task item 2a to 2d), fixed in the source files and in the chapter

### (a) The bound on a residual: the coefficient of $\delta p_0$ is $|1 - V_0/V|$

Reason: $p_0$ enters the measured $p = p_0 \pm h$ and the predicted $\hat p = p_0V_0/V$, so $\partial r/\partial p_0 = 1 - V_0/V$. Episode 1.4 proves it as (1.46).

| File | Location | Change |
|---|---|---|
| `code/ch01/units.py` | section 3b, `bound()` and comment | `F(V0)/V * dp0` became `abs(1 - F(V0)/V) * dp0`. Asserts: condensation bound at AA = 12 is 6.29 in (was 6.32); rarefaction rows outside the bound are A = 28, 32 (were 18, 20, 24, 28, 32), 15 rows inside (were 12). |
| `code/ch01/ep18_numbers.py` | section 2, (1.53) | asserts `[28, 32]` and 15 inside; `D_rar` now holds A = 28 ($1\tfrac38$ in, $p/p_0 = 11/238 = 0.0462$) and A = 32; new assert on 11/238. |
| `code/ch01/ep15_numbers.py` | sections A and B (Hooke) | the same coefficient for both tables (`abs(1 - V0/V)`, `abs(1 - W0/V)`). New results: p. 224, all 19 rows inside the full bound, 2 rows outside with $V_0$ exact ($h = 26\tfrac34$, 27; were 4 rows); p. 226, all 15 rows inside the full bound and with $V_0$ exact (were 192 and 960 outside, and 96, 192, 960). New assert on the bounds at $h = 27$ (1.9667; 0.9990) and $h = 0$ (61/2). The episode writer did not report this effect; the frame's coefficient was in this script too. |
| `ch01/ep15.md` and `chapter01.md` §1.5 | the two tables (last two columns, 33 rows regenerated from the script), the formula after "The uncertainty is fixed", display (1.76), and the paragraph after it | new bounds and counts; the row $V = 96$ is inside by 193/768 in (was 1/768); a sentence says why the rarefaction rows of p. 226 take almost the whole half inch of the barometer. |
| `ch01/ep18.md` and `chapter01.md` §1.8 | row "Boyle 1662, rarefaction" of (1.141); paragraph (ii) of the close | "5 rows outside (A = 18, 20, 24, 28, 32)" became "2 rows outside (A = 28, 32)"; "$1\tfrac78$ to $1\tfrac14$ in, 0.0630 to 0.0420" became "$1\tfrac38$ and $1\tfrac14$ in, 0.0462 and 0.0420". The Hooke clause of (ii) said that his rows with $p \le 6$ in lie outside the bounds; by (1.76) they lie inside the full bound, and only $h = 26\tfrac34$, 27 lie outside when $V_0$ is exact. The clause now says so. |
| `ch01/CH01-FRAME.md` | Part 2.5 formula and the two Boyle rows; Part 4.10 item 10 | corrected, with a note of the correction. |
| `ch01/ep12.md`, §1.2 | (1.18), (1.19) | **No change.** The task text gives 0.306 in for the Barlow run. The episode already uses $1 - V_0/V$ in (1.19): $(1 - 50.15/83.8) \times 0.05 = 0.0201$, total 0.296 in. The frame's factor gives $0.5985 \times 0.05 = 0.0299$, total 0.306 in. So 0.306 is the frame value and 0.296 is the correct one; the report of episodes 1.1 and 1.2 had the two numbers in reverse order. (1.20) keeps $(V_0/V)\,\delta p_s$, which is correct for a run sealed at one place and read at another. |
| `ch01/ep14.md`, §1.4 | — | already correct ((1.46), (1.53)). |

### (b) Boyle 1673: 10 gains and 1 loss

| File | Location | Change |
|---|---|---|
| `code/ch01/units.py` | section 8 | FF VI zinc: +5 became −5 grains (loss, p. 48, image); PG II: 5 became $4\tfrac12$ grains (weighed value; the half grain of dust is an estimate, p. 64); FF I label "start inferred" removed (the image prints "eight Ounces (*Troy* weight)"). The count assert is "11 weighed trials: 10 gains and 1 loss". The ranges are computed over the gains: all metal trials 0.233 % to 1.25 %, sealed metal trials 0.469 % to 1.25 % (unchanged). The print format shows the sign. |
| `ch01/CH01-FRAME.md` | Part 4.6 row (1.100); Part 7 item 14 | "the 11 gains" became "11 weighed trials, 10 gains and 1 loss"; FF I start weight read on the image. |
| `ch01/ep16.md` and `chapter01.md` §1.6 | note [^16-5]; the paragraph after (1.100) | the note says that `units.py` was corrected at assembly (the step 6 script `fire_gain.py` is not rerun); the paragraph no longer cites the frame for the ranges and states that the step 6 record counted 11 gains. |

### (c) Papin's pump

No text of the chapter says that Papin used Boyle's pump (§1.8 quotes "I gave him the freedom to use his own"). The wrong claim was in the ledger:

| File | Location | Change |
|---|---|---|
| `LEDGER.md` | row L-V16, claim line | "used Boyle's own pump" became "used his own pump", with the quote and a note of the correction. |
| `EVIDENCE.md` | the copy of L-V16 in REPORT 6.3 (line 11447) | the same. `code/ch01/ch01_copy_step6.py` does not copy again (it checks for the heading), so a rerun does not restore the old line. |

`CH01-PLAN.md` and `CHAPTER-LIST.md` say "uses his own pump" and were left as they are. `ch01/img/MANIFEST.md` has no claim on whose pump Papin used.

### (d) The symbol of the bent-tube height in (1.116), and the root −27

`ch01/ep17.md` already writes $h$ and rejects $x = -27$ because it gives $h = 42$, more than the 24 pouces of tube and more than 28. The frame was corrected: Part 4.7, rows (1.116) and (1.125). Frame Part 7 item 29 (the date header of 22 May 1679 is on p. 485) was corrected at the same time.

## 3. Joins (task item 3), in `chapter01.md`

Each join was checked against the frame's join table (named person, dated document, the tube). All seven had the three items, or for the "two dates only" joins, the two dates and the statement that no document gives a cause. Changes:

| Join | Change | Reason |
|---|---|---|
| 1.1→1.2 | End of §1.1: the quotes of Power's heading and of the Pendle porch removed (paraphrased, with "§1.2, which quotes Power's words"). Start of §1.2: the Power pp. 121 to 122 quote shortened to one phrase and a pointer to the end of §1.1, with "(London, 1664), p. 121" added. | The same two passages were quoted in full on both sides. The fuller version (§1.1, with "I no sooner read it") is kept. |
| 1.2→1.3 | End of §1.2: Object. 5 (530 characters) is no longer quoted in full; one phrase of it is kept, the meeting is paraphrased, and the text points to §1.3. The OCR quote "undertakes all difficulties" and the sentence on "pag. 19" and "pag. 45" are removed here (both are in §1.3). Note markers [^12-22] and [^12-23] kept. | §1.3 quotes the objection in full and gives the bound on the date of the meeting, which is the fuller treatment. |
| 1.3→1.4 | End of §1.3: the head of chap. V is no longer quoted (pointer to §1.4); "(London, 1662)" added for the dated document. | The head was quoted on both sides. |
| 1.4→1.5 | Start of §1.5: the minute of 12 November 1662 and Moray's terms are no longer quoted in full; one clause of the minute ("that Mr. BOYLE should have the thanks ...") is kept, with a pointer to the end of §1.4. Note [^15-1] kept. | The minute (432 characters) was quoted on both sides; §1.4 has the fuller version (Waller's 5 November, Birch's "received unanimously"). The tube stays on both sides ("the very same Tube", Hooke's own tube). |
| 1.5→1.6 | End of §1.5: the full title of Boyle 1673 replaced by "a book on fire and flame, whose title is given in §1.6"; the "seal'd up at the *Apex*" quote paraphrased. | Title and quote were on both sides; §1.6 has them. Both dates (1665, 1673) and "no document gives a cause" stay. |
| 1.6→1.7 | End of §1.6: the list of sources searched for a Boyle–Mariotte tie replaced by a pointer to §1.7; the Mariotte p. 24 quote shortened to "estoit dilaté au double" (translated in §1.7). Start of §1.7: Boyle's p. 46 sentence shortened to "highly rarified" with a pointer to §1.6. | The search list and both quotes were on both sides. |
| 1.7→1.8 | End of §1.7: the Mariotte p. 50 quote and the Boyle pump quote paraphrased, with pointers to §1.8. Start of §1.8: the pump quote shortened to "of his own, made by himself" with a pointer to part 2 of the Work, where the preface is quoted in full; "on 22 May 1679" and "no document gives a cause that leads from the one act to the other" added. | The pump quote stood three times (end of §1.7, start and Work of §1.8). |

Time order (CH01-PLAN §10 rule 4): §1.2 ends with Power's book (licensed 1663, printed 1664) and §1.3 returns to 1661. The frame accepted this (Part 4.10, decision 2; Part 5, join 1.2→1.3); the text of §1.3 states that the meeting is not dated. §1.5 steps back from 12 November 1662 to Hooke's trials of 1660 and 2 August 1661, as rule 4 permits for Hooke's entrance. No other step back.

## 4. Other duplicates and symbol conflicts (task item 2e), in `chapter01.md`

| Location | Change | Reason |
|---|---|---|
| §1.1, the Linus paragraph | the Latin title fragment and its translation replaced by "names the *Boyliana* experiments ... (the title is quoted in full in §1.3)" | the full title is in §1.3 |
| §1.5 Consequence, first paragraph | Boyle's column head, "Mr. Townley's Theory" and "shall not venture ..." replaced by a short form with (1.47), (1.55) | the same words stand in the head, §1.4 and the close of §1.8 |
| §1.7 Consequence, first paragraph | the same for Boyle; Hooke's sentence shortened to "or at least very neer"; a pointer to the close of §1.8, which quotes the four statements together | the same |
| §1.5, table of p. 226 and its text | the symbol $m$ for column 3 became $h$ ("Let $h \ge 0$ be the number in column 3 ...") | N2 maps column 3 of p. 226 to $h$; $m$ is the stem of the mass symbols $m_0$, $m_1$ of §1.6 |
| §1.7, Problem III | $u$ (rise of the mercury) became $w$ | $u$ is the mass that passes through the glass in §1.6, (1.104) |
| §1.7, the diving bell, (1.134) | $b$ (height of the bell) became $\eta$ | $b$ is the bound (1.46) of §1.4 and §1.5 |
| §1.7, the bottle, (1.138) | $\varphi(y)$ became $\psi(y)$ | $\varphi$ is the pull of Linus's cord in §1.3 |
| §1.7, Problem II, Step 3 | the local proportion $\alpha/\beta = \gamma/\delta$ became $s_1/s_2 = s_3/s_4$ | $\beta$ is the base of the bottle (1005) in the same episode; $\delta$ marks a bound |
| body, every reference to the frame | "frame, Part 2.k" became "Notation, Nk"; "Part 4.10, decision 10" became "Notation, N5"; "frame, Part 1, Units" became "chapter head, Units"; "frame, Part 7, item 4" and "item 11" became "list Not found, item 6" and "item 25" | the chapter now carries the notation and the list "Not found"; the frame is an internal file. Notes and HTML comments were not changed. |

Kept on purpose: the chapter head quotes the four statements of the rule as its question, and the close of §1.8 quotes them again as its answer (CH01-PLAN §10 rule 1). The symbol $q$ has one meaning in §1.3 and §1.7 (the push of the outer air on an open mercury surface; in §1.7 the outer air is the air left in the receiver). $p_R$ (§1.1) and $p_r$ (N2) differ in case and meaning; N7 says so.

Not changed: equation numbers that appear out of order inside an episode ((1.73), (1.74) before (1.72); (1.77) before (1.75); (1.83) before (1.82); (1.101), (1.105), (1.102) before (1.100)). The frame fixed these numbers (Part 3.2, rule 3: a fixed number is not moved), and a renumbering would touch the scripts and the cross-references.

## 5. Chapter-end sections (task item 4), in `chapter01.md`

- **Notation of the chapter**: N1 to N6 from frame Part 2.1 to 2.6, with the corrections of section 2 above, the results of each measured finding added to N5 ((1.18), (1.46), (1.53), (1.76), the Mariotte bounds, the 1673 bound), and one row added to N4 (Troy weight named for FF I). N7 lists the symbols that the episodes add ($p_R$, $p_{\rm top}$, $q$, $\varphi$, $\varpi$, $b$, $\rho_{\rm Hg}$, $H_m$, $P$, $Z'_n$, $m_1$, $W_1$, $W_2$, $u$, $a$, $\Lambda$, $w$, $\zeta$, $\zeta_r$, $\eta$, $y$, $c$, $a_V$, $\kappa$, $\psi$, $n_w$, and the local letters), and the two pairs that differ only in case or use.
- **Not found**: 47 items from frame Part 7 and the reports of the writers, each with its section. Removed because the writers resolved them: the date header of 22 May 1679 (on p. 485), FF I "eight Ounces", the pump quote (now read on the image).
- **Problems** 1.1 to 1.8 and **Solutions**: Boyle's condensation row AA = 24 with (1.46); Boyle's rarefaction row A = 32 with the leak; Power's mountain-air run with (1.14) and (1.20); Hooke's slices (1.81), (1.85); the continuous atmosphere (1.84); Mariotte's Problem II with other numbers (1.125); Problem III (1.130); the diving bell (1.134). Every number is checked by `code/ch01/problems.py` (45 checks, PASS). No step of a main proof is left to a problem.

## 6. Scripts (task item 5)

All scripts of `code/ch01/` (not `step6-checks/`) print PASS: `units.py`, `ep11_numbers.py`, `ep12_numbers.py`, `ep12_sympy.py`, `ep13_check.py`, `ep13_funiculus.py`, `ep14_sympy.py`, `ep14_tables.py`, `ep15_numbers.py`, `ep15_sympy.py`, `ep16_checks.py`, `ep17_numbers.py`, `ep17_sympy.py`, `ep18_numbers.py`, `problems.py`, `build_html.py`, and `assemble.py` (one run; a second run without `--force` stops on purpose). `ch01_copy_step6.py` is a one-shot copy script of step 6; it prints "ok", not PASS.

Two scripts test the episode drafts, not the chapter: `ep13_check.py` reads `ch01/ep13.md`, and `ep14_tables.py` reads `ch01/ep14.md` (it asserts that the 44 table rows are in the file word for word). They still pass; the chapter's text of §1.3 and §1.4 was changed only at the joins, not in the tables.

## 7. HTML (task item 6)

`code/ch01/build_html.py` is `code/ch17/build_html.py` with the paths and the title changed ("Chapter 1. The spring of the air"). It wrote `ch01/chapter01.html` (1882 math items, 200 notes). No figures or links were added. A check found no stray `$` outside the math.

## 8. Map of frame Part 7 and the reports to the list "Not found"

| Source item | List item, or the reason it is not listed |
|---|---|
| Part 7, 1 ("Mr. G.") | 5 |
| 2 (observer of p. 64) | 19 |
| 3 (Linus in 1661; day of death) | 41 |
| 4 (date of chap. V trials; Towneley's report) | 6 |
| 5 (Towneley's "short Discourse") | 18 |
| 6 (Linus chapters; his own hill statement; reply) | 16, 17 |
| 7 (Power–Linus meeting) | 15 |
| 8 (Power's four terms; figures) | 11 |
| 9 ("pag. 19", "pag. 45") | 14 |
| 10 (Hooke p. 226) | 24, 44 |
| 11 (page of 14000 : 1) | 25 |
| 12 (Boyle 1660 p. 113) | 7 |
| 13, 13a (rarefaction cells; arithmetic readings) | 21 |
| 14 (Boyle 1673 weights) | 29; the start weight of FF I is resolved (image) and is not listed |
| 15 (Continuation preface; letter of 18 December 1680) | 37, 43; the preface quote is now read on the image and is not listed |
| 16 (who paid Hooke; Mariotte privilege; Hubin dates) | 9, 31 |
| 17 (Papin's life dates) | 1 |
| 18 (Clarendon quote) | 40 |
| 19 (rounded E cells), 22 (heat), 23 (Papin dates), 24 (Linus names Boyle), 25 (Power's printing), 27 (1673 ranges), 28 (Power's runs) | disagreements that the text resolves (§1.4, close of §1.8, §1.8, §1.3, §1.2, §1.6, §1.2); not listed. Item 22 is also N1 rule 5 and item 4 of the list. |
| 20 ("their Author") | 19 |
| 21 (Mariotte at the Académie; 1676 or 1679) | 32; the year 1679 of the essay is decided in §1.7 |
| 26 (Power and Towneley in 1653) | 42 |
| 29 (date header of 22 May 1679) | resolved (p. 485, image); not listed |
| Reports: inch–pouce ratio; Power Exp. 10 sign; early life; stair and box; Huygens letter; AA = 16, 17; Micrographia imprimatur; retort volume; cone and gravity; Hooke–Towneley and Boyle–Mariotte ties; pp. 503, 504; Latin 1680; "luy"; "elle"; $q$ and the balance factor; p. 64 transcription; "extendat"; images | 2, 10, 8, 20, 22, 21, 23, 29, 27, 28 and 30, 36, 37, 45, 45, 46, 45, 45, 47 |

## 9. Changes after the first check of the assembled chapter

- §1.2, last paragraph: Power's words on the meeting with Linus are quoted again ("ingeniously confess'd", "(when once I had the happiness to see him) that he cannot as yet answer"), because the paragraph labels a tie event (BRIEF rule 2). "At their one meeting" is removed: Power writes only "when once".
- Problem 1.2: the leak is $\nu$, not $x$, because N2 gives $x$ to Mariotte's increase of the air (Problem 1.6 uses it so). N7 has rows for $\nu$ and for the local $\lambda(V)$ (§1.3) and $\xi$ (§1.5).
- Problem 1.5: the sentence on the height of Pendle Hill now quotes Power ("standeth upon a considerable height"); `ep12.md` gives no height in feet.
- Problem 1.6: the statement refers to the rule (1.115) and Steps 1 to 6 of Problem II.
- `problems.py`: 45 checks; each number printed in the solutions has an assert.

## 10. Open

- ~~The body cites "REPORT 6.x" and some notes cite "frame Part 7, item n".~~ Done: see section 11.
- Equation numbers out of order inside episodes (section 4).

## 11. Figures and links

Scripts (each prints PASS; each is idempotent): `code/ch01/figures.py`, `add_figures.py`, `add_links.py`, `break_wide.py`, `render_check.py`. `assemble.py` was not run.

### (a) Internal pointers in the body replaced by reader-facing forms (67 replacements)

64 by a one-off script, 3 by hand (notes [^10-10], [^13-6], [^13-16]). Ledger ids, REPORT sections, LIVES, LEDGER and frame Part 5 stay inside the notes as provenance.

- Tie-event ids E1, E3, E6, E10, E11 removed from the body; the notes keep them ([^18-3] holds E10, [^18-5] E11).
- Ledger ids in the body: "(ledger L-B21)" removed; "(REPORT 6.1, flag 5; ledger L-B20)" became "(list Not found, item 29)"; "the ledger of this chapter has no row for it" became "no other document of the record names it"; "(ledger L-V15)" removed from Not found item 40.
- "note 10-9", "note 10-8": the named place plus a repeated footnote marker. Not found item 1 reads "(head, list of persons; §1.8)".
- "design 3.6, rule 6" and "rule 5": "Notation, N5" and "N6". N5 now starts "Rule of this book:".
- "REPORT 6.x" in the body: "this book" or "the transcription made for this book". Flags P-F5 to P-F7 and H-F1 to H-F4: removed, or replaced by page ranges or by Not found items 20, 21, 24.
- The sentence "E = B − h" (§1.5): "Hooke prints no letters for this rule (Notation, N2, notes)." N2 bullet: "Hooke prints no letters for the rule of his column 4. He writes in words:".
- "step 6 record": "this book's first transcription" or "that transcription"; Not found item 44: "is a reading of this book (§1.5)"; §1.7: "this book did not search".
- Notes, "frame Part 7, item n" to Not found items: 1→5, 3→41, 4→6, 7→15, 10→24, 11→25, 12→7, 13/13a→21, 16→9, 20→19, 26→42; 25 removed. After the edit: 0 mentions of "Part 7" in the notes.
- Not found item 47: "This chapter prints no figures." became "The caption of each picture in the chapter names its source and the limit of its identification."

### (b) Figures: 24 blocks, Fig. 1.1 to 1.24, numbered by order

Drawn (8, `figures.py`, 65 asserts against the printed values): timeline 1654 to 1681 (21 events); apparatus (Torricelli tube with the cord, J-tube; schematic, not to scale); Boyle condensation (p against 1/V; residuals with bound (1.46)); Boyle rarefaction (same; A = 28, 32 outside); Power's five runs and the other reading of Exp. 10; Hooke pp. 224 and 226 with both bounds of (1.76); Hooke's slices against $e^{-z/H_0}$; Mariotte's bent tube (cases computed from the rule, not readings).

Photographs and scans: all 35 files of `img/MANIFEST.md`, in 16 blocks (galleries where several belong together). Each caption keeps the manifest caveat: one-record identifications (cork-1630, 2nd Earl of Cork, Lismore, Gresham 1740, Towneley Hall, Pendle Hill, LoC air pump, flea scheme number, Testelin, Sprat), the Vertue 1739 signature against the Commons credit to Houbraken, the stitched seam of the Loggan University College view, the cut left edge of the Eton view. No image is offered as Hooke's face; the Micrographia block says so. `cork-1630.jpg` credits the National Gallery of Ireland. Caption facts kept out: the manifest's "met there in the 1660s" (Gresham); internal file references (LIVES.md lines, EVIDENCE.md items). The brothers' block: the Orrery relation is from the print lettering; the 2nd Earl's relation is stated as not in the record.

### (c) Links in the notes (`add_links.py`)

Scan ids from EVIDENCE.md Part 6 and the notes, each checked with the archive.org metadata API (title, date) on 2026-12-11; Mariotte 1679 by DOI 10.3931/e-rara-15393 (doi.org answers 302 to e-rara). Page links (`/page/nK`) only inside verified page-to-leaf ranges (listed in the script); item links otherwise. Result: 226 links in 180 of 200 notes; 147 open the cited page. 68 page links equal a leaf printed in their note (asserted in the script); the page-file runs without a printed leaf were spot-checked on the page image: Boyle 1660 n426 = p. 399, Birch *Life* n262 = p. 251, Birch *History* vol. 1 n129 = p. 124. The 20 notes without a link cite LEDGER, REPORT, secondary works (DNB, DSB, Roddy, Royal Society records), plans or code; [^18-2] is a calendar note; [^13-22] names three jstor ids in code form, which the script does not link.

### (d) HTML

`break_wide.py` breaks 20 display blocks into lines (layout only: line breaks and moved separators; (1.141) puts the middle column under the first). `render_check.py` (server on 127.0.0.1:8792, started and stopped by its own process handle): 0 wide equations, 0 MathJax errors, 43 of 43 images loaded, 24 figures, PASS. The local server sometimes drops one image request (seen in 2 of about 12 runs, a different file each time); the check loads a failed image a second time and fails only if both tries fail.

