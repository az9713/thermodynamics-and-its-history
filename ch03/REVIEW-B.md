# Review B of chapter 3 "The degree and the quantity of heat": axes E, T, L, W, O

Date: 2026-12-11. Reviewer: independent, alone, no sub-agents. Form: that of `ch02/REVIEW-B.md`.
File reviewed: `ch03/chapter03.md` at git commit 6ff33ce (2408 lines, 97 015 words; 10 episodes 3.1 to 3.10 at lines 105, 412, 566, 818, 909, 1122, 1243, 1351, 1444, 1614; notation at 1830; "Not found" at 1964; problems at 1999; solutions at 2017; notes at 2036 to 2408).
Rules used: `ch03/BRIEF.md`, `BOOK-DESIGN.md` Part 2 and sections 3.4, 3.5, 3.7, 3.8, `BOOK-SPEC.md`, `CH03-PLAN.md`.
Record used: `EVIDENCE.md` Part 8 (from line 15555) and the Black life sheet (lines 18346 to 18385), `LEDGER.md` lines 2832 to 4000 (tie rows T-C1 to T-C7, T-W1 to T-W7, T-R1 to T-R3, T-I1, T-I2, T-FB1), `LIVES.md` lines 599 to 790, and page images.
I changed no chapter file. I did not score axes P and S. Line numbers are lines of `chapter03.md` as it stands now.

How I worked. I read the head (lines 1 to 104), the Situation, the history and the Consequence of 3.1, 3.2, 3.6, 3.7, 3.8, 3.9, 3.10, the notation N1 to N6, the "Not found" list (all 30 items), the last paragraphs of chapter 2, and the notes that I list below. I did not read the mathematical derivations or the problems. I ran word searches for voice faults and for internal names over the whole file (case-sensitive). The Bash tool was not available in this run; I used the Read, Grep and PowerShell tools.
Page images that I opened myself: Thomson 1832 vol. 1 pp. 49, 71 and 87; Robison 1803 preface p. viii (archive.org `b22014366_0003`, leaf 14). All four agree with the chapter except where B5 says so. The other checks are against `EVIDENCE.md`, `LEDGER.md` and `LIVES.md`, whose entries name IMG or OCR for each quote; I say "record" for those.

## 1. Verdicts

