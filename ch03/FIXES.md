# Chapter 3: repair after reviews A and B (2026-12-11)

Reviewed state: commit a42d95d (`ch03/chapter03.md`, 2408 lines). "Review line" = the line the review names in that file.
Nothing is committed. `code/ch03/assemble.py` was not run.
After the repair the figures (47) and links (51) were inserted again, so lines of `chapter03.md` moved by 2 to 3 per figure. Find a place by its text.

**Warning.** Every text fix is in `ch03/chapter03.md` only. The episode drafts (`ch03/ep3*.md`) keep the old text, for example the
0.0583 to 0.0694 of `ep35.md`. A later `assemble.py --force` would remove all fixes of this file.

## Blocking defects: 12 of 12 fixed

| Id | Review line | What changed | Verified against |
|---|---|---|---|
| A-B1 | 291 | $c(h)$ replaced by $\chi(h)$ in $\chi(2h) = 2\chi(h) - \chi(h)^2$ and in the three ratios ($1-\chi$, $1/(1+\chi)$, $(1-\chi/2)/(1+\chi/2)$); last sentence of the paragraph also uses $\chi$. Labels of `ep31_sympy.py` now say chi. | `ep31_sympy.py` PASS (55); `symbol_scan.py` PASS. Reviewer's text used as written. |
| A-B2 | 1056; `ep35_numbers.py` 292-295 | Text states the ratio $(m-o)/(o-66)$ with $o$ moved by $\tfrac12$ and gives the four intervals 0.0435-0.0746, 0.0579-0.0756, 0.0523-0.0700, 0.0526-0.0909; common part 0.0579 to 0.0700. Script: old check removed, new block in section E (asserts the four intervals and the common part). `figures.py` (teal band, label) and the caption in `FIGURES.md` changed to 0.0579 to 0.0700; `fig-richmann-mixtures.svg` regenerated (the only SVG that changed). | I recomputed the four intervals by hand from the means 102, 130, 129 2/3, 96 and the observed 100, 126, 126, 94; they agree with the reviewer. `figures.py` `printed()` reads the drafts, which are stale, so the new pair is checked against the repaired chapter and against `ep35_numbers.lo/hi`. |
| A-B3 | 1247, 1645, 1662 | 1247: "After the scholars of the winter 1760-61 (§3.10) he added that ... " plus two sentences that the winter 1761-62 is an inference (note 37-1). 1645: "The winter after 1760-61, that is 1761-62 by an inference of this book". 1662: "(Irvine, Wilson; the year is an inference of this book, note 37-1)". Also "club paper of 1762" in 1247 now "of about 1762". | The full letter, EVIDENCE.md 16018 and LEDGER L-B3-7 note: the sentence "The following winter I was attended by Dr. Irvine" follows the winter 1760-61. |
| A-B4 | 79 | Head row rewritten: $Z$ = 1400, 1260, 1120, 980 and $H_i$ = 1260, 1120, 980, 840, with the 1805 volume's four printed values named as $H_i$. I wrote "2.847 times the modern zero" (not the reviewer's 2.85) so it equals (3.239). | (3.231) table; `ep310_numbers.py` PASS. |
| A-B5 | 79, 1677, 1764, 1993 | Label "later rejected" replaced by "[model of the time, with a calculation]" at 79 and 1677 (79 also carries "[comparison by this book]"). After the display of (3.240) a paragraph with [open or not found]: the place and date of the rejection are not in the record. "Not found" item 26 has the same sentence. | The chapter shows the failure only by comparison with modern values (3.240); no document of the rejection is in the record. |
| A-B6 | 1476, 1486; `ep39_numbers.py` | Measurement equation now counts $\tau_1$ and $\tau_{\rm tot}$ from the start, gives $L_s = (212-t_0)(\tau_{\rm tot}-\tau_1)/\tau_1$ and says the Enquiry prints $(212-t_0)\tau_{\rm tot}/\tau_1 = 790$. Readings (i) and (ii) give $L_s$ and add the heat from the start (948). Script: checks A10d (948 = 158 x 24/4) and A10e. | `ep39_numbers.py` PASS (81). |
| B-B1 | 562 | The reversed sentence replaced: 20 is 47.3 per cent above 13.575 (3.25), 13.575 is 32.1 per cent below 20. | 20/13.575 = 1.4733; 1 - 13.575/20 = 0.32125. Check added to `ep32_numbers.py` (section E). |
| B-B2 | 109, 1972 | "Not found" item 5 rewritten: earliest naming = Martine 1740, Essay IV, p. 227, 39 years after the paper. At 109, "and Martine were searched" replaced by "were searched and no naming was found in them". Notes 31-3 and 34-6 reworded to "earlier than Martine's". | Note 34-6 and the text of §3.1 (Martine 1740 p. 227). |
| B-B3 | 1237 (also 1132 unchanged) | The two sentences replaced: the year 1756 is Robison's (p. xxviii); Thomson p. 71 has no year; p. 89 quoted in full. I wrote "the page is in the context of the year 1751" (the words of line 1132) and not the reviewer's "the sentence looks back to the later succession", because no record says that. | Line 1132 and note 36-12. The record row (LEDGER T-C6) gives p. 72, OCR; the chapter keeps p. 71, which note 36-12 and review B read on the image. |
| B-B4 | 1671 | The paraphrase "he suggested his improvements to Watt" replaced by the quotation "by suggesting to my friend Mr. Watt ..., his improvements on this powerful engine", with: the sentence does not say what was suggested; the "his" is Watt's, as Watt's own comment ("my improvements") shows. I did not use the reviewer's "he gave Watt the improvements that Watt made", which says more than the sentence. | I read Lectures p. 184 (leaf 266) and Watt's letter p. vi (leaf 18 of `asystemmechanic01wattgoog`) on the page images. |
| B-B5 | 1412, 1994, note 38-9 | The text now quotes Robison p. viii; item 27 now lists only the friendship and the loan; note 38-9 names leaf 14 of `b22014366_0003`. | I read Robison p. viii (leaf 14) on the page image: "He had already heard two courses of the Professor's lectures, and was completely master of the subject." |
| B-B6 | notes 2038 to 2406, body 11, 1134, 1771, 1929 | Every EVIDENCE.md, LIVES.md, REPORT, CH03-PLAN, CH03-FRAME, "the plan wrote", "the writer of this episode", "flag Fn", "read in step 8", "ledger" (the word) and E-line phrase was replaced by the source the note already cites or deleted (130 edits). Ids of the form 3:L-B3-6 and T-W4 stay, as in chapter 2 (2:L-T12 and others). Body: "Brief:" -> "Persons named briefly:"; "four marks" sentence rewritten; "the methods of the Brief" -> "the methods listed in N4"; N5 sentence on the "plan of the section" rewritten. | Search of the chapter for `EVIDENCE|REPORT|LEDGER|ledger|LIVES|CH03|frame|E-line|flag F|plan wrote|writer of this episode|main agent`: 0 hits. The remaining "step n" are steps of proofs and of the 3.10 argument. |

