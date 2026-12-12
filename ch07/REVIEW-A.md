# Review A of chapter 7: axis P (proofs, measured findings) and the numbers

Reviewer: independent model (Sonnet 5.5), working alone, no sub-agents. File reviewed: `ch07/chapter07.md` (commit 9e0f6cc; working copy at HEAD bd2d9c3; 1275 lines of text, notes after). Line numbers are lines of this file as I read it.
Rules applied: `PIPELINE.md` "Rules for every agent" and stage V; `ch07/ASSEMBLY.md` (21 resolutions, joins, open doubts). Form: `ch06/REVIEW-A.md`.
Scope given: axis P, the numbers, every date conversion and weekday, the uncertainty bounds against the half units of the printed INPUTS (not the result), the N6 table and Problems 7.1 to 7.9 (written at assembly), and a look at the page images for the key numbers.

Verdict: **FAIL on axis P and the numbers, 2 blocking defects (B1, B2: two uncertainty bounds that do not follow the half units of the printed inputs, and the sentences that conclude "outside the bound" from them). 6 non-blocking items.** This is the same kind of defect as B1 and B2 of chapter 6, and the chapter states the rule against it itself (N4: the bound comes from the coarsest raw datum). B1 changes one inference ("outside every bound") to "inside the bound, if the printed temperature 79 1/2 is not exact". B2 changes a bound from ±0.491 to ±1.20 degree and reverses "outside that bound" to "inside it" in two places. No other conclusion of the chapter changes. Every other number I recomputed agrees, including all dates and weekdays and all nine Problems.

## 0. Method

- I read the sections 7.3 to 7.8 in full (the Situation, the Work, the Consequence of each), the N-tables (N2 to N6), the Problems 7.1 to 7.9 and the Solutions. For 7.1, 7.2 and 7.9 I did not read every line of prose. I checked them through the saved scripts, through a search of the text and notes for every bound, date and number that the later sections cite, and through my own recomputation of the dates.
- I recomputed with my own Python (`datetime`, `fractions`, a corner search over the half-unit boxes) the printed numbers of 7.3 to 7.8 and the Problems and Solutions: about 300 numbers, every weekday, every day count and every age in the sections I read. For the rest I compared the text with the output of the saved scripts.
- I ran the scripts of `code/ch07/` that write nothing (section 4). I did not run `assemble.py` or any script that writes.
- I opened these page images (copies on disk in the scratchpad of the writing stage): Mém. 1780 p. 375 and p. 376 (the sheet-iron trial and the vessel), p. 377 (the mixture table and the unit of 60), p. 380 (Article III, the formula) and p. 384; Cavendish, Phil. Trans. 73, p. 308 (the freezing point of quicksilver); Traité tome 2 pp. 78 and 79 (the tôle example). The numbers that I read on them agree with the text: 7,7070319; "7 livres 11 onces 2 gros 36 grains"; "1 livre 1 once 5 gros 4 grains" with the decimal 1,109795; "environ 78 degrés"; 0,85369; 0,110770; on p. 377 "14 o 2 g 62" and "1. 8. 3. 60" and the values 60 and 60,856; on p. 308 the reading "32" printed as a whole number. The image of p. 78 reads "2 gros" where the machine text reads "1 gros", as the chapter says (line 928). I did not open Crawford 1788 p. 489 (the table 4.7490, 1.7900), and I did not open the images of 7.1, 7.2 and 7.9.
- I did not open EVIDENCE.md or LEDGER.md rows.
- I wrote only this file. I did not touch `ch07/REVIEW-B.md` and I did not commit.

## 1. Results and proofs: verdicts

