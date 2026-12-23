# Review A of chapter 5: axis P (proofs, measured findings) and the numbers

Reviewer: independent model (Sonnet 5.5), working alone, no sub-agents. File reviewed: `ch05/chapter05.md`, 1025 long lines, 67,350 words (commit 082ecdb). Line numbers are lines of this file.
Rules applied: `PIPELINE.md` "Rules for every agent" and stage V; `ch05/BRIEF.md` hard rules; `ch05/ASSEMBLY.md` (10 resolutions, open doubts). Form: `ch04/REVIEW-A.md`.

Verdict: **FAIL on axis P and the numbers, 1 blocking defect (B1, one date style). 8 non-blocking items.** B1 is a repair of one sentence and three numbers. No conclusion of the chapter changes.

## 0. Method

- I read the chapter text from the head to Solution 5.8: the head (1-98), sections 5.1 to 5.7, N1 to N6, Not found, the 8 Problems and the 8 Solutions (to line 1518). I did not read the note definitions after line 1518 line by line. I searched them for the numbers that the text cites.
- I recomputed with my own Python (`recheck5.py` in the scratchpad) or by hand about 180 printed numbers (section 3). I recomputed the weekdays of 48 dates, 26 day counts and 9 ages with `datetime` and `dateutil`. For the rest I compared the text with the output of the saved scripts.
- I ran the scripts of `code/ch05/` that print and write nothing (section 4). I did not run `add_figures.py`, `add_links.py`, `break_wide.py`, `build_html.py`, `figures.py`, `render_check.py` or `ch05_copy_step6.py`, because they write. I ran `assemble.py` only with `--dry`: its code writes the chapter unless `--dry` is given (line 336), and `ASSEMBLY.md` forbids `--force`.
- I checked 15 record groups (20 rows) against EVIDENCE.md (Part 10, rows 5 to 40) and LEDGER.md (L-S5-3 to L-S5-14) (section 5). I opened no page image: none is on disk and I used no network. Every IMG label here is the chapter's own, so the claims that depend on an image rest on the writers' reports (the open doubt of ASSEMBLY.md).
- I wrote only this file. `git status` before and after the scripts showed the same untracked files. I did not touch `ch05/REVIEW-B.md`.

## 1. Results and proofs: verdicts

The list holds each group of results that I checked. "Correct" means: each printed number agrees with my recomputation (section 3), the derivation or the account of the measurement is in the text, and the status label is present. All 82 numbered results (5.1 to 5.219) carry a bracketed label (31 measured finding, 21 comparison by this book, 15 historical claim, 7 derivation inside the model, 3 definition, 2 model of the time, 1 reconstruction, 1 assumption, 1 open or not found; the rest are combined labels).

