STATUS: COMPLETE

# Chapter 38 review A2: §§38.5 to 38.9, problems and solutions 38.5 to 38.9, symbol tables: 2 blocking, 15 non-blocking

**Verdict: the derivations that I checked hold. Two statements are false: the sensitivity test with 28020 calories (item 1) and the size of the leak correction (item 2).** Problems 38.5 to 38.9 have the data that their solutions use, and the solutions are complete.

Line numbers: "ep385:197 / ch 1649" is line 197 of `ch38/ep385.md` and line 1649 of `ch38/chapter38.md`. Chapter lines can move by a few lines.

## 1. Scope

- Text reviewed: ep385.md to ep389.md (the same prose as §§38.5 to 38.9 of chapter38.md), problems and solutions 38.5 to 38.9, the symbol tables of §§38.5 to 38.9.
- Scripts: I ran no chapter script. I recomputed with my own scripts.
- Page images read (selected pages): Berlin academy 1910 pp. 266 to 280; academy 1911 pp. 307, 311, 313, 496 to 499; Annalen 36 pp. 407, 410, 411, 415, 419, 420, 437, 439; Annalen 35 pp. 688, 689, 692, 694; Physikalische Zeitschrift 11 pp. 611, 612; Haber 1908 p. 204.
- Not checked: the table with θ = 240 on academy p. 495; Annalen 36 p. 406; the quotations on p. 435; Jost's print of 1908 and Haber and Le Rossignol's print of 1908 (items 5 and 6 rest on the research notes of the chapter); the memoir page that prints (38.247), the lecture of 1907 for (38.248) and 0,0032, and Grüneisen's table (I recomputed from the numbers in the text); the history and the source notes (not my part).

## 2. The points to decide

1. **Ammonia (38.5).** The constant κ = 3√3/16, the pressure dependence (38.242) to (38.244), the two bounds (38.245) and the line (38.247) are correct. 0,0032 (1907) against 0,0031 (1908) is explained correctly. The constant of the formula is Q' = 24000 calories. The heat of the formula at T is Q' + 3.5RT, and 28020 is a heat at the measured temperatures. The test with 28020 confuses the two (item 1).
2. **Calorimeter (38.6).** The energy balance, (38.301) to (38.304), the error shares (1.2, 0.1, 15 and 1.01 percent) and the reading of the row at −191 degrees are correct. The 1911 table (10,83 in place of 10,71; 10.83/1.916 = 5.65) supports the text. The size of the leak correction is wrong (item 2).
3. **Two frequencies from mechanics (38.7).** Both models, the factor 1075 (N = 7·10^23, c₀ = 3·10^10), 2.8·10^7 and the units are correct. The N^(1/3) of §38.9 is consistent: the print on p. 689 writes 0,77·10^12 for R^(1/2)N^(1/3) (item 11).
4. **Two-term formula (38.8).** (38.421) to (38.429), the limits, the second term at θ/2, the fits, the KCl row at 26.9 K (formula 0.953, print 0,70) and the NaCl rows are correct.
5. **§38.9.** The damping estimate, the two frequencies in turn, conduction (α about 23), (38.501) to (38.507), the counterexample, and the 1910 against 1911 table are correct. The two years are never one series. Items 11 to 13 concern wording.

## 3. Blocking items

**1. ep385:197 / ch 1649. "First the heat: replace 24000 by the 28020 that Nernst took from Jost's slope".**

Wrong: 28020 is the heat at the measured temperatures. Q' is not that heat. By (38.246), ln K' = −Q'/(RT) + 3.5 ln T + constant, so the heat of the formula at T is Q' + 3.5RT. With Q' = 24000 it is already about 32,000 calories at 1136 K, the middle of Jost's range 685 to 1040 degrees. That is above 28020. A value of Q' that agrees with 28020 at 1136 K is about 20,100. It lowers the computed yield at 1000° by a factor of 2.15, to about 0.0003 volume percent. The text moves the formula toward the measurements. Consistent use of the measured heat moves it away.

Replacement for the two sentences "This book puts numbers to the auxiliary part. First the heat: ... 3 below Haber and Le Rossignol.":

> This book puts numbers to the auxiliary part. First the heat. Formula (38.247) has at the temperature $T$ the heat $24000+3.5RT$, which at 1136 K, the middle of Jost's range, is about 32,000 calories. The slope of Jost's values gives 28020 there. The two agree if the constant $Q'$ is about 20,100 in place of 24000, and then (38.247) gives about 0.0003 volume percent at 1000°, a factor of about 2 below the value on the printed constants. So the measured heat does not by itself close the gap; it widens it.

The next sentence ("Then the constants.") stays.

