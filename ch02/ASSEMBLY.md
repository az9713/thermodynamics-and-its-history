# Assembly of chapter 2 (step 8), 2026-12-11

Internal note. It lists each change made to assemble `ch02/chapter02.md`, with the location and the reason, and the items that stay open.

## 1. Order of work

1. `code/ch02/assemble.py` (new) reads `ch02/ep21.md` to `ch02/ep29.md` and `ch02/ep210.md`, and three sections of `ch02/CH02-FRAME.md` (Results from outside, Results proved, Units) and its Notation part. It applies 92 single edits. Each edit asserts its count of matches, so a changed draft stops the script. It then asserts that every `\tag` and every note id of the drafts is in the output.
2. Without `--force` the script does not overwrite `chapter02.md`. With `--force` it keeps the hand-written text between `<!-- HAND-WRITTEN END MATTER START -->` and `<!-- HAND-WRITTEN END MATTER END -->`. A rebuild was tested: the output is the same text (only the line ends, CRLF, differ from a copy edited with `sed`).
3. The end matter (N5, N6, Not found, Problems, Solutions) was written by hand between the markers.
4. `code/ch02/problems.py` and `code/ch02/xref_check.py` (new) were written and run.
5. The episode drafts, the frame, chapter 1 and all files outside `ch02/` and `code/ch02/` were not changed.

## 2. Joins

Rule (CH02-PLAN §10): the last paragraph of section k and the first paragraph of section k+1 share a named person, a dated document or the vessel; a "two dates only" join is stated in the text.

| Join | Shared item | Change at assembly |
|---|---|---|
| 2.1 → 2.2 | Papin; Huygens to Oldenburg, 11 Jul. 1675; Birch | "Episode 2.k" became "§2.k" at the end of §2.1. The recap at the start of §2.2 was shortened. |
| 2.2 → 2.3 | Papin; Birch IV p. 553 (23 Nov. 1687); *Acta Erud.* Sept. 1688 | The Birch p. 553 quote at the start of §2.3 became a pointer to §2.2 (it was quoted twice). |
| 2.3 → 2.4 | *Acta Erud.* 1688, cited by Papin in 1690; the vessel | The p. 501 quote in §2.3 became a pointer to §2.1. The p. 116 quote in §2.4 became a pointer to §2.1; "prout testari" is kept. |
| 2.4 → 2.5 | two dates only (1695; 25 Jul. 1698) | No change: §2.5 says "The join between the two episodes is two dates only". |
| 2.5 → 2.6 | two dates only (14 Jun. 1699 OS; 20 Jun. 1699 NS) | Heading style of §2.5 and §2.6 set (§4). The text says "two dates only". |
| 2.6 → 2.7 | two dates only (1698, 1705 letters) | The text says "two dates only". The Huygens 1694 quote in §2.7 became a pointer to §2.4. |
| 2.7 → 2.8 | Savery's patent, named by Papin on 11 Feb. 1708 | No duplicate found. |
| 2.8 → 2.9 | Desaguliers 1744 p. 533; Newcomen's cylinder | The first paragraph of §2.9 no longer repeats the N.B. and the bargain quotes. "not being either Philosophers" is short in §2.9 and §2.10, with a pointer to §2.8. |
| 2.9 → 2.10 | the vessel (Blake); York Buildings (Fitz-Gerald) | The York Buildings quote at the start of §2.10 is short. |

In §2.5, "The letters themselves were not read" became a statement that the Register copy RBO/9/82 p. 211 was read on the page image and is quoted in §2.7 (the §2.7 writer read it).

## 3. Internal citations removed from the body

Rule: the body does not cite REPORT, frame, ledger, LIVES, tie events or scripts. Notes cite the original sources; ledger ids stay in notes.

- Generic regex edits: "frame, Units" became "chapter head, Units"; "CH02-FRAME, notation rule k", "frame, Notation, rule k" and "(notation, rule k)" became "Notation, N1, rule k"; "(frame, Uncertainty)" became "(Notation, N4)"; "(frame table)" became "(Notation, N2)"; " (tie event Tn)" was removed.
- About 50 single edits moved a provenance from the body into a note (`note_add`). Examples: T1 into [^21-6]; T2 and the OCR provenance into [^22-1]; T9 into [^22-4]; T10 into [^22-8]; the 149.62 reading into [^29-20]; "frame printed 14.96" into [^210-29].
- Notes that cited only internal files were given the original source: [^25-1], [^25-3], [^25-24], [^25-27], [^25-30], [^25-37], [^26-14], [^26-35], [^29-30], [^29-31].
- The 1914 reprint label was added to [^20-1], [^24-15] and [^26-35] (the §2.7 writer found that "Papin 1707" is the 25 May 1914 reprint).
- Script pointers stay as HTML comments `<!-- code: ... -->`, as in chapter 1.
- `xref_check.py` fails on these patterns in the body: REPORT n, CH02-, ledger, LIVES.md, Annex A/B, design 3., BOOK-DESIGN, main agent, this writer, the word frame ("plug-frame" excepted), tie Tn, Tnn, E-line, .py, decision n. The words "tie event" remain as method words (chapter 1 uses them 12 times); "step 6" in §2.6 is a step of Amontons's mill chain, not a project step.

