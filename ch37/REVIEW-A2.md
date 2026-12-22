STATUS: COMPLETE

# Chapter 37 review A2, proof and numbers, §§37.5 to 37.10: 4 blocking, 7 non-blocking

**Verdict: not ready. Four blocking items (A1 to A4). The displayed derivations in these six sections hold. The four items are two printed numbers that do not follow from their data, one data list that is incomplete, and one sentence about independence that is false.**

## 1. Scope

- Text reviewed: `ep375.md`, `ep376.md`, `ep377.md`, `ep378.md`, `ep379.md`, `ep3710.md`; Problems and Solutions 37.5 to 37.10; symbol tables of §§37.5 to 37.10 in `chapter37.md`.
- `chapter37.md`: 3104 lines, SHA-256 `9851a9847dd18ab3a54152a8acb7f4d5dd2b0a104422e2953a15c5d3fe4d1aaa`. In §§37.5 to 37.10 it differs from the section files only by the figures and the placing of the notes.
- Scratch scripts: `%TEMP%/claude/s/ch37/rev-a2/`. No script of the chapter was run or imported.
- Page images opened: *C.r.* 146 p. 970; 147 pp. 476, 530, 531, 532, 595; the memoir pp. 61, 62, 77 to 80, 107, 111; Rutherford and Geiger pp. 155, 167, 168; Millikan p. 384; *Annalen* 19 p. 296.
- Not checked: the note values of 22 May 1911 (*C.r.* 152 pp. 1380 to 1383), Bancelin's rows against the page, Regener, the other printed pages, quotations and translations, history, and the images of the plots.

Each item gives the line in the section file and the line in `chapter37.md`.

## 2. The points to decide

**37.5.** (37.245), (37.246) and both limits (37.247), (37.248) are correct. 64/27 follows from (37.253), (37.254) as a factor in $D$ and in the mean square (1.54 in the displacement). The friction from collisions, (37.255), (37.256), the factors 2 and 128/27, and the modern drag $\tfrac{4\pi}{3}a^2nm\bar cV$ are correct under the stated premises. One wording item (B1).

**37.6.** (37.301) to (37.307), the power $a^{-3}$, $\delta N/N=-3\,\delta a/a$, the fits ($71.2\pm2.0$; $61.4\pm1.8$; $67.3\pm2.6$; 71.0 from the end planes; 72.84 and 1.32 percent), and the series mean 69.4 recompute. Items A1, A2, B2.

**37.7.** (37.361) to (37.368), the ring law and the counterexample hold. The table recomputes as the text says (six rows within 2 percent, two not). Relative standard deviation $1/\sqrt n$, 81° with 0,011, the ring values and 70,5 as one series without a stated uncertainty are correct. Items A3, B3 to B5.

**37.8.** (37.421) to (37.438) hold: Poisson law, solid angle, correction for lost particles, chance 0.0096 (0.009624), charge, $e/m$, life of radium (37.435). One optional item (B6).

**37.9.** (37.481) to (37.497) hold, with the surface integral, the mean stress and the factor 5/2. The premise of dilution is stated. Bancelin's fits recompute: 2.67 through the origin; $A=0.010156$, $B=0.02744$, $\kappa=2.70$; largest distances 1.5, 4.4, 37. Item B7.

**37.10.** (37.541) to (37.544) and the straight line hold. My fit of the 25 drops of Table XIV gives $e=4.893\cdot10^{-10}$, $A=0.837$, standard errors 0.16 and 2.3 percent, as printed in the text. Problem 37.10 recomputes (4.906 and 0.794; 4.926 and 0.765; 0.75 percent). "No input of part 6 enters every value" holds. The table: $eN_A$ for each row with both entries is 2.896 (Planck), 2.902 (Rutherford and Geiger), 2.898 (memoir), 2.895 (Millikan), 2.869 and 2.890 (22 May, where 4,2 has two figures), in units of $10^{14}$ esu (the rows of Planck, June 1908, September 1909 heights, April 1911 and 22 May 1911), against $\mathsf F=2.89\cdot10^{14}$. The Boltwood exponent is already reported in the text. Item A4.

**Captions and names.** The captions of Figs. 37.21 to 37.54 show no number that disagrees with its section (the plot images were not opened). A search of §§37.5 to 37.10 for "%" and "per cent" finds one hit, inside an English quotation (`chapter37.md:1982`).

**Symbol tables.** A mechanical comparison of the letters in the formulas of each section, problem and solution with the section row and the chapter-head table finds no missing letter in the sections. Solution 37.10 has $q$ and $y$, which it defines in place but which the row "Problems" does not list (B7).

## 3. Blocking items

