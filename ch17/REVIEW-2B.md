# Second review, part B: axes E, W, O of chapter 17 (reviewer on a different model)

File reviewed: `ch17/chapter17.md`, 3190 lines, 78 369 words, 308 note definitions (repaired file, after `FIXES.md`). Rubric: `BOOK-DESIGN.md` lines 103 to 118, 155 to 196; acceptance check lines 543 to 558. Rules: `ch17/BRIEF.md`. Join test: `CH17-PLAN.md` section 10. Sources: `LEDGER.md`, `EVIDENCE.md`. I changed no other file. Axes P, T, L were not scored here. All line numbers are lines of `chapter17.md` as it stands now.

## 1. Scores and verdict against 3.12

| Axis | Counts | Score | 3.12 pass condition | Result |
|---|---|---|---|---|
| E | `f` = 19/20 = 0.95; `p` = 13/19 = 0.68 (19 sourced claims); 9 sources opened, 0 disagreements; conditions of score 4: 4 of 7 met (see 2.4) | **3** | all conditions of score 4 | **FAIL** |
| W | `c` = 1.00 by episode (0.88 as a lower bound, see 3.1); `d` = 7/8 = 0.875 | **4** | `c` >= 0.8, `d` >= 0.8 | **PASS** (fragile, see 3.3) |
| O | `u` = 0 in the three sections (0.125 over all 8 episodes); notation = **no** (8 clash groups, 4.2); problems with solutions = yes | **3** | `u` < 0.5, yes, yes | **FAIL** |

The chapter does not pass 3.12 (P4, E4, W4, O4) on axes E and O. Every blocking defect below is a local edit of one to four lines. After the 10 edits of section 5, E and O reach 4 on my counts, if the check scripts run again without error (see the last line of each fix). I did not score P.

## 2. Axis E

### 2.1 The sample of 20 claims (all 8 episodes)

Type letters are those shown in the note. "Doc" = document of the time (type D). "Check" = compared with LEDGER.md or EVIDENCE.md (grep of a distinctive phrase).

| # | Ep. | Line | Claim | Note | Type | Doc | Check |
|---|---|---|---|---|---|---|---|
| 1 | 17.1 | 86 | Rankine born 5 July 1820; father a lieutenant | 171-1 | R | no | EVIDENCE 9242, agrees |
| 2 | 17.1 | 90 | July 1849 formula, "peculiar hypothesis" quote | 171-9 | D | yes | EVIDENCE 8195, agrees; "molecular vortices" absent, as stated (7454) |
| 3 | 17.1 | 98 | elected Ordinary Fellow 7 Jan 1850; 1849 in DNB and Proc. R. S. | 171-12 | D | yes | EVIDENCE 8848, agrees; both accounts given |
| 4 | 17.2 | 439 | Monatsbericht, Poggendorff's report, 18 Feb 1850 (E8) | 172-2 | D | yes | LEDGER E8, agrees; note admits the heading-to-entry link is an inference (see N-4) |
| 5 | 17.2 | 441 | Clausius, footnote 1: Carnot known only through Clapeyron and Thomson | 172-4 | D | yes | EVIDENCE 5243, 6073, agrees |
| 6 | 17.2 | 443 | Clausius born 2 Jan 1822; "sixth son" against 18 children | 172-7 | R | no | EVIDENCE 9209; three accounts given |
| 7 | 17.3 | 904 | Holtzmann's answer, dated "Albbruch, den 15. Januar 1851" (E12) | 173-15 | D | yes | EVIDENCE 5164, 6196, agrees; 62 days to 18 March 1851 recomputed |
| 8 | 17.3 | 902 | Clausius invited 25 Sep 1850 | 173-12 | R | no | EVIDENCE 8816, agrees |
| 9 | 17.4 | 1223 | Thomson's notebook, 15 Aug 1850, "I have just written to Rankine" (E6) | 174-23 | D | yes | LEDGER E6, word for word; 15 Aug 1850 is a Thursday |
| 10 | 17.4 | 924 | no contact Clausius–Regnault, Clausius–Joule found | 174-5 | H | no | LEDGER "No tie found"; absence stated as a search result |
| 11 | 17.5 | 1246 | Rankine's letter to Poggendorff, 14 Sep 1850 (E7) | 175-3 | D | yes | LEDGER E7, EVIDENCE 8136, 8151, 8625, agrees; "Bisjetzt noch nicht. P." agrees |
| 12 | 17.5 | 1444–1458 | Thomson to Joule, 15 Oct 1850 (E5) | 175-27/28/29/30 | D | yes | text of p. 387 and 389 agrees with the reprint text in EVIDENCE 9313–9316 and with Rankine's art. (16.) in EVIDENCE 7825 (comma after "liquefied" as the chapter says). The page images of the first printing I could not open |
| 13 | 17.5 | 1460 | Rankine's supplement read 2 Dec 1850 | 175-19 | D | yes | EVIDENCE 7982 ("Articles 14 and 20; Equations 28, 34, and 36"), agrees |
| 14 | 17.6 | 1480 | Thomson and Joule at Oxford, June 1847 (E2) | 176-8 | R | no | LEDGER E2: **defect B1** |
| 15 | 17.6 | 1482 | Thomson's father died 12 Jan 1849 | 176-12 | D | yes | EVIDENCE 8885, 9454, word for word |
| 16 | 17.7 | 1835 | Rankine, art. (41.): "Having stated those doubts to Professor THOMSON" (E10) | 177-12 | D | yes | EVIDENCE 8024, word for word (the quote runs over p. 205/206; note 177-12 says so, the text says "p. 205") |
| 17 | 17.7 | 2074 | Old Ford: 0·1185 observed against 0·2567 by Carnot's law | none adjacent | (D, note 177-29, l. 2040) | yes | numbers agree with l. 2040; **defect B3** |
| 18 | 17.8 | 2089–2095 | Thomson's note of 10 May 1851 (E11) | 178-2 | D | yes | EVIDENCE 9409 and LEDGER E11, word for word |
| 19 | 17.8 | 2299 | Thomson elected FRS 6 June 1851 | 178-19 | H | no | Thompson p. 226, type H as stated |
| 20 | 17.8 | 2307 | "ten days at Manchester … with Joule" (E16) | 178-25 | D | yes | LEDGER E16, word for word |

