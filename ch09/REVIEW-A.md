# Review A of chapter 9: axis P (proofs, measured findings) and the numbers

Reviewer: independent model (Sonnet 5.5), working alone, no sub-agents. File reviewed: `ch09/chapter09.md` (latest commit, about 1930 lines). Line numbers are lines of this file as I read it.
Rules applied: `PIPELINE.md` "Rules for every agent" and stage V; `ch09/ASSEMBLY.md`. Form: `ch08/REVIEW-A.md`.
Scope given: axis P, the numbers, every date and weekday, every uncertainty bound against the half units of ALL printed inputs, the zero-of-heat bound 1555.4 to 1591.6, the jump bound 6.50 to 8.61 s, the nitrous-oxide sums (12 of 13 as drawn, 13 of 13 with 2 azote + oxygen), the two readings of Layer 2 of 9.4, every modern value, the N6 table, and Problems 9.1 to 9.9.

Verdict: **FAIL on axis P and the numbers, 3 blocking defects. 6 non-blocking items.**
- B1: the letter e has two meanings (force of vapour in N1 and N2; Euler's number in 9.1 and 9.5), and the symbol scan that reports "0 undeclared uses" cannot see it.
- B2: section 9.2 compares the printed whole number 21 per cent with the data bounds as if it were exact. Section 9.5 and the rule of the book use the half unit 0.5 per cent. With the half unit the statement "21/100 lies outside both ranges" is false for the 1805 range.
- B3: the count "11 of 13" of 9.7 uses a second set of compositions that silently leaves out alcohol. The text says the second set "adds" two entries to a first set of 12, which gives 14 and not 13.
The repair is text only, plus two script lines (B2). No date, no bound of 9.1 and 9.4, no proof and no Problem changes. Every date, weekday, interval and age agrees with my recomputation. Every bound that I rebuilt from all printed inputs agrees. Layer 2 of 9.4 is correct. Problems 9.1 to 9.9 and Solutions 9.1 to 9.9 agree with my recomputation.

## 0. Method

- I read the chapter from the head to Solution 9.9 (head and results table, lines 1 to 95; sections 9.1 to 9.10, lines 96 to 1465; N1 to N6, Not found, Problems, Solutions, lines 1470 to 1666). I read the notes after line 1668 only where the text cites them.
- I recomputed with my own Python (`datetime`, `fractions`, `itertools` corner enumeration) the dates, weekdays, intervals, ages, the jump bound, the zero bounds, the cube rule, the sums of 9.7 to 9.9, and every Problem. I did not copy numbers from the scripts of the chapter.
- I ran the scripts of `code/ch09/` that write nothing (section 4). I did not run `assemble.py` or any script that writes. `git status` was the same before and after.
- I opened page images at archive.org (section 5). I wrote only this file. I did not touch `ch09/REVIEW-B.md`. I did not commit.

## 1. Results and proofs: verdicts

| Group (equations) | Section | Verdict | Evidence |
|---|---|---|---|
| The paper of 27 June 1800, Newton cooling, jump (9.1) to (9.11) | 9.1 | Correct; B1 for the letter e | tau = 50 x 3.5 = 175 s; s_a = 175 ln(500/479) = 7.5088 s; 50(1 - e^(-1/50)) = 0.9901; ratio 14/11 = 1.2727, 13/7 = 1.8571, 68.53 per cent. Jump bound 6.50 to 8.61 s agrees (section 3). |
| Four principles, atmosphere of 1801 and 1805 (9.30) to (9.41) | 9.2 | Correct except the use of 21/100 (B2) | 7.8/29.0 = 0.26897; 6.18/29.54 = 0.20921; ratio 1.2856; bounds 0.2672 to 0.2707 and 0.2090 to 0.2094 agree. |
| Force of vapour, 17 rows, the rule (9.60) to (9.90) | 9.3 | Correct | 325 x 180/157 = 372.61; 17 + 8 + 41 + 0 + 24 = 90 flags; the ratios rho agree with the code. |
| Expansion, the zero of heat (9.120) to (9.141) | 9.4 | Correct | 1000 x 1.1^3 = 1331; Z = 1547 for r = 1.1; r = 1.325^(1/3) = 1.098345; Z = 1573.43; bound 1555.38 to 1591.63 (section 3). |
| Mixing, diffusion, Mount Blanc (9.190) to (9.201) | 9.5 | Correct; B1 for 1/e; N1 for K | 0.21 x 1.127 + 0.79 x 0.966 = 0.99981; 20.90 to 20.94 per cent (three inputs 6.18, .44, .02, with 30 exact) agrees. |
| Cube rule, Henry (9.230) to (9.250) | 9.6 | Correct | 1/n^3: 1, 0.125, 0.03704, 0.015625, 0.008; s = 38.654 and the bound 37.94 to 39.36; s(1/15) = 13.37; 17 needs y = 1/9.18, and 16.5 to 17.5 needs 1/10.09 to 1/8.22 (1/15 outside); 108 and 84 give 1/13.02 to 1/14.02 for the pair 1 and 2. |
| Table of 1805, sums of compositions (9.290) to (9.303) | 9.7 | Correct except the count 11 of 13 (B3) | 4.2 + 5.5 = 9.7 (+0.4); 2 x 4.2 + 5.5 = 13.9 (+0.2); shares 43.30, 60.43, 27.63; range 42.78 to 43.81. |
| Thomson, nitrous oxide and nitric acid (9.340) to (9.344) | 9.8 | Correct | 2 x 5 + 6.5 = 16.5, bound 1.1 (12 of 13 as drawn; 13 of 13 with 2 azote + oxygen, section 3); 5 + 2 x 6.5 = 18.0, 1.5 above 16.5, bound 0.65. |
| Plate of 1808 (9.370) to (9.376) | 9.9 | Correct | sums 35, 33, 26; rho = 7/5.5 = 1.2727, range 1.171 to 1.376; soda 25.0 per cent (22.81 to 27.27), potash 16.67 per cent (15.29 to 18.07). |
| Chronology and ages | head, 9.1 to 9.10 | Correct | Section 3. |
| N1 to N6, Not found | end | **B1** | N1 rule 2, N2 row e, N6 rows 9.1 and 9.5. |
| Problems 9.1 to 9.9, Solutions 9.1 to 9.9 | end | Correct | Section 3. |

Layer 1 and Layer 2: each Layer 1 gap that I found is named "Gap" at its step, with Layer 2 after it. Status labels are present on every numbered result that I opened. Forbidden phrases ("it can be shown", "easy to see", "obviously", "clearly", "it is clear", "trivial", "straightforward", "left as an exercise", "well known", "one can show"): none in the author's own sentences.

## 2. Measured findings: the four items

| Finding | (1) Equation | (2) Data | (3) Inference | (4) Uncertainty, method | Verdict |
|---|---|---|---|---|---|
| Ratio of variations 14/11 (9.3) | yes | yes (p. 518) | yes | (d) on 2.8, 2.2, .35, .65 | correct: 1.222 to 1.326 against 1.817 to 1.899 |
| Jump of 7.51 s (9.5a) | yes | yes (Exp. 1 and 6) | yes | (d) | correct: 6.50 to 8.61 s |
| Shares of oxygen 1801 and 1805 (9.37) | yes | yes | yes | (d) on both inputs | correct; B2 for the comparison with 21/100 |
| Zero of heat 1573.4 (9.123) | yes | yes (pp. 598 to 601) | yes | (d) on 1000, 1321, 4, 55, 212 | correct: 1555.38 to 1591.63 |
| Oxygen at 3 miles (9.194) | yes | yes (p. 258) | yes | sensitivity to K, labelled as such | correct; N1 |
| Henry's table, q (9.240) | yes | yes (p. 35) | yes | (d) on v_w, v_g, v_r | correct: all nine printed q inside their boxes |
| Fall with temperature (9.241) | yes | yes | yes | (d) for the pair 1 and 2; range over pairs labelled "not a bound" | correct |
| Sums of compositions (9.290) | yes | yes (p. 287) | yes | (d) | correct; B3 for the second count |

Layer 2 of 9.4, the two readings. Reading 1 takes the printed ratio 10 : 11 as exact (r = 1.1, Z = 1547, bound 1536.5 to 1557.5 from the half units 0.5 of 55 and 212, with 32 exact). Reading 2 takes the measured 1325 (r = 1.325^(1/3) = 1.098345, Z = 1573.43). The text states both, states that 1547 lies 8.4 below the lower end of the bound of reading 2 (1555.38 - 1547 = 8.38), and states that the two bounds meet only between 1555.4 and 1557.5. I recomputed the corners over 1000, 1321, 4, 55 and 212 (half unit 0.5 each, 32 exact): 1555.38 to 1591.63. This agrees. With 1000 held exact, 1558.32 to 1588.62, as the text says. The model of the computation is right: Z = 157/(r - 1) - 23 with 157 = 212 - 55 and 23 = 55 - 32, where 32 is the only exact input. Correct.

Jump bound. s_a = tau ln(D/(D - 2.1)) with tau = 50 x 3.5 and D = 50. I enumerated the corners over the half units of 3.5 (0.05), 50 (0.5, twice), 2.1 (0.05) and 3.5 s: 6.50 to 8.61 s. Agrees. The text says that the printed 3.5 s of Experiment 6 is not the duration of a 50-degree jump, and the check 50(1 - e^(-1/50)) = 0.990 is correct.

## 3. Numbers recomputed from the printed data

I recomputed about 250 printed numbers. They agree with the text, except those in B2 and B3.

Dates, weekdays, intervals and ages. I recomputed all with `datetime`. All agree: 27 June 1800 (Friday); Oct. 2, 16, 30 1801 (Fridays); 12 Nov. 1802 (Friday); 28 Jan. 1803 (Friday); 23 Dec. 1802 (Thursday); 8 Dec. 1802 (Wednesday), 15 days before the reading; 21 Oct. 1803 (Friday), 302 days after 23 Dec. 1802 and 266 days after 28 Jan. 1803; 36 days from 23 Dec. 1802 to 28 Jan. 1803; 22 Dec. 1803 (Thursday), 10 Jan. 1804 (Tuesday), 19 and 41 days; 24 Aug. 1804 (Friday), 26 Aug. 1804 (Sunday), 23 days to 16 Sept. 1804; 6 Nov. 1805 to 31 Dec. 1808 is 1151 days. The Republican date of Gay-Lussac's reading, 11 pluviose an X, is the book's conversion: day 131 of the year that began 23 Sept. 1801, which is Sunday 31 January 1802. It agrees. All dates are New Style; no weekday or age depends on Old Style.

Nitrous-oxide sums. With azote 5 and oxygen 6.5 (Thomson): 2 azote + oxygen = 16.5 (printed 16.5, difference 0, bound 2 x 1/2 + 0.05 + 0.05 = 1.1); azote + 2 oxygen = 18.0 (difference 1.5, bound 0.5 + 0.1 + 0.05 = 0.65, so 1.5 is outside). In the sum test of 1805: with the compositions of 1808, 7 of 12 equal their sum in the printed digits (the 5 that differ: nitrous gas +0.4, nitrous oxide +0.2, sulphuretted hydrogen +2.0, alcohol -1.2, sulphuric acid +5.5). Thomson's 13 sums of 1804 (9.8, line 1166; head row 73): as the symbol is drawn on p. 290 it looks like nitric acid (azote + 2 oxygen = 18.0 against the printed 16.5, difference 1.5, outside the bound 0.65), and then 12 of 13 sums equal the printed weights. With nitrous oxide read as 2 azote + oxygen (16.5), 13 of 13 equal. I recomputed the sums and they agree. The chapter states that this is a count of equalities of printed digits and carries no bound.

Modern values. The chapter gives no modern value of a constant, a mass or a ratio. It says so for the zeros (line 660), for money (line 1435) and for the ratio of oxygen to hydrogen (note [^99-4]). The only modern premise is the scale height K of 9.5 (N1 in section 7).

Problems and Solutions 9.1 to 9.9. I recomputed every part. All agree, among them: 9.1(c) 7.51 s and (d) 0.990; 9.2(b) 0.269, 0.209, 1.286 and (c) 0.2672 to 0.2707; 9.3(d) 372.61; 9.4(c) r = 1.09834, Z = 1573.4, shift 26.4, 1.7 per cent; 9.5(b) 7/31 = 0.2258, (d) 0.99981; 9.6(c) 38.65 and (d) -0.1, -2.1, +3.0 per cent; 9.7(a) 43.30, 60.43, 27.63 with Davy above by 0.75, 2.87, 1.87, (b) 42.78 to 43.81, (c) 45.45; 9.8(a) 19 and 41 days, (c) 18.0, 1.5, 0.65; 9.9(a) 35, 33, 26, (b) 1.2727 with 1.171 to 1.376, (c) 25.0 and 16.67 per cent with 22.81 to 27.27 and 15.29 to 18.07, (d) 1151 days. No Problem or Solution uses the comparison that B2 changes.

## 4. Scripts (run from `~\Downloads\my_history_book`, `python -X utf8 -I`)

| Script | Result |
|---|---|
| `units.py` | PASS (583 checks) |
| `ep91_numbers.py` | PASS (130) |
| `ep92_numbers.py` | PASS (70); lines 157 and 158 must change with B2 |
| `ep93_numbers.py` | PASS (119) |
| `ep94_numbers.py` | PASS (165) |
| `ep95_mixing.py` | PASS |
| `ep96_absorption.py` | PASS |
| `ep97_numbers.py` | PASS (192); line 271 asserts "11 of 13" and must change with B3 |
| `ep98_numbers.py` | PASS (113) |
| `ep99_numbers.py` | PASS (128) |
| `ep910_numbers.py` | PASS (65) |
| `problems.py` | PASS (88) |
| `symbol_scan.py` | "0 undeclared uses", PASS. It lists the letters {pi, d, Delta, delta, e, i} as operator letters (line 159), so it cannot see the two meanings of e (B1). |
| `xref_check.py` | PASS; it reports 20 equation numbers out of order in the text. That is information and not a failure. |

I did not run `assemble.py`, `add_figures.py`, `add_links.py`, `break_wide.py`, `build_html.py`, `ch09_copy_step6.py`, `figures.py` or `render_check.py`. They write files.

## 5. Records checked

- Dalton, *Memoirs of the Literary and Philosophical Society of Manchester*, vol. 5 part 2, archive.org item `bim_eighteenth-century_memoirs-of-the-literary-_literary-and-philosophic_1785_5`, page images n639 and n641 (leaves 639 and 641): p. 599 prints "1321 parts", "adding 4 parts for the corresponding expansion of glass", "325 parts increase upon 1000 from 55 to 212; or for 157 of the thermometric scale". P. 601 prints the cube roots of 1000 and 1325 with "(10 : 11, nearly)" and "1547 below the point at which water freezes", and Crawford's 1532. All agree with 9.4.
- Dalton, *A New System of Chemical Philosophy* part 1 (1808), archive.org item `b33286206_0001`, page image of p. 220 (leaf 236): "Soda and Potash ... are 28 and 42", "an atom of metal, 21, and one of oxygen, 7", "metal, 35, and one of oxygen, 7", "soda contains 75 per cent. metal and 25 oxygen; potash, 83.3 metal and 16.7 oxygen", and Davy's "for potash 17, and for soda 26 [or 20] parts in 100, and the smallest 13 and 19". The glyph 26 or 20 is not settled at the zoom that I used. The chapter says so (Not found item 8). The numbers 28, 42, 21, 35, 7, 25, 83.3 and 16.7 agree with 9.9 and Problem 9.9(c).
- I did not open the images of pp. 213 to 219 of 1808, the images of the Dalton paper of 1805 (pp. 248 to 287), or Henry's paper (OCR only in the chapter, as the chapter states). The numbers of 9.6 and 9.7 that rest on them I checked only against the code and the text.

## 6. Blocking defects (exact Old and New text)

### B1. The letter e has two meanings

N1 rule 1 says one symbol has one meaning. N1 rule 2 and N2 fix `e` as the force of vapour (chapter 4), and N1 says that the letter is not used for any other quantity. The chapter then uses `e` as Euler's number in 9.1 (lines 141, 143, 175, 181 and Solution 9.1 at line 1649) and in 9.5 (`1/e`, lines 830 and 1603). N6 declares neither use. `symbol_scan.py` reports "0 undeclared uses" because it lists `e` as an operator letter. Smallest repair: write Euler's number as upright `\mathrm{e}` and declare it in N1. No number changes.

Edits in `ch09/chapter09.md`:

1. Line 141.
Old: `the readings are in the ratio $(1 - e^{-s/\tau_{\rm S}})/(1 - e^{-s/\tau_{\rm L}})$`
New: `the readings are in the ratio $(1 - \mathrm{e}^{-s/\tau_{\rm S}})/(1 - \mathrm{e}^{-s/\tau_{\rm L}})$`

2. Line 143.
Old: `$$\lim_{s \to 0}\frac{1 - e^{-s/\tau_{\rm S}}}{1 - e^{-s/\tau_{\rm L}}} = \frac{\tau_{\rm L}}{\tau_{\rm S}} = \frac{13}{7}.$$`
New: `$$\lim_{s \to 0}\frac{1 - \mathrm{e}^{-s/\tau_{\rm S}}}{1 - \mathrm{e}^{-s/\tau_{\rm L}}} = \frac{\tau_{\rm L}}{\tau_{\rm S}} = \frac{13}{7}.$$`

3. Line 175.
Old: `$$x = \Delta t_{\rm a}\,\bigl(1 - e^{-s/\tau}\bigr). \tag{9.5a}$$`
New: `$$x = \Delta t_{\rm a}\,\bigl(1 - \mathrm{e}^{-s/\tau}\bigr). \tag{9.5a}$$`

4. Line 181.
Old: `gives $50\,(1 - e^{-1/50}) = 0.990$ degree, and one that lasts the 5 seconds`
New: `gives $50\,(1 - \mathrm{e}^{-1/50}) = 0.990$ degree, and one that lasts the 5 seconds`

5. Line 830.
Old: `falls to $1/e$ of its value. For a gas`
New: `falls to $1/\mathrm{e}$ of its value. For a gas`

6. Line 1603 (N6, row 9.5).
Old: `falls to $1/e$ of its value; $\gamma$`
New: `falls to $1/\mathrm{e}$ of its value; $\gamma$`

7. Line 1649 (Solution 9.1).
Old: `(d) $50\,(1 - e^{-1/50}) = 0.990$ degree.`
New: `(d) $50\,(1 - \mathrm{e}^{-1/50}) = 0.990$ degree.`

8. N1, after rule 7 (after line 1478), add rule 8.
New: `8. The upright letter $\mathrm{e}$ is Euler's number 2.71828, a constant as $\pi$ is. It stands in $\mathrm{e}^{x}$ (§9.1) and in $1/\mathrm{e}$ (§9.5), and nowhere else. The italic letter $e$ is the force of vapour of N2.`

9. In the sentence of N1 under "Symbols that were not kept" nothing changes.

Script: `code/ch09/symbol_scan.py` line 159: remove `"e"` from `OPS`, and let the scan accept `\mathrm{e}` as the constant. The scan then reports any italic `e` that is followed by `^` or that stands in `1/e`.

### B2. The printed whole number 21 per cent is compared as an exact number

Section 9.2 (line 366) says that 21/100 "lies outside both ranges", "above the 1805 range by 0.0006". The printed 21 is a whole number, so its half unit is 0.5 per cent and its box is 0.205 to 0.215. Section 9.5 (line 828) uses this box ("the printed 21 has the box 20.5 to 21.5") and concludes that the tables agree with the printed 21. The two sections give opposite answers for the same pair of numbers. The method (d) of the book needs the half unit of every printed input, and the 21 is a printed input. With the box, the whole 1805 range (0.2090 to 0.2094) lies inside 0.205 to 0.215, and the box lies below the 1801 range (0.2672 to 0.2707) by 0.2672 - 0.215 = 0.0522. The other results of 9.2 (the two bounds, the gap 0.058, the ratio 1.286) do not change.

Edits in `ch09/chapter09.md`:

1. Line 366.
Old: `is $21/100$, and it lies outside both ranges: it is above the 1805 range by 0.0006, and below the 1801 range <!-- code: code/ch09/ep92_numbers.py §E -->. Gap: the 1801 numbers are "at a medium" and the page prints no result of any eudiometer, so the book does not say which share is the more accurate, and the 1805 value 0.209 is not the printed 21 per cent.`
New: `is a whole number. Its half unit is 0.5 per cent, and its box is 0.205 to 0.215. This box contains the whole 1805 range, and it lies below the 1801 range by 0.0522 <!-- code: code/ch09/ep92_numbers.py §E -->. Gap: the 1801 numbers are "at a medium" and the page prints no result of any eudiometer, so the book does not say which share is the more accurate. The 1805 value 0.209 lies inside the box of the printed 21 per cent, as 9.5 shows.`

2. Line 361 (caption of Fig. 9.5).
Old: `and the 21 per cent by volume that the paper of 1805 prints (dashed line) is 0.0006 above the 1805 bound and below the 1801 bound.`
New: `and the 21 per cent by volume that the paper of 1805 prints (dashed line; the box of its half unit is 0.205 to 0.215) contains the 1805 bound and lies below the 1801 bound.`

3. Line 1562 (N4 row).
Old: `0.2672 to 0.2707; 21/100 lies outside. For 1805 the inputs 23.36 and 6.18 (0.005 each) give 0.2090 to 0.2094 <!--`
New: `0.2672 to 0.2707; the box 0.205 to 0.215 of the printed 21 per cent lies below it. For 1805 the inputs 23.36 and 6.18 (0.005 each) give 0.2090 to 0.2094, which is inside that box <!--`

Scripts and generated files that carry the old sentence:
- `code/ch09/ep92_numbers.py` line 157: replace with `truth("E the box of the printed 21 per cent, 0.205 to 0.215, lies below the 1801 bound", F(215, 1000) < lo1)`. Line 158: replace with `truth("E the box 0.205 to 0.215 contains the 1805 bound", F(205, 1000) <= lo5 and hi5 <= F(215, 1000))`.
- `code/ch09/figures.py` line 216: the check `near(0.21 - hi5, 0.0006, ...)` and the `printed("it is above the 1805 range by 0.0006")` must follow the new sentence of the caption.
- `ch09/FIGURES.md` line 54 and `ch09/chapter09.html` lines 517, 521 are regenerated by the build.

### B3. The count "11 of 13" omits alcohol without saying so

Line 1057: the second set of compositions "takes sulphur on 1:1 and 1:2 ... and adds phosphuretted hydrogen ... and sulphureous acid ...; of its 13 entries, 11 equal their sum". The first set has 12 entries. 12 + 2 = 14. The script (`ep97_numbers.py`, lines 238 to 242, list COMP13) leaves out alcohol (3 carbone + hydrogen, sum 13.9 against the printed 15.1, difference -1.2) and does not say why. A reader who adds 12 and 2 cannot reach 13. With alcohol the count is 11 of 14 and three entries differ. The same count stands in the head table (line 72) and in the note of 9.7 (line 1543), and `ep97_numbers.py` line 271 asserts it.

Edits in `ch09/chapter09.md`:

1. Line 1057.
Old: `of its 13 entries, 11 equal their sum in the printed digits, and only nitrous gas and nitrous oxide differ. Zero is outside the interval for nitrous gas alone <!-- code: code/ch09/ep97_numbers.py §E -->. The two counts, 7 of 12 and 11 of 13, rest on two sets of assumed compositions, and a count of equalities does not choose between them.[^97-9]`
New: `it leaves out alcohol, which has no sulphur and which differs by -1.2 in both sets, and so it has 13 entries. Of these 13, 11 equal their sum in the printed digits, and only nitrous gas and nitrous oxide differ. With alcohol put back the count is 11 of 14 and three entries differ. Zero is outside the interval for nitrous gas alone among the 13 <!-- code: code/ch09/ep97_numbers.py §E -->. The two counts, 7 of 12 and 11 of 13, rest on two sets of assumed compositions with different entries, and a count of equalities does not choose between them.[^97-9]`

2. Line 72 (head table, row (9.290) to (9.303)).
Old: `against sulphur on 1:1 and 1:2 (11 of 13);`
New: `against sulphur on 1:1 and 1:2 (11 of 13, alcohol left out);`

3. Line 1543 (note).
Old: `**11 of 13** equal with sulphur on 1:1 and 1:2.`
New: `**11 of 13** equal with sulphur on 1:1 and 1:2, with alcohol left out (11 of 14 with it).`

Script: `code/ch09/ep97_numbers.py`, after line 271, add `chk("E with alcohol put back: 11 of 14 equal", len(ex13), 11)` for a list `COMP13 + [alcohol]`, built from the entry of COMP08.

## 7. Non-blocking items

- N1. Section 9.5, lines 830 and 836, note [^95-7]: the scale heights K = 5.0, 5.2 and 5.5 miles and the isothermal premise have no cited table. The text labels them "assumption: the scale height is not Dalton's" and calls the result a sensitivity, so the finding "does not decide between the three values of K" stands for any K. Better wording at line 836: "K = 5.0, 5.2 and 5.5 miles are three trial values of this book and are not taken from a table; the computation holds for any K." For reference, H = RT/(Mg) with the standard values of R, M and g gives 5.0 miles at 275 K and 5.5 miles at 302 K. Cite a source for that if the sentence is added.
- N2. Section 9.2, line 366 and N4: after B2 the sentence "the 1805 value 0.209 is not the printed 21 per cent" becomes "lies inside the box". The unit of the share (a fraction of 1, not per cent) changes between 0.209 and 20.92 per cent in 9.2 and 9.5. State it once in 9.5.
- N3. Section 9.4 line 638: the table row 635 ("unit 1000 held exact") and the row 634 differ by the half unit of 1000 only. The text names the difference. A reader may ask why the 1000 has a half unit: add "(the printed 1000 is a whole number)" at row 634.
- N4. Section 9.6 line 910: "17 per cent needs y = 1/9.18" and the range "1/10.09 to 1/8.22" agree with my solution of s(y) = 16.5 and 17.5. The sentence "the comparison shows that the numbers of the print do not agree with this book's reading" is correct as a statement about the reading. No change; I note that the printed fraction is a doubtful glyph (Not found item 5).
- N5. Page 220 of 1808: the glyph of Davy's soda figure (26 or 20) is not settled at the zoom that I used. No change to the text, which already says so.
- N6. `xref_check.py` prints 20 equation numbers out of order (9.31 after 9.34, 9.370 before 9.372 to 9.375, and so on). They follow the order of the argument. No change needed; mention it in the handoff so that stage V of a later chapter does not count it as a failure.

## 8. Overall axis P

The proofs are correct. Every Layer 1 gap is named and every Layer 2 states its assumptions. Every uncertainty bound that I rebuilt from the half units of all printed inputs agrees, including the zero of heat (1555.38 to 1591.63), the jump (6.50 to 8.61 s), the share of oxygen of 9.6 (37.94 to 39.36), Henry's nine boxes and the nitrous-oxide sums. The two defects of substance (B2, B3) are statements about a comparison and a count, not about a computation. Apply B1 to B3 and the scripts, then rerun `ep92_numbers.py`, `ep97_numbers.py`, `symbol_scan.py`, `figures.py` and the build.
