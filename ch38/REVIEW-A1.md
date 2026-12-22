STATUS: COMPLETE
VERDICT: 7 blocking items, 15 non-blocking items.

# Chapter 38 review A1: chapter head, sections 38.1 to 38.4, Problems and Solutions 38.1 to 38.4, their symbol tables

## Scope

- Read: `ep381.md` to `ep384.md` completely, the head, the captions of Figs. 38.1 to 38.19, the end symbol tables for 38.1 to 38.4 and for the problems.
- The body of 38.1 to 38.4 in `chapter38.md` is identical to the section files, apart from the figures (diff).
- Own scripts, no import of `code/ch38`: `~/AppData/Local/Temp/claude/s/ch38/rev-a1/a.py`, `b.py`.
- Displayed equations (38.1) to (38.188): derived independently. All agree except for the points below.
- Numbers that recompute: Table 2; the sulfur temperature 369.5 K; all temperatures of the table of six tests and of part 9 of 38.3; the water coefficient 0.0013 with 1455 and 1730 K; the 38.4 table of twelve points (with theta = 1325.45 K), rms 0.145, best theta 1293 K, band fit 1317 K and 124 K with 0.115; the wavelengths of the Roscoe table; Solutions 38.1 to 38.4.
- The postulate (38.62), the second form, the four counterexamples of part 7, (38.74) to (38.76): correct.
- Head: "almost ten times" for copper agrees with theta = 240 (0.223/0.0228 = 9.8).
- Not checked: page images, quotations, printed source values, the run data behind the spreads 0.27 to 2.4 percent and behind the Table 3 percentages 1.4, 2.0, 1.4, the platinum fit that gives 0.0000041, the estimate 0.03 cal, the carbon dioxide rule for the term in T.

Line numbers: section file first, then `chapter38.md`.

## Blocking

### A1. The signs of the primed numbers contradict the sign rule (38.3)

`ep383.md:36`; `chapter38.md:767`. "the primed quantities belonging to the right side."

The text says that nu_i is negative for a gas on the right. (38.122) puts p'^(nu') in the denominator. With negative nu' the quotient becomes the product of all pressure powers. (38.122), and the same form in part 2, hold only if the nu' are the positive numbers of the chemical equation.

Replacement:

> with the partial pressures in atmospheres, left side over right side, the primed quantities belonging to the right side. In this quotient each $\nu_i'$ is the positive number that stands in the chemical equation; in the sums such as $\sum\nu_i$ the same gas enters with $\nu_i=-\nu_i'$.

### A2. The proof of (38.126) equates the wrong free energy

`ep383.md:86`; `chapter38.md:817`. "has the same free energy per gram-molecule as the vapor".

In equilibrium the chemical potentials are equal. The free energy F = E - TS per gram-molecule of the vapor is mu - RT, and RT is not neglected (Chapter 29, (29.80): mu contains + RT). The expression mu^o + RT ln xi is the chemical potential. So the free energies of body and vapor differ by RT, apart from pV of the body. The result A = sum nu mu is correct.

Replacement (up to "So"):

> *Proof, in modern terms.* A condensed body in equilibrium with its saturated vapor has the same chemical potential as the vapor (Chapter 29, (29.80)). For an ideal gas this is $\mu_i^\circ(T)+RT\ln\xi_i$, with $\mu_i^\circ$ the value at unit concentration. The free energy $F$ per gram-molecule of the condensed body differs from its chemical potential only by the product of pressure and volume, which is neglected. So

### A3. "The largest is ammonia" holds only for one of the two sets of numbers (38.3)

`ep383.md:406`; `chapter38.md:1147`. "for nitric oxide 201 and 307 K with its printed figures. The largest is ammonia."

With the printed figures: ammonia 1293 - 893 = 400 K, nitric oxide 307 K. With this book's solutions of the same formulas: ammonia 1293 - 871 = 422 K, nitric oxide 1825 - 1526 = 299 K and 2205 - 1770 = 435 K. In the second set nitric oxide is the largest.

Replacement for "The memoir's own cases ... The largest is ammonia.":

> The memoir's own cases show large differences. With its printed figures they are 201 and 307 K for nitric oxide and 400 K for ammonia. With this book's solutions of the printed formulas they are 299 and 435 K for nitric oxide and 422 K for ammonia.

