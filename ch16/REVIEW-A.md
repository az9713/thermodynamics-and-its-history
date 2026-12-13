# Chapter 16, Stage V reviewer V-A: axis P (proof completeness) and the numbers

Reviewer: V-A. File reviewed: `ch16/chapter16.md` (the head, sections 16.1 to 16.6, notation blocks N1 to N6, Not found, Problems 16.1 to 16.6, Solutions, and notes 160-1 to 166-4). Line numbers are the line numbers of that file as the Read tool counts them (blank lines included). Date of review: 2026-12-13. Form: `ch15/REVIEW-A.md` and `ch03/REVIEW-A.md`. No page image was opened.

**Score on axis P: 3. Verdict: FAIL, until blocking defect B1 is repaired. Blocking defects: 1. Non-blocking items: 14 (N1 to N14).**

The score rests on the sample in section 8: r = 10/10 = 1.0 and g = 1/10 = 0.1 (the gap is B1). After B1 the sample has g = 0, which is score 4. All numbers that I recomputed agree with the chapter, except the items N2 to N11. Each of those items is one unit in the last printed place, a wrong ratio order or a missing code line. None of them changes a conclusion of the chapter. The two values 132.95 and 132.58 of (16.66) have no code in this chapter (N8).

## 0. Method

1. I read `PIPELINE.md` (Stage V) and `HANDOFF.md` lines 1 to 75, then `chapter16.md` from line 1 to the end in slices of at most 300 lines.
2. For every result with a proof I wrote the steps in my own words and asked three questions. Is the step stated? Does it follow from the earlier steps? Is each assumption named?
3. I wrote three scratch scripts of my own from the printed numbers, not from the chapter code. They are in `~/AppData/Local/Temp/claude/s/ch16/`: `rA1.py` (weekdays, day counts, Table I and II sums, readings of the absolute scale), `rA2.py` (row 1 by hand, the 24 rows, all 231 rows), `rA3.py` (the Note of 1848, James Thomson, the test of 1850, modern values, the notes of 1851 and 1881). `rA4.py` to `rA6.py` redo the Table III column and the 135.7 test.
4. I reran the chapter scripts that write nothing (section 4). I did not run `figures.py`, `assemble.py`, `add_*`, `build_html`, `break_wide` or `render_check`.

## 1. Results and proofs: verdicts

