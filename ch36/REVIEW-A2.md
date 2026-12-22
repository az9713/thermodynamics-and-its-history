STATUS: COMPLETE

# Chapter 36 review A2, §§36.5 to 36.9 (proofs and numbers): 4 blocking, 13 non-blocking

**Verdict: 4 blocking items, 13 non-blocking items.** Each displayed equation of §§36.5 to 36.9 that states a physical result agrees with an independent derivation. The blocking items are two missing premises in §36.5 (A1, A3), one "must" in §36.8 that the example does not show (A2), and one sentence in §36.9 that names two causes (A4). §§36.6 and 36.7 have no blocking item.

## 1. Scope

Text: §§36.5 to 36.9 in `ch36/ep365.md` to `ep369.md` and `ch36/chapter36.md`, Problems and Solutions 36.5 to 36.9, the §36.5 to §36.9 rows of the end symbol tables, and the captions of Figs. 36.25, 36.28, 36.32, 36.37 and 36.42. In §§36.5 to 36.9 the 71 displays and the other text lines of the section files equal those of `chapter36.md`, apart from the figures and the "Notes" headings (compared by script). `ep365.md` changed during the review (commit 58610f6, a link in a note); line numbers did not move.

Notes: the comparison above left out the note lines. A second comparison of the notes finds one difference, note 365-22 (N13 below). Notes with mathematics, checked and correct: 366-11, 367-12, 367-19, 368-9, 368-17, 369-10.

Numbers: recomputed with my own script, `~/AppData/Local/Temp/claude/s/ch36/rev-a2/check.py`. No chapter script was imported or run. I read `code/ch36/ep365_electron.py` before I wrote my script for §36.5. The script uses h/k from (34.361); with the rounded 4.866·10^-11 of the text the ratio of the terms is 2.875·10^7, the factor to the printed number 2.26, the Boltzmann factor 3.48·10^-8, so the text's figures stand.

Captions: 0.58 kT and 0.034 kT (Fig. 36.28), 0.18 and 5·10^-35 (Fig. 36.32), the crossing at ln 2 (Fig. 36.37) recompute; the statements of Figs. 36.25 and 36.42 are correct. Symbol tables of §§36.5 to 36.9: see N4 and N10. Working names: a search of `chapter36.md` lines 1021 to 2281 finds "part", "step", "report" and "frame" in their plain or physical sense only.

Not checked: page images, quotations, printed source values (Lenard's tables, Lorentz's coefficient 1/16, the Breslau data), history, the drawn curves of the SVG figures, the HTML.

## 2. The points to decide

- **36.5.** (36.242), (36.243), (36.244) to (36.259) agree. 4.34 V, 4.21e-15 V s, ratio 1.018, 6.65 V, factor 1.50, the zero points -1.11 and -0.90 V, the column sums and Problem 36.5 (2.36 V, 4.75e14 per second, 0.632 µm) recompute. The contact-potential relation (36.254) has the right sign. The estimate (36.247) is a correct upper bound under its stated model. The list of premises of (36.250) lacks one (A1), and the reading of α lacks one (A3).
- **36.6.** Equal weights are sufficient for Planck's law; (36.302) to (36.307) and the three means (36.308) agree. The theorem of part 6 is correct. It states the premise "for every s>0" for one resonator of fixed epsilon; the weights are independent of T; C>0; the ladder starts at the same E_0 as the premise. The transform step (map t=exp(-E), polynomials, Weierstrass) is correct.
- **36.7.** (36.361), (36.362), the count 4πV λ^-4 dλ, (36.363) with its two limits, (36.364), (36.365), (36.366) agree. (36.363) is stated for a supposed "definite case" of two squares per mode, which covers its use of (36.361). The two temperatures give 1700/300 = 5.67 and 300/1700 = 0.18. The silver plate gives 1/51.1.
- **36.8.** (36.421) to (36.434) agree. The expansion is second order; part and rest are additive by premise (ii); both terms follow. The wave model uses independent normal quadratures, which implies uniform independent phases. 2.0e9 modes, 70 quanta, 0.12, 2.2e-5, factor 5400, 12.4 µm and 70 µm recompute. See A2, N8, N9.
- **36.9.** (36.481) to (36.489) agree, including the order w/c, I/ν^3, both faces (the integral π), the balance with a^2 dropped, both polarizations and the oblique count (half-sphere integral of cos^3 is π/2). 2.87e7, 2.2e7, 2.3 and 3.5e-8 recompute. The printed 6.5e7 does not follow, as the text says. See A4.
- **Problems and solutions 36.5 to 36.9.** Each has the data that its solution uses, and each solution is complete.

