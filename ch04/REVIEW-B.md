# Review B of chapter 4 "Watt: steam measured and the separate condenser": axes E, T, L, W, O

Date: 2026-12-12. Reviewer: V-B, independent, alone, no sub-agents. Form: that of `ch03/REVIEW-B.md`.
File reviewed: `ch04/chapter04.md` at git commit 12a91e3 (1613 lines, 78 828 words; head at lines 1 to 100; episodes 4.1 to 4.11 at lines 102, 185, 238, 306, 401, 514, 617, 702, 766, 833, 943; notation at 1116; "Not found" at 1274; problems at 1300; solutions at 1324; notes at 1351 to 1613). The working tree has no change in `ch04/`.
Rules used: `PIPELINE.md` (rules for every agent, stage V), `ch04/BRIEF.md`, `BOOK-DESIGN.md` Part 2 and sections 3.4, 3.5, 3.7, 3.8, 3.9, 3.12, and the model `ch03/REVIEW-B.md` with the repair record `ch03/FIXES.md` (item B-B6).
Record used: `EVIDENCE.md` Part 9 (from line 19510), `LEDGER.md` from line 4030 (tie events T4-1 to T4-24, line 4734 on), `LIVES.md` from line 804, the end of `ch03/chapter03.md` (lines 1590 to 1710 and 2154 to 2160), and the page images that the chapter-4 writers saved in `~/AppData/Local/Temp/claude/s/ch04/`.
I changed no chapter file. I did not score axes P and S. Line numbers are lines of `chapter04.md` as it stands now.

How I worked. I read the head (lines 1 to 101), the Situation and Consequence of all 11 episodes, parts of the Work blocks of 4.4, 4.5, 4.6 and 4.9 (the dated and quoted parts, not the derivations), the notation N1 and N6, the whole "Not found" list (21 items), the problem list, and the notes listed below. I ran four scripts over the whole file: (1) a weekday check of every "date, a Weekday" pair (32 pairs); (2) a check of every quotation of 6 words or more against `EVIDENCE.md`, `LEDGER.md` and `LIVES.md` (557 quotations); (3) counts of voice words and of motive verbs outside quotation marks; (4) counts of working-process names in body and notes. I reran `code/ch04/xref_check.py`, `symbol_scan.py`, `problems.py` and `units.py` (they write nothing): each prints PASS (`units.py`: 208 checks; `symbol_scan`: 0 undeclared uses; `xref_check`: 132 note definitions, 132 markers used). Git Bash failed at start-up; I used PowerShell and Python.

Page images that I opened myself (all in the scratch folder of rule 5): Muirhead 1854 vol. 1 p. 6 (Roebuck to Watt, 13 Sept. 1765); Muirhead 1858 pp. 60, 66, 67, 68, 69, 70 (Robison's narrative), 179 (Watt to Boulton, 20 Oct. 1768) and 255 (the Smeaton anecdote); Muirhead 1854 vol. 3 p. 12 (the same anecdote in a footnote, and the note on the missing drawing); Smeaton, *Reports* (1812) vol. 2 p. 78; Robison 1822 vol. I Appendix p. 163 (Southern's density arithmetic). That is 12 pages. Eleven agree with the chapter word for word or number for number. One agrees in the words and disagrees with the attribution (B2).

## 1. Verdicts

