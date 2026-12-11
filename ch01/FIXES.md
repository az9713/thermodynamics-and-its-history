# Repairs of chapter 1 after REVIEW-A.md and REVIEW-B.md

Date: 11 December 2026. File repaired: `ch01/chapter01.md` (2426 lines at commit 0318592; 2449 lines now). Review lines refer to the reviewed file; "New line" refers to the repaired file. `assemble.py` was not run, `step6-checks/` was not run, and the episode drafts `ep1k.md` and `CH01-FRAME.md` were not changed.

Checks: every script in `code/ch01/` prints PASS (or "ok" for `ch01_copy_step6.py`); `symbol_scan.py` (new) prints PASS; `render_check.py` on a server at port 8793 prints PASS (0 overflow, 0 MathJax errors, 0 bad images, 0 wide blocks; 43 images, 24 figures). The server was started in the background and stopped by its captured PID.

## Review A: blocking defects, 4 accepted (1 changed in detail)

| Id | Review line | Decision | Change | New line |
|---|---|---|---|---|
| B1 | 1612, 1622 | Accepted. The air of the bottle bears the column above NO plus the outer push: that is (1.33), second case, the (M+) form, not (M−). | (b) rewritten: empty receiver, column $c$ above NO, (1.33) second case with 0 for $q$; then $c + q$ by (1.33) second case with $q$ for $p_0$. | 1614, 1624 |
| B2 | 454, 578, 580 | Accepted. The proof covered one reading of the base. | The review's three replacements applied: (1.32)(c) with both readings, the *Derivation* of (1.38) for both readings, and the condition sentence "less than 0.9 inch (under the strict reading, the cord alone)". | 454, 578, 580 |
| B3 | 285, 469, 755, 1048, 1132, 1158, 1182-1220, 1597-1600, 1893, 1896, 1909, 1920 | Accepted, with Review A's letter set (Review B's $\theta$, $\omega$ rejected: $\omega$ looks like $\varpi$ in the same table; $\theta$ would clash with $\theta_k$). | $g(V)\to\chi(V)$; proportion $a:b=c:d \to s_1:s_2=s_3:s_4$; cross-sections $a$, $A \to \alpha$; $\delta z\to\Delta z$; lemma $x\to t$; proof of (1.46) $x_k\to\theta_k$; $H_m\to S_m$; denominator $q\to\mu$; count $k\to K$; relative error $f\to\tau$; "$1/A$" $\to$ "$1/V$ with $V$ = A inches"; $D/C \to \mathrm D/\mathrm C$. N7 rows added ($\theta_k$, $\tau$, $K$, $\mu$, $t$), rows changed ($\varpi$, $f$, $s_1$, $y$), last sentence replaced. | 285, 469, 562, 743, 755, 1048, 1132, 1158, 1182, 1599, 1903-1935 |
| B4 | 1807 | Changed. The review cites p. 128 for both of Power's lengths; "about 42. inches" is on p. 127. | N2 row $L$: whole length of a straight tube, $L - d$ the part above the outside mercury ($\Lambda$ in Problem II); Power's lengths in words, pp. 127 to 128; Mariotte's tube lengths per test. | 1817 |

## Review B: blocking defects, 5 accepted (2 changed in detail)

