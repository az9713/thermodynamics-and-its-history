STATUS: COMPLETE. Verdict: 3 blocking, 11 non-blocking.

# Chapter 34 review A1, head and §§34.1 to 34.4 with Problems 34.1 to 34.4: 3 blocking, 11 non-blocking

**Verdict: 3 blocking items, 11 non-blocking items.** The displayed equations of the four sections agree with an independent derivation. Solutions 34.1 to 34.4 are complete and use only data that their problems give. The blocking items are one false statement about §33.9 (A1), one statement about the rising $c$ that is wrong for the data of 1899 (A2), and one gap in the proof of §34.2 on what a limited range can fix (A3).

## 1. Scope

Text reviewed: the chapter head, §§34.1 to 34.4, Problems and Solutions 34.1 to 34.4, and the symbol tables of §§34.1 to 34.4. `chapter34.md` has 2,581 lines, SHA-256 `87bd8ce8b8c0a5bd…`. My scripts are `c1.py` and `c2.py` in `~/AppData/Local/Temp/claude/s/ch34/rev-a1/`. They do not import `code/ch34/`. I viewed pp. 934 and 935 of the Sitzungsberichte of 1900. For the quartz series I used the table as copied in `EVIDENCE.md` PART 40. I grepped `ch34/ep344_five.py` only to find the source of the value 14,000.

Not checked: the other page images, quotations, dates, persons, the printed source values, the figures and captions, the head table of symbols row by row, and the content of (28.183).

## 2. The points to decide

1. **Count of modes (34.2), (34.3).** Correct. Both bounds of the lemma hold, the counts 3719 and 511 776 agree, and the two smallness conditions of the shell are stated.
2. **Kinetic energy to energy.** The integral and the bound $E/\omega\Theta$ are correct. One premise is not named (A4).
3. **Exponential factor.** The text says that no argument is printed. The position $c_2/4T$ and the total $2c_1T^4/c_2^3$ are correct.
4. **Isochromates.** The three pairs, their ranges, 31.2, 49, 4600 degrees and the 1200/1650 values agree.
5. **Four consequences of (34.61).** Correct, with their conditions $\mu>0$ and $\mu>1$.
6. **Rising $c$.** (34.70), the two-temperature table, 3380 and the five values from 24,070 to 31,120 agree. The last conclusion is too wide (A2).
7. **Limited range.** The conclusion is right. The proof has a gap (A3).
8. **Cell at 700 degrees.** Confirmed: 0.20.
9. **(34.129) and the family.** Concavity, both limits, the substitution, the inequality $F_p>F_q$, the case $p=2$ and the displacement law are correct. The two integrations and (34.125) are correct.
10. **§34.4.** (34.182) to (34.190) are correct. The cells 169.8, 98.3 and 52.1, the quartz differences 2.8 and 1.4, all ten root mean squares, the four values of $c$ and the percentages 18, 11, 8, 4 agree. (34.191) has one excepted point (A11).
11. **$c=14{,}000$.** See A8.

## 3. Blocking items

### A1. §33.9 did give the spectrum of $\gamma/U^2$ (§34.3)

`ep343.md:7, 45, 70`; `chapter34.md:473, 516, 541`.

The text says three times that §33.9 left the spectrum of $\Phi=\gamma/U^2$ open or without one. Part 7 of §33.9 prints it (`ch33/chapter33.md:2201`): "With the displacement law (33.181) this gives $g(y)=8\pi k/[c^3(y-\kappa)]$ with $y=\nu/T$ and constants $k>0$ and $\kappa\le0$." Solution 33.9 refers to the same spectrum. (34.122) is the case $\kappa=0$ of that result.

Replacement, line 473, the sentence "The same section showed … was left open.":

> The same section showed that the function $\Phi=\gamma/U^2$, with a positive constant $\gamma$, obeys the second law and breaks the premise, and that the spectrum that belongs to it has an infinite total energy.

Replacement, line 516:

> #### 2. The long waves, and the second function of March

Replacement, line 541, the two sentences "This is the form (34.1). It is the spectrum … without one.":

> This is the form (34.1). It is the case of the spectrum of part 7 of §33.9 in which the temperature rises without limit as the energy does.

### A2. The pair $(4;\,1.3)$ does not produce the drift of 1899 (§34.2)

`ep342.md:230`; `chapter34.md:433`. "So the drift that had been found wavelength by wavelength is what one formula with fixed constants produces when its readings are forced into Wien's form."

The drift that the section introduces as found "one wavelength at a time" is that of 1899: 13,510 at 1.21 μ, 16,510 at 4.96 μ, 18,500 at 8.3 μ (`chapter34.md:206`). By (34.70) with $c=99{,}300$, at 1.21 μ the local constant is between 15,200 and 17,900 from 700 to 1650 degrees. All of these exceed 13,510. Below $\lambda T=3380$ the local constant falls as $\lambda T$ grows. At 1000 degrees it is 16,560 at 1.21 μ and 15,010 at 4.96 μ, the reverse of the observed order. The computation in the text supports the statement for 12.3 to 17.9 μ only.

Replacement for that sentence:

> So the rise of $c$ in Table II, from 12.3 to 17.9 μ, is what one formula with fixed constants produces when its readings are forced into Wien's form. It does not account for the values of 1899 at short waves: at 1.21 μ, (34.70) gives between 15,200 and 17,900 from 700 to 1650 degrees, against the 13,510 found then (this book).