| Axis | Counts | Score | Pass condition | Verdict |
|---|---|---|---|---|
| E | about 36 notes and quotes checked word for word against the page image (4 images) or the record (32); 0 quotes that change the sense; 1 reversed comparison (B1); 1 false absence in the "Not found" list (B2); 1 false statement of absence in the text and its list item (B5); 1 undated sentence used to date an event (B3); 1 paraphrase that reverses whose improvements are meant (B4); conflicting values are shown with sources and none is chosen (N3 table, 3.9 ten values, 3.8 Watt and Black accounts A and B, Moves to Edinburgh with three dates, the Plummer letters); OCR-only quotes are marked in the text I read, with 1 label conflict (N2) | **3** | all conditions of score 4 | **FAIL** on 4 (B1 to B5 needed); no blocking on 3 |
| T | main persons with 2 or more tie events (strict count: two persons of the book, date or place, quote): Black yes (T-C1 to T-C7 with Cullen: 9 Dec 1751, 3 Jan 1754, 18 Jun 1754, 21 and 22 Nov 1755; Robison; Irvine 9 Oct 1764; Watt), Cullen yes, Robison yes (T-R1 to T-R3), Irvine yes (T-I1, T-I2), Fahrenheit 1 (Boerhaave 1732 print), Boerhaave 1 (the same): `a` = 4/6 = 0.67 on this list; visitor rule met (Watt in 4 dated acts with Black, T-W1 to T-W7, and Cavendish in a footnote that reports Black "as I have been informed", shown as a report and not as a tie, lines 18196 of `EVIDENCE.md` agree); no citation shown as a tie (checked 12 tie statements; Bernoulli and Fahrenheit, Bernoulli and Boerhaave, Cullen and Black's paper, Black and the Enquiry, Black and Cavendish, Black and Wilcke are each stated as "no act in the record", lines 570, 1126, 1988) | **3** | visitor rule; no citation as tie | **PASS** on 3 |
| L | Black: whole life (1728 Garonne; 1740 Belfast; 1746 Glasgow; 1750/51 or 1752 Edinburgh; 1754 MD; 1756 Glasgow; 1766 Edinburgh; 26 Nov 1799), setback (the Plummer affair 1755; the failed house about 1766, three-fourths of his savings; weak health), change (Edinburgh to Glasgow 1756 and back 1766), stakes (his own words, 18 Jun 1754, "If the experiments are worth any thing they will be stolen by others"; 15 Mar 1780, "my present intention is to publish myself next summer") = 4, with the rubric words in the text (B6). Cullen 3 (dates 1710, 1755, 1766, 1789 to 1790; setback and stakes in the letters of 1755). Robison 3 (1739 to 1805 in the head; ties in his preface). Irvine 1.5 (1743, 1764, 1787; the head says "the record has no life of him from his own time"). Fahrenheit, Boerhaave, Bernoulli, Richmann, Wilcke, Martine: dates in the head and the supporting rows, no setback or stakes stated. `m` about 2.6 | **3** | brief: Black's whole life with four marks | **PASS** (Black = 4) |
| W | `c` = 1.00 (each of the 10 episodes has both threads by my reading of the Situation and Consequence blocks I read); `d` about 0.8 or more on my sample (returns with a document at 3.6, 3.7, 3.8, 3.9, 3.10; 3.1 to 3.5 not all re-read for the return link); the joins carried by a person or document are in section 4 | **4** at the limit | `c` >= 0.8, `d` >= 0.8 | **PASS**; 1 local edit on a join (B3) |
| O | forward uses are flagged where I looked ("(3.28)", "(3.34)" inside 3.2; "(quoted in §3.8)", "(see §3.10)"); notation: N1 rule 1 and N6 now agree (a letter of N2 is chapter-wide; a letter of N6 is local to the section named; a double meaning inside one section is stated and the text says which one is meant), so the contradiction that ch02 B4 found is not here; but letters carry 3 to 5 section-local meanings each (`h` four, `k` four, `q` three, `g` four, `f` four, `\rho` four, `T`, `\theta`, `R`, `s`, `m` two or three each) and the double meaning inside one section stands in §3.1 (`h`, `x`), §3.3 (`E`, `D`, `C`) and §3.5 (`\rho`); problems with solutions = yes (lines 1999 to 2036) | **3** | `u` < 0.5, yes, yes | **PASS on 3**; N1 is a request, not a block |
| Reader surface | voice: no rhetoric, no invented motive in the prose I searched (section 2.1); the notes carry internal names (B6) | n/a | brief hard rules | **FAIL** only by B6 |

Blocking defects: **6** (B1 to B6). Non-blocking items: 10 (N1 to N10).
The chapter does not pass: E 3 (B1 to B5 are needed for 4) and the reader surface (B6). All six are local text edits. I give the replacement text for B1 to B5, and the replacement rule with exact strings for B6.
After B1 to B6 I expect E 4, T 3, L 3 to 4, W 4, O 3.

## 2. Axis E and the checks

### 2.1 What works (checked, not assumed)

- Every claim in my sample has a note with source, page, type letter D, R or H and label IMG or OCR. OCR-only quotes are marked "OCR; page image not seen" in the body (Robison p. xviii, p. lxxi, p. lxxiv notes; Thomson p. 47; Playfair p. 509; Watt's letter of 1814; Black's letter of 15 February 1783; "not less than 850").
- Accounts that differ are given on both sides and none is chosen: Black's move to Edinburgh (17 April 1766 Ferguson p. 110; 1 November 1766 Thomson p. 160; "summer of 1766" Playfair p. 509), his move to Edinburgh to study ("1750, or 1751" Robison p. xxiv; "the beginning of 1752" Thomson p. 47), the year of the magnesia volume (1755 Thomson p. 51; title page 1756), the Plummer letters (Black's "absolutely resolved to refuse"; the pamphlet's "candidate"; Cullen's "hopes of that kind are over"), Watt's account B against Black's Lectures p. 184 and Robison p. viii (line 1357 to 1412), the steam values (N3 table, 13 rows), the ice values (10 values in one table at (3.218)).
- Honest "no tie found" statements are present and exact: Bernoulli with Fahrenheit and Boerhaave (line 570), Cullen's Art. VII does not name Black (line 1126), "No document of this chapter makes any of the three" (line 1827), Black with the Enquiry's author, Cavendish and Wilcke (item 21).
- No invented motive, thought or dialogue in the prose. The hits of my word search for wished, wanted, hoped, intended and decided are all inside quotations or attributed ("a recollection written in 1724", line 418; "Black wrote that he intended to publish", line 1247, a document of 15 March 1780).
- Voice search of the prose outside quotes: remarkable, striking, famous, clearly, importantly, simply, huge, dramatic, fate, tragic, sadly, brilliant, obviously, notably, crucial, pioneer, revolutionary, unfortunately and 20 more found nothing outside quotation marks. The hits "ingenious" (10 places), "great discovery" (line 1639, Watt's letter), "clearly" (line 1671, in Black's quoted words "to assert clearly and fully"), "remarkable" (line 1249, Black's words) and "unfortunately" (line 1410, Watt's words) are quotations.
- The start picks up chapter 2: `ch02/chapter02.md:2364` ends "Chapter 3 gives the measure of heat that the volume of steam needs. Chapter 4 takes up this question with Watt"; line 18 of chapter 3 quotes it exactly, gives the three printed values 13 365, 14 000 and 4000 and the value 2669.4 on Beighton's data (2.185), and quotes the two promises "latent heat, proved in chapter 3" (`ch02/chapter02.md:821` and `:833`). The end hands on (line 1827): chapter 4 with Watt and the letters of 9 March 1780 and 15 February 1783; chapter 5 with "fixed air" and the balance; chapter 7 with capacity and Cavendish's footnote; and the paragraph says "are the design of this book. No document of this chapter makes any of the three."
- The "Not found" list is long (30 items), places each item in a section, and is mostly exact. Items 1 to 4, 6 to 26, 28 to 30 agree with the text where I compared them. Items 5 and 27 are false (B2, B5).