| Id | Review line | Decision | Change | New line |
|---|---|---|---|---|
| B1 | notation | Accepted as the same repair as A-B3 (letters of Review A; see above). `code/ch01/symbol_scan.py` added. | As A-B3. | as A-B3 |
| B2 | 633, 701, 826, 1194, 1266, 1282, 1288, 1319, 1736, Not found 20 | Accepted. Line 633 changed: the stair and box passage was read again on the images of Defence pp. 60 and 61 (leaves 73, 74) and quoted in full sentences; the second observer stays unnamed. | Process words removed from the reader text; "(script)" removed; item 20 and note 14-9 rewritten; note 10-18 and the head Units line now say that Boyle names *Troy* weight (p. 38) and gives no grains to the ounce (A-N9 in the same edit). | 633, 701, 826, 1194, 1266, 1282, 1288, 1319, 1746, 1960, 2078, 2260 |
| B3 | 871, 1252, 1728 | Accepted. | 871: the observer is not named, so the passage is not a tie event between two persons of the book. 1252: the review's text. 1728: tie list completed (Moray-Boyle-Hooke-Royal Society 12 November 1662; Power-Linus; Boyle-Hooke letter of 18 December 1680), one sentence states the tie rule (B-N9), and the minutes that name two persons without a tie are named as mentions. | 871, 1252, 1730 |
| B4 | joins 1.5→1.6, 1.6→1.7, 1.7→1.8 | Changed for 1.5→1.6 (documents found); accepted as "two dates only" for 1.6→1.7 and 1.7→1.8. | See "B4 searches" below. 1.5→1.6: Birch *History* vol. 2 pp. 3-8 (11 and 18 January 1664/5) and vol. 3 pp. 100-101 (6 November 1673), with "no document gives a cause". 1.6→1.7: minute of 19 May 1670 (Mariotte, Hooke; vol. 2 p. 436), stated as a mention, not a contact; Hooke carried across. 1.7→1.8: Hooke carried across (1670 minute, wind-gun, introduces Papin); searches listed. Head sentence added (line 20). Not found 30, 35 rewritten; item 48 added. Notes 15-22, 15-23, 17-30 new. | 20, 1229, 1241, 1359, 1372, 1646, 1657, 1970, 1975, 1988 |
| B5 | 1728, Not found 43 | Accepted. Addressee confirmed on the image: "the following letter to Mr. Hooke" (Birch, *Life*, p. 251). | New subsection "The later lives of Boyle and Hooke" in the §1.8 Consequence: election 30 November 1680 (p. 250), letter of 18 December 1680 (p. 251, tie E9, R, IMG), letter of 22 August 1689 (p. 271), death 30 December 1691 "in the sixty fifth year" (p. 285); Hooke City Surveyor (Waller p. xiii), secretary from 25 October 1677 (p. xx), death 3 March 1702/3, 67 years 7 months 13 days, St Helen's (p. xxvi). Notes 18-12 to 18-15 new; note 10-9 updated to IMG. Age and interval checks added to `ep18_numbers.py`, section 3 (64 y 11 m 5 d; 67 y 7 m 13 d; 18 days; 574 days). Item 43 rewritten. | 1732-1740, 1983, 2060, 2446-2449 |

### B4 searches and result