## 3. Blocking items

### A1. The electron's own energy is not among the premises (§36.5)

`ep365.md:138` and `:152`; `chapter36.md:1173` and `:1187`.

The text gives the electron h ν, takes away L and W, and concludes that the kinetic energy outside is never more than h ν − P. This is false if the electron had energy of its own before it took up the quantum. The list "The premises are these" does not contain that premise. The text names the thermal spread only after (36.254), as later knowledge, and §36.6 names a footnote of 1906 that sets it aside.

Replacement for "It starts inside the body and receives $h\nu$.":

> It starts inside the body and receives $h\nu$. Its own energy before that, the thermal motion inside the body, is neglected; this is this book's premise.

In "The premises are these.", add after the first sentence:

> The electron has no energy of its own that counts before it takes up the quantum.

### A2. The example does not show that the statistics must fail (§36.8, part 9)

`ep368.md:247`; `chapter36.md:2029`.

"The example shows only that the premise that fails must include the statistics of the amplitudes, not the wave equation by itself." The example keeps linear modes, changes the weights, and obtains both terms. This shows that the wave equation need not be given up for this mean square. It does not show that every theory which gives both terms must give up classical statistics; a theory with a non-linear wave equation is not examined, and the Consequence of the same section reports that the paper looks for one.

Replacement:

> The example shows only that the linear wave equation can be kept, at least for this mean square, if the weights of the amplitudes are changed. It does not show which premise fails in nature.

### A3. α is read at 2.5 volts as if at infinity, and the premise is missing (§36.5)

`ep365.md:55`; `chapter36.md:1085`.

The text derives U(−∞)=−α from Y(−∞)=0 and Y(+∞)=1, and then says "The last line of each table therefore measures α". The last lines are at −2.5 volts, and Y(+2.5)=1 is needed as well as Y(−2.5)=0. The text does not state this. Its own data do not give it: note 365-4 says that the value at +∞ was taken with 20, 50 or 100 volts, and Table XVIII has 0.28 (carbon arc, soot) of the electrons set free only with an accelerating force. If Y(+2.5) is less than 1, −U(−2.5) is less than α.

Replacement for "The last line of each table therefore measures $\alpha$:":

> If the curve has reached these limits at $-2.5$ and $+2.5$ volts (this book's premise), the last line of each table measures $\alpha$:

### A4. The sentence on the mirror names the two terms as two kinds of pushes (§36.9, part 4)

`ep369.md:121`; `chapter36.md:2208`.

"So the two terms of (36.481) are, as in (36.421), the pushes of independent portions of energy and of random waves." The substitution before it shows only which term each spectrum gives. §36.8, part 8, says that both terms come from one law of probability and that the fluctuation "is not made by two processes". `BRIEF.md`, trap "Two terms", says that the form of two independent causes proves no two causes. A reader would take from this sentence that Planck's law contains two kinds of pushes.

Replacement:

> So each term of (36.481) is, as in (36.421), the whole result for one spectrum: the first for Wien's formula, the second for the law of equal shares. The sum does not show two separate causes.

## 4. Non-blocking items

**N1. Decimal commas in the book's own numbers (§36.5).** `ep365.md:33, 67, 172, 178, 189–190, 194, 227, 235, 237`; `chapter36.md:1063, 1097, 1207, 1213, 1229–1230, 1234, 1267, 1280, 1282`. The printed values (9.6, 4.3, Lenard's table values) are not meant. The frame asks for a point in the book's own numbers; §§36.6 to 36.9 use it. "1,015" and "1,018" can be read as one thousand fifteen and eighteen. Use a point in the book's own numbers (0.999, 1.015, 4.34, 4.21·10^-15, 1.018, 6.65, 1.50). Keep the comma in quotations and in the transcribed tables.