## 4. One heading style and one notation

- Headings: `## 2.k Place, date. Title`, then `####` sub-headings. §2.5 and §2.6 were brought to this form ("## 2.5 London, 1698 to 1702. Savery: water raised by fire without a piston"; "## 2.6 Paris, 20 June 1699. Amontons: a mill moved by fire, counted in horses"), with numbered `####` sub-headings.
- One Notation section at the end ("## Notation of the chapter"): N1 Rules, N2 Table of symbols (global), N3 Values of p0, N4 Uncertainty (the four items of a measured finding replace the text "Design 3.6 rule 6"), N5 Numbering, N6 Symbols that the sections add.
- Symbols renamed because they clashed with N2 or with g:

| Section | Draft | Chapter | Reason |
|---|---|---|---|
| §2.3 | $g(r)$ | $\kappa(r)$ (12 places) | $g$ is gravity in §2.2, §2.4, §2.5, §2.7, §2.10 |
| §2.4 | $\delta$ | $\varepsilon$ (8 places) | $\delta$ is the duty of N2 |
| §2.7 | $A$, $B$ | $Y_1$, $Y_2$ | $A$ is the piston area of N2 |
| §2.7 | $\alpha$, $\beta$ | $\xi_1$, $\xi_2$ | $\beta$ is the steam ratio of N2 |
| §2.8 | $l$ | $h$ | N2 has $h$ for the stroke |
| §2.9 | $c$ (coal rate) | $C$ | $c$ is the pounds in a long hundred in the same section |
| §2.10 | $W$ (pump load) | $Q$ (also $kW$ → $kQ$) | $W$ is work in N2; N2 has $Q$ for a weight lifted |

- The scripts keep the draft letters; N6 says so.
- N6 was reconciled with a scan of every letter in the math of each section. Added after the scan: $V$, $V_0$ (§2.6), $x$, $y$ of the jet (§2.7), $V$, $\chi$, $\chi'$, $u$, $P(x)$, $\alpha_1$, $\alpha_2$ (§2.10). One letter has two meanings in one section: $x$ in §2.7 ($V/V_0$, and the jet position in one paragraph); N6 states it.
- Heading levels: `###` for Situation, Work and Consequence (and the four head sections), `####` numbered sub-headings inside Work, in all ten sections (checked with grep).
- Local letters used in more than one section with different meanings ($q$, $\mu$, $u$, $F$, $R$, $\alpha$, $\rho$, $c$, $w$, $\theta$, $\lambda$) were not renamed: each has one meaning inside its section, and N6 lists them by section.

## 5. Contradictions resolved

Rule: a writer's reading of a page image wins over the frame; two writers who disagree without an image are both kept.

| Item | Frame | Chapter | Basis |
|---|---|---|---|
| Long hundred | 112 lb | 112 lb on (2.181), 120 lb as a competing reading (2.182); Units table cell changed | §2.9 writer: 120 lb also fits "between 11 and 12" and gives 5800 lb on p. 468 exactly; no image settles it |
| Beighton 7-inch difference 149.62 | a decimal | does not exist (columns are hogsheads and gallons); note [^29-20] | §2.9 writer, image p. 535 |
| Smeaton virtual head | 14.96 | 14.95 (14.954); note [^210-29] | §2.10 writer, computation |
| (2.222), (2.233) in "Results proved" | single claims | (2.222) and (2.223a) to (2.223d) with the mass condition and the fixed part of the cycle; (2.233) adds "6 of them also lie beyond the bound of their printed digits" | §2.10 writer |
| N4 Bélidor | 15 strokes observed | the 15 strokes are a rule ("ordinairement"); only the equal times are "observé" | §2.9 writer, image of art. 1314 |
| N4 Fitz-Gerald | one change | two different changes (claim and withdrawal) | §2.10 writer |
| N4 Smeaton | p. 123 OCR | p. 123 read on the image; the bound applies to the departure from the maxims | §2.10 writer, image |
| (2.3) proof | (M+) | (M−) | §2.1 writer |
| Papin 1707 | "first printing" | 1914 reprint, in every quote | §2.7 writer, colophon leaf 73 |
| Savery horse quote (2.90) | OCR, page not identified | *Miner's Friend* pp. 29 to 30, image | §2.5 writer |
| Papin with Boyle | from 1679 (chapter 1) | from 1676 or earlier, stated in §2.2 as a correction owed to chapter 1, as a document (OC8 p. 172, image); chapter 1 not edited | §2.1/2.2 writer, image |
| (2.172) | cited, no anchor | bold label "**(2.172)** [open or not found]" | needed for the cross-reference check |
| (2.184) in §2.10 (steel-yard) | (2.184) | (2.184a), two places | the steel-yard is (2.184a) in §2.9 |
| Rule 5 of N1 | one number | "(2.69) and (2.70)" | §2.4 writer |