### 2.2 Spot-check of notes and quotes (word for word)

| # | Place in chapter | Quote or claim | Record | Result |
|---|---|---|---|---|
| 1 | 1130, note 36-4 | John Black to Cullen from "Blamont", 9 Dec 1751, "your pupil, my son Joseph" | Thomson p. 48, LIVES row 613 | agrees |
| 2 | 1130 | Black to Cullen: "I received your packet of chemistry, which rejoiced me extremely. A new experiment gives me new life ..." | Thomson p. 49, page image | agrees word for word; undated, placed before summer 1754 "on that order only" is stated |
| 3 | 1130 | Thomson on Cullen: "seems to have been careful to avoid entering on any field of inquiry in which he anticipated that his pupil might reap distinction" | p. 49, image | agrees |
| 4 | 1130 | letter of 3 Jan 1754, the chalk and vitriolic acid candle experiment | Thomson p. 50, record | agrees |
| 5 | 1130 | Black to Cullen 18 June 1754: "If the experiments are worth any thing they will be stolen by others" | Thomson pp. 50 to 51; LIVES row 617 | agrees |
| 6 | 1132, note 36-9 | "Tuesday Night": "Dr Plummer was lately seized with an apoplexy, which has terminated in a hemiplegia and total loss of speech; so, if you have not abjured Edinburgh, now is your time" | Thomson p. 87, image | agrees word for word |
| 7 | 1132 | "Saturday Night": "You have been misinformed with respect to Dr Plummer. He is not dead, but in the state I told you." "about ten days after" | p. 87, image | agrees word for word; both letters carry no year, as the text says |
| 8 | 1132 | "I have reason to suspect that I am not excluded the possibility of an offer; but I assure you, Doctor, I am absolutely resolved to refuse it, if there is any hopes of its being of any advantage to you" | p. 87, image | agrees |
| 9 | 1132, note 36-12 | "Dr Black was nominated by the Crown to succeed Dr Cullen" (p. 71) | page image | the words agree; the sentence has no year (B3) |
| 10 | 1130, 1132 | Cullen to Black 21 Nov 1755, "Dear Jo ..."; Black 22 Nov 1755; 19 Nov 1755 election | Thomson pp. 91 to 93; LIVES row 653 | agrees (record) |
| 11 | 1134 | Robison p. xxviii "appointed professor of anatomy and lecturer on chemistry in the University of Glasgow, in 1756"; p. lxxii note on the failed house; p. lxxiv death, "having the cup in his hand" | LIVES rows 620, 631, 638 | agrees |
| 12 | 1128 | Robison "born in France, on the banks of the Garonne, in the year 1728"; Montesquieu's French sentence | LIVES rows 605, 608 | agrees |
| 13 | 1247, 1825 | Black to Watt 15 Mar 1780: "my present intention is to publish myself next summer, if my health allows me"; the nine witnesses | `EVIDENCE.md` 16016 to 16019 (Muirhead 1854 vol. 2 pp. 118 to 120, IMG) | agrees; the 9 names are Fitzmaurice, Menish, Farquhar, Irvine, Pat. Wilson, Desnitzky, Tretiakoff, Crell, Gahn |
| 14 | 1639 | Watt to Black 9 Mar 1780: "rob you of the honour of the greatest discovery this age has produced" | `EVIDENCE.md` 16028 (IMG; date from the OCR) | agrees |
| 15 | 1357, 1410, 1412 | Robison p. viii: "I became Dr. Black's scholar"; "He had already heard two courses of the Professor's lectures"; "recommended me to the University of Glasgow as his successor in the chemical lectureship"; "I became Dr. Black's colleague in 1774" | Robison p. viii, image | the first, third and fourth agree; the second is in the text only as "not located" (B5) |
| 16 | 1448 | Enquiry 1770 preface: "is not his property; being the invention of the ingenious Dr. Black, professor of Chemistry at Edinburgh—a man whose modesty is even superior to his merit!" | `EVIDENCE.md` 16038 | agrees; no tie claimed, "judgement in print" |
| 17 | 1825, 2054 | Enquiry pp. 42 to 43, "upwards of 140"; 23 half-hours; 161 not printed | `EVIDENCE.md` 16047 to 16048 | agrees |
| 18 | 1250 | Wilcke 1776 p. 93 (snow, German); the rule "$\frac{m c + M C}{m+M}$" | `EVIDENCE.md` 16058 to 16060 | agrees |
| 19 | 1821 to 1823 | Cavendish footnote 1783: "I am informed, that Dr. BLACK ..."; "Dr. BLACK, as I have been informed, makes the cold produced by the thawing of snow 140°; Mr. WILKE, 130°" | `EVIDENCE.md` 18196 (IMG) | agrees; shown as a report and not a tie |
| 20 | head, 1968 | Thorpe p. 326 "in or before 1764"; "about 1765" refused | `EVIDENCE.md` 18008 to 18009 | agrees |
| 21 | 556 | Boerhaave "in ratione 20 ad 1" (p. 270); Fahrenheit 13.575 | 20/13.575 = 1.473 | arithmetic agrees; the consequence line reverses it (B1) |
| 22 | 558 | "Experimenta modo memorata instituit mihi Celebris Fahrenheitius" (p. 270) and the Rogavi passage (Leipzig, OCR only) | LEDGER T-FB1 | agrees; OCR mark present |
| 23 | 18 | quotes of chapter 2 | `ch02/chapter02.md:821, :833, :2364` | agrees |
| 24 | 1671 | Black Lectures p. 184 "by suggesting to my friend Mr. Watt of Birmingham, then of Glasgow, his improvements on this powerful engine" | LEDGER T-W4 | the quote is right; the paraphrase before it is not (B4) |
| 25 | 1410 | Watt 1814: "I never did, nor could, consider my improvements as originating in those communications" | LEDGER T-W4 (OCR) | agrees; label OCR in note 310-7, IMG in the text (N2) |
| 26 | 1671 | Black 15 Feb 1783: "to assert clearly and fully your sole right to the honour of the improvements of the Steam-Engine" | LEDGER T-W5 (OCR) | agrees |
| 27 | 1671 | Robison p. lxxi "they kept up a close and philosophical correspondence" | LEDGER T-W7 (OCR) | agrees |
| 28 | 1675, 2310 | Black Lectures p. 137 "The late ingenious Dr. Irvin, who was my pupil at Glasgow, and afterwards my successor in the chemical chair" | LEDGER T-I2 | agrees |
| 29 | 1703, 2396 | Robison note p. 507 "Dr. Irvine's ingenious method of discovering the temperature of absolute privation" | record | agrees |
| 30 | 1134 | Ferguson p. 110 "17th of April 1766"; Thomson p. 160 "1st November 1766"; Playfair p. 509 | LIVES row 630 | agrees |
| 31 | 1130 | thesis "Ad diem 11 Junii", dedication to Cullen not counted as a tie | LIVES row 616 | agrees; weekday arithmetic (11 June 1754 a Tuesday) stands in the code comment |
| 32 | 1128 | Ferguson p. 103, "William Cullen, M.D. then Professor of Medicine at Glasgow" | LIVES row 611 | agrees |
| 33 | 1130 | Robison p. xxii "his assistant in all his operations" (OCR) | LIVES row 611 | agrees; OCR mark present |
| 34 | 18 | "(2.185)" for 2669.4 | `ch02` | agrees |
| 35 | 109 | Martine 1740 p. 227 footnote "Phil. Trans. No. 270. p. 824", 39 years after 1701 | `EVIDENCE.md` Part 8, LEDGER L-M3-2 | agrees (1740 − 1701 = 39) |
| 36 | 2054 | Martine thawing snow "near 14 degrees lower than what had hitherto been reckoned" | record | agrees |