| Item | Lines | My check | Verdict |
|---|---|---|---|
| (16.3a), (16.3b) Carnot's theorem as used; the effects add | 133 to 137 | Four steps. Each step is stated. The assumption "the body at b keeps no effect" is named. Gap G1 (the addition is not in the print) is named. | Correct |
| (16.3c) the function $\Phi$ | 139 to 140 | The step "with $b=a$ in (16.3b)" is outside the stated range $c<b<a$. See N1. The result $F(a,b)=\Phi(a)-\Phi(b)$ follows. | Correct, with N1 |
| (16.126) the doubt in the Account | 353 | Quotations agree with the section notes. The count "four places" does not agree with the five pages listed. See N10. | Correct, with N10 |
| (16.66) the test of 135.7 | 250 | $435.695/3.2808=132.8015$; $-2.14$ per cent; $79\times132.80=10\,491$ (1.95 per cent below 10 700); $135.7\times3.2808=445.2$ (2.18 per cent above 435.695). All agree. The values 132.95 and 132.58 have no code here. See N8. | Correct, with N8 |
| Scale readings of 1848 against the formula of 1881 (16.5) | `rA1.py` | $\theta(t)=100\,\mathrm{II}(t)/\mathrm{II}(100)$ against the formula: $-0.595$ at 50°, $+1.570$ at 150°, $+4.340$ at 200°, $+6.601$ at 230°. Agree with (16.309). | Correct |
| (16.183) row 1 by hand | 513 to 522 | $dp=0.34\times2.7896=0.948464$; $k$ mean 0.191236; $\sigma=5.056\times10^{-6}$; $\mu=4.95963$. Agrees with 4.9596. | Correct |
| (16.184) the 24 rows; all 231 rows | 524 to 531 | Largest difference 0.00476 at row 21; five rows over 0.0015 (21, 31, 81, 91, 111); with $c_3=0$ rows 121 to 231 differ by 0.0032 to 0.0272; all 231 rows: largest 0.01466 at row 100. All agree. The "mean difference" is not defined. See N3. | Correct, with N3 |
| (16.182c) weight of water, effect of $\sigma$ | 502, 531 | Dropping $\sigma$ moves $\mu$ in row 1 from 4.959629 to 4.959654, that is 0.0005 per cent. The text has "less than 0.06 per cent". See N2. | Correct, with N2 |
| Table II sums, three misprints | 701 | $\sum$ of 231 rows $=885.004$. Rows 123, 133, 146 differ by $-0.600$, $+0.040$, $-0.050$. Agree. | Correct |
| (16.208) Fowey Consols chain, items 1 to 7 | 610 to 616 | 125 089 000/94 = 1 330 734; /8.5 = 156 556.9; /618 = 253.33; $\mathrm{II}(140)-\mathrm{II}(30)=439.923$; 57.5 per cent. Agree. The ratio 57.58 is 57.585 on the rounded 253.33. See N6. | Correct, with N6 |
| (16.209) chain in Layer 2 | 618 | $J=778.17\times1.8=1400.7$; $J(1-303.15/413.15)=372.9$; 440 is 18.0 per cent above; $J\ln(413.15/303.15)=433.7$; 440 is 1.4 per cent above; 253/372.9 = 67.8 per cent. Agree. See N7. | Correct, with N7 |
| (16.191), (16.192), (16.193) Tables A and B | 620 to 655 | Every line recomputed (see section 3). Truncations at 156,556, 111·3, 8·6 confirmed. $\lambda(121)+91=612.58$. | Correct |
| (16.194) table of §51 | 659 to 661 | Ratio 1577.8/1357.1 = 1.163. 1357.1 is 3.1 per cent below $J$; 1577.8 is 12.6 per cent above $J$. Agree. | Correct |
| (16.195) Joule's three numbers | 663 | 820, 814, 760 times 1.8 give 1476, 1465.2, 1368. The percentages against 1400.7 are in the wrong order. See N5. | Correct, with N5 |
| (16.196) compression formulas (8) to (12) | 672 | Each step stated and follows: $dq$, $Q$, $W$, $W/Q=\mu(1+Et)/E$, $B=A+E^2p/(\mu(1+Et)^2)$. The conditions (Boyle, Gay-Lussac, one $E$) are named. | Correct |
| (16.197) Table III, three flags | 676 to 679 | Flag 1: $-0.53$, $-2.24$, $-6.47$, $-10.98$ per cent at 100°, 150°, 200°, 230°. Flag 1 is below the formula from 20° in every row (`rA4.py`). The inverse at 230° is 12.33 per cent, not 12.4. See N4. Flag 2: $12.832=2.7896\times4.600$ ($12.83216$). | Correct, with N4 |
| (16.253) the thin cycle, $dT/dp=\Delta v/(\mu r)$ | 745 to 749 | Six steps. Each step is stated. Net work $=P\Delta v-(P-dP)\Delta v'+P(\Delta v'-\Delta v)+O(dT^2)=dP\,\Delta v'$. The sign for ice is right: $\Delta v<0$, so $dT/dp<0$. The bound of step (5) is stated. The conditions (a) to (c) are named. | Correct |
| (16.256) the sign of the lowering | 727 | Condition (b) names the water only. Steps (2) and (4) need the same premise for the air-engine. See B1. | **Defect B1** |
| (16.241) James Thomson's derivation | 735 to 737 | $0.087/(4925\times4.97)=3.5543\times10^{-6}$; $\times2120=0.007535$; the print has $0.00000355\times2120=0.007526$. Agree. | Correct |
| (16.242) one atmosphere | 739 | $760\times2.7896=2120.096$; $760/25.4=29.921$; 2120 is 0.18 per cent above 2116.2. Agree. | Correct |
| (16.243) the three inputs G4 to G6 | 741 | 4925/62.42 = 78.90; 62.42/1.087 = 57.42; 4536.5 at 79 per pound; lowering 0.008181 (8.6 per cent above 0.007535, 8.5 above 0.00754); $(3\times4.960-4.946)/2=4.967$. See N9. | Correct, with N9 |
| (16.259), (16.260) modern values | 753, 755 | $W/(QJ)=2.67\times10^{-5}$; $J/273.15=5.128$; 4.97 is 3.1 per cent below; 0.007303 is 3.1 per cent below 0.007535; modern slope 0.00753 (0.00752); inputs $-4.1$, $-3.1$, $-1.0$ per cent; product ratio 0.9993; with 2120, 1.0011. Agree. | Correct |
| (16.308) formula of 1881 | 910 to 914 | The formula $\theta=100(\log t-\log 273)/(\log 373-\log 273)$ gives 0 at 273 and 100 at 373. The condition "$t$ is the reading of 1854" is named. | Correct |
| (16.309) slopes | 916 | Formula slopes 1.17364 and 0.85899; table slopes 1.14002 and 0.87974. $\mu(1+t/273)$ rises 5.4 per cent from 0° to 100°. See N11. | Correct, with N11 |
| (16.310) density of steam | 918 | $0.036869\times16.01846=0.59058$; 1/0.59058 = 1.6932; 1.69076 is 0.14 per cent below. Spread 0.31 per cent. Agree. | Correct |
| Problems and Solutions 16.1 to 16.6 | end matter | `problems.py` PASS (37 checks). I checked the weekdays and day counts of the problems by `rA1.py`. | Correct |