### A4. A low heat need not contradict any of the three listed premises (38.4)

`ep384.md:129`; `chapter38.md:1287`. "of a fixed number of coordinates and momenta."

The conclusion 3R uses n = 6N. A solid of rigid pairs of atoms has a fixed number n smaller than 6N, the canonical law, a constant weight and a quadratic energy. Its heat is below 3R. So "A low heat therefore contradicts at least one of these three" is false as the list stands.

Replacement:

> 3. an energy that is a quadratic function, with a fixed lowest value, of all $3N$ coordinates and $3N$ momenta of the atoms.

### A5. Missing premise in the proof of (38.185)

`ep384.md:121` (and the statement above it); `chapter38.md:1279`. "because $Q$ is at least a constant times $|z|^2$".

"Positive except at z = 0 and homogeneous of degree 2" does not give Q >= c|z|^2. A discontinuous Q = |z|^2 h(z/|z|), with h > 0 and greatest lower bound 0, is a counterexample. The bound needs continuity.

Replacement: in the statement write "where $Q$ is continuous, positive except at $z=0$ and homogeneous of degree 2". In the proof write "because $Q$, continuous and positive on the unit sphere, is at least a constant times $|z|^2$".

### A6. In (38.4) the letter T is a Celsius temperature, without a word (38.1)

`ep381.md:170-180`; `chapter38.md:264-274`. "heated together to the same temperature $T$".

Part 1 of the section says "this book writes $t$ and keeps $T$ for the absolute temperature", and the head table says that T is absolute. The platinum formula in (38.4) holds for degrees Celsius (mean heat from tau to T). A reader who puts in kelvins gets wrong heats. Only the end symbol table says that T is Weber's Celsius temperature.

Replacement: write $t$ for $T$ in the sentence before (38.4) ("to the same temperature $t$") and in both lines of (38.4):

> $0{,}03232\,(t-\tau_{\rm p})+0{,}0000041\,(t^2-\tau_{\rm p}^2)$; $C_{\tau-t}\,(t-\tau_{\rm k})$

In the text below write "The print writes $\Delta t$, $t$ and $T$ for $\Delta\tau$, $\tau$ and $t$. The first equation gives $t$ ...". In the end table of 38.1 the row of $T$ becomes "| $T$ | Absolute temperature, as in (38.5) and (38.6) |"; the row of $t$ already names Weber's $T$. Table 3 and its discussion may keep Delta T, a difference.

### A7. Wrong unit of q in the symbol table of 38.1

`chapter38.md:3105`; `END-MATTER.md:18`. "$h$ in 1/deg, $q$ a number."

(38.5) has e^(qT), and (38.6) has (q - h) + qhT. q is in 1/deg, as h is.

Replacement:

> | $A$, $B$, $q$, $h$ | Constants of Weber's formula: $A$ and $B$ in cal/(g deg), $q$ and $h$ in 1/deg. $h$ is not Planck's constant |

## Non-blocking

### B1. Table 1 and its check (38.1)

`ep381.md:82`; `chapter38.md:161`. "The other eight lines agree to the third decimal."
Groups IV and V give W/G = 5.567 and 9.528 against the printed 5,568 and 9,529. In the column C, group V gives 0.1338 against 0,1339 and group IX 0.2188 against 0,2187.
Replacement: "The other eight lines agree within 0.001. In the column of $C_{0-t}$ the recomputed values differ from the printed ones by at most 0.0001."

### B2. What the error estimate of the midpoint rule rests on (38.1)

`ep381.md:130` and `:150`; `chapter38.md:219`, `:239`.
The estimate uses the curvature of 1872. That formula gives 0.2268 at 140 degrees against 0.2218 in Table 2. The second differences of Table 2 itself give |gamma''| up to 3.5e-6 near 206 degrees, about 5 times 7.2e-7; the term there is then 0.14 percent. Line 150 says "below 0.1 percent"; line 130 says "below 0.2 percent" for the other steps, and with 1872 the first step has 0.16 percent.
Replacement at line 130, add at the end of the paragraph: "This rests on the curvature of 1872. The second differences of Table 2, taken below, give a curvature up to about five times larger near 206°, and the term there is then about 0.14 percent."
Replacement at line 150: "The curvature term of the lemma is below 0.2 percent."

### B3. Equality case in (38.6)

