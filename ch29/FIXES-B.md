# Chapter 29 review repairs, sections 29.5 to 29.8

The repairs are in ep295.md to ep298.md, END-MATTER.md and code/ch29/ep295_affinity.py. chapter29.md is not reassembled.

## Review A2 (proofs and numbers)

All 2 blocking and 9 non-blocking items were confirmed and repaired.

| Item | Decision | Repair |
|---|---|---|
| B1 | Confirmed on the image of *Études* p. 147. | §29.5 gives the net fall at 95.6 °C (2¾ mm in 105 minutes) and compares it with the rates at 95.1 and 96.1. The script asserts the new numbers. |
| B2 | Confirmed: the difference of the two differentials is $\sum\nu_j(\ln c_j-1)\,di_j$. | §29.8 and Solution 29.8 state this term. |
| N1 | Confirmed: (29.197) is proved for ideal gases. | §29.5 says so. |
| N2 | Confirmed: $AR$ cancels, and $W_1=2T$ assumes $i=1$. | §29.7 lists $i=1$ and drops $AR=2$. |
| N3 | Confirmed: the expansion delivers work. *Zeitschrift* p. 495 prints "Arbeitsaufwand" (page image read). | §29.7 says both. |
| N4 | Confirmed: the sentence did not parse. | §29.7 names the two numbers. |
| N5 | Confirmed: the first equation of (29.386) repeats (29.374). | Removed from the display. |
| N6 | Confirmed: the section's letter is $\sigma$, and $J$ was missing. | §29.7 writes $1/(1000\sigma)$ and $\ell_{\rm f}/J$. |
| N7 | Confirmed by the stroke list of §29.8. | "of the first set" added. |
| N8 | Confirmed: 2.06 was not stated at that place. | §29.8 states it. |
| N9 | Confirmed: (29.437) is in activities. | §29.8 writes "activities". |

## Review A1, items in §29.5 (passed on by the writer of §§29.1 to 29.4)

| Item | Decision | Repair |
|---|---|---|
| A6, repeated at ep295.md:35 | Confirmed: (29.197) gives the sign of a slope and no rate. | §29.5 says that thermodynamics favors the first trace and that (29.197) says nothing about the rate. |
| A9, repeated at §29.5.8 | Confirmed: coexistence at a given pressure is equality of $G$. $F_1=F_2$ needs equal volumes or the neglect of $p\,(V_1-V_2)$. | The derivation of (29.261) and (29.262) is now in $G$ with $q=H_2-H_1$; the $F$ form is stated with its premise. |

Checks after A2: ep295_affinity.py, ep296_wall.py, ep297_constant.py, ep298_factor.py and solutions.py pass. chapter_checks.py on a preview: equations, notes, solutions and working names pass; the symbol check fails only on §§29.1 to 29.4, which are under repair by the other writer (last run: {'29.2': ['D'], '29.4': ['g']}). No equation-width check was run. The preview is rebuilt after Review B2.

Last run, after the two A1 items: ep295_affinity.py and every chapter_checks.py item pass on a new preview, the symbol check included.
