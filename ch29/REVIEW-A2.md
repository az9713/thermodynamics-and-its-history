# Chapter 29 review A2, §§29.5 to 29.8 with Problems 29.5 to 29.8: 2 blocking, 9 non-blocking

**Verdict.** Two blocking defects: one inference from a data table (B1) and one wrong formula for a difference (B2). No wrong number was found in the text's calculations. The sulphuric acid comparison of §29.8, reversed late, holds.

## 1. Scope and method

I reviewed `ep295.md` to `ep298.md` and Problems and Solutions 29.5 to 29.8 in `END-MATTER.md`. Line numbers refer to these files; `chapter29.md` lines are added for the blocking items.

I derived the displays again by hand. I recomputed the four solutions and the principal numbers and tables of §§29.5 to 29.8 in a separate script, `~/AppData/Local/Temp/claude/s/ch29/rev-a2/indep.py`, with inputs typed from the text and no import from `code/ch29/`. All agree. I also ran or read `ep295_affinity.py`, `ep296_wall.py`, `ep297_constant.py` and `ep298_factor.py`; each ends in PASS. I did not recompute in `indep.py` the small spreads and standard errors of §29.7 (Pfeffer, de Vries, Pettersson); I checked those in the author's script output.

Page images opened: *Études* pp. 146, 147, 148, 179, 195, 204; Stockholm pp. 11, 25, 26, 32, 33, 47; *Zeitschrift* 1 pp. 487, 494, 495; *Archives* 20 p. 272. Other statements about what a source says were not compared with a page.

## 2. Blocking defects

### B1. ep295.md:231 (chapter29.md:1320): the reading of Reicher's column at 95.6 °C is wrong

**Defect.** The text sets the rate of fall in two short parts of the 95.6 series (5 to 20 minutes, 90 to 110 minutes) against the mean rate over the whole 95.1 series. From this it says that the column at 95.6 is less still than at 95.1. It does not use the net change at 95.6. The text prints the readings 364¾ at 20 minutes and 370¾ at 90 minutes, but the comparison ignores the rise between them.

**Evidence.** *Études*, p. 147. The 95.6 series reads 368¾, 366, 365, 364¾ (5 to 20 min), then 370¾, 367¾, 368, 366¾, 366 (90 to 110 min), with no reading between. First to last: a fall of 2¾ mm in 105 minutes, 0.026 mm a minute. At 95.1: a fall of 10½ mm in 60 minutes, 0.175 mm a minute. At 96.1: a rise of 18¾ mm in 55 minutes, 0.34 mm a minute. The net drift at 95.6 is about 7 times smaller than at 95.1, not larger. This supports his “équilibre sensible”.

**Replacement** for the text from "By this book's reading the column at 95.6 is not still." to the end of the paragraph:

> By this book's reading the column at 95.6 is not still: its readings span 6 mm. It falls 4 mm from 5 to 20 minutes, reads 6 mm higher at 90 minutes, and falls 4¾ mm from 90 to 110 minutes; no reading is printed between 20 and 90 minutes. From the first reading to the last it falls only 2¾ mm in 105 minutes, about 0.03 mm a minute. That is about a seventh of the rate of fall at 95.1 and about a thirteenth of the rate of rise at 96.1. So the net drift is small, and the column wanders by several millimetres about it. The transition lies between a falling series at 95.1 and a rising one at 96.1, one degree apart.

### B2. ep298.md:119 and END-MATTER.md:222 (chapter29.md:2211, 2565): the difference between the two forms is stated wrongly

**Defect.** Both places say that the form $\sum\nu_ji_j\ln c_j$ inserts a term $\ln c\,di$ that the cycle does not contain. The cycle also has a term $di$, which the form lacks.

**Evidence.** The cycle (29.433) has the differential $\sum\nu_j(i_j\,d\ln c_j+di_j)$. The local-value form has $\sum\nu_j(i_j\,d\ln c_j+\ln c_j\,di_j)$. The difference is $\sum\nu_j(\ln c_j-1)\,di_j$. In Problem 29.8 the logarithm of the ratio of $c_{\rm A}'$ in (b) to $c_{\rm A}'$ in (a) is 0.526. The term $\ln c\,di$ alone gives 0.406; the lacking $di$ gives the other 0.120.

**Replacement 1**, ep298.md:119, for "The difference is what the usual rule ... that the cycle does not contain.":

> The difference is what the usual rule $d(i\ln c)=i\,d\ln c+\ln c\,di$ shows. The cycle contains $i\,d\ln c+di$. Replacing $i$ by a measured value at each concentration and keeping the form $\nu_ji_j\ln c_j$ therefore puts $\ln c_j\,di_j$ where the cycle has $di_j$, an error of $(\ln c_j-1)\,di_j$ for each body.

**Replacement 2**, END-MATTER.md:222, for "The error is the term $\ln c\,di$ that the cycle does not contain.":

> The error comes from the term $(\ln c-1)\,di$ for B: the form has $\ln c\,di$ where the cycle has $di$.

## 3. Non-blocking items