### A3. The readings also involve $\psi$ at 85 degrees (§34.2)

`ep342.md:240`; `chapter34.md:448`.

The proof takes $g$ zero for $x\ge3500$ and concludes that $\psi(1+g)$ agrees with the same observations. By (34.62) the observation is $D(T)-D(85)$, which measures $E(\lambda,T)-E(\lambda,85)$. $E(\lambda,85)$ uses $\psi(x)$ for $x$ from 1045 to 1522. A $g$ that is positive there changes every reading, by an amount that has no bound. The small size of $E(85)$ for the named formulas does not cover an arbitrary $g$.

Replacement, from "The observations between" to "positive somewhere below.":

> The observations between 12.3 and 17.9 μ and between 287 and 1772 degrees, with the reference at 85 degrees that (34.62) subtracts, involve $\psi(x)$ only for $x$ between about 1000 and 31,700 μ·degree. Let $\psi$ agree with all of them. Take a smooth function $g\ge0$ that is zero for $x\ge1000$ and positive somewhere below.

## 4. Non-blocking items

### A4. A premise of the step to the mode energy (§34.1)

`ep341.md:43`; `chapter34.md:87`. The bound $E/\omega\Theta$ needs $E$ and $\varphi$ constant during $\Theta$. A mode that shares energy with other modes, as equal division requires, does not keep them for all times. Replacement for "The premises are harmonic modes and a time long against $1/\omega$.":

> The premises are harmonic modes, a time long against $1/\omega$, and an energy and a phase of each mode that stay the same during that time.

### A5. "The same as $U\propto T$" (§34.1)

`ep341.md:17`; `chapter34.md:61`. By (33.421) $u_\lambda=8\pi U/\lambda^4$, so the equivalence holds if the factor in $U\propto T$ does not depend on the frequency. Add after "the speed of light" (below the display): "The factor in $U\propto T$ is the same for all frequencies."

### A6. Unit of $c_2$ in the symbol table of §34.1

`chapter34.md:2205`. The table gives "$c_2$ in cm·degree". §34.1 gives $c_2=14455$ in microns and degrees. Replace with "($c_2$ in μ·degree where a number is given)".

### A7. The method of the fit to Table III is not stated (§34.2)

`ep342.md:242, 251`; `chapter34.md:450, 459`. The printed medians and ranges are reproduced if the free factor makes the median of formula over observed value equal to 1. The order depends on the method. With the factor from least squares on the intensities themselves, the median is 3.5 percent for Thiesen's pair and 4.3 percent for $(4;\,1.3)$. Replacement for "fitted to all 35 observed values":

> chosen so that the median of the ratio of formula to observed value over all 35 values is 1

Replacement for "So the chosen pair is the best of the four on these values.":

> So by this measure the chosen pair is the best of the four on these values.

### A8. The trial value 14,000 and what a free constant does (§34.4)

`ep344.md:231`; `chapter34.md:1000`. The text does not say where 14,000 comes from. It is this book's and no source is needed, but the reader must know that the comparison depends on it. With the same method as in A7, Planck's form has its smallest median, 2.2 percent, near $c=13{,}400$, which is below the 3.0 percent of $(4;\,1.3)$ at its constant. If both constants are free, the medians are 2.2 and 2.0 percent and the root mean squares 4.1 and 4.2 percent. Add after the sentence that ends "nearer than Wien's by a factor of about four or more.":

> The value 14,000 is this book's choice and has no source. The order depends on the constants: with $c$ near 13,400, chosen to fit these values, the median of Planck's form is 2.2 percent, and if the constant of each formula is free the two medians are 2.2 and 2.0 percent. These prism values do not separate the two formulas.

### A9. "A factor of about four or more" (§34.4)

The same line. $22.2/6.13=3.6$, $22.2/5.45=4.1$ and $22.2/3.85=5.8$. Replace "by a factor of about four or more" with "by factors of 3.6 to 5.8".

### A10. A premise of the theorem of §33.9 is dropped (§34.3)

`ep343.md:136`; `chapter34.md:617`. The theorem needs intensities between two positive bounds. Replace "whatever the intensities of the rays in the natural field of that section" with "for all rays of the natural field of that section whose intensities lie between two positive bounds".

### A11. Four smaller points (§34.4)

- `ep344.md:206`; `chapter34.md:970`. At $T=1273$ the ratio (34.191) is 1 for every $u$. Replace "For $T>293$" with "For $T>293$ and $T\ne1273$". No value of the table is at 1273.
- `ep344.md:34`; `chapter34.md:778`. P. 935 prints that the sixth surface reduced the stray heat "auf etwa 1/20". It does not say of what. Replace "to about a twentieth, as printed," with "to \"etwa 1/20\", as printed, without saying of what,".
- `ep344.md:225`; `chapter34.md:989`. "It does decide against every formula whose isochromate levels off or grows as $\sqrt T$ at these wavelengths." Two such formulas were compared, and the readings end at 1773 degrees. Replacement: "It does decide against Wien's formula and Thiesen's, with their constants taken from the maximum."
- `ep344.md:180`; `chapter34.md:934`. "Most cells agree with the print within 1.5 units. Two do not." The cell of Wien for fluorite at 523 degrees differs by 1.51 (50.6 printed, 52.1 computed). Write "within about 1.5 units".

## 5. Verdict

3 blocking, 11 non-blocking. STATUS: COMPLETE.