Disagreements on the images that are not in B1 to B6: Thomson's "Tuesday Night" and "Saturday Night" are the page's headings, and the chapter keeps both (no defect). The long-s forms of Robison's preface p. viii ("courfes", "mafter", "Profeffor's") are printed as modern s in all quotations; this is a normalisation that the note should state once (N9).

## 3. Blocking defects

### B1. Axis E. The direction of the 47.3 per cent comparison is reversed

Line 562 (Consequence of 3.2). Line 556 says correctly that Boerhaave's 20 is 47.3 per cent above Fahrenheit's 13.575 (20/13.575 = 1.473). Line 562 says the opposite, that Fahrenheit's 13.575 "exceeds by 47.3 per cent" Boerhaave's ratio. Replace this sentence of line 562:

> The weight of mercury, 13.575 (3.22), is Fahrenheit's, to $\pm0.0005$ by the last digit, and exceeds by 47.3 per cent the weight ratio that Boerhaave prints beside it.

with:

> The weight of mercury, 13.575 (3.22), is Fahrenheit's, to $\pm0.0005$ by the last digit; the weight ratio 20 that Boerhaave prints beside it is 47.3 per cent above 13.575 (3.25), and 13.575 is 32.1 per cent below 20 <!-- code: code/ch03/ep32_numbers.py §E -->.