| Group (equations) | Section | Verdict | Evidence |
|---|---|---|---|
| Cavendish's thermometer G, rescale (7.70), (7.70a) | 7.3 | **B2** | Rescale −38.704 and the differences 0.765 and 0.802 agree; the bound ±0.491 is on one reading only. |
| Section 7.3 chain (7.71) to (7.76) | 7.3 | Correct | The dates, the weekdays and the day counts agree. |
| Crawford, Magellan, Wilcke tables (7.2 group) | 7.2 | Correct; N1 | Rows recomputed from the printed data; row 6 wording is N1. |
| The unit of 60 degrees (7.103) | 7.4 | Correct | 58,716, 60 and 60,856: mean 59.857, spread 2.14, 3.6 per cent; 70 × 4.5/5.25 = 60. |
| Weights of the sheet-iron trial (7.104) | 7.4 | Correct | 55041 + 11868 + 4119 = 71028 grains = 7.70703125 livre; 7,7070319 is 6.5e-7 above, 0.006 grain; 10156 grains = 1.1019965; the decimal 1,109795 is 71.87 grains higher; with 6 gros 10228 grains, 0.13 grain from the decimal. |
| Specific heat of the sheet iron (7.105) | 7.4 | Correct | c = 0.109989 from the words (4.1e-6 above the print); bound 7.7e-6; 0,1107675 from the decimals; 0.71 per cent. |
| The vessel and the water (7.106) | 7.4 | **B1** | 0.252798, 5.79e-4, 5.3 grains, 58.7166 agree; the sentence "outside every bound that the printed digits allow" is wrong. |
| Vessel's ice does not depend on the unit (7.113) | 7.4 | Correct | SymPy: M_v J_t t_v/(M_t t_t). |
| Article III (x = 60(g−y)/[m(a−c)+n(b−c)]) and the table of 12 specific heats | 7.5, 7.6 | Correct | Formula as on p. 380; x = 1537.80 with the printed inputs; D = 0.0596936. |
| Two hypotheses, conservation, reversal, the p. 365 sentence (7.150) to (7.156) | 7.5 | Correct | Layer 1 and Layer 2 each present; the counter-case c = 1 + t/100 gives 78, 34.5, 75/7 = 10.714, 750/78 = 9.615, 63, 132, 2.0952. |
| Article IV: charcoal, phosphorus, nitre, guinea pig (7.184 onward) | 7.6 | Correct | 3021.1/4037.5 = 0.74826; 13 and 10.38; the animal and charcoal counts. |
| Crawford 1779 against 1788 (7.240) | 7.7 | Correct | 87/4.7490 = 18.32 ± 0.11, 18.6/1.7900 = 10.39 ± 0.03, 18.32/10.39 = 1.763 = 4.677/2.653; 4.6774 against the print "4.6" (truncation). Table of 1788 not opened by me. |
| The date of the memoir (7.241) | 7.7 | Correct | 18 June 1783 Wednesday; 28 June 1783 Saturday; 10, 345 and 335 days. |
| Credits to Black, Wilcke (7.243), (7.244) | 7.7 | Correct | 1781 − 1772 = 9, 1803 − 1772 = 31, 1784 − 1781 = 3. |
| The word "calorique", 33 simple substances (7.260), (7.261) | 7.8 | Correct | 5 + 6 + 17 + 5 = 33; 14 and 644 days; Wednesday, Wednesday. |
| The tôle example in the Traité and the memoir (7.263) | 7.8 | Correct | x = 0.853688 (print 0,85369, inside 5e-6); c = 0.110767 (print 0,110770, 2.5e-6 above, outside 5e-7); c from the words 0.109989 (print 4.1e-6 below, inside the grain bound 7.7e-6, outside 5e-7); difference 7.85e-4 = 0.71 per cent = 785 times 1e-6; half a degree of 78 moves c by 7.05e-4 (0.64 per cent); 7.78e-4 − 7.85e-4 = −6.7e-6. |
| Reports of February 1789 (7.264) | 7.8 | Correct | 4 February Wednesday, 6 February Friday, 7 February Saturday. |
| Laplace, Black, Kirwan and Crawford to 1827 (7.9) | 7.9 | Correct | The two readings of the death of Laplace (5 March or 5 May 1827) are both shown; ages and day counts agree with `datetime`. |
| N1 to N6 | head, end | Correct, except the vessel row and the §7.3 absence of a row for the modern value | See section 6. The N6 table: every entry I compared with the section where it is used agrees (V_0, V_red, V_after, h, f, W, k, v_i included). |
| Problems 7.1 to 7.9, Solutions 7.1 to 7.9 | end | Correct | Section 3. |