The same error is in ep385:193 / ch 1645, "a heat held at 24000 calories for all temperatures". Replacement: "the constant $Q'=24000$ calories, so that the heat of the formula is $Q'+3.5RT$". I searched chapter38.md: 0.0015 and 28020 occur in no caption, problem or later section (ch 1583 only reports Nernst's 28020).

**2. ep386:114 / ch 1796. "The bound is $4\cdot10^{-7}$. The leak correction of that run is far below the 1 percent aimed at."**

Wrong: (38.303) bounds the error that remains after the extrapolation. It does not bound the correction. The extrapolation adds about $(|a|+|b|)\tau/2 = (0.012+0.0147)\cdot 3/2 = 0.040$ ohms for the heat lost in the 3 minutes. That is 1.1 percent of the effect of 3.60 ohms.

Replacement:

> The bound is $4\cdot10^{-7}$. The correction itself is not small against the aim: the two drifts, each over half of the 3 minutes, make about 0.040 ohms, 1.1 percent of the effect of 3.60 ohms. What (38.303) limits is the error that the extrapolation leaves, and that is far below the 1 percent aimed at.

## 4. Non-blocking items

**3. ep385:59 / ch 1491 and the §38.5 symbol table (ch 3179). "Start with 1 molecule of nitrogen and 3 of hydrogen".** The next sentence uses $RT\ln$, the chemical potential for one gram-molecule. Replacement: "Start with 1 gram-molecule of nitrogen and 3 of hydrogen (or a multiple)". In the table: "amounts in gram-molecules". Where the text says "for 2 molecules of ammonia", 2 gram-molecules are meant.

**4. ep385:151 / ch 1598. "with one constant, 21·98, chosen to fit the found values".** (38.249) does not show 21·98. It shows 4.82. In Haber's book 21·98 is the coefficient of $T$ in the free energy. 21·98/4.571 = 4.81. Replacement: "with one constant chosen to fit the found values. In the free energy it is 21·98; in the form (38.249) it appears as 4.82, close to 21·98/4.571:".

**5. ep385:185 / ch 1637 and ep385:212 / ch 1669. "0,0048 or 0,0051".** The text does not say what the second value is. The research notes read the Karlsruhe column of Jost's table at 1000° as 0,00474 or 0,00507. 0,00474 rounds to 0,0047, not to 0,0048. I did not see the page. Replacement at 185, after a check of the page: "against 0,00474 or 0,00507 for Karlsruhe, the two values that Jost's table prints". At 212: "against about 0,0048 volume percent at 1000°".

**6. ep385:183 / ch 1635. "The two-term formula of the article puts ... at about 1068".** The formula is not printed, so the reader cannot check 1068. Replacement: "The two-term formula of the article, $\log K_p = 12000/(4.57\,T) - 5.89$, puts $x=1.2\times10^{-4}$, in this book's computation, at about 1068". I recomputed 1068.7 from this formula with $x = 0.325\,K_p$. The formula is from the research notes; check it against the print.

**7. Work-process phrases in reader text.**
- ep385:185 / ch 1637: "the unit of that number cannot be read in the machine text". Replacement: delete the sentence "Jost states a limit ... machine text." and move it to note 385-16 (a limit without a unit tells the reader nothing).
- ep389:409 / ch 3061: "(read in the machine text of the scan, and not tested here)". Replacement: delete the parenthesis from the body; put it in note 389-40.
- ep385:136 / ch 1583: "in the parts read". Replacement: "the print gives no uncertainty for each value."
- ep385:171 / ch 1623: "since the page images of the journal could not be seen". Replacement: "What follows gives the sense only."
- ep387:7 / ch 1953: "the thesis was not opened for this section". Replacement: move to the source note.

**8. ep386:34 / ch 1711. "the mean over a drop from 0 to −77 degrees".** The text says that the formula with $t^2$ holds below about −40 degrees. A drop from 0 leaves that range. Replacement: "the mean over a drop of 77 degrees, for example from −40 to −117 degrees, lies only 0.0027 cal below the true value at the midpoint". The number does not change, because the curve is quadratic; the percentage stays 0.04.

**9. ep386:34 / ch 1711. "The table's value at the midpoint, −135 degrees, is 5.40 cal, 1.8 percent higher".** 5.40/5.301 = 1.019. The table has no row at −135; 5.40 is half way between the rows 5.45 and 5.35. Replacement: "The value at the midpoint, −135 degrees, taken half way between the rows of −130 and −140, is 5.40 cal, 1.9 percent higher".

**10. ep386:138 / ch 1820. "$396.3/206.9=1.916$".** The quotient is 1.9154. The print writes 1,916. Replacement: "the block holds $396.3/206.9$ gram-atoms of lead, printed as 1.916". $C$ stays 5.61.

**11. ep389:146 / ch 2783. "The constant $0{,}77\cdot10^{12}$ on the next page implies $8{.}45\cdot10^{7}$."** The reader cannot derive this, because the text does not say what the constant contains. Replacement: "On the next page the print writes $0{,}77\cdot10^{12}$ for $R^{1/2}N^{1/3}$, with $R$ the gas constant; with $R=8.31\cdot10^7$ this implies $N^{1/3}=8{.}45\cdot10^{7}$."

**12. ep389:358 / ch 3010. "Calorimetry gives $S(T)-S(0)$ for every body, as far down as it reaches."** Calorimetry gives the difference between two measured temperatures. $S(T)-S(0)$ needs an extrapolation, as the paragraph on the extrapolation says. Replacement: "Calorimetry gives $S(T)-S(T_1)$ down to the lowest temperature $T_1$ that it reaches, and below $T_1$ an extrapolation is needed."

**13. §38.9: two premises of wording.**
- ep389:393 / ch 3045: "A body made of finitely many such oscillators therefore has $S(0)=0$". The sum of entropies also needs independent oscillators, and frequencies that do not depend on $T$. Replacement: "A body made of finitely many such oscillators, independent of one another and with frequencies that do not depend on $T$, therefore has $S(0)=0$".
- ep389:421 / ch 3078: "ended with measured values of 0,0031 (the table of 1908)". Jost's table of 1908 gives formula values (from the research notes; I did not see the page). Replacement: "ended with values of 0,0031 (Jost's table of 1908) and 0,0048 volume percent".

