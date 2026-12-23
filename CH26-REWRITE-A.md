# Chapter 26, rewrite plan, part A: sections 26.1 to 26.4

Date 2026-12-23. Internal plan, no reader text. Part B (26.5 to 26.8) is `CH26-REWRITE-B.md`. This plan replaces the old plan for these four sections. `ch26/BRIEF.md` stays the rule book for writers.

## 1. Page rules for the four sections

**Rule for the evidence status in this plan.** "IMG" = this planner read the page image on 2026-12-23. "IMG-r" = a report of 19 December read the image. "MT" = machine text only. No MT number, formula or quotation goes into the chapter without the image. "EST" = this planner's estimate with constants typed from memory. An EST number does not go into the chapter before the script takes its constants from a named, opened source.

### Short names, files and page offsets

ROOT of the cache: `~/AppData/Local/Temp/claude/s/ch26/`

| Short name | Source | File in the cache | Printed page to file page |
|---|---|---|---|
| A69 | Andrews, *Phil. Trans.* 159 (1869), 575–590, Plate LXIII | `coexistence/andrews.pdf`; MT `andrews.txt` | PDF = p − 574; plate = PDF 17 |
| AM | *Scientific Papers of the late Thomas Andrews* (1889), memoir by Tait and Crum Brown | MT `coexistence/amemoir_djvu.txt`; `memo63.jpg`, `memo64.jpg` | archive.org `cu31924012212019`; n63 = p. liv |
| CL | Clausius, *Annalen* 141 (1870), 124–130 | `equation/c124.jpg` to `c130.jpg` | archive.org `sim_annalen-der-physik_1870_141_9`; leaf = p + 17 |
| JT70 | J. Thomson, *Nature* 2 (1870), 278–281 | `coexistence/jtnature.pdf` | PDF = p − 277 |
| JT71 | J. Thomson at Edinburgh, *Nature* 4 (10 Aug 1871), 291 | `coexistence/jt_baas.pdf` | PDF 11 |
| JTR | J. Thomson, *Proc. Roy. Soc.* 20 (16 Nov 1871), 1–8, first print | not in the cache; archive.org `proceedingso20187172roya` | p. 4 = n21, p. 7 = n24 |
| JTC | J. Thomson, *Collected Papers* (1912), with biographical sketch | `coexistence/t276.jpg` to `t306.jpg`; `late-planA/n428.jpg` to `n437.jpg`; MT `coexistence/jtreprint_djvu.txt` | archive.org `collectedpapersi00thomrich`. Leaf = p + 112 for pp. 277–306. **Leaf = p + 109 for pp. 321–327.** Roman lxxi = n76 |
| TH (= T73 in part B) | Van der Waals, thesis, Leiden 1873 | `equation/leiden.pdf` | PDF = p + 12; preface V–VI = PDF 9–10; plate = PDF 149 |
| TH-ETH | The same, copy of ETH Zürich, public domain mark | `images/eth-thesis.pdf` | other offsets: p. 56 = PDF 69, plate = PDF 150. Use it for pictures |
| M61 | Mendeleev, *Annalen der Chemie* 119 (1861), 1–11 | `mendeleev/m61_01.jpg` to `m61_11.jpg` | archive.org `annalenderchemi26liebgoog`; leaf = p + 11 |
| M70 | Mendeleev, *Annalen* 141 (1870), 618–626 | `mendeleev/m70_618.jpg` to `m70_626.jpg` | archive.org `sim_annalen-der-physik_1870_141_12`; leaf = p − 481 |
| R-… | Reports in `.ignore/step6/ch26/`: `ch26-coexistence.md`, `ch26-equation.md`, `ch26-mendeleev.md`, `ch26-lives.md`, `late-waals.md`, `late-science.md`, `late-andrews.md` | | |

**Links in notes.** Archive.org: `https://archive.org/details/<item>/page/n<leaf>`. Thesis: the Leiden PDF with `#page=<PDF page>`. Give the printed page and the file page. A JSTOR or Gallica scan is a text support only, never a picture.

**Form of a section.** One question at the start, in the words of a dated document. Then numbered steps with "####" headings: each numbered item in "4. Outline" below is one such heading (`#### 1. A sentence in a textbook, 1863`). No fixed "Situation / Work / Consequence" labels inside the text if they repeat what the headings say. The last paragraph gives the next question.

**Three layers for each theorem.** (1) The author's argument, with pages. (2) Its gap, named. (3) The modern proof, marked "this book's step", with all premises before the first line. The present text often puts these three in one paragraph.

**Measured finding.** Four items, each with its label: measurement equation, data, inference, uncertainty. If a part of the uncertainty was not printed, say which part.

**Scripts.** One script for each section: extend `code/ch26/ep261_measurements.py`, `ep262_virial.py`, `ep263_branches.py`, `ep264_covolume.py`. Each number of the section comes from the script. The 83 rows of Andrews are in `code/ch26/step6-checks/coexistence/andrews1869.csv`.

**Tags.** 26.1 = 1 to 60, 26.2 = 61 to 120, 26.3 = 121 to 180, 26.4 = 181 to 240. **(26.122) is frozen**: number, content and symbols. Displays before it in 26.3 are (26.121), (26.121a), (26.121b) and so on. Other chapters cite only (26.122) and (26.243) by number (searched on 2026-12-23). Inside the chapter, sections 26.6 and 26.7 cite (26.182), (26.186) and (26.123), and the notes cite (26.4), (26.121), (26.123), (26.125), (26.181), (26.182), (26.184), (26.187). These keep their content. The other tags can change.

---

## 2. Section plans

### 26.1 Belfast, 1861–1869. Where a surface stops

**1. Keep.** The reference volume (26.1), the comparator (26.2), the conversion (26.3), the worked reduction (26.4). The table of 83 rows. The reading that the plateau is a statement on a mixture. The remark on the slip "no change of volume", A69 p. 582. The two ordinates of Table I that differ from the recomputation. Mendeleev's water volume (26.6) and ether densities (26.7). Figures 26.1 to 26.4.

**2. Gap list.**
- *Error analysis is two numbers.* The text has the reading error 0.0088 and the reference volume 0.0154. It does not give the derivative for each input, does not separate random from systematic parts, and does not give directions.
- *The coefficient of expansion.* The text does not show that it cancels almost completely when the reference and the compressed gas have nearly the same temperature.
- *Compressibility of the comparator air.* The text says "not corrected". It omits the two figures that Andrews gives on p. 579, and the equation that would correct the pressure.
- *Trace of air in the carbonic acid.* The text says "attributable in part". Andrews makes a calculation on p. 582. The text does not check it against his own rows.
- *What was measured as the critical temperature?* The text names three optical trials. It does not ask which filling makes the surface disappear inside the tube, nor what the table alone can exclude. This is the largest gap.
- *Between 73.83 and 75.40 at 31.1 °C there is no row.* The text says "the steep curve was continuous to the resolution". The table cannot support this: a short horizontal piece could stand between two rows. Only the optical observation excludes it.
- *Forerunners.* Cagniard de la Tour, Faraday, Thilorier, Regnault and Natterer have one line or none.
- *Path around the critical point.* It is described, not proved. The proof belongs to 26.3. Here give only the operation and its status: Andrews printed no readings along it.

