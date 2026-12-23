# Chapter 26, rewrite of 2026-12-23, part B: plan of sections 26.5 to 26.8

This part is a plan. It contains no text for the reader. Part A (sections 26.1 to 26.4) is in `CH26-REWRITE-A.md`.
The form of a section, the three layers and the rule for a measured result are those of `CH27-PLAN.md`, "Rewrite of 2026-12-22".

Numbers with a source page were read on the page image, with these exceptions. "Text layer" marks a number from machine text. C80 and Horstmann p. 199 were read on images by the source agent (`late-science.md`), not by this planner. The writer opens each page again before a quotation or a number goes into the text.
T73 is the source that part A calls TH. The titles of the four sections stay as they are in `ch26/chapter26.md`.
Every number that is marked "this book" was computed again on 2026-12-23. The reduced quantities are $T_r=T/T_c$, $p_r=p/p_c$, $v_r=v/v_c$.

## B1. Page rules and links

Cache = `~/AppData/Local/Temp/claude/s/ch26/`.

| Source | File in the cache | Printed page to PDF page or image | Link for notes |
|---|---|---|---|
| Van der Waals, thesis, Leiden 1873 (**T73**) | `equation/leiden.pdf` | printed + 12; Voorrede V–VI = 9–10; plate = 149 | the Leiden link of the present notes to 26.4 and 26.5 |
| The same, copy of ETH | not needed | printed + 13; plate = 150 | the e-rara link of the present notes |
| Maxwell, review, *Nature* 10 (15 Oct 1874), 477–480 (**M74**) | `equation/m477.jpg` to `m480.jpg` | one image per page | https://archive.org/details/paper-doi-10_1038_010477a0 |
| Maxwell, lecture of 18 Feb 1875, *Nature* 11 (4 March 1875), 357–359 (**M75**) | `coexistence/max1.pdf`, `max1_01.jpg` to `_03.jpg` | printed − 356 | link of the present note to 26.7 |
| The same, second part (11 March), 374–377 | `coexistence/max2.pdf` | printed − 373 | same |
| Maxwell to Andrews, November 1874 | `coexistence/memo63.jpg`, `memo64.jpg` | Memoir pp. liv–lv | https://archive.org/details/cu31924012212019/page/n63/mode/1up |
| Andrews, *Scientific Papers* (1889), No. XLVII (*Proc. R. Soc.* 23, 1875, 514) and No. L (*Phil. Trans.* 1886) (**A75**, **A86**) | `coexistence/andrews-sp385.jpg`, `sp392`, `sp465`, `sp467`, `sp468`, `sp469`, `sp471`; text layer `amemoir_djvu.txt` | image nN: N = page + 85 | https://archive.org/details/cu31924012212019/page/n470/mode/1up (p. 385) |
| Clausius, *Ann. Phys. Chem.* N.F. 9 (1880), 337–357 (**C80**) | see `.ignore/step6/ch26/late-science.md` | image nN: N = page − 337 to p. 349; N = page − 335 from p. 355 | https://archive.org/details/sim_annalen-der-physik_1880_9_3 |
| Horstmann, *Annalen* 170 (1873), 192–210 | `mendeleev/horst*.jpg`, `h*.jpg` | the numbers of these files are leaves, and are not printed pages. `hx608.jpg` is p. 191, the end of another paper | https://archive.org/details/justusliebigsan01unkngoog/page/n615/mode/1up (p. 199) |
| Mendeleev 1875, §20, equation and table | `mendeleev/const21.jpg` | reproduction, p. 22 | link of the present note 266-5 |
| Mendeleev, *Nature* 15 (1877), 455–457, 498–500 | `mendeleev/m1877.pdf` (1–3), `m1877_ii.pdf` (14–16), `eq499.jpg` | 455 = 1; 498 = 14 | links of the present note 266-6 |
| Van der Waals, Nobel lecture, 12 Dec 1910, English edition (**N10**) | `lives/nobel-waals.pdf` | printed − 253 | link of the present note to 26.8 |
| Kamerlingh Onnes, Communication 108, *Proc. KNAW* 11 (1908), 168–185 (**O08**) | `lives/onnes108.pdf` | printed + 24 for 168–184; 185 = 215; Plate I = 209 | https://upload.wikimedia.org/wikipedia/commons/e/ec/Proceedings_of_the_section_of_sciences_%28IA_proceedingsofsec111koni%29.pdf#page=192 |
| Van der Waals 1880, Academy paper | not in the cache; the site answered 403 to an automated request | printed + 7 = PDF | link of the present note 268-1. Do not request it again by another way |

Files `equation/m47x.jpg` have full text in good quality. T73 and O08 need the image for each number: the machine text of T73 has wrong digits, and O08 has no text layer.

## B2. Section 26.5. The equation meets the measurements: constants, critical point, liquid and gas

One question for the start: *Two constants are fixed on a gas between one and a few atmospheres. What do they say about the same substance at the point where gas and liquid are one?*
Dated act: the thesis of 1873 as printed (title page 14 June 1873), plate with figures 6, 7 and 8, and p. 86, where 32°.5 stands next to the measured 30°.9. The day of the defense belongs to 26.4; do not tell it twice. Keep the present Situation (two pressure records, three drawings).
Quotation of three lines or more: T73 p. 92, §60, on the name "permanent gas" ("Boven de kritische temperatuur verdient de stof met recht den naam van permanent gas ..."), or p. 80 on the third volume ("Die uitkomst, dat er bij gegeven temperatuur 3 volumes mogelijk zouden zijn, klinkt zeker vreemd ...").

**1. Keep.**
The cubic (26.241), the comparison with a triple root (26.242), the frozen (26.243), the ratio 3/8, the function of the turning points, the printed equation of p. 76, the method of p. 76 for $b$ from each measurement, the table of $b$, and the comparison 32.44 °C and 61.19 atm against 30.9 °C and 70 or 73 atm. The numbers of the reviews: turning maxima 43.473 atm at 0 °C and 33.564 atm at −25.5 °C with $\alpha=1/273$; the example of p. 78: $92.021413-46.106853=45.914560$ atm.

**2. Gap list.**
1. *Number of roots.* The text treats the triple root. It does not prove how many volumes exist for each pair $(T,p)$ with $T>0$, $p>0$, and it does not prove that every real root is larger than $b$. Theorem 26.5-A does this.
2. *A triple root is not yet a critical point.* (26.242) gives the pair $(T,p)$ with a triple root. The text must also prove that this temperature separates isotherms with turning points from monotonic isotherms. The hump of $C(v)=2a(v-b)^2/v^3$ proves it (Theorem 26.5-B). Show that (26.242) and (26.243) are the same condition: a triple root $v_c$ of $P(v)-p$ is the same as $P'=P''=0$, because $P(v)-p$ is the cubic multiplied by $p/[v^2(v-b)]$, which is not zero there.
3. *Negative pressures.* The loop reaches negative pressure for $T_r<27/32$. Van der Waals has this result (§52 and §57). The text leaves it out, and 26.7 needs it for the lower limit of the coexistence pressure.
4. *The critical ratio.* 3/8 comes from the equation. The measured ratio is a measurement with its own premises (mass, volume, air in the gas). Give both and keep them apart.
5. *Where $a$ and $b$ come from.* The text starts at p. 76. The three independent fits of pp. 57–74 are the evidence, and they are missing.
6. *Order of the sensitivity.* An error of $a/b$ is multiplied in $t_c$. The thesis says "nagenoeg 100 maal" (p. 86). Derive: $\Delta t=\dfrac{8}{27\alpha(1+a)(1-b)}\Delta(a/b)\approx80\,\Delta(a/b)$, and $\Delta t\approx305\,\Delta(a/b)/(a/b)$ in degrees.
7. *Approximate forms.* $(3/8)(1+\alpha t)=pv$ on p. 87 drops $(1+a)(1-b)$. The exact form is on the same page. Do not write one for the other.
8. *Joule–Thomson.* The present (26.424) is in 26.8 without van der Waals's own derivation of 1873. The formula of §71 belongs here. 26.8 then uses it.
9. *Local behavior.* No statement of the expansion near the critical point. The exponents must be labeled as properties of this equation, found with later words ("exponent").

**3. History left out (all on page images).**
- P. 57: $a$ does not depend on $t$, "Ten minste zoo we die attractie niet de vreemde eigenschap willen toekennen, om een temperatuursfunctie te zijn". For $b$ he is not certain.
- P. 58, equations (A), (B): at fixed volume the pressure is linear in $t$, with $\alpha_p=\{1+a/(p_0v^2)\}\alpha$. Two predictions follow: the coefficient does not depend on temperature, and it grows with density.
- Pp. 58–63: sulfur dioxide contradicts the first prediction. He explains it by gas on the walls or joined molecules at low temperature, and tests that with a table (p. 62, second series): 137.30 calculated against 137.24 measured, 228.31 against 228.16, 320.67 against 320.68. P. 59: "Ik kan niet ontkennen, dat dit gedrag van zwaveligzuur mij in den beginne met eenige bekommering vervulde."
- P. 63: hydrogen shows no change of $\alpha_p$ between 1 and 4 atm (Regnault), so $a$ is not noticeable, and $\alpha=0.00366$ from hydrogen.
- Carbon dioxide from the pressure coefficient: $a=0.0115$ (unit 1 m of mercury), pp. 63–65, text layer for the single values 0.0099/0.0125, 0.0103, 0.013, 0.015. Air: $a=0.0037$ (p. 66).
- Pp. 66–70, compression. Air $a-b\approx0.0011$, so $b=0.0026$. Hydrogen $b=0.00065$, extremes 0.0005 and 0.0008, mean 0.00069 (p. 68). Carbon dioxide $a-b=0.0085$, so $b=0.003$ and the printed equation has 1.00846 (p. 69).
- P. 70, the test on Regnault's ninth series: pressures 8.509, 15.694, 20.905 m; ratios 1.0844 against 1.0845 measured, and 1.1673 against 1.1694 and 1.1666 measured. Nine series give $a$ from 0.0107 to 0.0127; without the first the mean is 0.0114.
- P. 69: hydrogen as "gaz plus que parfait", and his criticism of the "ideal gas" as a substance without volume.
- Pp. 75–76: change of unit from 1 m of mercury to 1 atm (factor 0.76), so $0.0115\times0.76=0.00874$ and $0.003\times0.76=0.0023$ (0.00228).
- P. 78: $b$ is constant for volumes above 0.0046, $=2b$; below that it depends on the volume and, as far as he can see, not on the temperature.
- §52, pp. 80–83: three volumes; the third belongs to $dp/dv>0$ and is unstable ("labiel evenwicht"); he claims the theoretical proof as his and gives the conjecture to James Thomson ("den gelukkigen inval"); he calls Maxwell's straight line in the book on heat "minder gelukkig". Liquid below its vapor pressure: Donny's experiments. Supersaturated vapor and drops: W. Thomson.
- §53, p. 84: triple root, and the sentence that no pressure makes the substance liquid above this temperature.
- §55, p. 87: a test that contains neither $a$ nor $b$. The measured volume 0.0066 gives 63.3 atm in the short form and 63.5 in the exact form.
- §56, pp. 87–89: Cagniard de la Tour's ether and carbon disulfide of 1822 used as a test after 51 years.
- §57, p. 89: highest temperature at which a liquid can exist at pressure zero, $1+\alpha t_2=\frac{27}{32}(1+\alpha t_1)$.
- §§58–59, pp. 89–92: Cailletet's minimum of $pv$ for air (between 60 and 80 atm) from the equation: 72 atm. Hydrogen up to 605 atm with $b=0.00047$, 0.00045, 0.00053.
- §60, p. 92: critical temperature of air about −158°, critical pressure "14,5 atmosfeer"; hydrogen "niet veel van −273° verwijderd". This is the first link to 26.8.
- §§70–72, pp. 107–113: cooling in the porous plug, "Zoover mij bekend is, is deze vergelijking hier voor het eerst theoretisch afgeleid." Air at 17°: 0.265 per atmosphere against seven values of Joule and Thomson 0.2502, 0.2637, 0.2429, 0.2881, 0.2606, 0.2531, 0.2565; at 90° 0.18 against 0.206. Carbon dioxide 0.8 against 1.15 at 18°, and 0.62 against 0.703 at 91.5°. He gives no sufficient reason for the large deviation.
- N10 pp. 256–258: he never expected numerical agreement with constant $b$; the constant $b$ at the critical volume "was a mistake"; the critical volume is about $2.2\,b_g$; the ratio of Sydney Young is 1/3.77; with $v_k=(3/\sqrt2)b_g$ the formulas for $T_k$ and $p_k$ stay.

