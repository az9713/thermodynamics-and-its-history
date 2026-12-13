# Chapter 15: agent reports

## W2 ep151 + ep152 (sonnet, 2026-12-13)

ep151.md 9,456 words, notes [^151-1]-[^151-8], ep151_numbers.py PASS 65; ep152.md 8,209 words, notes [^152-1]-[^152-6], ep152_numbers.py PASS 116. Added numbers (15.9)-(15.17) in 15.1; (15.71)-(15.80) and (15.61a) in 15.2.

FIX AT ASSEMBLY:
1. Frame says the 1841 unit of current is not printed; it is: Phil. Mag. 19 p. 261, 33 deg.5 of the card = 1 degree Q, 9 grains of water per hour. Change the (15.69) line.
2. Frame writes 4 of the 5 sources of Mayer's 365 as unprinted; 15.1 states which are unprinted (table (15.15)).
3. ep151 Situation: "27 September" departure from Java is Mayer's later note ("von Mitte Mai bis 27. September 1840"), conflicting with 11 June of the letters.
4. 15.2 note ids [^152-1]-[^152-4] differ slightly from the frame's assignment (1 papers, 2 life, 3 Dalton, 4 Cork).
5. Weyrauch's letter to Baur "16 August 1841" is not 1842; stated in [^151-2].
Doubts: (15.76) print "4 deg 54'" used as 4.54 deg: misprint or notation not decided; (15.79) 2.145 on p. 438 follows from Table II col. 7 (4.351), not the print; Layer 2 for the interrupted current not completed (steady-current model gives 1.71 deg vs printed 4.54); (15.66) fall of 565 ft for 860 not printed; Joule 1841 pp. 261-263, 439 and Weyrauch 1893 OCR; Phil. Mag. 23 pp. 436-438, 440-442, p. 351 IMG; not found: Table I, Annals of Electricity.

## W2 ep153 + ep154 (sonnet, 2026-12-13)

ep153.md ~5,700 words, notes [^153-1]-[^153-4], equations (15.121)-(15.136), ep153_numbers.py PASS 80; ep154.md ~6,100 words, notes [^154-1]-[^154-4], equations (15.181)-(15.196), ep154_numbers.py PASS 98. Banned-word grep not rerun on final ep153.md.

Not found (stated in each episode): Mayer pamphlet pp. 1-10 and 17-112, its month, a page for Gay-Lussac's experiment; a source for Mayer's inputs 0,0013, 1/274, 1033; Holtzmann's proof of (IV) and the steps to 1,415; the 774 data; any temperature rise for 890; metal specific heats; water quantity for Tables II, V, VI; a report of the Cambridge meeting; the day of the Oxford reading.

FIX AT ASSEMBLY:
1. Frame doubt 3 is wrong: the numerator 7955 x 0,003668 is printed on Holtzmann p. 13 (not a reconstruction).
2. 429 vs 430,5: rounding c1 to three decimals gives 343,3 and 429,1; label [comparison by this book].
3. Frame (15.181): rarefaction recomputes to 4183,46, the same as the print (not 4183,2).
4. The 890 has an account of the apparatus but no data; frame says "no data".
5. The letter's footnote attaches 823 to magneto-electric experiments; in the May 1845 paper 823 is the condensation value; 817 follows from 823, not 838.
6. The 1847 paper adopts 781,8 = mean of water 781,5 and oil 782,1; the Oxford footnote is on 781,8; ledger and frame say 781,5.
7. Phil. Mag. 26 p. 379 has "4 deg,085" (the 15.5 agent also meets it).
8. June 1845 for Cambridge comes from the ledger note on the reprint abstract (type R), not a meeting report.
9. Ledger: Oxford abstract prints 781,5; the footnote says 775; both stated in 15.4.
10. Frame table "425 m" for the reprint stays.
Doubts: printed corrected rows differ slightly from plain differences (0,285 vs 0,2866; 0,6680 vs 0,6678; 1,5138 vs 1,5171), each flagged in text; Holtzmann (IV) not re-derived, only form compared with Mayer; no modern comparison for Joule's 480 (rule: no modern gas table).

## W2 ep155 + ep156 (sonnet, 2026-12-13)

ep155_numbers.py PASS 78; ep156_numbers.py PASS 112 (with SymPy proof checks). Banned-word grep run on both; no BOM.