**N2. A potential difference is set equal to a work (§36.5).** `ep365.md:174`; `chapter36.md:1209`. Replacement: "equal to the difference of their works $\Phi$ per electron divided by the charge $e$."

**N3. An upper bound is read as a growth law (§36.5).** `ep365.md:132`; `chapter36.md:1167`. Replacement for "It grows with the square of the intensity and is small against the one-quantum rate when $r\tau\ll1$.":

> When $r\tau\ll1$ it is close to $r^2\tau$: it then grows with the square of the intensity and is small against the one-quantum rate.

**N4. U and E have two meanings (§36.5).** `ep365.md:15`; `chapter36.md:1045`, table at `:2349`. U is the plate and the ratio U(X); E is the second electrode and the print's charge per gram-equivalent. Add to the §36.5 table: "$U$, $E$ | In part 1 also the names of the lit plate and the second electrode."

**N5. The sign of V_12 is fixed only in a note (§36.6).** `ep366.md:211`; `chapter36.md:1518`. The text names the difference V_1−V_2 and then writes V_12 = (R/A)β(ν_2−ν_1). Add after "...next to them.[^366-9]":

> The formula below writes $V_{12}$ for $V_2-V_1$.

**N6. "The print's (4)" is not identified (§36.6).** `ep366.md:86–88`; `chapter36.md:1388–1390`. Replacement at the first use: "the canonical integral, the first formula of part 3 (the print's (4)), gives".

**N7. The same ratio has two values (§36.7).** `ep367.md:145`; `chapter36.md:1705`; caption of Fig. 36.32, `chapter36.md:1710`. The text has 2·10^-35 (constants (34.361)), the caption 5·10^-35 (present constants). Both recompute. Replacement: "about $e^{-80}$, that is $2\cdot10^{-35}$ (with the constants of today $5\cdot10^{-35}$, as in the figure), where equal shares give 0.18."

**N8. The wave proof does not say that the part is taken as a cavity (§36.8, part 7).** `ep368.md:185`; `chapter36.md:1962`. The proof counts Z independent modes of the part V. The caveat on a part with open boundaries stands only in part 8. Replacement for "different modes are independent.":

> different modes are independent; and the band in the part is taken to be $Z=8\pi\nu^2V\,d\nu/c^3$ such modes, as for a cavity of the volume $V$ (a part with open boundaries is not exactly such a set).

**N9. A large V against the wavelength is not enough for the second order (§36.8).** `ep368.md:36`; `chapter36.md:1813`. At 1700 degrees, 0.5 µm and a band of one hundredth, a part of 0.01 mm³ is 8·10^7 cubes of the wavelength and holds on average 0.7 quanta; the distribution is then not Gaussian. The premise states the truncation as an assumption, so the result stands. Replacement for premise (v):

> (v) $V$ is large against the cube of the wavelength, and the deviation is small against the mean energy, so that the expansion may stop at the second order. (The first condition alone is not enough: with few quanta in the part it does not give the second.)

**N10. Θ has two meanings (§36.8).** `ep368.md:128`; `chapter36.md:1905`; table of §36.8, `chapter36.md:2393`. Add in the Θ entry: "in part 6, $\Theta=kT$ as in Chapter 35".

**N11. Isotropy is missing in premise (i) of the mirror (§36.9).** `ep369.md:32`; `chapter36.md:2114`. The friction proof states it; the list for (36.481) does not. Replacement:

> (i) The radiation that reaches both faces is isotropic and has the spectrum of Planck's law (34.242).

**N12. One step of the theorem gives half its reason (§36.6, part 6).** `ep366.md:171`; `chapter36.md:1478`. Differentiation under the integral also needs a finite Z at a smaller s; the premise gives it, the proof does not use it. Replacement for "because $\mu$ lives on energies bounded below":

> because $\mu$ lives on energies bounded below and $Z$ is finite also at $s/2$

**N13. `chapter36.md` has the old link of note 365-22.** `ep365.md` (note 365-22) ends the address with `_1903_12_3` after the correction of 11:01; `chapter36.md` still has `_1903_12`. Replacement: the address `https://archive.org/details/sim_annalen-der-physik_1903_12_3` in `chapter36.md`, then rebuild the HTML.
