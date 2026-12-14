# Chapter 18: agent reports

## W2 ep181 + ep182 (sonnet, 2026-12-13)

ep181.md ~6,400 words, ep181_partV.py PASS 55; ep182.md ~4,300 words, (18.61)-(18.67) plus (18.66a), ep182_dissipation.py PASS 38. Working-wording check found nothing.

Not found: head and chair of the 19 April 1852 sitting (chair not named in text); issue days; Joule's side; Part IV pages; reprint vs Appendix II comparison; Proc. RSE 3 p. 140 (read through the identical Phil. Mag. text).

Frame errors and doubts: frame calls mu(0)=4.967 PRINTED, it is chapter 16's extrapolation, the first printed row is 4.960 (text of 18.1 says so). Part V eq. (10) lacks 1/J; Part V prints two equations numbered (8); "(13)" printed where (17) is meant; one letter u' for two volumes. 100 deg footnote not reproduced: 6.87 deg vs printed 5.2; at 0 deg 4.54 vs 4.4. Test inputs K, J, E, p0v0 are the book's. Dissipation paper's printed T is a harmonic mean (0.6 in the test case); the engine condition gives the geometric mean (1); Thomson's note of 14 Jan. 1853 says the formulae "require Corrections" (OCR only). Reprint art. LIX, 1881 note says "lviii". L-C18-18 typed R but is a document of the time (D). Year of the 15 Aug letter inferred. No erratum found. n-part engine condition in 18.2 stated, not proved. Clausius titles not needed in 18.1-18.2.

FIX AT ASSEMBLY:
1. Chapter head: one sentence on "Part V".
2. The join from 17 to 18.1.
3. Check (18.12) agrees with chapter 17 (17.140).
4. K=.238 and H=26 224 (attributed in 18.1 to the 1854 joint paper) not re-read; marked in text; episode 18.4 should confirm.

## W2 ep183 + ep184 (sonnet, 2026-12-13)

ep183.md, ep183_supplement.py PASS 81, 0 FLAGS; ep184.md, ep184_plug.py PASS 165, 3 FLAGS. No BOM, no CRLF. Item 4 above: the print gives K = .238 and J = 1390 on p. 359 (18.185).

FLAGS in ep184: (1) p. 349 table mean of columns 289.33 vs printed 289.68 (18.187), no sign choice fixes it; (2) reduced formula p. 337 gives 7.35, 7.04, 4.53 vs printed 8.27, 8.07, 4.96 (18.194); (3) Part IV p. 579 prints .0474, book recomputes .0479 (18.196).

FIX AT ASSEMBLY:
1. Numbers (18.128)-(18.131), (18.201), (18.202) added beyond the frame.
2. In ep183 "episode 18.7" changed to "episode 18.6" for Thomson's May 1854 paper.
3. Frame errors on page images: K, J, H are on p. 359, not pp. 347-348; Part I p. 363 has no P - P' column; p. 358 prints "Section II." where the book reads Section III; p. 321 footnote calls Part I "Part III"; 1416, 1390, 1.019 are steam-density ratios; Rankine's May 1854 letter prints C = 274, his other letters 274.6; Part IV p. 579 prints 17 deg.125, not found in Part II (mean bath of Table I is 17.006).
4. Re-verify quotes on images: p. 357, p. 321, p. 365, Part IV pp. 579 and 587 (not re-viewed after a context break).
Doubts: authors' words on p. 329 group values not quoted (G6); not read: eq. (18), eq. (15), Regnault's compressibility data, value of Pi; Pi = 2117/144 and 14.7 lb per atmosphere are test inputs; Reynolds brewery passage, series 11 and "continued the research alone" are machine text only.

## W2 ep185 + ep186 (sonnet, 2026-12-13; restarted once after a stream stall)

ep185.md, ep185_rankine.py PASS 266; ep186.md, ep186_thomson.py PASS 270. Working-word grep: none ("absolute zero" only inside quotations).

Chapter 16 debt paid in ep186 section 7: scale of 1848 vs 1854, Table II against the air thermometer; formula follows from sec. 99 for any pair of fixed readings; 273.7/373.7 instead of 273/373 (1881 note) moves a reading by at most 0.056 deg; Table II less the formula runs from -0.586 at 50 deg to +6.545 at 230 deg.

Machine text only: Thomson pp. 129-134, 137-144, secs. 107-114, 120; Rankine p. 125, p. 583, the p. 123 axiom text, the 1.08 kappa value. Could not tell which paper ch16 means by "Part V"/"Part VI"; ep186 says so.
Doubts: G1 (independence of parts of heat) open; sign convention for W in Thomson's eq. (2) not printed, ep186 states the book's choice and the reverse; the table of neutral points disagrees with the quoted sec. 131 on brass.

FIX AT ASSEMBLY:
1. Print misreadings: Thomson p. 136 "(18)" for (19); "n-2 engines" should be n-1.
2. Frame errors listed in the agent's analysis section 4 (not in a file; check the frame against ep185/ep186).
3. Extra numbers (18.251)-(18.257) in ep185; in ep186 (18.313) placed after (18.312); (18.308) is a bold label, not a displayed equation.
4. Leaf rules in notes [^185-1], [^186-1] need checking; leaf = page + 24 used for the Edinburgh volume.
5. Note [^186-2] has no reference mark in the body.
6. Code comments follow ep184's format.