Layer 1 and Layer 2: each Layer 1 gap that I found is named "Gap" at its step, with Layer 2 after it. Status labels are present on every numbered result that I opened. The assumption "[assumption]" for the modern value of the freezing point of mercury (−38.8344 degrees C, ITS-90 triple point, which is −37.902 on Fahrenheit's scale) is stated before use.
Forbidden phrases ("it can be shown", "easy to see", "obviously", "clearly", "it is clear", "trivial", "straightforward", "left as an exercise", "see another book", "well known", "one can show"): I searched the chapter. No hit in the author's own sentences.

## 2. Measured findings: the four items

| Finding | (1) Equation | (2) Data | (3) Inference | (4) Uncertainty, method | Verdict |
|---|---|---|---|---|---|
| Freezing point of quicksilver, G rescale (7.70) | yes | yes | yes | (d) **wrong bound** | **B2** |
| Mean of the three values for the unit of 60 (7.103) | yes | yes | yes | (b), three values | correct |
| Weights of the trial (7.104) | yes | yes | yes | (d) | correct |
| Specific heat of sheet iron (7.105) | yes | yes | yes | (d), (a) | correct |
| Vessel's ice, 0,252219 (7.106) | yes | yes | yes | (d) **wrong bound** | **B1** |
| Crawford 1779 against 1788 (7.240) | yes | yes | yes | (d) | correct |
| The tôle example, Traité against memoir (7.263) | yes | yes | yes | (d), grain bound | correct |
| Article III value x (7.181) | yes | yes | yes | (d) | correct |

## 3. Numbers recomputed from the printed data

They agree with the text, except these:

| Place | Printed | Computed | Cause |
|---|---|---|---|
| 565, 1169 | "outside every bound that the printed digits allow (±5e-5 livre of vessel moves the ice by 7e-6)" | the bound from 1,7347 (±5e-5), 0,109985 (±5e-7) and the fraction of 79 1/2 (±1/4 degree) is ±8.03e-4; the difference 5.79e-4 is 0.72 of it | B1: only one of three inputs is in the bound |
| 371, 379, 463 | "bound ±0.491 ... both differences outside"; "0.76 ... outside that bound" | bound ±1.20; the differences 0.765 and 0.802 are 0.64 and 0.67 of it | B2: the bound uses one raw reading of the three |
| 323 | "to the third decimal" (24.777 from A = 58) | A = 58 gives 24.7778; 24.777 is a cut of it, not a rounding to the third decimal (24.778) | N1 |

Dates, weekdays, ages and day counts. All agree with `datetime`: 18 June 1783 Wednesday; 28 June 1783 Saturday; 28 May 1784 Friday; 345 and 335 days; 18 April 1787 and 2 May 1787, both Wednesday, 14 days apart; 644 days from 2 May 1787 to 4 February 1789; 4 February 1789 Wednesday, 6 February Friday, 7 February Saturday; 2, 6 and 12 years (Traité against Méthode, memoir and the volume of 1777). The Republican date (year II begins 22 September 1793, months of 30 days) and the two readings of the death of Laplace (5 March and 5 May 1827) agree. The conflicts of date (18 or 28 June 1783) are shown, not repaired: correct.

Problems and Solutions. I recomputed each answer from the printed data of its section: Problem 7.1: 1363 × 3/47 = 87, 87/18.6 = 4.6774; 7.2: −38.704; 7.3: x = 5.016 and 5.518; 7.4: D = 0.0596936, x = 1537.80; 7.5: 7.356; 7.6: 8269.71; 7.7: 18.32 and 10.39; 7.8: 2.653; 7.9: 165, 108 and 61 (the counts). All agree. All data of the Problems are printed values of the sections or stated assumptions.

## 4. Scripts (run from `~\Downloads\my_history_book`, `python -X utf8 -I`)

| Script | Result |
|---|---|
| `units.py` | PASS (333) |
| `ep71_numbers.py`, `ep71_sympy.py` | PASS (62, 11) |
| `ep72_numbers.py`, `ep72_sympy.py` | PASS (185, 19) |
| `ep73_numbers.py` | PASS (84) |
| `ep74_numbers.py` | PASS (116) |
| `ep75_proofs.py` | PASS (37) |
| `ep76_checks.py` | PASS (160) |
| `ep77_numbers.py` | PASS (48) |
| `ep78_numbers.py` | PASS (64) |
| `ep79_dates.py` | PASS (119) |
| `problems.py` | PASS (75) |
| `symbol_scan.py` | PASS, 0 undeclared symbols |
| `xref_check.py` | PASS; 153 notes; 27 out-of-order numbers (N5) |
| my scratchpad scripts | My own recomputation of sections 1 and 3 |

A PASS does not catch B1 or B2. `ep74_numbers.py` lines 160 to 162 assert "a change of 5e-5 livre in the vessel weight moves the ice by 7e-6", and `ep73_numbers.py` lines 116 and 126 assert the bound 0.491 and "outside the bound +-0.491". Each script checks the arithmetic of a bound that is itself too small.

## 5. Records checked

I did not open EVIDENCE.md or LEDGER.md rows. Where a note cites a row (7:L-I7-x, 7:L-M7-x, 7:L-C7-x) I checked only that the number in the text matches the number in the saved script. Ledger checking stays with stage V-B and the assembly record.

## 6. Blocking defects

Each item gives the line, the defect, and the full replacement text.

**B1. Line 565 (also the N4 vessel row at 1169, and `ep74_numbers.py` lines 160 to 162): the vessel's ice 0,252219 against 0.252798 is declared "outside every bound that the printed digits allow". The bound counts one of the three printed inputs (gap type (d), a wrong step).** The ice melted by the vessel is V = M c t/60 with M = 1,7347 (4 decimals), c = 0,109985 (6 decimals) and t = 79 1/2 (a printed fraction of a degree). Method (d) is half of the last printed unit of each input: ±5 × 10⁻⁵ on M, ±5 × 10⁻⁷ on c, and ±1/4 degree on t (the last printed unit of "79 1/2" is 1/2 degree). The partial derivatives are c t/60 = 0.14573 per livre, M t/60 = 2.2985 and M c/60 = 0.003180 per degree. They give ±7.29 × 10⁻⁶, ±1.15 × 10⁻⁶ and ±7.95 × 10⁻⁴ on V, and ±8.03 × 10⁻⁴ together. The difference is 5.79 × 10⁻⁴ (0.252798 − 0.252219), which is 0.72 of that bound. The printed 0,252219 follows exactly from t = 79.318 degrees (0.182 degree below 79.5, inside the 1/4 degree). Without the temperature the chapter's statement holds only if 79 1/2 is taken as exact, and the memoir does use 79 1/2 as exact in its own proportion for the water (p. 376, "si 3,714578 répondent à 79 1/2"). The text must say both. The sentence that the weight 1.7307 would be needed stays true as an arithmetic fact if t is exact.
- Old (line 565): "The vessel weight that gives 0,252219 is 1.7307 and not 1,7347 <!-- code: code/ch07/ep74_numbers.py §4 -->. The difference is outside every bound that the printed digits allow: a change of $5 \times 10^{-5}$ livre in the vessel weight, the half-unit of its fourth decimal, moves the ice by $7 \times 10^{-6}$ <!-- code: code/ch07/ep74_numbers.py §4 -->."
- New (line 565): "If 79 1/2 and 0,109985 are taken as exact, the vessel weight that gives 0,252219 is 1.7307 and not 1,7347 <!-- code: code/ch07/ep74_numbers.py §4 -->. The half units of the three printed inputs are these: $5 \times 10^{-5}$ livre on 1,7347 moves the ice by $7.3 \times 10^{-6}$; $5 \times 10^{-7}$ on 0,109985 moves it by $1.1 \times 10^{-6}$; and 1/4 degree, half of the last printed unit of 79 1/2, moves it by $7.95 \times 10^{-4}$. Together they give $\pm 8.03 \times 10^{-4}$, and the difference of $5.79 \times 10^{-4}$ is inside it <!-- code: code/ch07/ep74_numbers.py §4 -->. A temperature of 79.318 degrees, which is 0.18 degree below 79 1/2, gives 0,252219 from 1,7347 and 0,109985 <!-- code: code/ch07/ep74_numbers.py §4 -->. The memoir uses 79 1/2 as exact in its proportion for the water, so the book does not say that the vessel was at 79.318 degrees. It says that the printed digits, with the half unit of the temperature, do not exclude the difference."
- Old (line 1169, N4 row): "(d) on the grain and on the 4 decimals of 1,7347 | the difference +5.8e-4 of the vessel lies outside any bound that the printed digits of 1,7347 allow (±5e-5 livre of vessel moves the ice by 7e-6); the difference −4.5e-6 of the flask lies inside the grain bound 1.4e-5 |"
- New (line 1169): "(d) on the grain, on the 4 decimals of 1,7347, on the 6 decimals of 0,109985 and on the 1/2 of 79 1/2 | the difference +5.8e-4 of the vessel lies inside the bound ±8.0e-4 (1,7347: 7.3e-6; 0,109985: 1.1e-6; 1/4 degree of 79 1/2: 7.95e-4); it lies outside ±8.4e-6, the bound of the two weights if the temperature is taken as exact; the difference −4.5e-6 of the flask lies inside the grain bound 1.4e-5 |"
- Line 1133 (the N3 note on the vessel): the sentence "The vessel weight that gives 0,252219 is 1.7307 (printed 1,7347)." stays. Add before it: "With 79 1/2 and 0,109985 taken as exact, ". The numbers do not change.
- Script `ep74_numbers.py` lines 160 to 162: add after line 162 `bound = c*F("79.5")/60*F(5,10**5) + F("1.7347")*F("79.5")/60*F(5,10**7) + F("1.7347")*c/60*F(1,4)` (value 8.03e-4) and `truth("difference 5.79e-4 is inside the bound 8.03e-4", abs(v - F("0.252219")) < bound)` and `chk("t that gives 0,252219 is 79.318", round(float(F("0.252219")*60/(F("1.7347")*c)), 3), 79.318)`. Keep the check at line 161 as the bound of the weight alone.

**B2. Lines 371, 379 and 463 (and `ep73_numbers.py` lines 116, 119 and 126): the bound ±0.491 of the freezing point of quicksilver counts the reading of the mercury only. The conclusion "both differences are outside the bound" and "outside that bound" does not follow (gap type (d), a wrong step).** The rescale is t = f₀ + (t_G − f₀) 180/(B − f₀) (7.70), with three raw readings that the chapter itself prints: f₀ = 32 (freezing of water on G), t_G = −40 (mercury) and B = 215.3 (boiling). On p. 308 of Cavendish (image read) the readings 32 and −40 are whole degrees and 215,3 has one decimal. Half units: ±1/2 on f₀, ±1/2 on t_G, ±0.05 on B. The partial derivatives give ±0.686 degree (f₀), ±0.491 (t_G) and ±0.019 (B): the sum is ±1.196, which is ±1.20. The search of the 8 corners of the box gives −39.902 and −37.513 as the extremes (central value −38.704). The modern value −37.902 is inside this interval, 0.802 from the centre (0.67 of the bound), and Cavendish's −38 2/3 (0.765 below the modern value) is inside as well (0.64 of the bound). The bound of ±0.491 appears in three places; the chapter's own rule N4 (the bound comes from the coarsest raw datum behind the number) asks for all the readings. Line 1176 (N4 row for 38 2/3 against the rescale) needs no change: it is about the print in thirds.
- Old (line 371): "(4) *Uncertainty.* Method (d), on the raw datum. The reading of G is printed to the whole degree, so its half-unit is 1/2 degree on G. Carried to the true scale by the factor 180/183.3 = 0.9820, it is ±0.491 degree <!-- code: code/ch07/ep73_numbers.py §2 -->. The boiling reading 215,3 has a half-unit of 0.05, which moves the result by ±0.019 <!-- code: code/ch07/ep73_numbers.py §2 -->."
- New (line 371): "(4) *Uncertainty.* Method (d), on the raw data. The readings of G for the freezing of water (32) and for the mercury (−40) are printed to the whole degree, so each has a half-unit of 1/2 degree on G. The first moves the result by ±0.686 degree and the second, carried to the true scale by the factor 180/183.3 = 0.9820, by ±0.491 degree <!-- code: code/ch07/ep73_numbers.py §2 -->. The boiling reading 215,3 has a half-unit of 0.05, which moves the result by ±0.019 <!-- code: code/ch07/ep73_numbers.py §2 -->. The three together give ±1.20 degree, from −39.902 to −37.513 <!-- code: code/ch07/ep73_numbers.py §2 -->."
- Old (line 379): "Both differences are outside the bound of ±0.491 of item (4). The book does not examine the cause. It records that a bound set by the printed digits of the readings does not cover the difference to the modern value."
- New (line 379): "Both differences, 0.765 and 0.802, are inside the bound of ±1.20 of item (4), at 0.64 and 0.67 of it. The book does not examine the cause. It records that the modern value lies inside the bound set by the printed digits of the three readings, and that the printed digits do not decide between the two values."
- Old (line 463, fragment): "with a bound of ±0.491 from the printed readings; the modern value, −37.902, lies 0.76 above it and outside that bound (7.70a)."
- New (line 463): "with a bound of ±1.20 from the printed readings; the modern value, −37.902, lies 0.76 above it and inside that bound (7.70a)."
- Search the chapter for "0.491" after the repair. It must remain only in the sentence of line 371 as the part of the bound that comes from the mercury reading. Check the Consequence of 7.3 and Problem 7.2 (they quote −38.704 and not the bound; I found no other use).
- Script `ep73_numbers.py`: after line 119 compute the 8 corners of the half-unit box with `to_true(...)` changed to take f₀, B and t_G as arguments, take the maximum distance from −38.704 (value 1.196) and assert `chk("bound on the three raw readings: +-1.20", round(max_dev, 2), 1.20)`. Replace line 126 by `truth("the difference to the modern value (0.80) is inside the bound +-1.20", abs(hg_f - t_true) < F(120, 100))`, and keep line 116 as the share of t_G (0.491).

## 7. Non-blocking defects

- N1. Line 323: "The printed 24.777 is what A = 58 would give, to the third decimal." A = 58 gives 24.7778. The print 24.777 is that value cut at the third decimal; rounded to the third decimal it is 24.778. Write "is what A = 58 would give, cut at the third decimal (24.7778)". (The chapter does the same correctly for 58,716 at line 565.)
- N2. Line 852: "the interval from the half units, 4.638 to 4.717, reaches the interval of the print, 4.55 to 4.65, only between 4.638 and 4.65". The print "nearly as 4.6" has no stated half unit; the interval 4.55 to 4.65 is the reading "4.6 to the nearest tenth", which the same sentence calls a cut. The two statements (a cut, and a rounding interval) cannot both define the interval. Write "if the print is read as a rounding of one decimal (4.55 to 4.65), the intervals overlap between 4.638 and 4.65; as a cut (4.6 to 4.7) they overlap on 4.638 to 4.7".
- N3. Line 951 (Consequence of 7.8): "because it divides the ice in decimals where the memoir's result follows the ice in words". The "because" asserts the cause of the print of the Traité. Section 7.8 itself says (line 941) that the pages do not say whether the author compared the values. The numbers support only that the Traité's result follows the decimals to 2.5e-6 and the memoir's follows the words to 4.1e-6. Write "which follows the ice in decimals, where the memoir's result follows the ice in words".
- N4. Line 845 and note 77-8: the values 4.7490 and 1.7900 of Crawford 1788 (Appendix p. 489) rest on a page image that the note says was "not opened again for this section"; note 72-12 (line 1359) says that a quotient depends on OCR digits and should be checked on the image. I did not open p. 489 either. The factors 18.32 and 10.39 depend on these two numbers. Open the image of p. 489 before the HTML stage and write "IMG" or "OCR" in the note.
- N5. `xref_check.py` lists 27 out-of-order numbers. This is the same non-blocking class as 31 in chapter 6. No action beyond the check that no number is cited before it is defined.
- N6. Add one script that reads `chapter07.md` and lists each line that contains "bound", "half-unit" or "outside", with the inputs and their printed decimals as the script knows them (the same as ch06 N8). B1 and B2 are cases where the text and the script agree with each other and both leave out an input. A second check that costs little: for every "inside" or "outside" claim, the script computes the bound from all raw inputs of the formula by the 2^k corners of the half-unit box.

## 8. Overall, axis P

Sample of 10, taken by a rule fixed before the count: the measured findings that carry a bound and that I recomputed from the printed inputs without the text: the freezing point of quicksilver (7.70); the mean of the three values for the unit of 60 (7.103); the weights of the trial (7.104); the specific heat of the sheet iron (7.105); the vessel's ice (7.106); Article III (x = 1537.80); the charcoal ratio of Article IV (3021.1/4037.5); Crawford's two numbers, 1779 against 1788 (7.240); the tôle example in the Traité (7.263); the dates of 7.7 and 7.8. Each has a derivation or an account of the measurement in the book, so `r = 1`. Two of the ten carry a wrong bound (the freezing point and the vessel), so the gaps in the sample are `g = 2/10 = 0.2`. For both I derived the bound again without the text and compared; the values in section 6 are mine.

Over the whole chapter I count 2 blocking gaps (B1, B2) and 4 non-blocking gaps (N1 to N4) over the numbered results of the chapter. The score by the rubric is below the pass line because of the two blocking defects, and the verdict is FAIL as in stage V.

What works: the two-layer form with a named "Gap" at each step; the counted check of the p. 365 sentence with the counter-case c = 1 + t/100; the declared assumptions (16 onces to the livre, the modern value of the freezing point); the careful handling of the sheet-iron trial, where the chapter prints the memoir's value, the Traité's value, the weights in words and the decimals, shows that the decimal 1,109795 agrees with "6 gros" while both books print "5 gros", and decides nothing about which weighing is right; the 785-times-1e-6 comparison and the 7.78e-4 split of the gap into 2.5e-6 and 4.1e-6; the two readings of the death of Laplace and of the day of the memoir, both shown and none repaired; the honest marks of OCR-only passages; the 9 Problems, whose Solutions all agree with my recomputation.

Blocking: 2. Non-blocking: 6.
