# Chapter 14, Stage V reviewer V-A: axis P (proof completeness) and the numbers

Reviewer: V-A. File reviewed: `ch14/chapter14.md` (all sections 14.1 to 14.10, N1 to N6, Not found, Problems, Solutions, notes). Date of review: 2026-12-13.

**Score on axis P: 4. Verdict: PASS. Blocking defects: 0. Non-blocking items: 9 (N1 to N9).**

The score rests on the sample in section 8: r = 10/10 = 1.0 and g = 0 unnamed gaps per derived result. One doubt on the score is in section 8. It does not change the verdict.

## 0. Method

1. I read the whole chapter in slices. I gave 14.2 to 14.10 a real reading, including the middle parts the assembly agent did not read.
2. I recomputed the numbers with my own scripts, written from the text and not from the chapter code. The scripts are `rA1.py` to `rA5.py` in `~/AppData/Local/Temp/claude/s/ch14/review-a/`. They cover about 330 printed numbers.
3. I reran the chapter scripts that write nothing (section 4).
4. I viewed 3 page images (section 5).
5. I did not edit the chapter. I did not commit.

## 1. Results and proofs: verdicts

| Item | Where | My check | Verdict |
|---|---|---|---|
| Formula of series 1, barometric factor (14.39), (14.41) | 14.2 | re-derived, numbers recomputed | agrees |
| Real-gas model (14.44), (14.45) | 14.2 | re-derived; the sign of the result needs B(100 degrees) of air | gap named by the chapter (Not found item 2); not counted |
| Humid-air weighing, litre of air (14.95) to (14.103), (14.106) | 14.3 | recomputed | agrees (one tiny item, N2) |
| Mercury dilatation and thermometer rescaling (14.112) to (14.114), (14.116) | 14.3 | recomputed | agrees (N1) |
| Day counting (14.154); boiler stresses (14.158), (14.159) | 14.4 | recomputed | agrees |
| Weekday and day counts of the whole chapter | all | 40 counts recomputed | agree |
| Five-exponential lemma (14.299) and the solutions of (E), (D), (F), (H) (14.300) to (14.302) | 14.6 | solved again with my own code; (H) gives 0,91; 54,91; 760,001; 4651,6; 17390,4; 20926,4 mm | agrees |
| Slope of (H) at 100 degrees, 27,189 mm per degree; 760/29,1 = 26,117; +4,11 per cent | 14.6 | central difference 27,192, analytic 27,189 | agrees |
| 1/C table, Roche fit (14.308), 267 against 272,851 | 14.6 | recomputed (Roche fit m = 0,004343) | agrees |
| Product of the ordinates (14.374) | 14.7 | proof re-read; the cancellation is right; numbers recomputed (1,00122; 1,003523; 1,006834; 1,012372) | agrees |
| Two constants A and B (14.376) | 14.7 | solved the 2 by 2 system; A = 0,001105381, B = 1,9381e-5 for air; logarithms match the print to the seventh decimal | agrees |
| Carbon dioxide constants (14.377), (14.379) | 14.7 | log B = -5,1361109 against the printed -5,1375279; the 12,92609 print error confirmed (13,92608 gives A = 0,0080580, B = 2,6792e-4) | agrees |
| Surface of tube against sphere (14.371) | 14.7 | 185,6 cm2; 4,66; 352,9 cm3; bore 11,0 mm | agrees; the chapter states the mismatch itself |
| Mercury column correction, steps 1 to 8 (14.382) | 14.7 | steps 3 to 6 re-derived by hand; table row values recomputed (1,3589 mm at 25 m) | agrees |
| Rectangle ADBC, legs (14.497), net heat (14.498), work (14.499), E (14.499b) | 14.9 | algebra redone; E = 436,0874 for every rectangle | agrees |
| Calorimeter balance (14.420), (14.420a), worked example (14.421) | 14.8 | logs and product recomputed: 0,23825; 7009,3 against 7009,2 | agrees |
| E table (14.505), m table (14.506), modern values (14.507) | 14.9 | all rows recomputed | agrees (N5, N6) |
| Tables of Verdet (14.510) | 14.9 | six differences and the ratios 2,33; 5,65; 4,00 | agrees |
| Dates, ages and weekdays of 14.10 | 14.10 | 2557; 24654; 1150; 3707; 2560; 315; Magnus 3002, 2847, 2846 | agrees |
| Problems 14.1 to 14.10 and Solutions | end matter | every solution recomputed (for example 14026 days; 3138 days; 1,4469 mm) | agrees |

## 2. The known item

The chapter says that 436,0874 is not the print 436,08. I confirmed the difference on the page image of p. 574 (section 5). The chapter states the difference and shows that it is smaller than every effect in (14.505). I count it as handled, not as a gap.