**3. History left out.**
- A69 p. 575 (MT): Cagniard de la Tour, Faraday 1823 and 1845, Thilorier, Regnault, Pouillet, Natterer to 2790 atm.
- Cagniard de la Tour, *Annales* 21 (1822), from p. 127, and 22 (1823), from p. 410 (R-late-andrews, page images). P. 127: he reasons that the expansion of a volatile liquid must have a limit. Pp. 128–129: alcohol, about 2/5 of the tube, disappears at about twice its volume; on cooling "un nuage très-épais". Ether 37 to 38 atm, alcohol 119 atm; 160 and 207 degrees Réaumur (200 °C and 258.75 °C). The note of 1823 gives ether 150 °R (187.5 °C) and carbon disulfide 220 °R, about 78 atm. The two values for ether disagree in his own prints.
- Faraday, *Phil. Trans.* 135 (1845), p. 171 (R-late-andrews, page image): he states that above Cagniard de la Tour's temperature an increase of pressure is not likely to convert the gas into a liquid, "except perhaps one exceedingly great". P. 166 (MT): "at about 90°" (Fahrenheit) the state comes on with carbonic acid. So an estimate of 32 °C was in print 24 years before Andrews's paper.
- Miller, *Chemical Physics*, 3rd ed. (1863), pp. 328–329 (R-late-andrews, page image): Andrews's letter, 88 °F. The wording that Andrews quotes in 1869 differs from Miller's print. Quote Miller from Miller.
- AM pp. xxvii–xxviii (MT): the work on compression started about 1860, with Tait; the first method (electrolysis in closed vessels) was given up because of explosions. P. lii (R-late-andrews, image): a skilled mechanic made the metal parts; Andrews made and calibrated the glass.
- Andrews 1875 (*Scientific Papers* p. 385, `coexistence/andrews-sp385.jpg`, IMG): seven pressures of liquefaction, air manometer, from 0° 35.04 atm to 28.30° 70.39 atm. 26.7 owns the table (Table B). In 26.1 one sentence: interpolation (log p against 1/T) gives 48.99 atm at 13.09° and 60.03 at 21.46°; the table of 1869 has 48.89 at the start of liquefaction and 60.05. Andrews makes the same comparison: "I have been gratified to find that the two results (for 13°·09 and 21°·46) recorded in my former paper are in close agree-" (the sentence continues on p. 386: open it). Both sets use a gas manometer without correction, so the agreement tests repeatability, not the true pressure.
- Andrews's second Bakerian lecture, 1876, p. 426 (MT): "It is with regret that I am still unable to give the true pressures which correspond to the indications of the air-manometer." Use it in outline item 5.
- A69 p. 576 (IMG): gas flow through the capillary under two meters of water; 24 hours of flow; residue 1/500 to 1/1000 of the volume. A69 p. 577 (IMG): two reference volumes "usually agreed to less than 1/1000 part".
- A69 p. 586 (MT): a tube burst during the series at 48.1 °C.
- A69 p. 588: "a molecular force of great attractive power". P. 589: definition of vapor and gas by the critical point; the solid–liquid question, with James Thomson's name.
- AM p. xxxi (MT): letter to Mrs. Andrews: "I really begin to think that Dame Nature has at last been kind to me, and rewarded me with a discovery of a higher order than I ever expected to make." The date is not in the lines read.
- AM pp. xx–xxi (MT): marriage in 1842 to Jane Hardie Walker; Faraday's letter of 1843 on rewards. AM p. xxxiii–xxxiv: he resigned on 10 October 1879.
- AM pp. lviii–lix (MT): reconstruction of a later apparatus with a *series* of air tubes. Each new tube starts where the last one ended. This would give true pressures without the law of air. It answers the gap that he names on p. 578.
- JTC p. lxii (MT): William Thomson to James, Largs, 4 March 1870, on the printed lecture: "I am very glad indeed that it is now out. It will make an era in science."
- JTC pp. lix–lx (MT): Purser's speech, printed 8 January 1902, on Andrews and James Thomson in one college. The text is a recollection; mark it R.
- JTC p. 320 and Fig. 2 (IMG of p. 321, MT of p. 320): in notes dated 6 June 1862 James Thomson writes that Andrews's experiments show "a certain superior limit of temperature" for carbonic acid. His sketch has the marks 29, 30, 31, 32 centigrade. So the superior limit is in Thomson's notes of 1862. Cautions: the editors of 1912 print the dates in brackets, and a part of the notes is a fair copy of 1868 (see 26.3).
- Life of Andrews: use R-late-andrews section 1 and `LIVES.md`. Born Belfast 19 December 1813, son of a linen merchant; chemistry at Glasgow under Thomas Thomson, 1828; Dumas's laboratory in Paris, autumn 1830; Dublin; M.D. Edinburgh 1 August 1835; physician and teacher of chemistry in Belfast; Queen's College from its opening in 1849; ozone with Tait to 1860. Memoir p. x (image, reported letter of 1828): "a modest, silent boy, who had a great capacity for general knowledge". Memoir p. xxxv (image): the authors saw him heat tubes half full of carbonic acid in a flame "till the liquid entirely disappeared". Died 26 November 1885 (Memoir p. xxxv; the Irish biography prints 25/6 November).
- Thilorier 1835 (R-late-andrews, web transcription): liquid carbonic acid goes from 20 to 29 volumes between 0 °C and 30 °C, and a tube two thirds full at 0 °C is completely full at 30 °C. This is case (i) of Statement 5, printed 34 years before Andrews. Check the number against the modern densities before use.

**4. Outline.** Question at the start: *what does the vanishing of a visible surface measure?*
1. *A sentence in a textbook, 1863.* Miller's extract, 88 °F, 300 or 400 atmospheres. Andrews and the college; J. Cumine of Belfast made the first apparatus (A69 p. 578, IMG-r).
2. *Liquids that vanished upward.* Cagniard de la Tour 1822, Faraday 1823 and 1845, Mendeleev 1861. Two directions of approach.
3. *Two tubes and one screw.* Filling, marks, weighing, U-tube. (26.1) to (26.4).
4. *How good is the pressure?* Sensitivity theorem, table of contributions, two systematic parts.
5. *A pressure that is not a pressure.* Correction equation for real air; Andrews's two figures; his later plan for a series of tubes.
6. *Thirteen degrees: a line that should be flat.* Trace of air, calculation, comparison with the rows.
7. *Thirty-one degrees: no surface.* The gap between two rows; secants; what the table can exclude.
8. *Which temperature did three trials measure?* Theorem of the closed tube.
9. *Mendeleev's tube.* Volume, meniscus, density, *absolute Siedetemperatur*. His criterion (cohesion and latent heat zero) against Andrews's (no surface).
10. *Fifty degrees and 150 atmospheres.* The path as an illustration. His words, p. 587: "distant stages of a long series of continuous physical changes".
11. *A quarrel over names.* Gas and vapor, p. 589. Question for 26.2: the same wall holds both; what do the molecules do against it?

**5. Statements, proofs, equations and checks.**

*Statement 1 (sensitivity).* Let $C$ be the capacity to the mark, $H=h-d$ the reference pressure in mm, $t_0$ the reference temperature, $t$ the reading temperature, $V$ the compressed volume. Then
$$r=\frac{CH(1+\alpha t)}{760\,V(1+\alpha t_0)}-\frac{\Delta h}{760}.$$
Proof: put (26.1) in (26.3). With $r_{\rm a}$ for the first term: $\partial r/\partial V=-r_{\rm a}/V$; $\partial r/\partial C=r_{\rm a}/C$; $\partial r/\partial t=r_{\rm a}\alpha/(1+\alpha t)$; $\partial r/\partial\Delta h=-1/760$; and
$$\frac{\partial r}{\partial\alpha}=r_{\rm a}\left(\frac{t}{1+\alpha t}-\frac{t_0}{1+\alpha t_0}\right),$$
which is zero for $t=t_0$. Andrews does not print $t_0$ for this example.

Numbers for the example (recomputed; $r_{\rm a}=48.039$, corrected 47.805):

| Input | Change | Change of $1/\delta$ in atm | Kind |
|---|---|---|---|
| Length of the air column, 272.9 mm | 0.05 mm | 0.0088 | reading limit, A69 p. 578 |
| Reference volume 0.3123 | 0.0001 | 0.0154 | half the difference of two values; not a standard deviation |
| Reference volume | 1/1000 | 0.048 | his general limit, p. 577 |
| Air temperature | 0.1 K | 0.0169 | assumed size; he prints none |
| $\alpha$ | 0.000005 | 0.0025 at most ($t_0=0$) | cancels for $t=t_0$ |
| Mercury difference | 0.05 mm | 0.00007 | reading limit |
| Capillary difference, 7 mm | the whole correction | 0.0092 | systematic |
| Glass expansion under pressure | relative $1.9\times10^{-4}$ | 0.009 (EST) | systematic, never corrected |

Do not add them in quadrature: some are limits, some are systematic.

*Statement 2 (true pressure).* Premises: fixed amount of dry air; one temperature $T$; $Z=pV/nRT$ known. Then $p_{\rm air}/p_0=(V_1/V)\,Z(p_{\rm air},T)/Z(p_0,T)$, where $V_1$ is the volume at $p_0$ and $T$. Proof: write $pV=nRTZ$ twice and divide. If $Z(p)<Z(p_0)$, the comparator reads too high.
Data of the period:
- Andrews pp. 579–580 (MT): Regnault, "a little more than one-fourth of an atmosphere" too high at 20 atm; Natterer, about one atmosphere at 107 atm. So $Z\approx0.987$ at 20 atm and 0.991 at 107.
- Natterer 1855, p. 445 (R-late-andrews, page image): his table for air has 96/96 and 106/107. No temperature is printed.
- Amagat, *Annales de chimie et de physique* (5) 19 (1880), p. 375 (R-late-andrews, page image), $pv$ of air: 26968 at 31.67 atm, 26908 at 45.92, 26791 at 59.53, 26789 at 73.03, 26778 at 84.21, 26792 at 94.94, 26840 at 110.82. The table starts at 31.67 atm, so the link to 1 atm needs Regnault.

Result of the source agent: $Z=0.982\pm0.009$ from 46 to 111 atm, so the reading is 1 to 3 percent too high, and 75 atm means $73.6\pm0.7$ atm. EST of this planner with modern virial coefficients: too high by 0.73 atm at 48.9 (1.5 percent), 1.01 at 60.05, 1.31 at 73.3, 1.8 at 107. The two agree within the stated interval. Neither value goes into the text as a correction of the table: print the interval and its three sources.

*Statement 3 (trace of air).* Premises: the air fraction $y$ is a volume fraction at one atmosphere; the air is an ideal gas; it stays in the vapor space; the vapor of carbonic acid keeps its density; the liquid volume per unit mass is constant, $l_{\rm liq}=37.8$. Start of liquefaction: $l_0=220.3$, $1/\epsilon_0=80.96$, proxy 48.89. With $x=(l-l_{\rm liq})/(l_0-l_{\rm liq})$ for the vapor fraction,
$$p(x)-p(1)=\frac{y}{\epsilon_0}\left(\frac1x-1\right)p_0.$$
Proof: the air alone fills $yV_1$ at $p_0$; now it fills $xV_{\rm start}=x\epsilon_0V_1$.

| $l$ | $x$ | Andrews | $y=1/500$ | $y=1/1000$ |
|---|---|---|---|---|
| 168.2 | 0.715 | 49.00 | 48.95 | 48.92 |
| 125.5 | 0.481 | 49.08 | 49.07 | 48.98 |
| 92.7 | 0.301 | 49.15 | 49.27 | 49.08 |
| 66.3 | 0.156 | 49.28 | 49.76 | 49.33 |
| 52.0 | 0.078 | 49.45 | 50.81 | 49.85 |
| 46.3 | 0.047 | 49.63 | 52.20 | 50.55 |

