# Review A of chapter 13: axis P (proofs, measured findings) and the numbers

Reviewer: independent model (Sonnet 5.5), working alone, no sub-agents. File reviewed: `ch13/chapter13.md` (2037 lines; the notes start at line 1849). Line numbers are lines of `chapter13.md`.
Rules applied: `PIPELINE.md` "Rules for every agent" and stage V (V-A); `BOOK-DESIGN.md` Part 2, axis P. Form: `ch12/REVIEW-A.md`.
Scope given: axis P, every proof step and derivation, every printed or computed number, the known item of table (13.113), Problems 13.1 to 13.9 and Solutions 13.1 to 13.9.

Verdict: **FAIL on axis P until B1 is repaired; 1 blocking defect, 4 non-blocking items.** Axis P score by the rubric: **3 now** (r = 1.0 in the sample; g = 0.3 gaps per derived result, at most 2). The score is **4 after B1, N1 and N2**, because r = 1 and g = 0 in the sample.
- B1: line 447, (13.43). The text says that "in two rows" the last digit of the print differs from the rounded value of the rule. It differs in five rows. The printed numbers are right (I read the page image); the count and the list are wrong. The fix is one sentence.
- Known item (13.113): the printed table is correct to its printed digits when J is the exact quotient 4186.8/9.80665 = 426.9348. It is not a defect of a number. It is a gap of type (g): a reader who uses the printed 426.93 gets a different last digit in five entries. Non-blocking N1, one added sentence.

Every date, weekday, interval and age that I recomputed agrees (about 130 checks, 0 differences). Every Solution agrees. I found no wrong step in any proof of the sample.

## 0. Method

- I read the chapter from the head to the end of the Solutions (lines 1 to 1847) and the notes 130-1 to 139-12 (lines 1849 to 2037).
- I derived again by hand: (13.35) and (13.36); the air cycle (13.38) to (13.50); (13.39) to (13.41); (13.83a) to (13.89b); the coal chain (13.98) to (13.111); the Clapeyron derivations (13.188) to (13.204), (13.227) and the series of T = pv^2; (13.250) and (13.251); (13.264), (13.265), (13.277); (13.351), (13.365), (13.366).
- I recomputed with my own Python in `~/AppData/Local/Temp/claude/s/ch13/review-a/`: `dates.py` (weekdays and intervals; 100 checks, 0 bad), `recompute.py` (all numbers of sections 13.3, 13.7, 13.8, 13.9, N3, N4, N5, the Problems and the Solutions; exact `Decimal` for the J rounding). I did not copy numbers from the scripts of the chapter.
- I ran the scripts of `code/ch13/` that write nothing (section 4). I did not run `assemble.py`, `add_*.py`, `break_wide.py`, `build_html.py`, `figures.py` or `ch13_copy_step6.py`.
- I compared 3 page images with the chapter (section 5).
- I looked for undefined LaTeX control sequences (the class of defect B1 of ch12): I listed every `\command` of the chapter (53 distinct); all are standard in MathJax. None is of the form `\gammax`. `render_check.py` confirms it (0 MathJax errors).
- `git status --short` at the end: `c141.jpg`, `chk1.py`, `code/ch14/step6-checks/air/`, `ep115.md`, `l357.jpg`, `p36.jpg`, as at the start. None is mine. I changed no file of the project except this review. I did not commit.

## 1. Results and proofs: verdicts

