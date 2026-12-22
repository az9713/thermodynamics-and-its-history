STATUS: COMPLETE

# Chapter 39 review A1, head and §§39.1 to 39.5 with Problems 39.1 to 39.5: 1 blocking, 9 non-blocking

**Verdict: repair A1 before the chapter is final.** A1 gives the wrong count and the wrong equation tag for it. The other derivations and numbers that I checked in this part hold, with the exceptions B1 to B9.

## 1. Scope

Text reviewed: the chapter head, §§39.1 to 39.5 (ep391.md to ep395.md), Problems and Solutions 39.1 to 39.5, and their symbol tables. Chapter file: ch39/chapter39.md, 3374 lines, SHA-256 b8d07f4dfbbb156f130223fa5b103e89e6418a5cb77e1f57d2f7e0b534bacace. The body text of ep391.md to ep395.md is the same as in the chapter file. Numbers were recomputed with my own script (scratch rev-a1/c1.py, no import from the chapter) and by hand.

Page images opened for the points at issue: Planck's paper of February 1911; Planck's report, pages 104, 107, 110 and 111; Lorentz pages 37 to 39; Jeans pages 63 and 70; Warburg pages 80, 81, 83 to 85; the discussion page 86; Rubens pages 87 to 91.

Not checked: Planck's report pages 105, 106, 108 and 109; Lorentz pages 22 to 35; the rest of Jeans pages 56 to 77; the print of July 1911; the discussion pages 115 to 131 and 436 to 444, so the statement that no remark there says that a measurement confirms a result is not checked; most quotations and translations; the figure drawings (only the captions and alt text where a number is at issue). I did not run the chapter scripts.

## 2. The points to decide

**Head and §39.1.** The counts hold: 23 names on the invitation, a president and seventeen others present, five names missing ($23-18=5$), thirteen days from 3 to 16 November. The quotations and the dates from sources in §39.1 are not checked. The symbol table at the head gives $c_2$ in micrometer-degrees, and (39.181) takes it in centimeter-degrees; the text at (39.181) says so, therefore this is not an item. One wrong tag in the head is part of A1.

**§39.2, Planck's second theory.** Holds. (39.61) to (39.74) follow from the stated premises. The rest $h\nu/2$, the limits at high temperature, the table of values, the count and the variance ($0.5000+0.0820=0.5820$) are right. The laws of February 1911 and July 1911 are kept apart; January 1912 is left to §39.8. The maximum-entropy proof includes its equality case.

**§39.3, Lorentz.** Holds. The shift of momenta has Jacobian 1 and $S>0$; the premises of equal shares and the sums over modes are right; the electromagnetic mass and its limits are right. The coefficient $\frac12$ against the print's $\frac52$ is right. A third check of mine, not in the text: for $u_\nu=8\pi\nu^2kT/c^3$, (39.132) per $d\nu$ equals $\frac23\sigma\tau u_\nu kT/c$, which is $2\Gamma\tau kT$ with $\Gamma=\sigma u_\nu/3c$. So $\frac52$ gives pushes 5 times too large. The statement on Jeans's slow filling agrees with pages 63 and 70. See B3 to B6.

**§39.4, the constant.** Holds. $e\propto\sigma c_2^3$, (39.188) and the slope factor, Warburg's and Rubens's numbers, the ratios 26 and 6, the range 21 to 32, and Kurlbaum's constant agree with the pages and with my values. The line of Rayleigh and Jeans is closer than Planck's formula in three of the six cells, as the text says. One point for information, not counted: the print says "between 85 and 1740 degrees", and its tables end at 1773; the text reports the print correctly.

**§39.5, probability.** The contradiction of the two premises, (39.243) with $t=0.18$ s, the definition by time, the equal areas and the isolated points hold. The count does not: see A1. See also B1, B2, B7.

**Problems and solutions 39.1 to 39.5.** Each has its data and the solutions are complete. No item.

## 3. Blocking

### A1. §39.5 part 2 and the chapter head: the count of 1900 is stated or cited wrongly

ep395.md line 42; chapter39.md line 1242.

The text says: "It counts the ways of dividing $P$ elements among $N$ oscillators, $W=(N+P)!/(N!\,P!)$, its (12). This is the count of 1900 (34.249)."

This is false in two places. The number of ways to divide $P$ elements among $N$ oscillators is $(N+P-1)!/((N-1)!\,P!)$. That is (34.241), the count of 1900. For $N=2$ and $P=1$ there are 2 ways; the formula in the text gives 3. (34.249) is not the count; it is the limit of $\ln\mathfrak R/N$. The report does print $W=(N+P)!/(N!\,P!)$ on page 104, so the text copies the print without saying that it differs from the count.

Replacement for the two sentences:

> It counts the ways of dividing $P$ elements among $N$ oscillators. This is the count of 1900, $(N+P-1)!/((N-1)!\,P!)$, (34.241). The report prints it as $W=(N+P)!/(N!\,P!)$, its (12), which is larger by the factor $(N+P)/N$. The factor adds $\ln(1+P/N)$ to $\ln W$, a part that does not grow with $N$ at fixed $P/N$.

The next sentence, on the report's (13) and (34.252), stays.

Second place: CH39-FRAME.md line 29; chapter39.md line 23. The head says "the count of energy elements (34.249), (34.255)". Neither tag is the count: (34.249) is the limit of $\ln\mathfrak R/N$, and (34.255) is the limit of the probability that one resonator has $n$ elements. Replacement:

> and the count of energy elements (34.241), with two limits that follow from it, (34.249) and (34.255).

The use of (34.249) in §39.2 (chapter39.md line 357), for the entropy of one oscillator, is correct.

## 4. Non-blocking

### B1. §39.5 part 4: 16.29 is 16.28

ep395.md line 93; chapter39.md line 1293. With the values given in the same paragraph, $h\nu/kT=16.281$. Then $e^{16.28}=1.18\cdot10^7$, and $e^{16.29}=1.19\cdot10^7$.

Replacement: "At 1500 K one has $h\nu/kT=16.28$, $e^{16.28}=1.18\cdot10^{7}$ and $2\sigma\nu=6.4\cdot10^{7}$ per second."

### B2. §39.5 part 8: the pair fractions need the average over the rests

ep395.md line 177; chapter39.md line 1387. 0.2544 and 0.0542 are $P_1^2$ and $2P_0P_2$. These are products for two rests that are independent, so they are averages over the difference of the rests. For one pair of oscillators the difference is fixed. With difference 0 the fractions are 0.2560 and 0.0400; with difference half a round they are 0.2534 and 0.0613. A scan of 1000 differences over one round gives 0.2534 to 0.2560 for $(1,1)$ and 0.0400 to 0.0615 for $(2,0)$.

Replacement:

> For two oscillators, averaged over the difference of their rests, the states $(1,1)$ and $(2,0)$ then take the fractions $0.2544$ and $0.0542$ of the time, although both hold two elements. For each fixed difference the two fractions are unequal as well: the first stays between 0.253 and 0.256, and the second between 0.040 and 0.062.

### B3. §39.3 part 6: "agree within 1 percent" does not say percent of what

ep393.md line 261; chapter39.md line 856. If the percent is taken of the heats that are measured, then for large $t_0$ the heats stand in the ratio $t_2/t_1$ and never agree. The bounds in the text follow when the two shares differ by at most 0.01 of the full value (the exact upper bound is then $99.5\,t_2$). The 1 percent is the book's number, not Nernst's.

Replacement for the sentence "If the heats ... $100\,t_2$.":

> If the share at $t_1$ and the share at $t_2$ differ by at most 0.01 of the full value (the 1 percent is this book's premise), then $t_0$ is at most about $t_1/\ln100$ or at least about $100\,t_2$.

### B4. §39.3 part 5: the report's conclusion is made firmer than the print

ep393.md line 241; chapter39.md line 831. The print on page 39 says "Il semble donc que" the energy from the unevenness of interference alone cannot reach $\frac32kT$, "quoiqu'elle soit du même ordre de grandeur". The text drops both "it seems" and "the same order of magnitude".

Replacement for "The report drew the conclusion ... $\frac32kT$." (keep the note mark):

> The report concluded that it seems that the unevenness from interference alone cannot give $\frac32kT$, although what it gives, with its own coefficient, is of the same order of magnitude.

### B5. §39.3 part 5: the term that restores the balance is not written

ep393.md line 241; chapter39.md line 831. The reader is told that adding "the term in $h\nu u_\nu$" to (39.133) restores the balance, but the term is not given, so the claim cannot be tested. I tested it: the added part of $\langle X^2\rangle$ is $(2\sigma\tau/3c)\int h\nu\,u_\nu\,d\nu$. The sum then equals $2\Gamma\tau kT$ at each frequency, with the friction of (39.129) for Planck's $u_\nu$.

Replacement for "adding it to (39.133) restores the balance for Planck's spectrum at each frequency":

> adding to (39.133) the part $(2\sigma\tau/3c)\int h\nu\,u_\nu\,d\nu$ restores the balance for Planck's spectrum at each frequency

### B6. §39.3 part 5: an explanation is stated as fact without proof

ep393.md line 228; chapter39.md line 818. "A free electron that sees radiation cut off sharply is not in the equilibrium that the canonical law describes, where the constraints act on the whole system." No argument is given.

Replacement:

> This book reads the difference so, and does not prove it: a free electron in radiation that is cut off sharply, as in this calculation, is not the constrained system to which the canonical law applies, because there the constraints act on field and electron together.

### B7. §39.5 part 4: the report's own use of the passage is left out

ep395.md line 95; chapter39.md line 1295. Page 111 does more than name the hypothesis of J. J. Thomson, Einstein and Stark. It says that the rest energy of the second theory seems to give a satisfactory solution of the difficulty that led them to that hypothesis.

Replacement for "The report says so in effect ... structure.":

> The report names that other way out, a discontinuous structure of free radiation, to which the same difficulty had led J. J. Thomson, Einstein and Stark, and says that the rest energy of the second theory seems to solve the difficulty.[^395-7]

### B8. Symbol table of §39.2: $U_1$ is not used

END-MATTER.md line 35; chapter39.md line 2756. $U_1$ does not occur in §39.2.

Replacement row:

> | $U$, $\bar U$ | Energy of one linear oscillator, and its mean (erg) |

### B9. Figure 39.7: alt text and table differ in the last digit

FIGURES.md line 11 (chapter39.md line 475); the table is at chapter39.md line 467. The alt text has 0.062 and the table has 0.063 for 0.0625.

Replacement: "The count with the same mean gives 0.500, 0.250, 0.125, 0.063 and 0.031."
