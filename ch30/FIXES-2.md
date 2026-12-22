# Chapter 30, repair pass 2 (§§30.5 to 30.8, end matter, figures)

"Line" is the line of the section file after the repair. EM = `END-MATTER.md`; AF = `code/ch30/add_figures.py`.
`chapter30.md` and `chapter30.html` were not touched; the main session rebuilds them.
Scripts after the repair: ep305, ep306, ep307, ep308, `solutions.py`, `figures.py` PASS.
`add_figures.py --check` reports "figures need placement" because `chapter30.md` is not rebuilt; all anchors resolve.
The 390 px render was not run again, because it needs the rebuilt page; only the reviewer's four inline formulas were measured, by the reviewer.
No drawn figure changed in content. The cropped plate of Fig. 30.21 was looked at.
Notes 307-2 and 307-39 keep "read in the machine text": REVIEW-B3 accepts that wording.
Files changed outside the assigned list: `ch30/img/MANIFEST.md` and `ch30/img/nernst-dissertation-1887-figures.jpg` (crop).

## REVIEW-A2

| Item | Result | Line |
|---|---|---|
| A1 | done (merged with B3 N11) | ep305 226; ep308 200 |
| A2 | done | ep306 246 |
| A3 | done; the script now asserts 25 percent for the slower-ion rule without the factor 2, and its label says so | ep306 184 |
| A4 | done; "view of 1890" tied to Planck p. 575 (note 307-30), and the three parts of 0.128 V are named; new assertions | ep307 201 |
| N1 | done; new assertions | ep305 218 |
| N2 | done, with b = 2k (merged with B2 5b) | ep305 151; EM 65 |
| N3 | done; new assertion | ep305 135 |
| N4 | done; new assertion (357) | ep305 205 |
| N5 | done; v = 20,700 is on the page (volume text) | ep305 203 |
| N6 | done | ep307 37 |
| N7 | done; new assertion | ep307 51 |
| N8 | done, placed after "The net effect of one faraday" so that the general case follows the special one | ep307 109 |
| N9 | done; new assertion (0.0148 V) | ep307 137, 156 |
| N10 | done, reworded: 10.1 millimoles of electrons, not of each reagent; new assertion | ep308 29 |
| N11 | done; new assertion | ep308 97 |
| N12 | done | EM 68 |
| N13 | done | EM 75 |

## REVIEW-B2 (30.5, 30.6; its 30.4 items are with ch30-fix-1)

| Item | Result | Line |
|---|---|---|
| 5a | done | ep305 7 |
| 5b | done (see A2 N2) | ep305 151 |
| 5c | done | ep305 147, 149 |
| 5d | done | ep305 171 |
| 5e | done | ep305 183 |
| 5f | done; German checked in the volume text | ep305 185 |
| 5g | done, reworded so that each "own" has one owner | ep305 191 |
| 5h | done | ep305 193 |
| 5i | done | ep305 282 |
| 5j | done (one text with B3 N15) | AF 55 |
| 6a | done, three notes | ep306 266, 268, 274 |
| 6b | done | ep306 188 |
| 6c | done | ep306 260 |
| 6d | done | ep306 312 |
| 6e | done | ep306 9 |
| 6f | done | AF 58 |
| 6g | done | AF 59 |
| 6h | done; 1880 and 1882 checked in the footnotes of p. 614 | ep306 13 |
| 6i | done | ep306 284 |

## REVIEW-B3

| Item | Result | Line |
|---|---|---|
| B1 | done: sentence deleted in the Consequence, new sentence in subsection 8 | ep307 174, 205 |
| N1 | done; the two other laboratory names stay | ep307 5; ep308 5 |
| N2 | done | ep307 207 |
| N3 | done | ep307 55 |
| N4 | done | ep308 101, 113 |
| N5 | done, with the late wording ("prospect of fixing the limit"); agrees with the German quoted in ch31/ep311.md | ep308 208 |
| N6 | done | ep308 180 |
| N7 | done | ep308 182 |
| N8 | done; new assertion (5.9 to 18.5) | ep308 15 |
| N9 | done | ep308 39 |
| N10 | done | ep307 156; EM 118 |
| N11 | done in the A2 A1 sentence | ep305 226 |
| N12 | done | ep307 207 |
| N13(a) | not mine (30.2): sent to ch30-fix-1 | |
| N13(b) | done | ep308 192 |
| N14 | done: plate cropped to 600 x 640, MANIFEST row updated | `img/` |
| N15 | done | AF 55 |
| N16 | done, with the late addition on Hood's year of death in "Not found" | AF 63; EM 119 |
| N17 | done for 306 (two) and 307; the 304 form sent to ch30-fix-1 | ep306 125, 234; ep307 133 |
| N18 | not mine (30.2): sent to ch30-fix-1 | |
| N19 | done as the main session decided: both images stay; the Würzburg caption says that the photographer is unknown and that the names rest on the Commons description; the Hood caption needs no year of death | AF 47 |
| "Outside Chapter 30" (ch31/ep311, N2O4 is in §30.4) | not done: not my file | |

## Items of REVIEW-A1 and REVIEW-B1 in these files

| Item | Result | Line |
|---|---|---|
| A1 A7 | done | EM 156 |
| A1 B1 | done | EM 162 |
| A1 B2 | done | EM 168 |
| A1 B6 (symbol rows of 30.4) | done | EM 51 |
| A1 point 5 (symbol row of 30.4) | done | EM 53 |
| A1 B15 | not done: the head of the Problems already gives F = 96485 C/mol | EM 124 |
| B1 C1 | done | AF 41 |
| B1 C2 | done | AF 47 |
| B1 D1 | done | ep306 5 |
| B1 D2 | not mine (30.3): sent to ch30-fix-1; §30.5 keeps the account of June 1888 | |
| B1 N7 ("pages read", in these files) | done | ep305 205; EM 15, 113, 116 |

## Joins of the sections

A search for runs of eight words that occur in two places of `ep301.md` to `ep308.md` found no repeat that the repairs of this pass made.
The 0.086 normal pair in the combined cell (ep307 201) now points back to subsection 8.