| Group (equations) | Section | Verdict | Evidence |
|---|---|---|---|
| Equal W/q_A for two reversible engines from the first law and the Kelvin postulate, (13.35), (13.36) | 13.2 | Correct | derived again; premises P1 and P2 stated |
| Theorem of p. 38 in the caloric model, with its six named gaps; Layer 1 against Layer 2 | 13.2 | Correct | gaps are stated, none is hidden |
| Air cycle: 403.19, 293.33, 230.17, 109.86, 0.27248 | 13.2 | Correct | recomputed |
| Proposition of p. 46: c_p : c_v = (1/116 + 1/267) : 1/116 = 383 : 267; 383/267 = 1.43446; 267/383 = 0.69713; 0,700 is 0.41 per cent above; 0,300 is 0.95 per cent below | 13.2 | Correct | `recompute.py` |
| Table of p. 49 (rise by compression of 1/116) | 13.2, line 447 | **Printed numbers right; count wrong (B1)** | section 5 and B1 |
| Footnote of p. 54: x = ln r / ln(115/116) = 80.06 and 304.81; 90.91 and 90.97; 616/700 = 0.88 | 13.2 | Correct | |
| 1,3748 against 1,44 and 383/267: 1/21.1, 1/23.0; 1/20 is 5.4 per cent above 1/21.1 | 13.2 | Correct | |
| ln(1+x)/x = 1.00434 and 0.99813 | 13.2 | Correct | `ep132_numbers.py` and my check |
| Steam, work of expansion, (13.8) to (13.12): 15.09, 17.48, 19.86; 2.156, 2.185, 2.207; limit 2.386 | 13.1 | Correct; N3 | "positive only if p1/p0 > 1.676" is true of formula (13.9) but outside the premise (13.10) |
| Law J/T, (13.83a) to (13.89b); the five numbers 1,395; 1,112; 1,290; 1,230; 1,212 and their recomputation (1.3933, 1.3891; 1.1109, 1.1127, 1.0929; 1.2126, 1.2271) | 13.3 | Correct | |
| Coal chain: 7 x 560 = 3920; 3892; 1/20.10; 193963.6 and 193.96 units; 103909.1; 25.96; 178.2; 8.86; 1.867; 1/37.7 | 13.3 | Correct | |
| Layer 2 of the coal: 2988.5; 1.312; 0.78545; 2347.3; 1.670; 6.52 and 8.31 per cent; 12.04; 657.1 and 4600; 14.8 per cent; 0.852 | 13.3 | Correct | 657.15 and 4600.05 with the exact J, as the text and the code have; with 426.93 they are 657.14 and 4600.0 (N1) |
| Watt table of p. 101: sum of the printed cells 11.458; with 0,555 and 0,250 it is 11.583; exact 11.572, mean 0.5786 | 13.3 | Correct | |
| (13.111) and (13.111a): 1.5630, 10.75 per cent; 1.5990, 12.8 per cent; heat 0.2305, ratio 1.158; work/heat 1.609 | 13.3 | Correct | `recompute.py` |
| **Table (13.113)**: J/T and "print against J/T" | 13.3 | Correct with exact J; **N1** | section 2 |
| Reading of (13.113): 1.485 per cent; 8.14 per cent; 1.2545 and 1.3618; 25.45 and 36.18 per cent | 13.3 | Correct | |
| Clapeyron (13.188) to (13.204), (13.227): the general-body law, the vapour law, the series for phi | 13.6 | Correct | derived again, including T = pv^2 |
| 1/C at 0 degrees: 1.396833; +0.94 per cent; p = 10 326.4; range 10 289.8 to 10 363.0; at 10 333 1.4109; at 10 330 1.4105 | 13.7 | Correct | |
| Table of four vapours: rows 1.3531, 1.1968, 1.1053, 1.0661 at 10230; 1.3667, 1.2088, 1.1165, 1.0768 at 10 333; air at the boiling point 1.5484, 1.5656, 1.5346, 1.7092; closing pressures 10 320.0, 10 325.7, 10 319.4, 10 325.3; at 10320 1.3650, 1.2073, 1.1151, 1.0754 and 1.4091 | 13.7 | Correct | |
| Ratios 1.191 (rates) and 1.262 (heats); spread 26.9 per cent | 13.7 | Correct | |
| C = 0.7092 and 0.8969; +26.46 per cent; -20.92 per cent; dC/dt = 0.001876; 1.37; 26.8 per cent; 1.0355 and 7.1 per cent; 0.001949 and 1.316 | 13.7 | Correct | |
| Three series of the product: 376.5, 412.9, 417.7, 409.2, 456.0 (spread 21.1, mean 414.5); B 405.9, 456.9 (21.4, 414.0); C 423.5, 390.8, 394.9, 404.4, 454.3 (16.2, 413.6); 10.0, 10.4, 9.8 per cent; 11.4 and 11.2 per cent; 2.9 to 3.1 per cent below 426.93; 410 is 1.1, 1.0, 0.9 per cent below the means | 13.7 | Correct | |
| Column differences 11.1, -5.7, -5.8, -0.4, -0.6 per cent; 0,176 and 0,073 | 13.7 | Correct | |
| 267 against 266.67 and 273.15; factors 1.0230 and 1.0145; J/T values 1.5630, 1.3832, 1.2131, 1.1441, 0.9930; -9.8, -1.3, -0.4, -2.5, +8.4 per cent | 13.7 | Correct | |
| Heat of compression: 0.079104 against 0,07911; 0.267/3.375 = 0.079111 | 13.7 | Correct | |
| "C = 1/410": 0.000270; 293.5 times; 0.07837 and 0.07915 (-0.94 and +0.06 per cent); identity of the two routes | 13.7 | Correct | the +0.06 is from 1/1,41 unrounded; with the rounded 0.7092 it is +0.05, not a defect |
| Iron: 0.0007727; -0.12 per cent; 0.07901; 3.659e-5; 7787.0 kg per m3; 3.4368e-5; -0.02 per cent | 13.7 | Correct | |
| 13.8: p* of the four values (10 319.4, 10 236.1, 10 325.3, 10 344.5); distances 0.87, 0.06, 0.93, 1.12 per cent | 13.8 | Correct with unrounded rows; N2 | |
| Suerman: log10 760 = 2.8808; -1.790; 0.2835 with 0,07998 | 13.8 | Correct | page image read (section 5) |
| Clausius: ratios 1.000, 1.130, 1.224, 1.269; 1.234 with 1,106; 1.269 and 1.266; inverses 0.7326, 0.8278, 0.8969, 0.9042; 1,075 is the only three-decimal value in 1.000 to 1.299 that gives 0.930; Thomson ratios 1.12, 1.17, 1.31 | 13.8 | Correct | |
| Election: 43 + 12 + 3 + 2 = 60; 71.7 and 20.0 per cent; margin 31 | 13.8 | Correct | |
| Laboulaye: 26.5, 29.3, 32.8, 100.7 per cent; -73.5, -70.7, -67.2, +0.7; 0.8 and 0.6; 3.07; 125 x 1.12 = 140 | 13.8 | Correct | |
| 13.9: 370.37; interval 369.69 to 371.06; width 1.37 (0.37 per cent); 0.10 per cent; x from 2.69906 to 2.70636; 0.18 and 0.19 per cent | 13.9 | Correct | |
| Coal example: 54/7000 = 27/3500 = 1/129.63; 3.7 per cent; 6.5 per cent; 1.296; 46.85 and 0.669 per cent; 22 units gives 0.00849 | 13.9 | Correct | |
| (13.364): 2592.59; 10 584; 1.512; 31.2 per cent; 86.8 per cent; 526.5; 7.52 and 6.52 per cent; 0.909 | 13.9 | Correct | |
| (13.354) to (13.356): 1.5, 14.75, 12.9, 14.1 per cent; 54.63 and 60; 13.2, 14.5, 0.45 per cent; 15.3 per cent; 1.3872; 0.57 per cent | 13.9 | Correct | |
| (13.365) J = N/(c_p - c_v) with its 6-step proof | 13.9 | Correct | premises P1, P2 stated; complete |
| (13.366) J = 370.89, 1000/J = 2.6962; the identity J = 267 x (N x/c_p); the four-row table 370.89, 372.00, 372.465, 374.44; 2.6962, 2.6882, 2.6848, 2.6707 | 13.9 | Correct | the identity derived again; only 370.89 lies in 369.69 to 371.06 |
| (13.357): years 1832, 1827, 12; reference year 1839 to 1842 | 13.9 | Correct | |
| Dates of 13.1 to 13.9 (weekdays, intervals, ages): 9212, 70, 7, 63, 2138, 7558, 5420, 16899 days (46 y 98 d), 3394 (9 y 107 d), 2995, 45, 42, 44, 2 | all | Correct | `dates.py`, `recompute.py` |
| Problems 13.1 to 13.9 and Solutions 13.1 to 13.9 | end | Correct | all 9 derived again; every printed answer agrees |