### A1. The molecular weight 3·10⁹ is half of what the note's own data give
`ep376.md:55`; `chapter37.md:1416`.
*C.r.* 146 p. 970 prints "environ à 3 milliards (3,3.10⁹)". The note's mass $9.80\cdot10^{-15}$ g times its $6.7\cdot10^{23}$ is $6.6\cdot10^{9}$, two times the printed figure. The printed figure equals the mass of the grain divided by the mass of one hydrogen molecule. The text gives only the printed figure, against rule 9.
Replace "The grains acted as visible molecules of a perfect gas with a molecular weight of about $3\cdot10^9$." with:

> The grains acted as visible molecules of a perfect gas with a molecular weight of about $3\cdot10^9$ (printed also as $3{,}3\cdot10^9$). The note's mass of $9{,}80\cdot10^{-15}$ g times its number $N$ gives $6{,}6\cdot10^9$, twice the printed figure. The printed figure equals the mass of the grain divided by the mass of one hydrogen molecule; the page does not say which standard it uses.

### A2. The "200 000 tonnes" are not the gram-molecule of the largest grains
`ep376.md:210`; `chapter37.md:1581`.
The memoir p. 62 prints "200 000 tonnes" for "les plus gros des grains" (p. 61) and gives no radius there. With $7.05\cdot10^{23}$: mastic, $a=0.52$ µm, density 1.063, gives $4.4\cdot10^{5}$ t; gamboge, $a=0.45$ µm, density 1.207, gives $3.2\cdot10^{5}$ t. Half of the mastic figure is 220 000 t, the same halving as in A1. *C.r.* 147 p. 532 prints "environ 300 000 t (H² = 2g)" for the third emulsion, without a halving. The page does not decide which grains or which standard the memoir used. The text states the figure as a fact, against rule 9.
Replace the sentence "The largest grains behave like molecules ... below a thousand-millionth of an atmosphere.[^376-35]" with:

> The memoir says that the largest grains behave like molecules of a perfect gas whose gram-molecule would weigh 200 000 tonnes; the page gives no radius there. By this book's computation, with $N_A=7{,}05\cdot10^{23}$, a gram-molecule of the mastic grains of radius 0,52 µm would weigh about 440 000 tonnes, and one of the gamboge grains of radius 0,45 µm about 320 000 tonnes; the page does not say how 200 000 was found. The emulsions of these measurements contained at most a thousandth of resin, and their osmotic pressure stayed below a thousand-millionth of an atmosphere.[^376-35]

### A3. The data of the inference 71,5 omit two of the four gamboge series
`ep377.md:149`; `chapter37.md:1733`.
The number is $(70+73)/2$. The 70 is the mean of four gamboge series (80, 73, 68, 56; memoir pp. 77 and 78). The data line lists only the two series of 50 grains. The memoir p. 80 counts "les mesures déjà faites avec la gomme-gutte" in the 3000. A reader cannot get 70 from the listed data.
Replace item 2 with:

> 2. The data: the four gamboge series of part 5 (the preliminary readings on grains of radius 0,45 and 0,50 µm; the two series of 50 grains of radius 0,212 µm, with viscosity 0,011 and 0,012; the sugared series) and the mastic series with radius 0,52 µm; about 3000 displacements in all, by Perrin's count.[^377-28]

### A4. "It cannot find an error that all three carry" is false
`ep3710.md:124`; `chapter37.md:2551`.
(1) The three results do not share "one way of preparing and measuring grains": the rotation spheres were grown from an alcoholic solution and followed in urea solution (§37.7 part 9). (2) A shared radius error enters the heights as $a^{-3}$ and the displacements as $a^{-1}$, so their agreement does limit it; §37.7 says this at `ep377.md:94`. Also, "The radius came from Stokes's law in the values of 1908" is shown only for May 1908: the note of 5 October 1908 (p. 595) gives 0,212 µm with no method, and by 7 September a count had given 21 against 21,1 (p. 476).
Replace the paragraph with:

> *A radius and a law of friction.* The values of §37.6 and §37.7 rest on grains. The law of heights (37.304) contains the cube of the radius, so that by (37.306) an error of 1 percent in the radius is an error of 3 percent in $N_A$. The radius came from Stokes's law in the value of May 1908; the memoir rests it on a count of grains, which agrees with that law. The displacements, (37.364), use Stokes's friction $6\pi\eta a$, and there $N_A$ is proportional to $a^{-1}\eta^{-1}$. The rotation, (37.368), uses the friction of a turning sphere, on larger spheres made in another way, and $N_A$ is proportional to $a^{-3}\eta^{-1}$. So the displacements and the rotation share one hydrodynamics, which the law of heights does not use, and the heights and the gamboge displacements share the grains and the radius of 0,212 µm. An error of that radius enters the heights with the power $-3$ and the displacements with the power $-1$, so that their agreement limits it, provided that the viscosity and the temperature are right. An error that changes all three results in the same ratio cannot be found by comparing them.[^3710-15]

