# Review A of chapter 8: axis P (proofs, measured findings) and the numbers

Reviewer: independent model (Sonnet 5.5), working alone, no sub-agents. File reviewed: `ch08/chapter08.md` (latest commit, 1370 lines). Line numbers are lines of this file as I read it.
Rules applied: `PIPELINE.md` "Rules for every agent" and stage V; `ch08/ASSEMBLY.md` (15 resolutions). Form: `ch06/REVIEW-A.md`.
Scope given: axis P, the numbers, every date conversion (Old Style, New Style, Republican calendar) and weekday, the uncertainty bounds against the half units of the printed INPUTS, the proof that Joule's 1034 quotient is an upper limit, the N6 table, and Problems 8.1 to 8.9.

Verdict: **FAIL on axis P and the numbers, 1 blocking defect (B1: the N6 table does not declare 22 uses of T and W, and the symbol scan that reports "0 undeclared" cannot see them). 9 non-blocking items.** The repair is three table rows, one changed letter and one line in the script. No number, date, bound or proof of the chapter changes. Every date, weekday, interval and age agrees with my recomputation. Every uncertainty bound that I rebuilt from the printed inputs agrees, with one omitted half unit (N3). The proof of the 1034 limit is correct.

## 0. Method

- I read the chapter from the head to Solution 8.9: the head and units table (lines 1 to 88), sections 8.1 to 8.9 (lines 90 to 866), N1 to N6 (868 to 1007), Not found, Problems, Solutions (1009 to 1070). I read the notes after line 1071 only where the text cites them.
- I recomputed with my own Python (`datetime`, `fractions`) the dates, weekdays, intervals, ages, the printed numbers of sections 8.1 to 8.9, the corner bounds, Joule's quotient, the Problems and the Solutions. For the rest I compared the text with the output of the saved scripts.
- I ran the scripts of `code/ch08/` that write nothing (section 4). I did not run `assemble.py` or any script that writes. `git status` was the same before and after.
- I opened page images at archive.org (section 5). I wrote only this file. I did not touch `ch08/REVIEW-B.md`. I did not commit.

## 1. Results and proofs: verdicts

| Group (equations) | Section | Verdict | Evidence |
|---|---|---|---|
| Rumford, mixture and trial of the water (8.20) to (8.40) | 8.2 | Correct | 15.2, 10.37 and 1.01 lb of water add to 26.58 lb (p. 93); 4145 grains in 2 1/2 hours gives 824 grains in half an hour (p. 96). |
| Heat lost in runs (8.100) to (8.125) | 8.3 | Correct; N5 | 0.99675 lb-degrees a turn x 4800 turns = 4784.4. The sensitivity at 33 turns is 0.9665 (N5). |
| Fordyce, Rumford 1799 (8.140) to (8.150) | 8.4 | Correct; B1 for the letter W | 1/16 - 1/1600 = 0.061875 grain = 99 divisions; 0.061875/2150.96875 = 1/34763; 1/16 grain = 1/34415.5 of W; 1/28000 of W = 0.0768 grain; one second in 28000 = 3.0857 s a day; 1/35904 (p. 181: 4811,23 grains, bottle 703,37 grains). |
| Davy, Rumford on the equivalent (8.200) to (8.215) | 8.5 | Correct; B1 for the letter W | 0.917 x 62.4/1728 = 0.033114 lb; 16 cubic inches = 0.5298 lb; 140 x 0.5298 = 74.175; 74.175 x 772 = 57 260; 57 260/33 000 = 1.735 minutes; 778 gives 57 710, 0.777 per cent. Corner range 11.0 to 21.667 cubic inches, 50.81 to 100.8 pound-degrees, 39 230 to 77 820 foot-pounds. |
| Joule's 1034 (8.360) to (8.366) | 8.8 | Correct | 33000 x 150/(180 x 26.58) = 1 375 000/1329 = 1034.6125. The proof of the upper limit is correct (section 2). |
| Rumford 1804, rule of logarithms and ratios (8.260) to (8.270) | 8.7 | Correct; N1, N2, N3, B1 for T | r = 55/36.5 = 1.5068; m = 900/0.0211320 = 42589.4 against the printed 42590; 42590 x 0.0034513 = 147 s. The share 9597/357 = 26.88. |
| Chronology and ages | head, 8.1 to 8.9 | Correct; N4 | Section 3. |
| N1 to N6, Not found | end | **B1**; N1 and N2 rows below | See section 6. |
| Problems 8.1 to 8.9, Solutions 8.1 to 8.9 | end | Correct | I recomputed every answer. `problems.py` gives 60 checks, all PASS. |

