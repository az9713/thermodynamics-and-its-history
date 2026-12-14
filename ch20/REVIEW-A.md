# Chapter 20, Stage V reviewer V-A: axis P (proof completeness) and the numbers

Reviewer: V-A. File reviewed: `ch20/chapter20.md` (sections 20.1 to 20.9, the notation blocks N1 to N6, Not found, Problems 20.1 to 20.9, Solutions, notes 200-1 to 209-36; about 103,500 words, 206 notes, 13 figures). Date of review: 2026-12-14. Line numbers are the Read-tool line numbers of `chapter20.md` (blank lines count).

**Score on axis P: 4. Verdict: REVISE (four cheap blocking fixes, then PASS). Blocking defects: 4 (B1 to B4). Non-blocking items: 8 (N1 to N8).**

The score rests on the sample in section 8: r = 22/22 = 1.0 (no derived result in the sample is wrong) and g = 2/22 = 0.09 unnamed gaps per derived result. Every number I recomputed agrees with the text or with a flag that the text raises itself. B1 is a false statement about chapter 18. B2 and B3 are the two defects named in the task, and I confirm both. B4 is an image whose licence basis does not meet the book's rule. No blocking item changes a result of the chapter.

## 0. Method

1. I read chapter20.md in slices of at most 150 lines: head, 20.1 to 20.9 (lines 1 to 1311), the notation, Not found, Problems and Solutions (to line 1455), and the first note (line 1459). I read all Layer 2 proofs of 20.6 to 20.9 in full. For 20.1 to 20.5 I read the proofs of Herapath, Waterston, Krönig and the Clausius pressure; I did not re-read every note of the 206 (see section 9).
2. I ran the 14 scripts of `code/ch20/` that write nothing, with `python -X utf8 -I` from ROOT: all print PASS.
3. I recomputed with my own scripts in the scratch folder `~/AppData/Local/Temp/claude/s/021052466072/scratchpad/` (`wd.py`, `cnt.py`, `chk.py`, `g.py`, `n.py`, `ww.py`, `dec.py`), not in ROOT: a regex over the chapter for 228 "Weekday D Month YYYY" strings (0 wrong); more than 35 day counts (all agree); the numbers named in section 1.
4. I viewed page images one at a time (section 5). I started no server. I changed no file except this one. I did not commit.
5. I searched the chapter for working-file words (W1 to W4, ASSEMBLY, FIGURES.md, HANDOFF, REVIEW, agent, stage, TODO, TBD, subagent, wave, scratch, Claude, Codex, BRIEF, PIPELINE): 0 hits.

## 1. Results and proofs: verdicts