## 2. The known items

| Item | My check | Verdict |
|---|---|---|
| 135.7 against 136.06 and 132.80 | 446.4/3.2808 = 136.064 (0.27 per cent above 135.7); 435.695/3.2808 = 132.801 ($-2.14$ per cent). The sum of the five terms 99.8 + 94.2 + 88.8 + 83.9 + 79.7 is 446.4. | Agree |
| 10 700 against $79\times135.7$ | $79\times135.7=10\,720.3$; 10 700 is 0.19 per cent below. | Agree |
| 35 100 against $10\,700\times3.2808$ | 35 104.6; 35 100 is 0.013 per cent below. | Agree |
| James Thomson 0.0075 | 0.007535 (see above). | Agree |
| Test of 1850: 7½ and 16½ divisions at 8.1 and 16.8 atmospheres | Observed $7.5/71=0.1056$ and $16.5/71=0.2324$ °F; theory $0.0135\,n$ gives 0.1094 and 0.2268; differences $-0.0037$ and $+0.0056$ (−3.4 and +2.5 per cent). Bands for 1/68 to 1/75: 0.1000 to 0.1103 and 0.2200 to 0.2426. Agree with N4 row 5. | Agree |
| Letter of 31 January 1850: .25 degree for 10 atmospheres | $0.025$ per atmosphere is 3.3 times 0.0075 and 1.9 times 0.0135. Agree with N3. | Agree |
| Notes of 1851: $377.1=0.2713\times1390$; $253=0.1820\times1390$ | 377.107 and 252.98. $1/5.49=0.18215$; $1390/5.49=253.19$. Agree. | Agree |
| Weekdays (44 dates in the text) | All 44 agree. One date of my own list failed because my list was wrong (23 June 1847 is a Wednesday); the chapter prints no weekday for it. | Agree |
| Day counts (35 counts) | All 35 agree: 11 135, 384, 11 995, 11 193, 8745, 8112, 12 356, 10 735, 861 and the others. | Agree |
| The year 1892 of the peerage | Tuesday 23 February and Thursday 25 February occur in 1892. The years 1890 to 1894 give no other Tuesday on 23 February (1890 Sunday, 1891 Monday, 1893 Thursday, 1894 Friday). The chapter states the range and that the year rests on the fit. See N12. | Agree |
| Age of the father, 62 years from 13 November 1786 to 13 November 1848 | Agrees. | Agree |
| Five values of $\mu$ of chapter 17 | 4.967, 4.337, 3.833, 3.487, 3.247 at 0°, 50°, 100°, 150°, 200°. Agree. | Agree |