## 3. Measured findings: what is missing in each

Each finding has its equation, its data and its inference. The chapter names what it could not read. These are named absences, not hidden ones.

- Series 1 to 5 of the air (14.2): the right halves of the tables (pp. 303 to 315) and the probable error are not in the text. The chapter says so (N3, N4, Not found 2 and 3). Recomputation stays with `ep142_numbers.py` and `units.py` (both PASS).
- Pressure of steam (14.6): the 156-point least-squares fit and the 40 experiments of memoir 10 cannot be recomputed from print. They stay with `ep145_numbers.py` and `ep146_numbers.py` (PASS).
- Specific heat of air, Table III (14.8): the 33 values are on page images the chapter read. The mean 0,237500, the spread and the standard deviation 8,4e-4 are in the chapter code. I could check only the means that combine (0,237414 and 0,237515 give 0,237500; ratio 0,89 of the standard deviation).
- Speed of sound (14.9): the table of ten distances on p. 558 is not in the text. I checked the intensity formula 330,60 + 79,18 x (14.493) at the first row only (0,04496).

## 4. Scripts

All run with `python -X utf8 -I`, from ROOT.

| Script | Result |
|---|---|
| `code/ch14/xref_check.py` | PASS (221 anchors, 523 citations, 80 notes, 31 numbers out of order) |
| `code/ch14/symbol_scan.py` | PASS |
| `code/ch14/problems.py` | PASS |
| `code/ch14/units.py` | PASS |
| `code/ch14/ep141_numbers.py` to `ep1410_numbers.py` (10 scripts) | PASS each |
| `code/ch14/ch14_modern_values.py` | PASS |
| My `rA1.py` to `rA5.py` | 0 differences against the chapter, except N1, N2, N3, N4, N8 below |

`ep146_numbers.py` prints the word "error" once; it is the text of a table note (error 0,38 mm at 220 degrees), not a failure. I did not run `assemble.py`, `build_html.py`, `render_check.py`, `figures.py`, `add_figures.py`, `add_links.py`, `break_wide.py` or `ch14_copy_step6.py`, because they write files.

## 5. Page images compared

Scratch folder: `~/AppData/Local/Temp/claude/s/ch14/review-a/img/`. The images are for reading only, not for the book.

1. Tome 3, p. 574 (leaf 586). Prints `330m6 = 279m955 sqrt(m)`, `m = 1,3945`, `H = 10333k`, `M = 1k293187`, `c = 0,2377`, `alpha = 0,00367`, `E = 436km08`. Agrees with (14.504). The page also prints the words "viscosité" and "tuyaux du diamètre de 1m10" as quoted in (14.504).
2. Tome 1, p. 420 (leaf 456). Prints the ordinates 0,00122; 0,00230; 0,00330; 0,00550; the products 1,00122; 1,003523; 1,006834; 1,012372; the ratios 0,998782; 0,996490; 0,993212; 0,987780; log A = 3bar,0435120 and log B = 5bar,2873751. Agrees with (14.375) and (14.376). This image also fixes the leaf offset (N7).
3. Tome 2, p. 93 (leaf 163). Prints log M 2,8222695, log 10,5537 = 1,0234047, log 152,568 = 2,1834636, log 192,83 = 2,2851746, sums 3,8456742 and 4,4686382, and 0,23825. Agrees with (14.421).
I downloaded two more leaves (tome 3 leaf 569 and tome 1 leaf 454) but did not view them. I viewed 3 images in all.

## 6. Blocking defects

None. I found no wrong step, no unstated lemma that the reader needs, no approximation given as exact and no printed number that fails recomputation by more than the rounding the chapter allows.

## 7. Non-blocking items

All are wording or rounding. Each gives the line and the fix.

**N1. Line 561, (14.116).** The sentence "2c·100² ... 0,000505" does not say which c it uses. With the two-point c of (14.114) the result is 0,000504. With the printed logarithms it is 0,000505. Fix: add "(with the printed logarithms; the two-point c of (14.114) gives 0,000504)".

**N2. (14.100).** The alternative excess is 0,0477 g by my computation; the chapter prints 0,0473 g. The ratio and the parts per million do not change. Fix: write 0,0477, or say that the figure is by the printed logarithms.

**N3. Line 758, (14.209), subsection on Watt's row 4.** The centigrade value of 1177,78 recomputes to 636,544, not 636,55. The distance from 637,1 is then 0,56, not 0,55. The row data are not in the text, so I cannot say which digit of the sum the chapter code holds. Fix: check `ep145_numbers.py §B`. If the sum is 1177,78, write "636,54" and "0,56". The conclusion (the print is nearer to the recomputed value than to the printed sum) does not change.