## 4. Non-blocking items

### B1. (37.197) does not give $6kTt/S$ "exactly"
`ep375.md:159`; `chapter37.md:1268`. In three dimensions (37.197) is $(6kT/S)\,[t-\tau(1-e^{-t/\tau})]$. It differs from $6kTt/S$ by the constant $6kT\tau/S$. Replace "and (37.197) gives $6kTt/S$ exactly when $t\gg\tau$." with "and (37.197), taken for three directions, tends to $6kTt/S$ in the sense that the ratio tends to 1 for $t\gg\tau$."

### B2. Two of the "three printed values of k" are not in the text
`ep376.md:146`; `chapter37.md:1512`. *C.r.* 147 p. 532 prints 40,4·10⁻¹⁵ and 44·10⁻¹⁵. The reader cannot recompute 6.03 and 5.54. (p. 531 names 22° for the expected $k$; at 22 °C the three values give 5.77, 6.07 and 5.57, so the remark on the third holds.) Replace "A second emulsion, with grains about 8 times heavier, gave $6{,}0\cdot10^{23}$; a third, with grains about 27 times heavier than the first, gave $5{,}4\cdot10^{23}$." with "A second emulsion, with grains about 8 times heavier, gave $k=40{,}4\cdot10^{-15}$ and $6{,}0\cdot10^{23}$; a third, with grains about 27 times heavier than the first, gave $k=44\cdot10^{-15}$ and $5{,}4\cdot10^{23}$."

### B3. Agreement limits the radius error only if viscosity and temperature are right
`ep377.md:94`; `chapter37.md:1678`. The displacement value contains $\eta$; the height value does not. A wrong viscosity can offset a wrong radius. Replace "provided that both laws hold." with "provided that both laws hold and that the viscosity and the temperature are right."

### B4. The 1.8 percent is a lower bound
`ep377.md:151`; `chapter37.md:1735`. $1/\sqrt{3000}$ needs 3000 independent displacements in a plane. The entries at 60, 90 and 120 s reuse the pointings of the 30 s entries. Replace "This book's sampling estimate for 3000 independent segments is 1.8 percent, which leaves out" with "This book's sampling estimate for 3000 independent segments in a plane is 1.8 percent. Longer intervals reuse the same pointings, so the sampling error is larger than this. The estimate also leaves out".

### B5. In water, $m/\Gamma$ is not the first time at which the model fails
`ep377.md:169`; `chapter37.md:1758`; also Solution 37.7(b), `chapter37.md:2805`. The liquid round the grain takes up its motion in about $a^2\rho_l/\eta=2.7\cdot10^{-7}$ s, 4 times $m/\Gamma$. §37.4 names this delay. Replace "Below that time the grain keeps its velocity, and the path has a direction." with "In water the model fails earlier: the liquid round the grain needs about $a^2\rho_l/\eta\approx3\cdot10^{-7}$ s to take up its motion (§37.4). At times short enough the grain keeps its velocity, and the path has a direction." In Solution 37.7(b), add after "Below it the grain moves with nearly constant velocity.": "In water the premise already fails near $3\cdot10^{-7}$ s, where the delay of the liquid begins to count, so $2\cdot10^4$ is a figure of the model only."

### B6. Optional: electrolysis enters one ground of the factor 2
`ep378.md:258`; `chapter37.md:2152`. (37.437) uses $Pe$. Replace "Rutherford and Geiger got $e$ without the charge of a gram-ion, from counted particles and a measured charge, with the factor 2; only their $N_A$ uses electrolysis." with "Rutherford and Geiger got $e$ from counted particles and a measured charge, with the factor 2, without the charge of a gram-ion. That charge enters their $N_A$, and also one ground for the factor 2, (37.437)."

### B7. Small gaps in premise and symbol list
- `ep379.md:183`; `chapter37.md:2356`. "The mean strain has no correction" holds for a flat cylinder whose axis is a principal axis of the strain. For an oblique axis the faces give a correction to the shear part. Replace "For a very flat cylinder, in the limit" with "For a very flat cylinder with its axis along a principal axis of the strain, in the limit".
- `chapter37.md:2751`, row "Problems". Add: "in Solution 37.9 $r$, $A$, $B$ (relative rise of viscosity; value at zero and slope of the fitted line, both in poise); in Solution 37.10 $x$, $y$, $q$."