(The 32.1 per cent is 1 − 13.575/20 = 0.321; the author of the script must add it to `ep32_numbers.py §E` so that the comment is true.)

### B2. Axis E and rule "absences stated". "Not found" item 5 contradicts §3.1

Line 1972 says "an earlier naming than the *Opuscula* of 1744 is not found". Line 109 states that Martine's *Essays Medical and Philosophical* of 1740 (p. 227) is the first document found that names Newton as the author, and note 34-6 (line 2158) says "The Opuscula of 1744 are later". So an earlier naming is found, and it is Martine's. Replace item 5 of line 1972:

> 5. A document before 1740 that names Newton as the author of the paper of 1701; an earlier naming than the *Opuscula* of 1744 is not found. Amontons's memoir of 1703, the *Histoire* of 1703 and Martine were searched (§3.1).

with:

> 5. A document before 1740 that names Newton as the author of the paper of 1701. The earliest naming that the record holds is Martine, *Essays Medical and Philosophical* (London, 1740), Essay IV, p. 227 (type D, label IMG), 39 years after the paper; the *Opuscula* of 1744 are later. Amontons's memoir of 1703 and the *Histoire* of 1703 were searched and no naming was found in them (§3.1).

Also line 109 ends "Amontons's memoir of 1703, the *Histoire* of 1703 and Martine were searched": replace "and Martine were searched" with "were searched and no naming was found in them" (N8 explains why).

### B3. Axis E. An undated sentence of Thomson is used to date a succession in 1756

Line 1237. Line 1132 says correctly that the sentence "Dr Black was nominated by the Crown to succeed Dr Cullen" (Thomson p. 71) "has no date". Line 1237 then places it in 1756 with the clause "In 1756 Black went to Glasgow in the place of Cullen: ..." The year 1756 is Robison's (p. xxviii: anatomy and the chemistry lectureship), and the record row for the later move to the Institutes of Medicine ("after 1756", `LIVES.md` row 621) has no year. Replace this sentence and the one after it in line 1237:

> In 1756 Black went to Glasgow in the place of Cullen: "Dr Black was nominated by the Crown to succeed Dr Cullen" (Thomson, p. 71; Robison, p. xxviii gives "appointed professor of anatomy and lecturer on chemistry in the University of Glasgow, in 1756"). Thomson also says (p. 89) that Cullen had recommended Black to the Duke of Argyll as his successor at Glasgow.

with:

> Robison dates Black's appointment at Glasgow to 1756: "appointed professor of anatomy and lecturer on chemistry in the University of Glasgow, in 1756" (p. xxviii, type R, page image). Thomson writes, without a year, that "Dr Black was nominated by the Crown to succeed Dr Cullen" (p. 71, type R, page image; the page is about the year 1751 and the sentence looks back to the later succession), so the year 1756 is Robison's and not Thomson's. Thomson also says (p. 89) that Cullen had recommended Black to the Duke of Argyll "as a fit person to succeed himself as lecturer on Chemistry in the University of Glasgow".

