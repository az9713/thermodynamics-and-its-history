# Chapter 19: repair after reviews A and B (2026-12-14)

Reviewed state: `ch19/chapter19.md` of commit 6d91ec5. Review A (axis P: 4 blocking, A-B1 to A-B4; 14 non-blocking, A-N1 to A-N14) and review B (7 blocking, B-B1 to B-B7; 8 non-blocking, B-N1 to B-N8) were applied together. Every edit was found by its text, not by its line number; each old text was counted before the file was written (every count was as expected). Nothing is committed. `code/ch19/assemble.py` was never run (the chapter holds the links and figures of stage W4, which `assemble.py` does not produce). Files are UTF-8 without BOM and with LF.

**Scope limit.** Written: `ch19/chapter19.md`, `ch19/chapter19.html` (rebuilt), `ch19/FIGURES.md`, `ch19/img/MANIFEST.md`, `ch19/FIXES.md`, and the scripts `add_figures.py`, `xref_check.py`, `ep191_pambour.py`, `ep193_rankine_cycle.py`, `ep196_pambour_numbers.py`, `ep1910_engines.py`. The drafts `ep191.md` to `ep1910.md`, `ASSEMBLY.md`, `AGENT-REPORTS.md` and `assemble.py` hold the pre-repair text. If the chapter is built again from the drafts, the repairs are lost.

## Blocking defects: 11 of 11 fixed

| Id | Defect | Change | Check |
|---|---|---|---|
| A-B1 | Day counts $791$ and $330$ given to a number of the *Annalen* that has only a month (section 19.5, and the table row of the footnote) | The two replacements of the review: the counts are to Thursday 20 March 1856, the day of the letter that chapter 18 reads; a day anywhere in March 1856 gives $772$ to $802$ and $311$ to $341$ days; the row of the table says "to the letter of 20 March 1856" | `xref_check.py` PASS |
| A-B2 | (19.265) rested on a symbolic integrator | The two-line proof from the page's (14): $\frac{mr}{T}dT=d(mr)+Mc\,dT$, so the integral is $\frac1A[m_2r_2-m_1r_1+Mc(T_2-T_1)]$, and $W_2=[mup]-\int mu\,dp/dT\,dT$. The symbolic calculation stays as a second check (sentence after the display) | `ep195_clausius_cycle.py` PASS (89) |
| A-B3 | (19.321): "largest at the smallest $V$" without the premise that fixes the smallest $V$ | Premise P5 (the other letters held fixed) and premise P6 ($p_2\le p_1$, p. 516); $V\ge B/(e(b+p_1))$; the largest work at $p_2=p_1$, "derselbe Druck $p_1$", a limit that an engine does not reach. `ep196_pambour_numbers.py` has 2 new checks (p2 = p1 at that V; p2 falls as V grows) | `ep196` PASS (132) |
| A-B4 | $3{,}164{,}365$ and $258.04$ wrong in the last digits | $3{,}164{,}339$ and $258.03$ in the text. Scripts: `ep191_pambour.py` label corrected and a second check G.16b of $2442870/0.772=3164339.4$ with tolerance 0.5; `ep193_rankine_cycle.py` expects 258.03 with tolerance 0.005 (was 258.04 with 0.01) | `ep191` PASS (122), `ep193` PASS (116) |
| B-B1 | File name `code/ch19/figures.py` in the caption of Fig. 19.1 | "Drawn by this book." in `chapter19.md` and in `add_figures.py`. `xref_check.py` now fails on any `*.py` name and on `code/chNN/` outside HTML comments (LEDGER_IDS); tested on a planted copy: FAIL, line 35 | PASS |
| B-B2 | "are those of" with no object (units table) | "this book's arithmetic on the printed dates" | PASS |
| B-B3 | "gives up the priority for the equations" (19.368) | The review's text: "writes that for this part of his developments the priority was lost to him by the earlier publication of Rankine's paper" | PASS |
| B-B4 | Fig. 19.11 and two notes call a half-title a title page | Caption (half-title page, no author, no place, no year; 1858 not on the leaf), `alt` text, note 194-2 and note 197-1 as in the review; `img/MANIFEST.md` row of the file and its caveat. The file name keeps "titlepage" | `add_figures.py` PASS |
| B-B5 | Notation N5, row 19.10 (same as A-N14) | "19.541 to 19.560" | PASS |
| B-B6 | "the paper of 1856 of chapter 18" (19.553 and note 199-12) | "sections 19.5 and 19.6"; the divisor $T=273+t$ is that of Clausius 1854 (chapter 18); the paper of 1856 prints it on p. 448 (19.5) | PASS |
| B-B7 | Fig. 19.9: "1859 to 1907" called dates of his photographs; licence basis a tag | "Commons names him as Theo Schafgans, 1859 to 1907, Bonn"; both licence statements now say "public domain by age" with the reason; `img/MANIFEST.md` rows 23 and 24 changed in the same way | PASS |

