# Chapter 18: repair after reviews A and B (2026-12-13)

Reviewed state: `ch18/chapter18.md` of commit bed7449. Review A (axis P: 2 blocking, A-B1 and A-B2, 12 non-blocking A-N1 to A-N12) and review B (5 blocking, B-B1 to B-B5, 13 non-blocking B-N1 to B-N13) were applied together. Every edit was found by its text, not by its line number, and each old text was counted before any file was written (every count was as expected). Nothing is committed. `code/ch18/assemble.py` was never run. Files are UTF-8 without BOM and with LF.

**Scope limit.** Written: `ch18/chapter18.md`, `ch18/chapter18.html` (rebuilt by `build_html.py`), `ch18/FIGURES.md`, `ch18/img/MANIFEST.md`, `ch18/FIXES.md`, and the scripts `add_figures.py`, `add_links.py`, `xref_check.py`, `ep182_dissipation.py`. The drafts `ep181.md` to `ep1810.md`, `ASSEMBLY.md`, `AGENT-REPORTS.md` and `assemble.py` were not changed and hold the pre-repair text (in particular the alt text "bearded man" for `joule-1860.jpg` at `assemble.py` line 445). If the chapter is built again from the drafts, the repairs are lost.

## Blocking defects: 7 of 7 fixed

| Id | Defect | Change | Check |
|---|---|---|---|
| A-B1 | Premises P5, P6, P7 used by Lemma L and not named (section 18.7, Layer 2) | The five replacements of the review: P5, P6 and P7 are named in the premise list and in the proof of Lemma L (with (18.376) from P6, (18.364) from P5, P6, P7, (18.379) the definition of T); the three bracket labels and the sentence "It uses premises" now read "P1, P2 and P4 to P9" | `xref_check.py` PASS |
| A-B2 | The n-part engine condition stated without proof (line 299) | The review's proof is in the text as "Proof for n parts", steps (i) to (vi): the sum of c_k ln x_k does not decrease, X >= G, W <= J(sum c_k x_k - (sum c_k) G). The statement that a perfect process reaches the bound is kept as shown for n = 2 only (premise Q4, gap G5). Line 315 now says "the existence of a perfect process for n > 2 parts is not shown (G5)". `ep182_dissipation.py` section H checks step (iii) symbolically and the geometric mean for three parts (4 new checks). N6 has a row for the letters G, i, j, k (needed by `symbol_scan.py`) | `ep182_dissipation.py` PASS (42); `symbol_scan.py` PASS |
| B-B1 | Fig. 18.4 item (1) "bearded man" | I opened `img/joule-1860.jpg`: clean-shaven, side whiskers. Caption now "a man with side whiskers and no beard", and says that this book finds the face to be that of item (6), the portrait after Patten of 1863, which names Joule on the print. The `alt` text in the chapter and the row of `img/MANIFEST.md` are changed too. `add_figures.py` does not assert the old wording | `add_figures.py` PASS |
| B-B2 | Note 188-6 gives leaves n382 and n720 | Now n389 and n727 (the leaves of the links) | PASS |
| B-B3 | Note 188-3: leaf minus 37 | Now minus 40, with "for pp. 309 and 310" kept | PASS |
| B-B4 | "E16" and "E17" in the head (line 41) | Replaced by "the letter of 7 June 1852, §17.8" and "dates and the two quotations", as the review gives it | `xref_check.py` PASS |
| B-B5 | "Not found" item 1 against note 181-1 | I read section 18.1 (lines 77 to 211): every page of V-20 that it cites carries "IMG", and it has no OCR mark on a page of V-20 (the only "OCR" in that section is p. 358 of Part II, treated under A-N5). Note 181-1 says all eight pages were read on the image. So the "Not found" line was wrong and the note stays. Item 1 now names the pages of Part IV (*Trans. RSE* 20, part II, §80 at p. 297), which note 181-1 says were not opened | PASS |

## Non-blocking items: applied

