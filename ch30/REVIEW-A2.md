# Chapter 30 review A2, §§30.5 to 30.8, Problems 30.5 to 30.8, symbol tables: 4 blocking, 13 non-blocking

**Verdict: 4 blocking items, 13 non-blocking items.** The displayed equations of §§30.5 to 30.8 agree with independent derivation. Solutions 30.5 to 30.8 recompute, and each uses only the data of its problem and the constants stated at the head of the problems. The blocking items are one conclusion stated without its condition (A1), two false sentences (A2, A3) and one comparison that uses a number without saying what it is (A4).

## 1. Scope and method

I reviewed `ch30/chapter30.md` (SHA-256 `1184019c404660b55ac7539e63b67029b9357a2377486160f21055880cc8d77a`, 2,698 lines). I wrote no part of the chapter. My scripts are in `~/AppData/Local/Temp/claude/s/ch30/rev-a2/` and do not import `code/ch30/`. After computing I read parts of `code/ch30/ep305_dilution.py`, `ep307_cell.py`, `ep308_rate.py` and the step-6 notes, to find inputs that the chapter does not print. The eight data tables of 1889 were taken from `ep308_rate.py`. I opened no page image, so printed quotations and printed values are outside this review.

Each item gives the line in the section file and the line in `chapter30.md`. New numbers in replacements (0.128 V; 357; 0.0148 V) need saved code before the text is changed.

### The seven points of the brief

| Point | Result |
|---|---|
| 1, acetic acid | Correct: $1.78/1.30=1.37$ and $(360/316)^2=1.30$. One useful addition, N4. |
| 2, sodium chloride | §30.5 subsection 13 states the condition. Its Consequence and the table of §30.8 do not: A1. The factors 3.8, 4.5 and 2.8 reproduce with $c=0.0467$ (the table prints 0.047). |
| 3, Planck's two constants | The text never writes $a$ and $b$: N2. |
| 4, two derivations of the junction | Same sign and same factor. The premise of univalent ions is missing in §30.7 subsection 2: N6. |
| 5, the three voltages | The text says that ammonia depends on the interpolation. See N9 for ammonia and acetate, A4 for the combined cell. |
| 6, "sixfold" | Stated correctly: $315/63=5.0$, and the page gives no other value. |
| 7, rate law | The limits of the fits are stated. Additions N10 and N11. |

## 2. Blocking items

### A1. The conclusion about strong electrolytes drops its condition (§30.5 Consequence, §30.8)

`ep305.md:224`; `chapter30.md:1291`. Also `ep308.md:200`; `chapter30.md:2024`.

Subsection 13 shows that $\Lambda_0$ lowered by 11 percent with $K=2.2$ reproduces the five values of $i$ within 0.008, and says that the decision rests on data that the table does not print. The Consequence then concludes: "A theory of strong electrolytes has to include forces that reach across many molecules." The table of §30.8 names "the failure of the dilution law for strong salts" as an established fact. The section's own fit does not support either.

Replacement for the last sentence of `chapter30.md:1291`:

> These five values cannot decide whether the law fails there or only the limit (subsection 13). That a theory of strong electrolytes must include forces that reach across many molecules follows from the range of the electric force (modern physics), and not from this table.

Replacement for the last cell of the conductivity row, `chapter30.md:2024`:

> the premise itself; whether strong salts obey the dilution law, which the five values for sodium chloride in §30.5 do not decide

### A2. "It vanishes if the two ions are equally fast" is false for unequal charges (§30.6)

`ep306.md:234`; `chapter30.md:1553`.

(30.318) vanishes if $t_+/z_+=t_-/z_-$, that is, if $D_+=D_-$. By (30.307), $D=RTu/(z\mathsf F)$. For barium chloride with equal mobilities, $t_+/2-t_-=0.25-0.5=-0.25$, and the voltage does not vanish.

Replacement for that sentence:

> It vanishes if $D_+=D_-$, which for univalent ions means equal mobilities, however large the ratio of concentrations.

### A3. The rival rule is not "at twice its own coefficient" (§30.6)

`ep306.md:180`; `chapter30.md:1499`.