## Non-blocking items: applied

Review A: N1 (the columns of the Hirn table that are computed), N2 (rectangle $1963.06\times24.5809=48{,}253.8$), N3 ($17.15$), N4 (premise (C) added to the proof of (19.2) and used in step (ii); line 116 names it), N5 (Step 5 of (19.498) marked as a sketch), N6 (premise P5, $\Delta>0$, in the proof of (19.509); the closing paragraph says what is proved), N7 ($0.2243$ with $ABCD=171{,}501.9$; $0.22425$ with the printed number), N8 ($0.44$ per cent), N9 (the Problems preface names the type H and machine-text dates), N10 (p. 183 in note 191-5), N11 ("within $10$"), N12 (the unit in N3 of the notation), N13 (the quotients give $13{,}347.4$; the cell $19{,}155$; `ep1910_engines.py` checks 19,155 with tolerance 0.5), N14 (as B-B5).

Review B: N1 ("the program" is "the calculation" in the body, 12 places; the notes and the rule of Notation N1 keep "the program of this section"; `xref_check.py` now fails on `.py` names, see B-B1), N2 ("the scan", "the volume"), N3 (type H for all three lives in notes 190-2 and 192-7), N6 ("acts" in note 197-1), N7 (the head, line 25 and the caption of Fig. 19.1 say that the day 31 March 1858 is known by the place of the minute in the volume; the SVG of Fig. 19.1 is not redrawn).

## Non-blocking items: not applied

- B-N4 (`CH20-PLAN.md` line 185, `CH20-FRAME.md` lines 20 and 25 say that chapter 19 hands on Rankine's art. 57 with Herapath and Waterston and ends on the paper of 24 April 1865): these are files of chapter 20; the stage forbids editing them. Open item for the main session or the chapter 20 stage. Chapter 19 is unchanged: it does not name Herapath or Waterston.
- B-N5 (Rijksmuseum mark of Fig. 19.7 not reopened): the reviewer states that the mark satisfies the rule; nothing to change.
- B-N8 (the ch18 links of the form `/page/n{leaf}`): another chapter's files. Already open in `ch18/FIXES.md` (later corrections).
- A-N5 as an optional full step (the constants $C_1$, $C_2$ of the end regions): not worked out; the text states that it is a sketch and names the numerical case of (19.505) as the check.
- The notes keep "the program of this section" (in several notes): they name the script that holds the check and are not the reader's text; `xref_check.py` does not flag them.

## Scripts

All run with `python -X utf8 -I` from ROOT. All PASS: `units.py` (224 checks), `ep191_pambour.py` (122), `ep192_patents.py` (26), `ep193_rankine_cycle.py` (116), `ep194_hirn.py` (110), `ep195_clausius_cycle.py` (89), `ep196_pambour_numbers.py` (132), `ep197_hirn_report.py` (52), `ep198_glasgow_dates.py` (28), `ep199_manual.py` (48), `ep1910_engines.py` (70), `xref_check.py`, `symbol_scan.py` (0 undeclared), `problems.py` (80). Then in order: `add_links.py` (0 added, 111 present), `add_figures.py` (0 inserted, 14 figures, 12 image files used once, 5 plotted files), `break_wide.py` (0 of 1 wrapped), `build_html.py` (`ch19/chapter19.html`, 613,251 bytes, 4,616 math items), `render_check.py` on port 8800 (PASS: 0 wide blocks, 0 MathJax errors, 0 bad images, 17 images). `check_links.py`: see the report of the repair. No server was started and no process was stopped.