Review A:
- A-N1 (§18.6, Item 4): "by P1, the heats drawn at the two temperatures have opposite signs".
- A-N2 (sign of W): the sentence is replaced by the review's: W' = -W gives -W' + J sum H = 0; with H' = -H the equation reads W' + J sum H' = 0.
- A-N3 (Clausius (14)): "The book takes (14) as printed; the form Q_v = C dp/dt is not independent evidence"; premise P14 (dp/dt is not 0) named.
- A-N4 (P4): the continuity and density sentence added.
- A-N5 (p. 358): note 184-2 lists p. 358 among the pages read on the image, line 193 says "(p. 358, IMG)" and the paragraph of (18.190) says "On p. 358 (IMG)". Three places against two, so I deleted "OCR" in the table row and in Notation N3 (now "IMG"). Not decided from the scan: I opened no page image in this repair.
- A-N7: the second translation of p. 400 (with the stray `1")`) is deleted.
- A-N10: "Premise P4" for (18.550) added.
- A-N12: "(for E = 1/273)" after "JE = 5.092". The same note in Solution 18.1 is not added: `problems.py` checks the text "5.094 and 0.976" in the Solutions, so I kept the Solution as it is.

Review B:
- B-N1: Rade caption has the term caveat (life plus 70 years or less; not life plus 100 years, until 2032).
- B-N2: Hirn statue. I read the page of the tourist site visit.alsace (https://visit.alsace/en/235008814-monument-dedicated-to-hirn), which says "His statue was made by Bartholdi and was inaugurated just four years after Hirn's death, in 1894." The caption now says the date is not on the monument and gives 1894 with that source. The 1890 in a list of works of Bartholdi I saw only in a search summary, not on a page I read, so it is not in the caption. `add_figures.py` asserts "inaugurated in 1894".
- B-N2a: `MANIFEST.md` Hirn row names the tag PD-self as the photographer's release and the statue as public domain by age.
- B-N3: Zurich caption: "the death date of the artist was not found; the print is dated 1865, so a death after 1955 would need an age above 105 years, and the print is public domain by age." `add_figures.py` asserts the new words; `FIGURES.md` and `MANIFEST.md` are changed with it.
- B-N4: "Drawn by this book." (no script path in the Fig. 18.1 caption).
- B-N6: "in the polite form of a colleague" deleted.
- B-N7: "No tie is found. The printed acts are an exchange of views in print."
- B-N8: note 188-6: "type H for the printed list of patents (a list compiled by the biographer in 1910)".
- B-N9: Notation N1 rule 1 reads "One symbol has one meaning in a section, unless N2 or N6 says otherwise."
- B-N11: note 183-2 links to leaf n266. The rule in `add_links.py` has the leaf 266 too, so a rerun finds the link present (76 present, 0 added).
- New check: `xref_check.py` now fails on a ledger event id of the form E16 (`\bE\d{1,3}\b`) in the text, captions and notes, skipping quotations, HTML comments and math. I tested it on a planted copy that has "(E16, letter of 7 June 1852)" in line 41: it failed with "ledger event id [E16], line 41". The real file has 0.

## Non-blocking items: not applied

- A-N6 (no page-level IMG or OCR mark for pp. 385 to 389 and 391 to 397 of the paper of 1865): the true reading status is not known to me, and I opened no page image. Open item: a sentence in note 1810-3 and marks on the quotations.
- A-N8 ("p. 32 OCR, p. 33 IMG"; "100" in note 1810-9): same reason.
- A-N9 (line 1712, "the section on special bodies"): the number of the section that ends on p. 385 is not known to me. Not changed.
- A-N11 (G5 cited with the section): ASSEMBLY.md is not in the scope of this repair; the chapter text cites G5 only inside its own section.
- B-N5 ("machine text" to "OCR text", 32 places; "program" in 11 places): a global change of wording in the reader's text with no defect named; the drafts `assemble.py` and `ep183_supplement.py` use "machine text". Open item for the main session.
- B-N10 (20 numbers out of order): the review says no change.
- B-N12 (chapter 17 prints ledger ids at lines 2466, 2695 and 3349): outside the scope of this repair (another chapter's file). Open item for the next pass of chapter 17.
- B-N13 (52 days): checked. Belfast in section 18.3 is Friday 3 September 1852 (`ep183_supplement.py` A, `units.py`); 13 July to 3 September is 52 days, and 3 September to 11 December is 99 days, as the text says. No change.

## Scripts

All run with `python -X utf8 -I` from ROOT. All PASS: `units.py` (705 checks), `ep181_partV.py` (55), `ep182_dissipation.py` (42), `ep183_supplement.py` (81), `ep184_plug.py` (165), `ep185_rankine.py`, `ep186_thomson.py`, `ep187_clausius.py`, `ep188_letters.py`, `ep189_clausius.py` (57), `ep1810_entropy.py` (27), `xref_check.py` (0 ledger ids, 0 event ids), `symbol_scan.py` (0 undeclared), `problems.py` (80 checks). Then in order: `add_links.py` (0 added, 76 present), `add_figures.py` (0 inserted, 20 figures, 37 images and 4 plots used once), `break_wide.py` (0 of 8 wrapped), `build_html.py` (`ch18/chapter18.html`, 540 591 bytes, 3413 math items), `render_check.py` on port 8800 (PASS, 0 wide blocks, 41 images). First failures on the way: `symbol_scan.py` (letters G, j, k of the new proof: a row added to N6), `problems.py` (my edit of Solution 18.1: undone), `add_links.py` (the rule for note 183-2 had no leaf: rule changed to leaf 266). I started no server and stopped no process.


## Later corrections (2026-12-14)

- DONE 2026-12-14 (see "Result" below). Was: OPEN (from ch19 W4): code/ch18/add_links.py builds links as `/page/n{leaf}`. For some items the archive.org viewer index differs from the leaf by 1 to about 7 (seen for Phil. Trans. 144 and Thomson vol. 1), so those ch18 links probably open the wrong page. Fix: check every ch18 link against the item's page images the way code/ch19/check_links.py does, correct the targets in chapter18.md, rebuild the HTML, run render_check. The note texts are not affected.

  Result (2026-12-14, repair agent):
  - Checked: all 76 link rules of `add_links.py`: 67 point to a page (42 distinct item and leaf pairs) and 9 to an item (no leaf). New script `code/ch18/check_links.py` (it follows `code/ch19/check_links.py`; every archive id is validated against letters, digits, dot, hyphen, underscore before a request). For each (item, leaf) it finds the viewer index N whose page image has the same MD5 as `leafN` of the image service. It also reads the printed page of the leaf from the item's `ID_page_numbers.json` (29 of the 32 items have that file) and compares it with the first page named in the note text; all agree (the leaves of the first form were right, only the index was wrong). A first page that the file does not number (Annalen 93 leaf 0 = p. 481, Annalen 125 leaf 0 = p. 353) is read from the numbered leaf next to it.
  - Wrong: 50 of the 76 links (32 of the 42 pairs) had N different from the leaf, by 1 to 13 (for example Phil. Trans. 144 leaf 351 is viewer index 348, Thomson vol. 1 leaf 349 is index 342, Phil. Mag. ser. 4 vol. 4 leaf 507 is index 494). The 26 other links were right: 17 page links (Proc. RSE 3 and 4, the six Annalen items, where leaf and viewer index are equal) and the 9 item links. Note 183-2 (Thomson, Life vol. 1 p. 232): leaf 266 shows p. 232 (opened on the page image) but the viewer does not show that leaf (no page image of the viewer equals it, and the page-number file has no leaf 266); its link now goes to the item, as the first form of the script did before B-N11.
  - Changed: only link targets in `ch18/chapter18.md` (24 note lines); no note text. `add_links.py` has a new table `TABLE` (item, leaf to viewer index) and a function `url()`; a link with another target is now replaced, so a second run changes nothing (run twice: 50 corrected, then 0 added, 0 corrected, 76 present). The `/page/{printed page}` form was not used: ch19 uses `/page/nN` too, and the page-number files do not map every cited page.
  - Not checked: the page that a note without a page number names (for example the link of note 185-1 to Trans. RSE 20, leaf 595); there the leaf of the first form stays, and only its index was corrected.
  - Scripts (python -X utf8 -I, from ROOT), all PASS: `check_links.py` (42 pairs, 47 distinct targets), `xref_check.py`, `symbol_scan.py` (0 undeclared), `problems.py` (80 checks), `build_html.py` (`ch18/chapter18.html`, 540 581 bytes, 3413 math items), `render_check.py` on port 8800 (0 wide blocks, 41 images, 0 bad images). I started no server and stopped no process; `assemble.py` was not run.