| Result | Line | Status label | Verdict | Evidence |
|---|---|---|---|---|
| Head, notation, Cavendish biography | 1-123 | [historical claim] | One date style, B1 | Ages from 10 October 1731: 25 y 6 m 2 d (12 Apr. 1757), 35 y 0 m 27 d (6 Nov. 1766) agree. The 24 Nov. 1749 row does not follow the chapter's own date rule (B1). |
| (5.1) to (5.12), bladder method | 151-232 | [derivation inside the model]; [measured finding] | Correct; N1 | $N = V/(V/d_a - \Delta_b)$: 5485.71 (800), 9194.37 (850); $N_c$ 6.857 and 10.817; ratio 1.676; mean of the four gains 40.9375, sd 0.4270, se/7 = 3.05 %; 800 × 15/14 = 857.14. |
| (5.13) to (5.21), loss of weight, mean of six | 240-323 | [measured finding] | Correct; N1, N2 | 254 × 356/10.75 = 8411.53 (printed with 90427: 8411.81); 8909.13; 9073.05 against the printed 8973; 8917.38; mean of six 8756.83, sd 316.16, se 129.07; with 9073 the mean is 8773.5; the bound 90424/10.875 to 90424/10.625 = 8314.9 to 8510.5. |
| (5.43) to (5.50), fixed air | 365-453 | [measured finding] | Correct | 48000/94 = 510.64; at 850, 530.56; $\chi$ = 127.25/311.5 = 0.4085; with the excess 1.909, 0.40902; 134/254 = 0.5276; 1661 × 0.533/407.5 = 2.1725 and 885/407.5 = 2.1718; pearl ashes 0.2847, r = 1.0916; crystals 2.1124. |
| Tables 1, 2, 3 (5.40 to 5.42) | 378-400 | [measured finding] | Correct | All sums and remainders follow (`ep52_numbers.py` §A, 87 checks). |
| Section 5.2, Part III (5.51) to (5.57) | 462-573 | [measured finding] | Correct; N3 | Sugar 931 × 0.772 = 718.73 and 931 × 0.768 = 715.01; N at 554: 553.92; 6280 − 1100 = 5180; 5180/7840 = 0.661; gut expectation 5.096 against 4 3/4. |
| Section 5.3, Lavoisier 1774 and 1772 note | 582-654 | [measured finding]; [historical claim] | Correct | Absorbed volume $\pi\,4.8^2 \times (2.5/12)/4$ = 3.770 pouces cubes (printed 3 3/4); 2/3 grain per pouce; 2.5/216 = 1.157 %; 0.125/144 = 0.087 %; 470 days; ages. |
| (5.100) to (5.119), sealed retort | 656-770 | [measured finding]; [comparison by this book] | Correct | E = 5.63; u = -0.27; gain 3.12; E2 = 34.87; 10.00 and 85.13; $s_w^2$ = 0.0849, $s_w$ = 0.2914; SE 0.357 and 0.412; z = 0.76 and 9.5; 20.3, 26.7, 6.4; the 13 pan pairs: differences 0.50 to 8.50, 5 negative, 8 positive; the excess of a mean of two pans 0.00075 grain. |
| (5.140) to (5.153), Priestley | 772-997 | [measured finding]; [model of the time] | Correct | $\phi = (1 - 1/2)/(4.25)$ bounds 0.1176 and 0.3158; 2/9 = 0.2222; weekdays and intervals of the table at 913-926 agree. |
| (5.170) to (5.171), the loss of the red calx | 1022-1058 | [measured finding] | Correct | $\ell = g - 18$; 54/78 = 0.6923; bounds 0.6815 and 0.7032; 9/13 against 2/3 is 1.0385. |
| (5.175), Bayen 1774 | 1088-1090 | [measured finding] | Correct; N4 | 207 − 188 = 19; 19 − 4 = 15; 15/7920 = 1/528; 800/528 = 1.515 and 800/511 = 1.566; 458.67/528 ratio 1.151. |
| (5.177) the mercury, modern check | 1106-1108 | [comparison by this book]; [assumption] | Correct | 522/576 = 0.90625; 54/576 = 9.375 %; HgO fraction 200.59/216.59 = 0.92613; 78 × 0.4829 × 31.998/28.9647 = 41.61. |
| (5.210) to (5.219), Scheele and Bergman | 1155-1289 | [historical claim]; [comparison by this book] | Correct | 1017, 1408, 2172, 2377, 1781, 6457, 175, 287 days; ages 31 y 9 m 21 d and 34 y 7 m 4 d (13 Jul. 1777); 1.124 × 1601.6 = 1800 (from chapter 4). |
| N1 to N6, Not found | 1290-1380 | | Correct; N5 | The 40 out-of-order numbers are listed. |
| Problems and Solutions 5.1 to 5.8 | 1454-1518 | | Correct; N7 | `problems.py` PASS (60). I recomputed 5.1 (4.565, 842.75, +7.69 %, -6.67 %), 5.4 (3.770), 5.5 (E = 5.63, u = -0.27), 5.6 ($s_w$ = 0.2914, SE 0.357), 5.7 and 5.8 (1017 and 1408 days). |