Kept with both readings: Gerland "vorheert" (image, §2.7 writer) against "verheert" (plan and LIVES; no image) — the text uses the image reading; Barney "ye later" (image) against DNB "ye latter"; the boiler 10.01 to 12.22 hogsheads (computed) against the engraved "near 13"; the §2.2 reading of the *Continuation* 1687 pp. 48 to 49 against the §2.4 paraphrase.

One addition to the body: after (2.239), one sentence gives the Griff work with the hundred of 120 lb (368 640 lb·ft a minute, 11.52 horses, 57.60 men), because (2.182) keeps 120 lb as a competing reading. `problems.py` (Problem 2.8) checks it.

## 6. Numbering (task item 4)

Not renumbered. The frame says "A number in this frame is fixed and is not moved", and all 16 draft scripts print the frame numbers; a renumbering would make the text and the scripts disagree. N5 states the blocks and lists the 55 numbers that stand after a larger number, in the order of the text (2.22, 2.24, 2.26, 2.23, 2.25, ..., 2.145, 2.146, 2.184). `xref_check.py` prints the same list.

## 7. Cross-reference check: a departure from the task

The task asks that each cited (2.k) exist as a `\tag`. The drafts number 38 claims with a bold label **(2.k)** only, with no display equation (for example (2.180), (2.182), (2.188), (2.191) to (2.201)). `xref_check.py` therefore accepts two kinds of anchor, `\tag` and the bold label, and reports both: 144 numbers (106 with a `\tag`, 91 with a bold label, 53 with both, 38 with a bold label only). To make every number a `\tag` would need 38 new display equations in the drafts' text; that was not done.

Other output of `xref_check.py`: 334 citations of a number in the text, 120 distinct, all anchored; 257 note definitions, 257 distinct markers used, each defined once; no internal citation in the body; PASS.

## 8. End matter

- N5 and N6 (above).
- "Not found": 47 items, merged from the writers' reports (AGENT-REPORTS.md), CH02-PLAN §7 and frame Part 4.4, with the duplicates removed; each item names its section.
- Problems 2.1 to 2.8 with full Solutions: (2.1) the load with Amontons's and Bélidor's values; (2.2) Huygens's sixth against Papin's fifth; (2.3) Newcomen's rule below 8 inches with both hundreds; (2.4) Beighton's ratio, the pint and the fill; (2.5) Blake's gain with a fixed part of the cycle; (2.6) Smeaton's specimen with the modern g; (2.7) Bélidor's rule of 6 to 5; (2.8) Griff in Smeaton's horses with both hundreds and both hogsheads.

## 9. Scripts (`python -X utf8`, from ROOT)

| Script | Result | Tests |
|---|---|---|
| `assemble.py --force` | "92 single edits PASS" | builds the chapter |
| `xref_check.py` | PASS | the chapter |
| `problems.py` | PASS (568 checks) | recomputes each number of the Solutions; it does not read the Solutions text |
| `units.py` | PASS (185 checks) | the frame's units (draft-level) |
| `ep21_numbers.py`, `ep21_sympy.py`, `ep22_numbers.py`, `ep22_sympy.py`, `ep23_fifth.py` (39), `ep24_steam.py` (41), `ep25_numbers.py` (38), `ep26_numbers.py` (109), `ep27_numbers.py` (48), `ep27_sympy.py` (21), `ep28_numbers.py` (29), `ep28_sympy.py` (5), `ep29_numbers.py` (93), `ep29_sympy.py` (24), `ep210_checks.py` (80) | PASS each | the drafts' numbers; they keep the draft letters (N6) and were not changed |
| `ch02_copy_step6.py` | not run | it writes to `LEDGER.md` and `LIVES.md`, outside `ch02/` and `code/ch02/` |

## 10. Open items