## 3. Measured findings: what is missing

I used the four columns of the ch03 form. The method of each finding is in N4 of the chapter.

| Finding | Equation | Data | Uncertainty and method | N4 row | Verdict |
|---|---|---|---|---|---|
| 135.7 of the Note of 1848 | $\mathrm{II}(100)/3.2808$ | One number; no inputs printed | The test uses the table of 1849 and a factor that the print of 1848 does not give. The text says so. | Row 1 | Complete. The values 132.95 and 132.58 have no code line (N8). |
| Table I, 231 rows | $\mu=(1-\sigma)(dp/dt)/k$ | Regnault's pressures, $\lambda$, density formula | The chapter gives row 1, 24 rows, all rows, and the effect of the cubic term. The effect of $\sigma$ is stated too large (N2). | Row 2 | Complete, with N2 and N3 |
| Fowey Consols, 57½ per cent | chain of seven items | Print | Three reports (57½, 64½, 67) put side by side; the cause of each difference is stated. | Row 3 | Complete |
| James Thomson, 0.0075 | $0.087p/(4925\times4.97)$ | 4925 and 1.087 without a source | The gaps G4 to G6 are named. The reading of 4925 as the heat for the mass of one cubic foot of water is marked as the book's. | Row 4 | Complete |
| Test of 1850, two readings | $0.0135\,n$ against $k/71$ | 7½ and 16½ divisions; "·106" and "·232" | No repeats and no printed gauge calibration. The text says so. | Row 5 | Complete |
| Table III coefficients | $(1-\sigma)/k$ | Print p. 563 | Three flags. The text does not decide among causes. | none | The flag is in (16.197) and in N3. N4 has no row for Table III. This is not a defect: the finding is a flag on a print, not a measurement of the book. |
| Table of §51 | $\mu(1+Et)/E$ | Table I | Row 160° and the rise are given with numbers. | none | Same remark as Table III. |

## 4. Scripts

All runs used `python -X utf8 -I` from ROOT. Each run wrote no file.

| Script | Result |
|---|---|
| `code/ch16/units.py` | PASS (297 checks) |
| `code/ch16/ep161_numbers.py` | PASS (102) |
| `code/ch16/ep162_numbers.py` | PASS (42) |
| `code/ch16/ep163_numbers.py` | PASS (65) |
| `code/ch16/ep164_numbers.py` | PASS (404) |
| `code/ch16/ep165_numbers.py` | PASS (84) |
| `code/ch16/ep166_numbers.py` | PASS (45) |
| `code/ch16/xref_check.py` | PASS: 59 citations of (16.1) to (16.60); 19 numbers out of order, the same 19 as N5 lists |
| `code/ch16/symbol_scan.py` | PASS: 0 undeclared uses |
| `code/ch16/problems.py` | PASS (37 checks) |
| `code/ch16/figures.py` | Not run (it writes SVG files) |

My scratch scripts `rA1.py` to `rA6.py` agree with the chapter except the items N2 to N11. A script that passes does not test the text. The case is N4: `ep164_numbers.py` line 306 (check K5) has a tolerance of 0.3 and passes on 12.4, and the exact value is 12.33. The script does not read `chapter16.md`.

## 5. Page images compared

None. I did not open an image. Every statement "read on the image" is taken from the text, and I did not test it. The chapter marks which pages it read on an image and which it read as machine text; I relied on that mark.

## 6. Blocking defects