**N4. Line 1229, (14.426).** The text says Carnot's 0,0497 "is 4,7 per cent below" 0,0521. The 4,7 per cent is the other direction: 0,0521 is 4,7 per cent above 0,0497 (the chapter code asserts this direction, `ep148_numbers.py §B`). Carnot's value is 4,5 per cent below Regnault's. Fix: replace "and Carnot's, 195 of 3920, is 0,0497, 4,7 per cent below it" with "and Carnot's, 195 of 3920, is 0,0497; the first is 4,7 per cent above the second".

**N5. Line 1526, (14.506), column "m = 1,3945 against it".** The percentages (+3,30; +1,79; +1,43; -1,10; -1,80; -1,86) are differences in m, as a share of the other m. They are not differences in E. The header does not say it. Fix: change the header to "print's m against it, per cent of that m".

**N6. Line 1522, (14.505).** "The logarithmic derivative of E with respect to m is -1/(m-1) = -2,535" is the derivative with respect to ln m (the elasticity). With respect to m itself it is -1/(m(m-1)) = -1,818. The values 2,535 and 5,070 and the 5,1 per cent and 22 kg m are right. Fix: write "the derivative of ln E with respect to ln m".

**N7. Line 1823, note 140-1 against line 1955, note 147-2.** Note 140-1 gives "leaf = page + 34 for pp. 3 to 465". Note 147-2 gives "page + 36". I viewed leaf 456 and it is p. 420, so +36 is right for p. 420 (it fits note 147-2 for pp. 329 to 427). Note 140-1 gives +34 for the same range. I did not view leaf 454. Fix: in note 140-1 split the offset by range, for example "leaf = page + 34 for pp. 3 to 33; page + 36 for pp. 329 to 427; page + 38 for pp. 585 to 767". Check the +34 range against the pages used in 14.1 to 14.6 first, because I tested only p. 420.

**N8. (14.505), row alpha = 0,003665.** My value of the change is -0,5942 (435,4932 minus 436,0874). The chapter prints -0,5941. This is the rounding of two numbers of 7 digits. Fix: none needed; or write -0,5942.

**N9. Line 1653, N1 rule 2, against line 1473, 14.9 Layer 2.** Rule 2 says that absolute temperature appears only in a passage labelled [comparison by this book]. Layer 2 of (14.499) writes T = t + 1/alpha = t + 272,48. The label of that paragraph is a Layer 2 reconstruction, not a comparison. Fix: add "and in Layer 2 of (14.499)" to rule 2.

## 8. Overall axis P

Sample of 10 results, taken from all ten sections:

| # | Result | Derived? | Unnamed gaps |
|---|---|---|---|
| 1 | (14.39) formula of series 1 | yes | 0 |
| 2 | (14.44) real-gas model | yes | 0 (the size of B is a named open item) |
| 3 | (14.103) litre of air, humid-air correction | yes | 0 |
| 4 | (14.114) mercury dilatation and rescaling | yes | 0 |
| 5 | (14.299) to (14.302) lemma and exact solutions (D), (E), (F), (H) | yes | 0 |
| 6 | (14.374) product of the ordinates | yes | 0 |
| 7 | (14.376) two constants of a formula | yes | 0 |
| 8 | (14.382) mercury column correction | yes | 0 (level of z = 0 is a named gap) |
| 9 | (14.499b) E from the rectangle, with Layer 2 and the first law | yes | 0 (G1 to G5 named by the chapter) |
| 10 | (14.420a), (14.421) calorimeter balance and worked example | yes | 0 (p. 73 and the correction formula are named gaps) |

r = 10/10 = 1,0. g = 0 per derived result. Score 3 needs r at least 0,9 and g at most 2. Score 4 needs r = 1 and g = 0. The result is 4.

**Doubt on the score.** If the rubric counts a named but open gap as a gap, then g is about 1 (items 2, 8, 9, 10 each have one named gap), and the score is 3. The chapter follows the book convention of Layer 1 with named gaps, and a reader is told what is missing, so I score 4. The author can decide.

**Number check, summary.** About 330 printed numbers recomputed. Differences found: N1, N2, N3, N4, N8 only. The chapter scripts all print PASS.

## What I did not do

1. I did not recompute the data-dependent items listed in section 3 (the 156-point fit, the 40 experiments of memoir 10, Tables I to IV statistics, the first-series row 1 cause, the pairs of table I against the curve of p. 420).
2. I did not open the original memoirs that the chapter says it did not open (Dulong and Arago, Clapeyron, Bourget, Joule and Thomson). I checked only what the chapter says about them.
3. I viewed 3 page images. I did not view the other pages that the chapter says it read.
4. I did not check the figures (SVG files), the HTML build or the image rights. That belongs to V-B.
5. I did not run the scripts that write files.