Layer 1 and Layer 2: each Layer 1 gap that I found is named "Gap" at its step, with Layer 2 after it. Status labels are present on every numbered result that I opened. Forbidden phrases ("it can be shown", "easy to see", "obviously", "clearly", "it is clear", "trivial", "straightforward", "left as an exercise", "see another book", "well known", "one can show"): none in the author's own sentences.

## 2. Measured findings: the four items

| Finding | (1) Equation | (2) Data | (3) Inference | (4) Uncertainty, method | Verdict |
|---|---|---|---|---|---|
| Heat per pound of water and total 26.58 lb (8.20 to 8.30) | yes | yes (p. 93) | yes | (d) | correct |
| Turns and heat per turn (8.103) | yes | yes | yes | (d) and sensitivity, labelled | correct; N5 |
| Fordyce's 99 divisions (8.140) | yes | yes | yes | (c), half division 1/3200 grain, 0.51 per cent of 0.061875 | correct |
| Davy's scale (8.203a), line 480 | yes | yes | yes | (d) on the whole-inch half units and on 140 | correct |
| Time to 94 degrees, m = 42590 (8.263), line 613 | yes | yes (p. 88) | yes | (d) on the 7-decimal logarithms | correct; N1 |
| Ratio of Nos. 1 and 2 (8.264), line 967 | yes | yes | yes | (c) 54 to 56 and 35.75 to 37.25 minutes | correct; N2 |
| Share of the air 9597/357 (8.266), line 668 | yes | yes | yes | (d) | correct; N3 |
| Joule's 1034 (8.365, 8.366) | yes | yes | yes | (d) and the limit | correct |

Proof of the upper limit, (8.365) and (8.366), lines 804 to 830. Layer 2 claim: W/Qg <= W1/Qc. Assumptions: A1, 0 < W <= W1 (the work counted is at most the work of the horses); A2, the definition of the quotient W/Q; A3, Qg >= Qc > 0 (the heat that the experiment produced is at least the heat that was collected). Proof: A3 gives 1/Qg <= 1/Qc because both are positive. A1 gives W <= W1 and W > 0. Multiply the two inequalities (all terms positive): W/Qg <= W1/Qc. This is correct. The number: W1/Qc = 33000 x 150/(180 x 26.58) = 1034.6125, so the quotient is below 1034.6 and the chapter's "1034" is the truncated value of a limit that stays a limit. The direction is correct because the printed 26.58 lb is a lower value of the heat (the N.B. of p. 93 says that the heat of the wooden box and the heat dispersed are not counted), so the true heat is larger and the true quotient smaller. I checked the half-unit corners: 26.58 +- 0.005 and 150 +- 0.5 give 1030.97 to 1038.26 for W1/Qc, so the limit is 1034.6 with a bound of about +-3.6 from the printed inputs. The limit is stated as a limit and not as a measurement: correct.

## 3. Numbers recomputed from the printed data

I recomputed about 300 printed numbers. They agree with the text, except these:

| Place | Printed | Computed | Cause |
|---|---|---|---|
| 970 (N4 row) | "the print is a truncation of 42589.44" | 900/0.0211320 = 42589.44; the print 42590 is that value rounded to 4 significant figures, and a truncation would give 42589 | N1 |
| 967 (N4 row) | method "(c)" for the 55 and 36 1/2 minutes | the text of §8.7 (line 595) and line 668 use (d) for printed values read to the minute | N2 |
| 668 | "63.4 parts on 9597, and 63.9 parts on 357" | the printed 9919 has a half unit 0.5: the corners give 63.85 and 64.35; the range "1 to 22.6 and 1 to 33.0" does not change | N3 |
| 318 (8.103)(3) | "0.9666" | 4784.4/4950 = 0.96655, to four decimals 0.9665 | N5 |
| 10, 515, 949 | "50.44 years" | 17 December 1778 to 29 May 1829 is 18 425 days: 50.4449 years at 365.25 (the text: correct) and 50.4459 at 365.2425 (the Problems: 50.45 to two decimals) | N6 |
| 86 | "28 Ventôse an XII" | no conversion given; it is 19 March 1804, a Monday; the date is not used in the text | N4 |