Inference: at $l=92.7$ the observed rise 0.26 atm is between 0.19 and 0.38. At $l=168.2$ the observed rise 0.11 is higher than both predictions (0.06 and 0.03). For the last three rows the model gives too much; the premise "no air in the liquid" then fails. Andrews says that the liquid absorbs the air, p. 582. His own estimate uses 1/10 atm for the partial pressure, because he takes 50/500 (pressure times fraction). The measured compression at the start is 80.96, so the model gives $80.96/500=0.162$ atm.

*Statement 4 (secants).* By the mean value theorem, a differentiable isotherm has, between two neighboring rows, a point where $-dp/d\ln l$ equals the quotient of the differences. Smallest quotient in each table, in atm: 13.1 °C: 0.23; 21.5 °C: 0.57; 31.1 °C: 2.71 (rows 73.83 and 75.40); 32.5 °C: 4.67; 35.5 °C: 12.2; 48.1 °C: 35.0. These are upper bounds for the smallest slope. They do not exclude a shorter plateau between two rows. Result: the table separates 21.5 °C from 31.1 °C; only the eye decides at 31.1 °C.

*Statement 5 (closed tube).* Premises: one pure substance; two-phase equilibrium at each $T<T_c$; $\rho_l(T)$ continuous and strictly falling, $\rho_v(T)$ continuous and strictly rising, common limit $\rho_c$ at $T_c$; gravity and glass expansion neglected; fixed mean density $\bar\rho$. Liquid volume fraction
$$\varphi(T)=\frac{\bar\rho-\rho_v}{\rho_l-\rho_v}.$$
(i) If $\bar\rho>\rho_c$, there is one $T^*<T_c$ with $\rho_l(T^*)=\bar\rho$; the surface leaves the tube at the top at $T^*$. (ii) If $\bar\rho<\rho_c$, there is one $T^*<T_c$ with $\rho_v(T^*)=\bar\rho$; the surface leaves at the bottom. (iii) If $\bar\rho=\rho_c$, two phases exist for all $T<T_c$, and the surface vanishes inside the tube only at $T_c$. If $[\tfrac12(\rho_l+\rho_v)-\rho_c]/(\rho_l-\rho_v)\to0$, then $\varphi\to\tfrac12$. Proof: mass balance gives $\varphi$; the intermediate value theorem and strict monotony give $T^*$ and its uniqueness; for (iii) $\rho_v<\rho_c<\rho_l$, and $\varphi=\tfrac12-[\tfrac12(\rho_l+\rho_v)-\rho_c]/(\rho_l-\rho_v)$.
Consequence: every wrong filling gives a temperature that is too low, never too high. EST from a modern density equation for CO₂: a filling 10 percent away from $\rho_c$ gives 0.06 K too low; 20 percent 0.42 to 0.44 K; 30 percent 1.3 to 1.5 K; 50 percent 5.4 to 6.7 K. Andrews could change the volume at a fixed temperature, so he could search for the filling. Cagniard de la Tour had a fixed filling in each sealed tube. Later values (R-late-andrews): Amagat 1892, 31.35 °C; Suehiro and others 1996, 304.18 K = 31.03 °C with 0.04 K uncertainty (from the NIST list). Andrews is 0.43 K and 0.11 K below them. Impurity in the sample can also move the value; no print gives its size. The two causes cannot be separated from his print.

*Hypothesis test, in words.* H1: "30.92 °C is the temperature above which no filling shows a surface." H2: "it is the temperature at which the surface vanished in the fillings that he used." The print supports H2. H1 needs Statement 5 plus a search over fillings; he does not describe such a search with numbers.

*Tags in order:* (26.1) reference volume; (26.2) comparator; (26.3) conversion; (26.4) worked reduction; (26.5) $r$ in all inputs; (26.6) its derivatives; (26.7) table of contributions; (26.8) air correction with $Z$; (26.9) vapor fraction; (26.10) pressure rise by air; (26.11) secant; (26.12) $\varphi$; (26.13) $T^*$; (26.14) limit ½; (26.15) Mendeleev's meniscus and volume; (26.16) ether densities; (26.17) Mendeleev's definition as three vanishing quantities.

*Script:* all tables above; all 67 ordinates; 87.656 °F; Mendeleev 1.97289, 1.9793, 0.60853, 0.60817.

**6. Pages to open and source work.**
- Open again: A69 pp. 575–590 (only 576 and 577 are IMG here); M61 pp. 1–11; JTC pp. 318–320 (n427 to n429); AM pp. xx, xxi, xxx, xxxi, li, lii, lviii, lix. Find the leaf from n63 = p. liv.
- Good to have: Regnault's own memoir on the compressibility of air (link from 1 to 20 atm), and a modern equation for air. Amagat 1880 is found.
- NEEDED: a modern equation for carbon dioxide (Span and Wagner, *J. Phys. Chem. Ref. Data* 25, 1996, p. 1509, from general knowledge): $T_c$, $p_c$, $\rho_c$, coexisting densities.
- Open before a quotation (links in R-late-andrews, section 3): Cagniard de la Tour 1822 and 1823; Faraday 1845, pp. 155, 166, 171; Miller 1863, pp. 328–329; Andrews 1876, pp. 426–427.
- Good to have: British Association report 1861, *Sections*, p. 76. Thesis pp. 87–89 (MT) has Cagniard's values: ether 187.5 °C and 37.5 atm; carbon disulfide 262.5 °C and 78 atm; alcohol 256 °C and 119 atm.

**7. Expected length:** 6,500 words without the table of 83 rows.

### 26.2 Bonn, 13 June 1870. An average that needs no orbit

**1. Keep.** $I$, its two derivatives and the finite-time identity (26.61) to (26.64). The bound (26.65). The oscillator on an incomplete period (26.66). The pair signs (26.67), (26.68). The work identity (26.69), (26.70). The wall term (26.71). The pressure relation (26.72). The remark on the printed "X dy" (CL p. 126, IMG: the display has "X dx + X dy + Z dz"). Figure 26.5.

**2. Gap list.**
- *Clausius's own proof is not shown as his.* He works with $d^2(x^2)/dt^2$ for one coordinate, multiplies by $m/4$, integrates from 0 to $t$ and divides by $t$ (CL p. 129, IMG). Print his four lines, then the vector form as this book's step.
- *What he states and does not prove.* $\tfrac32pv$ for the external virial: CL p. 128 has "läßt sich sehr einfach ausdrücken" and no derivation. Van der Waals supplies two in 1873 (TH pp. 8–10, IMG). The present text gives the modern derivation without this history.
- *Convergence.* The text says that bounded motion does not assure convergence. It gives no example. A counterexample is necessary.
- *Homogeneous forces.* The case $\langle K\rangle=(k/2)\langle U\rangle$ is missing, with the planet that Clausius names on p. 124.
- *Origin.* The text shows invariance for the pair term only. The wall term needs zero net force.
- *Hard wall.* The impulse limit is described in words. The one-particle calculation is missing.
- *Sampling step.* Clausius p. 128: innumerable atoms move irregularly, but in essentially equal circumstances, so all phases occur at the same time. Name this premise. Then give a form that needs another premise: the canonical average.
- *Pair distribution.* It appears only in 26.4. Its definition and the pressure formula belong here.
- *No exact many-body example.* Hard rods on a line give one.

**3. History left out.**
- CL p. 124 (IMG): the aim. In 1862 he set up the statement that the effective force of heat is proportional to the absolute temperature. He was convinced "im Voraus" that a mechanical theorem must exist that explains it. So the paper is a part of the search for a mechanical second law. TH p. 3 (IMG) says the same: Clausius gave the formula to prove the second law, "hier" it serves another purpose.
- CL p. 127 (IMG): the word *Ergal*, from the Greek for work. He places two statements side by side: the sum of living force and ergal is constant; the mean living force equals the virial. Footnote: why he rejects *Kraftfunction*.
- R-late-science: English translation in *Philosophical Magazine*, series 4, vol. 40, from p. 122, made from "a separate impression communicated by the Author" (IMG by that report). So the theorem was in English in 1870. Longer paper: *Annalen* 142, from p. 433.
- Riecke 1888, p. 31 (IMG by the report): in 1870 Clausius led a volunteer corps of Bonn students for the wounded, was at Mars-la-Tour and Gravelotte, and brought home a serious injury of the knee, "an deren Folgen er jahrelang litt". The lecture is of 13 June; the battles were in August (general knowledge, needs a source). Do not connect the two. Do not write "wounded in battle": the print does not say how the injury occurred.
- Life in one paragraph with references: Zürich 1855, married Adelheid Rimpau 13 November 1859, Würzburg 1867, Bonn 1869. Details are in chapters 14, 17 and 20.
- *Not found:* who heard the lecture. The minutes of the society were not opened.

**4. Outline.** Question: *what can mechanics say about a motion that never repeats?*
1. *A society for nature and medicine.* 13 June 1870; Clausius in his first year or so at Bonn; what he wanted (p. 124).
2. *Four lines for one coordinate.* His proof.
3. *What "stationary" buys.* Finite time, period, bound. The oscillator on a short window.
4. *Bounded is not enough for a mean.* Counterexample.
5. *A planet, a spring, a molecule.* Homogeneous potentials.
6. *Virial and ergal.* The two words; two theorems side by side; X dy.
7. *The wall.* Three derivations: pyramids and Green (van der Waals 1873), divergence, one particle that hits a hard wall.
8. *Pairs.* $\tfrac12\Sigma r\varphi(r)$; sign; pressure relation.
9. *From one trajectory to many molecules.* His premise. The canonical version. Same formula, other premise.
10. *How often is a pair at distance r?* Pair distribution and the pressure integral.
11. *A gas on a line.* Hard rods: a complete check.
12. *After the lecture.* Translation, the war, the knee. Question for 26.3: the theorem holds in liquid and gas; which states exist?

