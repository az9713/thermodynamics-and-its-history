# Review A of chapter 10: axis P (proofs, measured findings) and the numbers

Reviewer: independent model (Sonnet 5.5), working alone, no sub-agents. File reviewed: `ch10/chapter10.md` (1423 lines; the HTML `ch10/chapter10.html` is generated from it). Line numbers are lines of this file.
Rules applied: `PIPELINE.md` "Rules for every agent" and stage V; `ch10/BRIEF.md` hard rules 1 to 16; `BOOK-DESIGN.md` Part 2, axis P. Form: `ch03/REVIEW-A.md` and `ch09/REVIEW-A.md`.
Scope given: axis P, the numbers, every proof step, every derivation, every computed number, Problems 10.1 to 10.9 and Solutions 10.1 to 10.9.

Verdict: **FAIL on axis P and the numbers until B1 to B3 are repaired; 3 blocking defects, 8 non-blocking items.** Axis P score by the rubric: **3 now** (r = 1 in the sample; g is about 0.05 gaps per derived result, which is at most 2). The score is **4 after B1 to B3**, because r = 1 and g = 0 in the sample.
- B1: line 377 gives two percentages with the base reversed. The text says the print 1170 is "9.0 per cent above" the computed 1064.8, and the print 1330 is "6.0 per cent above" the computed 1250. The script asserts the other base. With the base of the text the values are 9.9 and 6.4.
- B2: line 453 gives the bound "4.0 to 6.0" for the difference between 125 and 120. It treats the derived 125 as a printed input with half-unit 0.5. The printed inputs are 250 and 120. Their half-units give 4.25 to 5.75. The sentence also mixes the unit (the 5) and per cent (the 4.0 per cent).
- B3: line 1068 (10.376) says that the memoir of 1814 gives masses for "19 bodies" and stops at magnesium. Section 10.7 (line 844, 10.272) and the record give 23 bodies besides the four gases, and the last four are barium, strontium, aluminium and silicium.
The repair is text, plus 5 script lines. No date, no proof and no Problem changes. Every date, weekday, interval and age that I recomputed agrees. Every Solution agrees.

## 0. Method

- I read the chapter from the head to Solution 10.9: the head and results table (lines 1 to 83), sections 10.1 to 10.9 (lines 85 to 1086), N1 to N6, Not found, Problems and Solutions (lines 1087 to 1262). I read the notes after line 1263 only where the text cites them.
- I recomputed with my own Python (`datetime`, `fractions`, corner enumeration over the half-units of all printed inputs) the dates, weekdays, intervals and ages, the mean of the 12 residues, the 16 specific gravities and atom numbers of Dalton's Table 1, the diameters, the weights of Table 2 and the nearest simple ratios, the densities and compositions of the memoir of 1808, the atom masses of 1811 and 1814, the 23 polyhedra, the nine sets of weights against 15.872, and every Problem. I did not copy numbers from the scripts of the chapter.
- I checked values against `ch10/BRIEF.md`, `CH10-PLAN.md` (sections 1 and 5) and `EVIDENCE.md` Part 15 (lines about 37230 to 40493, with the table of the memoir at lines 37318 to 37375 and the 27 bodies at lines 38260 to 38361).
- I ran the scripts of `code/ch10/` that write nothing (section 4). I did not run `assemble.py`, `add_*.py`, `build_html.py`, `break_wide.py` or `ch10_copy_step6.py`. `git status` was the same before and after: four untracked entries (`c141.jpg`, `code/ch11/`, `l357.jpg`, `p36.jpg`), none of them mine.
- I did **not** open any page image. I used no network. Every IMG label in this review is the chapter's own.
- I wrote only this file. I did not commit.

## 1. Results and proofs: verdicts