### B4. Axis E. A paraphrase reverses whose improvements Black means

Line 1671. The chapter says Black's text "says that he suggested his improvements of the engine to Watt". Black's words are "by suggesting to my friend Mr. Watt of Birmingham, then of Glasgow, his improvements on this powerful engine" (Lectures p. 184, LEDGER T-W4). The "his" is Watt's. The paraphrase makes the improvements Black's, and Watt's reply of 1814 answers the other reading. Replace the first sentence after the bold label:

> Black's text in the Lectures (p. 184, IMG, type R; quoted in §3.8) says that he suggested his improvements of the engine to Watt.

with:

> Black's text in the Lectures (p. 184, IMG, type R; quoted in §3.8) says that he gave Watt the improvements that Watt made, by suggesting them: "by suggesting to my friend Mr. Watt of Birmingham, then of Glasgow, his improvements on this powerful engine". The word "his" is Watt's.

### B5. Axis E. A false statement of absence in the text and in "Not found" item 27

Line 1412 says "this book did not locate that sentence in Robison's text (it is quoted by Watt as at 'p. 8 of the Preface')". The sentence is in Robison's preface at p. viii, which I opened (archive.org `b22014366_0003`, leaf 14, IMG): "He had already heard two courses of the Professor's lectures, and was completely master of the subject." The record already has it (`LEDGER.md` T-W1, `EVIDENCE.md` L-V3-27 note). Watt's "p. 8" is p. viii. Replace in line 1412:

> Watt says also that Robison asserted that Watt had attended two courses of the lectures; this book did not locate that sentence in Robison's text (it is quoted by Watt as at "p. 8 of the Preface"), and records only Watt's denial.[^38-9]

with:

> Watt says also that Robison asserted that Watt had attended two courses of the lectures. The sentence is in Robison's preface, p. viii (the page that Watt cites as "p. 8 of the Preface"; type R; page image seen), where Robison writes of Watt: "He had already heard two courses of the Professor's lectures, and was completely master of the subject." Watt's denial is above. The two accounts are given and this book does not choose between them.[^38-9]

Then replace item 27 of line 1994:

> 27. A friendship of 1763 between Black and Watt, a loan of money from Black to Watt and the sentence of Robison's preface that Watt attended two courses (Watt's "p. 8 of the Preface"): not located (§3.8).

with:

> 27. A friendship of 1763 between Black and Watt, and a loan of money from Black to Watt: not in the record (§3.8). The sentence of Robison's preface that Watt had heard two courses is at p. viii (§3.8).

Also add to note 38-9 (line 2320): "Robison, preface p. viii, leaf 14 of `b22014366_0003` (IMG)."

### B6. Reader surface. Internal names in the notes and two in the body

Brief hard rule: no file names or working terms of the writing process (REPORT, frame, ledger, plan, main agent, step numbers) in the book. Case-sensitive counts, in lines of `chapter03.md`: "EVIDENCE.md" 33 lines (all in notes 2048 to 2388), "REPORT 8.x" 29, "ledger" or "Ledger" 34 (the ids "3:L-N3-4", "3:L-M3-8", "ledger: no row" and so on), "LEDGER" 1 (2342), "LIVES.md" 8, "CH03-PLAN" 5 (2146, 2332, 2374, 2382, 2388), "flag F1, F4, F8, F9" 4, "read in step 8" and "step 5/6/8" about 18, "the frame of this chapter" 5 (2278, 2312, 2318, 2320, 2374), "the plan wrote" 1 (2202), "the writer of this episode" 3 (2072, 2076, 2082). In the body: line 1134 "four marks", line 1771 "the methods of the Brief".

Replacement rule for every note line (the sentence is deleted, or replaced as shown; type and label stay):

| Delete or replace | With |
|---|---|
| "(EVIDENCE.md, REPORT 8.2, Fahrenheit (b))" and the like | the real source, for example "(the record of pp. 78 to 84 read on the page images)", or delete |
| "ledger 3:L-N3-4", "3:L-M3-8", "Ledger: no row (...)" | delete; keep "Type D; label IMG" |
| "flag F1 of REPORT 8.3", "(REPORT 8.3 flag F4)" | the finding in words, for example "an earlier transcription of this book gave 2 Dec. 1731; the page has 25. Decembr. 1731. st. vet." |
| "read in step 8", "Step 6 search", "the count in step 5" (line 1701 is a mathematical "step 5" of 3.10, keep it) | "read on the page image for this book" or "searched for this book" |
| "the frame of this chapter listed these pages as OCR only" | "these pages were first read as OCR text and then on the page image" |
| "the plan wrote" (line 2202) | "an earlier transcription of this book gave" |
| "the writer of this episode" | "this book" |
| "CH03-PLAN §4", "LIVES.md (RIC 69, IMG)" | delete, or name only the document (for example "Richmann p. 69, IMG") |