## 2. The known item: table (13.113), judged

The user's note: the table prints -10.59 per cent for air, while 1.395 against 1.5601 gives -10.583; and it prints 1.2176, while 426.93/350.65 = 1.21754.

Result (`recompute.py`, `Decimal` with 30 digits):

| Entry | J exact = 4186.8/9.80665 = 426.93478 | J = 426.93 (as printed in the text) | Printed |
|---|---|---|---|
| air, J/T at 273.65 | 1.560149; print vs J/T -10.5855 | 1.560132; -10.5845 | 1.5601; -10.59 |
| steam 100 to 99, J/T at 372.65 | 1.145672; -2.9391 | 1.145659; -2.9380 | 1.1457; -2.94 |
| steam 1 to 0 | -17.3156 | -17.3147 | -17.32 |
| alcohol, J/T at 351.35 | 1.215127; +1.2240 | 1.215113; +1.2251 | 1.2151; +1.22 |
| steam 78 to 77, J/T at 350.65 | 1.217552; -0.4560 | 1.217539; -0.4549 | 1.2176; -0.46 |

Verdict: every printed digit of the table equals the value from the exact J. The chapter's own code (`ch13_modern_values.py`) takes J as the exact fraction 4186800/1000 / 9.80665. The numbers of the user's note come from the rounded 1.5601 and the rounded 426.93: 1.395/1.5601 - 1 = -10.583, and 426.93/350.65 = 1.21754. Both are the rounding of an intermediate number. The table is therefore **not wrong**. It is **not recomputable from what the chapter prints**: the text says "426.93 kg m" (line 661, N1 rule 10, (13.355)) and never says that the exact quotient is used. A reader with 426.93 gets -10.58, -2.94, -17.31, +1.23 and -0.45 per cent, and J/T = 1.2175 for steam at 77.5 degrees. Five of ten entries change by one unit in the last digit (the alcohol entry changes the rounded digit from 1.22 to 1.23). This is gap (g), one gap. See N1 for the fix. The same cause gives N2.