1. Images: the drafts contain no `<figure>`. `ch02/img/` holds 64 files and `MANIFEST.md`; no image was placed in the chapter. The licence doubts of the images report (six JSTOR-marked Phil. Trans. scans; three IA items without a rights field) are for the user.
2. The long hundred: 112 lb or 120 lb is not settled (Not found 34).
3. "vorheert" against "verheert": the plan and LIVES were not changed (outside the allowed folders).
4. Local letters with different meanings in different sections (§4) remain; N6 lists them.
5. The 38 bold-label-only numbers (§7).
6. The 55 out-of-order numbers (§6).
7. The plan and LIVES still say chapter 1 dates Papin's work with Boyle from 1679; chapter 1 was not edited. The user decides the change to chapter 1.
8. The words "tie event" stay in the body as method words.

## 11. Size

`chapter02.md`: 91 229 words with notes, comments and end matter; 71 103 words of body text without notes and comments (before the Notation section). 257 notes. 106 distinct `\tag` numbers; 144 anchored numbers in all.

## 12. Links in the notes (`code/ch02/add_links.py`)

Run on a copy of `chapter02.md` (2026-12-11): 216 links added, 14 hand links repaired; 252 links in the notes (154 to a page), 219 of 257 notes with a link; a second run adds 0 and repairs 0 (asserted in the script). Scan ids: 32 archive.org ids, each checked with the metadata API (title, date), plus MDZ `bsb10843010`, DBNL (OC XXII), DigitaltMuseum 0211815733156 and the Royal Society page of RBO/9/82; the list is in the script's docstring.

The "leaf" of a note is the scan's leafNum (`/page/leafN.jpg`). The viewer link `/page/nK` counts only the leaves that `scandata.xml` marks for the access formats, so K differs from the leaf. The rule per item is taken from `scandata.xml` and proved by byte-identical images nK and leaf(K + off) at two or more leaves (docstring). A page link is built from the printed leaf, or from a page rule that agrees with every printed leaf; otherwise the item is linked. JSTOR "PDF p." and MDZ "canvas" are not mapped (item links).

Hand links repaired (the writers took n = leaf). Each new index is the viewer index of the printed leaf; the printed page was read on the image of the new link:

| Note | Item | Old | New | Page seen on the new link |
|---|---|---|---|---|
| 27-4 | `nouvellemaniere00papigoog` | n13 | n12 | first page of the preface (p. 7, unnumbered) |
| 27-13 | `nouvellemaniere00papigoog` | n28 | n27 | even page with "40. pieds" (p. 20, number not legible on the crop) |
| 27-7 | `leibnizensundhu00leibgoog` | n354 | n353 | 339 |
| 27-8 | same | n360 | n359 | (same rule) |
| 27-9 | same | n373 | n372 | 358 |
| 27-19 | same | n393 | n392 | (same rule) |
| 27-20 | same | n300 | n299 | (same rule) |
| 27-21 | same | n400 | n399 | (same rule) |
| 27-22 | same | n121 | n120 | 106 |
| 27-23 | same | n401 | n400 | (same rule) |
| 27-25 | same | n406 | n405 | (same rule) |
| 27-26 | same | n413 | n412 | (same rule; bytes n412 = leaf 413 proven) |
| 28-3 | `courseofexperime00john_0` | n580 | n544 | 467 |
| 28-9 | same | n675 | n631 | 532 |

Before the repair, n354 opened p. 340 (seen on the image), and n580 opened a Desaguliers leaf 39 leaves later than leaf 580 (by the scandata rule). The Switzer link n96 (28-1) was correct (n = leaf on that scan) and was not changed.

Sample check of new links (image of the link, page read): Acta n527 p. 501, n439 p. 412; Gerland n94 p. 80; Desaguliers n632 p. 533, n543 p. 466, n367 p. 312, n546 p. 469; OC VII n534 p. 499; OC VIII n189 p. 172; Birch IV n560 p. 553; Switzer n96 p. 342; Bélidor n413 p. 324; *Histoire* 1699 n135 p. 104, n291 *Mém.* p. 126; *Mém.* 1702 n324 p. 155; *Histoire* 1705 n164 p. 153; Papin 1707 n29 p. 22; Reports 1812 n194 p. 148; Papin 1681 n21 p. 2 (faint); Savery 1702 n13 p. 4, n19 p. 10, n31 p. 19, n47 p. 35, n88 p. 76. The Savery check found an error in the first rule (n = p + 12 opened p. 7 for p. 4; a plate lies between pp. 10 and 11); the rule is now pp. 4–10: n = p + 9, pp. 11–77: n = p + 12.