Each rival is scaled to agree with (30.311) at $u=v$. There the salt's coefficient equals the coefficient of one ion, so the rule is $D=D_{\rm slow}$. With $D=D_{\rm slow}$ I obtain a mean deviation of 25.4 percent, the printed 25. With $D=2D_{\rm slow}$ it is 39 percent. The saved code also uses $D_{\rm slow}$.

Replacement for the phrase "and 25 percent for the rule that the slower ion alone sets the pace at twice its own coefficient":

> and 25 percent for the rule that the salt spreads with the coefficient of its slower ion alone

### A4. The combined cell uses 0.0215 V against the 0.0285 V shown just above (§30.7)

`ep307.md:195`; `chapter30.md:1785`.

The table of subsection 8 gives HCl : KCl as 0.0285 V, and (30.370) says that this junction does not depend on concentration (0.0282 V). The next paragraph takes 0.0215 V for the same junction at 0.0091, "from Table VI", and does not say which part is which. The 0.0215 V is Nernst's value of 1889 for 0.086 normal acid against 0.1 normal chloride (step-6 notes, `ch30-nernst.md:730`; `ep307_cell.py`, `T6`). With 0.0282 V the sum is $0.0607+0.0394+0.0282=0.1283$ V, 8.7 percent above the measured 0.118 V. The stated agreement of 3.6 percent depends on the older number.

Replacement, from "The memoir's parts are" to "the correction reduces the sum to 0.1216 volt.":

> The memoir's parts are 0.0613 volt for the electrodes, 0.0394 for the junction inside the acid and 0.0215 for the junction between acid and chloride, with the sum 0.1222, which exceeds the measurement by 3.6 percent. The first part recomputes to 0.0607 volt, not 0.0613, a difference of 1 percent that is more than rounding and whose source the page does not show; the correction reduces the sum to 0.1216 volt. The 0.0215 is the value of Table VI for 0.086 normal hydrochloric acid against 0.1 normal potassium chloride, a pair that Nernst then took to hold equal numbers of chloride ions. The 0.0285 in the table above rests on the view of 1890 that the acid is split no further than the salt. On that view (30.370) gives 0.0282 volt at the equal concentration 0.0091, and the sum with 0.0607 is 0.128 volt, 9 percent above the measurement (this book's computation). The close agreement of the memoir rests on the smaller number.

## 3. Non-blocking items

### N1. "Do not exclude the law" needs the error of measurement (§30.5)

`ep305.md:216`; `chapter30.md:1283`. A residual of 0.008 against a rounding limit of 0.005 does not by itself support "do not exclude". Replace the two sentences "With $\Lambda_0$ lowered ... do not exclude the law." with:

> With $\Lambda_0$ lowered by 11 percent and $K=2.2$, the law reproduces the five values of $i$ within 0.008. Rounding to two decimals allows only 0.005, but an error of 1 percent in $\alpha$ is 0.007 to 0.009. With an error of that size, which is assumed here and not printed, these five numbers do not exclude the law.

### N2. Name Planck's two constants (§30.5, subsection 8)

`ep305.md:151`; `chapter30.md:1213`. Subsection 13 speaks of "its two constants", which no earlier sentence shows. After "a square root minus a constant." add:

> That is, it has the form $a(\sqrt{1+bP}-1)$, with two constants $a$ and $b=2k$.

### N3. The butyric entry at 8 liters does not recompute (§30.5)

`ep305.md:130`; `chapter30.md:1192`. $\mu_v=3.870$ with $\mu_\infty=360$ gives $C=0.1460$, not 0.1475 (1.0 percent). Add after the sentence on the cell that reads 12.06:

> The uncorrected entry at 8 liters also does not follow from its row: 3.870 gives 0.1460, not 0.1475.

### N4. The two limits agree if Ostwald measured at 25 °C (§30.5, subsection 12)

`ep305.md:203`; `chapter30.md:1270`. Linear extrapolation of the Amsterdam limit, $316+(335-316)\times10.9/5=357$. Before "Why the two conductivities nearly agree" add:

> Carried on linearly to 25 °C, the Amsterdam limit would be 357, close to Ostwald's 360.

### N5. The volume behind $1.21\times10^{-3}$ is not printed (§30.5)