Counts: `f` = 19 of 20 have a source and a location adjacent (all except #17) = **0.95**. Types: D 13 of the 19 sourced claims, R 4, H 2 (#17 has no adjacent note, so it has no type of its own; its type is D by note 177-29). So `p` = 13/19 = **0.68**; with #17 counted as D, 14/20 = 0.70. A notebook printed in a biography of 1910 (#9) is typed D by the ledger; as R, `p` = 0.63. All are above 0.5. Script count over all notes: 308 note definitions; 293 name a type letter; **15 name none** (l. 2668, 2692, 2714, 2718, 2728, 2838, 2902, 2910, 2936, 2980, 3008, 3050, 3140, 3148, 3190; an earlier count with another pattern gave 16). BRIEF rule 1 says each note shows D, R or H. Some of the 15 are absence notes, but 174-5, which is also an absence note, carries "Type H". This is blocking defect B8.

Further quotes compared word for word, beyond the 5 required: Rankine's supplement (#13), Thomson's footnote of 4 April 1851 (l. 1811 against EVIDENCE 6695), Rankine's footnote of 7 June 1851 (EVIDENCE 8181), Thomson p. 389 "partially founded" and "same in substance" (EVIDENCE 9315–9316), Riecke on 1840, 1843 and 1850 (EVIDENCE 9183, 8816), Thomson's letter of 28 June 1845 (EVIDENCE 8877), E13, E16, E17. No disagreement found. All the day counts in the chapter recomputed correct (14, 21, 62, 80, 30, 82, 19) and the weekdays (4 Feb 1850, 7 Jan 1850, 17 Mar 1851, 21 Apr 1851 Monday; 15 Aug 1850 Thursday).

### 2.2 Tie and motive claims, citation shown as tie

Each tie event (E5 to E13, E16 to E18) is shown with date, place and a quote. I found no tie claim without a quote. The only motive or inclination claims are quoted (Riecke on history and mathematics, l. 443; Riecke on the tutor post, l. 443; Thomson's "great flaws", l. 1480). A search of the history prose for motive and feeling words (wanted, hoped, felt, eager, famous, eminent, probably, obviously, no doubt) found hits only inside quotes. No invented dialogue found. Citations are not shown as ties: l. 441, 1458, 1573, 2107, 2309 say "use of work" or "judgement in print" and "no personal contact … was found". E11 and E12 are disputes in print (A writes against B by name, B answers); the ledger classes them as ties and the chapter says so each time.

### 2.2a Tie events compared with LEDGER.md and EVIDENCE.md (word for word)

| Event | Chapter line | Quote and source | Result |
|---|---|---|---|
| E2 Oxford, June 1847 | 1480 | Thomson 1882, Thompson p. 265 | agrees; Joule's side is missing (B1) |
| E5 Thomson to Joule, 15 Oct 1850 | 1444–1458 | Phil. Mag. 3rd ser. 37, p. 387, 389 | agrees with the reprint text and with Rankine's art. (16.) (EVIDENCE 7825, 9313–9316); first-printing images not opened |
| E6 notebook, 15 Aug 1850 | 1223 | "I have just written to Rankine", Thomson's notebook as printed in the biography of 1910 (LEDGER E6) | agrees (LEDGER E6) |
| E7 Rankine to Poggendorff, 14 Sep 1850 | 1246 | "Bisjetzt noch nicht. P." | agrees (EVIDENCE 8136, 8151, 8625) |
| E8 Monatsbericht, 18 Feb 1850 | 439 | heading of p. 36 | agrees; inference caveat is in note 172-2 only (N-4) |
| E10 Rankine art. (41.) | 1835 | "Having stated those doubts to Professor THOMSON" | agrees (EVIDENCE 8024) |
| E11 Thomson's note, 10 May 1851 | 2089–2095 | notebook, EVIDENCE 9409 | agrees |
| E12 Holtzmann, 15 Jan 1851 | 904 | EVIDENCE 5164, 6196 | agrees |
| E13 Clausius's teachers, Berlin 1840 to 1844 | 443 | Riecke p. 4, "in jenen waren Dirksen, Ohm, Dirichlet, Steiner, Dove und Magnus seine Lehrer" | agrees (EVIDENCE 8995, 9183) |
| E16 Manchester, 1852 | 2307 | "I spent ten days at Manchester very pleasantly and profitably with Joule making experiments, and I came after that to Cambridge" | agrees (EVIDENCE 9001) |
| E9, E14, E15, E17, E18 | not recorded | compared in the first pass; I did not keep the line numbers | agree, no differences found |

### 2.3 Disagreeing accounts

Given with both sides: handing-in date of Rankine's paper (three accounts, l. 98); year of election (l. 98); Rankine's start (1842 against Tait's 1848, l. 88); Clausius's family (three accounts, l. 443); doctorate year (l. 445); Privatdocent day (three dates, l. 902); "November" against "December 1850" for Thomson's letter (l. 2305, l. 1444). Not given with both sides: the Oxford meeting (defect B1).

### 2.4 Conditions of score 4

| Condition | Result |
|---|---|
| `f` >= 0.9 and `p` >= 0.5 | met (0.95, 0.70) |
| each claim shows its type | **not met**: 15 notes show no letter (B8) |
| each tie and motive claim has a quote | met |
| where accounts disagree, each account given | **not met** (B1) |
| where no evidence exists, the book says so | met (59 items in "Not found") |
| the 5 checked claims agree | met (9 checked) |
| each claim is dated or located by a document of the time | **not met** for B2 ("autumn of 1851", l. 2099 and l. 2305) and B3 |

4 of the 7 rows are met; 3 fail (B1, B8, and B2 with B3). E = 3.

## 3. Axis W

### 3.1 People-content and science-content

All 8 episodes have both. Word counts by block (equations and comments removed): Situation + Consequence (people-content in the main) 12 188 words in the 8 episodes; Work (science) 36 181 words in the 8 episodes. Every numbered result (17.1 to 17.160) is in an episode with a Situation and a Consequence. Outside the episodes: the head (history of about 400 words in "The question", the rest is the list of earlier results), Notation, Problems and Solutions (science, no results of the chapter), and "Not found" (1 240 words of documentary content). If "Not found" and the history of the head count as people-content outside an episode, the share of people-content in sections that also have science is 12 188 / (12 188 + 1 240 + 420) = 0.88. By results the science share is 1.00. `c` = min = **0.88 at the lowest reading, 1.00 by episode**. Both are above 0.8.

### 3.2 Forward and return link of each episode (each with a document)

| Ep. | Forward link (Situation) | Return link (Consequence) | Both with a document |
|---|---|---|---|
| 17.1 | Rankine's July 1849 paper and Regnault's data, quoted from the paper (l. 88–90) | his supplement of 2 Dec 1850 that corrects (17.11) and names the equations (l. 427, note 175-19) | yes |
| 17.2 | Clausius's footnote on Carnot and his judgement of Thomson (l. 441) | No. 4, p. 500, "II. … in Verbindung mit dem Vorigen" uses (17.20), (17.25) (l. 737, 747) | yes |
| 17.3 | the heading of part II and the split of Carnot's assumption, quoted (l. 747–749) | Holtzmann's objection of 15 Jan 1851 and Clausius's reply (l. 904–908) | yes |
| 17.4 | p. 503 gives (17.43); Clapeyron's equations; Regnault's data (l. 920–922) | Thomson's notebook of 15 Aug 1850 names Clausius's paper (l. 1223) | yes (the notebook names the paper, not a page; the text says so) |
| 17.5 | notebook of 15 Aug 1850; Rankine's letter (l. 1238–1266) | Thomson's letter of 15 Oct 1850 on the two proofs (l. 1444–1458) | yes |
| 17.6 | Thomson's letter to Joule; Oxford 1847; his own dates (l. 1476–1482) | Rankine's letter of 27 Mar 1851 through Thomson's footnote of 4 Apr (l. 1809–1811) | yes |
| 17.7 | Rankine's letter, Joule's letter of 9 Dec 1848, Thomson's footnote (l. 1829–1835) | Thomson's notebook of 29 Apr and the note of 10 May 1851 (l. 2076–2078) answer Joule's communication and Clausius's article. No document cites a result of 17.7 (17.137, 17.140, 17.146). The text joins them by "the same physics" | **no** (return link; see N-2 for the document that fixes it) |
| 17.8 | the note of 10 May and Clausius's article of Feb 1851 (l. 2089–2113) | Clausius's reply of Aug 1851, Thomson's second note (l. 2303–2305) | yes |

`d` = 7/8 = **0.875**.

### 3.3 Sensitivity of d

The 17.7 return link is the one failure. Under a stricter reading ("the result of the derivation causes the next act"), the return links of 17.1, 17.2 and 17.4 are documents that refer to the earlier paper but do not show that the result caused the act; the chapter itself says "no document links" for 17.1 and 17.4. Under that reading `d` = 4/8 and W = 3. I used the book's own rule (BOOK-DESIGN 3.4: "a reference in the later paper to the earlier paper is a sufficient document"), under which W = 4. One more failed link gives `d` = 0.75 and W = 3, so W has no margin. Non-blocking item N-2 adds margin: Rankine's footnote of 7 June 1851 (EVIDENCE 8181 to 8183; chapter l. 2299, note 178-20) prints the ratio $(\tau_1-\tau_0)/(\tau_1-\kappa)$ of 17.7 and cites Trans. RSE xx part 2. If the Consequence of 17.7 names this document as its return link, `d` = 8/8.

### 3.4 The seven joins (last paragraph of 17.k, first paragraph of 17.k+1; CH17-PLAN section 10 test)

| Join | Lines | Shared named person | Dated document | Numbered result or steam | Result |
|---|---|---|---|---|---|
| 17.1 → 17.2 | 429 / 439 | Rankine, Clausius, Poggendorff | Proc. RSE 4 Feb 1850; Monatsbericht 18 Feb 1850 | (17.25), (17.15), (17.28); steam | **PASS** |
| 17.2 → 17.3 | 737 / 747 | Clausius | No. 3 closed 12 Apr; No. 4 closed 3 May 1850 | (17.20), (17.25), (17.28) | **PASS** |
| 17.3 → 17.4 | 910 / 920 | Clausius | p. 503/504 of No. 4, closed 3 May 1850 | (17.42), (17.43) | **PASS** (the last paragraph of 17.3 goes to 1851 and back to May 1850 by one stated sentence; see N-3) |
| 17.4 → 17.5 | 1225 / 1238 | Thomson, Rankine, Clausius | notebook 15 Aug 1850; letter 14 Sep 1850 | (17.12), (17.70); steam | **PASS** |
| 17.5 → 17.6 | 1462 / 1476 | Thomson, Rankine, Clausius | letter of 15 Oct 1850; reading of 17 Mar 1851 | (17.80), (17.12), (17.70) | **PASS** (the last sentence of 17.5 is garbled, N-1) |
| 17.6 → 17.7 | 1817 / 1829 | Rankine, Thomson | letter of 27 Mar; footnote of 4 Apr; 21 Apr 1851 | (17.115), (17.134) | **PASS** |
| 17.7 → 17.8 | 2078 / 2089 | Thomson, Clausius | 21 Apr; note of 10 May 1851; article of Feb 1851 | (17.145); steam | **PASS** |

All 7 pass. With the headings removed the text reads on, except the one sentence in N-1.

## 4. Axis O

### 4.1 Forward uses without a flag (u)

| Section | Numbered results used before proved | Terms and symbols used before defined | Unflagged | Note |
|---|---|---|---|---|
| 17.1 (early) | 4, all flagged "(proved in §17.2)", "(§17.5)", "proof 6 below" (l. 188, 210, 373, 429) | the earlier chapters' results carry "(proved in chapter n)" at each use | 0 | |
| 17.4 (middle) | 0 by script | terms: l. 920 to 1050 and 1217 to 1233 read; l. 1051 to 1216 (the proof of the work integral) not read line by line | 0 found | |
| 17.8 (late) | 16 hits of my script; all are labels of the statement itself or the outline paragraph at l. 2117, or flagged by "below" (l. 2198, 2288) | terms: l. 2085 to 2218 and 2295 to 2318 read; l. 2219 to 2294 not read line by line | 0 found | |

`u` = (0 + 0 + 0)/3 = **0** on the parts I read; the two parts named above are covered only by the script count. A script count of every "(17.n)" reference whose equation tag appears later in the file gives, over all 8 episodes, one unflagged forward use: l. 1581 (§17.6) "the Fowey Consols engine of (17.118)", defined at l. 1751. Over 8 episodes `u` = 0.125. `u` < 0.5 on both counts.

### 4.2 Notation

N2 and N5 give the relation to the symbols of Clausius, Thomson and Rankine for each chapter symbol: yes. For clashes I ran a grep of the math segments for these symbols of N2 and N5: $X$, $\lambda$, $g$, $a$ to $d$, $e$, $\tau$, $F$, $P$, $G$, $k$, $c$, $\Delta$, $M$, $\Gamma$ and the assumption labels. I did not run it for every other symbol of N2 and N5 ($R$, $H$, $I$, $T$, $C$, $A$, $n$, $\sigma$, $\gamma$, $\mu$; see section 7). Copies of an author's equation that N1 rule 1 allows are not counted. Clashes in the chapter's own text:

| Symbol | Meaning 1 | Meaning 2 (and 3) | Lines |
|---|---|---|---|
| $X$ | 17.1: $X(T) = \frac{T}{p}\frac{dp}{dT}$ | 17.4: the bracket of (17.22); 17.6: a machine that violates (Ax-C) | 392; 942–944; 1593, 1595 (N5 lists only the third) |
| $\lambda$ | total heat (N2; N2 note: "in the chapter, $\lambda$ is total heat only") | 17.6: scale factor of an engine in (Sc) and in the proof of (17.103) | 1546, 1556 (the same scale factor is $\Lambda$ in §17.7, N5) |
| $g$ | acceleration of gravity (N5, §17.1, §17.8) | 17.2: integrand $g$ of $U$ (N5 names it $g_U$) | 595 (`\frac{\partial g}{\partial t}`; all other places have $g_U$) |
| $a$, $b$, $c$, $d$ (italic) | 17.2: corners of Clausius's cycle $a \to b \to c \to d$, "area $abcd$" | $a$ = 273 (N2), $c$ (Clausius's specific heat), $d$ (specific gravity), all in the same proof | 469–474, 611, 619, 637, 639 |
| $e$ | base of logarithms is $\epsilon$ (N2); $e$ is Clausius's (copy only) | 17.6: small parameter in the counterexample, $dv = \eta = e$ | 1668 (not in N5; see N-5) |
| $\tau$ | N2 note (l. 2381): "The chapter does not use the letter $\tau$ except in copies of Rankine's equations" | the chapter's own dummy variable in the proofs of 17.4 (l. 1181–1193, $I_p(\tau)$, $\tau^*$), 17.6 (l. 1660, $\int I(\tau)\,d\tau$) and a time in 17.8 (l. 2223, $\tau_0$, $\tau_0 + \Delta$); N5 itself prints $I(\tau)$ (l. 2446) | 1181–1193, 1660, 2223, 2446, 2381 (l. 451 and 757–808 also show $\tau$; they may be copies of Clausius, not read to the end) |
| $F$ | $F(t_1,t_2) = W/Q_1$ (N5, l. 2445) | l. 357: plain $F$ for $F_{\rm sat}$ ("By (A4) $F$ is continuously differentiable"), a leftover of the rename | 357 |
| $P$ | §17.6: the point $P$ of the proof (N5; l. 1628) | Solution 17.7: the polynomial $P(t)$ | 1628, 2572 |
| $G$, $k$ | $G$: a region (l. 619) and a coefficient (l. 1628); $k$: $c_p/c_v$ (N2, l. 2358) | $k$ is a running index in the sum of l. 1694–1709 | 619, 1628, 1694–1709 |

The first four rows ($X$, $\lambda$, $g$, $a$ to $d$) and the rows $\tau$ and $F$, $P$ are blocking (B4 to B7, B9, B10); the rows $e$, $G$, $k$ are in N-5. The rule is "one symbol has one meaning in the whole chapter". Plain $c$ for $c_{\rm liq}$ in chapter text: l. 1803 and l. 2140 (and l. 1792, 1799 inside Thomson's equation, which are copies and allowed if the text says "Thomson's symbols"; l. 1796 does). Add to N5: "$c$ in an equation of Clausius or Thomson is $c_{\rm liq}$".

### 4.3 Problems

7 problems (17.1 to 17.7), 7 solutions, each complete. I recomputed every printed number of the solutions in Python: Solutions 17.1 (377.02, 376.88, 369.89, 6.99, 0.14, 1.93 %, −618.30), 17.2 (0.26005, 0.25907, 0.73995, 110.14), 17.3 (0.11820, 0.88180, 0.16086, 0.26005), 17.4 (3.7265, 0.026810, 0.026453, 0.027176), 17.5 (0.27943, 0.25102, 0.02841, 0.03406), 17.6 (499.20, 0.03209, 478.78, 0.05161), 17.7 (−1.91661, −1.13334, −0.67661, root 484.44) all agree. One digit differs: Solution 17.4 prints the ratio 0.98671; the exact value is 0.986727, which rounds to 0.98673 (N-6). Problems = **yes**.

O = 3 now (notation = no); O = 4 after B4 to B7, B9, B10 and a repeat of the check scripts.

## 5. Blocking defects (each with line, defect, exact fix)

**B1 [E] line 1480 (§17.6 Situation, Oxford).** The text says the two accounts disagree on whether Thomson rose in the section, but it gives only Thomson's quote. The elision after "must be wrong" removes the sentence in which Thomson says he waited. Joule's words are only in note 176-8, as a paraphrase. LEDGER E2 and EVIDENCE 8973, 9137 hold both: Joule 1885 "a young man had risen in the section"; Thomson 1882 "instead of rising with my objection to the meeting, I waited till it was over". Fix: in l. 1480 after Thomson's 1882 quotation insert: "Joule's account of 1885 says that \"a young man had risen in the section\" (Thompson p. 264); Thomson's account of 1882 says that he waited till the meeting was over. Both are later recollections (type R). This book does not decide between them." The ledger does not mark p. 264 as IMG (only p. 266 is marked IMG, EVIDENCE 8973). Open p. 264 first; if it is OCR only, give the content without quotation marks. In note 176-8 replace "who waited until the end" by the quotation of Thomson's words. After the edit run `code/ch17/fix_checks.py` and the check scripts again: `fix_checks.py` asserts printed strings.

**B2 [E] lines 2099 and 2305 (§17.8), "Thomson in the autumn of 1851".** The month of Thomson's second note was not read (the same paragraph and "Not found" item 36 say so), so "autumn" has no document. Fix: in both lines replace "in the autumn of 1851" by "in a later number of volume 2 (the month was not read)". In note 178-24 (l. 3182) replace the quoted ledger phrase "May to autumn 1851" by "May 1851 to a number of volume 2 after August 1851".

**B3 [E] lines 2074, 2313, 2315.** Dated claims or numbers with no note adjacent. Fix: l. 2074, append `[^177-29]` after "by Carnot's law." (the numbers 0·1185 and 0·2567 are in l. 2040 with that note) and `[^177-36][^177-37]` after "(17.146)." (the orifice test, Thomson art. XVI §17 to §20, p. 296 to 298, eq. (7), is note 177-36; note 177-37 is §6, p. 291). L. 2313: append `[^178-25]` after "(E16)". L. 2315: append `[^178-25]` after "from 1852".

**B4 [O] lines 1546, 1556 (§17.6).** $\lambda$ is the scale factor of an engine; N2 reserves $\lambda$ for total heat. Fix: write $\Lambda$ in both places ("for each $\Lambda > 0$ there is an engine with $\Lambda Q_1$, $\Lambda Q_2$, $\Lambda W$"; "by $\Lambda = Q_1'/Q_1$") and change the "Where" cell of the $\Lambda$ row of N5 (l. 2458) to "proof of (17.103) in §17.6; Lemma 2 of proof 5 in §17.7". After the edit run `code/ch17/fix_checks.py` and the check scripts again: `fix_checks.py` asserts printed strings.

**B5 [O] lines 392, 942–944, 1593, 1595.** $X$ has three meanings. Fix: l. 392 write $\Theta(T)$ for $X(T)$ (it is the $\Theta$ of N5, $\frac{T}{p}\frac{dp}{dt}$, defined in §17.5 (17.81); add "(Θ, defined in N5)" at its first use); l. 942 and 944 write $\Xi$ for the bracket of (17.22); l. 1593 and 1595 keep $X$ for the machine. Add one row to N5: "$\Xi$ | the bracket of (17.22) | heat unit | §17.4, Step 3"; change the N5 row of $\Theta$ to "§17.1, §17.5, (17.81)". After the edit run `code/ch17/fix_checks.py` and the check scripts again: `fix_checks.py` asserts printed strings.

**B6 [O] line 595 (§17.2).** Replace `\frac{\partial g}{\partial t}` by `\frac{\partial g_U}{\partial t}`. The rest of the proof uses $g_U$; this plain $g$ is the gravity symbol of N5. After the edit run `code/ch17/fix_checks.py` and the check scripts again: `fix_checks.py` asserts printed strings.

**B7 [O] lines 469–474, 611, 619, 637, 639, 641 (§17.2).** Italic $a$, $b$, $c$, $d$ name the corners of the cycle, while $a$, $c$ and $d$ have chapter meanings in the same proof. I did not see the figure, so I do not know which letters it prints for the base $ef$ and the height $bk$. Fix: print every point label upright, in a font that no chapter symbol uses: $\mathrm a$, $\mathrm b$, $\mathrm c$, $\mathrm d$, $\mathrm e$, $\mathrm f$, $\mathrm k$ (so "area $\mathrm{abcd}$", "$\mathrm{da}$", "$\mathrm{bc}$", "$\mathrm{bk}$", "$\mathrm{ef}$" in l. 639 and 641), and add one row to N5: "$\mathrm a$ to $\mathrm k$ (upright) | points of Clausius's figures 1 to 4 (his $a$, $b$, $c$, $d$, $e$, $f$, $k$) | — | §17.2". Check that Figures 1 to 4 print the same upright letters. After the edit run `code/ch17/fix_checks.py` and the check scripts again: `fix_checks.py` asserts printed strings.

**B8 [E] lines 2668, 2692, 2714, 2718, 2728, 2838, 2902, 2910, 2936, 2980, 3008, 3050, 3140, 3148, 3190.** 15 notes show no D, R or H (BRIEF rule 1). The notes 171-39, 172-6, 175-8 and 173-20 are ledger citations of an absence or of a tie; 174-5 is of the same kind and carries "Type H". Fix: end each note with its letter: "Type H." for 171-14, 171-26, 171-39, 172-6, 173-20, 175-8, 176-52, 178-7, 178-28; "Type D (content of the paper, page map)." for 175-12, 175-25, 176-31, 171-37; "Type D (OCR only)." for 176-17 and 178-3. Check the letter of each against the cited source before the edit.

**B9 [O] lines 1181–1193, 1660, 2223, 2381, 2446.** $\tau$ is the chapter's own dummy variable and a time, while the note of N2 (l. 2381) says the chapter uses $\tau$ only in copies of Rankine. Fix: write $\vartheta$ (not used elsewhere in the chapter; grep count 0) for the dummy variable in l. 1181–1193 (also $\tau^*$ to $\vartheta^*$), l. 1660, l. 2446 (N5 row $I(\vartheta)$) and for the time of l. 2223 ($\vartheta_0$, $\vartheta_0 + \Delta$); l. 451 and 757–808 must be read and the same change made if they are the chapter's own text. Change the note of l. 2381 to "$\tau$ is Rankine's absolute temperature, in copies only". After the edit run `code/ch17/fix_checks.py` and the check scripts again: `fix_checks.py` asserts printed strings.

**B10 [O] lines 357, 1628, 2572.** Plain $F$ (l. 357: "By (A4) $F$ is continuously differentiable") must read $F_{\rm sat}$. The point $P$ of l. 1628 and the polynomial $P(t)$ of Solution 17.7 (l. 2572) are two meanings of $P$. Fix: l. 357 write $F_{\rm sat}$; l. 2572 write $q(t)$ for the polynomial (check that $q$ is free in the problems; N5 uses $q(t)$ at §17.6 for the heat of the engine, so use $\pi_7(t)$ if it is not free). After the edit run `code/ch17/fix_checks.py` and the check scripts again: `fix_checks.py` asserts printed strings.

## 6. Non-blocking defects

N-1 [W, l. 1462, last sentence of §17.5] The sentence "Whether Carnot's theorem, and with it the formula for steam, can stand on an axiom that Thomson himself states is the work of Thomson's paper read in Edinburgh on 17 March 1851, §17.6." has no grammatical subject for "is". Fix: "Thomson's paper read in Edinburgh on 17 March 1851 (§17.6) takes up this question: it states an axiom of Thomson's own and proves Carnot's theorem from it, and with it the formula for steam."

N-2 [W, §17.7 Consequence, l. 2074–2078] The return link has no document that cites a result of the episode in the Consequence. Document found: Rankine's footnote of 7 June 1851, "London, June 7, 1851" (EVIDENCE 8181 to 8183; Phil. Mag. ser. 4, vol. 2, July 1851), prints $(\tau_1-\tau_0)/(\tau_1-\kappa)$ and cites Trans. RSE xx part 2. The chapter uses it at l. 2299 (note 178-20). Fix: name it in the Consequence of 17.7 as the return link, and the same document stays in 17.8. Then `d` = 8/8.

N-3 [W, l. 898–910] The Consequence of §17.3 goes to 1851 and returns to May 1850 by a stated sentence (l. 910). `FIXES.md` kept it deliberately. A reader who removes the headings must follow the return in time; the text says it plainly. I accept it; moving the Holtzmann dispute to §17.8 would remove the jump.

N-4 [E, l. 439, 447] The date "18 February 1850" rests on the heading of p. 36 of the Monatsbericht, linked to the entry of p. 42 by an inference from machine-read text (note 172-2). The chapter text states the date without the caveat. Fix: after "met" in l. 439 add "(the date is that of the heading of p. 36; that the entry of p. 42 belongs to that sitting is an inference, note 172-2)". Independent support: FitzGerald 1890 "read, in the Berlin Academy on the 18th February, 1850" (LEDGER E8, type R).

N-5 [O] Small local letters not in N5: $e$ at l. 1668; $\Delta = 80°$ (l. 1061, §17.4) and $\Delta = (t_1-t_2)/n$ (l. 1709, §17.6) against $\Delta$ as an increment in §17.1, §17.3, §17.7; $M = \mathrm{Log}\,\epsilon$ at l. 1041 (Thomson's $M$ is $l_v$ in copies); $\Gamma$ at l. 1628. Fix: add them to N5 as local, or rename ($e$ to $\varsigma$, the two steps to $\delta_{80}$ and $\delta_n$, $M$ to $M_{\log}$). Also the assumption labels (A1), (H1), (C1) share letters with $A$, $H$, $C$; N5 already says they are labels, so I count them as acceptable. Also l. 1581 (§17.6): "the Fowey Consols engine of (17.118)" uses (17.118), which is proved at l. 1751 of the same section without a flag; fix: add "(defined below, l. 1751)" or "(17.118), proved later in this section". Also $G$ (l. 619, 1628) and $k$ as an index (l. 1694–1709): rename the index to $m$ and $G$ of l. 619 to $\Gamma_0$ if N5 keeps $\Gamma$ for l. 1628, or add both to N5 as local.

N-6 [O, Solution 17.4, l. 2566] The ratio "0.98671" is 0.986727 exactly; write 0.98673. The "1.33 per cent" is right (1.327).

N-7 [E] Lines 2309, 2313 repeat a summary of ties and results with a single note (178-27 "Type D for each event as the ledger gives it") that names no page. Each event has its own note earlier in the chapter, so I do not count it as a defect of `f`; but note 178-27 should list the notes (175-3, 175-27, 174-23, 176-53, 177-11, 178-2, 173-15) instead of "the ledger".

N-8 [E, style] "No personal contact between Clausius and Rankine was found" appears 4 times in the text (l. 429, 1223, 1250, 2309) and in note 175-8. The plan (section 10, item 3) says "say this once". Keep l. 429 and l. 2309; l. 1223 and l. 1250 repeat.

N-9 [outside my axes, not re-derived] The partial review of the first review part lists three small items: l. 1709 drops the sum of the $O(y^2)$ remainders (it is $n\,O(\Delta^2) = O(\Delta) \to 0$ and the text does not say so); l. 1662 was repaired ("second part of (17.103)"); l. 1458 still reads "coincide only when the gas law (C1) and the equivalence (C4) are added", while (17.80) proves sufficiency ("holds for functions that satisfy (C1) to (C4)"); change "only when" to "when". These belong to axis P.

## 7. What I did not do

- I did not open the page images of the first printing of Phil. Mag. 3rd ser. vol. 37 (note 175-27). I compared the chapter's quotes with the reprint text in EVIDENCE; they agree.
- I did not read the Work blocks of §17.2, §17.3, §17.5, §17.6 and §17.7 line by line for terms used before they are defined. I did not read §17.4 l. 1051 to 1216 or §17.8 l. 2219 to 2294 line by line. The `u` counts for those parts are from a script count of numbered results.
- I ran the notation grep for the symbols named at the head of 4.2 only. I did not grep $R$, $H$, $I$, $T$, $C$, $A$, $n$, $\sigma$, $\gamma$, $\mu$ for a second meaning. More clashes may exist; B4 to B10 are the ones found.
- I did not check the figures (I could not see Figures 1 to 4), so B7 gives the fix for the letters I could see in the text only.
- I did not run the check scripts of `code/ch17/`. I did not score axes P, T, L.
- The tie-event table in 2.2a lists lines for 10 of 15 events; the other five were compared in the first pass and their line numbers are not kept here.
