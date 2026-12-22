STATUS: COMPLETE

# Chapter 32 review A1, head and §§32.1 to 32.4 with Problems 32.1 to 32.4: 2 blocking, 18 non-blocking

**Verdict: 2 blocking items, 18 non-blocking items.** The displayed equations (32.1) to (32.12), (32.61) to (32.70), (32.121) to (32.126) and (32.181) to (32.192) agree with independent derivation, apart from the premise of item A2. The computed numbers of the four sections agree with recomputation, apart from items A1, B1 to B3 and B14. The blocking items are one wrong number set against Rayleigh's correct one (A1), and one missing premise of the pipe computation, which also makes the wording of Problem 32.4 wrong (A2).

## Scope

Text reviewed: `ch32/chapter32.md` head, §§32.1 to 32.4, Problems and Solutions 32.1 to 32.4, and the head and §§32.1 to 32.4 symbol tables (2,196 lines, SHA-256 `f5f78dab9ea47ca6877c65c0771bbaed64aaeb8e4777ef767a880fa1a4900956`). The body text of §§32.1 to 32.4 is the same as in `ep321.md` to `ep324.md` (compared by script, with figures and links set aside). Scratch script: `~/AppData/Local/Temp/claude/s/ch32/rev-a1/n.py`; it imports nothing from `code/ch32/`. I read `code/ch32/ep322_statistics.py` only to trace A1 and B1. Pages opened: argon paper pp. 201, 202, 206, 214, and the machine text for p. 215 (B13) and for the 4 percent of B18.

Not checked: quotations, dates and persons; the other source pages and notes; the drawn points inside the three SVG figures (captions and alt texts were read and agree with the numbers).

## Points to decide