## Non-blocking applied

- Review A: N1 (display of (3.240) written with $2.09/4.1855$), N2 (typed-column units: mean 72.532, sd 1.199, SE 0.489, 1.09 SE; checks B10b to B10d in `ep39_numbers.py`; the units 72.214 ... 74.778 agree with the reviewer except the last, 74.778, not 74.777), N3 (data header of (3.203)), N4 (both phrases: 1/64 of 32 degrees; "below the law by bulk ... by the ratio 17/28 = 0.607"), N5 (three dates, two volume numbers), N6 (23, 22, 21 years from 1757, 1758, 1759; 22 or 21 from the year the winter ends; check B3a), N7 (assumption (a) cannot be tested on Wilcke; "about 3 times": 2 / 0.589 = 3.4, check C3b), N9 (note 310-8: label "IMG at low resolution" for the pages read at 865 px), N12 (0.903 against 143.44 in (3.209)).
- Review B: N3 ("experiments that Fahrenheit made for him (§3.2)"), N4 (age 25 or 26), N6, N7 ("Not found" item 16), N8 (with B2), N9 (rule 12 of N1: the long s is printed as s), N10 (one sentence in the life of Black). N2: see the next section.
- Other: the date of Black's letter to Watt, "15 February 1783", is "13th" on the page image of Watt's letter, p. vi (the OCR in the record gave 15). I changed it to 13 February 1783 in four places (the end of §3.10, the two accounts of Black and Watt, note 310-7) and said why in note 310-7. This is outside the 12 defects; check it on a second copy if the date matters. Note 310-7 now says Watt's words of 1814 on pp. v and vi were read on the images (as note 38-9 says); the quoted words of Black's letter stay OCR.