**4. Outline.** Situation (two pressure records; three drawings; the two numbers of p. 86; the question).

- *#### 1. Three volumes or one.* The equation of 26.4 as a cubic (26.241). Van der Waals's words on the third volume. Comparison with $(v-v_c)^3$ (26.242). The two conditions (26.243). Values (26.244).
- *#### 2. How many volumes exist at each temperature and pressure.*
  **Theorem 26.5-A.** Let $a,b,R>0$, $T>0$, $p>0$. Every real root of (26.241) satisfies $v>b$. There are one, two or three different real roots.
  Proof. The equation is $(p+a/v^2)(v-b)=RT$ for $v\ne0$, and $v=0$ gives $-ab/p\neq0$. For real $v\ne0$ the first factor is positive and the right side is positive, so $v-b>0$. A cubic with real coefficients has at least one real root. ∎
  **Theorem 26.5-B.** Put $C(v)=2a(v-b)^2/v^3$ on $v>b$. It increases from 0 to $8a/(27b)$ on $(b,3b)$ and decreases to 0 on $(3b,\infty)$. With $T_c=8a/(27Rb)$: (i) for $T>T_c$ the isotherm decreases strictly, and there is one volume for each $p>0$; (ii) for $T=T_c$ it decreases strictly, with $P'=0$ only at $3b$; (iii) for $0<T<T_c$ there are two turning volumes $v_1<3b<v_2$, with $P'<0$ outside $[v_1,v_2]$ and $P'>0$ inside. With $p_1=P(v_1)<p_2=P(v_2)$ there are three different volumes for $\max(p_1,0)<p<p_2$, one for other positive $p$ except $p_1,p_2$, and two (one double) at $p=p_2$ and at $p=p_1$ if $p_1>0$.
  Proof skeleton. $P'(v)=[C(v)-RT]/(v-b)^2$. $C'=2a(v-b)(3b-v)/v^4$. Then count on the three monotonic pieces with the limits $P\to+\infty$ at $b$ and $P\to0^+$ at infinity (intermediate value theorem). $p_2>0$ because $P$ falls to 0 from $p_2$ on $(v_2,\infty)$. ∎
  Then the same result by the discriminant (26.247), with the words "negative: one real root; positive: three different real roots".
- *#### 3. The border of the unstable volumes and the liquid below zero pressure.* Border curve with parameter $v$: $RT=2a(v-b)^2/v^3$, $p=a(v-2b)/v^3$. The lower branch crosses $p=0$ at $v=2b$, $T=\frac{27}{32}T_c$. This is his §57 and gives his number −16° for carbon dioxide (this book: −15.3°). Connect with $v=2b=0.0046$, the volume below which $b$ is not constant. The word "spinodal" is later.
- *#### 4. Two numbers from Regnault's gas.* Measurement equation: $\alpha_p=\alpha[1+a/(p_0v^2)]$. The three fits. The contradiction of sulfur dioxide and his answer to it. The ninth series. Uncertainty: the nine values of $a$. Statement of inference: the fits test a two-parameter form on a gas below 27 atm.
- *#### 5. The same numbers in Andrews's tubes.* Change of units; (26.245) of p. 76; $b$ from each measurement; the table in two narrow parts; the example at 13.2°.
- *#### 6. The critical point: what agrees and what does not.* 32.5 against 30.9. 61 against 70 atm and his explanation by air: $C/(v-b)-70=191$ atm, so $a=191\times0.0066^2=0.0083$. Sensitivity. The test without constants of §55. The ratio 3/8 against the measured value. The later correction by N10 with formula (C), derived here as this book's step.
- *#### 7. The minimum of $pv$, and gases that nobody had liquefied.*
  **Theorem 26.5-C (one curve for the minimum of $pv$).** For $T\geq T_c$ the product $pv$ on the isotherm, as a function of $p>0$, has a minimum at $p>0$ exactly if $RT<a/b$, that is $T<\frac{27}{8}T_c$. It lies at $\big(\frac{v-b}{v}\big)^2=\frac{bRT}{a}$. The curve of the minima is $T_r=\frac{27}{8}(1-x)^2$, $p_r=27x(1-2x)$ with $x=b/v$. It ends at $x=0$ and at $x=\frac12$, $T_r=\frac{27}{32}$, $p=0$. Its highest pressure is $p_r=\frac{27}{8}$ at $x=\frac14$, $T_r=\frac{243}{128}$.
  Proof skeleton. $pv=RTv/(v-b)-a/v$. $d(pv)/dv=a/v^2-bRT/(v-b)^2$ has the sign of $(1-x)^2-bRT/a$, which changes once, from negative to positive, as $v$ grows. For $T\ge T_c$, $v$ is a strictly decreasing function of $p$. On the curve $P'=-\frac{RT}{(v-b)^2}(1-2x)$, so the local stability holds exactly for $v>2b$. ∎ For $\frac{27}{32}T_c<T<T_c$ say only that the minimum on the liquid side exists as a local minimum of the homogeneous branch.
  Then his numbers for air and hydrogen, and §60 on air and hydrogen.
- *#### 8. Cooling without external work.* His derivation in three lines: energy $c_v(t_1-t)$, internal work $a(1/v_1-1/v)$, external work $p_1v_1-pv$. Gap in one sentence: he keeps the first power of the density and treats $c$ as constant. Exact modern form (26.259), derived from constant enthalpy with the steady-flow balance: heat, kinetic energy and height differences are neglected; the thermostatic relation for $(\partial h/\partial p)_T$ is that of chapter 25.
  **Theorem 26.5-D (sign).** In the stable states of the model, cooling occurs exactly if $RT<\frac{2a}{b}(1-\frac bv)^2$. The border curve is $T_r=\frac{27}{4}(1-x)^2$, $p_r=27x(2-3x)$, $0<x<\frac23$. Its highest pressure is $p_r=9$ at $T_r=3$. At vanishing density the border is $\frac{27}{4}T_c=2T_B$.
  Proof skeleton. The denominator is $-\frac{(v-b)^2}{RT}P'(v)>0$ in a locally stable state, so the numerator decides. On the border curve the denominator equals $1-x>0$. ∎ The part of the border curve below the coexistence curve is not a stable liquid: it meets the coexistence curve at $T_r=0.77870$, $p_r=0.33799$ (this book).
- *One paragraph after 8: the molecular pressure in atmospheres.* T73 chapter IX, pp. 94–99 (pp. 96, 98, 99 on images). $K=a/v^2$: carbon dioxide 2180 atm at 1/500 of the normal volume and about 180 at the critical volume (this book: 2185, 184); ether at 0° 1310; alcohol 2330, or 2050 from the data of Cagniard de la Tour. Approximate formula (3), $K^2=C_0(1+\alpha t)/(v\beta)$ with the compressibility $\beta$. State its premises: $p\ll K$, and both $dK/dv$ and $db/dv$ dropped; he says himself that this is a double error. It gives ether 1400, alcohol 2070 at 13°.1, water 5000, mercury 22,500 atm. Recomputed: ether 1416; alcohol 2121 with the factor $1+\alpha t$, 2072 without it, so the print has omitted the factor. He says the agreement "kan een toevallige zijn". For the model itself, $K=3p_c$ at the critical volume. The meaning of $K$ and $H$ and the table $H/K$ stay in 26.4. Tag (26.266).
- *One paragraph after 8: which temperature?* T73 §76, pp. 117–118 (text layer): he shows that his temperature, the mean kinetic energy read from a gas thermometer of constant volume, agrees with the absolute temperature of W. Thomson (*Phil. Trans.* 1854, p. 351). Complete form (this book): let $\theta=1+\alpha t$, $p+a/v^2=C\theta/(v-b)$ and $(\partial u/\partial v)_\theta=a/v^2$ (his premise on internal work). Since $du$ is exact and $a/v^2$ does not contain $\theta$, $c_v$ depends on $\theta$ only. So $\delta Q=c_v(\theta)\,d\theta+\frac{C\theta}{v-b}dv$ and $\delta Q/\theta$ is exact. If $f(\theta)\,\delta Q$ is exact, then $\frac{d}{d\theta}[\theta f(\theta)]=0$, so $f=\text{const}/\theta$: the temperature of the second law is proportional to $\theta$. ∎ Tag (26.265). Without the premise on the internal work the result does not follow.
- *#### 9. Close to the critical point (later words, the same equation).* Expansion (26.261). Three consequences with proofs: the border of instability $\varphi=\pm\frac{2}{\sqrt3}\sqrt{-\tau}+O(\tau)$; the critical isotherm $p_r-1=-\frac32\varphi^3+O(\varphi^4)$; at $v=v_c$, $-(\partial p_r/\partial v_r)=6\tau$, so the compressibility grows as $1/(6\tau)$. The coexistence volumes wait for 26.7. Statement: the exponents follow from an analytic pressure with $\partial^3p/\partial v^3<0$, not from molecules. Measured exponents of real fluids are different; give a number only with an opened source.

Consequence: the open point of p. 121. The equation does not say where the horizontal line lies. This is the join to 26.7.

**5. Equations in reading order and checks.** Bold = frozen.