Layer 1 and Layer 2: each Layer 1 gap that I found is named "Gap" at its step, with Layer 2 after it. (5.170) is the model: Layer 1 says that the number of grains in a gros is not printed, Layer 2 sets $g$ and tests $g = 72$ against Bayen's printed 54. The assumptions (L), (C) and (B1) to (B4) are stated before use. Chapter 1 equations (1.100), (1.101), (1.103), (1.104) and chapter 4 equations (4.236), (4.237), (4.238), (4.244) exist at the cited places and say what chapter 5 says of them.
Forbidden phrases ("it can be shown", "easy to see", "obviously", "clearly", "it is clear", "trivial", "straightforward", "left as an exercise", "see another book", "well known", "one can show"): I searched the chapter. The only hit is "évidemment" inside a quotation of Lavoisier (line 747). None in the author's own sentences.
Status labels: every numbered result carries a bracketed label (checked by a script over the 82 headings).

## 2. Measured findings: the four items

| Finding | (1) Equation | (2) Data | (3) Inference in the author's words | (4) Uncertainty, method | Verdict |
|---|---|---|---|---|---|
| Bladder density of inflammable air (line 188) | yes | yes | yes | (b), (d) | correct |
| Mean of six and spread (line 294) | yes | six values | yes | (b) sd 316.16, se 129.07 | correct |
| Moisture in the cylinder (line 329) | yes | yes | yes | (d) 1/4 grain | correct |
| Solubility of fixed air, Tables 1 to 3 (line 378) | yes | yes | yes | (d) | correct |
| Density of fixed air by the bladder (line 425) | yes | yes | yes | (d) | correct |
| Fixed air in marble (line 453) | yes | yes | yes | (d), (c) | correct |
| Lavoisier 1772 note, gain per pouce (line 616) | yes | yes | yes | (d) | correct |
| Sealed retort, Experiment 1 (line 753) | yes, (1.104) | yes | yes | (b) 0.357 grain from 3 pairs, (c) | correct |
| Priestley, nitrous test (line 808) | yes | yes | yes | (d) quarter division | correct |
| Priestley, mouse and candle (line 851) | yes | yes | yes | (d) | correct |
| Red calx, weight per pouce (line 1041) | yes | yes | yes | (d) | correct |
| Bayen 1774 (5.175) | arithmetic in the text | yes | yes | not stated | N4 |
| Memoir (a), experiments (5.176) | in (5.170), (5.171) | yes | yes | in (5.171) | N4 (label only) |

Ruling: modern values (air 0.4829 grain per pouce cube; 0.4828 in `ep54_numbers.py`; HgO 0.92613) stand on separate lines with [assumption] or [comparison by this book]. The 0.48 of Lavoisier is 0.994 of 0.4828 (my value 0.9941).

## 3. Numbers recomputed from the printed data

About 180 printed numbers recomputed or traced to a script check. `recheck5.py` printed 106 checks with 104 agreeing at once. The two other checks were my error of order (the lower and the upper bound of the bladder interval were swapped in my script; the values 5277.6 and 5606.6 agree with the text). Examples, all agreeing: 5485.71, 9194.37, 6.857, 10.817, 1.676, 3.05 %, 8411.53, 8909.13, 9073.05, 8917.38, 8756.83, 316.16, 129.07, 8773.5, 7843.4, 510.64, 530.56, 513.37, 507.94, 0.4085, 0.40902, 0.5276, 2.1725, 0.2847, 1.0916, 2.1124, 718.73, 553.92, 413.07, 5.096, 0.661, 3.770, 1.157 %, 0.087 %, 5.63, -0.27, 3.12, 34.87, 0.2035, 0.1175, 0.0849, 0.2914, 0.357, 0.412, 20.3, 26.7, 6.4, 0.00075, 0.2222, 0.1176, 0.3158, 0.6923, 0.6815, 0.7032, 0.92613, 1.151, 1.306, 41.61, 842.75.
Weekdays: all 48 dates in the text and in the table at lines 913-926 agree with `datetime`, except the Old Style date of B1. Easter 1775 is 16 April (Sunday); 1774 is 3 April. Day counts agree: 17, 161, 7, 185, 470, 127, 44, 271, 59, 212, 910, 103, 29, 165, 1200, 1210, 1017, 1408, 2172, 2377, 1781, 6457, 175, 287. Ages agree: 25 y 6 m 2 d, 35 y 0 m 27 d, 23 y 2 m 18 d, 29 y 2 m 6 d, 31 y 2 m 17 d, 50 y 8 m 12 d, 70 y 10 m 13 d, 31 y 9 m 21 d, 52 y 3 m 5 d.
Every printed number agrees with the recomputation, except these:

| Place | Printed | Computed | Cause |
|---|---|---|---|
| 105 | "24 November 1749 (a Monday, at the age of 18 years 1 month 14 days)"; "The stay was 3 years 2 months 30 days" | Under the chapter's rule at line 96 (English dates before 14 Sep. 1752 are Old Style) the date is 5 Dec. 1749 New Style: a Friday, 18 y 1 m 25 d; the stay to 23 Feb. 1753 is 3 y 2 m 18 d | The three numbers are computed as if 24 Nov. 1749 were New Style, and the chapter does not say so (B1) |
| 323 | "11 times the 3.05 %" | 34.8/3.05 = 11.4 | rounding to an integer (N1) |
| 573 | "Of all the numbers, the ones that do not follow are the 407, the 715 and the five entries of Table 3" | The 90427 and the 8973 of §5.1 also do not follow | the sentence has the scope of Parts II and III only (N2) |

## 4. Scripts (run from `~\Downloads\my_history_book`, `python -X utf8 -I`)

| Script | Result |
|---|---|
| `ep51_numbers.py` to `ep57_numbers.py` | PASS (95, 87, 34, 93, 87, 70, 64 checks) |
| `ep51_sympy.py`, `ep52_sympy.py`, `ep54_sympy.py`, `ep55_sympy.py`, `ep56_sympy.py` | PASS (23, 27, 23, 17, 19) |
| `units.py` | PASS (216) |
| `problems.py` | PASS (60) |
| `symbol_scan.py` | PASS, 0 undeclared symbols |
| `xref_check.py` | PASS; 40 out-of-order numbers, which N5 of the chapter lists |
| `assemble.py --dry` | PASS (375781 characters, 67350 words, 37 tags, 89 notes); wrote nothing |
| `code/ch05/step6-checks`: `part1_check`, `part2_check`, `recompute_1774`, `recompute_opuscules`, `easter_and_diff`, `numbers_check`, `dates` | PASS (`recompute_1774`: ALL OK) |
| `recheck5.py` (mine, in the scratchpad) | My own recomputation of section 3 |

A PASS does not catch B1. `ep51_numbers.py` line 236 and line 247 compute the age and the stay from `D(1749, 11, 24)` with no style conversion. The script does what the text says. The text does not follow the rule of line 96.

## 5. Records checked (EVIDENCE.md, LEDGER.md)