**5. Statements, proofs, equations and checks.**

*Theorem 1 (finite time).* Premises: $N$ masses, inertial frame, positions twice differentiable on $[0,\tau]$. Then (26.64). Proof: product rule, Newton, integrate, divide by $4\tau$.

*Theorem 2 (three cases for the endpoint).* (a) Period $P$: zero for $\tau=nP$. (b) $|\mathbf r_i|\le L_i$, $|\dot{\mathbf r}_i|\le U_i$: at most $\sum m_iL_iU_i/\tau$. (c) The difference tends to zero if and only if $\dot I(\tau)/\tau\to0$. A bounded $\dot I$ is sufficient; velocities need not be bounded one by one. Warning: attraction without a core can break the velocity bound.

*Counterexample.* $x(s)=A(s)\cos\omega s$ with $A=1$ on $[4^n,2\cdot4^n)$ and $A=2$ on $[2\cdot4^n,4^{n+1})$, joined smoothly in unit time. Force $F=m\ddot x$, bounded. Mean of $K$ in units $m\omega^2$: at the ends of the blocks with $A=2$ it tends to $\tfrac34$, at the ends of the blocks with $A=1$ to $\tfrac12$. Proof: a geometric sum gives weights 2/3 and 1/3 for the last and the other amplitude; $\tfrac23\cdot1+\tfrac13\cdot\tfrac14=\tfrac34$; $\tfrac23\cdot\tfrac14+\tfrac13\cdot1=\tfrac12$. The difference of the two averages in the theorem still tends to zero.

*Theorem 3 (homogeneous potential).* $U(\lambda\mathbf r)=\lambda^kU(\mathbf r)$, bounded motion, averages exist: $\langle K\rangle=\tfrac k2\langle U\rangle$. Proof: Euler's relation $\sum\mathbf r_i\cdot\nabla_iU=kU$. Checks: $k=2$ gives equal parts; $k=-1$ gives $\langle K\rangle=-\tfrac12\langle U\rangle$. Kepler ellipse with eccentricity 0.6: $\langle K\rangle=0.5$ and $-\langle U\rangle/2=0.5$ in units $GMm/a$ (numerical integral over the eccentric anomaly).

*Theorem 4 (wall).* Premises: closed piecewise smooth boundary; mean normal traction $p$ uniform; no mean tangential traction. External virial $=\tfrac32pV$. Proof A (divergence), (26.71). Proof B (pyramids, TH p. 10): $\tfrac13r\cos(N,r)\,ds$ is the volume of a pyramid with top at the origin; sign negative if $\cos<0$; sum $=V$. Proof C (van der Waals, TH pp. 8–9): Green with $\Delta(r^2)=6$. Origin: a shift by $\mathbf a$ changes the moment by $\mathbf a\cdot\sum\mathbf F$, and the integral of $p\mathbf n$ over a closed surface is zero.

*Theorem 5 (hard wall).* One particle between walls at 0 and $L$, speed $w$: impulse $-2mw$ at $x=L$ once in the time $2L/w$. Mean of $-\tfrac12xF$: $\tfrac12L\cdot2mw/(2L/w)=\tfrac12mw^2=K$. The wall at 0 gives nothing because $x=0$ there.

*Theorem 6 (pairs).* (26.67), (26.68), (26.72).