Dates, weekdays, intervals and ages. I recomputed all with `datetime`. All agree: Davy born Thursday 17 December 1778, died Friday 29 May 1829, 18 425 days; the Republican years begin as the head says (an II 22 Sept. 1793, an III 22 Sept. 1794, an IV 23 Sept. 1795, an XII 24 Sept. 1803, an XIII 23 Sept. 1804, an XIV 23 Sept. 1805); 9 Messidor an XII = 28 June 1804 (1 Messidor = 20 June 1804, plus 8 days); 30 Vendémiaire an XIV = 22 October 1805 (23 Sept. 1805 plus 29 days = 22 October); the paper of 2 May 1799 is read on a Thursday (p. 179, image); the intervals and ages of §§8.1 to 8.9 agree. The Old Style rule: the head says that all dates are New Style. The chapter gives no weekday and no age that depends on the style of a date before 1752 (the Davy dates are 1778 and 1829); I found none.

## 4. Scripts (run from `~\Downloads\my_history_book`, `python -X utf8 -I`)

| Script | Result |
|---|---|
| `units.py` | PASS (434) |
| `ep81_numbers.py` | PASS (33) |
| `ep82_numbers.py`, `ep82_sympy.py` | PASS (131, 22) |
| `ep83_numbers.py` | PASS (86) |
| `ep84_numbers.py` | PASS (85) |
| `ep85_davy.py` | PASS (23 notes) |
| `ep86_engagement.py` | PASS (24 notes) |
| `ep87_numbers.py` | PASS (185) |
| `ep88_numbers.py` | PASS (52) |
| `ep89_numbers.py`, `ep89_sympy.py` | PASS (158, 31) |
| `problems.py` | PASS (60) |
| `symbol_scan.py` | "0 undeclared"; **this result is wrong** (B1) |
| `xref_check.py` | PASS |
| my scratchpad scripts (`r1.py` to `r4.py`, `symscan2.py`) | My own recomputation; `symscan2.py` reports 22 undeclared uses and FAIL |

A PASS does not catch B1. `symbol_scan.py` has no rule for `\mathcal`: it reads `\mathcal W` and `\mathcal T` as W and T, and N2 declares both, so every plain W and T passes as declared. In `symscan2.py` the same text gives 22 undeclared uses.

## 5. Records checked (page images at archive.org)

Printed page P of Phil. Trans. 88 (`jstor-106970`) is image N = P - 79. For Phil. Trans. 89 (`jstor-107032`) it is N = P - 178. For Phil. Trans. 94 (`s3id13528420`) it is leaf = P + 19 (p. 88 is leaf 107). I opened and read these images:

- Phil. Trans. 88, p. 92 (water readings 107, 142, 178, 200, "ACTUALLY BOILED", box 15 1/4 lb, 60 to 210 degrees); p. 93 (15.2, 10.37, 1.01, 26.58, the N.B., 37 lb 7 oz Troy = 181920 grains); p. 94 (wax chain 382032, 14693 14/26, 81.631, "26.58lb. avoirdupois, = 188060 grains", 2303.8 grains, 49 grains in 30 minutes); p. 95 (2303.8, 9 x 245 = 2205, one horse); p. 96 (4145 grains, 824, 837, 5 lb, 5.31 lb); p. 97, p. 99 and p. 100 (no numeral of the chapter). All agree with the chapter.
- Phil. Trans. 89 (1799), p. 179 (title, "Read May 2, 1799"); p. 181 (1/35904, 4811,23 grains Troy, bottle 703,37 grains, 29 and 27 degrees); p. 192 and p. 193 (140 degrees, 162 degrees, 20 to 1, 140 x 20 = 2800, 4214 grains, 9 3/4 oz). All agree. The request named p. 180; the first page of the paper is p. 179 and the experiment is on p. 181, which I read.
- Phil. Trans. 94 (1804), p. 88: "CG = 15 minutes, or 900 seconds", log 94 3/4 = 1.9765792, log 90 1/4 = 1.9554472, difference 0.0211320, "as 1 to 42590 = m", 42590 x 0.0034513 = 147 seconds, "2 minutes and 27 seconds". The page prints 900 seconds as a derived value of 15 minutes. The chapter's use of 900 as exact agrees with that.