## 3. Measured findings

The chapter states no measurement of its own ("no author in these pages measured heat"; lines 1399 and 1527). The items labelled [measured finding] are (13.258) (the two columns of p. 185 as printed), (13.267) (the misprints found on the page images) and the number of the misprints in 13.6. For each I found the data and the account of the reading present (page, label IMG, crop zoom). Gap type (f) count: 0.

## 4. Scripts of `code/ch13/` (the ones that write nothing)

| Script | Result |
|---|---|
| `xref_check.py` | PASS. 228 anchors; 94 notes, all used; 38 numbers out of order, listed in N5 of the chapter (information, not an error) |
| `symbol_scan.py` | PASS, 0 undeclared uses |
| `problems.py` | PASS, 45 checks |
| `units.py` | PASS, 214 checks |
| `ep131_numbers.py` | PASS, 74 checks |
| `ep132_numbers.py` | PASS, 54 checks |
| `ep133_numbers.py` | PASS, 150 checks |
| `ep134_dates.py` | PASS, 32 checks |
| `ep135_dates.py` | PASS, 41 checks |
| `ep136_chain.py` | PASS, 85 checks |
| `ep137_numbers.py` | PASS, 102 checks |
| `ep138_dates.py` | PASS, 76 checks |
| `ep138_numbers.py` | PASS, 63 checks |
| `ep139_numbers.py` | PASS, 86 checks |
| `ch13_modern_values.py` | PASS |
| `render_check.py` | PASS (started its own server on port 8813 and stopped it by its own handle; 0 overflow, 0 MathJax errors, 0 bad images, 28 images, 23 figures) |
| `assemble.py`, `add_links.py`, `add_figures.py`, `break_wide.py`, `build_html.py`, `figures.py`, `ch13_copy_step6.py` | Not run (they write files) |