Not linked: "As note X" notes (21-9, 21-12, 22-6); notes that cite only catalogues, DNB, reports or modern data (38 notes).

## 13. Figures, images and the HTML page

Scripts in `code/ch02/` (each prints PASS; each is idempotent): `figures.py`, `add_figures.py`, `add_links.py` (section 12), `break_wide.py`, `build_html.py`, `render_check.py`. They were copied from `code/ch01/`; the changes are the paths, the title, the chapter-2 tables and the asserts named below. `assemble.py --force` was not run after these edits: it rebuilds from the drafts and would remove the figures and links.

### (a) Drawn figures: 7 SVG files, `figures.py` (126 asserts)

Each number drawn is recomputed and asserted against the value that the chapter prints, and the printed string is asserted to stand in `chapter02.md`. The tables are not typed again: Beighton's table and steam ratio come from `ep29_numbers.py`, Smeaton's Table I from `ep210_checks.py` (imported; their own asserts run).

1. `fig-timeline.svg`: 27 dated events, 1673 to 1759, each with its section.
2. `fig-cycle-1690.svg`: Papin's cycle of 1690 in four states (piston at the bottom, top, top, bottom). Schematic, not to scale.
3. `fig-residual-air.svg`: (2.45) for r = 1/5 and 1/6 (maxima 0.4781 and 0.5347), the table of §2.3, and κ(r) of (2.54) with the points of (2.53).
4. `fig-loads.svg`: Newcomen's rule N(d) for hundreds of 100, 112 and 120 lb (11.19 and 11.98 at 22 in); the load as a fraction of the atmosphere: Griff 2/3, Beighton 0.54 and 7.86/14.8125, Bélidor 9165 and 9462 of 10 828 against his 5/6.
5. `fig-beighton.svg`: 13 338 against 2669.4 (2426.7 to 2966.0) and 1671.7 [assumption]; the hour column of the 1717 table against 60 times the minute column, 15 bores.
6. `fig-smeaton.svg`: Table I, 27 rows, Power and Effect against their own products, with the digit bound of each row; the 13 rows of (2.233) and the 6 beyond their digits.
7. `fig-fire-mill.svg`: the drum of the fire mill (radii 4 and 6 pieds to scale; the place of the wet quarter is drawn by this book, not from the plate, which stays in `img/doubt/`), and the horses of the chain: 39 2/7, 39.81, 31.82, 32.24, 41.16.

### (b) Images: all 64 files of `img/`, in 29 blocks

`add_figures.py` (image entries written by a helper agent from `img/MANIFEST.md`; drawn entries added here). 36 figure blocks in all, Fig. 2.1 to 2.36, numbered by order of appearance. Asserts: 64 jpgs, each used once, none from `doubt/`, 7 drawn figures, numbers 1 to 36 in order. Captions keep the MANIFEST caveats: dates of late or invented scenes (Münden legend 1887, Figuier's Amontons scene, Crane Court meeting 1873, Borrel medal 1852, the Blois copy, Dartmouth 1814, Marburg about 1885); identifications by one record (Commons or holder title) are said so; the Canaletto tower is not called York Buildings; no age is given for the Karl portraits; the Bélidor plates are not matched to Fresnes; the licence notes (six JSTOR scans with a non-commercial notice on the scan; three IA items with no rights field; the Wolff photograph). Caption facts that the chapter does not state were left out.

### (c) HTML

`break_wide.py` breaks the 5 display blocks that `render_check.py` found wider than the 832 px column: (2.26) 869 px, (2.142) 926, (2.148) 1016, (2.225) 833, (2.235) 845. Layout only; each changed block is asserted equal to its old form with the layout tokens removed. `render_check.py` (its own server on 127.0.0.1:8792, started and stopped by its own process handle): 0 wide equations, 0 MathJax errors, 71 of 71 images loaded, 36 figures, 0 blocks wider than the page, PASS.

### (d) Scripts run (`python -X utf8`, from ROOT)

PASS: `figures.py`, `add_figures.py`, `add_links.py`, `break_wide.py`, `build_html.py`, `render_check.py`, `xref_check.py` (after the figures and again after the links), `problems.py`, `units.py`, and the 15 episode scripts. Not run to PASS: `assemble.py` refuses without `--force` (by design, exit 1), and `--force` would rebuild from the drafts; `ch02_copy_step6.py` writes to `LEDGER.md` and `LIVES.md`, outside `ch02/` and `code/ch02/`.

### (e) Open

1. The licence questions of the MANIFEST (JSTOR scans, IA items without a rights field) are for the user.
2. 38 notes have no link (they cite catalogues, DNB, reports, modern data, or "As note X").