`ep381.md:246`; `chapter38.md:340`. "Both terms in the bracket are positive for $T\ge0$".
At T = 0 the term qhT is zero.
Replacement: "For $T\ge0$ the first term in the bracket is positive and the second is not negative, so $\gamma_T$ rises at every temperature."

### B4. Sulfur ratios (38.2)

`ep382.md:315`; `chapter38.md:690`. "between 0.48 and 1.69 times the formula's".
0.48 and 1.69 follow from the rounded column (0.0021, 0.0032). The formula gives 0.0010/0.002139 = 0.47 and 0.0054/0.003174 = 1.70.
Replacement: "between 0.47 and 1.70 times the formula's".

### B5. Heading of the first counterexample (38.2)

`ep382.md:218`; `chapter38.md:593`. "*The slopes have no finite limit.*"
U' = a has a finite limit. Replacement: "*One slope has no finite limit.*"

### B6. Two unstated conditions (38.2)

`ep382.md:136`, `chapter38.md:511`: "Raise one concentration tenfold." needs nu_i not zero. Replacement: "Raise the concentration of one gas with $\nu_i\ne0$ tenfold."
`chapter38.md:3295`, Solution 38.2(c): "Then $A=q$ never vanishes." needs q not zero. Replacement: "Then $A=q$, which for $q\ne0$ never vanishes."

### B7. K' = x^3/2 is an approximation (38.3)

`ep383.md:293`; `chapter38.md:1034`. Replacement: "so that, for small $x$, $K'=x^3/2$".

### B8. Symbol table of 38.3

`chapter38.md:3142`. "$\sum\nu\alpha_0$, $\sum\nu\beta_0$". The section writes b = sum nu beta_10. Replacement: "$\sum\nu\alpha_0$, $\sum\nu\beta_{10}$". The table also lacks $C_p$, $T_0$ (part 7: boiling point; part 8: the temperature of the rule for the term in $T$) and $\lambda'$. Add: "| $C_p$, $T_0$, $\lambda'$ | Heat of a gas at constant pressure; boiling point, or in part 8 the temperature of the heats; heat of evaporation at the boiling point |".

### B9. Springs need a held body (38.4)

`ep384.md:123`; `chapter38.md:1281`. With springs between neighbors only, Q vanishes for a shift of the whole body, against "positive except at z = 0".
Replacement: "Atoms bound to their neighbors by springs, in a body that is held in place, are not independent, and their heat is still $3R$."

### B10. Weights and chances (38.4)

`ep384.md:27`; `chapter38.md:1180`. (36.307) gives the chances p_j, not weights.
Replacement: "and equal weights give the chances (36.307)."

### B11. The temperatures of the 38.4 table

`ep384.md:177`; `chapter38.md:1345`. "for the temperature one adds 273."
-50.5 + 273 = 222.5 and 206.1 + 273 = 479.1; the paper has 222,4 and 479,2.
Add: "(the paper's 222,4 and 479,2 differ from this by 0.1)".

### B12. Symbol table of 38.4

`chapter38.md:3161-3163`. In the proof of (38.181) E is the energy of one gram-atom; U is the mean energy of one oscillator in (36.301), not "the internal energy"; A (band weight) and lambda (scale factor in Q(lambda z)) are missing.
Replacement rows: "$E$ | Energy of one oscillator; in the proof of (38.181), of one gram-atom (erg)"; "$U$ | Mean energy of one oscillator, the letter of (36.301) (erg)"; "$A$; $\lambda$ | Total weight of a band; in one theorem a scale factor".

### B13. Problem 38.4

`chapter38.md:3279`. "1325 K, which §38.4 computes from another point."
The point 331.3 K gives 1314 K. 1325 K comes from the rounded wavelength 11,0 µm.
Replacement: "compare it with 1325 K, which §38.4 computes from the paper's wavelength of 11,0 µm."

### B14. Caption of Fig. 38.14

`chapter38.md:1028-1029` (image alt text and caption). "893 degrees absolute from the formula".
The formula gives 871 K; 893 is the page's figure.
Replacement: "Ammonia: 893 degrees absolute as the page computes from its formula (this book finds 871), 1293 from Haber (p. 28)."

### B15. An unclear sentence (38.3)

`ep383.md:392`; `chapter38.md:1133`. "It does not even make them worse in most cases."
Replacement: "In most of the four cases the step does not even make the agreement worse."