| Axis | Counts | Score | Pass condition | Verdict |
|---|---|---|---|---|
| E | 557 quotations of 6 words or more: 335 found word for word (after spelling and punctuation are normalised) in the record; 222 are not in the record and rest on the writers' own reading of page images (the notes say "image seen"); I opened 12 pages and compared about 14 of these quotations: 13 agree word for word, 1 has the wrong author (B2). 32 weekday statements: 32 correct. About 60 date intervals and ages recomputed (4.4, 4.5, 4.9, 4.10, 4.11): all agree, with one calendar inconsistency (N3). Conflicting values are shown with their sources and none is chosen (N3 table, 4.1 Watt and Robison on Black, 4.3 the two dates of the partnership with Roebuck, 4.5 two Hornblowers and two dates of the patent, 4.6 three dates for each number, Southern's two start dates in 4.10). No quote that changes the sense found. 1 wrong attribution (B2). 38 of 132 notes have no type letter D, R or H (B3). 1 isolated OCR quotation whose context the book did not read (N5). | **3** | all conditions of score 4 | **FAIL** on 4 (B2, B3 needed); no blocking on 3 |
| T | Main persons with 2 or more tie events (two persons of the book, date or place, quote): Watt (Boulton, Roebuck, Small, Robison, Black, Southern, Hornblower, Smeaton), Boulton (letters of 1768, 1775, 1776; the offer of 28 Nov. 1769; Small's death), Roebuck (13 Sept. 1765, 28 Nov. 1769, 17 May 1773), Small (1769, 1773, 1775), Robison (1758, about 1765, 1796), Southern (3 July 1782, 22 June 1793, 16 Dec. 1796, 26 Mar. 1814), Black (13 Sept. 1765 in Roebuck's words, 12 Dec. 1778, letters of 1780 and 1783), Hornblower (4 Aug. 1777 with the elder; letters of 1781; the suit of 16 Dec. 1796), Smeaton (1772 and 1778 by Watt's note, with no words of Smeaton): 9 of 11 persons named in the head; `a` about 0.8. Giddy has none and the text says so (lines 11, 829, item 16). Visitor rule met several times (Black and Robison from chapter 3; no contact Watt and Beighton or Desaguliers, stated three times). No citation shown as a tie in the 25 tie statements I read ("No personal contact ... was found", lines 192, 615, 698, 762, 829). One event of the ledger was dropped without a word: T4-3, Robison's invitation of Watt to Russia in 1773 (N6) | **3** | visitor rule; no citation as tie | **PASS** on 3 |
| L | Watt: whole life (born 19 Jan. 1736 Greenock; London June 1755 to Aug. 1756; College shop 1757; Craig 1759; marriage July 1764; Soho 1774; Heathfield 1789; retired 1800; died 19 Aug. 1819, 83 y 7 m 0 d), setback (excluded from the Glasgow trades; the failed Kinneil engine 1769 to 1770; Roebuck's insolvency and the death of his first wife in 1773), change (1757 against 1774 and 1775; 1773 "heart-sick of this country" against 1789), stakes (debt of about 1200 pounds, 20 Oct. 1768, page image seen by me; "at least I ought not to lose the honour of my experiments", 17 Aug. 1773) = 4. Boulton 2 (birth, letters, death; no setback or stake in a document), Roebuck 3, Small 2, Robison 3, Southern 2, Smeaton 2 (dates only). `m` for the one core person = 4; for the 7 supporting persons about 2.4 | **4** (Watt) | brief: the core person with four marks | **PASS**; the rubric words stand in the text (B1) |
| W | `c` = 1.00 (every episode has both threads in Situation and Work). `d`: forward link present in 11 of 11 episodes. Return link, meaning that a named person acts after the result and a document of the time shows it: 4.1 (letters of 4 Sept. to 16 Oct. 1765; Robison's visit), 4.3 (Roebuck's offer of 28 Nov. 1769), 4.4 (Watt to Black 12 Dec. 1778; the Smeaton anecdote), 4.9 (Watt's note of 25 Jan. 1799), 4.10 (Watt's letter to Brewster, May 1814, calls Southern in) = 5 of 11. No return link in 4.2, 4.5, 4.6, 4.7, 4.8: the Consequence there is a list of results and "Ties" and "Not found" lines. 4.11 hands on to chapter 5 as "the design of this book". `d` about 0.5 | **3** | `c` >= 0.8, `d` >= 0.8 | **FAIL** on 4. This cannot be mended by a local edit: the experiments of 1781, 1783 and 1789 have no document of the time (the numbers are Watt's note of about 1814, type R), and the text says "two dates only" where no act is documented, as the design (3.4) demands. I record it as a limit of the record, not as a blocking defect (section 5, item N1) |
| O | Forward uses: flagged where I looked ("defined in §4.4" for "duty" in the head, lines 40, 55; "proved in chapter 14", lines 199, 605, 918; "chapter 1, N1" for Boyle's law). Two unflagged uses: "NIST" is used 8 times before line 205 and is spelled out only at line 904 (N2); "condenser" is in the title and in 4.1 before the device is described in 4.3 (N2). `u` about 1 to 2. Notation: N1 rule 1 says "One symbol has one meaning in the chapter", and N6 gives five or six section-local meanings to $m$, $V$, $s$ and three or four to $n$, $a$, $r$, $h$, $c$ (the contradiction of ch02 B4; ch03 repaired it in N1) (B4). Problems with solutions: 10 problems, 10 solutions, `problems.py` PASS: yes. Episode order is not time order in one place: 4.2 ends in 1774 and 4.3 goes back to 1768; the text says so (lines 191, 242) | **3** | `u` < 0.5, notation yes, problems yes | **PASS on 3**; notation is "no" until B4 |
| Reader surface | Voice: no rhetoric and no invented motive in the prose outside quotations (section 2.1). Working-process names in body and notes: 99 note lines and 11 body lines (B1) | n/a | brief hard rules | **FAIL** only by B1 |

Blocking defects: **4** (B1 to B4). Non-blocking items: 10 (N1 to N10).
The chapter does not pass: E 3 (B2 and B3 are needed for 4), O notation (B4) and the reader surface (B1). All four are local text edits; the replacement text is written out. After B1 to B4 I expect E 4, T 3, L 4, W 3, O 3 (O 4 if N2 is also applied and the problems and notation stand).

## 2. Axis E and the checks

### 2.1 What works (checked, not assumed)

- Every claim in the text I read has a note marker with source, page and label IMG or OCR. OCR-only quotations are marked "OCR; page image not seen" in the body (examples: lines 189, 244, 310, 312, 398, 400 of the chapter; the quotations of Smiles and of Muirhead 1858 p. 242).
- Accounts that differ are given on both sides and none is chosen: the first meeting of Boulton and Watt (1767 Muirhead, 1768 Smiles), the partnership with Roebuck (1765 or 1767; "about three years ago" in the letter of 1768, "the year 1767" in the discharge of 1773), Small's passages of 5 Nov. and 10 Oct. 1769 against Roebuck's offer of 28 Nov. 1769 ("the order of printing is not the order of the dates", line 298 to 300), the two Hornblowers, the grant of the patent of 1781 on 25 or 26 Oct., the enrolment of 1782 (3 July is the signing, 4 July the enrolment, page image seen), Black on Watt's priority (the footnote of Watt at Muirhead 1858 p. 66, quoted word for word, which I opened: "Dr. Robison is mistaken in this ... the Doctor assisted me to get over.-J. W."), Southern's death (28 July or Aug. 1815).
- Honest "no tie" and "not found" statements are present and exact: Watt and Giddy (lines 11, 829, item 16), Watt and Beighton, Watt and Desaguliers (lines 698, 762), Smeaton on the condenser (item 4), the print of 1818 (item 1, head, 4.6 to 4.8, 4.11), any document before 1814 for 945.3, 949.9, 1006.79 and "above 1200" (item 3, line 611), "Black lent Watt money" (line 611, item 18).
- No invented motive, thought or dialogue in the prose outside quotation marks. The hits of "intended", "decided", "likely", "would have" are a title word ("the intended specification", from Smiles), a verdict about a court, and statements about the record (lines 108, 244, 314, 825, 1052).
- Voice search outside quotations (remarkable, striking, famous, clearly, importantly, huge, dramatic, fate, tragic, sadly, brilliant, obviously, notably, crucial, pioneer, revolutionary, unfortunately, genius, enormous, vast, far above, no amount, struggle, triumph, indeed, surely, certainly, undoubtedly and 15 more): no hit.
- Claims of 4.4 about Smeaton are handled with care: the ratio 16 1/2 to 9 1/2 is a design estimate (line 326), "not a saving by Watt's condenser", and the text does not use Watt's "three-fourths" as a measure. I recomputed 33/19 = 1.737, 14/33 = 0.424 and 227/24 = 9.458 and compared the page image of Smeaton p. 78: the quotations "will be as 16½ to 9½, that is, nearly as seven to four", "252 bushels, equal to seven chaldrons", "227, equal to six chaldrons eleven bushels", "twenty-one hours forty-eight minutes" are exact, and the arithmetic 24 x 798/880 = 21.76 h = 21 h 46 min is right (item 20).
- The start picks up chapter 3. Line 26 quotes ch03 line 2160 word for word ("do not give the heat that the cylinder of an engine needs"); line 57 lists the values of §3.8 (726 to 833, 739, 774, 750, Watt's 825), the three equations (3.170), (3.181), (3.188) at their numbers (ch03 lines 1596, 1680, 1642), the seven dated events of Black and Watt, Black's letter of 15 March 1780 and 13 February 1783. The end hands on to chapter 5, which starts in 1766 (`CH05-PLAN.md` line 1), and says that the link is the design of this book and that no document joins them (line 1113).

### 2.2 Spot-check of quotations and claims (word for word)

| # | Place | Quote or claim | Record or image | Result |
|---|---|---|---|---|
| 1 | 177 | Roebuck to Watt, Bo-ness, 13 Sept. 1765: "The fact which you relate is so paradoxical ... I should scarce have given credit to it ... The experiment is favourable for your plan of an engine, and its failing of the other purpose is of less moment" | Muirhead 1854 vol. 1 p. 6, image | agrees; the page also says "hope Dr. Black will accompany you" [to Kinneil], which the text does not use |
| 2 | 181 | Robison: "At the breaking-up of the College, (I think in 1765), I went to the country. About a fortnight after this, I came to town ..."; the cistern; "You need not fash yourself any more about that, man ..." | Muirhead 1858 p. 67, image | agrees word for word |
| 3 | 181 | "long after this, I found that the little apparatus which I saw on his knee ... was the condenser in this first experiment"; "I had never seen either his engine or any model or drawing of it" | p. 70, image | agrees; the same page says Black "was now removed to Edinburgh" and the University "placed me in the chemical chair" (not used) |
| 4 | 112 | Watt's footnote "Dr. Robison is mistaken in this ... .-J. W."; Robison "very early saw that an enormous quantity of steam was wasted" | p. 66, image | agrees |
| 5 | 112, 130 | "more than three-fourths of the whole steam was thus condensed and wasted during the ascent of the piston"; "Subsequent experiments, made with better apparatus, showed him that the waste was much greater than this" | p. 67, image | agrees |
| 6 | 110 | "My acquaintance with Mr. Watt began in 1758. I was then a student in the University of Glasgow"; Watt 1805 "1756 or 57" | p. 60, image | words agree; the next clause of line 110 has the wrong author (B2) |
| 7 | 242 | Watt to Boulton 20 Oct. 1768: "When you were so kind as to express a desire to be concerned in my fire-engine ... About three years ago, a gentleman who was concerned with me died ... The debts and expenses are now about 1200l." | p. 179, image | agrees word for word; line 1111 labels the same page "OCR", line 242 note 43-1 labels it IMG (N4) |
| 8 | 390 | Smeaton at Soho, "the intelligent and judicious Smeaton, who had been invited to satisfy himself ... doubted the practicability of getting the different parts executed with the requisite precision" | 1858 p. 255 and 1854 vol. 3 p. 12, images | agrees in both prints; footnote "Account of the Life and Writings of Thomas Day" (by Mr. Keir), p. 93, 1791 agrees; the 1854 footnote is "Speech in 1824 ... p. 195" as the text says |
| 9 | 322 to 326 | Smeaton, Austhorpe, 14 Feb. 1775: "880 hogsheads"; "710 hogsheads (wine measure), per hour"; "less, by 170 hogsheads"; "about nineteen hours twenty-two minutes"; "only 252 bushels"; "227"; "9½ bushels per hour"; "as 16½ to 9½, that is, nearly as seven to four" | *Reports* vol. 2 p. 78, image | agrees word for word and in every number; one caveat: p. 78 gives "10½ bushels" for the 24-hour average before the seasonal reduction, and the text uses it correctly at line 324 |
| 10 | 4.10, 4.8 | Southern: 5154 / 13.164 = 391.53; 1.430, 2.940, 4.279 cubic inches of water for a cubic foot of steam; 27.65 cubic inches in a pound | Robison 1822 vol. I App. p. 163, image | agrees with `units.py` §8 (1208.3, 587.7, 403.8) |
| 11 | 18 to 57 | the join to chapter 3 (values, equations, letters, "seven dated events") | ch03 lines 1596, 1642, 1680, 1702, 2160 | agrees |
| 12 | 1111 | Watt to Boulton: "By several unsuccessful projects and expensive experiments I had involved myself in a considerable debt" | p. 179, image | agrees |
| 13 | 4.9 | dates: 5 Sept. 1777 (Friday) to 22 June 1793 = 15 y 9 m 17 d; trial to 16 May 1795 = 693 days; 16 Dec. 1796 to 25 Jan. 1799 = 770 days; Southern 3 July 1782 to 26 Mar. 1814 | recomputed | all agree |
| 14 | 4.4, 4.5 | 8 May 1775 = 2314 days after 5 Jan. 1769; 1 June 1775 to 1 June 1800 = 9131 days; Hornblower's patent 242 days before 12 Mar. 1782; letter 129 days after the patent; enrolment 8 days before 12 July 1782 | recomputed | all agree |
| 15 | 4.6, 4.8 | 928.10, 887.10, 862.10 against 942, 942, 950 (13.9, 54.9, 87.9); against NIST 0.967, 0.951, 0.943; 1800/1673.1 = 1.076; 13,338/1673.1 = 7.97 | recomputed from the printed constants | all agree |
| 16 | 4.1, 4.7 | 29.04 cubic feet, 4.332 cylinders, 11.56 strokes; 33,000 = 150 x 2.5 x 5280 / 60; 26,400 = 200 x 1.5 x 5280 / 60 | recomputed; `units.py` | agree |

Disagreement of the images with the record that is not in B1 to B4: the record (`LEDGER.md` T4-2) took the Robison visit from OCR; the images give the same words. No other disagreement found.

## 3. Blocking defects

### B1. Reader surface. Working-process names in the notes and in the body

The model is `ch03/FIXES.md` item B-B6: the chapter 3 repair removed every file name and working term (EVIDENCE.md, REPORT, LIVES.md, plan, frame, step, ledger as a word) from notes and body and kept only ids of the form `3:L-B3-6`. Chapter 4 still has them. Counts, case-sensitive, by line of `chapter04.md`:

- Notes (lines 1351 to 1613): 99 lines carry at least one of: "EVIDENCE.md" (28 lines), "REPORT 9.n" (35), "ledger" (48), "LIVES.md" (7 lines: 1351, 1353, 1363, 1439, 1567, 1611, 1613), "CH04-PLAN" or "CH04-FRAME" (9: 1353, 1363, 1373, 1379, 1385, 1459, 1477, 1531, 1553), "the frame" or "the plan" (lines 1353, 1363, 1373, 1385, 1587, 1607 and others), "step 5" or "step 6" (9: 1351, 1387, 1471, 1479, 1487, 1543, 1563, 1571, 1573), "at W2" (about 25 notes), "(via Exa, SEC)", "search tool", "lives report C3", "plan writer". The ids `4:L-...` and `4:T4-n` (91 occurrences) may stay, as in chapter 3.
- Body, 11 lines: line 11 "Brief:"; line 108 "has four marks that matter"; line 396 "the earlier task file said 1791"; line 409 "as read by a search tool"; lines 949, 999, 1000, 1001 "search result only", "a text search"; line 957 and line 1206 "in an earlier summary"; line 1111 "the four marks of that life".

Replacement rule for every note line (type letter and reading label stay):

| Delete or replace | With |
|---|---|
| "EVIDENCE.md REPORT 9.3, H2", "`EVIDENCE.md`, ledger item L-S4-8", "(EVIDENCE.md Part 9, REPORT 9.3 table E1 to E3)" | the real source already named in the note, or delete the clause |
| "ledger row 4:L-V4-12 (OCR in the ledger, upgraded to IMG for the quoted lines)" | keep "4:L-V4-12"; delete the clause in brackets; keep "IMG" |
| "LIVES.md Part B", "LIVES.md from line 806", "`LIVES.md`, 'The four marks for Watt'" | the source the life sheet cites (for example "Muirhead 1858 p. 17") or delete |
| "CH04-PLAN section 3/4/5", "CH04-FRAME Part 2 item 4.1", "the plan's lives report C3", "the frame records no year" | the fact in words ("no year is printed in the quotation"), or delete |
| "images seen at W2", "read at W2", "not reopened at W2", "read on the image at step 6", "step 5 note of 25 Aug. 1819" | "page image read for this book", "not reopened", "page image read", and "a note of 25 Aug. 1819 has no source" |
| "(via Exa, SEC)", "read by a search tool", "search result only" | "(web copy of the Dictionary of National Biography; type H; label SEC)", "(OCR text; page image not seen)" |
| "the plan wrote ...", "plan writer" | "an earlier transcription of this book gave ..." |

Body, exact replacements:

- Line 11: replace "- Brief: John Roebuck" with "- Persons named briefly: John Roebuck".
- Line 108: replace "has four marks that matter for what follows" with "has four things that matter for what follows".
- Line 396: delete ", and the earlier task file said 1791" (keep "the holder dates it 1788").
- Line 409: replace "as read by a search tool (a secondary source; SEC)" with "as read in a web copy (a secondary source; label SEC)".
- Lines 949, 999 to 1001: replace "search result only; the page was not opened" and "a text search; search result only" and "search result only" with "OCR text only; page image not seen".
- Lines 957 and 1206: delete the sentence "A date of 25 August 1819 in an earlier summary has no source." (the head already says that Watt died on 19 Aug.).
- Line 1111: replace "The chapter ends with the end of one life, and the four marks of that life, as the record holds them, are these" with "The chapter ends with the end of one life. Four things stand out in it, as the record holds them". Keep the four italic labels as they are.

### B2. Axis E. A statement of Muirhead is given to Robison (line 110)

Line 110 reads "Robison wrote of a steam wheel-carriage suggested in 1759 (p. 60), and Watt wrote in the note of 1814: ...". The page (Muirhead 1858 p. 60, which I opened) has these words in Muirhead's own text above the narrative: "According to Mr. Watt's own statement, to Robison belongs the honour of having been the first who drew his attention to the subject of steam-engines;-in 1759 even suggesting their application to 'the moving of wheel-carriages,' and to other purposes." The sentence is Muirhead's report of Watt's statement (type R). Robison's narrative starts below it and does not carry the phrase on this page. The ledger row (`EVIDENCE.md` line 20742) says "R (Watt's own statement, later)" and agrees. Replace in line 110:

> Robison wrote of a steam wheel-carriage suggested in 1759 (p. 60), and Watt wrote in the note of 1814:

with:

> Muirhead writes, on Watt's own statement, that Robison in 1759 suggested the application of steam "to the moving of wheel-carriages" (Muirhead 1858, p. 60; page image seen; type R: the sentence is Muirhead's report of Watt's statement), and Watt wrote in the note of 1814:

Add to note 41-3 (line 1365): "Muirhead 1858 p. 60 (page image seen): the footnote on the page prints Watt's 'Recollections' of April 1805, 'our acquaintance began in 1756 or 57', and the editor's remark that one of the earlier dates is the correct one because Robison links Dr Dick's name with the first acquaintance and Dr Dick died in 1757 (type H, the editor's argument)."

### B3. Axis E and brief rule 1. 38 of 132 notes have no type letter D, R or H

Brief hard rule 1: each note gives "type letter D, R or H; the reading label IMG or OCR". Design 3.7: "The note shows the type letter". These 38 notes show no type letter (my count: a note counts as typed if it holds "type D", "type R", "type H" or the same with a capital): 40-2, 40-3, 40-5, 41-2, 41-4, 41-7, 41-8, 42-1, 42-2, 42-3, 42-4, 42-5, 42-6, 42-7, 42-8, 43-11, 44-13, 45-6, 45-9, 46-3, 46-4, 46-8, 49-9, 49-14, 49-16, 410-6, 410-7, 411-4, 411-5, 411-6, 411-7, 411-8, 411-9, 411-12, 411-14, 411-15, 411-17, 411-18. Of them 7 are notes about the book's own method or assumptions and are not claims about the past (41-8, 42-5, 42-8, 43-11, 44-13, 49-16, 46-4); say "Not a claim about the past" in each. For the other 31, add "Type X; reading Y" where X follows the document:

| Type | Notes | Rule |
|---|---|---|
| D (document of the time) | 41-7 (letters of 9 and 13 Sept. 1765), 42-2 (letter of 17 Aug. 1773; discharge of 17 May 1773), 45-6 (specification of 1769), 45-9 (letter of 24 May 1768), 49-14 (opinion of Heath J. in a law report), 411-4 (Brewster's letter of 5 Dec. 1813), 411-5 (Watt's letter of May 1814), 411-12 (Watt's appendix, 1822 print of a text of about 1814: use R if the note states a date after 1810), 411-14 (the letter of 1822 in the *Quarterly Journal*) | the text is a letter, a specification or a court text of the date it claims |
| R (later recollection) | 41-2, 41-4 (Robison 1796 for counsel and Watt's footnote of about 1814), 42-1, 42-3, 42-4, 42-6, 42-7 (Southern 1814 on older work), 46-3, 46-8, 410-6, 411-7, 411-9, 411-17, 411-18 | Watt's notes of about 1814 and the memories of Robison, Southern, Smiles and Muirhead of 1858 and 1865 |
| H (historian's argument or date) | 40-2, 40-3 (Grace's Guide, DNB: also label SEC), 411-6 (the archive catalogue and the bookseller), 411-15, 410-7, 49-9 (Webster 1844) | a biographer's or a web source's statement |
| Design note | 40-5, 411-8 | "Type: the link is the design of this book; no document makes it." |

Each of the 31 needs only the added words "Type X;" next to its existing label IMG or OCR.

### B4. Axis O. N1 rule 1 contradicts N6

N1 rule 1 (line 1120) says "One symbol has one meaning in the chapter." N6 (lines 1256 to 1272) gives a letter more than one meaning: $m$ in §4.2, §4.3, §4.6, §4.7, §4.8 and §4.11; $V$ in §4.1, §4.4, §4.5, §4.8, §4.11; $s$ in §4.2, §4.4, §4.5, §4.7; $n$, $a$, $r$, $h$, $c$, $x$, $f$ in three or four sections. This is the contradiction that `ch02/REVIEW-B.md` B4 found; `ch03/chapter03.md` N1 repaired it by saying what a letter of N2 and a letter of N6 mean. Replace line 1120 rule 1:

> 1. One symbol has one meaning in the chapter. An author's letter is shown once in the author's own form (with page) and then in the chapter form. Watt prints no symbol for any quantity of the experiments; Southern prints $W, w, t, T, x$; Southern's formula prints $T, E, m$; Watt's patent prints no letters in the text. The chapter's symbols are in the table below.

with:

> 1. A letter of the table N2 has one meaning in the whole chapter. A letter of the table N6 has its meaning only in the section that N6 names; where N6 gives two meanings of one letter in one section (for example $c$ and $x$ in §4.11), N6 states both and the text of the section says which one is meant at each use. An author's letter is shown once in the author's own form (with page) and then in the chapter form. Watt prints no symbol for any quantity of the experiments; Southern prints $W, w, t, T, x$; Southern's formula prints $T, E, m$; Watt's patent prints no letters in the text. The author's letters of Southern are not chapter symbols except where N6 says so.

Also say in N6 for $m$ that "$m$ of N2" is not used (the table already says "does not change a letter of N2").

## 4. Joins between the episodes

I checked each join at the lines below. A join is carried by a person or a dated document, or the text says "two dates only".

| Join | Line | Carried by | Result |
|---|---|---|---|
| chapter 3 to 4.1 | 26, 57, 106 | the last paragraph of §3.10 quoted word for word; (3.170), (3.181), (3.188); the 13 Feb. 1783 letter | pass |
| 4.1 to 4.2 | 183 | the digester of 1764 and 1765; Roebuck and Small | pass |
| 4.2 to 4.3 | 191, 236, 242 | the discharge of 17 May 1773; goes back in time to 1768 and says so twice | pass; one backward step |
| 4.3 to 4.4 | 296 to 304, 308 | Roebuck's offer of 28 Nov. 1769 to Small and Boulton; the letter of 31 Jan. 1775 | pass |
| 4.4 to 4.5 | 399, 405 | Smeaton at Soho; the letter of 19 Nov. 1781 | pass; the repetition of Watt's letter on Boulton's death in 4.4 and 4.7 (N8) |
| 4.5 to 4.6 | 512, 518 | person (Watt) and the years 1781 to 1783; the letter of 10 Dec. 1782 | pass |
| 4.6 to 4.7 | 615, 621 | "two dates only" in words | pass; no act joins them |
| 4.7 to 4.8 | 700, 706 | "two dates only" | pass |
| 4.8 to 4.9 | 764, 770 | "two dates only" (1789 and 1792) | pass |
| 4.9 to 4.10 | 831, 837 | Southern, witness in 1793 and 1796 and in 1782 | pass; a person carries it |
| 4.10 to 4.11 | 941, 947 | Southern and Watt's letter to Brewster, May 1814 | pass; a dated document carries it |
| 4.11 to chapter 5 | 1113 | a quantity (the ratio 1800) and two names; "the link is the book's design"; chapter 5 starts in 1766 | pass |

Three joins in a row (4.6 to 4.7, 4.7 to 4.8, 4.8 to 4.9) are "two dates only". The text is honest about it. It is the cause of the W score of 3.

## 5. Non-blocking items

- **N1 (W).** `d` is about 0.5 (section 1). To raise it, an editor would have to find an act that a document of the time shows after the results of 4.2, 4.5, 4.6, 4.7 and 4.8. The record does not have one (items 3 and 11 of "Not found"). Do not invent one. The note on the W score can be accepted as a limit of the record.
- **N2 (O).** "NIST" is used at lines 68, 86, 87, 197 and 199 and elsewhere before it is spelled out at line 904. Add to line 86 (units table, row "Degree of latent heat"): "NIST: the NIST Chemistry WebBook, saturation properties of water (a modern reference, [assumption] for the comparisons)". "Condenser" is in the title and in 4.1 (lines 169, 177, 181) before its description in 4.3 (line 261): add at its first use in 4.1 "(the separate condenser of §4.3)".
- **N3 (E, calendar).** Smeaton's birth is converted from Old Style to New Style (line 10; `units.py` §4). Boulton's birth, 3 Sept. 1728, and Watt's, 19 Jan. 1736, are used as printed (Old Style) in ages to the day: "80 years 11 months 14 days" (line 10) and "83 years 7 months 0 days" (lines 9, 957). With the 11 days of the difference of the calendars these are 80 y 11 m 3 d and 83 y 6 m 20 d. Line 100 says "Glasgow years 1736 to 1751 as printed", which covers Watt; nothing covers Boulton. Add to line 10 and line 9: "age computed with the birth date as printed (Old Style); in New Style it is 11 days less." Do the same for ages at 1768, 1769 and 1775 (lines 245 to 246, 316, 318).
- **N4 (E).** Line 1111 labels the letter of 20 Oct. 1768 "OCR" and line 242 (note 43-1) "IMG"; I opened the page and it agrees: write IMG at line 1111. The letter of 17 Aug. 1773 is "image seen" (line 108), "OCR" (line 189, Muirhead 1854 vol. 2 pp. 58 to 59) and "IMG" (line 1111, Smiles p. 196): name the print each time. Mark every quotation of Watt's letter to Small "Muirhead 1854" or "Smiles" as the case is.
- **N5 (E, voice).** Line 304: "Watt, in 1770, wrote ... 'I greatly doubt whether the silent mansions of the grave be not the happiest abodes' (Muirhead 1858, p. 242; OCR; page image not seen)". The text admits it did not read the context, and the sentence implies a mood of Watt in 1770 with no context. Delete the sentence (and note 43-16): the book's rule 3 allows a feeling only as a quotation that the book has read in context.
- **N6 (T).** The ledger event T4-3 (Robison invites Watt to employment in Russia in 1773; Muirhead 1858 p. 262, OCR; type R) is not in the text and not in "Not found". Add it to 4.2 or 4.3 with its OCR label, or add to "Not found" item 7: "Robison's invitation of Watt to Russia in 1773 (Muirhead 1858 p. 262, OCR) was not read on the page image and is not used."
- **N7 (O, reader).** The "Ties." and "Not found:" paragraphs at lines 510, 613, 829, 939 are working lists inside the Consequence blocks and repeat the end list. Convert each to two sentences, or delete "Not found:" parts that the end list has (items 1 to 21).
- **N8 (E, repetition).** The sentence of Watt on Boulton's death (22 Aug. 1809, Smiles p. 488 note) is quoted in full at line 399 (4.4) and at line 698 (4.7) with different labels (p. 477 IMG at 698, OCR at 399). Keep it in 4.4 and in 4.7 say "see §4.4".
- **N9 (E).** Line 110: Watt's 1805 date "1756 or 57" is given without the editor's argument at the foot of the same page (Dr Dick died in 1757). Add the argument as in B2, type H.
- **N10 (O).** In 4.7 the paragraph at line 698 says "The tie of the episode is between Watt and Boulton, in letters" and then quotes only Boulton's death, which does not bear on the horse. Replace "The tie of the episode" with "A tie of record of these years".

## 6. What I did not do

- I did not read the derivations (the Work blocks of 4.1 to 4.11 beyond the dated and quoted parts), the problems and solutions, the figures (14 figures, the HTML) or the image captions except Fig. 4.1 and 4.7, and I did not score axes P and S. V-A owns P and the numbers.
- I opened 12 page images myself. 222 quotations in the chapter are not in `EVIDENCE.md`, `LEDGER.md` or `LIVES.md` and the notes say "image seen"; for 208 of them I did not open the image. They are the writers' readings. My sample of 14 of them is 13 agreeing and 1 mis-attributed.
- Where a note says "OCR; page image not seen" I took the quotation from the record only.
- I did not verify the date arithmetic that sits in `code/ch04/*.py` beyond the 16 recomputations in section 2.2 and `units.py` PASS (208 checks).
- Axis T `a` and axis W `d` are my counts on the lists above, not a count of all ties of all persons.
- I did not touch `ch04/REVIEW-A.md`.

## 7. Report (under 250 words)

Review B of chapter 4, `ch04/REVIEW-B.md`. Verdict: FAIL.

Scores: E 3, T 3, L 4 (Watt), W 3, O 3. Reader surface fails.

Blocking defects: 4. B1: working-process names (EVIDENCE.md, REPORT 9.n, LIVES.md, CH04-PLAN, frame, step, "at W2", ledger as a word) in 99 note lines and 11 body lines; replacement table written. B2: line 110 gives Muirhead's report of Watt's statement (steam wheel-carriage, 1759) to Robison; page image p. 60 opened. B3: 38 of 132 notes have no type letter D, R or H; list and rule written. B4: N1 rule 1 ("one symbol one meaning") contradicts N6 (section-local letters); replacement for N1 given.

Non-blocking items: 10 (N1 to N10), among them W `d` about 0.5 (limit of the record), "NIST" and "condenser" used before definition, calendar mix in ages, one unread OCR quotation (line 304).

What works: 12 page images opened, 13 of 14 compared quotations agree word for word; 32 of 32 weekdays correct; about 60 intervals recomputed, all agree; conflicts shown with sources; "no tie found" stated; no rhetoric or invented motive in the prose; the join to chapter 3 quotes it exactly; all four check scripts print PASS.