Not found: page images of Helmholtz pp. 15 and 20 and of Koenigsberger; the Magnus and Poggendorff letters and a date of the refusal; rows of Joule's series 2-5 and the derivations of 0.04654, 0.002184, 0.8464, 0.998775; 7000 grains per pound and g not printed; no free image of the apparatus.

Doubts: pamphlet's Joule numbers (452, 521, 481, 464, 479) are 0.5836-0.5854 x Joule's 774, 890, 823, 795, 820 (comparison by this book); a Paris-foot ratio 1.8 x 367/1130 = 0.5846 lies in the range, no source says Helmholtz used it; 40 rows of Table I typed from images reproduce the printed means; Joule's 0.04654 vs regression slope 0.04637; Helmholtz's last row 0.904 vs his formula 0.9807.

FIX AT ASSEMBLY:
1. Frame (15.306) wrong: 773.762 is series 2 (mercury, in air), x 0.998775 = 772.814; the water row is 773.640 -> 772.692.
2. ch15_modern_values.py labels "773.762 as 424.52 (air)" without saying it is the mercury series.
3. Frame (15.249) and L-H15-14: Phil. Mag. 26 p. 379 "4 deg.085" is the fall of one pound of water; Helmholtz "4 deg,085 F." is the cooling of the surrounding water; 136.5 and 22 are not on p. 379; 22 atmospheres belongs to Table III.
4. L-H15-15 and frame: 481, 464, 479 are Helmholtz's numbers for Joule's Tables I, II, IV (823, 795, 820), not only air.
5. ep156: 4 June 1849 is 682 days after 23 July 1847; 6 June is 684.
6. ep155: reserved numbers (15.250)-(15.257) not in reading order.

## W2 ep157 + ep158 (sonnet, 2026-12-13; restarted once after a stream stall)

ep157.md ~9,200 words, ep157_numbers.py PASS 80; ep158.md ~13,200 words, ep158_numbers.py PASS 127. Equations (15.421)-(15.437) all in ep158; notes [^158-1]-[^158-9]. Last sentence of ep157 leads into 15.8. No BOM.

Not found: no Mayer-Joule letter; no first print of the Liebig lecture, no Vogt report; Joule's note Phil. Mag. (4) 24 pp. 121-123 not opened; no Royal Society or Paris minutes; Joule's Tables I-III not read on images; Reynolds page images not opened (summary rows of the record used).

Doubts: Joule's money: his paper says funds "placed at my disposal" by the 1870 British Association committee; Reynolds p. 163 says a 200 pound Royal Society grant; no document links them; ep158 states both. Summary table p. 383 gives metallic friction for Table V as 1/120; Table V heading in Part 2 gives 1/108. The 0.30 and 0.38 per cent gap in Tables IV and V is resolved by a relation found by trial (R+r minus the mean r of the same pair in Part 1), reproducing all 13 printed E within 0.015; the paper does not state this step and ep158 says so.

FIX AT ASSEMBLY:
1. EVIDENCE.md 54278 and frame (15.426): 0.37 per cent for Table V; correct is 0.38.
2. EVIDENCE.md 772.546; computation gives 772.544.
3. EVIDENCE.md 3259: 1865 for the Tyndall letter; page image has 1866.
4. EVIDENCE.md T-T2: "Bonn" for the Clausius letter; the letter is from Zurich.
5. ep158 uses notes [^158-1]-[^158-9]; frame lists five.
6. Main session: chapter 17 Not-found item 38 still to correct.
7. Joule 200 pound conflict open.

## W3 assembly (sonnet, 2026-12-13)

ch15/chapter15.md: 68,858 words without comments (63,731 in the body, 5,127 in 51 notes), eight sections 15.1 to 15.8. code/ch15/assemble.py (184 edits; identical to the file; PASS), xref_check.py (PASS), symbol_scan.py (0 undeclared uses; PASS), problems.py (53 checks; PASS). units.py, ch15_modern_values.py and ep151_numbers.py to ep158_numbers.py: PASS. 27 of the 28 FIX AT ASSEMBLY items were applied or confirmed; ep157+158 item 6 and the EVIDENCE.md, frame and chapter 17 corrections are listed in ch15/ASSEMBLY.md section 11 for the main session. Doubts: the middle parts of 15.4 to 15.8 were checked by script only; the types of notes 150-1 and 150-2 follow the frame.