| Group (equations) | Section | Verdict | Evidence |
|---|---|---|---|
| Gay-Lussac 1805, the 12 residues, 199.1 and 199.89 (10.1) to (10.11) | 10.1 | Correct | mean of the 12 residues 1216.4/12 = 101.3667, bound 101.317 to 101.417; 199.1/(1 - 0.004) = 199.90 |
| The 16 pairs of volumes of 1808, densities and compositions of pp. 252 and 253 | 10.1 | Correct | NH3 0.59438, N2O 1.520925, NO 1.03636, steam 0.625005 inside their half-units; water fraction 0.88286; counts (10, 6, 1, 1) agree |
| Davy's weights converted to volumes, Table of rows 7, 8, 9, 12, 14, 15 | 10.1 | Correct | rows 7, 8, 9: 0.495, 1.089, 2.047; deviations -1.00, +8.90 and +2.35 per cent from 1/2, 1, 2; 300.0 : 103.2 gives 2.907 against 3 |
| Dalton 1810, Table 1 (atoms per volume), Table 2 | 10.3 | Correct except B1 | 15 of 16 numbers of atoms inside the bound; sulphurous acid 1064.8 against 1170 (outside); the diameters (1000/n)^(1/3): all within 0.006 except muriatic acid 1.12 against 1.1262 |
| Dalton's step 8 (125 against 120) | 10.3 | **B2** | 250/2 - 120 = 5; bound 4.25 to 5.75 |
| Nitrous gas 108.9 against 112 (Dalton), 62.5 against 62.24 to 62.76 | 10.3 | Correct | 111.54 from the densities of the memoir, 112.00 from Dalton's; 100 x 75/120 = 62.5 |
| Table 2 weights against simple ratios (4 of 11 exact) | 10.3 | Correct | subcarbonate +6.7, nitric acid +11.1, ammonia -14.7, nitrous acid -16.7, nitrous gas +19.6 per cent |
| Avogadro 1811: hypothesis, masses from densities (10.140) to (10.150), the ten masses | 10.4 | Correct | O 15.0743, N 13.2377, NO 14.156, N2O 20.775, C 11.365, CO2 20.757 (printed 20,75: truncation), Cl 33.739 |
| Division of the molecule (10.190) to (10.195) | 10.5 | Correct; N5 | each molecule of oxygen gives two parts; N5 asks for the identical-molecule premise |
| Nine sets of weights against 15.872 | 10.5, 10.9 | Correct | Dalton 7: -55.9 per cent (bound -59.1 to -52.7); Davy 15: -5.49 (-8.67 to -2.32); Avogadro 1811 15.074: -5.03 (-5.06 to -5.00); Avogadro 1821 16.026: +0.97 (0.94 to 1.00); Berzelius 15.0693 (from 100/6.636): -5.06 |
| Ampère 1814, 23 polyhedra (10.230) to (10.260) | 10.6 | Correct | 4a + 6b = vertices for all 23; 18 distinct vertex counts; the counts 7 (no octahedral edge), 6 (no tetrahedral edge), 10 (both) |
| Avogadro 1814: 27 bodies, arsenic 89 against 84.354, Berzelius against Avogadro (10.270) to (10.280) | 10.7 | Correct except the wording of N3 | 2 x 30.542 x 58/42 = 84.354 (bound 82.64 to 86.11); 4 + 5 + 10 + 8 = 27; fluorium 10.012 against 10 |
| Potash and the ratio 30.139 against 29.986 | 10.7 | Correct | (100 + 19.945)/4 = 29.986; ratio 1.0051 (bound 1.0051 +/- 0.00002) |
| Avogadro 1821 and the decree of 1822 | 10.8 | Correct | 16.026/15.074 = 1.0632; 0.1001/14.0734 = 0.0071; 14.0734 and 2.2538 recomputed |
| The tests (a) to (f) of 10.9 | 10.9 | Correct except B3 | the count of bodies in 10.376 |
| N1 to N6, Not found | end | N6 (n_X, p) | see N6 and N7 of section 7 |
| Problems 10.1 to 10.9, Solutions 10.1 to 10.9 | end | Correct | section 3 |

Layer 1 and Layer 2: each Layer 1 gap that I found is named "Gap:" at its step (lines 721, 768, 834 and 964 among them), and Layer 2 follows it only where there is a gap. The modern proof of equal numbers of molecules at equal p and t is not in this chapter. The chapter says so three times (head line 49, Not found item 12 at line 1216, and the kinetic proof at lines 523 and 524); N2 asks for the chapter number. Status labels are present on every numbered result that I opened. Forbidden phrases ("it can be shown", "easy to see", "obviously", "clearly", "it is clear", "trivial", "straightforward", "left as an exercise", "well known", "one can show", "it follows that" as a bare assertion): none in the author's own sentences. The words occur only in quotations (lines 127, 177 and 1021).