The scripts all pass although B1 exists. The reason: `ep132_numbers.py §D` checks the rule values against the print with a tolerance and does not check the count "two rows" of the prose.

## 5. Page images compared (archive.org)

| Page | Item and route | What the chapter says | What the image shows | Verdict |
|---|---|---|---|---|
| Carnot 1824, p. 49 | `bub_gb_QX9iIWF3yOMC`, `page/n60` (route n = page + 11) | table: 1,000; 1,160; 0,730; 1,035; 1,000; 0,667; 0,558; 0,955; the sentence "La capacité des gaz pour la chaleur change avec leur volume; il est très-possible qu'elle change aussi avec la température" | all 8 numbers and the sentence agree | Agrees (the count of B1 is the fault, not the numbers) |
| Carnot 1824, p. 48 | same item, `page/n59` | "gases compressed by the same 1/116 rise by amounts 'en raison inverse de leur chaleur spécifique sous volume constant' (p. 48, OCR; page image not compared)" | the print reads "ils doivent s'élever, mais non pas également en raison inverse de leur chaleur spécifique sous volume constant", and below, "et évidemment en raison inverse de cette chaleur spécifique. Il nous est donc facile de former la table des élévations de température des différens gaz, pour une compression de 1/116" | Sense holds; see N4 |
| Suerman, Annalen 41 (1837), p. 491 | `sim_annalen-der-physik_1837_41_7`, `page/n42` (leaf 42 = page 491, from the item's `page_numbers.json`) | gamma = A - B log p; gamma = 0,5139 - 0,7998 log p; gamma = 0,2835 at p = 760; footnote "cah. 23, T. XIV, 1834, p. 170"; the power-law table 0,2669 ... 0,3505 | all agree. The OCR of the item reads "T. XV" in the footnote; the image has "T. XIV", as the chapter says. p = 450 is 0,3111 in the print | Agrees |

Not sampled: Carnot p. 82 and the p. 60 footnote (the chapter reports them compared on images), Clapeyron pp. 181 to 187, the English and German prints, the Comptes rendus of 1858 and 1878, the edition of 1878. The quotes from these keep the labels (IMG, OCR) that the chapter gives them.

## 6. Blocking defects

### B1. The count "two rows" in (13.43) (section 13.2, line 447)

Line 447 says: "In two rows the last digit of the print differs from the rounded value of the rule: $0{,}700/1{,}253 = 0.559$ against the print's 0,558, and $0{,}700/0{,}734 = 0.954$ against 0,955".
The rule values of the same sentence are 1.1609, 0.7307, 1.0355, 0.5587 and 0.9537 for hydrogen, carbonic acid, oxygen, olefiant gas and oxide of carbon, with the prints 1,160; 0,730; 1,035; 0,558; 0,955. Rounded to three decimals the rule gives 1.161, 0.731, 1.036, 0.559 and 0.954. So the last digit differs in **five** rows, not two. In the first four of the five the print equals the rule cut off at the third decimal (1.160, 0.730, 1.035, 0.558). In oxide of carbon the print (0,955) equals neither the rounded (0.954) nor the cut-off (0.953) value; this is the largest difference, 0.0013, which the sentence before already gives. I checked the print on the page image (section 5): the eight printed numbers are right.

Fix, one edit in `ch13/chapter13.md`, line 447:

Old: `In two rows the last digit of the print differs from the rounded value of the rule: $0{,}700/1{,}253 = 0.559$ against the print's 0,558, and $0{,}700/0{,}734 = 0.954$ against 0,955<!-- code: code/ch13/ep132_numbers.py §D -->.`

New: `In five rows the last digit of the print differs from the value of the rule rounded to three decimals: $0{,}700/0{,}603 = 1.161$ against the print's 1,160; $0{,}700/0{,}958 = 0.731$ against 0,730; $0{,}700/0{,}676 = 1.036$ against 1,035; $0{,}700/1{,}253 = 0.559$ against 0,558; and $0{,}700/0{,}734 = 0.954$ against 0,955. In the first four of these the print equals the value of the rule cut off at the third decimal (1.160, 0.730, 1.035, 0.558); the print of oxide of carbon equals neither the rounded value nor the cut-off value 0.953<!-- code: code/ch13/ep132_numbers.py §D -->.`

Then run `build_html.py` once. The sentence is only in `chapter13.md` and the HTML built from it. No equation, no Problem and no figure changes.

No other blocking defect. I looked for the classes of the rubric: a wrong step (d), an approximation given as exact (e), an unstated premise (b), a result above the start level that the book does not prove (c), a missing item of a measured finding (f), and a printed number that cannot be computed again (g). The items that I found in these classes are in section 7.

## 7. Non-blocking items

N1. Table (13.113), lines 667 to 677, and the caption of Fig. 13.13 (line 683): rubric gap (g), 1 gap; see section 2. Fix: add after the table, before "*Reading of the table.*" (line 677), the sentence: "The column $J/T$ and the last column use the exact quotient $J = 4186.8/9.80665 = 426.9348$ kg m per unit of heat, not the rounded 426.93; with 426.93 the percentages are -10.58, -2.94, -17.31, +1.23 and -0.45 per cent, and $J/T$ at 77.5 degrees is 1.2175." The same applies to line 657: with the exact J, $J\ln(1273.15/273.15) = 657.15$ and the coal gives 4600.05 (printed 657.2 and 4600.1); with 426.93 a reader gets 657.14 and 4600.0. The chapter's code uses the exact J. Optional: in N1 rule 10 (line 1677) write "426.93 (the rounded value of 4186.8/9.80665 = 426.9348; the chapter's computations use the quotient)".