| Item | Where | My check | Verdict |
|---|---|---|---|
| Pressure of Clausius, steps (1) to (6a), the hemisphere integral, 1/3 | 20.6, (20.301) to (20.309), lines 802 to 866 | six premises P1 to P6 named; integral of cos^2 sin = 1/3; mean of squares 300, 400, 500 gives 408.25 | agrees |
| Krönig's arrangement against (5) | (20.310), line 870 | (n/3)(u/2h)(2mu) = nmu^2/(3h); with impulse mu one half; Krönig's last line 3 times (6) | agrees |
| Temperature, (20.311) | line 874 | 3/2 pv = nmu^2/2; the constant 3/2 times the first; 273.15 against 273 gives 1.00027 | agrees |
| (7), dimension check | (20.312), line 880 | (m/t^2)(kg/m^2)(m^3)/kg = m^2/t^2 | agrees |
| Constant 235130 | (20.314), line 888 | 3 x 9.80896 x 10333 = 304,067.95; x 0.7733 = 235,135.75; with 1/1.293187 = 235,130.69; roots 484.902, 484.908, 484.903 | agrees; flag stands |
| Speeds 461, 492, 1844 | (20.315), line 897 | 485/sqrt(1.1056) = 461.26; 485/sqrt(0.9713) = 492.11; 485/sqrt(0.0692) = 1843.69; exact constant 461.16, 492.01, 1843.32; density window 0.069139 to 0.069215 | agrees |
| Modern table, Joule 1845.56 | (20.318), (20.319), lines 914 to 916 | sqrt(3RT/M): 1838.37, 493.16, 461.44; 6055 x 0.3048 = 1845.56; ratio 1.00085 | agrees |
| Combining volumes, 3:2, k atoms | (20.366), lines 968 to 972 | 1:1 gives 1; 1:2 gives 3N/2N; only k = 2 gives 3:2 | agrees |
| Equal numbers if and only if equal vis viva | (20.367), line 978 | n1 e1 = n2 e2 from pv = (2/3) n e; both divisions | agrees; proves equivalence only, says so |
| (9), (10), (11), (12), (13) | (20.368) to (20.371), lines 984 to 1011 | integration with P2; dv = (v/T) dT; H = c pv/(c'-c); K/H = (3/2)(c'/c - 1); gamma' - gamma = Ap/T | agrees |
| K/H = 0.6315 and the table | (20.372), (20.373), lines 1015 to 1030 | (3/2)(0.421) = 0.6315; 0.5238, 0.5310, 0.5622, 0.6150, 0.6381, 0.7500, 1.0000; 0.0165/0.615 = 2.7 per cent; 5/3 - 1.421 = 0.2457 | agrees |
| Smell in a room as a number | (20.429), line 1106 | 461/5 = 92.2 crossings; 25/(461 x 120) = 4.52e-4 m; 25/(1844 x 120) = 1.13e-4 m; mean of a unit-vector component 0 | agrees |
| Heat waves | (20.430), line 1112 | cos(theta) even on [0,1], frequencies even on [0, u/(2h)] | agrees |
| K/H with a constant C | (20.432), line 1122 | (3/2)(c'/c - 1)/(1+x); 0.6315/1.1 = 0.5741; 0.6315/0.9 = 0.7017 | agrees |
| Layer-product law and e^(-alpha x) | (20.487), line 1197 | W' = W W'(0), (W e^(alpha x))' = 0; P2 stated as this book's premise | agrees |
| alpha = pi rho^2/lambda^3 | (20.489), line 1207 | cylinder of radius rho; second-order overlap term named | agrees |
| Mean path (6) and 3/4 | (20.490), (20.492), lines 1213 and 1223 | by parts gives 1/alpha; r = 2u sin(phi/2); mean r = (4/3)u; the cos-variable form 4/3 | agrees |
| Example: 16.1199, 1333.33, 82.71, 62.035; 1/975 and 1/999 | (20.494), (20.495), lines 1233 to 1244 | (4000 pi/3)^(1/3) = 16.1199; 61 needs 1/975 (lambda/rho = 15.985); 62 needs 1/999 (16.116) | agrees |
| e^-1, 1 - e^-1, e^-10, 22,026 | (20.497), line 1252 | 0.36788, 0.63212, 4.54e-5; 63.2, 86.5, 95.0 per cent | agrees |
| Smell and the law (5) | (20.498), line 1254 | mean x^2 = 2 l^2; l = 25/110,640 = 2.26e-4 m; lambda <= 3.64e-6 and 7.29e-6 m | agrees |
| Dates 20.8 and 20.9 | (20.422), (20.502), Problems 20.8, 20.9 | 260, 31, 132, 159, 194, 167, 326, 357, 35, 404, 2445, 155, 190, 33 days; weekdays of 12 Mar 1858 (Friday), 14 Aug 1858 (Saturday), 16 Sep 1858 (Thursday) | agrees |
| N5 numbering | line 1355 | 21 out-of-order numbers listed, 21 counted; block 20.9 uses 29 of 60 | agrees |

## 2. Known items from the task

| Item | Where | Status |
|---|---|---|
| (a) eight captions say the file "was not looked at again after it was downloaded" | lines 94, 204, 314, 484, 521, 667, 1074, 1168 | confirmed: **B3** |
| (b) the key of Fortschritte XII lists "Professor Dr. Helmholtz in Heidelberg. (Hm.)", the text says not found | lines 766, 796, 1408, note 205-18 at line 1635 | confirmed: **B2** |

## 3. Measured findings (numbers called printed, read on the page image)

| Printed number or sentence | Page | Read on the image |
|---|---|---|
| 9,80896; 10333; 0,7733; 235130; "Gefrierpunktes zu 273 Grad annehmen"; (7) | Annalen 100, p. 376 | agrees, letter by letter in the quotations checked |
| u = 485 sqrt(T/(273 rho)); 461, 492, 1844; "mittleren Geschwindigkeiten"; 19; (9) | p. 377 | agrees |
| 1,421; 0,6315 | p. 380 | agrees (read earlier in this review) |
| 61 lambda in (10); 16,12; 1333; 1000 : 1 | Annalen 105, p. 250 | agrees |
| 62 lambda; 83 lambda; "Regnault ... permanenten Gasen"; "Molecule ... ausserordentlich klein" | p. 251 | agrees; the flag 61 or 62 is real, each reading on its own page |

## 4. Scripts

14 scripts run, 14 PASS. The scripts check arithmetic and that the numbers stand in the text. They do not check premises, labels or relations. Section 1 covers what they cannot.

## 5. Page images compared

| Page | Leaf | What I compared | Result |
|---|---|---|---|
| Annalen 100, pp. 354, 357, 380 | 1, 4, 27 | quotations of (20.361), (20.362), (20.377) | agrees |
| Annalen 100, p. 372 | 19 | the sentences on the mean speed with the same vis viva as the real speeds, used in (20.309) and (20.316) | agrees in sense |
| Annalen 100, pp. 376, 377 | 23, 24 | section 3 above | agrees |
| Annalen 99, Krönig pp. 316 to 321 | 139, 140, 141, 144 | quotations of 20.5 | agrees; one fault, N3 |
| Annalen 105, pp. 250, 251 | 89, 90 | section 3 above | agrees |

## 6. Blocking defects

**B1. The join to chapter 18 is false.** Locations: head, line 16; section 20.1 Situation, line 76; (20.9), line 139. The text says that chapter 18 ends with its last dated act, the paper of Monday 24 April 1865. Chapter 18 spans 1851 to 1868, and its section 18.10 gives dated items to 22 Aug 1865, 15 Nov 1865 and 23 Sep 1867 ((18.541)). Chapter 19 line 16 says only "Chapter 18 ends with a paper of 24 April 1865", which is also loose, but the chapter 18 text controls this join.
Exact fix. At each of the three places replace the sentence "Chapter 18 ends with ... the paper of Monday 24 April 1865" by: "Chapter 18 reads the paper that Clausius read at Zürich on Monday 24 April 1865 as the main document of its last section, 18.10, and then gives dated items to 1868; section 19.10 bounds its own span by that day ((19.552))." Then the count of 2445 days in (20.502) stays a count to the date of the paper, not to the end of chapter 18; check that the sentence at (20.502) says "the date of the join given in section 20.1" and keep it.

**B2. The key of the Fortschritte XII is stated as not found, and it was found.** Locations: line 766 (20.255), line 796 (gap list), line 1408 (Not found, item 4), note 205-18 at line 1635. The key of volume XII ("Verzeichniss der Herren, welche für den vorliegenden Band Berichte geliefert haben", machine text of item `diefortschritte36gesegoog`) lists "Professor Dr. Helmholtz in Heidelberg. (Hm.)", as the task states and as ASSEMBLY.md section 7 records.
Exact fix. Line 766: replace "the key of the volume XII was not found. So the reading of "Hm." as Helmholtz is an inference of this book from the two keys (label H)" by "the key of the volume XII, "Verzeichniss der Herren, welche für den vorliegenden Band Berichte geliefert haben" (machine text, OCR only), lists "Professor Dr. Helmholtz in Heidelberg. (Hm.)". So the keys of the volumes VIII, XI and XII agree on "Hm." as Helmholtz (label H: the keys are printed lists of the yearbook, and the signature of this notice is machine text read as "lim.")". Line 796: replace "The key of the signatures of the *Fortschritte* XII was not found, so "Hm." as Helmholtz is an inference." by "The signature "Hm." of the notice is machine text; the keys of the volumes VIII, XI and XII read it as Helmholtz." Line 1408: delete "the key of the signatures of the *Fortschritte* XII, so that "Hm." as Helmholtz is an inference;" and add to Not found, item 5, "the signature of the notice on the page image". Note 205-18: replace "rests on the keys of the volumes VIII and XI" by "rests on the keys of the volumes VIII, XI and XII", and add the quoted line of the key of XII with its leaf.

**B3. Eight captions are stale.** Locations: figure captions at lines 94, 204, 314, 484, 521, 667, 1074, 1168. Each says that the file "was not looked at again after it was downloaded". All 13 files were viewed after download and each matches its caption.
Exact fix. In each of the eight captions replace "and the file was not looked at again after it was downloaded" by "and the file was viewed after it was downloaded and shows what this caption says". The word "stage" and a stage number must not enter the caption (working-file words). Where the phrase has another wording in a caption (line 484, the plates; line 314), apply the same replacement to that wording.

**B4. One portrait does not meet the licence rule of the book.** Location: Fig. 20.9, second image (`buijs-ballot-portrait-pre1923.jpg`), caption at line 1074; `ch20/img/MANIFEST.md` lines 3, 5 and 25. The rule (PIPELINE.md rule at line 40) allows public domain by age or by a public-domain mark. The maker of this portrait is unknown, so there is no age by death date, and the basis is the uploader's date tag "prior to 1 January 1923", which is a United States test. MANIFEST line 3 states "No file that is public domain in the US only", and line 25 contradicts it. The caption is honest about this, so the defect is a conflict with the rule and not a false statement.
Exact fix. Remove the portrait: in line 1073 delete the second `<img>` (the oval portrait), in line 1074 delete the sentence beginning "(2) An oval portrait ..." to the end of the caption and the "(1)" label, change "Fig. 20.9. (1) Head of p. 240" to "Fig. 20.9. Head of p. 240", delete the file `ch20/img/buijs-ballot-portrait-pre1923.jpg`, move its MANIFEST row (line 25) to "Rejected", and delete Doubt 2. If the user chooses to keep the portrait, he must approve an exception to the rule in writing, and MANIFEST line 3 must then say that one file is public domain in the US only. That choice is his, not the repair agent's.

## 7. Non-blocking items

**N1. Two notes have no "Type" letter.** Notes 207-15 (line for (20.374)) and 209-6 (line for (20.482)) give a relation between persons (Clausius to Dulong; Clausius to Buijs-Ballot) without the literal form "Type D", "Type R" or "Type H". Fix: add "Type D (a statement in print, one direction)" to 207-15 and "Type D (two printed papers and a letter reported on p. 240 of the first)" to 209-6.

**N2. "Type R" is used for this book's own counts.** Notes 209-35 and 209-36 write "Type R" for a count or an assignment of this book. R means a later recollection. Fix: replace by "RECOMPUTED (not a claim about the past)". Check notes 209-2, 209-23 and 209-28, which carry no body label.

**N3. A translation is longer than the German quoted.** (20.264), near line 754. The English has "Similar considerations can also be made with respect to several of the other laws developed", and the German quoted ends at "kleiner.". The page image of Krönig p. 321 has the sentence. Fix: append to the German of (20.264) "— Aehnliche Betrachtungen lassen sich auch in Bezug auf mehrere der übrigen entwickelten Gesetze anstellen." (the dash as printed).

**N4. A premise is credited to one page.** (20.10), line 153. P1 is credited to p. 367 and section 14; the image of p. 357 shows the same premise at its top. Fix: "(p. 356 to 357 and p. 367)".

**N5. Note 209-36 and the chapter 21 hand-on rest on a source with an internal conflict.** The source `.ignore/step6/ch21/ch21-sunto.md` is inconsistent on whether the Italian 1858 image was seen. The hand-on says "da Gay-Lussac a Clausius" and Friday 12 March 1858; both agree with that source and with CHAPTER-LIST.md. Fix: add to note 209-36 "the source of chapter 21 is itself unclear on whether the Italian page of 1858 was read on the image; the sentence is given as that source gives it".

**N6. Rule N1.4 does not describe the chapter.** Line 1319 says the chapter writes the comma when it quotes a German print and the point when it computes. In sections 20.5 to 20.9 the chapter writes the comma for computed numbers too (comma against point counts: 20.5 15/0, 20.6 122/11, 20.7 106/1, 20.8 32/0, 20.9 72/0), and in 20.2 to 20.4 mostly the point. Problems and Solutions use the point. Fix: replace rule 4 by "The decimal sign: in sections 20.5 to 20.9 and in N3 the comma, for printed and computed numbers; in sections 20.1 to 20.4, in Problems and in Solutions the point for computed numbers and for numbers of English prints; a German print is quoted with its comma."

**N7. Two portraits rest on weak bases.** The ETH card of Clausius (Fig. 20.2, caption near line 171): basis is the ETH-Bibliothek tag on Commons; the death date of the photographer was not read; the caption says so. The Herapath portrait (caption at line 277): a work dated 1815, provenance a Substack page, size 294 by 357 pixels; the caption says so. Both satisfy "PD by age or PD mark" only through a tag. Fix: add to each caption "The public-domain status rests on the tag of the holder (ETH-Bibliothek) / on the date of the work", and before print use read the photographer's death date (Schafgans) or replace the card.

**N8. MANIFEST.md says "not viewed" after the files were viewed.** Rows 13 to 19 and 20, and Doubt 4 (line 56). Fix: change "not viewed by this agent after download" to "viewed in the check of the figures; matches the caption" in each row and delete Doubt 4.

Open items that the chapter itself lists stay open and are not defects: the issue date 28 August 1858 of the yearbook, the Abhandlungen number and page, the page of "veranlassen", the year of printing of the report of Bonn, the paper of Hoppe, p. 358 and p. 365 of Clausius 1857.

## 8. Overall axis P

Sample of derived results, with r = right, g = number of gaps the text does not name:

| Result | r | g |
|---|---|---|
| Herapath proof (20.2) | 1 | 0 |
| Waterston factor 3gn against 6gn (20.3) | 1 | 0 |
| Krönig pressure (20.5) | 1 | 0 |
| Pressure (20.301) to (20.309) | 1 | 0 |
| (20.310) Krönig arrangement | 1 | 0 |
| (20.311) temperature | 1 | 0 |
| (20.312) to (20.315) speeds | 1 | 0 |
| (20.366) volumes 3:2 | 1 | 0 |
| (20.367) equal numbers | 1 | 0 |
| (20.368) to (20.371) heat, ratio | 1 | 0 |
| (20.372), (20.373) K/H table | 1 | 0 |
| (20.429) smell, random stretches | 1 | 0 |
| (20.430) heat waves | 1 | 0 |
| (20.432) constant C | 1 | 0 |
| (20.487) product law | 1 | 0 |
| (20.489) coefficient alpha | 1 | 0 |
| (20.490) mean path | 1 | 0 |
| (20.492) factor 3/4 | 1 | 0 |
| (20.494), (20.495) example, 61 or 62 | 1 | 0 |
| (20.497) e^-1 and e^-10 | 1 | 0 |
| (20.498) smell with the law (5) | 1 | 0 |
| (20.10) premise page and (20.264) translation (bookkeeping gaps, N3, N4) | 1 | 2 |

r = 22/22 = 1.0. g = 2/22 = 0.09. The two unnamed gaps are bookkeeping, not proof gaps. The proofs name their premises at each step, and the general claims are proved or stated as not proved: the factor 3/4 (stated in the print, proved by this book for equal speeds only, and said so), equal numbers (equivalence proved, each statement stated as an assumption), the constant ratio (stated as a premise, not a result). Relations between persons are printed exchanges or one-direction statements; I found no tie described from a citation alone, no "Briefe" claim beyond the print, and the D/R/H labels are present except N1 and N2. Joins to chapter 19 ((19.552), (19.554), the Waterston and Helmholtz sentence) are true; the join to chapter 21 is true to CHAPTER-LIST.md and to its source (N5); the join to chapter 18 is false (B1).

## 9. What I did not do

- I did not re-read every note of the 206 against its source; I sampled notes 200-1, 205-18, 207-15, 209-6, 209-35 and 209-36 and searched all notes for working-file words.
- I did not view page images of Herapath, Waterston, Joule 1848, Buijs-Ballot pp. 240 to 255, or the Fortschritte. For those I relied on the scripts and on my reading of the proofs.
- I did not check "Gastheilcheu" (a misprint that (20.435) says stands in the print of Clausius), the Karlsruhe report, the English prints or the book of 1889 to 1891 (machine text only in the chapter, and so here).
- I did not confirm the key of the Fortschritte XII on the machine text myself; B2 rests on the task statement and on ASSEMBLY.md section 7.
- I did not read the images' licences on their source pages; I checked them against MANIFEST.md and the rule.

## Report

Counts: blocking 4, non-blocking 8, score 4 on axis P, verdict REVISE. All 14 scripts PASS; 228 weekday strings and about 35 day counts agree; quotations on seven page images agree.
Blocking items:
- B1: chapter 18 does not end at 24 April 1865 (head line 16, line 76, (20.9) line 139); fix text in section 6.
- B2: the key of Fortschritte XII lists Helmholtz (Hm.); lines 766, 796, 1408, note 205-18.
- B3: eight captions (lines 94, 204, 314, 484, 521, 667, 1074, 1168) still say the file was not looked at again.
- B4: the Buijs-Ballot portrait (Fig. 20.9, MANIFEST line 25) rests on a date tag only and breaks the book's licence rule; remove it or get the user's written exception.