## W2 ep187 + ep188 (sonnet, 2026-12-13)

ep187.md, ep187_clausius.py PASS 1429; ep188.md, ep188_letters.py PASS 35. Working-word grep: none. Every note has a body mark. No BOM, LF.

Not found: day of reading or issue for Clausius 1854; text of Clausius 1850 that Thomson's 1851 words refer to; Regnault pages cited by Clausius p. 505; Clapeyron's own equation; German of Helmholtz's letter of 6 Aug 1855; text of patent No. 2547.

Doubts: Clausius's (14) follows from (13a) only if Clapeyron's equation is Q_v = C dp/dt (inferred, not on the page); Thomson's "two years later" vs 1110 days (17 Apr 1851 to 1 May 1854), unresolved; Phil. Mag. 1856 "approximatively" vs Trans. RSE 21 p. 124 "approximately"; Annalen 93 pp. 483, 485, 490 OCR only; ep187 secs. 6 and 8 (N >= 0, Layer 2 proofs) are the book's derivations, labelled; patent title and page (Thompson vol. 2 p. 1275) not re-read; Reynolds, 1864 reprint, Thompson p. 349 OCR only.

FIX AT ASSEMBLY:
1. Frame "pp. 462 to 463" for Clausius's reply should be p. 463; also chapter-head note 180-1.
2. Joule's note is pp. 385-386, not p. 385.
3. Frame "first tie" must read "exchange".
4. Phil. Mag. 11 is CC BY-NC: text only.
5. Prints spell sharp s as "fs"; kept in quotations.
6. Confirm 24 Apr 1865 (cited for 18.10) and 27 Jan 1862 (for 18.9).
7. Extra numbers: ep188 (18.426)-(18.429); ep187 (18.373)-(18.392).

## Main session note (2026-12-13, after ch19 S6c)

FIX AT ASSEMBLY for W3: ep188 line 111 names "James Thomson" as the third patentee of No. 2547 (1854), from Thompson vol. 1 p. 349 OCR. The ch19 lives search reads the name as "J. Thomson", probably John Thomson the engineer (inference only). Check the patent list on the page image; if it prints only the initial, write "J. Thomson" and say that the print gives the initial only. The patent is for electrical conductors, not an engine.

## W2 ep189 + ep1810 (sonnet, 2026-12-13)

ep189.md, ep189_clausius.py PASS 57; ep1810.md, ep1810_entropy.py PASS 27. No BOM, no CR, every note has a body mark. Tags (18.482)-(18.496) in 18.9, (18.541)-(18.550) in 18.10. 18.10 ends pointing to the steam-engine paper named on p. 385, Rankine's Manual and Hirn, for chapter 19.

Not found: Hirn's replies in the Cosmos (only Clausius's footnotes report them); the Geneva (Archives) print; Rankine's 1866 reply in Phil. Mag. (vol. 31 searched); the second Mayer letter beyond one line of each; issue dates; the plate of the Earth paper.

Doubts (pages taken from earlier reports, not viewed by this agent): Annalen 125 pp. 391-398; Annalen 116 pp. 78-80, 91-92, 109-112; Annalen 120 pp. 435-439; Phil. Mag. pp. 244, 28, 33, 407-410; Proc. RSE pp. 610-611. C = c + AR derived by the book, print statement not read. Greek word p. 390: no claim on the accent. Zurich print "inconsequenter Weise" (OCR) vs Annalen "in consequenter Weise". "Feb. 1852" in footnote of Trans. RSE 23 p. 158 vs 19 April 1852 in 18.2. Geneva journal title: "Physiques et Naturelles" vs "Physiques et Mathematiques". Annalen 120 "fs" spelling viewed on pp. 426, 446, 447 only.

Frame errors: 18.10 frame joins p. 244 and pp. 407-410 into one paper (two papers); "entropie" is in the body of Rankine's para. 13, not a footnote; the report's G = 1/17.7 is 1/22.6 by the script; frame rows 548, 549 carry no display equation.

FIX AT ASSEMBLY:
1. Rankine's "vol. xcvi. p. 73" vs Clausius's "cxvi. p. 73" (Annalen 116 is correct).
2. Order of the Zurich print and the Annalen print not established.
3. Mayer letters are in 18.9 (Work 7, note 189-22): check no repeat in another episode.
4. Frame equation numbers differ from the episodes in 18.9 and 18.10.

## W3 assembly (sonnet, 2026-12-13)

chapter18.md built by code/ch18/assemble.py (147 edits, 64 notes, 82,211 words without comments; 16 figures with 37 images); xref_check, symbol_scan, problems (80 checks), units and ep181 to ep1810 numbers programs all PASS. Details and the list for the main session (the word tie in chapter 17, patent No. 2547): ch18/ASSEMBLY.md.