| Record | Claim of the chapter | Result |
|---|---|---|
| EVIDENCE row 5 to 9 (bladders, p. 151, IMG) | gains 40 3/4, 40 1/2, 41 1/2, 41; mean 41 | Agrees; the exact mean is 40.9375 (the record says 40.94). |
| EVIDENCE row 10 and 11 (densities, p. 152) | 5490, "near 7"; 9200, "10 8/10" | Agrees: 5485.7 and 6.86; 9194 and 10.82. |
| EVIDENCE row 13 (zinc, p. 155) | 254 × 356 = 90427 printed | The record gives 90424 as the product and the print 90427 as a slip of 3. The chapter prints both and uses 8411.53 (90424) and 8411.81 (90427). Agrees. |
| EVIDENCE row 18 (iron, p. 155) | printed 8973; inputs give 9073 | Agrees with the chapter; both reprint and 1766 scan print 8973. |
| EVIDENCE row 21 (mean of six) | 8760; 8756.8; with 9073, 8773.5 | Agrees with my 8756.83 and 8773.5. |
| EVIDENCE row 22 (moisture, p. 157) | gain 1, moisture 1 1/4; 92160/11.75 = 7843; 1/9.4 | Agrees; the "1 gr" smudge is flagged in the record and the chapter. |
| EVIDENCE row 27 (fixed air, p. 165-166) | 511; 1 57/100 | Agrees: 510.64, 1.5667. |
| EVIDENCE row 30 (marble, p. 167-168) | 407/1000 printed, 408.5 computed | Agrees; the chapter prints 0.4085 and the difference. |
| EVIDENCE row 37, 39, 40 (pearl ashes, crystals) | 284/1000, 109 to 100, 211 to 100 | Agrees: 0.2848, 1.0916, 2.1124. |
| EVIDENCE line 21934 (gravy) | 6280 − 1100 = 5180; 4540/7840 = 0.579 | Agrees with line 561 and 563. |
| LEDGER L-S5-4 (Opuscules, Exp. IV) | 2 1/2 grains, 2/3 grain per pouce, 1/20 of 75 | Agrees with 616 (the 1/20 and 75 pouces are the Opuscules' own). |
| LEDGER L-S5-5 (Opuscules, tin) | 1/8 grain in 2 gros; 0.087 % | Agrees: 0.125/144 = 0.0868 %. |
| LEDGER L-S5-11 (Mém. p. 357) | difference "regardée comme nulle", 0.27 grain | Agrees. |
| LEDGER L-S5-12 (Exp. 2, pp. 361-362) | -1.00 hot, +1.62 next day, +10.06 on opening; scatter 2.62 | Agrees: 2.62 = 1.62 + 1.00. |
| LEDGER L-S5-14 (conclusion 4) | 3.12/15 1/3 = 0.203; 10.00/85.13 = 0.117 | Agrees. |

Total: 15 record groups (20 rows); all agree. The Old Style question of B1 has no record: EVIDENCE and LEDGER keep Wilson's "24 Nov. 1749" as printed and do not say which style.

## 6. Blocking defects

Each item gives the line, the defect, and the full replacement text. Line numbers are of commit 082ecdb.

**B1. Line 105 (and note 51-4, line 1514): the date 24 November 1749 is used as New Style. The weekday, the age and the length of stay then disagree with the rule of line 96 (gap type (d), a wrong step).** Line 96 states: "All dates New Style. English dates before 14 September 1752 are Old Style, 11 days behind in the 18th century." The Peterhouse admission is an English date before that day, and Wilson prints no style (as for the birth). The text gives three numbers for it: "a Monday", "18 years 1 month 14 days" and "3 years 2 months 30 days". They hold only if 24 November 1749 is New Style. If it is Old Style, the day is 5 December 1749 New Style, a Friday (`datetime`: 24 Nov. 1749 Gregorian is a Monday and 5 Dec. 1749 is a Friday), the age from 10 October 1731 is 18 years 1 month 25 days, and the stay to 23 February 1753 (after the change, New Style) is 3 years 2 months 18 days (1176 days; 1187 days with the printed date). The "annos habens octodecim" of the college book agrees with both. The chapter treats the doubt of style for the birth and none for this date. The book's rule must hold for both.
- Old: "He was admitted at Peterhouse, Cambridge, on 24 November 1749 (a Monday, at the age of 18 years 1 month 14 days)"
- New: "He was admitted at Peterhouse, Cambridge, on 24 November 1749, a date that Wilson prints with no style; as an English date before 14 September 1752 it is Old Style, that is 5 December 1749 New Style (a Friday, at the age of 18 years 1 month 25 days; 18 years 1 month 14 days and a Monday if the print were New Style)"
- Old: "The stay was 3 years 2 months 30 days"
- New: "The stay was 3 years 2 months 18 days from 5 December 1749 New Style (3 years 2 months 30 days from the printed 24 November)"
- Old (line 1514, note 51-4): "(admitted 24 Nov. 1749;"
- New (line 1514, note 51-4): "(admitted 24 Nov. 1749, Old Style, 5 Dec. 1749 New Style;"
- Script, `ep51_numbers.py` line 236: replace `D(1749, 11, 24)` by `D(1749, 12, 5)` and `(18, 1, 14)` by `(18, 1, 25)`; add the check `age(D(1749, 11, 24), D(1753, 2, 23)) == (3, 2, 30)` as the "if New Style" value, and change line 247 to `age(D(1749, 12, 5), D(1753, 2, 23)) == (3, 2, 18)`. In `units.py` section 0 add `check(date(1749, 11, 24) + OS_TO_NS == date(1749, 12, 5), ...)` next to the Priestley check at line 125.
- Option, if the author wants the smaller change: keep the printed numbers and write "(a Monday if the date is New Style, a Friday if it is Old Style; Wilson prints no style)". The first fix follows the rule of line 96 and is the one to prefer.

## 7. Non-blocking defects

- N1. Line 323: "That is 11 times the 3.05 % of (5.7) and 30 times the 1.16 % of this bound". 34.8/3.05 = 11.4, and 34.8/1.16 = 30.0. Write "11.4 times".
- N2. Line 573 (end of §5.2): "Of all the numbers, the ones that do not follow are the 407, the 715 and the five entries of Table 3". The 90427 (§5.1, off by 3) and the 8973 (§5.1, 9073 from the inputs) also do not follow. Write "Of the numbers of Parts II and III".
- N3. Line 565, (5.57): "the weight of 5180 grain measures at the density 7840 is 0.661 grain". The number 5180 is not printed in the chapter; it is 6280 − 1100 of line 561. Write "the weight of 5180 (= 6280 − 1100) grain measures". The value 0.661 is right: 5180 is the factitious part of the 6280 (the 1100 is common air).
- N4. (5.175) and (5.176) carry [measured finding] and no four-item block. (5.175) lacks a stated uncertainty. Add after line 1090: "Uncertainty: method (a), the author's: 'au moins quinze grains' is a lower bound; method (d), one grain in 15, that is 6.7 %." Or change the label of (5.176) to [historical claim], because its numbers are those of (5.170) and (5.171).
- N5. The 40 out-of-order equation numbers are listed in N5 of the chapter. `xref_check.py` PASS agrees. No action.
- N6. Line 1370: the date "11 November" (a Friday) of an earlier reading is stated as a conflict. I checked the weekday only. The reading itself is not in my records.
- N7. Problems: 8 problems for 7 sections. I found no problem on §5.6 (Bayen, the loss of the red calx, 54/78 = 0.6923). One candidate from the chapter's numbers: "A calx of 1 once loses 7 gros 18 grains of mercury weight 54 grains for 78 pouces cubes. Give the weight per pouce cube with 72 and with 60 grains to the gros, and the bounds (5.171)." Answer: 0.6923 with 72; the 60-grain case follows (5.170).
- N8. Add one script that greps `chapter05.md` for the numbers that the scripts assert (the same as ch02 N2, ch03 N11, ch04 N11). B1 is a case where a PASS did not catch a text that differs from the book's own rule: the script and the text agree with each other and both break the rule of line 96.

## 8. Overall, axis P

Sample of 10, taken by a rule fixed before the count: the first ten numbered results with a derivation or an account of the measurement, in the order of the chapter: (5.2) and (5.3) the bladder equation; (5.4) and (5.5) the sensitivities; (5.7) the 3.05 % uncertainty; (5.13) the mean of six; (5.21) the bounds of the loss method; (5.43) fixed air by the bladder; (5.50) the marble; (5.70) Lavoisier's absorbed volume; (5.104) to (5.107) the sealed retort; (5.140) Priestley's $\phi$. Each has a derivation or an account of the measurement in the book, so `r = 1`.

Gaps in the sample: 0. I derived the bladder equation, the loss-method bounds, the fixed-air density, $\chi$, the absorbed volume, the sealed-retort differences, $s_w$ and $\phi$ again without the text and compared. For the Priestley weekday table and the section 5.7 intervals I relied on `datetime` and on `ep55_numbers.py`, `ep57_numbers.py`.

`g = 0/10 = 0`. Over the whole chapter I count 1 blocking gap (B1) and 2 non-blocking gaps ((5.175) and (5.176) uncertainty items, N4) over about 82 numbered results, `g` about 0.04. B1 is outside the sample. The score by the rubric is 4 for the sample (`r = 1`, `g = 0`); the verdict is FAIL because of the one blocking defect, as in stage V.

What works: the two-layer form with a named "Gap" at each step; the four items for 11 findings with a named method for each uncertainty; the 13 pan pairs and the pooled variance of (5.112), which give a standard error from data that the author printed; the separation of the printed 8973 from the 9073 that the inputs give, with both means shown; the rule that modern values stand on separate lines with [assumption]; the 8 Problems, whose answers all agree with my recomputation.

Blocking: 1. Non-blocking: 8.