I did not open EVIDENCE.md or LEDGER.md rows; ledger checking stays with V-B.

## 6. Blocking defects

**B1. N6 (lines 995 to 1007) and N1 (line 881), lines 342 to 356, 474 and 609 to 617: 22 uses of T and W have no declaration (gap type (d), a missing definition; N1 rule 1 "one symbol, one meaning"). The symbol scan cannot see them, so ASSEMBLY's "0 undeclared" is wrong.** Line 881 says that T and W "have no meaning of their own in N2 (N6 lists a use that is local to a section)". N6 lists none for the uses below.
- Plain W as the weight of Fordyce's globe, 2150.96875 grains: lines 342, 344 to 346, 352, 356 (section 8.4). N6 §8.4 does not list W.
- Plain W as work in line 474 (8.203a), section 8.5. N2 gives work as $\mathcal W$ (line 896), and line 881 says that W has no meaning of its own, so line 474 uses a letter that N2 does not give for work. The text of §8.8 uses $\mathcal W$ for work.
- T, T_0, T_C, T_G, T_E and $\Delta_{CG}$ as readings of the thermometer and as a time in section 8.7: lines 609, 611, 615. N6 §8.4 gives T the meaning "period of a pendulum", which clashes with the use in §8.7, and N6 §8.7 (line 1006) lists tau and t but not T.
- Line 1004 (N6 §8.5) cites "(8.203b)" for the modes m_1 to m_4. Equation (8.203b) at line 485 is Q_3 = 0.055 pound-degrees. The modes stand in (8.202a) at line 461.

Repairs. Each line gives the line, the old text and the new text.

- Old (line 474): `W = 772\,Q = 57{,}260\ \text{foot-pounds} , \tag{8.203a}`
- New (line 474): `\mathcal W = 772\,Q = 57{,}260\ \text{foot-pounds} , \tag{8.203a}`
- Old (line 1002, N6 §8.4 row, first cell and text): `| §8.4 | $T, L, g, \epsilon$ | the period $T$ of a pendulum of length $L$ in a pull of gravity $g$, and the fractional change $\epsilon$ of $g$ (a modern check, not a claim about the past); $T$ here is not the $\mathcal T$ of N2 |`
- New (line 1002): `| §8.4 | $T, L, g, \epsilon, W$ | the period $T$ of a pendulum of length $L$ in a pull of gravity $g$, and the fractional change $\epsilon$ of $g$ (a modern check, not a claim about the past); $T$ here is not the $\mathcal T$ of N2; $W = 2150\tfrac{31}{32}$ grains is the weight of Fordyce's globe with its water (8.140), and is not the work $\mathcal W$ of N2 |`
- Old (line 1007, N6 §8.7 second row): `| §8.7 | $m, a, x, y, H$ | $m$ is the constant of the rule of logarithms, in seconds (8.263); ...`
- New (line 1007): `| §8.7 | $m, a, x, y, H, T, T_0, T_C, T_G, T_E, \Delta_{CG}$ | $m$ is the constant of the rule of logarithms, in seconds (8.263); ... ; $T$ is a reading of the thermometer on Fahrenheit's scale, $T_0$ its first value in the model of cooling, $T_C$, $T_G$, $T_E$ the readings at the points C, G and E of p. 88, and $\Delta_{CG} = 900$ s the time between C and G (8.263); in this section $T$ is not the period of §8.4 |` (keep the rest of the row as it is).
- Old (line 1004, last words): `modes in which matter could give heat (8.203b) |`
- New (line 1004): `modes in which matter could give heat (8.202a) |`
- Script `code/ch08/symbol_scan.py`: in `tokens()` (line 69), after `s = math.strip("$")` (line 70), add `s = re.sub(r"\\mathcal\s*\{?([A-Za-z])\}?", lambda m: "\\cal" + m.group(1), s)`, and add `calT calW calB` to the end of the `GREEK` list (line 22). With these two changes the scan reports the 22 uses before the repair and 0 after it. Then run the scan and change the claim of `ASSEMBLY.md` to match.