Full replacement for the three sentences that I read in full:

- Line 2202, replace "the plan wrote "90 4/25(?)"" with "an earlier transcription of this book gave "90 4/25(?)", and the page image shows no query mark".
- Line 2278, replace "(IMG; read in step 8; the frame of this chapter listed these pages as OCR only). Type R. Ledger: no row (new in step 8; the plan of the first experiment" with "(IMG; these pages were first read as OCR text and then on the page image). Type R. (The plan of the first experiment" and close the bracket where the old sentence ends; the old "ledger" clause is deleted.
- Line 2312, replace "it corrects the reading of (3.174) in the frame of this chapter" with "it corrects an earlier reading of (3.174)".

Body:

- Line 1134, replace the last sentence:

> Of the four marks of a life, the whole life is above, the setback is the loss of 1766 and the Plummer affair of 1755, the change is the move from Edinburgh to Glasgow in 1756 and back in 1766, and the stakes are in the letter of 18 June 1754.

with:

> Four things stand out in this life. The life as a whole is above. A setback is the loss of savings about 1766, and another is the Plummer affair of 1755. A change is the move from Edinburgh to Glasgow in 1756 and back to Edinburgh in 1766. What was at stake for him is in his letter of 18 June 1754: "If the experiments are worth any thing they will be stolen by others".

- Line 1771, replace "can be stated by the methods of the Brief" with "can be stated by the methods listed in N4".

## 4. Joins between the episodes

I checked the joins at the lines below. A join is carried by a person or a dated document, or the text says "two dates only".

| Join | Line | Carried by | Result |
|---|---|---|---|
| 3.1 to 3.2 | 408 to 410 | Newton's cooling rule and Taylor's mixing (Taylor 1723, Fahrenheit 1724); consequence names the next object | reads as one story; no invented contact |
| 3.3 to 3.4 | 822 | "two dates only" in words | pass |
| 3.4 to 3.5 | 907 | "two dates only" in words | pass |
| 3.5 to 3.6 | 913, 1126 | Cullen's Art. VII and Black's Art. VIII are adjacent in vol. 2 of the Essays (pp. 156 to 157); "the join between the two articles is adjacency, not contact" | pass; the strongest join of the chapter, an exact page |
| 3.6 to 3.7 | 1237 | letters of 21 and 22 Nov 1755 and the chair | pass after B3 |
| 3.7 to 3.8 | 1247 to 1251 | Black's doctrine of 1757 to 1764 and the first steam measurement 9 Oct 1764 with Irvine | pass |
| 3.8 to 3.9 | 1357, 1408 to 1412, 1448 | Watt and Black accounts A and B; "two dates only" at the Enquiry (line 1448) | pass after B5 |
| 3.9 to 3.10 | 1612 to 1648 | the letters of 9 and 15 March 1780 | pass |
| chapter 2 to 3.1 | 18 | the quotation of the last paragraph | pass (section 2.1) |
| 3.10 to chapters 4, 5, 7 | 1827 | Watt's letters of 1780 and 1783; Black's paper of 1756; Irvine's text | pass; stated as "the design of this book" |

## 5. Non-blocking items