**14. §38.7: three small points.**
- ep387:30 / ch 1976: "$N=7\cdot10^{23}$." stands among the premises of the paper, but line 255 says that the page prints no $N$. Replacement: "$N=7\cdot10^{23}$; the page prints no $N$, and this value is this book's inference (below)."
- ep387:261 / ch 2222: "(38.361) gives 72.7 µm". (38.361), with its rounded factor $1.08\cdot10^3$, gives 73.0. 72.7 comes from the factor 1075. The values 69.4, 77.3, 58.6 and 84.4 use 1075 too. Replacement: "(38.376), with $N=7\cdot10^{23}$, gives 72.7 µm; the print has 73."
- ep387:269 / ch 2230: "1.27 and 0.64 calories". At 35 K with $\theta=201$ the value is 0.6336. Replacement: "1.27 and 0.63 calories".

**15. ep388:59 / ch 2359. "the slope estimated from these two values is 0.024".** The straight line through the two values has the slope 0.032. 0.024 is the slope of a power law through them ($p=2.505$). Replacement: "Near 23.5 degrees a power law through these two values has the slope 0.024 calories per degree squared".

**16. ep388:112-119 / ch 2417. Table "observed / computed".** The text says "values printed in 1911", but two prints of 1911 differ (Annalen 36 and the April paper of the academy). The column follows the rows of the Annalen: copper 88 K 3,38; aluminum 88.3 K 2,62; KCl 86 K 4,36; NaCl 83.8 K 3,82; silver 86 K 4,40; lead 38.1 K 4,45. The April rows give other numbers: NaCl (83.4 K, 3.75) 2.3 in place of 2.1; lead (36.8 K, 4.40) 1.05 in place of 1.07; silver (77.0 K, 4.07) 1.37 in place of 1.34. Replacement: "This book takes the values printed in the Annalen of 1911", and add a column "row used for θ" with the six entries above.

**17. Symbol tables.**
- §38.7 (ch 3208 and following): $E$ of (38.363) (ch 1998) and $F$ of (38.371) (ch 2162) are missing. Add "$E$, $F$ | Energy of one swing (erg); force on the atom (dyn)".
- §38.6 (ch 3195): "$R=p\tau$, not the gas constant", but part 7 uses $R$ as the gas constant. Replacement: "$R=p\tau$ in the part on the leak; elsewhere $R$ is the gas constant".

## 5. Checks that passed (summary)

- §38.5: the numbers of Table 1, the Jost fit (28020 = 2·4.571·3065), the 30 atm values, the two tables of chemical constants, 0.0050, problem and solution 38.5.
- §38.6: the lead run of 1910 and 1911, the salt drifts, the smoothed table, the three tests of $U$ and $A$ (404, 927.5, 7.1; 1.94 at 258 K), the trapezoidal mean 5.30, problem and solution 38.6.
- §38.7: (38.363) to (38.377), Lindemann's two tables (mean +16.3 with the two quartz signs changed; 7 of 16 above 20 percent; ratios 0.52 to 1.17), the silver values, problem and solution 38.7.
- §38.8: the formula rows of copper, diamond, KCl, NaCl, lead and platinum; problem and solution 38.8.
- §38.9: the numbers of point 5 above, problem and solution 38.9 (233.8 R).