1. **(32.121) used in §32.2 before §32.3 proves it: the pointer is enough.** The sentence states the premises (ideal gases, same volume, temperature and pressure, no reaction) and the rest of the gas is named. The proof in §32.3 uses nothing from §32.2, so there is no circle. The same law is already used without a number in §32.1 ((32.10) to (32.12)). No change needed.
2. **(32.10) and (32.61): they are one relation**, with $\delta=(W'-W_N)/W'$. The text of §32.2 says so. The display (32.61) is superfluous as a law. Keep it all the same: removing it renumbers (32.62) to (32.70) in the one repair pass. Correct its numbers (B1).
3. **Premises of the diffusion computation.** Stated: narrow pores, mixing across the pipe, no return from outside, one temperature, flux as share over $\sqrt M$. Missing: no mixing along the pipe (A2). Without it the integration does not hold.
4. **Statistics of the two series.** Means, standard deviations, standard errors, ratios 22 and 40, the two binomial counts, and 0.42 mg by method all recompute. The modern treatment is labeled as this book's and is kept apart from what Rayleigh did (`chapter32.md` part 6 of §32.2, first paragraph). Two selections should be said (B6). One use of a scatter from another set in §32.4 should be replaced (B11).

## Blocking

**A1. The oxygen share 1/27 is wrong; Rayleigh's 1/30 is the nearer number.**
`ep322.md:33` and `:37`; `chapter32.md:270` and `:274`.
(32.62) needs $W_{\rm O}/W_N-1$ with $W_N$ the weight of *chemical* nitrogen. The text puts in 0.1371, which is $W_{\rm O}/W'-1$ with $W'=2.31082$ g, the nitrogen *from air*. With $W_N=2.31082/1.005=2.29932$ g the excess is 0.1428 and $y=1/28.6$. With the means of 1895 (2·3102, 2·2990, 2·6270 g) $y=1/29.3$. The script `ep322_statistics.py` makes the same substitution and asserts $y=0.0365$. The follow-on numbers change too. The printed 1/7.0 does not even follow from $y=1/27$, which gives 1/6.9.
Replacement in line 33 / 270, from "Their ratio exceeds" to "this book computes 1/27.":

> Chemical nitrogen lighter by 1/200 than that weighs $W_N=2.31082/1.005=2.29932$ g, and $W_{\rm O}/W_N$ exceeds one by 0.1428. To raise the weight by 1/200 therefore needs $y=0.005/0.1428=1/28.6$. Rayleigh wrote that “As much as 1/30th part of oxygen would be necessary to raise the density by 1/200, or about one sixth of all the oxygen originally present.” The first figure is a rounded one; this book computes about 1/29.

The sentence before it, with the two weights of 1893, stays. Replacement for line 37 / 274, first two sentences:

> For $y=1/28.6$ this is 1/7.3, and for $y=1/30$ it is 1/7.7. The printed “one sixth” is near $y/0.21$, which is 1/6.3 for $y=1/30$ and 1/6.0 for $y=1/28.6$; that quotient leaves out that the nitrogen is concentrated when the oxygen is taken away.

**A2. The pipe computation lacks a premise, and Problem 32.4 states a model in which its data cannot occur.**
`ep324.md:25`, `chapter32.md:568`; `END-MATTER.md:116`, `chapter32.md:1746`.
"Follow one portion of gas along the pipe" needs a portion that keeps its identity. Only mixing *across* the pipe is stated. If the gas is mixed completely, every point has the exit composition and $q/q_0=1/[f+(1-f)/r]$, which is at most $r=1.194$. The excess is then at most 2.1 mg: 1.9 mg at $f=0.1$, against 5.0 mg in the table. Problem 32.4 says "Assume ideal separation and complete mixing" and asks for 2.6 and 3.5 mg, which this model cannot give. Solution 32.4 uses (32.183).
Replacement in the section (for "The gas is well mixed across the pipe at each point of its length."):

> The gas is well mixed across the pipe at each point of its length, and it does not mix along the pipe: no molecule passes from one portion of the stream to the next.

Replacement in the problem (for "Assume ideal separation and complete mixing."):

> Assume the premises of §32.4: narrow pores, an empty space outside, one temperature, gas well mixed across the pipe at each point, and no mixing along the pipe.

Also add the premise to the list of premises that may have failed (`ep324.md:77`, `chapter32.md`, the paragraph "The table of predictions shows"). After "a gas not well mixed across the pipe," insert "gas that mixes along the pipe,".

## Non-blocking

**B1. 6.7 and 1/1332.** `ep322.md:23`, `chapter32.md:260`. With $f_{\rm am}=14/93$ of (32.9), $1/f_{\rm am}=6.64$ and $f_{\rm am}/200=1/1329$; §32.1 says "1 part in 6.6". The script used another air composition. Replace "6.7" by "6.6", and both "1/1332" by "1/1329" (script line `near(200 / f_am, 1332, 1.5)` too).

**B2. (32.11), the same substitution as A1, small here.** `ep321.md:133`, `chapter32.md:208`. The excess of oxygen over the nitrogen *without* oxygen is 0.1382, not 0.1371. Replacement, from "At equal volume" through the display:

> At equal volume the globe holds 2·62760 g of oxygen and 2·31082 g of copper nitrogen. A nitrogen without oxygen, lighter by 1/1000, would weigh 2.30851 g, and the oxygen exceeds it by the fraction 0.1382. A volume fraction $y$ of oxygen therefore raises the weight by the fraction $0.1382\,y$, and
>
> $$y=\frac{0.001}{0.1382}=0.72\ \text{percent}. \tag{32.11}$$

In the next sentence but one, "2.8 percent" becomes "2.7 percent".

**B3. Two roundings and their basis.** (a) `ep321.md:51`, `chapter32.md:111`. 0.017 mg follows from the 0·00056 g of 1893, which Solution 32.1 also uses; with (32.3) it is 0.016 mg. Keep the number and write "with the 0·00056 g of 1893 the last term is 0.017 mg". (b) `ep323.md:31`: with δ rounded to 0.0049, as the sentence says, the third share is 2.45 percent, not 2.4. Write "2.45 percent".

**B4. "a third thing is needed".** `ep321.md:161`, `chapter32.md:236`. Necessity is not shown. Replacement: "A third thing could decide it: a nitrogen made from a source that has nothing to do with the air, weighed by itself, or a change of the recipe ..."

**B5. "The separation ... (§32.4) does."** `ep322.md:97`, `chapter32.md:339`. A separation of the gas from air does not by itself test the chemical gas. Replacement: "Weighing the two gases as they are does not decide the rest. The separation of the gas from air (§32.4) finds there a heavy gas in about the share that accounts for the excess, so that a second form of nitrogen has nothing left to explain."

**B6. Two selections not said.** `ep322.md:142`, `chapter32.md:389`. The filling of 25 June (2·3343 g) is left out of the 16; with it, "all chemical below all air" is false. The fillings with hydrogen are kept. Replacement for the first sentence: "The four fillings after the electric discharge are left out, because they were treated differently, and so is the filling of 25 June, which the paper puts in none of its means; it was heavier than any filling from air. The fillings with hydrogen added are kept. These are choices of this book, and the effect of leaving out the first four is given below."

**B7. Heading stronger than its text.** `ep322.md:158`, `chapter32.md:405`. The grouping was chosen after seeing the numbers. Replace "are not one population" by "may not be one population".

**B8. One premise of (32.126) dropped.** `ep323.md:81`, `chapter32.md:510`. Solution 32.3 names the excess; the section does not. Replacement: "If the later density, Cavendish's measurement of the bubble, and the premise of the same share and excess are right, the premise that fails is that the bubble held all of the gas."

**B9. The sparking of the gas of density 19·086.** `ep324.md:81`, `chapter32.md:644`. The 15·4 percent was measured after the excess oxygen had been absorbed (p. 206). As written, the contraction would include the oxygen used. Replacement: "A portion was mixed with oxygen and sparked for four hours over caustic potash. After the excess of oxygen had been absorbed, the volume was less by 15·4 percent of the original."

**B10. 93·4 liters does not follow from 100 less 4.** `ep324.md:87`, `chapter32.md:650`. The page (p. 214) has the 100 liters measured at 20°. Replacement: "Of 100 liters of atmospheric nitrogen, measured at 20°, about 4 liters escaped through a cracked tube; the paper takes the remainder as 93·4 liters at 12°."

**B11. Scatter from another set.** `ep324.md:75`, `chapter32.md:618`. "17 times" uses 0.083 mg of five fillings of 1892; the six runs have a standard deviation of 1.3 mg. Replacement: "No uncertainty is printed. The smallest excess, 1.4 mg, is about 10 times the standard deviation of 0.14 mg of the twelve fillings from ordinary air (§32.2), so the scatter of the weighing does not account for it. The six values spread from 1.4 to 4.9 mg, with a standard deviation of 1.3 mg: the runs differed in something besides the weighing."

**B12. (32.188) is first order.** `ep324.md:113`, `chapter32.md:691`. Write $\approx$ in place of $=$.

**B13. "nearly 20 times".** `ep324.md:93`, `chapter32.md:671`. 500 against 30 c.c. an hour is about 17 times. Replacement: "at about 500 c.c. an hour, which the paper calls nearly 20 times as fast as the battery (500 against 30 is about 17 times)."

**B14. "gave 19·9 again".** `ep324.md:182`, `chapter32.md:770`. The three February densities (19·959, 19·969, 19·932) have the mean 19.95. Replace "gave 19·9 again" by "gave 19·93 to 19·97".

**B15. 79·09 percent has no note.** `ep324.md:164`, `chapter32.md:742`. The number is in the footnote of the argon paper that runs from p. 201 to p. 202. Add a note: Type D, *Phil. Trans.* A 186, p. 202.

**B16. Problem data.** `END-MATTER.md:110` and `:112`, `chapter32.md:1740` and `:1742`. 32.2 uses equal temperature and pressure, not given: "The globe holds 2·2990 g of the one and 2·3102 g of the other at the same temperature and pressure." Solution 32.1(b) uses a change of 3 percent, not given: "(b) Compare the term with the difference of the nitrogens, and say what it does to that difference when the outside density differs by 3 percent between the two fillings."

**B17. Counterpoise.** `ep321.md:21`, `chapter32.md:81`, and the §32.1 symbol table. The buoyancy of the counterpoise is neither cancelled nor stated as neglected. Write "negligible buoyancy of the small weights and of the counterpoise". Add to the table: $w$, weights added on the side of the working globe (g).

**B18. "a difference that the rounded current can produce".** `ep322.md:45`, `chapter32.md:282`. The paper itself gives about 70 cm³, which is 3.8 percent of the globe by volume and 3.5 percent by weight. Replacement: "The paper says about 4 percent, which is close to the share by volume, 3.8 percent."