| Tag | Content | The script must check |
|---|---|---|
| 26.241 | cubic | roots at $T_r=0.9$ |
| 26.242 | comparison of coefficients: $3v_c=b+RT_c/p_c$, $3v_c^2=a/p_c$, $v_c^3=ab/p_c$ | solution |
| **26.243** | $-\frac{C}{(v-b)^2}+\frac{2a}{v^3}=0$, $\frac{2C}{(v-b)^3}-\frac{6a}{v^4}=0$, with $C=RT$ | unchanged; the letter $C$ is explained before it |
| 26.244 | $v_c=3b$, $RT_c=8a/27b$, $p_c=a/27b^2$, ratio 3/8 | exact fractions |
| 26.245 | $C(v)=2a(v-b)^2/v^3$ and its derivative | maximum at $3b$, $C''(3b)<0$; $P'''(3b)=-a/(81b^5)$ |
| 26.246 | $P'(v)=[C(v)-RT]/(v-b)^2$ and the count | count by a grid of $(T_r,p_r)$ |
| 26.247 | $\Delta=-12\,[p^3+(54+24T)p^2+(729-1080T+192T^2)p+T^2(512T-432)]$, reduced units, for $3pv^3-(p+8T)v^2+9v-3$ | sign against the count; zero at $(1,1)$; at $p=0$ zero at $T=27/32$ |
| 26.248 | $T_r=\frac{(3v_r-1)^2}{4v_r^3}$, $p_r=\frac{3v_r-2}{v_r^3}$ | $T_r=0.9$: 0.71859719, 0.41984347 and 1.52850496, 0.72401320 |
| 26.249 | $1+\alpha t_2=\frac{27}{32}(1+\alpha t_1)$ | −15.3°; water 412° gives **305°**, print 325 |
| 26.250 | $\alpha_p=\alpha\{1+a/(p_0v^2)\}$ | from the equation; ninth series with $a=0.0115$, $b=0.003$ and 3.3° (find the page of this temperature before use): 8.509, 15.695, 20.906 m; second ratio 1.1682 from the printed 2.87, print 1.1673 (a volume ratio of 2.868 gives it) |
| 26.251 | printed equation of p. 76 (now 26.245) | $1.00874\times0.9977=1.006420$ |
| 26.252 | $b=v-\dfrac{C}{p+a/v^2}$ (now 26.246) | two rows of the table |
| 26.253 | $t_c$ (now 26.247) and the sensitivity | 32.44 with $1/273$; 32.36 with 0.00367; 61.19 atm |
| 26.254 | $\frac38(1+\alpha t)=\dfrac{pv}{(1+3pv^2)(1-v/3)}$ | left side 0.4174–0.4175; 63.25 atm; exact form **63.6**, print 63.5 |
| 26.255 | $\frac{v}{v-b}(1-b')+\frac12\frac{v\,b''}{1-b'}=\frac32$ (N10, C) | from (26.243) with $b(v)$: ratio of the two conditions |
| 26.256 | minimum of $pv$ | air, 15°: $v/b=7.21$, $v=0.01425$, 72.2 atm; $pv$ returns to its limit at $v/b=3.87$, 138 atm, print 3.85 and 140 |
| 26.257 | curve of the minima | end points, maximum 27/8 |
| 26.258 | $t_1-t=0.265\,(p_1-p)$ and his general form | 0.263 at 17°; 0.179 at 90°; carbon dioxide 0.806 at 18°, 0.617 at 91.5° |
| 26.259 | $c_p\big(\frac{\partial T}{\partial p}\big)_h=\dfrac{\frac{2a}{RT}(1-\frac bv)^2-b}{1-\frac{2a(v-b)^2}{RTv^3}}$ | numerical derivative at constant enthalpy |
| 26.260 | border curve of the cooling | maximum 9 at 3; intersection with 26.7 |
| 26.266 | $K=a/v^2$ and $K^2=C_0(1+\alpha t)/(v\beta)$ | 2185, 184, 1416, 2121, 2072 atm; $K=3p_c$ at $v=3b$ |
| 26.265 | $\delta Q=c_v\,d\theta+C\theta\,dv/(v-b)$ | mixed derivatives of $\delta Q/\theta$ |
| 26.261 | $p_r=1+4\tau-6\tau\varphi+9\tau\varphi^2-\frac32\varphi^3+\cdots$, $v_r=1+\varphi$, $T_r=1+\tau$ | series by computer algebra |
| 26.262–264 | the three consequences | ratio to 1 at $\tau=\pm10^{-4}$ |

Script `code/ch26/ep265_critical.py` (keep the name).

**6. Pages to open and source work.** T73 pp. 57–99, 107–113 and 117–118 are in the cache. The writer opens the image of each quoted page; pp. 63–66 and 71–75 were read here only in the text layer.
NEEDED: none that is not in the cache. GOOD TO HAVE: Regnault, *Mémoires* 21 and 26, for the ninth series and the values of $\alpha_p$; Cailletet, *Les Mondes* 1870, p. 236; Joule and Thomson's seven values; Sydney Young's paper with 1/3.77; one opened source for a measured exponent.

**7. Expected length: 8,000 words.**

## B3. Section 26.6. One constant for all gases, and Maxwell's objection to the corrected volume

One question for the start: *The equation of a gas contains the pressure on the wall, the volume of the vessel and one constant. Which of the three may a theory change?*
Dated acts: Belfast, 19 to 26 August 1874, the meeting of the British Association; 15 October 1874, Maxwell's review. The Situation keeps the letters of Andrews (5 February, 15 and 16 April 1874).
Quotation of three lines or more: M74 p. 480, from "But though this agreement would be strong evidence in favour of the accuracy of an empirical formula" to "must be subjected to a much more severe criticism." The next two paragraphs of the page are the argument ("Neither of these quantities is subject to correction.").

**1. Keep.** The letters. $V_i/V_j=(M_i/A_i)/(M_j/A_j)$ (26.301). $APV=KM(C+T)$ with the conversion to 8.266 (26.302, 26.303). The row of hydrogen with its rounding interval 16097.13 to 16097.91 (26.304, 26.305) and the statement that the unit reconstruction is conditional (now replace it: A74 prints milligrams, meters of mercury and liters for the same formula; what stays an inference is that the book of 1875 uses the same units). $apv=845(273+t)m$ with 8.287 (26.306, 26.307). Horstmann's $up=RT$. The Clausius form (26.308), the logarithm (26.309), the two expansions (26.310, 26.311). The letter of November 1874 with Dalton's law of evaporation and the clay model.

**2. Gap list.**
1. *The constant.* Two laws are used at the same time: the dilute gas law for each gas, and Avogadro's statement. The text must state both, and prove the equivalence (Theorem 26.6-A). At finite pressure neither is exact. The table of §20 shows it: $C_0$ goes from 269.5 to 273.15.
2. *Three roles of the letter R.* $R$ for unit mass, $R$ for the unit volume of the thesis, $R$ for one mole. A conversion for each, in one table. This is the owner of the normalization for the chapter.
3. *Mixtures.* The table contains air. No law for a mixture is given. Theorem 26.6-B.
4. *What a correction of the volume means.* Maxwell says that neither $p$ nor $V$ is subject to correction. The text does not show that $p(V-b)=RT$ can be an exact way to write a virial. Theorem 26.6-C closes this and separates the objection to the derivation from an objection to the formula.
5. *The premise on temperature.* Maxwell (pp. 479–480) objects first that temperature is known to be the mean kinetic energy only for gases, then uses it "for the present". Keep the two steps.
6. *Domain of the logarithm.* The two printed terms are the start of a series ("&c."). $1-8\eta+17\eta^2$ has no real zero ($64-68<0$); its least value is $1/17$ at $\eta=4/17$. So the formula with two terms never gives an unlimited pressure. It has a maximum $1+2\log17=6.666$ and falls after it. It must not be used there.
7. *Origin of 8 and 17.* No derivation is printed. The text must say this, and must not invent one.
8. *The test with nitrogen.* State the premises: the vapor of carbon dioxide behaves as if it alone filled the space; the liquid does not dissolve nitrogen; the pressure of the nitrogen does not change the liquid. Then the inequality $V\ge m_c/\rho_*$.
9. *The end of the test: the present text is wrong by omission.* It says that the letter "leaves its outcome" open, and REVIEW-B found no completion. The experiments were printed. A75 gives the general result in 1875. A86 gives the numbers, after the death of Andrews. Both are in the volume that the text already cites. Use them (outline 8 and 9). The editors conclude from Maxwell's letter that the results existed in 1874, "if not earlier" (Memoir, text layer, near p. liv).

**3. History left out.**
- M74 p. 479: the definition of the virial for a framed structure of struts and ties, with a reference to his paper of 1870; the remark on the law of Boscovich; the sentence that hydrogen has never been made liquid "and it is probable that it never will be liquefied, as the attractive force is so weak". This is the second link to 26.8, next to T73 p. 92.
- M74 p. 480: he finds the treatment of the attraction "ingenious, and on the whole satisfactory", although the calculation from a law of force is missing; the effect of the attraction on the distribution of distances and its decrease with temperature, in words; the remark on Bosscha's smoke; "to him alone are due the suggestions which led me to examine the theory of virial more carefully".
- **A74** = A. Kuhlberg, *Berichte* 7 (1874), 1454–1456, p. 1455 (https://archive.org/details/berichte-der-deutschen-chemischen-gesellschaft-vol-7-part-2, `/page/leaf508`; image read by the source agent): the first print in German of Mendeleev's formula, from the meeting of 12/24 September 1874. $Y=M(C+F)/(PVA_i)$; $M$ in milligrams, $P$ in meters of mercury, $V$ in liters, $A_i$ with H = 1, air 28.836; $Y$ "nähert sich dem Werthe 16000". The letter F has no definition in the legend; $T$ is probably meant. Second form $M=PV\cdot A_i/\big(62(273+T)\big)$, "nur M ist in Kilogrammen". **This print gives the units.** So the conversion of $K_0$ is no longer only a reconstruction. Two checks (this book): $13595.1\cdot9.80665/16000=8.333$ J mol⁻¹ K⁻¹; and the two forms agree, because $10^6/16000=62.5$, printed 62, when $M$ goes from milligrams to kilograms with the same $P,V$.
- Mendeleev 1877 pp. 455–457, 498–500: reasons in the *Journal of Artillery*, August 1872; the Grand Duke Constantine and the Imperial Russian Technical Society; helpers Kirpitcheff (died), Hemilian, Goutkovsky, Bogusski, Kaiander, Brauer. No sum of money is printed.
- Belfast 1874 (`late-science.md` 4b, machine text): Jellett was president of Section A, Maxwell a vice-president; Crum Brown of Section B; James Thomson of Section G; Tyndall of the Association, and Andrews one of its vice-presidents. "Professor T. Andrews on Experiments at High Pressures" is a title only. The volume has no "Waals", and no report of a discussion between the three.
- M74 p. 478: "there can be no doubt that his name will soon be among the foremost in molecular science", and the next sentence with "a manner which appears to me erroneous". Quote both or none.
- M75 p. 359: five months later his opinion of the thesis: "There are certain points in which I think he has fallen into mathematical errors, and his final result is certainly not a complete expression for the interaction of real molecules, but his attack on this difficult question is so able and so brave, that it cannot fail to give a notable impulse to molecular science." 26.7 may point to it.
- Mendeleev 1877, p. 456 (image): accurate experiments below one atmosphere did not exist before 1872; the hypothesis that a very thin gas follows Boyle's law exactly "finds no support in facts"; the work with Kirpitcheff, reported in 1874; the standards compared in Paris with Tresca; the barometers without boiled mercury, with Hemilian. P. 499: the equation is "only a first approximation", and further terms are "a question of the future".
- Mendeleev, table of §20: six pairs $(C_0,K_0)$. Use them all, not only two rows.
- Horstmann: the constant for one molecular weight serves a condition of equilibrium for dissociation. One sentence and a pointer to chapter 29, which uses his *Kilogrammmolekül*.
- N10 p. 256: Boltzmann and later authors calculated further terms of $b$; van der Waals says of this question "it is with me even in my dreams".

**4. Outline.** Situation (letters; the meeting; the question).
- *#### 1. What must be the same for all gases.*
  **Theorem 26.6-A.** Suppose each gas $i$ obeys $\lim_{p\to0}pV=m R_iT$ at fixed mass $m$ and temperature $T$. Let $M_i$ be proportional to the mass of one molecule. These statements are equivalent: (i) in the limit of low pressure, equal volumes at equal $p,T$ hold equal numbers of molecules; (ii) $M_iR_i$ is the same number $R$ for all gases.
  Proof. $N_i=m_i/\mu_i$ with molecular mass $\mu_i=M_i\mu$. At equal $p,V,T$: $m_iR_i=m_jR_j+o(1)$, so $N_i/N_j\to(M_jR_j)/(M_iR_i)$. ∎ State that Avogadro's statement is a premise here (chapter 23 has its history).
- *#### 2. Horstmann, 1873: one molecular weight.*
- *#### 3. Mendeleev, 1874 to 1877: three printed forms.* The three equations with their own letters. One table: date, printed form, side of the constant, units, value in J mol⁻¹ K⁻¹, status of the conversion.
- *#### 4. What six rows say.* Print $C_0$, $A$, $M$ and $K_0$ from the reproduction; the six $K_0$ follow from $M(C_0+T)/(APV)$ to 3 units or less. The table uses $C_0=1/\alpha$ of each gas, so $K_0$ alone does not give one temperature scale. Two columns are necessary, both with the units of A74: (1) $13595.1\cdot9.80665/K_0$; (2) $PV/(nT)$ at 0° with one $T=273.15$, which is column (1) times $C_0/273.15$.

  | Gas | $C_0$ | $K_0$ | (1) | (2) |
  |---|---|---|---|---|
  | hydrogen | 273.15 | 16098 | 8.282 | 8.282 |
  | nitrogen | 272.5 | 16085 | 8.289 | 8.268 |
  | oxygen | 272.5 | 16020 | 8.322 | 8.302 |
  | carbon monoxide | 272.6 | 16032 | 8.316 | 8.298 |
  | carbon dioxide | 269.5 | 15939 | 8.365 | 8.254 |
  | air | 272.5 | 16079 | 8.292 | 8.272 |

  Carbon dioxide has the greatest value in (1) and the least in (2). Its pressure at 0° and 0.76 m is lower than that of the ideal gas, as column (2) shows; column (1) hides this in $C_0$. Rounded 16000 gives 8.333. The rounded molecular weights (hydrogen 2) also enter the spread; one row cannot separate the causes.
- *#### 5. A mixture has the same constant.*
  **Theorem 26.6-B.** Suppose in a mixture each gas exerts the pressure that it would exert alone at the same $V,T$ (Dalton), and each obeys $p_iV=(m_i/M_i)RT$. Then $pV=(m/\bar M)RT$ with $1/\bar M=\sum_i(m_i/m)/M_i$, and the volume shares at common $p,T$ equal the pressure shares. Proof: add. ∎ This is why air has a row. Van der Waals's own theory of mixtures is of 1889–1890 and is not used here; the entropy of a mixture is in chapter 27.
- *#### 6. Maxwell keeps the walls in place.* The wall term of the virial (from 26.2). His sentence on $p$ and $V$. The two readings of the same formula.
  **Theorem 26.6-C.** Let a fluid have $Z(V,T)=pV/NkT>0$. Then $p\,(V-b_*)=NkT$ holds exactly with $b_*(V,T)=V(1-1/Z)$. If the forces are repulsions on contact, $Z=1-\frac1{3NkT}\big\langle\sum_{i<j}R_{ij}r_{ij}\big\rangle$ with $R_{ij}<0$, so $0<b_*<V$. If $Z=1+B_2/V+O(V^{-2})$, then $b_*\to B_2$ as $V\to\infty$. Proof: solve for $b_*$; use the virial of 26.2. ∎
  Meaning: the walls stay in place and the formula may still be written with a smaller volume. The content of van der Waals's equation is that $b_*$ is a constant. Maxwell reports the factor four as the result of van der Waals for the length of the free paths: "he shows that this effect, in the case of very rare gases, is the same as if the volume of the space in which the molecules are free to move had been diminished by four times the sum of the volumes of the molecules themselves" (p. 480, image). He objects to the next step, the substitution for $V$ in the formula of Clausius. Do not write that he accepted the slope 4 for the pressure.
- *#### 7. His logarithm, term by term.* $\eta=\rho/\sigma$ as the share of the volume that the spheres fill (both mass densities; REVIEW-A item A6). $-2\log(1-x)=2x+x^2+\frac23x^3+\cdots$, $x=8\eta-17\eta^2$. Result $1+16\eta+30\eta^2+\frac{208}3\eta^3+\cdots$. Constant $b$: $1+4\eta+16\eta^2+\cdots$. Slope of the pair calculation in 26.4: 4. So the printed logarithm has four times the slope of the pair calculation. This is a comparison by this book, not a contradiction in his page. If "log." meant the logarithm to base 10, the slope is $16/\log10=6.95$, also not 4. The third coefficient 10 of hard spheres is later (Boltzmann); give it only with an opened source, and label it.
- *#### 8. A test with nitrogen.* The letter of November 1874; the inequality; what each result would mean; the clay model as the link to 27.3.
- *#### 9. What Andrews measured.* A75 p. 392: 3 volumes of carbonic acid with 4 of nitrogen gave no liquid at 7°.6 and 283.9 atm, and none at any pressure "till the temperature was reduced below −20° C."; one tenth of air or nitrogen lowers the critical point "several degrees"; "the law of Dalton entirely fails under high pressures, where one of the gases is at a temperature not greatly above its critical point". A86 p. 465: with 13.9 percent of nitrogen liquid appears at 3°.5 and 48.3 atm. A86 p. 468: with 1 volume of nitrogen to 3.43 of carbonic acid liquid first appears at 68.7 atm (6°.3), 77.6 (9°.9), 91.6 (13°.2), and the critical state is at 14°.0 and 98 atm. P. 471: four conclusions. Measurement equation: nominal pressure of carbonic acid = share × total pressure; $0.774\times91.6=70.9$ atm at 13°.2, against about 49 atm for the pure substance (this book). Statement of inference: more carbonic acid stays gaseous than Maxwell's hypothetical case permits, so the assumption of independence fails. Uncertainty: pressures from a gas manometer without correction; the nominal pressure uses Boyle's law at 92 atm, so the size of the difference is not a measurement of a density. A comparison of densities needs the volumes of Tables I to V of A86.

Consequence: a fluid can have one constant $R$, one pressure and one volume, and the line of coexistence is still not determined. Join to 26.7.

**5. Equations and checks.**

| Tag | Content | The script must check |
|---|---|---|
| 26.301 | equal numbers and masses | present content |
| 26.302–303 | $APV=KM(C+T)$; 8.266 | $62\times133.322$; interval for $K=62\pm0.5$ |
| 26.304–305 | $K_0A_iPV=M(C_0+T)$; hydrogen row | 16097.520, interval |
| 26.306–307 | $apv=845(273+t)m$; $845\times9.80665=8286.6$ J kmol⁻¹ K⁻¹ | value, and $\pm0.5$ in 845 |
| 26.308 | six rows, units of A74 | the six values above; mean $K_0=16042.17$ |
| 26.309 | mixture | air from oxygen and nitrogen |
| 26.310 | virial form (now 26.308) | sign: attraction positive |
| 26.311 | $b_*=V(1-1/Z)$ | limit $B_2$ |
| 26.312 | Maxwell's formula (now 26.309) | page image |
| 26.313 | its expansion (now 26.310) | $16$, $30$, $208/3$ |
| 26.314 | $1/(1-4\eta)$ (now 26.311) | $4$, $16$ |
| 26.315 | values at $\eta=0.01,0.05,0.10$: Maxwell 1.1631, 1.8848, 2.9885; constant $b$ 1.0417, 1.2500, 1.6667 | recomputed |
| 26.316 | $V\ge m_c/\rho_*$ (now 26.312) | units |

Script `code/ch26/ep266_normalization.py`.

**6. Pages to open and source work.** M74 pp. 477–480, `const21.jpg`, `eq499.jpg`, `m1877*.jpg`, Horstmann pp. 198–199 on the image (the file for p. 199 must be found first; see B1).
NEEDED: A86 pp. 457–471 complete on the images (Tables I to V, and the first sentence on the date of the experiments); A75 pp. 383–393. GOOD TO HAVE: A74 p. 1455 on the image, for the units; Lorentz 1881 on the collision virial; Boltzmann on the third coefficient; Harman III for Maxwell's manuscript on 8 and 17 and for the date of the letter to Andrews.

**7. Expected length: 5,800 words.**

## B4. Section 26.7. Where the horizontal line lies

One question for the start: *The equation gives a pressure for each volume. Which one of these pressures is the pressure of a liquid together with its vapor?*
Dated act: London, Thursday 18 February 1875, the lecture to the Chemical Society. Before it: T73 p. 121. After it: Clausius, 19 September 1879, "at the 52nd meeting of German naturalists and physicians" (the head of his paper gives no town; do not add one).
Quotation of three lines or more: M75 p. 359, "Now let us suppose the medium to pass from B to F along the hypothetical curve B C D E F in a state always homogeneous, and to return along the straight line F B in the form of a mixture of liquid and vapour. Since the temperature has been constant throughout, no heat can have been transformed into work. ..." to "cuts off equal areas from the curve above and below."

**1. Keep.** The lecture and its figure. The cycle work (26.361). $df=-p\,dv-s\,dT$ (26.362). Equal slopes and equal areas (26.363, 26.364). The lever rule (26.365). The reduced function $H=\frac{8T_r}3\log(3v_r-1)+3/v_r$ (26.366), so $f_r=-H$. $J(P)$ and $J'=-(v_g-v_l)$ (26.367). The numbers at $T_r=0.9$: $p_r=0.64699835$; volumes 0.60340190, 1.09052663, 2.34884238; area 0.06175265; $J(0.64)=+0.01240233$, $J(0.65)=-0.00520474$. Fig. 26.14 and 26.15. The letter $f$ = Helmholtz free energy per unit of amount; chapter 27 refers to this use.

**2. Gap list.**
1. *The cycle runs through states that cannot exist.* Maxwell says on the same page that C to E "are essentially unstable, and ... cannot therefore be realised". A reversible cycle needs states of equilibrium. Clausius uses the same cycle in 1880 (p. 356) without this remark. So the cycle is an argument about the equation, not about an experiment. Name this gap in one sentence after each argument.
2. *What the cycle assumes without saying it.* The step "homogeneous path and two-phase path give the same change of a function of state" needs one free-energy function for the whole isotherm. The pressures of the stable states alone do not give it (Theorem 26.7-A). This gap is not in the present text.
3. *Existence, uniqueness, sign.* The present proof takes $J$ on $(p_1,p_2)$. For $T_r<27/32$ the lower end is negative, and the interval must be $(\max(p_1,0),p_2)$. The limit $J\to+\infty$ at $P\to0^+$ is missing there. $p_s>0$ is not proved.
4. *Global minimum.* The present text gives three stationary points of $f+p_sv$ and equal minima. It does not prove that no mixture of three or more parts, and no homogeneous state, has a smaller total free energy at given mean volume. Theorem 26.7-C.
5. *Premises of the bulk argument.* Fixed total amount, volume and temperature; free energy of the parts adds; surface energy neglected (limit of large parts); gravity neglected. The minimum principle itself is (26.121a) of 26.3, with the total entropy of sample and bath. Cite it, do not repeat it.
6. *Local and global stability.* The states between coexistence curve and spinodal have $P'<0$ and are not the global minimum. Define metastable by this.
7. *The slope.* Clapeyron's relation is used in chapter 17 from a cycle. Here it follows from differentiation of $J(P,T)=0$; the differentiability needs the implicit function theorem with $\partial J/\partial P=-(v_g-v_l)\ne0$.
8. *The limit at the critical point* is not proved. Chapter 27 has a table for 0.99, 0.999, 0.9999 and the limit 4 of the slope. Theorem 26.7-D gives the proof for this model; 27.2 then needs no change.
9. *Test against measurements.* The rule was new information. The text never puts it next to the 36 and 17 atm of T73 p. 121, or next to the seven liquefaction pressures that Andrews printed in 1875 (A75 p. 385).

**3. History left out.**
- T73 pp. 120–122 (images). He first asks if the maximum of the isotherm gives the vapor pressure, and refutes it: at 0° 43 against 36 atm, at −25°.5 34 against 17 atm. The line must cut the isotherm in three points. "Maar het is mij niet mogen gelukken in een der eigenschappen van de verzadigde dampen een kenmerk te vinden, waardoor opgemaakt zou kunnen worden, waar die lijn door de isotherme zal moeten getrokken worden." P. 122: strong doubt that considerations on the isotherm alone are sufficient. The doubt is correct in the sense of Theorem 26.7-A. Say this as this book's remark.
- T73 pp. 122–126: his own way for low pressures, $r/u=AT\,dp/dt$ with Regnault's heat of vaporization, and tables for water against Magnus (from 14° to 100°: 91.64 against 91.96 mm at 50°, 727 against 760 at 100°) and Regnault (0.27 and 0.27 at −32°.84; 127.5 against 128.4 at 56°.81).
- C80 pp. 355–357 (images read by the source agent, `late-science.md`): Clausius reports that early editions of Maxwell's *Theory of Heat* (p. 125) put the line where the difference of energy of the two end states is a maximum, and that the fourth edition leaves the place open. He quotes T73 p. 121, calls the question still open, and gives his own derivation and rule in spaced type (p. 357). He does not name the lecture of 1875 on these pages. So this is a second statement of the rule, printed five years later. Do not write that he copied or that he did not know the lecture: neither is documented.
- C80 p. 357: James Thomson's drawn curve at 13°.1 does not satisfy the condition.
- M75 p. 358 (image): the two parts of the medium, "by small successive portions passing directly from the state B to the state F"; superheated liquid between F and E; "It is also possible that methods may be devised whereby the vapour may be prevented from condensing". P. 359: "By means of this model, problems which had long resisted the efforts of myself and others may be solved at once" (Gibbs). This is a join to 27.1 and 27.3.
- Van der Waals 1880, p. 1, credits Maxwell and Clausius (present note 268-1).

**4. Outline.** Situation (T73 p. 121: he knows that a line is needed and cannot find its place; 20 months later the lecture).
- *#### 1. What van der Waals had tried.* The maximum; the two pairs of numbers; his doubt.
- *#### 2. Maxwell's lecture.* The figure, the letters A to G, the two kinds of path, the cycle. Displays (26.361).
- *#### 3. Clausius says it again, and corrects an older rule.* The energy rule gives another pressure: at $T_r=0.9$ the energy difference of the two end states is largest at $p_r=0.51798$, if the rule has the form that Clausius reports,, against 0.64700 by equal areas (this book).
- *#### 4. What the cycle needs.*
  **Theorem 26.7-A.** Let the equation be (26.4's) with constant $a,b,R$. On the locally stable states ($P'<0$, a connected region that goes round the critical point) let $f$ be twice continuously differentiable with $f_v=-P$, $f_T=-s$. For $T<T_c$ write $f=-RT\log(v-b)-a/v+\varphi_l(T)$ on the liquid side and the same with $\varphi_g(T)$ on the vapor side, and $\delta=\varphi_g-\varphi_l$. Then $\delta(T_c)=\delta'(T_c)=0$, $\delta''=-(c_{v,g}-c_{v,l})/T$, and equality of $f+pv$ in the two phases reads
  $$\int_{v_l}^{v_g}P\,dv-p_s(v_g-v_l)=\delta(T),\qquad \delta(T)=-\int_T^{T_c}(\theta-T)\,\frac{c_{v,g}(\theta)-c_{v,l}(\theta)}{\theta}\,d\theta .$$
  So the equal areas hold for every $T<T_c$ exactly if the specific heats at constant volume of the two phases are equal at each temperature.
  Proof skeleton. Integrate $f_v=-P$ on each of the two intervals. At $T\ge T_c$ there is one interval and one function $\varphi$. For $v\ne v_c$ the line $T=T_c$ lies inside the region, so $f$ and $f_T$ are continuous across it. $c_v=-Tf_{TT}$ and $P_{TT}=0$. Integrate $\delta''$ twice. ∎
  Meaning: Maxwell's cycle is correct if one function $f$ describes all homogeneous states, also the unstable ones. That is a premise about the model. Van der Waals's assumption that heat motion depends on temperature only gives equal $c_v$. Write the premise as (26.367) before the main theorem.
- *#### 5. One pressure, and only one.*
  **Theorem 26.7-B.** For each $T$ with $0<T<T_c$ there is exactly one $p_s$ with equal $f+p_sv$ at the two outer volumes. It satisfies $\max(p_1,0)<p_s<p_2$.
  Proof skeleton. For $P$ in the interval let $v_l(P)<v_g(P)$ be the outer volumes, differentiable because $P'\ne0$ there. $J(P)=\int_{v_l}^{v_g}(p-P)\,dv$, $J'=-(v_g-v_l)<0$, because the end terms are zero. At $P\to p_2$: the part above the line vanishes and $J\to$ a negative number. At $P\to p_1$ if $p_1\ge0$ and $v_g$ stays finite ($p_1>0$): $J\to$ a positive number. If $p_1\le0$: as $P\to0^+$, $v_l$ stays bounded, $v_g\to\infty$ with $Pv_g\to RT$, and $J=RT\log\frac{v_g-b}{v_l-b}+a/v_g-a/v_l-P(v_g-v_l)\to+\infty$. Intermediate value theorem and strict monotonicity. A line with $P\le0$ is impossible because the vapor branch has positive pressure. ∎
- *#### 6. The least free energy of all mixtures.*
  **Theorem 26.7-C.** Fix $T<T_c$ and a mean volume $V>b$. Let the substance be divided in any finite number of homogeneous parts with shares $x_i>0$, $\sum x_i=1$, $\sum x_iv_i=V$, and let the free energy be $\sum x_if(v_i)$. (i) If $V\le v_l$ or $V\ge v_g$ the least value is $f(V)$, and only the homogeneous state has it. (ii) If $v_l<V<v_g$ the least value is $f(v_l)-p_s(V-v_l)$, and only the parts $v_l$, $v_g$ with $x=(V-v_l)/(v_g-v_l)$ have it. (iii) $v_l<v_1<v_2<v_g$ strictly.
  Proof skeleton. $D(v)=f(v)-f(v_l)+p_s(v-v_l)$. $D=D'=0$ at both contacts (26.7-B). $D''=-P'$ is positive on $(b,v_1)$ and $(v_2,\infty)$, so $D>0$ there except at the contacts. On $[v_1,v_2]$ $D$ is concave and positive at the ends, so $D>0$. Hence $\sum x_if(v_i)\ge$ the line at $V$, with equality only if every $v_i$ is a contact. This proves (ii). For (i) let $\hat f=f$ outside $(v_l,v_g)$ and the line inside. $\hat f$ has a continuous, non-decreasing derivative, so it is convex; $f\ge\hat f$; the tangent at $V$ lies below $\hat f$, and touches $f$ only at $V$ (if $V$ is a contact, use (ii)'s line: the mean $V=v_l$ forces all parts to be $v_l$). ∎
  The proof uses $f$ between $v_1$ and $v_2$ only as a trial value; if those states do not exist, the set of competitors is smaller and the result is the same. What remains is the constant of Theorem 26.7-A.
  Boundary with chapter 27: 27.2 owns the case of two variables, the attainment of the infimum in general, and the count of phases. Refer to it in one sentence.
- *#### 7. Metastable states.* Four intervals on the isotherm. Donny (T73 p. 82), Maxwell's words on E and C. The barrier is a surface effect that this theory does not contain.
- *#### 8. The slope of the coexistence curve.* $\frac{dp_s}{dT}=\frac{s_g-s_l}{v_g-v_l}=\frac{R}{v_g-v_l}\log\frac{v_g-b}{v_l-b}$. Heat of vaporization $L=T(s_g-s_l)=a\big(\frac1{v_l}-\frac1{v_g}\big)+p_s(v_g-v_l)$: internal work and external work. As $T\to0$, $L\to a/b$, that is $9\,p_cv_c$. Proof: $v_l\to b$, $v_g\to\infty$, $p_sv_g\to0$ with $RT$.
- *#### 9. The curve in closed form.*
  **Theorem 26.7-D.** Put $y=\frac12\log\frac{v_g-b}{v_l-b}>0$ and $\Phi(y)=\dfrac{y\cosh y-\sinh y}{\sinh y\cosh y-y}$. Then
  $$v_l=b\Big(1+\frac{e^{-y}}{\Phi}\Big),\quad v_g=b\Big(1+\frac{e^{y}}{\Phi}\Big),\quad \frac{T}{T_c}=\frac{27}{4}\,\frac{\Phi(\Phi+\cosh y)}{(1+2\Phi\cosh y+\Phi^2)^2},\quad p_s=\frac{RT}{v_l-b}-\frac a{v_l^2}.$$
  Each $T$ in $(0,T_c)$ belongs to exactly one $y>0$.
  Proof skeleton. Write $v_l-b=be^{-y}/\Phi$, $v_g-b=be^{y}/\Phi$, which defines $y$ and $\Phi$. Set $b=1$, $\tau=RT/a$. Equal pressure: $\tau\Phi^2=(v_l+v_g)/(v_lv_g)^2$. Equal $f+pv$: $2y\tau=\frac1{v_l}-\frac1{v_g}+\pi(v_g-v_l)$, with $\pi$ the mean of the two equal pressures $=\tau\Phi\cosh y-\frac12(v_l^{-2}+v_g^{-2})$. Then $y=\sinh y\cosh y-\dfrac{2\sinh^3y}{\Phi(v_l+v_g)}$ and $v_l+v_g=2(\Phi+\cosh y)/\Phi$, so $\Phi+\cosh y=\sinh^3y/(\sinh y\cosh y-y)$. Uniqueness of $y$ from 26.7-B. ∎
  Label: this book's derivation; a parametric form is known in the later literature (J. Lekner, 1982, from memory, not opened). Open it before any word on priority.
- *#### 10. The end of the line.* Series with $t=1-T_r$: $\Phi\to\frac12$, $t=\frac{y^2}9-\frac{y^4}{75}+\cdots$; $\frac{v_g-v_l}{2v_c}=2\sqrt t+O(t^{3/2})$; mean volume $1+\frac{18}5t+O(t^2)$; $p_r=1-4t+\frac{24}5t^2+O(t^3)$; $L/(p_cv_c)=16\sqrt t+O(t^{3/2})$, so $L\to0$. The ratio of the widths of coexistence and spinodal is $\sqrt3$. Exponent 1/2: a property of the equation, later word.
- *#### 11. The rule against the measured vapor pressures.* Table with the constants of p. 76. Statement of inference: the rule is exact for the model; the differences test the equation with constant $a,b$ and equal $c_v$, and do not test the rule alone.

Consequence: a location for the line in a model; Gibbs's surface as the general case (join to 27.2).

**5. Equations and checks.** The end matter cites (26.365) and (26.367). The numbers change; the integrator must update the solutions of problems 6 and 7.

| Tag | Content |
|---|---|
| 26.361 | work of the cycle (present) |
| 26.362 | $df=-p\,dv-s\,dT$ (present; for the part $f_v=-p$ cite (26.121b)) |
| 26.363 | $f$ of the model $=-RT\log(v-b)-a/v+\varphi(T)$ |
| 26.364–366 | Theorem 26.7-A: $\delta$, $\delta''$, area relation |
| 26.367 | premise of one function (equal $c_v$) |
| 26.368–369 | equal slopes; equal areas (now 363, 364) |
| 26.370 | $J(P)$ and $J'$ (now 367) |
| 26.371 | limit of $J$ at $P\to0^+$ |
| 26.372 | $D(v)$ and the inequality |
| 26.373 | lever rule (now 365) |
| 26.374 | $H(v_r)$ (now 366) |
| 26.375–376 | slope; heat of vaporization |
| 26.377–380 | closed form |
| 26.381–384 | series |
| 26.385 | energy rule of the early editions |

Table A for the reader (this book, reduced units; two scripts with different methods agree to 9 digits at 0.5, 0.7, 0.9, 0.99):

| $T_r$ | $p_r$ | $v_l/v_c$ | $v_g/v_c$ | $dp_r/dT_r$ | $L/p_cv_c$ |
|---|---|---|---|---|---|
| 0.50 | 0.0277887 | 0.406753 | 45.98376 | 0.376363 | 8.57676 |
| 0.60 | 0.0868693 | 0.432609 | 16.72853 | 0.835685 | 8.17095 |
| 0.70 | 0.2004585 | 0.467193 | 7.811139 | 1.460759 | 7.50942 |
| 0.80 | 0.3833616 | 0.517409 | 4.172457 | 2.216223 | 6.48032 |
| 0.90 | 0.6469984 | 0.603402 | 2.348842 | 3.070784 | 4.82388 |
| 0.95 | 0.8118792 | 0.684122 | 1.727071 | 3.527332 | 3.49489 |
| 0.99 | 0.9604791 | 0.830914 | 1.242953 | 3.904282 | 1.59263 |
| 0.999 | 0.9960048 | 0.940177 | 1.067041 | 3.990403 | 0.50573 |

At $T_r=27/32$: $p_s=0.4882034$ with $p_1=0$. The rows 0.99 and 0.999 agree with the table of 27.2. For a screen of 390 px use two tables.

Table B, carbon dioxide with $a=0.00874$, $b=0.0023$ (this book, $\alpha=1/273$; atm). Measured: A75 p. 385 (image), pressure of liquefaction with an air manometer; the row −25.5° is from T73 p. 121.

| $t$ | least $p$ of the loop | equal areas | greatest $p$ | measured |
|---|---|---|---|---|
| −25.5° | −17.0 | 24.9 | 33.6 | 17 |
| 0° | 23.1 | 38.5 | 43.5 | 35.04 (Regnault 36, T73 p. 121) |
| 5.45° | 30.6 | 41.8 | 45.9 | 40.44 |
| 11.45° | 38.4 | 45.8 | 48.8 | 47.04 |
| 16.92° | 45.1 | 49.5 | 51.6 | 53.77 |
| 22.22° | 51.1 | 53.3 | 54.6 | 61.13 |
| 25.39° | 54.5 | 55.7 | 56.5 | 65.78 |
| 28.30° | 57.4 | 58.0 | 58.3 | 70.39 |

The model is 3.4 atm too high at 0° and 12.4 atm too low at 28.30°. From 16.92° the measured pressure is higher than the greatest pressure of the calculated loop. So the rule cannot repair constants that give 61.2 atm for the critical pressure. Andrews says (p. 386, text layer) that his values are lower than those of Regnault, whose apparatus kept some air.

Script `code/ch26/ep267_equal_areas.py`: both methods, all rows, $J$ at 0.64 and 0.65, the check of 26.7-A with a made $\delta=(T_c-T)^3$, the closed form, the series.

**6. Pages to open and source work.** M75 pp. 357–359; A75 pp. 385–386; T73 pp. 120–128; C80 pp. 354–357 and 337.
NEEDED: Maxwell, *Theory of Heat*, p. 125 of an early edition and the same place in the fourth edition of 1875, to check what Clausius reports. If the early edition is not opened, name Clausius as the source of the energy rule. GOOD TO HAVE: Lekner 1982; van der Waals 1880 p. 1; Harman III for the draft of the lecture.

**7. Expected length: 7,500 words.** It owns four theorems.

## B5. Section 26.8. One curve for all substances, and a gas that nobody had seen as a liquid

One question for the start: *How can measurements on one substance tell where another substance becomes a liquid?*
Dated acts: Amsterdam, September 1880, the communication to the Academy; Leiden, Friday 10 July 1908, the run.
Quotation of three lines or more: O08 p. 181, from "The surface of the liquid was soon made clearly visible" to "It stood out sharply defined like the edge of a knife against the glass wall."; or p. 168, first sentences of §1, on the theory as the reason for the isotherms.

**1. Keep.** The substitution (26.421), the reduced equation (26.422), the reduced equal areas (26.423) and the words "het specifieke, is weggevallen". The steady-flow derivation of (26.424) with its five conditions (REVIEW-A item A7) is kept, but it moves to 26.5 as (26.259). The facts of the run: 5.45 a.m.; 20 liters at 1.30 p.m.; the first appearance not observed; 7.30 p.m.; Kuenen; 60 cm³; 4.3 on the instrument and perhaps 4.5 K; critical pressure 2 or 3 atm against the design values 5 or 7. The caption of Fig. 26.17 with the three dates 1908, 1909, 1911 (REVIEW-B). The words of 1910 on constant $a$ and $b$. The last paragraph as the join to 27.1.

**2. Gap list.**
1. *The premise of the theorem.* The text shows the law for one equation. The reason is that the equation has two constants for each substance, besides $R$. State and prove the general form (Theorem 26.8-A), and give an equation with a critical point that does not obey it with more constants.
2. *Two levels.* A theorem on a family of equations, and a statement about real substances. The second is a hypothesis that measurements test. Keep the words apart.
3. *Equal areas in reduced form* need the premise of 26.7-A also in reduced form. For the coexistence pressure one needs $c_v$ equal in both phases, or one free-energy function. For specific heats and for the Joule–Thomson quotient one more function enters, $c_v^0(T)$. Onnes says this: the inversion points correspond for all gases, the amount of cooling needs "the same number of atoms in the molecule" (O08 p. 169 and footnote 1).
4. *What Onnes used the law for.* The present text says that it helped the choice of apparatus. The report gives five separate uses (outline 5). It also gives the reasons for doubt.
5. *The numbers 7 and 5 atm.* No derivation is given. $p_c=RT_c/8b$ gives them (outline 5). Label the reconstruction as this book's.
6. *Quantities of the result.* The present text names $b$ and $p_c$. It omits the density 0.15, $a=0.00005$, and the statement on the smallest attraction.
7. *A later general form.* A pair force with one energy and one length gives the law from statistical mechanics, under conditions. Without a label "later" this would be an anachronism.
8. *The life of van der Waals from 1873 to 1910* is almost absent.

**3. History left out.** (Sources of the life: `late-waals.md`, with the type of each source.)
- O08 p. 170: isotherms "not accomplished before 1907"; helium from monazite sand, found by the office that his brother directed; he had "even seriously considered" a critical temperature at or near absolute zero, and had started a design for a helium motor.
- O08 p. 171: Dewar's estimate 8 K from charcoal, Olszewski's "below 2°"; 5 to 6 K from the isotherms "last year", perhaps 0.5° higher; the fear that helium "should deviate from the law of the corresponding states"; the mist of March 1908 and why he does not trust it.
- O08 p. 172: he makes a circulation "as much as possible 'corresponding' to my hydrogen circulation"; the scale is smaller because $b$ is smaller; the precooling is "only just within the limit".
- O08 pp. 173–174: 1400 liters per hour; 200 liters of helium and 160 in reserve; "the helium has passed the valve 20 times before liquefaction was observed"; hydrogen and helium cycles could not be worked at the same time by the available helpers, so a store of liquid hydrogen was made on the same day.
- O08 p. 175: shortly before the run the isotherm of −259° confirmed that the Boyle point lies somewhat above the lowest temperature of precooling.
- O08 p. 180: times 4.20, 5.20, 5.35 to 6.35; the thermometer that seemed defective; roughly 6 K once; constant below 5 K; Schreinemakers: "as if the thermometer was placed in a liquid". P. 181: at 8.30 about 10 cm³; no solid at 2.3 cm. P. 182: 9.40, end; "the utmost had also been demanded from my assistants".
- O08 pp. 176–177 (images): the path of the helium through seven coolers a to g; two thermoelements for the level were defective on 10 July. P. 185 (image): vapor and liquid densities at the boiling point are about 1 to 11; the model gives 1 to 5.7 at $T_r=0.85$ (this book); critical temperature "not much higher than 5° K.", critical pressure "not much higher than 2,3 atms.", $a$ about 0.00005; the passage that van der Waals said in 1873 of hydrogen, and "some days before the liquefaction of helium" of helium, that matter always shows attraction. This connects T73 p. 92 ("Stof zal wel altijd aantrekking vertoonen moeten") with 1908. It is the best closing act of the section.
- Onnes 1913: *Les Prix Nobel en 1913*, Nobel lecture p. 1 (the law of corresponding states as guide) and p. 17 (he could show condensed helium to van der Waals; no date is given).
- N10 p. 264: the law as a factor in Dewar's and Onnes's methods; Boyle temperature $\frac{27}8T_k$; inversion $\frac{27}4T_k$. N10 p. 263: Gibbs sent his treatises "immediately after their appearance"; the $\psi$-surface is named for him. P. 265: "When I began my studies I had the feeling that I was almost alone in holding that view."
- Life: Academy member 1875; professor from 12 September 1877, lecture 25 October 1877; only teacher of physics until 1891; Anna Magdalena Smit, married 27 September 1865, died 1881, 34 years old; the closed curtains and the pause in publication (Kox, H); mixtures 1889–1891; retirement 1908, his son follows; Nobel prize 1910; died 8 March 1923. German translation by Roth, 1881, which E. Wiedemann prompted (N10 p. 256 agrees).

**4. Outline.** Situation (Amsterdam 1877 to 1880; the question).
- *#### 1. A teacher becomes a professor.* Short life, 1873 to 1880, and the pause after 1881. One paragraph.
- *#### 2. The constants disappear.* (26.421) to (26.423), and his own words and pages of 1880.
- *#### 3. Why they disappear.*
  **Theorem 26.8-A.** Let every substance of a family obey $p=\Psi(v,RT;a,b)$ for one mole, with one function $\Psi$ for the family, where $b$ is a volume, $a$ a pressure times a volume squared, and $\Psi$ contains no other constant that has a dimension. Then $p=\frac a{b^2}\,\Pi\big(\frac vb,\frac{bRT}a\big)$. If $\Pi$ has exactly one critical point $(x_c,\theta_c)$ with $\Pi_c>0$, then $p_r$ is one function of $v_r,T_r$ for the family, $\frac{p_cv_c}{RT_c}$ is one number, and the reduced spinodal, Boyle curve and inversion curve at zero density are the same for all.
  Proof skeleton. Dimensional analysis: from $a,b$ the only pressure is $a/b^2$ and the only molar energy is $a/b$ (the determinant of the exponents is not zero). Divide by the critical values. The curves are defined by $\Pi$ alone. ∎
  Corollary. If the free energy along the isotherm is one function (premise 26.367), the reduced coexistence curve is common too.
  Counterexample to a wider claim: Clausius's equation of 1880, $p=\frac{RT}{v-\alpha}-\frac c{T(v+\beta)^2}$ (C80 p. 348), has three constants besides $R$. Its reduced form contains $\alpha/\beta$. With $\gamma=\alpha+\beta$: $v_c=\alpha+2\gamma$, $T_c^2=\frac{8c}{27R\gamma}$, $p_c=\frac c{27T_c\gamma^2}$. With his constants for carbon dioxide: 31.0 °C, 77.0 atm, $v_c=0.00448$, ratio 0.308. $\big(\frac Tp\frac{dp}{dT}\big)_c=7$ against 4 for constant $a,b$; N10 p. 258 says that Young's experiments give about $6+1$.
- *#### 4. What real substances do.* The hypothesis and its test. Measured critical ratio: 1/3.77 against 3/8 (N10 p. 258), so real substances do not have the curve of (26.422), but they can still share another curve.
- *#### 5. Leiden: what the law was used for.* (a) from isotherms to $a,b$ and $T_c$; (b) from hydrogen to helium: corresponding temperatures, pressures, sizes; (c) scale of the coil; (d) working pressure: with $R=1/273$ in the unit of the normal volume, $p_c=\frac{T_c}{273\cdot8b}$; $T_c=5.5$ K and $b=0.0005$ give 5.0 atm, and 7 atm belongs to $b=0.00036$; with "a third or half that of hydrogen" the two pressures imply $b_{\rm H_2}\approx0.00101$ to 0.00108 (this book's reconstruction; it is not a test, because no Leiden value of $b$ for hydrogen was opened); (e) time and quantity of liquid hydrogen (p. 174). The test temperature: Boyle point $\frac{27}8T_c=17.9$ K for $T_c=5.3$ K, inversion 35.8 K, precooling 15 K, $T_r=2.8$. Onnes: "about half" the inversion temperature, "or more accurately from somewhat below the Boyle-point" (p. 169). In the model the half is exact at zero density (26.5-C and D).
- *#### 6. Friday 10 July 1908.* Timetable in a narrow table. The regenerator. Who was there.
- *#### 7. What was measured, and what was inferred.* Table: quantity, reading or inference, value, uncertainty. Density 0.15: this book's check: $v=4.02/(22410\cdot0.15)=0.00120$ of the normal volume; at $T_r\approx0.85$ the model has $v_l=1.66\,b$, so $b\approx0.00072$; Onnes gives about 0.0007. He does not print this calculation. With $a=0.00005$ and $b=0.0007$ the model gives $T_c=5.8$ K, $p_c=3.8$ atm; with $b=0.0005$, 8.1 K. So the constants of the liquid and of the gas do not agree in one pair $(a,b)$. The later values of helium need a source.
- *#### 8. Later: one energy and one length.*
  **Theorem 26.8-B (later statistical mechanics).** Let the molecules be classical points with total potential energy $\sum_{i<j}\varepsilon\,w(r_{ij}/\sigma)$, one function $w$ for the family, for which the limit of large volume exists. Then $\frac{p\sigma^3}{\varepsilon}=\Pi_w\big(n\sigma^3,\frac{kT}\varepsilon\big)$ with $n$ the number density. Proof: in $\int e^{-U/kT}d^{3N}r$ put $r=\sigma x$; the momentum integral does not depend on volume; $p=kT\,\partial\log Z/\partial V$. ∎ Conditions that fail for helium at 5 K: classical motion. A third number $h/(\sigma\sqrt{m\varepsilon})$ then enters. Chapters on statistical mechanics own the ensemble; here only the scaling. `CH26-REWRITE-A.md` plans a scaled configuration integral for the canonical virial in 26.2, (26.73). If it stays there, cite it here and do not repeat the change of variables. Names (Pitzer, de Boer) only with opened sources.
- *#### 9. The attraction of helium.* O08 p. 185 and T73 p. 92. Then the Nobel lecture: what he claimed and what he did not claim for the equation.

Consequence: as now. The boundary was already present when Onnes saw it.

**5. Equations and checks.**

| Tag | Content | The script must check |
|---|---|---|
| 26.421–423 | present | $p_r(1,1)=1$; both derivatives zero; $T_r=0.9$ |
| 26.424 | $\Pi(v/b,bRT/a)$ | random $a,b$ |
| 26.425 | Clausius's equation and its critical values | 303.996 K; 77.00 atm; 0.30790; quotient 7 |
| 26.426 | $p_c=T_c/(2184\,b)$ | table: $b=0.0005$: 4.58, 5.04, 5.49 atm at 5, 5.5, 6 K; $b=0.0007$: 3.27, 3.60, 3.92 |
| 26.427 | $T_c=\frac{8\cdot273}{27}\frac ab$ | 5.78 K; 8.09 K |
| 26.428 | $Z$ correction of the thermometer | present content |
| 26.429 | $b$ from the liquid density | 0.00072 at $T_r=4.5/5.3$; 0.00074 at $4.3/5.2$ |
| 26.430–431 | scaling of the configuration integral | none; proof only |

Boundary inside the chapter: 26.5 owns the general derivation and the van der Waals form of the cooling, because T73 §71 is its first use. 26.8 cites (26.259) and (26.260) and derives nothing again.
Script `code/ch26/ep268_reduced.py`.

**6. Pages to open and source work.** O08 pp. 168–185 on the images (all were read here). N10 pp. 254–265.
NEEDED: van der Waals 1880, pp. 1–6, for the exact words: the writer uses the quotations that note 268-1 already has, and adds none without an image. GOOD TO HAVE: the original German print of the Nobel lecture, *Les Prix Nobel en 1910* (https://archive.org/details/lesprixnobel1908nobe; the English edition is a translation of 1967); Communication 102a (isotherms of helium, 1907) for the numbers behind 5 to 6 K; Communication 23 (1896) for the theorem on corresponding apparatus; van Delft's book; one source for the later critical values of helium; a source for the later general form.

**7. Expected length: 6,500 words.**

## B6. Overlaps for the whole chapter

| Subject | Owner | The other places cite it |
|---|---|---|
| Andrews's measured values of 1869, air manometer, mixing of air | 26.1 | 26.5, 26.7 |
| Andrews's pressures of liquefaction of 1875 | 26.7 (Table B); 26.1 may name them in one sentence | 26.1 |
| Virial theorem, wall term, sign convention | 26.2 | 26.4, 26.6 |
| Minimum of $f+p_0v$ from the total entropy of sample and bath (26.121a), (26.122); local stability; $f_v=-p$ (26.121b); James Thomson's curve and his notes of 1862; superheated liquids | 26.3 | 26.7, 27.2 |
| Derivation of the equation, slope 4 of hard spheres, meaning of Laplace's $K$ and $H$ (T73 pp. 1–56), exact $B_2$, hard-sphere third coefficient $\frac58b^2$ | 26.4 | 26.5, 26.6 |
| Numbers of $K$ in atmospheres (T73 chapter IX, pp. 94–99) | 26.5 | 26.4, table $H/K$ |
| Defense, preface, life to 1873 | 26.4 | 26.8 has the life after 1873 |
| Cubic, roots, border of instability, zero pressure, fits, critical point, minimum of $pv$, cooling in the porous plug | 26.5 | 26.7, 26.8, 27.2 |
| Temperature as kinetic energy (T73 §76), Joule–Thomson, table of $b$, $p=0$ limit | 26.5 (same as part A) | 26.8 |
| Pair distribution and pressure integral | 26.2, (26.73) to (26.76) of part A | 26.4, 26.6 |
| $R$ for one mole, units, mixture of ideal gases, Maxwell's review of 1874, Andrews and nitrogen | 26.6 | 26.8, 27.7 |
| Place of the line, one variable, slope, heat of vaporization, limit at the critical point | 26.7 | 26.8, 27.2, 27.3 |
| Reduced form, helium, life after 1873 | 26.8 | none |
| Molecular sizes (T73 chapter X) | 26.4 (part A has claimed it) | Chapter 23 has the general history of molecular sizes: cite |
| Two variables, attainment, number of phases, supporting plane | 27.2 | 26.7 refers forward |
| Clapeyron's relation from a cycle | Chapter 17 | 26.7 gives the derivation from $J(P,T)=0$ |

**Chapter 27 stays true if:** §26.5 keeps (26.243) with $C=RT$ and the critical units; §26.7 keeps the title idea "equal areas", the common tangent and the letter $f$ for the free energy; §26.3 keeps (26.122); the values 0.83091, 1.24295, 3.9043 at $T_r=0.99$ stay. 27.2 says of its own equal areas "with no path imagined through unstable states". That stays true: Maxwell's argument in 26.7 has the path; the new proof 26.7-C uses $f$ on the interval as a trial value.

## B7. Symbols to add to the frame

| Symbol | Meaning | Warning |
|---|---|---|
| $C=RT$ | Only in (26.241) to (26.246) and in the thesis units, where $C=(1+a)(1-b)(1+\alpha t)$ | In 26.6 $C$ and $C_0$ are Mendeleev's temperature offsets |
| $\alpha$, $\alpha_p$ | Coefficient of expansion; pressure coefficient | Clausius's $\alpha,\beta$ in 26.8 are volumes |
| $a,b$ | Molar constants; in thesis units $a$ in atm × (volume at 0°, 1 atm)², $b$ in that volume | Values with 1 m of mercury differ by the factor 0.76 |
| $\varphi,\tau$ | $v_r-1$, $T_r-1$ in 26.5 | $t=1-T_r=-\tau$ in 26.7; $t$ is also the Celsius reading |
| $x=b/v$ | In 26.5-C and D | $x$ is the lever share in 26.7 |
| $p_1,p_2,v_1,v_2$ | Turning values of the loop | Not the two sides of the valve: use $p_{\rm in},p_{\rm out}$ there |
| $\varphi_l,\varphi_g,\delta$ | Functions of $T$ in 26.7-A | Rename one of the two $\varphi$ if both stand near |
| $H(v_r)$ | $-f_r$ | Not enthalpy; enthalpy is $h$ |
| $J(P)$ | Signed area | Not Joule's equivalent |
| $y,\Phi$ | Parameter of the closed form | none |
| $\eta$ | $\rho/\sigma$, share of filled volume | $\sigma$ is a mass density here and a length in 26.8-B: write $\ell$ for the length there |
| $b_*$ | Exact covolume function | $b$ is the constant |

## B8. Traps

1. *Printed numbers of the thesis that do not follow from its equation (this book, 2026-12-23; pp. 70, 84, 88, 89, 92 read at 260 dpi).* Name them as printed and give the recomputed value; do not repair them silently.
   - P. 92: critical pressure of air 14.5 atm. With $a=0.002812$, $b=0.001976$: $a/27b^2=26.7$ atm. The temperature −158° is correct (−157.9°).
   - P. 96: $K$ of air at the critical volume 24 atm. $a/(3b)^2=80.0$ atm. The volume 4.57 liters is correct.
   - P. 99: alcohol 2070 atm omits the factor $1+\alpha t$ (2121 with it).
   - P. 82 (image): the root for $p=0$ has $4a^2(1+a)^2(1-b)^2(1+\alpha t)^2$ under the root sign. The factor $a^2$ must not be there (ch26-plan-a found this; checked: $Cv^2-av+ab=0$ gives $v=\frac{a}{2C}\pm\sqrt{\frac{a^2-4abC}{4C^2}}$).
   - P. 89: water, $t_2=325°$ from 412°. The formula gives 305°.
   - P. 88: ether, $a=0.027$, $b=0.005$ from 187.5° and 37.5 atm. The formulas give $a=0.0338$, $b=0.00578$, $v_c=0.0173$. Carbon disulfide is correct (0.0216, 0.0032, 0.0096).
   - P. 82: turning volumes 0.0085 and 0.0056 at 13°.1; the equation gives 0.0096 and 0.0053. P. 84: 0.008 and 0.006 at 21°.45; the equation gives 0.0087 and 0.0056. He writes "ongeveer".
   - P. 84: at 31° the roots do not exist. With his constants they exist up to 32.4° (0.0075 and 0.0064 at 31.1°). He uses the measured critical temperature there.
   - P. 70: 1.1673 is not a fault. The rounded volume ratio 2.87 gives 1.1682, and 2.868 gives 1.1673.
   - P. 90: return of $pv$ at 3.85 $b$ and 140 atm; recomputed 3.87 $b$ and 138 atm. This is rounding.
   - P. 81: 0.012333; the table on p. 77 has 0.012933.
2. *Value of $\alpha$.* P. 78 uses 0.00368, p. 63 has 0.00366, the present text uses 1/273. The critical temperature moves from 32.36° to 32.44°. State the value in each script.
3. *Cagniard de la Tour's degrees* are Réaumur. 150 is 187.5 °C. His supplement of 1822 has 160 (200 °C). Van der Waals uses 187.5.
4. *Andrews's critical volume* 0.0066 and the manometer pressure 73 (corrected about 70) are period values. Do not mix them with later critical constants.
5. *Table of p. 77.* The machine text has wrong digits. The image gives 0.00955, 0.00275, and $b=0.0025$ at 0.012716.
6. *N10 p. 258* prints "(3/2) $b_g$ = 2.125". The next line and the factor $\sqrt2$ show $3/\sqrt2=2.121$. Then $3/(8\sqrt2)=0.2652=1/3.77$.
7. *Words later than the act:* spinodal, binodal, metastable, exponent, reduced (1880), Boyle temperature, inversion curve. Say "now called". O08 uses "Boyle-point".
8. *Sign of the virial.* Maxwell reckons attraction positive. $\sum_{i<j}$ against his double sum: factor.
9. *Maxwell's numbers 8 and 17* have no printed derivation. His logarithm must not be used above $\eta\approx0.1$.
10. *Equal areas is not proved by the cycle.* Do not write "Maxwell proved". Write "argued". The complete proof is for a model with one free-energy function.
11. *Two rules with Maxwell's name.* Early editions of the *Theory of Heat* (after Clausius): greatest difference of energy. Lecture of 1875: equal areas. The first has been read here only through Clausius.
12. *Clausius* read his paper on 19 September 1879; the print is of 1880. Van der Waals credits both men. No document read here says who told whom.
13. *Interval of $J$.* The lower end is $\max(p_1,0)$. For $T_r\le27/32$ the volume of the vapor goes to infinity there.
14. *Theorem or measurement.* 26.8-A is about equations. "All substances have the same reduced curve" is false as a theorem.
15. *Onnes.* 4.3 is an instrument reading; 4.5 K is an estimate. "2 or 3 atms" is an inference from $b$. No sentence may say that the law predicted 4.2 K. The first appearance escaped observation.
16. *The showing of helium to van der Waals* has no date. Do not put it on 10 July 1908. The photograph has three dates.
17. *Life.* Mother: van den Burg or van den Berg. Deventer 1864 or 1865. Mixtures 1889, 1890 or 1891. English translation 1888 or 1890. The pause in publication is a report of Kox, and the communication of 1889 limits it. Use the safe forms of `late-waals.md`.
18. *Gibbs's treatises* came to van der Waals by his own memory of 1910. No letter is known here.
19. *Reader text has no source codes.* The present notes contain codes of the form 26:L-C26-52. They must go.
20. *US spelling.* The present text has "vapour", "neighbours", "defence", "metres", "litres". Quotations keep their own.
21. *Priority.* "First", "only", "never" need a proof. Van der Waals writes himself "voor zoover mij bekend is" on pp. 80 and 111. Quote that.
22. *Absolute words on proofs of 26.7-D.* The closed form is known in the later literature. No claim that it is new.

## B9. Drawings

| No. | Section | What it shows | Data |
|---|---|---|---|
| B-1 | 26.5 | Plane $(T_r,p_r)$: region with three volumes between the two branches, end point, crossing of $p=0$ at 27/32, and the coexistence curve in it | (26.248), Table A |
| B-2 | 26.5 | Minimum of $pv$ and border of cooling in one plane, with end points 27/8, 27/4, and the points of helium at 15 K and air at 15° | 26.5-C, D; $p_r$ on a linear scale to 9 |
| B-3 | 26.5 | Value of $b$ against volume from the table of p. 77, four temperatures, with a line at $2b$ | T73 p. 77, 30 points |
| B-4 | 26.6 | Three functions of $\eta$ from 0 to 0.12: Maxwell's logarithm, constant $b$, first-order line of slope 4 | (26.312) to (26.315) |
| B-5 | 26.6 | Andrews: pressure of first liquid and of last liquid against temperature for the mixture 1 : 3.43, with the pure substance | A86 p. 468, A75 p. 385 |
| B-6 | 26.7 | $D(v)=f-$ line at $T_r=0.9$: two contacts, two turning points of $D'$ | 26.7-C |
| B-7 | 26.7 | $J(P)$ for $T_r=0.9$ and 0.8, with lower ends $p_1$ and 0 | 26.7-B |
| B-8 | 26.7 | Carbon dioxide: calculated and measured pressures, and the greatest pressure of the loop | Table B |
| B-9 | 26.8 | Time line of 10 July 1908 with pressure and temperature readings | O08 pp. 179–182 |

Fig. 26.15 stays. All present pictures stay. Good candidates to add from the cache: T73 p. 77 or p. 86; A86 p. 465 (isotherms of the mixture) and p. 468; M74 p. 480; Plates II and III of O08, if they are in the PDF. If the number of drawings must be smaller, keep B-1, B-2, B-4, B-6, B-8.

## B10. Source work in one list

**Needed.**
1. A86 pp. 457–471 and A75 pp. 383–393 on images (26.6, 26.7). They are open at the Internet Archive.
2. Maxwell, *Theory of Heat*, early edition p. 125 and fourth edition, 1875 (26.7).
3. T73 pp. 63–66 and 71–75 on images (26.5). They are in the cache.

**Good to have.** Regnault 21 and 26; Cailletet 1870; Joule and Thomson's values; Sydney Young; the passage on units in Mendeleev 1875; Lorentz 1881; Boltzmann's third coefficient; Lekner 1982; *Les Prix Nobel en 1910*; Communications 23 and 102a; van Delft; later values for helium.

If a "needed" document is not open, the section is still possible. The text then names the second-hand source.

## B11. Lengths

| 26.5 | 26.6 | 26.7 | 26.8 | Sum |
|---|---|---|---|---|
| 8,000 | 5,800 | 7,500 | 6,500 | 27,800 |

The numbers are estimates from the content. A shorter section with all its proofs is correct.

## B12. Faults in the present text to correct

1. 26.6 leaves the result of the nitrogen experiments open. They were printed in 1875 and 1886 (A75, A86).
2. 26.7 does not name the premise of one free-energy function, and does not give the lower limit of $J$ for $T_r\le27/32$.
3. 26.7 says "There are just three stationary points, so the two equal outer minima are global". This compares homogeneous states only. The inequality for mixtures is missing.
4. 26.5 leaves out T73 §§37–47 (fits), §52 (zero pressure), §§55–60, §§70–72 on cooling and §76 on temperature.
5. 26.8 derives the cooling quotient without T73 §71, where van der Waals derived a formula and compared it with Joule and Thomson.
6. 26.7 and 26.8 name Clausius only as credited by van der Waals. C80 pp. 355–357 has his argument.
7. Notes to 26.6 and other sections contain internal source codes. Notes 267-2 and others say "episode" where the book says "section".
8. British spelling in the text of the book: 26.5 to 26.8 have it in many lines.
9. Note 268-8 uses the English translation. The original print is German (*Les Prix Nobel en 1910*).
10. Problems 5 to 8 and their solutions cite (26.365) and (26.367). The numbers change.

## B13. The join from 26.8 to 27.1

26.8 ends with: one substance; two volumes that share the pressure, the temperature and the same $f+p_sv$; the boundary seen in glass. Chapter 27 opens in 1873 with a diagram whose areas are heat and work, so the time goes back 37 years. The last paragraph must say this. Three connections have documents:
- M75 p. 359: Maxwell names Gibbs's surface on the same page as the equal areas.
- N10 p. 263: van der Waals says that Gibbs sent his treatises, and that he used the minimum of the free energy at given temperature and volume.
- Theorem 26.7-C is the case of one variable of the theorem in 27.2.

The question that passes to chapter 27: *Two volumes can share a pressure. What must two phases share if they can also exchange their components?* Keep the present last sentence in this sense. Do not say that Gibbs's work follows from van der Waals or from Maxwell; the papers of 1873 are earlier than the lecture.