N2. (13.329), the table at lines 1429 to 1434: rubric gap (g), small. The text prints the rows at p = 10230 as 1.3531, 1.1968, 1.1053 and 1.0661 and gives p* = x x 10230 / row. The table values come from the unrounded rows (1.105343 and 1.066068). With the four-decimal rows a reader gets 10 319.8, 10 236.5, 10 325.0 and 10 344.2 kg per m2 (and +0.88 per cent for water 1,115), against 10 319.4, 10 236.1, 10 325.3 and 10 344.5. The verdicts "inside" and "outside" do not change. Fix: add to the sentence "The pressure that gives a printed value $x$ is therefore ..." the words "(computed with the rows unrounded; the rows printed with four decimals give 10 319.8, 10 236.5, 10 325.0 and 10 344.2)". The same words, "unrounded", would serve at (13.273) (10 320.0, 10 325.7, 10 319.4, 10 325.3).

N3. Line 251, (13.12): "the net work is positive only if $p_1/p_0 > 4/(1 + \ln 4) = 1.676$". This is true of formula (13.9). The premise (13.10) of the same model needs $p_1/p_0 \ge 4$ for a volume ratio of 4. For $1.676 < p_1/p_0 < 4$ the pressure at the end of the expansion is below the atmosphere and the premise of the line (13.8) as an engine stroke fails. Rubric gap (b), 1 gap, outside the sample. Fix: replace "and the net work is positive only if $p_1/p_0 > 4/(1 + \ln 4) = 1.676$" with "and the formula (13.9) is positive only if $p_1/p_0 > 4/(1 + \ln 4) = 1.676$; the condition (13.10) of the model, that the pressure stays at or above the atmosphere to the end of the stroke, needs $p_1/p_0 \ge 4$".

