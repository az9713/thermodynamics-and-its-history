> **Rewrite review before repairs.** The last chapter version committed before this file appeared was [`fddae7f`](https://github.com/az9713/thermodynamics-and-its-history/blob/fddae7f/ch26/chapter26.md). See the [repaired rewrite at `244dee8`](https://github.com/az9713/thermodynamics-and-its-history/blob/244dee8/ch26/chapter26.md) before acting on these findings.

# Chapter 26 review A2, head, §§26.5 to 26.8 and Problems 26.5 to 26.8: 4 blocking, 12 non-blocking

STATUS: COMPLETE

**Verdict: 4 blocking items, 12 non-blocking items.** Every displayed equation from (26.241) to (26.431) in these sections agrees with an independent derivation. The four theorems of §26.5, the three of §26.6, the four of §26.7 and the two of §26.8 hold. The blocking items are one false sentence about sizes (A1), one mix of units (A2), one false statement about two premises (A3) and one conclusion whose stated reason does not carry it (A4).

## 1. Scope

Text: `ep265.md` to `ep268.md`, the head from `CH26-FRAME.md`, Problems and Solutions 26.5 to 26.8, and the symbol tables of `END-MATTER.md`. Every paragraph of these files stands in `chapter26.md` (SHA-256 starts `2b7d69bd`, 4,006 lines). Line numbers are those of that state.

Own scripts, which import nothing from `code/ch26/`: `~/AppData/Local/Temp/claude/s/ch26/rev-a2/c5.py` (§26.5), `c7.py` and `c7s.py` (§26.7, series, helium), `c8.py` (Clausius, closed form, the row 0.9999 of §27.2). The arithmetic of §26.6, of the remaining part of §26.8 and of the solutions was done by hand.

**Page images opened:** thesis pp. 64, 76, 98 and 99 only.

**Not checked:** all other quotations and printed source values; the values of $b$ in the table of p. 77 (the text prints no pressures for them); five of the six rows of Mendeleev's table from the masses (only hydrogen has its mass in the text); the nineteen pressures of Clausius one by one; the coefficients of Regnault for air and sulfur dioxide; Cagniard de la Tour's 0.30 and 0.66; Mendeleev's and van der Waals's water values of 1880 (the sets 10.43 to 9.53 and the 1.8 K).

## 2. Blocking items

### A1. The two terms are not each twice as large as their difference (§26.5)

`ep265.md:239`; `chapter26.md:1989`.

The text: "The agreement of 45.9 with 46.2 tests a difference of two numbers that are each near twice as large as their difference or larger." The same paragraph gives the terms as 92.021 and 46.107 atm and the difference as 45.915 atm. The first is 2.004 times the difference. The second is 1.004 times the difference.

Replacement for this sentence:

> The agreement of 45.9 with 46.2 tests the difference of two calculated numbers. The thermal term is twice as large as the difference, and the attraction term is about equal to it. A relative error of 1 percent in the thermal term alone therefore changes the pressure by 2 percent.

### A2. The range of $a$ is in another unit than $b$ and than the formula (§26.5)

`ep265.md:253`; `chapter26.md:2003`.

"at fixed $b=0.0023$, the values of $a$ from 0.0107 to 0.0127 would move $t_c$ from about $11^\circ$ to $64^\circ$." The two values of $a$ belong to the unit of part 4, 1 m of mercury. The value of $b$ and equation (26.253) belong to the unit of part 5, the atmosphere. With the printed numbers (26.253) gives 100° and 169°. The stated 11° and 64° result only after multiplication by 0.76 (recomputed: 11.35° and 64.03°).

Replacement for the sentence from "On the calculated side":

> On the calculated side the constants of part 4 are loose. The values of $a$ from 0.0107 to 0.0127 found there become 0.00813 to 0.00965 in the unit of this part, after multiplication by 0.76. At fixed $b=0.0023$ they would move $t_c$ from about $11^\circ$ to $64^\circ$.

### A3. "Neither premise is exact at a finite pressure" is false (§26.6)

`ep266.md:34`; `chapter26.md:2227`.

The first premise is a statement about the limit $p\to0$; it says nothing about a finite pressure. The second premise, one mass $A_i\mu$ for every molecule of the gas, can hold exactly at a finite pressure: it excludes only pairing and breaking up. The conclusion "so no measurement at one atmosphere will give one number for all gases" does not follow from either. What gives different numbers is that $pv_i$ differs from its limit.

Replacement for the last sentence of the paragraph:

> The first premise speaks only of the limit. At a finite pressure $pv_i$ differs from $G_iT$ by an amount that depends on the gas, also when the second premise holds exactly. Measurements at one atmosphere are therefore not expected to give one number for all gases.

### A4. The order of the correction does not follow from the stated reason (§26.7)

`ep267.md:155`; `chapter26.md:2674`.

"Because $\delta$, $\delta'$ and $\delta''$ vanish at $T_c$, the correction is of smaller order than $(T_c-T)^2$ near the critical point." The three zeros give $\delta=o\big((T_c-T)^2\big)$. The correction to the pressure is not $\delta$. By (26.367) and (26.371) it is $-\delta/(v_g-v_l)$ to first order, and by (26.382) $v_g-v_l$ goes to zero as $4v_c\sqrt t$. In general the correction is therefore only $o\big((T_c-T)^{3/2}\big)$. A function that behaves as $\delta\sim t^2/|\log t|$ near $T_c$ has the three zeros, and its correction is larger than $t^2$. The made example has $\delta\propto t^3$ and a correction of order $t^{5/2}$, so the claim holds for the example, but not for the reason given.

Replacement for this sentence:

> To first order the pressure moves by $-\delta/(v_g-v_l)$, by (26.371). In this example $\delta$ is of the order $(T_c-T)^3$, and part 10 shows that $v_g-v_l$ is of the order $(T_c-T)^{1/2}$. The correction is then of the order $(T_c-T)^{5/2}$ near the critical point. In general $\delta$, $\delta'$ and $\delta''$ vanish at $T_c$, because $f$ is twice continuously differentiable there. This makes the correction smaller in order than $(T_c-T)^{3/2}$, and no more is proved.

## 3. Non-blocking items

**B1. A datum is missing for $K$ of ether (§26.5).** `ep265.md:382`; `chapter26.md:2137`. Formula (26.261) contains $v$, and the text gives only $C_0=302$ and $\beta=0.000111$. With $v=1$ the result is 1649, not 1416. The thesis, p. 99 (image), has $v_0=1/0{,}7365$; with it the result is 1416. For alcohol the page gives $C_0=486$, $\beta=0{,}0000904$ and $v=1{,}0137/0{,}8095$, which the text also omits. Replace "With $C_0=302$ and $\beta=0.000111$ it gives" by:

> The volume $v$ is that of one kilogram in liters. For ether at $0^\circ$, with $C_0=302$, $v=1/0.7365$ and $\beta=0.000111$, it gives

and "For alcohol at $13.1^\circ$ he printed 2070" by:

> For alcohol at $13.1^\circ$, with $C_0=486$, $v=1.0137/0.8095$ and $\beta=0.0000904$, he printed 2070

**B2. Two printed values of $a$ do not recompute (§26.5).** `ep265.md:156`; `chapter26.md:1906`. By (26.250) with $\alpha=0.00366$ and $p_0v^2$ from the equation of p. 66, the coefficients 0.0036856 and 0.003695 at 0.758 m give $a=0.0093$ and $0.0127$. The print has 0.0099 and 0.0125 (p. 64, image). After "give $a=0.0099$ and $0.0125$." add:

> With $\alpha=0.00366$ this book finds 0.0093 and 0.0127; the page does not show the calculation.

**B3. Two ranges for Regnault's pressures (§26.5).** `ep265.md:7`; `chapter26.md:1752`. The question says "two constants are fixed on a gas between one and a few atmospheres". Part 4 says "below 27 atmospheres for carbonic acid". Replace "between one and a few atmospheres" by "between about one and 27 atmospheres".

**B4. The growth of $\alpha_p-\alpha$ has a limit (§26.5).** `ep265.md:146`; `chapter26.md:1896`. At 0 °C $p_0v^2=Rv^2/(v-b)-a$, which falls with $v$ only down to $v=2b$. Replace "by an amount that grows with the density" by "by an amount that grows with the density as long as $v>2b$".

**B5. The limit is not named (§26.5).** `ep265.md:419`; `chapter26.md:2179`. Replace "and grows without bound" by "and grows without bound as $\tau\to0$".

**B6. A line does not always cut three times (§26.5).** `ep265.md:425`; `chapter26.md:2185`. "Below the critical temperature a horizontal pressure line cuts the isotherm three times" holds only for $\max(p_1,0)<p<p_2$ (Theorem 26.5-B). Replace "a horizontal pressure line" by "a horizontal line at a pressure between the two turning pressures".

**B7. Last digit in the table of three constants (§26.6).** `ep266.md:99`; `chapter26.md:2297`. $133322/15939=8.3645$, which rounds to 8.36. The 8.37 is a rounding of the rounded 8.365. Replace "8.28 to 8.37" by "8.28 to 8.36". The value 8.365 in the next table and in (26.308) is correct.

**B8. The number of reliable figures (§26.6).** `ep266.md:113`; `chapter26.md:2311`. The rounding interval 16097.1 to 16097.9 is correct. All its values begin with 16097, so it does not lead to "four reliable figures at best". Replace "so the row carries four reliable figures at best; the print gives no uncertainty of the measurement" by:

> so rounding alone leaves an uncertainty of about 0.4 in 16097.5; the print gives no uncertainty of the measurement, which can be larger.

**B9. The ratio $Z$ is not the pressure (§26.6).** `ep266.md:230`; `chapter26.md:2438`. The text concludes from the fall of $Z_{\rm M}$ beyond $\eta=4/17=0.235$ that the pressure falls. The pressure is proportional to $\eta Z_{\rm M}$. It also falls, but only from $\eta=0.260$. The conclusion stays. Replace "it rises to 6.67 and then falls. A pressure of hard spheres cannot fall as they are packed closer, so the formula must not be used that far." by:

> $Z_{\rm M}$ rises to 6.67 and then falls. The pressure is proportional to $\eta Z_{\rm M}$, and it falls from $\eta=0.260$ on. The pressure of a uniform fluid in stable equilibrium cannot fall as it is packed closer, by §26.3, so the formula must not be used that far.

**B10. Problem 26.6 does not give the bound (§26.6).** `END-MATTER.md:154`; `chapter26.md:3457`. The solution uses $\delta_*=77.17$ and $\delta=x/\theta$. In (a), after "the pure saturated vapor at 13°.1", add "(use (26.317) and (26.318))".

**B11. Solution 26.8 (a) does not show premise (i).** `END-MATTER.md:223`; `chapter26.md:3526`. The problem asks for premise (i), which includes the units of $a$ and $b$. The solution gives only the form (26.424). Before "Put $x=v/b$" insert:

> The difference $v-b$ requires that $b$ is a volume per mole. The exponent $a/(RTv)$ must be a pure number, so $a$ is an energy times a volume, which is a pressure times a volume squared, per mole squared. No other constant occurs.

**B12. Symbols missing in the section tables.** `END-MATTER.md:72`, `:86` and `:116`; `chapter26.md:3375`, `3389` and `3419`. In §26.5 the letters $t_1,t_2$ have two meanings (part 3 and part 8), and the text marks the change only for $p_1$. The function $f(\theta)$ of the paragraph after (26.262) collides with the free energy of the head. In §26.8 $\phi(m)$ is the vapor-pressure relation of 1880 and $\phi$ is later a potential. Add these rows:

§26.5:

> | $t_1,t_2$; $t_1,t,p_1,p$ | In part 3, critical temperature and highest temperature of the liquid at zero pressure, in Celsius; in part 8, temperatures and pressures before and after the plug. |
> | $f(\theta)$ | An integrating factor, not the free energy. |

§26.6:

> | $Z_{\rm M}$; $p_i,V_i$ | The ratio $pV/(Nk_{\rm B}T)$ from Maxwell's two printed terms; pressure and volume of one gas of a mixture. |

§26.8:

> | $\phi(m)$ | In part 4, the common relation $\epsilon=\phi(m)$ of the vapor pressures. |

## 4. What agrees

**§26.5.** Discriminant (26.247), identical by computer algebra. Turning points at $T_r=0.9$ and the three volumes at $p_r=0.6$. The recomputed turning volumes at 13.1, 21.45 and 31.1 °C. $t_2=-16.6$, $-15.3$ and 304.9 °C. $t_c=32.44$, 32.42, 32.36 and 32.27 °C for the four values of $\alpha$. $p_c=61.19$ atm, the 190.5 atm, 63.2 and 63.6 atm, and the ratio 0.41. The three pressures of the ninth series and the ratios 1.0844 and 1.1682. Ether and carbon disulfide. (26.255) and its limit $v=3b$. The minimum for air (7.21$b$, 72.2 atm; return at 3.87$b$, 138 atm). The four cooling numbers of (26.258). (26.259), (26.260) and the crossing with the coexistence curve at $T_r=0.77870$, $p_r=0.33799$. (26.263) to (26.266), and the 1 percent at $\tau=-10^{-4}$.

**§26.6.** (26.301) to (26.318), the table of six rows in both conversions, the mean 16042, the composition of air, the coefficients 16, 30 and $\frac{208}3$, the values at $\eta=0.01$, 0.05 and 0.10, and all values of $\delta$.

**§26.7.** (26.361) to (26.384). Both tables of the coexistence line, by bisection and by the closed form. The older rule at $0.51798\,p_c$, and no greatest value at $T_r=0.5$. The shift to $0.64419\,p_c$. The energies 0.0597, 0.0189 and 0.0380. The table for carbon dioxide in all three columns, and the differences drawn from it. Clausius's 49.42 atm and the areas 0.0347 and 0.0405, with $0\,^\circ{\rm C}=273$ K as in his paper.

**§26.8.** (26.421) to (26.431), Clausius's critical values, 1.295 and 1.5, 0.277 and 0.504, slopes 7 and 4, the table under (26.427), and the helium values 0.00120, 1.66, 0.00072, 0.00074, 5.7, 5.8 K, 8.1 K and 3.8 atm.

**Problems 26.5 to 26.8.** All results agree. The remarks are B10 and B11.

**Drawings.** Figs. 26.26, 26.28, 26.32, 26.36, 26.37 and 26.39 agree with their captions and with the values above.

## 5. Head, cited equations and Chapter 27

- **Results table.** The rows for §§26.2 to 26.8 say what the sections prove. The row for §26.1 agrees with the statement of the theorem on closed tubes; its proof belongs to the other reviewer.
- **Symbols.** Apart from B12, the four sections use the letters of the head or list their own.
- **Cited inside the chapter.** (26.64), (26.73), (26.74), (26.121a), (26.121b), (26.122), (26.182), (26.182b), (26.183), (26.186), (26.189), Theorem 1 of §26.3 and the definition of "metastable" in §26.3 say what the four sections claim.
- **Cited from earlier chapters.** (17.64), (17.155), (18.130), (18.544), (20.79), (20.491) and (20.492) say what the text or the head claims. The factor $a/(RT)$ that §26.5 takes from (18.130) follows from it with $pv=RT$. (20.483) states the forces of Clausius's model; only its beginning was read. The sections named without an equation (10.4, 17.8, 18.4, 18.10, 20.9, 23.2, 27.3, 27.4, 27.7 and 29.7) exist with fitting titles; their text was not read in full.
- **Chapter 27.** It agrees with the new text. The table of §27.2 at $T/T_c=0.99$, 0.999 and 0.9999 recomputes (0.98035, 1.02037 and 3.9990 in the last row). The limit 4 is (26.383). The sentence that (27.82) are the conditions of (26.243) is true. The remark that $f$ in §27.2 is not the free energy of §26.7 is true. The uses of the common tangent and of equal areas in §§27.2, 27.3 and 27.6 are supported by (26.367) to (26.369).