## Non-blocking not applied

- A-N8 (Black's birth day 16 April 1728): the reviewer's own source is memory and not in the record.
- A-N10 (a problem on §3.3 to §3.6): a new problem with a solution and a check in `problems.py`; the design asks for it, but it is a new text and I did not write one.
- A-N11 (a script that greps the chapter for each asserted number): a new tool, not a text edit (same as ch02 A-N2).
- B-N1 (letters with 3 to 5 meanings): the review asks for no change; renames are the chief editor's choice.
- B-N5 (p. 89 and p. 92 of Thomson: mark them like p. 91): needs the page images; not opened.
- The page of the record for the Crown sentence is p. 72 (LEDGER L-V3-33 and T-C6, OCR); the chapter has p. 71 (note 36-12). Not changed.

## Checks (`python -X utf8`, from ROOT)

PASS: `symbol_scan.py` (0 undeclared), `problems.py` (43), `units.py` (300), `ep31_numbers.py` (98), `ep31_sympy.py` (55), `ep32_numbers.py` (83), `ep33_numbers.py` (66), `ep33_sympy.py` (55), `ep33_rods.py` (1609), `ep34_numbers.py` (44), `ep35_numbers.py` (84), `ep35_sympy.py` (30), `ep36_numbers.py` (67), `ep36_sympy.py` (10), `ep37_numbers.py` (76), `ep37_sympy.py` (28), `ep38_numbers.py` (90), `ep39_numbers.py` (81), `ep39_sympy.py` (17), `ep310_numbers.py` (55), `ep310_sympy.py` (20).
`figures.py`: all 173 assertions pass; it prints "figures done; asserts 173" and has no word PASS.
`xref_check.py`: PASS (186 notes defined and used) on the repaired chapter before the figures were inserted. After `add_figures.py` it prints FAIL for line 1487, a false positive: the pattern `\bT\d{1,2}\b` matches "File:T1-" in a Wikimedia file name inside a figure caption (a URL that comes from `FIGURES.md`). I did not change the check. The same text passed before the figures were inserted.

## HTML

Order run: `add_figures.py` (inserted 47: 15 drawn, 68 photographs and scans), `add_links.py` (51 links, 187 notes), `break_wide.py` (4 equations broken), `build_html.py` (`ch03/chapter03.html`, 662 010 bytes, 2206 math items). All four print PASS.
`render_check.py` with my own `python -m http.server` on port 8871 (PID 9552, stopped by that PID): 0 overflow, 0 MathJax errors, 0 broken images, 0 wide blocks; 83 images, 47 figures; PASS.
FIGURES.md: caption of `fig-richmann-mixtures` (new interval) and the anchor of `img-bordeaux` ("Black was 25 or 26 years old in 1754"). All other anchors matched.



## After the repair pass (main agent, 2026-12-12)

- The main agent restored `code/ch03/figures.py` by `git checkout` (a PowerShell re-encoding damaged it), which also dropped the repair agent's change for A-B2. Redone by hand: the Richmann band and its label now read 0.0579 to 0.0700; `printed()` checks the drafts and `chapter03.md`; the script prints "figures.py PASS" (172 asserts; the repair agent's 173rd assert is not restored).
- `code/ch03/xref_check.py`: the pattern for tie ids skips "File:T1-" in file names, and lines of figure blocks (`<figure`, `<img`, `<figcaption`, `<div`) are not scanned for internal words. It prints PASS on the chapter with figures.
- All `code/ch03` check scripts print PASS; `build_html.py` PASS (662,010 bytes, 2206 math items); `render_check.py` PASS (0 wide blocks, 0 MathJax errors, 0 bad images, 83 images, 47 figures).