- `EVIDENCE.md` 9776-11573, `LEDGER.md` 737-1390, `LIVES.md` 147-289: no dated row of 1666 to 1678 with Boyle, Hooke, Mariotte or Papin that joins two episodes (only Hooke's patent and Brouncker rows, which are outside the joins).
- Boyle, *Fire and Flame* 1673 (`b3033777x`, `boyleeffluviums`), OCR plus two page images: no Hooke, Micrographia, Curator, Gresham, Mariotte or Papin.
- Birch *History* vols. 2 and 3, OCR, then page images (IMG): 11 January 1664/5 (vol. 2 pp. 3-4), 18 January 1664/5 (pp. 6-8), 19 May 1670 (p. 436), 6 November 1673 (vol. 3 pp. 100-101). The ledger's "Birch searched for Mariot: nothing" is older than this reading; the 1670 minute names Mariotte.
- Mariotte 1679, e-rara OCR (Papin, Huygens, Hugens, Hook, Boyl, Boile, Anglois, Angleterre, Londres, Société, Royale): no hit. The OCR is poor, so this does not prove absence.
- Papin, *New Digester* 1681 (`b30330245`), preface images and p. 7 OCR: names Boyle and 1680; no Mariotte, no Hooke.
- Result: 1.5→1.6 has dated minutes at both ends and no document of cause; 1.6→1.7 and 1.7→1.8 have two dates only.

## Review A: non-blocking

| Id | Decision | Location and change |
|---|---|---|
| N1 | Accepted | 566: runs sealed and read at one place in three or four runs, at two places in one or two (checked against 304). |
| N2 | Accepted | 1596: "with $0 < \eta \le 30$, so that the whole bell is under water". |
| N3 | Left | Renumbering the equations would change every cross-reference, the scripts and the figure captions; the order is not wrong in content. Left for the book-level numbering pass. |
| N4 | Left | The episode scripts still read `ep1k.md`. Pointing them at `chapter01.md` changes 8 scripts and their anchors; the new checks (`symbol_scan.py`, `ep18_numbers.py` section 3) read `chapter01.md`. |
| N5 | Accepted | `figures.py`: `svg.hashsalt = "ch01"` and `metadata={"Date": None}`. A second run leaves the 8 SVG files byte-identical (md5 checked). The first run after the fix makes a one-time diff against the committed SVGs. |
| N6 | Partly accepted | $k$, $f$, $\delta$ in the places listed renamed under B3 ($K$, $\tau$, $\Delta z$); labels (v), (vi) declared local in the N7 sentence. |
| N7 | Accepted | 1632 and the first $\kappa = 1006$ statement: label "[comparison by this book]". Two other "[approximation with its range]" labels (lines 366 and 757, first-order bounds) are correct and stay; neither is at (1.139). |
| N8 | Accepted | 534: one sentence that the row-by-row bound of the shared reading only widens the common part, so the interval is a valid outer bound. |
| N9 | Accepted | Note 10-18 (2078), with B-B2. |

## Review B: non-blocking

| Id | Decision | Location and change |
|---|---|---|
| N1 | Accepted | "Monf." → "Mons." (all places); note 18-3 and the text after the Fig. 1.22 portrait (the anchor in `add_figures.py`) say that Birch prints a long s, given as s. |
| N2 | Accepted | 1659: "[...]" added after "omitted to be shewn". |
| N3 | Accepted | 871 caveat replaced (p. 64 read on the image); item 45 clause removed. Item 19 kept. |
| N4 | Left | Dropping the panel of Fig. 1.4 changes the figure set of `add_figures.py`; the caption already states what is not known. |
| N5 | Partly accepted | $g(V)$, $k$, $H_m$ fixed under B3. $q$ against $p_R$ in §1.7 and $q$ "any number" in (1.37) left: N7 declares each in its section, and `symbol_scan.py` checks the declared sections. |
| N6 | Left | One note per bullet would split note 18-4 into 6 notes with the same source; each bullet already prints its page. |
| N7 | Accepted | Line 12 and the Papin item of Not found: the title page of 1681, "M. D. Fellow of the ROYAL SOCIETY" (Fig. 1.24, read on the image). |
| N8 | Accepted | Captions of Fig. 1.1 and Fig. 1.11: the path `code/ch01/figures.py` removed, in `chapter01.md` and `add_figures.py`. The HTML has 0 occurrences. |
| N9 | Accepted | With B3: the tie rule is stated; events with no date or place are marked so. |
| N10 | Accepted | 1646: "a pump" outside the quote; the exit of §1.8 (old 1697, now near 1742): "the pump of Huygens and Boyle". "Air pump" stays where it names Mariotte's "machine du vuide" (1646, 1657) and Guericke's pump (37). |
| N11 | Left | No change asked: the credit stays. |
| — | Left | Fig. 1.1 (timeline, 21 events) does not show the new events of 1680 to 1703. Adding them changes the data of `figures.py` and the alt text; the timeline covers the years of the episodes, 1654 to 1681. |
| N12 | Left | The forward flags are correct; checking them against later chapter frames waits for those chapters. |

## Other changes

- `code/ch01/add_links.py`: Birch *History* vol. 2 registered as a known scan (`hist2`), so the id check passes for the new notes.
- `code/ch01/render_check.py`: optional `RENDER_PORT`; with it set, the script uses a server that the caller started and stops by PID. Without it, the old behaviour (own server on 8792) is unchanged.
- After the advisor check: the letter quote of 1680 has a second "[...]" (note 18-12 says it is cut twice); the §1.5 join says the minutes "name" Boyle and Hooke, not that both were present in 1673; "Hooke held that place" in 1679 replaced by "Waller gives no end date for that place"; "the fire of London of 1666" replaced by the page's own dating. Quotes of Birch vol. 2 p. 436 and Waller pp. xiii and xxvi compared again with the page images.
- `render_check.py` passes in both modes: with `RENDER_PORT=8793` (server started and stopped by its PID) and without it (own server on 8792).
- Counts: 73037 words (69816 before), 207 notes (200 before), 2449 lines.