## 2. Measured findings: the four items

| Finding | (1) Equation | (2) Data | (3) Inference | (4) Uncertainty, method | Verdict |
|---|---|---|---|---|---|
| Mean of 12 residues 101.3667 (10.2) | yes | yes (p. 146) | yes | (d) on 12 inputs of 0.05 | correct: 101.317 to 101.417 |
| Hydrogen for 100 of oxygen, 199.1 and 199.89 | yes | yes | yes | (d) on 0.004 | correct: 199.75 to 200.05 |
| Atoms per volume of Dalton, 16 rows (10.95) | yes | yes (p. 560) | yes | (d) on the specific gravity, the weight of the atom and the ".08" | correct except B1 (the percentages of two rows) |
| 125 against 120 (10.99) | yes | yes (p. 433, p. 331) | yes | (d) | **B2** |
| 62.5 against 62.24 to 62.76 | yes | yes (Henry's 120) | yes | (d) on 120 | correct |
| Masses of 1811 from densities | yes | yes (pp. 252 and 253) | yes | (d) on the densities and 0.07321 | correct: all ten inside the half-unit; the tenth is a truncation |
| Modern masses, 7 values (10.197) | yes | yes (IUPAC 2023 atomic weights) | yes | (d) with the intervals of IUPAC (15.999 +/- 0.001, 1.0080 +/- 0.0002, 14.007 +/- 0.001, 35.45 +/- 0.01) | correct: the ratio 15.872 has bound 15.8707 to 15.8733; the seven ratios q lie 3.9 to 5.0 per cent below the modern figures |
| Arsenic 89 against 84.354 | yes | yes (p. 146) | yes | (d) | correct: bound 82.64 to 86.11, so 89 is outside |

Layer 2 of 10.4 (the proof of equal numbers from the equal mean kinetic energy) is given as a premise and sent to a later chapter. N2 asks for the chapter numbers (20 and 22).

## 3. Numbers recomputed from the printed data

I recomputed about 300 printed numbers. They agree with the text, except those in B1, B2 and B3.

Dates, weekdays, intervals and ages. All agree: 21 Jan. 1805 (Monday); 31 Dec. 1808 (Saturday), 1440 days after 21 Jan. 1805; 7 June 1809 (Wednesday), 158 days after 31 Dec. 1808; 13 Nov. 1809 (Monday), 317 days after; 11 Dec. 1809 (Monday), 28 days after 13 Nov.; 26 Feb. 1810 (Monday); 1 Aug. 1810 (Wednesday), 156 days after 26 Feb.; Friday 28 Sept. 1810 (the letter of Berthollet), 58 days after 1 Aug. and 214 days after 26 Feb.; the preface "Nov. 1810" is 34 to 63 days after the letter and 213 to 272 days after the reading of the memoir of 21 Feb. 1811 (Thursday); 30 Sept. 1813 (Thursday); 23 Nov. 1813 (Tuesday, iodine shown to Davy), 54 days after 30 Sept.; 8 Dec. 1813 (Wednesday), 15 days after; 11 Mar. 1814 (Friday), 108 days after 23 Nov.; 30 Apr. 1814 (Saturday), 50 days after; 8 Oct. 1814 (Saturday, Berzelius to Gilbert), 2321 days before 14 Feb. 1821 (Wednesday); 24 July 1822 (Wednesday, decree), 525 days after 14 Feb. 1821; 6 Nov. 1822 (Wednesday), 105 days after 24 July 1822; 30 Nov. 1826 (Thursday), 1485 days after 6 Nov. 1822. Ages: Avogadro, born 9 Aug. 1776, is 45 years 11 months 15 days old at the decree of 24 July 1822 and 44 years 6 months 5 days old on 14 Feb. 1821; Ampère, born 20 Jan. 1775, is 38 years 10 months 3 days old on 23 Nov. 1813 and 39 years 1 month 19 days old on 11 Mar. 1814; Gay-Lussac, born 6 Dec. 1778, is 30 years 0 months 25 days old on 31 Dec. 1808.

Bounds. For every printed input I took the half-unit of its last printed digit and enumerated the corners. Agreed: the mean of the 12 residues (101.317 to 101.417); 199.1/(1 - 0.004) = 199.90, bound 199.75 to 200.05; the mean of 12 residues in 10.1 (the second set, 101.7333, bound 101.683 to 101.783); 300 - 101.3667 = 198.633, bound 198.58 to 198.68; the 16 rows of Dalton's Table 1 (hydrogen 1000 and the 15 others: 15 inside, sulphurous acid 1064.8 with the bound 981.8 to 1159.7 outside the print 1170; ammonia 1250 with the bound 1076.9 to 1466.7 contains 1330; oxymuriatic acid 1060.3 contains 1060); 100 x 75/120 = 62.5, bound 62.24 to 62.76; Davy's weights converted to volumes: 50.91, 111.54 and 209.87 per 100 of azote at the densities of 1808; water by volume 100 : 204.7; nitrous gas 108.9 requires the density ratio 1.1663 and 1.1387 is the one printed; the oxymuriatic gas 103.30 against 103.2 (bound 103.23 to 103.37); sulphurous gas O per 100 of S: 95.02 (bound 94.98 to 95.06); the masses of 1811 (O 15.0743 with the bound 15.0732 to 15.0754, N 13.2377 with the bound 13.2367 to 13.2386, carbon 11.3646, mercury 13.2643 and its bound 13.2484 to 13.2803); the 7 modern ratios q (section 2); the nine sets of weights; potash 29.986 and the ratio 1.0051.

The rule of the "nearest simple ratio" with k and m up to 3 (11 pairs of Table 2): the 4 exact are water, oxymuriatic acid, sulphuric acid and the muriate of ammonia; the other 7 are deviations of 6.7 to 20.0 per cent. The "4 of 11" of the text agrees with this.

Problems and Solutions 10.1 to 10.9. I recomputed every part. All agree, among them: 10.1 mean 101.3667 and the bound; 10.2 199.90 and 0.40 per cent; 10.3 the 15 of 16 and 1064.8; 10.4 the half-unit boxes of the 1811 masses; 10.5 the ratio q for the seven bodies; 10.6 the 23 polyhedra with 4a + 6b = v; 10.7 84.354 and 89; 10.8 16.026/15.074 = 1.0632; 10.9 the nine ratios to 15.872.

## 4. Scripts (run from `~\Downloads\my_history_book`)

Run caveat. `ep101_numbers.py` to `ep105_numbers.py` import `ep10_lib`. Under `python -X utf8 -I` they stop with `ModuleNotFoundError: No module named 'ep10_lib'`, because `-I` removes the script directory from the path. Run them as `python -X utf8 code/ch10/<script>.py` (without `-I`). The other scripts ran in both ways.

| Script | Result |
|---|---|
| `units.py` | PASS |
| `ep101_numbers.py` | PASS (169) |
| `ep102_numbers.py` | PASS (49) |
| `ep103_numbers.py` | PASS (80); lines 126 and 127 must change with B2. It asserts the text of B1 as written (lines 77 and 78), so B1 needs no change in it |
| `ep104_numbers.py` | PASS (73); the sympy checks of lines 36 to 45 pass |
| `ep105_numbers.py` | PASS (95) |
| `ep106_numbers.py` | PASS (108) |
| `ep107_numbers.py` | PASS (145); 63 comparisons, 3 over the tolerance of the code |
| `ep108_numbers.py` | PASS (87) |
| `ep109_numbers.py` | PASS (73); lines 194 to 198 must change with B3 |
| `ch10_modern_masses.py` | PASS |
| `problems.py` | PASS (71) |
| `symbol_scan.py` | "0 undeclared uses", PASS |
| `xref_check.py` | PASS; 4 equation numbers out of order in the text (10.91, 10.92, 10.93, 10.94). That is information and not a failure |
| `figures.py` | PASS (267 assertions); `git status` unchanged |

A script passes when it checks the text as written. `ep103_numbers.py` and `ep109_numbers.py` pass because they check the same wrong sentence (B1) and the same count of 19 (B3). The checks do not test the sentence against the other parts of the chapter.

## 5. Records checked

- `EVIDENCE.md` lines 37318 to 37375 (memoir of 1808, section 2.3 table and 2.4 recomputation): rows 1 to 16 of the table, the densities, the weight pairs that each sum to 100, the 27 values of 2.4. All agree with section 10.1, including the point that the memoir prints no temperature and no pressure.
- `EVIDENCE.md` lines 37523 to 37562 (Dalton 1810, pp. 555 to 560): Table 1 with 16 gases, Table 2 with 17 compounds, the recomputation of weights and the 4 of 11 simple ratios; the first sentence about the recomputation that "ammonia 1240 against 1330 FLAG, sulphurous acid 1052 against 1170 FLAG" is the record's own and uses a different recomputation (from the weights); this chapter uses the specific gravity and the weight of the atom. The two readings give a different computed value and the same flag. The chapter says which it uses.
- `EVIDENCE.md` lines 38260 to 38361 (Avogadro 1814): 27 bodies as 4 + 5 + 10 + 8, with §IV on pp. 146 to 152 and barium, strontium, aluminium and silicium on pp. 150 to 152. This is the record for B3.
- `ch10/BRIEF.md` hard rules 1 to 16 and `CH10-PLAN.md` section 5 item 4 (the flag "proved in chapter n" only when the chapter text fixes it): see N2.
- I did not open any page image and I used no network. The numbers of 10.1 to 10.8 that rest on a page image I checked only against the record, the code and the text.

## 6. Blocking defects (exact Old and New text)

### B1. The base of two percentages is reversed (line 377)

Line 377 says that the print 1170 is "9.0 per cent above the computed 1064.8", and that the print 1330 is "6.0 per cent above the computed 1250". Print/computed - 1 gives 1170/1064.8 = 1.0988, which is 9.9 per cent, and 1330/1250 = 1.064, which is 6.4 per cent. The script `ep103_numbers.py` lines 77 and 78 assert the other base: computed/printed - 1 = -9.0 and -6.0 per cent. The number is right, the sentence describes the other ratio. The smallest repair is to the text, so that the script does not change.

Edit in `ch10/chapter10.md`, line 377:

1. Old: `the print 1170 is 9.0 per cent above the computed 1064.8, and the bound is 982 to 1160.`
   New: `the computed 1064.8 is 9.0 per cent below the print 1170 (1064.8/1170 = 0.910), and the bound is 982 to 1160.`

2. Old: `the number for ammonia, 1330, is 6.0 per cent above the computed 1250 and inside the wide bound`
   New: `the computed 1250 for ammonia is 6.0 per cent below the print 1330 (1250/1330 = 0.940), and the print is inside the wide bound`

The same two sentences are in `ch10/ep103.md` line 45 (an input to `assemble.py`); change them there, or the next assembly restores the wrong base. `ch10/chapter10.html` is regenerated by the build.

### B2. The bound "4.0 to 6.0" treats the derived 125 as a printed input (line 453)

Line 453: "The difference is 5, which is 4.0 per cent of 125; with both numbers at their half-unit it is between 4.0 and 6.0". The 125 is not printed. It is 250/2, with the printed 250 (Dalton, "250 of hydrogen", p. 433). The printed inputs are 250 and 120, each a whole number with half-unit 0.5. The difference is 250/2 - 120, and with the corners (249.5 or 250.5, 119.5 or 120.5) it is 4.25 to 5.75. That is 3.4 to 4.6 per cent of 125. The sentence also writes one range in units (4.0 and 6.0) after a value in per cent (4.0 per cent), which a reader can take as the same quantity. The script (`ep103_numbers.py` lines 124 to 127) gives the derived 125 a half-unit of 0.5 and asserts 4.0 and 6.0.

Edit in `ch10/chapter10.md`, line 453:

1. Old: `The difference is 5, which is 4.0 per cent of 125; with both numbers at their half-unit it is between 4.0 and 6.0 <!-- code: code/ch10/ep103_numbers.py §C -->.`
   New: `The difference is 5, which is 4.0 per cent of 125. The printed inputs are 250 and 120, each with the half-unit 0.5, so the difference 250/2 - 120 is between 4.25 and 5.75, which is 3.4 to 4.6 per cent of 125 <!-- code: code/ch10/ep103_numbers.py §C -->.`

Edit in `code/ch10/ep103_numbers.py`:

2. Line 126: replace `c, lo, hi = bound(lambda a, b: a - b, ["125", "120"])` with `c, lo, hi = bound(lambda h, b: h / 2 - b, ["250", "120"])`.
3. Line 127: replace `(4.0, 6.0))` with `(4.25, 5.75))` and the message with `"C the difference 250/2 - 120 with both printed numbers at their half-unit"`.

The same sentence is in `ch10/ep103.md` (the section file read by `assemble.py`); change it there too.

### B3. "19 bodies" in 10.376 contradicts 23 bodies in 10.272 (line 1068)

Line 844 (10.272): "4 + 5 + 10 + 8 = 27, which is 23 bodies besides the four gases", and it states that the count of 19 of the evidence "stopped at magnesium; the last four, from barium to silicium, are also in the memoir". Line 1068 (10.376) keeps the old count: "a mass of the molecule for 19 bodies besides oxygen, hydrogen, azote and chlorine ... potassium, sodium, calcium and magnesium (pp. 134 to 150)". The record (`EVIDENCE.md` lines 38260 to 38361) puts barium (261), strontium (201), aluminium (34.28) and silicium (27.33) on pp. 150 to 152, in §IV (pp. 146 to 152). The script `ep109_numbers.py` lines 194 to 198 list `bodies19` and assert 19 and 19 + 4 = 23, so it asserts the old count of 19, and its last line asserts 19 + 4 = 23 as the count of bodies with a mass. The count of bodies with a mass in the memoir is 27, so that last assertion is also wrong against line 844.

Edit in `ch10/chapter10.md`, line 1068:

1. Old: `The memoir of 1814 gives a mass of the molecule for 19 bodies besides oxygen, hydrogen, azote and chlorine: carbon, sulphur, phosphorus, "fluorium" (a conjecture), boron, mercury, iron, manganese, silver, gold, lead, copper, tin, antimony, arsenic, potassium, sodium, calcium and magnesium (pp. 134 to 150)`
   New: `The memoir of 1814 gives a mass of the molecule for 23 bodies besides oxygen, hydrogen, azote and chlorine: carbon, sulphur, phosphorus, "fluorium" (a conjecture), boron, mercury, iron, manganese, silver, gold, lead, copper, tin, antimony, arsenic, potassium, sodium, calcium, magnesium, barium, strontium, aluminium and silicium (pp. 134 to 152)`

Edit in `code/ch10/ep109_numbers.py`:

2. Lines 194 and 195: add `"barium", "strontium", "aluminium", "silicium"` to the end of the list `bodies19` and rename it `bodies23`.
3. Lines 196 to 198: replace the three `chk` calls with `chk("bodies of the memoir of 1814 other than oxygen, hydrogen, azote and chlorine", len(bodies23), 23)`, `chk("distinct", len(set(bodies23)), 23)` and `chk("with those four gases, bodies that carry a mass in the memoir", len(bodies23) + 4, 27)`.

The sentence in 10.376 (the test of the claim "all simple bodies") stays: "Partly supported; 'all' is not." The conclusion is the same with 23 and with 19, but a reader who compares line 1068 with line 844 finds two counts.

The same sentence is in `ch10/ep109.md` (the section file read by `assemble.py`); change it there too.

## 7. Non-blocking items

- N1. Line 62 (head table) and line 846: "27 bodies, 3 flags" and "In 60 of them the print is within the tolerance; the 3 that are not are arsenic from the sulphide, the oxygen per 100 of arsenic with 89, and the fluorium radical in oxygen units". Section 10.3 and the note at line 1154 use "flag" for the three letters H, U and D. The 3 here are comparisons over the tolerance set in the code, and not flags. Then line 850 says "only arsenic is a real difference", and the fluorium radical is one of the 3. Replace "3 flags" at line 62 with "3 comparisons over the code tolerance". The note [^107-4] (line 1399) already says that the tolerances are not the half-units and that only arsenic is a real difference. Repeat in the sentence at line 846: "of these, only the two arsenic comparisons are outside the half-unit bound; the fluorium radical agrees with 10 at its half-unit (flag H)".
- N2. Lines 49, 523 and 524, and Not found item 12 at line 1216: "proved in a later chapter" has no chapter number. `CHAPTER-LIST.md` has chapter 20 (Clausius, 1857; pV = (2/3) n E_tr) and chapter 22 (Maxwell; the equal mean vis viva of gases at equal t). The plan (`CH10-PLAN.md` section 5 item 4) allows the flag "proved in chapter n" only when the chapter text fixes it. If the chapter list is final, write "(proved in chapter 20, for pV = (2/3) n E_tr, and chapter 22, for the equal mean energy)". If it is not final, keep the text and say in the handoff that the numbers are open.
- N3. Line 860, table row `| potassium | 75 | 74 | +1.35 | yes |`: Davy's 75 and Avogadro's 74 give the ratio 1.0135, with the bound 1.0000 to 1.0272. The lower end of the bound is exactly 1.0000 (the corner 75 -> 74.5 and 74 -> 74.5), and the upper end is 1.0272, so "yes" holds only because the ratio 1 touches the bound at one corner. State this in the row: "bound 1.0000 to 1.0272, touches at 74.5 for both". The conclusion does not change.
- N4. Line 617: the count of the division shows only an average over the molecules. The step "each molecule of oxygen gives two parts" holds if every molecule is identical (the premise of the hypothesis at (10.140)). State this premise at line 617 in one clause: "if all the molecules of oxygen are identical".
- N5. Section 10.5: the Layer 2 statement that the division of the molecule is "the only way out" is correctly denied at line 617 ("does not show ... that the division is the only way out"). A reader may ask for the alternatives that Dalton and Berzelius offered. This is one sentence at line 617, and the record has them (EVIDENCE.md Part 15). No change needed for the proof.
- N6. N6 (the table of symbols) does not list n_X of 10.3 (the number of atoms per volume of the gas X), and the letter p occurs in (10.144) outside the phrase "equal p and t". Add n_X to N6 with "number of atoms of the gas X in a given volume (Dalton's column)", and add to N6 that p in (10.144) is the pressure, as in the phrase "equal p and t".
- N7. Line 545 has a stray ", ." at the end of the list: "of iron and of the other metals,. Those are read in 10.5." Replace `of iron and of the other metals,. Those` with `of iron and of the other metals. Those`.
- N8. `xref_check.py` prints 4 equation numbers out of order (10.91, 10.92, 10.93, 10.94), and the text says in line 1174 that they stand in §10.3 before an earlier number. They follow the order of the argument. No change needed; mention it in the handoff so that stage V of a later chapter does not count it as a failure. `ep10*` scripts need `python -X utf8` without `-I` (section 4); put that line in `HANDOFF.md`.

## 8. Overall axis P

The proofs are correct. Every Layer 1 gap is named. Layer 2 appears only where there is a gap, and it states its assumptions. The modern proof of equal numbers is sent out of the chapter in three places, and it needs the chapter numbers (N2). Every uncertainty bound that I rebuilt from the half-units of all printed inputs agrees with the text, except the bound of B2. The only wrong numbers in the text are the two percentages of B1 and the count of B3.

A reader who follows the proofs finds no step that the text does not give. The three blocking defects are not errors of reasoning. B1 is a sentence that describes the other ratio. B2 is a bound taken on a derived number as if it were printed. B3 is a count that the chapter corrected in 10.7 and left in 10.9. Each repair is a replacement of one sentence plus at most three script lines.

After B1 to B3: r = 1 and g = 0 in my sample, so axis P is 4 on the rubric. The items N1 to N8 do not change the score.

What I did not do: I did not open any page image (the numbers of the pages that the chapter marks IMG are checked against the record only); I did not run `ch10_copy_step6.py`, `assemble.py`, `add_*`, `build_html.py`, `break_wide.py` or `render_check.py`; I did not read `ch10/REVIEW-B.md` or any other reviewer's file; and I did not check the HTML.