**B1. Line 727, (16.256): the premise of Carnot for the air-engine is not named (gap type (b), an assumption used and not named).** Conditions (a) to (c) name Carnot's premise only for the water ("the heat that the water gives out on freezing is equal to the heat that the ice takes in on melting"). Step (2) puts the same heat $q$ both into the air at $T_2$ and out of the air at $T_1$. Step (4) uses it again: "the lake has gained $q$ (compression) and lost $q$ (melting)". For the ideal gas the heats are not equal: the heat out at $T_1$ is $nRT_1\ln(V_i/V_f)$ and the heat in at $T_2$ is $nRT_2\ln(V_i/V_f)$ (ratio $T_1/T_2$; for a lowering of 0.075 degree at 273.15 K it is 1.00027). The proof is valid only under the premise that heat is conserved in the air-engine. This is the premise that the chapter itself marks as false in (16.259). The sentence at the end of line 727 says that the print states (a), and states (b) only in the footnote of p. 578. The footnote of p. 578 is about the water (Process 3). The print states the equality for the air at p. 576 ("exactly the same amount of heat") for two strokes at one temperature only, not for two temperatures.

- Old (condition (b)): "(b) The heat that the water gives out on freezing is equal to the heat that the ice takes in on melting (premise of Carnot; gap G3)."
- New: "(b) Heat is conserved in each engine (premise of Carnot; gap G3). For the ice-engine: the heat that the water gives out on freezing equals the heat that the ice takes in on melting. For the air-engine: the heat that the air gives out at $T_1$ in compression equals the heat that it takes in at $T_2$ in expansion. For the ideal gas the second equality is false in the modern theory (the heats are $nRT_1\ln(V_i/V_f)$ and $nRT_2\ln(V_i/V_f)$); the proof is a proof inside the theory of Carnot and not a proof of the modern theory."
- Old (end of line 727): "of which the print states (a) and states (b) only in the footnote of p. 578."
- New: "of which the print states (a) and states the water half of (b) in the footnote of p. 578. The air half of (b) is stated only for two strokes at one temperature (p. 576), and it is not stated for the two temperatures $T_1$ and $T_2$ that step (2) uses (gap G8)."
- Also add the gap G8 to the list of gaps at line 725: "Gap G8: the heat that the air takes in at $T_2$ is taken equal to the heat that it gives out at $T_1$; the print states this for one temperature only."

## 7. Non-blocking items