- **N1 (O).** Each of the letters `h`, `k`, `q`, `g`, `f`, `\rho`, `T`, `\theta`, `R`, `s` has 3 to 5 meanings in N6, one per section, and two meanings inside one section in §3.1 (`h`, `x`), §3.3 (`E` as a point and as the energy constant; `D`, `C`) and §3.5 (`\rho`). The rule in N1 now says so, so the text no longer contradicts itself (ch02 B4 did). A strict reading of "one symbol one meaning" in `BOOK-DESIGN.md` Part 2 would still ask for renames. I score O 3 and leave the decision on renames to the chief editor.
- **N2 (E).** Watt's letter of May 1814: lines 1410 and 1671 mark the quotations "IMG" for Black's p. 184 and "OCR; page image not seen" for Watt's letter, but note 38-9 (line 2320) and note 310-7 (line 2390) differ in how they label the passage. Mark every quote of Watt's letter of 1814 "OCR; page image not seen", as note 310-7 does.
- **N3 (voice).** Line 570: "as Boerhaave's was a use of his glasses". "Glasses" is not defined here and no quotation in this sentence supports it. Replace with "as Boerhaave's was a use of Fahrenheit's experiments, made at his request (3.2)".
- **N4 (E).** Line 1128: "Black was 25 or 26 years old when his thesis was printed in 1754, since no day of birth is printed and 1754 − 1728 = 26". The age is 25 or 26 because the day of birth is not printed; the subtraction gives only the upper value. Replace with "Black was 25 or 26 years old in 1754, because no day of birth is printed (1754 − 1728 = 26 is the upper value)".
- **N5 (E).** Lines 1130 and 1132 give Thomson's p. 89 and p. 91 in two forms ("read on the page image" in one, plain in another); mark p. 89 and p. 92 the same way as p. 91, or say "OCR".
- **N6 (reader).** Line 11 "Brief:" is a category word of the book's design ("Brief persons"). Replace with "Persons named briefly:".
- **N7 (E).** "Not found" item 16 says "the year of the two letters of Thomson's p. 87" is not found, while line 1132 places them in 1755 by what follows on pp. 87 to 93. State the same in both: "the year of the two letters is not printed; the order of pp. 87 to 93 places them in 1755".
- **N8 (E).** Line 109 and item 5 list "Martine" among the documents searched for a naming before 1740. Martine's *Essays* of 1740 is the document that names Newton. If an earlier work of Martine was searched, give its title and year; if not, delete the name (B2 replacement deletes it).
- **N9 (E).** Robison's long-s forms are printed as modern s in every quotation. State this once in N1 or in the head: "Quotations of Robison (1803) are in modern s".
- **N10 (E).** Line 1237 and line 1134: the move to Glasgow is dated 1756 in the text, while `LIVES.md` row 621 puts the exchange to the Institutes of Medicine "after 1756". Add one sentence to line 1134: "The year of the exchange of the chair of anatomy for that of the Institutes of Medicine is not printed in the pages read."

## 6. What I did not do

- I did not read the derivations, the figures (15 drawn figures, 68 public-domain images), the HTML, the problems and solutions, or the figure captions. I did not score axes P and S.
- I did not read the Situation and Consequence blocks of 3.3, 3.4 and 3.5 in full, and I read only parts of 3.1, 3.2 and 3.9; the claims in those episodes about Bernoulli, Martine, Krafft and Richmann were checked in `EVIDENCE.md` only where listed in section 2.2.
- I opened 4 page images myself (Thomson pp. 49, 71, 87; Robison p. viii). The other 32 checks are against `EVIDENCE.md`, `LEDGER.md`, `LIVES.md`, which name IMG or OCR for each quote.
- I did not verify the weekday and date arithmetic that sits in `code/ch03/*.py` and I did not run the scripts.
- The axis T count `a` = 0.67 and the W count `d` are my counts on the lists above, not a complete count of all tie events of all 16 persons of the head.
- The Bash tool was not available in this run (the shell start-up used almost all of the command length that Windows allows). I used Read, Grep and PowerShell.

## 7. Report (under 250 words)

Review B of chapter 3, `ch03/REVIEW-B.md`. Verdict: FAIL.

Scores: E 3, T 3, L 3 (Black 4), W 4, O 3. Reader surface fails by voice only.

Blocking defects: 6. B1: the 47.3 per cent comparison is reversed (line 562). B2: "Not found" item 5 is false, because Martine 1740 is the earliest naming (line 1972). B3: an undated sentence of Thomson dates the succession to 1756 (line 1237). B4: a paraphrase of Black's Lectures p. 184 reverses whose improvements are meant (line 1671). B5: the text and "Not found" item 27 say Robison's sentence on Watt's "two courses" was not located; it is at p. viii (lines 1412, 1994). B6: internal names (EVIDENCE.md, REPORT 8.x, ledger ids, step, frame, plan) in about 90 note lines, and "four marks" and "the Brief" in the body.

Non-blocking items: 10 (N1 to N10).

What works: about 36 notes and quotes checked, no quote changes the sense; conflicts are shown with sources and none chosen; "no tie" is stated where none exists; Black has all four marks; the joins are carried by documents or "two dates only"; the start quotes chapter 2 exactly; the hand-on to chapters 4, 5, 7 is marked as design.

Replacement text is written out for B1 to B5; B6 has an exact replacement table. After B1 to B6 I expect E 4.