*Theorem 7 (canonical form; this book's step, statistical premise of a later chapter).* Premises: classical particles in a box; potential energy $U$ differentiable; weight $e^{-\beta U}$; box scaled without change of shape; differentiation under the integral allowed. Put $\mathbf r_i=V^{1/3}\mathbf x_i$. Then $p=k_{\rm B}T\,\partial\ln Z/\partial V$ gives
$$pV=Nk_{\rm B}T-\tfrac13\Big\langle\sum_i\mathbf r_i\cdot\nabla_iU\Big\rangle .$$
With $\langle K\rangle=\tfrac32Nk_{\rm B}T$ this is (26.72). Difference: Theorem 1 averages over time on one trajectory; Theorem 7 averages over states. Equality of the two is an extra premise.

*Definition and Theorem 8 (pair distribution).* $\varrho^2G(r)$ = density of ordered pairs at distance $r$ in the bulk of a uniform isotropic fluid. Number of unordered pairs in a shell: $\tfrac12N\varrho\,G\,4\pi r^2dr$. So
$$p=\varrho k_{\rm B}T-\frac{2\pi}3\varrho^2\int_0^\infty r^3u'(r)G(r)\,dr .$$
Premises: pair potential, bulk without boundary part, integral convergent. This display moves here from (26.184).

*Theorem 9 (hard rods).* $N$ rods of length $d$ on a line of length $L$. Counting the free length: $Z_N\propto(L-Nd)^N$, so $p=Nk_{\rm B}T/(L-Nd)$. By the virial: in one dimension $p\,L_{\rm eff}=2\langle K\rangle+\langle\text{contact moment}\rangle$, with $L_{\rm eff}=L-d$ for the centers. Mean momentum balance of each rod makes the mean force at each of the $N-1$ contacts equal to $p$. So $p(L-d)=Nk_{\rm B}T+(N-1)dp$, the same result. Here the correction is one rod length for each rod. The factor four of 26.4 is a fact of three dimensions.

*Tags in order:* (26.61) to (26.72) keep their content, with new ones between or after: (26.65a) counterexample; (26.66) oscillator; (26.66a) homogeneous potential; (26.66b) ellipse; (26.71a) pyramids; (26.71b) hard wall; (26.72) pressure relation; (26.73) scaling of $Z$; (26.74) canonical virial; (26.75) definition of $G$; (26.76) pressure integral; (26.77) rods by counting; (26.78) rods by the virial.
*Script:* oscillator $1/4\mp1/(2\pi)$ and $-1/\pi$; means ¾ and ½ of the counterexample; ellipse; particle in a box; rods (exact fractions for $N=1,2,3$).

**6. Pages to open and source work.**
- Open again: CL pp. 124–130 (pp. 124–129 are IMG here); TH pp. 4–10.
- NEEDED: nothing for the mathematics.
- Good to have: Riecke 1888, pp. 30–31; *Philosophical Magazine* 40, pp. 122–127; *Sitzungsberichte* of the Bonn society for 1870; "Ueber verschiedene Formen des Virials" (Poggendorff *Jubelband*, 1874); a dated source for Mars-la-Tour and Gravelotte.

**7. Expected length:** 6,000 words.

### 26.3 Belfast, 1862, to Edinburgh, 1871. The part of the curve that no one can hold

**1. Keep.** Compressibility (26.121). The entropy of sample and bath (26.121a), moved behind a full list of premises. **(26.122) without any change:**
$$g'(v)=p_0-p(v,T),\qquad g''(v)=-\left(\frac{\partial p}{\partial v}\right)_T .\tag{26.122}$$
The mixture (26.123). Mendeleev's zeros (26.124) and the rounding interval (26.125). The axes warning. Figures 26.6 to 26.8.

**2. Gap list.**
- *History starts too late.* The text dates the reflex to August 1871. James Thomson's notes of 6 and 9 June 1862 already have it (item 3).
- *Forward reference.* $f_v=-p$ is taken from (26.362). Derive it here in two lines, before (26.122).
- *Premises of the stability test* are spread over the paragraph. List them first.
- *Necessary and sufficient are not separated.* Say: $g'=0$ and $g''\ge0$ are necessary; $g'=0$ and $g''>0$ are sufficient; $g''=0$ decides nothing. Examples: $g=(v-v_0)^4$ and $g=(v-v_0)^3$. Then the critical point: $p_v=p_{vv}=0$, $p_{vvv}<0$ gives $g''''>0$, so the state is a local minimum.
- *A rigid vessel.* The test uses a constant load. A reader can ask whether a rigid vessel saves the middle branch. It does not. The proof with two halves is missing.
- *Van der Waals's own instability argument* (TH p. 80, IMG) is missing. It is mechanical and needs no entropy.
- *Path around the critical point.* A verbal recipe. Give a theorem in the $(T,p)$ plane and one for constant volumes.
- *"Appears very natural to suppose".* Thomson's argument with the turning tangent (JTC pp. 283–284) is not in the text. It is a continuity argument, not a proof.
- *Capillary extrapolation.* Good. Add that $a^2$ need not stay linear: the measured range is 72 K, the extrapolation is 463.6 K, 6.4 times the range.

**3. History left out.**
- **James Thomson's notes of 1862**, JTC no. 50, pp. 318–327, "unpublished notes bearing on Andrews's experiments". Read as images: pp. 321–324, 326, 327. In the note of 9 June 1862: "Having now cut out in wood a curved surface"; he asks whether the curves "have a fold over themselves as shown by dotted curved junctions" (p. 321). Fig. 3 (p. 322) shows them. P. 323: "If the dotted curves … have a real existence, I suppose they will represent possible but *unstable* states of the fluid:— states which perhaps men cannot bring into occurrence". P. 324: the tangent turns to 90° and "would go on increasing beyond 90°"; a proposed flask experiment with steam below its boiling point.
 - *Three cautions.* (a) His fold of 1862 is drawn on curves of constant **pressure**, volume against temperature. The curves of 1871 are isotherms. (b) The dates in brackets are printed by the editors of 1912. (c) His own note, 29 March 1868 (p. 327): "This page and foregoing are mostly taken from an old scribbled temporary pencil note of some years ago". So we read a fair copy of 1868 for at least a part. Write "in notes dated June 1862, a part of them copied in 1868".
- JTC pp. 327–331, primary date 10 May 1869: "Various conversations with Dr Andrews in recent weeks"; molecular attraction in capillarity; the layer between liquid and gas passes gradually through all densities (p. 329–330, MT); equal densities at the critical point (p. 331, MT). A theory of the surface layer before 1873. Do not say that van der Waals knew it.
- Models: "cut out between June 6 and June 9, 1862" and "Cut 9th May 1869" (JTC p. 277). The second went to the Loan Exhibition at South Kensington in 1876 and to Andrews's Royal Institution lecture in 1871 (JTC p. 276, editors, MT here).
- JTC p. 282 note: how to pare the wood block with templates, as shipbuilders do. P. 284 note: his principle of 1859, the "difficulty of making a beginning of their change of state". P. 280 note: Dufour's water drops in oil to 178 °C; Donny 1846.
- The triple point: JTC pp. 288–289 (MT, heading "The triple point", 1871): three lines meet at $T$, which "may then be called the triple point for that substance". One sentence in 26.3; open the image. Do not claim priority for the word.
- Life: born 16 February 1822; vortex turbine; engineer for water in Belfast; professor at Queen's College 1857 to 1873; Glasgow 1873, chair of Rankine; sight failed from 1888; died 8 May 1892. Purser's portrait of him, JTC p. lix (R, 1902): "his ever-working brain always thinking of the causes of things". Perry's story of the refused certificate in 1870 (JTC p. li–lii, MT; writer to identify in the pages before).
- JT71: the discussion in Edinburgh, 3 August 1871, *Nature* 10 August.
- TH p. 81 (IMG): van der Waals credits Thomson through Maxwell's *Theory of Heat*, p. 125, and cites the British Association report of 1871, p. 30.
- Mendeleev's reply, M70: his own words on the priority of the idea of 1861. Use R-mendeleev.

**4. Outline.** Question: *can a curve be true where no body can be?*
1. *A block of wood in June 1862.* Notes, model, fold, "unstable". The three cautions.
2. *An engineer who thinks in surfaces.* Life to 1871; ice under pressure; shipbuilder's templates.
3. *Edinburgh and London, 1871.* The dotted curve on isotherms; the turning tangent; bumping; the proposed steam experiment.
4. *Two ways to read a figure.* Axes; (26.121).
5. *A push that runs away.* Van der Waals's mechanical argument, p. 80. Its gap: it uses one displacement and no bath.
6. *The second law asks for a minimum.* Premises, $f_v=-p$, (26.121a), (26.122). Necessary, sufficient, undecided.
7. *A rigid vessel does not help.* Two halves.
8. *Stable, but not the most stable.* Metastable states, Donny, Dufour, supersaturated vapor; mixture line (26.123). The level stays open until 26.7.
9. *Round the end of the line.* Theorem for the path; Andrews's and van der Waals's versions.
10. *St Petersburg, November 1870.* Mendeleev's reply; $a^2$; the interval. Question for 26.4: what law of force gives a fall, a rise and a fall?

**5. Statements, proofs, equations and checks.**

*Premises for stability (list them).* One mole of one substance in a homogeneous state; bath of fixed $T>0$; constant load $p_0$; only pressure work; the store of work has no entropy; the entropy of the isolated whole does not fall; $f(\cdot,T)$ twice continuously differentiable near an interior volume; surface energy neglected.

*Step (26.121b).* $f=u-Ts$; $df=du-T\,ds-s\,dT=-s\,dT-p\,dv$; so $f_v=-p$. The premise is $du=T\,ds-p\,dv$ (chapter 18).

*Theorem 1.* As in item 2. Proof by Taylor with remainder: if $g''>0$ and continuous near $v_0$, $g(v)-g(v_0)=\tfrac12g''(\xi)(v-v_0)^2>0$. If $g''<0$, every small change of either sign lowers $g$, so the total entropy can rise.

*Van der Waals's argument (period, TH p. 80).* On the rising part, a slightly smaller volume needs a smaller pressure than the load gives. So the volume falls more, "met versnelde beweging". Gap: he treats one isothermal displacement; he gives no proof that the temperature stays equal, and no statement for a body that splits.

*Theorem 2 (rigid vessel).* Fixed total volume $2v$ for two half systems of one mole each: $f(v+\delta)+f(v-\delta)-2f(v)=f_{vv}(v)\delta^2+o(\delta^2)$, and $f_{vv}=-p_v$. So a point with $p_v>0$ is unstable against a division into a denser and a rarer part. Premise: the division costs no surface energy; so it holds for parts large against the surface layer.

*Theorem 3 (path).* Let $p_s$ be continuous and strictly rising on $(T_0,T_c]$, $\Gamma=\{(T,p_s(T))\}$, $Q=(T_0,\infty)\times(0,\infty)$; no other phase line in $Q$. (i) $Q\setminus\Gamma$ is path-connected. (ii) In the strip $T_0<T<T_c$ each path from below $\Gamma$ to above $\Gamma$ meets $\Gamma$. Proof (i): from $(T_1,p_1)$ with $p_1<p_s(T_1)$ heat at $p_1$ to $T_2>T_c$; $p_1<p_s(T_1)\le p_s(T)$ on the way. Then compress at $T_2$ to $p_2>p_s(T_c)$. Then cool at $p_2$. All other points join one of these legs by a vertical line. Proof (ii): intermediate value theorem for $p-p_s(T)$ along the path. Andrews's own condition (A69 p. 587, MT): not less than 76 atm when the carbonic acid has cooled to 31 °C.
*Corollary with volumes (TH p. 93, IMG; he took it from Maxwell).* Heat at constant $v_1>v_g(T_1)$, compress at $T_2>T_c$ to $v_2<v_l(T_1)$, cool at constant $v_2$. Premises: $v_g$ falls and $v_l$ rises with $T$. Then $v_1>v_g(T)$ and $v_2<v_l(T)$ on both legs, so no second phase forms.

*Mendeleev:* 543.62 °C; 191.07 °C; interval 542.48 to 544.76 °C. Extrapolation $543.62-80=463.62$ K, fitted range 72 K, ratio 6.44.

*Tags in order:* (26.121) $\kappa_T$; (26.121a) total entropy; (26.121b) $f_v=-p$; **(26.122)**; (26.122a) necessary and sufficient; (26.122b) the quartic case; (26.123) mixture; (26.123a) two halves; (26.123b) path, three legs; (26.123c) path in volumes; (26.124) zeros; (26.125) interval. Note: (26.121a) uses $f$ only as a short name; (26.121b) comes before (26.122) in the text.
*Script:* signs on one cubic isotherm at $T=0.9\,T_c$; quartic term at the critical point; path check against a computed coexistence line; Mendeleev's numbers.

**6. Pages to open and source work.**
- Open again: JTC pp. 276–306 and 318–332; JTR pp. 1–8 (first print of 1871 for each quotation: the reprint has editorial brackets); JT71; TH pp. 80–83; M70 pp. 618–626.
- NEEDED: first print JTR, p. 4 (figure) and the whole text. The present figure 26.7 is the reprint of 1912.
- NEEDED: Maxwell, *Theory of Heat*, first edition 1871, p. 125 and the pages of the path argument. Question: which figure and which words did van der Waals see?
- Good to have: Donny 1846; Dufour 1861; the British Association report of 1871, *Sections*, p. 30; Royal Institution discourse of 2 June 1871.

**7. Expected length:** 5,800 words.

### 26.4 Leiden, 14 June 1873. Space and attraction

**1. Keep.** Title page, date and hour. The thanks to Rijke. The two arguments ($a$ from the surface layer, $b$ from the path). Equation (δ), now (26.183). The conversion to molar form. The pair calculation (26.184), (26.185). $B_2=4N_{\rm A}v_{\rm particle}$ (26.186). $a$ and $B_2\simeq b-a/RT$ (26.187). The sentence that the third term is not proved. Figures 26.9 and 26.10.

**2. Gap list.**
- *Attraction in one paragraph.* The text says "gives a force per boundary-layer molecule proportional to density". The thesis has equations (10) to (13), a bound for the error, and Laplace's integral. The proof that the bulk moment of attraction and the surface pressure agree is missing.
- *Capillarity is only named.* Chapters II and III of the thesis (Laplace's $K$ and $H$) are the reason why he began (preface). Two integrals, short to do.
- *Factor four: wrong diagnosis.* The present text says that hemisphere area and disk area are "different sampling rules" and stops. A reader infers that the factor is an accident. It is not. With the correct flux the first-order path loss is $4b_1/V$ for **every** speed law (Theorem 3). His reason was not the correct one, his value was.
- *Path to pressure.* "The thesis next assumes" is correct. The repair by the virial of collisions is missing.
- *The premise ¾.* $\ell_1=3V/(4\pi Nd^2)$ is Clausius's result for equal speeds. State the premise and derive ¾ (mean relative speed $\tfrac43$ of the speed). With Maxwell's law the factor is $1/\sqrt2$.
- *First idea.* He first thought of subtracting the molecular volume once (TH p. 48, MT). The text omits this.
- *Exact second coefficient.* The text assumes $G_\varrho\to e^{-\beta u}$ and a uniform bound. That is a premise of the size of the result. Theorem 5 proves it for a named class of potentials.
- *$K=3Nk_{\rm B}T/2$.* The text uses it for a dense fluid. State the premise: classical particles, equilibrium. Van der Waals assumed it (temperature = mean kinetic energy in liquid and gas).
- *"The derivations reach the same fourfold volume in two ways".* Say what is equal: the coefficient at first order.
- *How large is a molecule?* His Chapter X (pp. 100–106) is missing in the whole chapter. It gives diameter and number for air in 1873.

**3. History left out.**
- Life to 1873 (R-late-waals, with evidence types there): born Leiden 23 November 1837, son of a carpenter, eldest of eight; teacher's certificates 1856 to 1861; lectures at Leiden 1862 to 1865; head of family on a school salary; Deventer by 1865 (one source has 1864: write "by 1865"); married Anna Magdalena Smit, 27 September 1865 (the Nobel site has 1864); The Hague 1866. Rijke's letter of recommendation of 1865: "de meest afdoende blijken heeft gegeven van uitstekenden aanleg en buitengewonen ijver" (through Kox, p. 157). Rule on Greek and Latin; dispensation; candidate examination *magna cum laude* March 1871; doctoral examination December 1871.
- What started the work: Nobel lecture, German original, p. 1: Clausius's paper of 1857 "war mir eine Offenbarung". P. 13: "ist doch am Ende ein Molekül nicht ein Hirngespinst". Both R (1910). The preface of 1873 gives another start: Laplace's pressure $K$ (TH pp. V–VI). Print both; do not merge them.
- P. L. Rijke: born Hemmen 11 July 1812; died 7 April 1899. *Not found:* any account that Rijke shaped the subject of the thesis.
- TH pp. 1–3 (IMG): his picture. Attraction only; no repulsive force. A quantity is needed that keeps particles apart: their motion, and their volume.
- TH p. 128 (MT): the closing words: where one was in complete ignorance, each suggestion has its use; the example is James Thomson.
- Language: Dutch, so few read it. Maxwell reviewed it in *Nature* in 1874; the review belongs to 26.6. German translation by Roth, 1881; English in *Physical Memoirs* I, part 3 (1888 or 1890, conflict). In 26.4 one sentence and a pointer.

**4. Outline.** Question, from the preface: *how large is a pressure that no gauge can show?*
1. *Three o'clock on a Saturday.* Title page. The carpenter's son and the rule on Latin and Greek.
2. *Laplace's pressure.* What $K$ is; why no capillary measurement gives it; Rijke's pupil wants a number.
3. *A theorem borrowed for another purpose.* Clausius 1870; points first; equations (9) and (10).
4. *Inside, the pulls cancel; at the edge they do not.* His argument, (10) to (13); the bound; $a/v^2$. Then Theorem 1.
5. *A curved surface.* $K$ and $H$, water 16.4 mg.
6. *Molecules that take up room.* First idea; $\ell_1$; $8b_1$; $4b_1$; his warning below $8b_1$.
7. *Right factor, wrong reason.* Theorem 3. Numbers for three speed laws.
8. *From path to pressure.* His assumption. Theorem 4 (collisional virial).
9. *Equation (δ).* What is mechanics, what is model, what is a definition of temperature. Molar form.
10. *What is exact in a dilute gas.* Theorem 5 and corollaries. $B_2$ of the model. First term that is wrong: $b^2$ against $\tfrac58b^2$.
11. *The size of a molecule of air.* $H/K$; diameter; number per cubic millimeter.
12. *A thesis in Dutch.* Question for 26.5: does the curve agree with the Belfast numbers?

**5. Statements, proofs, equations and checks.**

*Author's step for $a$ (TH pp. 8–15, IMG).* (9): $\tfrac12\Sigma mV^2=\tfrac12\Sigma f\varrho+\tfrac32Nv$, with $N$ = external pressure. (10): $\Sigma f\varrho$ replaced by the resultant $R$ on each particle; inside, $R=0$ on the mean. (13): $\tfrac12\Sigma mV^2=\tfrac32(N+N_1)v$. Bound: with $v_1$ the volume inside the surface layer, the true value lies between $\tfrac32Nv$ and $\tfrac32Nv_1$, where $N$ on p. 13 is the total surface pressure. So the error is of the order (layer volume)/$v$. P. 15: (13) is valid only for points without extension. Attraction per molecule by averaging over its positions, so that a rare gas also has it (pp. 54–55); two factors of density give $a/v^2$.

*Theorem 1 (mean-field attraction; this book's step).* Premises: number density $\varrho$ uniform; pair distribution $G=e^{-\beta w}$ for $r>s$ and zero for $r<s$ (lowest order in density), kept to first order in $\beta w$; $w(r)$ the attractive part of the potential, zero beyond a finite range or with $r^3w\to0$ and convergent $\int r^2|w|dr$; surface layer small against the vessel. Then the attraction lowers the pressure by
$$\frac{a}{v^2},\qquad a=-\tfrac12N_{\rm A}^2\int_{r>s}w\,d^3r ,$$
if the step of $w$ at $r=s$ is counted with the contact (it is part of the potential). Proof: energy of attraction per volume $\tfrac12\varrho^2\int w\,d^3r=-\alpha\varrho^2$; free energy $F_{\rm att}=-\alpha N^2/V$; $p_{\rm att}=-\partial F/\partial V=-\alpha N^2/V^2$. By the virial: $-\tfrac{2\pi}3\varrho^2\int_s^\infty r^3w'dr=-\tfrac{2\pi}3\varrho^2\left([r^3w]_s^\infty-3\int_s^\infty r^2w\,dr\right)$. The boundary term $+\tfrac{2\pi}3\varrho^2s^3w(s)$ cancels against the contact value: at first order in $\beta w$ the contact density has the factor $1-\beta w(s)$, and the contact pressure $\tfrac{2\pi}3\varrho^2s^3k_{\rm B}T(1-\beta w(s))$. Warning: without this contact term the two routes disagree. Status: exact at order $\varrho^2$ and first order in $\beta w$; a model at higher density.

*Theorem 2 (Laplace).* Premises: continuum of mass density $D$; central attraction of short range with force $\varphi(f)$ between unit masses; $\Pi(f)=\int_f^\infty\varphi\,df'$ is the lost potential energy (TH p. 17, IMG at 200 dpi: $\int\varphi\,df=c-\Pi(f)$), so $\Pi$ is a potential, not a force; plane surface, then spherical surface with radius $R$ large against the range. Author's definitions (TH pp. 16–22, IMG): $\psi(z)=\int_z^\infty f\,\Pi(f)\,df$; $K=2\pi D^2\int_0^\infty\psi\,dz$; $H=2\pi D^2\int_0^\infty z\,\psi\,dz$; pressure $K\pm H/R$; for two radii $K+\tfrac H2\left(\tfrac1{R_1}+\tfrac1{R_2}\right)$. Skeleton: potential of a half space at depth $z$ by shells; force on a column of unit section; exchange of the order of integration gives $\int_0^\infty\psi\,dz=\int_0^\infty f^2\Pi\,df$ and $\int_0^\infty z\psi\,dz=\tfrac12\int_0^\infty f^3\Pi\,df$. So
$$K=2\pi D^2\int_0^\infty f^2\Pi\,df,\qquad H=\pi D^2\int_0^\infty f^3\Pi\,df,\qquad \frac HK=\frac{\int f^3\Pi\,df}{2\int f^2\Pi\,df}.$$
Meaning: $H/K$ is half the mean distance $f$ with weight $f^2\Pi$. Two cases for a range $s$. (A) The potential is concentrated at distance $s$: $H/K=s/2$. (B) The force acts only at distance $s$, so $\Pi$ is constant for $f<s$: $H/K=\tfrac{s^4/4}{2s^3/3}=\tfrac38s$. Identify $\Pi=-w/m^2$: $K=-\tfrac12\varrho^2\int w\,d^3r=a/v^2$, the same $a$ as in Theorem 1. $K$ is the same on each side of each flat surface, so a capillary height contains only $H$ (preface). Water: $H=16.4$ mg per mm (TH p. 26, IMG); surface tension $H/2=8.2$ mg per mm.

*Author's step for $b$ (TH pp. 47–53).* $\ell_1=3V/(4\pi Ns^2)$. Two central collisions at the ends: loss $s$, that is $8b_1/V$ (p. 50). Mean over the hemisphere with equal **surface** elements: $s/2$, that is $4b_1/V$ (p. 51, IMG: "niet, zooals men lichtelijk zou kunnen meenen, voor gelijke elementen van het middelvlak"). Premise in his words: only collisions that occur are counted; valid for $v>8b_1$.

*Theorem 3 (path loss for any speed law; this book's step, checked by Monte Carlo on 2026-12-23).* Premises: spheres of diameter $s$; dilute gas, first order in $n s^3$; the velocities of partners independent of the first molecule, with mean velocity zero (isotropic); straight free flights. Let molecule 1 have velocity $\mathbf V_1$, $\mathbf g=\mathbf V_1-\mathbf V_2$, and $\hat{\mathbf c}$ the direction from 1 to 2 at contact. Then the fraction of the path of point centers that the size takes away, measured along $\mathbf V_1$, is
$$\lambda=\tfrac23\pi n s^3=\frac{4b_1}V .$$
Proof: the collision flux is uniform on the disk perpendicular to $\mathbf g$, so $\langle\hat{\mathbf c}\rangle=\int_0^1c\cdot2c\,dc\;\hat{\mathbf g}=\tfrac23\hat{\mathbf g}$. Collisions in unit time: $\pi s^2n\,g$. Loss of path in one collision: $s\,\hat{\mathbf c}\cdot\hat{\mathbf V}_1$. Loss in unit time: $\pi s^3n\cdot\tfrac23\langle g\,\hat{\mathbf g}\cdot\hat{\mathbf V}_1\rangle=\tfrac23\pi s^3n\langle\mathbf g\cdot\hat{\mathbf V}_1\rangle=\tfrac23\pi s^3nV_1$, because $\langle\mathbf V_2\rangle=0$. Divide by the path $V_1$ in unit time.
Checks (two million samples each):

| Partners | mean relative speed / speed | mean loss for one collision | product in units $b_1/V$ |
|---|---|---|---|
| at rest | 1 | $\tfrac23s$ | 4.000 |
| equal speeds, isotropic | 4/3 | $\tfrac12s$ (0.5001) | 4.000 |
| Maxwell's law | $\sqrt2$ (1.4140) | $\tfrac{\sqrt2}3s$ (0.4714) | 3.999 |

So his $s/2$ is the correct mean for the equal speeds that he used with $\ell_1$. His rule "equal surface elements about the direction of motion" gives the same number for another reason. Do not combine $\tfrac23s$ with the ¾ path: that gives 16/3 and is an error of the reader, not a gap of the thesis.

*Theorem 4 (from collisions to pressure).* Premises as Theorem 3, equilibrium, $\langle g^2\rangle=6k_{\rm B}T/m$, no correlation between speed and position at contact at lowest order. Then
$$\frac p{\varrho k_{\rm B}T}=1+\tfrac23\pi\varrho s^3+O(\varrho^2)=1+\frac{4b_1}V+\dots$$
Proof: in one collision the impulse is $m g_n$ along the line of centers, moment $s\,m g_n$. Collisions in unit volume and time: $\tfrac12\varrho^2s^2\int_{g_n>0}g_n\,d\hat c$. Mean moment density: $\tfrac12\varrho^2ms^3\cdot2\pi\langle g^2\rangle\int_0^1c^2dc=\tfrac\pi3\varrho^2ms^3\langle g^2\rangle=2\pi\varrho^2s^3k_{\rm B}T$. The virial theorem divides by 3. Relation to the author: this proves at first order the step that he assumes (pressure inverse to the path, p. 53).
Then author's (β): $\tfrac12\Sigma mV^2=\tfrac32(N+N_1)(v-b)$; (γ); (δ) $\left(p+\frac a{v^2}\right)(v-b)=R(1+\alpha t)$.

*Theorem 5 (exact second coefficient; this book's step).* Premises: classical statistical mechanics; $u=\infty$ for $r<s$, $u$ bounded and zero for $r>\rho_0$, so that at most $M$ centers lie in the range of one point; thermodynamic limit of $p$ and of the chemical potential exists. Put $C=\int(1-e^{-\beta u})\,d^3r$. Then $\beta p=\varrho+\tfrac12C\varrho^2+O(\varrho^3)$, so $B_2=\tfrac12C$ per particle.
Skeleton: (1) insert one particle: $Z_{N+1}/Z_N=\int dr\,\langle\prod_j(1+f(r-r_j))\rangle_N$, $f=e^{-\beta u}-1$. (2) Periodic box, side larger than $2\rho_0$. Expand: $V-CN+E$. The term with one $f$ is exact because $\int f(r-r_j)\,dr=-C$ for each $r_j$. (3) The rest: $|\prod(1+f_j)-1-\sum f_j|\le K'\cdot\#\{\text{pairs }j<k\text{ both within }\rho_0\text{ of }r\}$. (4) Bound for pairs. Lower bound in (1): the product is 1 where no center lies within $\rho_0$, so $Z_{N+1}/Z_N\ge V-\tfrac43\pi\rho_0^3N\ge V/2$ at low density. Hence $Z_{N-2}/Z_N\le4/V^2$. Upper bound: the factor $e^{-\beta U}$ that couples two chosen particles with all others is at most $e^{\beta(2M+1)u_*}$, with $-u_*$ the least value of $u$. So the density of ordered pairs is at most $N^2e^{\beta(2M+1)u_*}\cdot4/V^2$, a constant times $\varrho^2$. The integral over $r$ and over the pairs within range gives $|E|\le K''V\varrho^2$. (5) $\beta[F_{N+1}-F_N]=-\ln\frac{Z_{N+1}}{(N+1)\Lambda^3Z_N}=\ln(\varrho\Lambda^3)+C\varrho+O(\varrho^2)$, uniformly in $V$. (6) Sum (5) over $N$ and divide by $V$: $F_N/V\to\mathsf f(\varrho)=\int_0^\varrho\mu\,d\varrho'$, with $\beta\mu$ equal to the right side of (5). This is a limit of Riemann sums; the logarithm at $\varrho=0$ is integrable. (7) $p=\varrho\mathsf f'-\mathsf f=\varrho\mu-\int_0^\varrho\mu\,d\varrho'$. Premises to name here: the free energy density $\mathsf f$ exists and is differentiable, and $p=-\partial F/\partial V$ passes to the limit. Result: $\beta p=\varrho+\tfrac12C\varrho^2+O(\varrho^3)$. State (4) completely; that is the step that writers omit.
Checks: hard rods $C=2s$, $B_2=s$ (agrees with 26.2). Hard spheres $B_2=\tfrac23\pi s^3=4\cdot\tfrac\pi6s^3$. Smooth potentials: (26.185) agrees with (26.76) after integration by parts.

*Corollary (model).* $\frac{pv}{RT}=\frac1{1-b/v}-\frac a{RTv}=1+\left(b-\frac a{RT}\right)\frac1v+\frac{b^2}{v^2}+\dots$ So $B_2$ agrees with the exact form at first order in $\beta w$. Hard-sphere third coefficient $\tfrac58b^2$ (cite; Boltzmann is the usual name, source needed), model $b^2$: 60 percent too high.

*Molecular size (TH pp. 100–106, IMG).* $x_1=H/K$: ether 3.7 and 1300 atm gives 0.29; alcohol 5.0 and 2100 gives 0.25; carbon disulfide 6.6 and 2900 gives 0.23; water 15.5 and 5000 gives 0.31; mercury 110 and 22500 gives 0.49, all in $10^{-6}$ mm. Recomputed with his rule 1 atm = $10^4$ mg per mm²: 0.285, 0.238, 0.228, 0.310, 0.489. With 10332: 0.275, 0.230, 0.220, 0.300, 0.473. So the print for alcohol is 5 percent above its own quotient. Air: $\ell=(v-b)s/(2b)$; Maxwell's $\ell=0.00007$ mm at 15°; $b$ about 0.00197; $s=0.28\times10^{-6}$ mm (recomputed 0.277). Molecules in 1 mm³: $0.000494/(\tfrac\pi6s^3)=4.30\times10^{16}$; the print says a 5 followed by zeros, $5\times10^{16}$. Modern $2.687\times10^{16}$. P. 106: the diameter is about 1/10 of the mean distance in air (recomputed 0.103); hydrogen atom about $10^{-21}$ mg. His inference (p. 101 and 103, IMG): $x_1$ is near $s$, so the attraction shows itself mainly at contact. That $s$ is greater than $x_1$ is "zeker verrassend"; he then drops the analytical layer and takes one undivided layer. This book's test with his numbers, $s=0.40$ (ether) and 0.27 (alcohol): $x_1$ divided by the prediction is 1.45 and 1.85 in case A, 1.93 and 2.47 in case B. So his numbers need a range greater than $s$, or $K$ too small, if the continuum of Theorem 2 holds at this scale. It does not hold strictly: the range is not large against the distance of the molecules. State this as the limit of the test.

*Tags.* All present tags keep their content: (26.181) pair moment (short, with a pointer to 26.2); (26.182) virial with wall and pairs; (26.182a) mean loss $d/2$ and $4b_1$; (26.183) (δ); (26.184) pressure integral (pointer to (26.76)); (26.185) half the insertion integral; (26.186) $4N_{\rm A}v_{\rm particle}$; (26.187) $a$ and $B_2$. New displays in reading order, with letters:
- After (26.182): (26.182b) his (13) with the error bound; (26.182c) $a/v^2$ from two densities; (26.182d) mean-field free energy; (26.182e) Laplace's $K$; (26.182f) $H$; (26.182g) $H/K$; (26.182h) $\ell_1$ with ¾; (26.182i) $8b_1$. Then (26.182a) is out of alphabetical order: the integrator renames it (26.182j). Nothing outside 26.4 cites (26.182a).
- After (26.182j): (26.182k) $\langle\hat{\mathbf c}\rangle$; (26.182l) Theorem 3; (26.182m) impulse moment; (26.182n) Theorem 4.
- After (26.185): (26.185a) insertion; (26.185b) remainder; (26.185c) $\beta\mu$; (26.185d) $B_2=C/2$.
- After (26.187): (26.188) expansion of the model; (26.189) $\tfrac58b^2$; (26.190) $x_1$; (26.191) diameter; (26.192) number.

*Script:* Monte Carlo of Theorem 3 with fixed seed; Laplace integrals for $\Pi=e^{-f/\lambda}$ and for a square well; $B_2$ of the model at $v=10,100,1000$ against $b-a/RT$; $B_2$ by quadrature for a square well; the eleven molecular numbers.

**6. Pages to open and source work.**
- Open again at 230 dpi or more: TH pp. V, VI, 1–56, 99–106, 128. Machine text only so far: pp. 27–32, 39–47, 128.
- NEEDED: Clausius 1858 on the mean path (chapter 17 may have it), for ¾ and the equal-speed premise.
- NEEDED: a source for the hard-sphere third coefficient $\tfrac58b^2$.
- Good to have: Laplace, *Mécanique céleste* IV, supplement to Book X (TH p. 16 cites "Méc. Cél. Tome IV, p. 399", IMG at 500 dpi; an earlier report has 599; the image is 399); Lorentz, *Annalen der Physik* 12 (1881), pp. 127 and 660, for the virial proof of $4b_1$ (from general knowledge, open before use); Kox on van der Waals; Leiden *Album promotorum*.

**7. Expected length:** 7,500 words.

---

## 3. Overlaps, symbols, traps, drawings, source work, lengths, faults

### Overlaps: who owns what

| Subject | Owner | Other places |
|---|---|---|
| Virial theorem, wall term, pair distribution, pressure integral | 26.2 | 26.4 and 26.6 cite |
| $f_v=-p$, total entropy, local stability | 26.3 | 26.7 cites (26.121a), (26.121b), (26.122) |
| Path round the critical point | 26.3 | 26.1 gives Andrews's operation only |
| Capillary $a^2$ of Mendeleev; absolute boiling | definition 26.1, extrapolation 26.3 | not the $a$ of 26.4 |
| Equation of state, $a$, $b$, $B_2$, Laplace's $K$ and $H$, molecular size | 26.4 | 26.5 takes numbers of $K$ in atmospheres |
| Cubic, critical constants, fits, table of $b$, $p=0$ limit, Joule–Thomson, temperature (TH §76) | 26.5 | |
| $R$, letters of 1874 (Andrews, 5 February, 15 and 16 April), Maxwell's review | 26.6 | 26.4: one sentence |
| Level of the horizontal line; undecided at TH p. 121 | 26.7 | 26.3 names the open question |
| Van der Waals after 1873 | 26.8 | |
| Scaling of the configuration integral, (26.73) | 26.2 | 26.8 cites the number: keep it |
| Andrews's pressures of liquefaction, 1875 | 26.7, Table B | 26.1: one sentence |
| Andrews's mixtures with nitrogen, 1875 and 1886 | 26.6 | |

**Boundaries with other chapters.** Mean free path and Maxwell's law: chapters 17 and 20, cite. Chapter 27 cites §26.3 with (26.122), and (26.243). Chapter 39 cites §26.4 for "volume and attraction". The canonical average of 26.2 uses a rule that the book derives later: mark it as a forward premise.

### Symbols to add to the frame

| Symbol | Meaning | Warning |
|---|---|---|
| $1/\delta$, $1/\epsilon$, $l$ | Andrews's compression of air, of carbonic acid, volume ordinate | $1/\delta$ is not a pressure |
| $y$, $x$ in 26.1 | air fraction; vapor fraction | $x$ in (26.123) is the gas fraction of the amount |
| $\varphi$, $\bar\rho$ | liquid volume fraction; mean mass density | $\varphi(r)$ of Clausius is a force |
| $G(r)$, $\varrho$ | pair distribution; number density | $\rho$ is mass density; $g$ is the Gibbs function |
| $\mathbf g$, $g_n$ | relative velocity, normal part | only in 26.4; not $g(v)$ of 26.3 |
| $s$ | diameter of a molecule in 26.4 (thesis letter) | entropy $s$ in 26.3; the present text uses $d$: choose $d$ in the display and give his $s$ once |
| $b_1$, $b$ | volume of the molecules; $4b_1$ | molar and total: say which |
| $w(r)$ | attractive part of $u(r)$ | |
| $\Pi$, $\psi$, $K$, $H$, $D$ | Laplace's force law, integral, two pressures, mass density | $K$ is also kinetic energy in 26.2: write $K_{\rm L}$, $H_{\rm L}$ |
| $C$ | insertion integral, $2B_2$ | $C$ in (26.1) is a capacity |
| $\lambda$, $\ell_1$ | lost fraction; path of point centers | |

### Traps
1. Andrews's pressures are readings of an air manometer. Never write "at 73.83 atm" without this word once in the paragraph.
2. 87.7 °F is 30.92 °C. Miller 1863 has 88 °F: write "88 °F", not a Celsius value in his name.
3. Cagniard de la Tour used Réaumur degrees. His two memoirs give 160 and 150 for ether (200 °C and 187.5 °C).
4. James Thomson's fold of 1862 is on curves of constant pressure. Private notes, printed in 1912. No claim of influence, no claim that Andrews or van der Waals read them.
5. The editors of 1912 put brackets and dates in Thomson's texts. Quote the paper of 1871 from the first print.
6. *Lebendige Kraft* in 1870 is $\tfrac12\Sigma mv^2$.
7. Clausius: "Verletzung des Knies", not a wound in battle.
8. Boundedness controls the difference of the averages, not their existence.
9. The thesis prints the label (β) twice (pp. 36 and 52) and §23 twice (pp. 35–36). Cite pages, not labels alone.
10. TH $N$ is a pressure, $v$ a volume of a named quantity, $V$ a speed.
11. TH water: $H=16.4$ on p. 26 and 15.5 on p. 101. Both are in the print. Do not correct one with the other.
12. TH p. 105: $5\times10^{16}$ is per cubic **millimeter**.
13. Factor four: see Theorem 3. Do not write that van der Waals was "lucky" without the reason, and do not write 16/3.
14. The boundary term at $r=s$ in Theorem 1.
15. $a$ (attraction), $a$ in TH as a pressure at unit volume, $a^2$ (Mendeleev): three quantities.
16. $g''=0$ alone does not decide. The critical point is stable for the quartic reason.
17. The mean of A69's two reference volumes is not a statistical error.
18. All EST numbers in 26.1 (air $Z$, glass, density of CO₂) need a source before print.

### Drawings

| No. | Section | What it shows | Data |
|---|---|---|---|
| D1 | 26.1 | Plateau at 13.1 °C enlarged: measured points, model of trace air for 1/500 and 1/1000 | table of Statement 3 |
| D2 | 26.1 | Liquid fraction against temperature for five mean densities; the surface leaves at top, bottom or not | Statement 5 with a cited density equation |
| D3 | 26.2 | Running mean of $K$ in the counterexample, with the difference of the two averages on a second panel | formula, log time axis |
| D4 | 26.3 | $g(v)$ at three loads beside one isotherm, stationary points marked | cubic at $0.9\,T_c$ |
| D5 | 26.3 | $(T,p)$ plane with the line, its end, the three-leg path; below it the same path in $(v,p)$ | computed line |
| D6 | 26.4 | Collision geometry: disk normal to $\mathbf g$, contact direction, loss along $\mathbf V_1$ | geometry |
| D7 | 26.4 | $pv/RT$ at first order: exact $B_2$ line, model, hard-sphere series with $\tfrac58b^2$ and with $b^2$ | formulas |

Keep the present Fig. 26.3. New prints to consider: JTC p. 322, Fig. 3 of 1862 (`late-planA/n431.jpg`); TH p. 51.

### Source work in one list
**Needed:** (1) none for air any more: Amagat 1880 is found, Regnault's memoir is good to have; (2) modern equation for carbon dioxide; (3) glass modulus or drop the row; (4) first print of James Thomson 1871; (5) Maxwell, *Theory of Heat* 1871, p. 125; (6) Clausius 1858, path; (7) source for $\tfrac58b^2$.
**Good to have:** Donny 1846; Dufour 1861; British Association reports 1861 and 1871; Andrews's discourse of 2 June 1871; *Philosophical Magazine* 40, p. 122 ff.; Laplace, supplement to Book X; Lorentz 1881; minutes of the Bonn society, June 1870.
**Found by the source agents (use them):** Cagniard de la Tour 1822 and 1823 (R-late-andrews, section 3, page images); Faraday 1845, pp. 155, 171 (images) and 166 (MT: "at about 90° Cagniard de la Tour's state comes on with carbonic acid"); Miller 1863, pp. 328–329 (images); Andrews 1876, pp. 426–427 (MT: true pressures still not available); Riecke p. 31.

### Lengths

| Section | Now (about) | Plan |
|---|---|---|
| 26.1 | 3,900 with the table | 6,500 without the table |
| 26.2 | 1,900 | 6,000 |
| 26.3 | 1,600 | 5,800 |
| 26.4 | 1,750 | 7,500 |
| Sum | 9,150 | 25,800 |

"Now" is a count of words between spaces, with formulas and captions, made on 2026-12-23.

### Faults in the present text to correct
1. 26.1: "The steep curve was continuous to the resolution of the apparatus." The table has no row between 73.83 and 75.40 atm at 31.1 °C. Only the eye supports continuity there.
2. 26.1: the difference between two reference volumes is called agreement "in the calibration". It tests the two marks only, not the capillary.
3. 26.1: the partial pressure of trace air and Andrews's 1/10 atm are not checked. Statement 3 gives 0.162 atm for 1/500.
4. 26.1: Andrews's own figures for the error of the air manometer (p. 579) are missing.
5. 26.2: "Clausius takes one Cartesian coordinate at a time on pp. 129–130 and sums afterwards. Equations (26.61)–(26.64) are his product-rule argument": show his lines first.
6. 26.2: the wall term reads as his derivation. He gave none in this paper.
7. 26.2: the planet is named, but no homogeneous-force result follows.
8. 26.3: the reflex starts in August 1871. The notes of 1862 exist in the same volume that the present section cites.
9. 26.3: $f_v=-p$ by a pointer forward to 26.7.
10. 26.3: "The path never crosses the gas–liquid saturation line" is asserted, and the premises (a line that rises with temperature, no solid) are not all stated. Theorem 3 of 26.3 proves it.
11. 26.4: "Equal area on the hemisphere and equal area in the projected disk are different sampling rules" leaves the reader with a wrong conclusion on the factor four.
12. 26.4: the limit $G_\varrho\to e^{-\beta u}$ is assumed; it carries the whole result.
13. 26.4: (26.187) has no word on the boundary term at contact.
14. 26.4: "took a teaching post in Deventer in 1865": sources conflict (1864 or 1865); write "by 1865".
15. Spelling: *vapour, neighbours, centre, defence, millimetre* in all four sections; the book uses US spelling.
16. 26.4: "The derivations reach the same fourfold volume in two ways". Only the first coefficient agrees.