- **N1. Line 139, (16.3c).** The step "with $b=a$ in (16.3b)" uses a case that (16.3b) excludes ($c<b<a$ at line 135). Fix: replace "With $b=a$ in (16.3b), $F(a,a)=F(a,a)+F(a,a)$, so $F(a,a)=0$." with "A fall of no degrees gives no effect: $F(a,a)=0$ by definition. This is also the limit of (16.3b) for $b\to a$." Then $\Phi(0)=F(0,0)=0$ is the same convention.
- **N2. Lines 502 and 531.** "the change in $\mu$ from dropping $\sigma$ is less than 0.06 per cent in row 1" and "changes row 1 by less than 0.06 per cent". The value is 0.0005 per cent ($\sigma=5.056\times10^{-6}$; $\mu$ from 4.959629 to 4.959654). The bound is true and about 100 times too large. Fix: write "0.0005 per cent" in both places.
- **N3. Line 529.** "the mean difference is below 0.0005". The signed mean difference over 231 rows is $2.3\times10^{-5}$; the mean absolute difference is 0.0012. The text does not say which. Fix: "the mean difference (signed) is 0.00002 and the mean absolute difference is 0.0012".
- **N4. Line 678 and `ep164_numbers.py` line 306 (check K5).** "the formula is 12.4 per cent above the print at 230°". The print is 10.98 per cent below the formula; the inverse is $1/(1-0.1098)-1=12.33$ per cent. The 12.4 comes from the rounded 11.0. Fix: write 12.3 in the text, and in K5 replace 12.4 by 12.3 with tolerance 0.05.
- **N5. Line 663.** "the three numbers are $-2.3$, $+4.6$ and $+5.4$ per cent" follows the list "820, 814, 760" and the order of the numbers 1476, 1465, 1368. The order is reversed. Fix: "$+5.4$, $+4.6$ and $-2.3$ per cent" (1476 is 5.4 above 1400.7; 1465.2 is 4.6 above; 1368 is 2.3 below).
- **N6. Lines 616, 644 and 989.** The ratio is 57.58 per cent at lines 616 and 644 and 57.59 per cent at line 989. $253.33/439.923=57.585$; the unrounded chain $253.3283/439.923=57.5847$. Fix: use "57.58 per cent (253.3283/439.923)" in all three places and change 57.59 at line 989.
- **N7. Line 618.** "This is the reason, in the arithmetic, for the difference between the percentages ... (57½) and ... (67 per cent)". The Layer 2 duty gives 67.8 per cent (253/372.9), and the print of 1851 gives 67.1 (253/377). The duty 372.9 is 1.1 per cent below 377.1. Fix: replace "This is the reason, in the arithmetic, for" with "This accounts in size for", and add "The Layer 2 duty gives 67.8 per cent and the note of 1851 gives 67.1 per cent; the 0.7 points that remain are not explained here."
- **N8. Lines 250, 981 and 987.** The values 132.95 and 132.58 of "two recomputations that the book made" have no code in this chapter. `units.py` §2 only checks that both lie within 0.3 of 132.80; `ep162_numbers.py` line 96 says they are not repeated. My own recomputation (`rA5.py`, `rA6.py`) from Regnault's pressures gives 132.55 to 133.02, depending on the factor for mercury (13.5951 or 13.6200 kilograms per square metre for 1 mm) and on the density of steam at 100°. It gives 132.58 (132.577) for 13.5951 and 1/1.6935. It does not give 132.95. Fix: add one script that computes both values and names the inputs, or state in (16.66) the inputs of each value.
- **N9. Line 741, (16.243).** (a) "8.6 per cent above 0.00754" is 8.5 per cent above 0.00754 (0.008181/0.00754 = 1.0851); it is 8.6 above 0.007535 (1.0858). Fix: "8.6 per cent above 0.007535". (b) The sentence "The print's words 'a cubic foot of ice' are therefore not the mass of the stroke; the number is the mass of the stroke." has no sense. Fix: "The mass of the stroke is the mass that makes one cubic foot of water. The words 'a cubic foot of ice' of the print do not state it."
- **N10. Line 353, (16.126).** "it prints its doubt in four places", and the list has five pages: p. 543, p. 545, p. 547, p. 551, p. 564. Fix: "in five places (pp. 543, 545, 547, 551 and 564)", and in (iii) "The two places" stays.
- **N11. Line 916, (16.309).** The slopes are 1.1736 and 0.8590 (100/(273 ln(373/273)) = 1.17364; 100/(373 ln(373/273)) = 0.85899), not 1.1737 and 0.8591. "3.0 per cent above the table at 0°" is 2.9 per cent (1.17364/1.14002 = 1.0295, and 2.95 on the unrounded values rounds down from 1.02949); "2.4 per cent below at 100°" is right (0.85899/0.87974 = 0.9764). Fix: write 1.1736, 0.8590, 2.9 per cent. Also check `ep166_numbers.py` §C for the printed digits.
- **N12. Line 922, the year 1892.** The text gives the range 1890 to 1894 and does not say why this range. In the years 1860 to 1900, 23 February is a Tuesday in 1864, 1869, 1875, 1886, 1892 and 1897. Fix: state why the range 1890 to 1894 was chosen, and add "the weekdays alone also fit 1864, 1869, 1875, 1886 and 1897".
- **N13. Line 741.** "Table I has no row at 0°. Row 1 is 4.960, row 2 is 4.946": the value 4.967 at 0° is a linear extrapolation from two rows, $(3\times4.960-4.946)/2$. The text calls it "the extension of the table to 0°". Fix: add "by a linear extrapolation from rows 1 and 2" at the first use (line 707, "(section 16.4, (16.188))"). This is a label, not a number.
- **N14. N4 of the chapter (lines 985 to 991).** N4 has rows for five findings and none for Table III or the table of §51. The chapter treats both as flags on a print. Fix: add one row for each: "Table III coefficients: $(1-\sigma)/k$ recomputed at 24 rows; below the formula by 0.53, 2.24, 6.47 and 10.98 per cent at 100°, 150°, 200° and 230°; [derivation with data of other persons]" and "Table of §51: 24 values recomputed; 23 agree within 0.25 foot-pound; row 160° 1489.2 against 1487.0".