`ep305.md:201`; `chapter30.md:1268`. The reader cannot check "the observed row by itself". In "the split fraction reaches 96.3 percent observed against 97.1 computed", add "at $v=20{,}700$ liters" (the value in `ep305_dilution.py`).

### N6. §30.7 subsection 2 needs univalent ions

`ep307.md:37`; `chapter30.md:1617`. (30.361) uses one volume $V$ and one share $u/(u+v)$ per unit charge for both ions. Replace "Send the quantity of electricity $+1$" with:

> Let both ions be univalent. Send the quantity of electricity $+1$

### N7. The liquid chain (30.362) lacks definitions

`ep307.md:47`; `chapter30.md:1627`. The subscripts 1 and 2, the sign of $\mathcal E_{\rm I}$ and the transport numbers behind 0.0183 V are not given. With the text's definitions the formula is negative, and it is compared with positive voltages. After (30.362) add:

> Here 1 is silver chlorate and 2 silver benzenesulfonate, $p_1/p_2$ is the larger pressure over the smaller, and the voltages compared below are magnitudes. The transport numbers of the anions are 0.505 and 0.346.

### N8. The count of subsection 5 is written for a univalent anion

`ep307.md:103`; `chapter30.md:1688`. Steps 1 and 2 say "one mole of univalent anions", and the next paragraph applies the result to any $z_-$. Add after "it gains $t_+$ moles of univalent cations. Solution I loses the same.":

> For charge numbers $z_+$ and $z_-$ the same count gives $t_+/z_-$ moles of anions and $t_+/z_+$ moles of cations.

### N9. Two recomputations use inputs that the text does not show (§30.7, subsection 6)

`ep307.md:131` and `:150`; `chapter30.md:1721` and `:1740`. The acetate speed 26 is not among those listed in subsection 2. For ammonia, log-log interpolation gives 0.0148 V, further from 0.0188 V than 0.0161 V. In the acetate sentence write "With the speeds of the memoir's own table (acetate 26, silver 42)". After "(this book's choice)." add:

> Interpolation linear in both logarithms gives 0.0148 volt.

### N10. Why one variable suffices for Hood's rate (§30.8)

`ep308.md:29`; `chapter30.md:1828`. A rate $\propto y^2$ follows for two reagents only if they are present in equivalent amounts. They are: $0.5637/55.845=10.09$ mmol of iron, and $6\times0.2057/122.55=10.07$ mmol of electron equivalents of chlorate. After "whatever $a$ is." add:

> The two reagents are in equivalent amounts, about 10.1 millimoles each, so the chlorate left is proportional to $y$.

### N11. Set 3a is left out of the curvature list (§30.8)

`ep308.md:97`; `chapter30.md:1906`. My fit gives $-2.6\pm0.6$ for set 3a (corrected value at 1 °C, five points) and $1.5\pm0.5$ for set 3b. Sets 3a and 3b measure the same reaction. Replace "Set 2 curves the other way, $-1.5\pm0.3$," with:

> Sets 2 and 3a curve the other way, $-1.5\pm0.3$ and $-2.6\pm0.6$, while set 3b, the same reaction as 3a, gives $1.5\pm0.5$;

### N12. Symbol table of §30.5 lists a symbol $H$ that the section does not use

`END-MATTER.md:68`; `chapter30.md:2101`. I found no $H$ in §30.5. Replacement row:

> | $j$, $d$, $A$, $B$, $K$ | Index of a kind; differential; the two vessels of Ostwald's thought experiment and the charged body. |

### N13. Symbol table of §30.6 omits the second meaning of $p_0$

`END-MATTER.md:75`; `chapter30.md:2108`. Subsection 8 redefines $p_0$ (`chapter30.md:1543`). Replacement row:

> | $p$, $p_0$, $p_1$, $p_2$, $K$, $t$, $\nabla$, $\ell$ | Osmotic pressures; pressure at unit concentration (in subsection 8, of a solution that holds in 1 cm³ the ions of one electromagnetic unit of charge); force on one mole at 1 cm/s (kg weight; not an equilibrium constant); Celsius temperature; gradient; thickness of a layer. |