N4. Line 447, the quotation of p. 48 ("p. 48, OCR; page image not compared"). I read the image (section 5). The print has "ils doivent s'élever, mais non pas également en raison inverse de leur chaleur spécifique sous volume constant", with no comma after "également", and then, six lines below, "et évidemment en raison inverse de cette chaleur spécifique". The clause that the chapter quotes stands in a sentence that also says "mais non pas également". The next sentences settle the sense, and the table of p. 49 follows the inverse rule (the rows of the rule agree to 0.0013). Fix: replace "(p. 48, OCR; page image not compared)" with "(p. 48, IMG; the print writes 'mais non pas également en raison inverse de leur chaleur spécifique sous volume constant' and, below, 'évidemment en raison inverse de cette chaleur spécifique')". A label correction.

## 8. Overall axis P

- Sample of 10 results (chosen across 13.1 to 13.9): (13.35) and (13.36) equal W/q_A; (13.43) the table of p. 49; (13.89b) the law J/T; (13.113) the five numbers against J/T; (13.251) 1/C = pv(1 + D)/(267^2 D c_p); (13.264) and (13.277) the heat of compression and the second route; (13.329) the pressure that closes each value; (13.351) the conversion 1000/2,70; (13.365) J = N/(c_p - c_v); (13.366) the identity J = 267 x_air.
- r = 10/10 = 1.0. Each result has a derivation or an explicit statement of the author's gap (the note of p. 95 has no derivation, and the chapter says so in G1 to G5 of 13.9, which is the form the rubric asks for).
- g: gaps in the sample: B1 at (13.43) (a false count, 1 gap), N1 at (13.113) (type g, 1 gap), N2 at (13.329) (type g, 1 gap). That is 3 gaps in 10 results, g = 0.3, which is at most 2. N3 is outside the sample. Score 3 now.
- After B1, N1 and N2 are repaired the sample has 0 gaps: g = 0 and r = 1, so the score is 4. B1 is the blocking item; N1 and N2 are one sentence each.
- Measured findings: no missing item (section 3). Gap type (f): 0.
- Numbers: every printed number that I recomputed agrees to its last printed digit when the intermediate numbers are not rounded. The two places where this needs to be said (J, and the rows of the table of four vapours) are N1 and N2. The one false statement about a printed number is B1.
- The chapter marks the printed numbers of the authors apart from the numbers of this book, and the Layer 1 and Layer 2 labels in the proofs of the sample are right: no approximation is shown as exact, and no later result is shown as a document of the time.

Axis P: **3 now; 4 after B1, N1 and N2.** Gate: **FAIL until B1 is repaired.**

## What I did not do

- I did not run `assemble.py`, `add_*.py`, `break_wide.py`, `build_html.py`, `figures.py` or `ch13_copy_step6.py`.
- I did not recompute the interval ranges of (13.273) (10 306.4 to 10 333.5 and the other three) by corner enumeration, and I did not recompute (13.275) in full (the interpolated pressure 5.4864 atmospheres and the weight 2.783 kg per m3 agree; I did not redo the four final percentages). I reran `ep137_numbers.py` (PASS, 102 checks).
- I did not recompute the table of 38 equation numbers out of order (the script prints it) or the figures (SVG) of the chapter; `render_check.py` says only that they load.
- I opened 3 page images (section 5). I did not open Carnot p. 82, Clapeyron pp. 165 to 190, the English print of 1837, the German print of 1843, the Comptes rendus of 1858 and 1878, Clausius 1850, or the edition of 1878.
- Axes other than P are outside my scope. I gave no verdict on them.