## 8. Overall, axis P

Sample of 10, taken by a rule fixed before the count: the first ten results with a proof in the order of the text: (16.3a), (16.3b), (16.3c), (16.126), (16.183), (16.196), (16.253), (16.256), (16.241) and (16.308).

Gaps in the sample:
- (16.256): 1, type (b), the premise for the air-engine (B1).
- The other nine: 0. I derived (16.3b), (16.3c), (16.196), (16.253) and (16.241) again without the text and compared; none has a wrong step. For (16.183) I recomputed the numbers by hand and in Python. For (16.126) and (16.308) I compared the quotations with the notes of the chapter, and I did not open a page image.

All ten have a derivation or an account of the measurement in the book, so $r=1$. $g=1/10=0.1$. Over the whole chapter I found one gap in the proofs that I read (B1). I did not count the derived results of the whole chapter, so I give no rate for it. The items N1 to N14 are a convention not stated (N1), a bound or a mean not defined (N2, N3), numbers wrong in the last place or in order (N4 to N6, N9, N11), a claim stronger than the numbers (N7), a missing code line (N8), a count (N10), a range not explained (N12) and two labels (N13, N14).

Score: 3 ($r=1$, $g=0.1\le2$, not 4 because $g>0$). After B1 the sample has $g=0$, which is score 4.

Verdict for axis P: **FAIL**, until B1 is repaired. B1 is one unstated premise in a proof. It is the premise that (16.259) later marks as false in the modern theory, so the repair adds one sentence and one gap number and does not change any number.

What works:
- The two-layer form is applied with named gaps. The proof of (16.253) has six steps, each stated, with the order of the error stated.
- The chapter finds the faults of its sources and does not correct them silently: three misprints of Table II, the "3½ temperatures" of p. 571, "131" for 121 of p. 572, the slip "Process 2" of p. 578, the truncations of Table A, the row 160° of §51.
- The chapter marks the modern values as values of this book each time, and it states that the agreement of 0.0075 with the modern slope is a cancellation of errors of 1 to 4 per cent (0.9994 for the product, 1.0011 with the pressure).
- All 44 weekdays and all 35 day counts that I recomputed agree.
- Ten scripts pass: 1039 checks in `units.py` and the six `ep16*_numbers.py` scripts together, and 37 checks of the Solutions.

Blocking: 1. Non-blocking: 14.

## What I did not do

- I did not open a page image or any file of `img/`. I did not check an OCR or "machine text" quotation against a page.
- I did not run `figures.py`, `assemble.py`, `add_*`, `build_html`, `break_wide` or `render_check`. I did not read `chapter16.html`; I read `chapter16.md` only.
- I did not read `EVIDENCE.md` PART 21 line by line. I checked the lines that the numbers above cite (for example lines 56852 to 56866 for James Thomson).
- I did not recompute Table III beyond the coefficient column and the pressure column (flags 1 and 2). I did not test the entry 0.3310 at 220° of flag 3.
- I did not recompute the figure values (Fig. 16.15, Fig. 16.18) other than by the numbers in their captions.
- I did not check the 1881 and 1851 quotations against the reprint, only against the notes of the chapter.