## 7. Non-blocking defects

- N1. Lines 613 and 970: m = 42590 is called "a rounding up to the whole number" (line 613) and "a truncation of 42589.44" (line 970). The two words disagree, and both are loose: 42589.44 rounded to 4 significant figures is 42590, and 42590 is 0.56 above the computed value. Write at line 970 "the print is 42589.44 rounded to four significant figures".
- N2. Line 967: the N4 row names method "(c)" for the register times; the text of §8.7 treats a time read to the minute as a printed input with half-unit bounds, which is method (d). Write "(d)" or state in the row why (c) is meant.
- N3. Line 668: the half unit of the printed 9919 (0.5) is not in the half-widths. The corners give 63.85 on 9597 and 64.35 on 357. Write "63.85" and "64.35". The ratio range 1 to 22.6 to 1 to 33.0 does not change.
- N4. Line 86: "28 Ventôse an XII" has no conversion and no use. Write "28 Ventôse an XII = 19 March 1804, a Monday" or delete the date from the table.
- N5. Line 318: 0.9666 should be 0.9665 (4784.4/4950 = 0.96655, so 0.9665 to four decimals). The sensitivity statement is unchanged.
- N6. Lines 10, 515 and 949: 50.44 years is 18 425 days/365.25. The Problems use 365.2425, which gives 50.4459, so 50.45. Use one divisor in the text and the Problems.
- N7. Line 480, (8.203a) bounds: the whole-inch half unit is used for "six" and "two" and "two thirds" is taken as printed. The text states this choice. It is acceptable; add "and a fraction as printed is not widened" if the author wants the choice to be explicit for every input.
- N8. I did not open the page of Davy's essay (29 and 35 degrees; not in the scope given). The text cites whole degrees as printed.
- N9. `ep87_numbers.py` lines 199 and 340 to 346 assert the bound 0.1008 on m and the half-widths 63.4 and 63.9. Update the second pair with N3. Add one script that greps `chapter08.md` for the numbers that the scripts assert, as in ch02 N2, ch03 N11, ch04 N11, ch05 N8, ch06 N8. B1 is a case where a PASS did not catch a defect: the script and the text agree with each other.

## 8. Overall, axis P

Sample of 10, taken by a rule fixed before the count: the first ten measured findings with a derivation, in the order of the chapter: the 26.58 lb total (8.2); the 824 grains a half hour (8.2); the heat per turn (8.103); Fordyce's 99 divisions (8.140); the pendulum figures (8.141); Davy's scale (8.203a); Joule's 1034 and its limit (8.365, 8.366); the rule of logarithms (8.263); the ratio of times (8.264); the share of the air (8.266). Each has a derivation or an account of the measurement in the book, so r = 1. Two of the ten have a non-blocking gap in the bound (the share of the air, N3; the heat per turn, N5), so the gaps in the sample are g = 2/10 = 0.2, and none is blocking. For each I derived the bound again from the half units of the printed inputs and compared; the values in section 7 are mine.

Over the whole chapter I count 1 blocking gap (B1) and 3 non-blocking numeric gaps (N3, N5, N6) over the numbered results of the chapter. B1 is a defect of notation (N1 rule 1) and of the check, not of a result. The verdict is FAIL as in stage V, because the book's own rule says that a symbol used in a section and not declared blocks the chapter.

What works: the two-layer form with a named "Gap" at each step; the proof of the limit of 1034 with its three assumptions and the direction of the limit stated; the half-unit bounds built from the printed inputs, with the sensitivities to premises (778 against 772, 31 and 33 turns) named as sensitivities and not as bounds; the treatment of 9199, 9919 and 9954 on p. 145 as a printing error of two exchanged digits, flagged; the Republican dates with their year starts printed in the head; the 9 Problems, whose Solutions all agree with my recomputation.

Blocking: 1. Non-blocking: 9.