- **N1**, ep295.md:35. (29.197) is proved for reactions among ideal gases only. Write "(29.197) showed that among ideal gases the first trace of product always forms".
- **N2**, ep297.md:186. The assumptions of (29.380) list "$AR=2$ in place of 1.995 or 1.998", but $AR$ stands in both works and cancels. They omit what $W_1=2T$ does assume, $i=1$. Replace "a lowering small enough to replace $-\ln(1-\delta)$ by $\delta$; and $AR=2$ in place of 1.995 or 1.998." by "a lowering small enough to replace $-\ln(1-\delta)$ by $\delta$; and a solute with $i=1$. The value of $AR$ cancels between the two works."
- **N3**, ep297.md:176. "Each kilogram-molecule costs $2T\delta$." Stroke 1 costs work (solvent is forced out against $\Pi$), so stroke 2, an expansion from $p^*$ to the lower pressure of the solution, delivers work. The German paper (p. 495) writes "Arbeitsaufwand" here. Write "In this stroke each kilogram-molecule delivers the work $2T\delta$ (the paper calls it an expenditure)."
- **N4**, ep297.md:205. "At $-\ln(1-\delta)$ and $\delta=0.043$ the two differ by 2.2 per cent" cannot be read. Write "At $\delta=0.043$ the numbers $\delta$ and $-\ln(1-\delta)$ differ by 2.2 per cent."
- **N5**, ep297.md:247. (29.386) joins $\Delta V(\Pi_1-\Pi_2)=0$, which is (29.374) again, to the rule $i=t_{\rm R}/18.5$. Delete "\Delta V(\Pi_1-\Pi_2)=0,\qquad" from the display.
- **N6**, ep297.md:318. $S$ is the memoir's letter (p. 47) for the specific gravity, which this section calls $\sigma$, and the factor $J$ is missing. Write "Per kilogram of solvent, with $V_1$ replaced by $1/(1000\sigma)$ m³ and $\Delta_{\rm fus}H$ by $\ell_{\rm f}/J$, this is (29.387)."
- **N7**, ep298.md:103 to 105. (29.430) holds for a body of the first set; for the second set the strokes are 2 and 4 and the sign is reversed. Write "the two strokes of one body of the first set give".
- **N8**, ep298.md:183. The coefficient 1.08 cannot be computed from the text, because the value for sulphuric acid is not stated there. After "the values give" write ", with 2.06 for sulphuric acid and".
- **N9**, ep298.md:245. (29.437) fixes a product of powers of activities, not a quotient of concentrations. Write "fixes a quotient of activities".

## 4. Checked and found correct

- §29.5: (29.242) to (29.247) and the route-independence argument; R/V₁* = 4.56; (29.248), (29.249), 204,600 kgm, 484 cal, 2.0006; the sugar extremes 0.668 to 0.737, 0.017 atm, 0.9 to 1.0 per cent; the hydrate D, W and kgm; (29.252) to (29.260); the three strokes of the piston route with signs; the 3 parts in 10⁴; the four steps of the thermal cycle; factors 1.033 and 0.971; (29.261) to (29.266); q = 2854, −84.9 cal, 1550, 53.3 °C, 7 and 8 mm, 131 cal per degree; the Reicher table against p. 147; (29.268), (29.269), 95.2 and 96.3 °C and the sensitivity ranges; the misprint on p. 204 and the denominator $T$ on pp. 179 and 195 (page images); (29.270) to (29.275); 323.5 K, 25 and 80 °C, 1.7×10⁻⁵³ mm.
- §29.6: (29.301), (29.302), (29.304) to (29.315) derived again, including the signs of the narrow cycle and the modern identity (29.314); the Boyle table and the ratio 1.09; (29.316) and all four values of θ₀ and the means; the four predictions of 1887, 1446 against 1443 mm; Soret's 14.39 and 24.8; the two-vessel cycle (29.317); every stroke of the four-operation cycle (29.318), (29.319) and of the six-work cycle (29.320) to (29.322); (29.323) to (29.333); x = 5.3×10⁻⁴, 0.6 per cent and 2×10⁻⁵.
- §29.7: (29.361) to (29.365), 845.0506, 845.24, 8.2871096, 1.997754, 1.995160; Pfeffer's ratios, the standard error, 1.13 and 63 mm; the sugar table row by row and the reading per 100 g of solution; (29.371) and the seven values of i; the de Vries numbers; both vapour cycles stroke by stroke; (29.381) to (29.384); Raoult's twelve ratios, 0.01047, 8 to 9 per cent; the freezing cycles and (29.387) to (29.401); the ten computed t_R; 13.23, 12.94, 0.055.
- §29.8: (29.421) to (29.438), with the signs of all six strokes, (29.431) to (29.433), and (29.434) to (29.436) from Gibbs–Duhem; 67 days; the eight rows of 5.6Mδ; 14, 15 and 29 per cent; all coefficients and percentages of cases 1 to 7 and the summary table; the nine barium runs and their spreads; the hydrochloric acid table; the sign of C in the three oxalate series.
- The sulphuric acid comparison holds as printed now. The table agrees with the page image (Stockholm p. 33), and so do the exponents 2.06 and 2.02. The function without i falls by a factor of 2.79; with i it rises by 5.6 per cent; x varies by 1.7 per cent. Stockholm p. 32 agrees with the text on the hydrochloric acid and Thomsen cases. `chapter29.md` and the episode files hold no statement in the old direction that a search for the values and key phrases finds.
- Printed errors confirmed on the page: 278 for 277.3 (Stockholm p. 11), 1443 beside 36°·6 (*Zeitschrift* p. 487), 1,01 at 13.7 degrees (*Archives* p. 272), $T/W$ for $T^2/W$ (Stockholm p. 47), 1.7, 1.97 and 1.12 as printed (Stockholm pp. 25–26), and the twelve values of the Raoult table (*Zeitschrift* p. 495).
- Problems 29.5 to 29.8: all numbers recomputed (320.27 K, 3850 J, 320.00 K, 4000 J, −126.6 J, −0.656 mV; 12.14 atm, 1.0997, 1.0993, 2.8×10⁻⁴; 49.89, 110.86, 0.88933 K, 1.2 per cent, 50.21, 1.78; 0.213, 0.3605, 0.2516, 0.0625, 1.72, 1.60). Each problem is well posed and adds a calculation that the section does not contain.
