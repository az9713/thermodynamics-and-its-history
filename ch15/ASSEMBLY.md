# Assembly of chapter 15 (stage W3), 2026-12-13

Product: `ch15/chapter15.md`. A plain count with the HTML comments removed gives 68,858 words in all: 63,731 in the body (the head and the sections 58,648; the end matter with the problems 5,083) and 5,127 in the 51 notes (6 head notes 150-1 to 150-6 and 45 section notes). With the comments the count is 70,192 words. Eight sections 15.1 to 15.8: 8,013, 7,315, 4,869, 5,367, 5,464, 5,134, 8,236 and 12,264 words (per-section counts from the first build; the three late edits of decision 6 add 21 words in all).

## 1. Order of work

1. `code/ch15/assemble.py` reads the head from `ch15/CH15-FRAME.md` (Part 1) and the sections from `ch15/ep151.md` to `ch15/ep158.md`. It applies 184 edits (blocks 0 to 38 in `apply_edits()`); each edit asserts that its old text occurs the stated number of times.
2. Without `--force` the script never overwrites `chapter15.md`. `chapter15.md` was made by one plain run with `--kept FILE` (the file did not exist). `--force` was never used. Three later body edits (the three of section 4, decision 6) were built with `--to FILE`, compared line by line with the file (exactly 3 changed passages), and copied over the file. A plain rerun prints "identical to the file" and PASS.
3. `xref_check.py`, `symbol_scan.py` and `problems.py` were made from the ch14 versions (the working-name rule of ch04 is inside them) and were run on scratch builds until they printed PASS.
4. The drafts, the frame, `BRIEF.md`, `CH15-PLAN.md` and the files of other chapters were not changed. `AGENT-REPORTS.md` got a W3 paragraph. One label line of `code/ch15/ch15_modern_values.py` was changed (item 2 of ep155 and ep156). Nothing was committed.

## 2. AGENT-REPORTS items (FIX AT ASSEMBLY): 28 items

27 items concern the chapter and were applied or confirmed. 1 item (ep157 and ep158, item 6) is for the main session. Items 1 to 4 of ep157 and ep158 also have a part for the main session (section 11). "Changed" means that the assembly changed the text, a note, the head or a label; "confirmed" means that the section already had the right text and the assembly checked it and carried it into N3.

ep151 and ep152 (5 items)
- Item 1 (unit of current): confirmed. 15.2 gives it (*Phil. Mag.* 19, p. 261: 33.5 degrees of the card = 1 degree Q, 9 grains of water per hour). The head has no contrary statement.
- Item 2 (sources of 365): confirmed. 15.1 states which are unprinted (table (15.15)); the head has no contrary statement.
- Item 3 ("27 September"): confirmed in 15.1 and added to N3 (Mayer's "von Mitte Mai bis 27. September 1840" against 11 June).
- Item 4 (note ids of 15.2): no change. The chapter keeps the ids of the sections; the head notes 150-1 to 150-6 were rewritten (decision 4).
- Item 5 (Baur, 16 August 1841): confirmed in note 151-2 and in N3.

ep153 and ep154 (10 items)
- Item 1 (7955 x 0.003668 is printed): confirmed. 15.3 says that the print gives it on p. 13; no head or N text calls it a reconstruction.
- Item 2 (343.3 and 429.1): confirmed in 15.3 with the label [comparison by this book]; added to N3.
- Item 3 (4183.46): confirmed in 15.4.
- Item 4 (890 has an account and no data): changed. The closing paragraph of 15.3 said "the 890 with no data"; it now says "with an account of the apparatus and no data".
- Item 5 (823 and 817): confirmed in 15.4.
- Item 6 (781.8 is the mean of 781.5 and 782.1): changed in three places: the closing paragraph of 15.3, the heading of 15.4 ("890, 817, 781.8") and the situation of 15.4 ("a number, 781.8, the mean of 781.5 for water and 782.1 for oil"). The head list of 15.4 reads "781.5 (water), 782.1 (oil), the adopted 781.8". N3 holds the pair.
- Item 7 (*Phil. Mag.* 26, p. 379, "4 deg,085"): confirmed in 15.5 (15.249); added to N3.
- Item 8 (June 1845 for Cambridge, type R): confirmed in 15.4; added to N3.
- Item 9 (781.5 in the abstract against 775 in the footnote): confirmed in 15.4 ((15.196)).
- Item 10 (the "425 m" of the reprint stays): confirmed in 15.3.

ep155 and ep156 (6 items)
- Item 1 (773.762 is series 2): changed. The head row of 15.6 now reads "773.762 as printed for series 2 (mercury, in air; 772.814 in vacuo)"; the body of 15.6 was correct. N3 holds the pair.
- Item 2 (label in `ch15_modern_values.py`): changed. The label now reads "Joule 1850, 773.762 (series 2, mercury, in air; x 0.998775 = 772.814) as 424.52". The script prints PASS.
- Item 3 (4 deg,085 and the 22 atmospheres): confirmed in 15.5 (15.249); in N3.
- Item 4 (481, 464, 479 are for Tables I, II and IV): confirmed in 15.5; in N3.
- Item 5 (4 June 1849 is 682 days after 23 July 1847; 6 June is 684): changed. The last paragraph of 15.5 said 684 days for 4 June 1849; it now says 682. Join 5 checks the number.
- Item 6 (reserved numbers (15.250) to (15.257) out of order): confirmed. They are in the list of N5 (15.243, 15.245, 15.246, 15.248 and 15.247 are the out-of-order numbers of 15.5).

ep157 and ep158 (7 items)
- Item 1 (0.37 or 0.38 per cent): changed. The sentence of 15.8 that quoted the 0.37 of the earlier text was removed; the text has 0.38. The EVIDENCE.md line and the frame are for the main session.
- Item 2 (772.544): confirmed in 15.8 and in N3. EVIDENCE.md is for the main session.
- Item 3 (Tyndall, 1866): changed in note 158-4 (the image of p. 374 has 1866); the head says "1866 and not 1865"; N3 holds the pair. EVIDENCE.md is for the main session.
- Item 4 (Clausius, Zürich): changed in note 158-4. EVIDENCE.md is for the main session.
- Item 5 (nine notes in 15.8): no change; the chapter has the nine notes 158-1 to 158-9.
- Item 6 (chapter 17, Not-found item 38): main session (section 11).
- Item 7 (Joule's 200 pounds): confirmed. 15.8 states both the grant of the Royal Society and the funds of the committee; N3 and "Not found" item 8 keep the conflict open.

## 3. Other repairs of the text, the notes and the head

- Block 0b took the "Not found for this episode" paragraph out of each section; its content is the eight items of "Not found" at the end.
- Block 1: "episode" became "section" in the text; block 0c: "Section n" of a draft became "Subsection n".
- Block 2: backticked code names became `<!-- code: code/ch15/... -->` comments; "[units.py §n]" became a comment of the same form.
- Block 30 removed the row ids from the body (the ids of the head, such as 14:L-G14-22, and the ids of the sections, such as L-H15-8); ids stay in the notes only.
- Block 31 (about 30 edits) rewrote working phrases of the sections: "the record gives", "this stage", "the frame", "EVIDENCE.md", "the Oxford report" and the "Part 1" and "Part 2" of Joule's tables (now "the first part" and "the second part").
- Block 32: "item 15.k" became "(15.k)" (11 places).
- Blocks 33 to 37: the notes with working names or without a type were repaired (19 notes got a type letter or the words "Not a claim about the past"; other notes lost working names such as ledger, EVIDENCE.md, LIVES.md, "this stage", "the frame" and "the plan"; notes 157-2 and 157-3 had no marker in the text and got one); the head was rewritten (decimal commas of the head became decimal points outside quotations; the ids of earlier chapters were taken out of the list "Results that the chapter takes from outside"; "(15.6)" and similar section pointers became "(section 15.6)"; "Brief:" became "Minor:"); the six head notes 150-1 to 150-6 were rewritten with types.
- Block 38: `\ln(21.654)` became `\ln 21.654` and `(14.355)^2` in a quotation became `\left(14.355\right)^2` (the check read them as citations of chapter 21 and chapter 14); the head table row "(15.241) to (15.249)" became "(15.242) to (15.249)" and "(15.188) to (15.199)" became "(15.188) to (15.196)" (those numbers have no anchor); "obligations" became "results".

## 4. Decisions

1. Numbers out of order. The numbers keep the place that the block of their section gave them. The 26 numbers that stand out of order are listed in N5 (the same 26 that `xref_check.py` finds): 15.3, 15.4, 15.7, 15.69, 15.62, 15.61, 15.121, 15.124 to 15.126, 15.181 to 15.186, 15.243, 15.245, 15.246, 15.248, 15.247, 15.301, 15.307, 15.303, 15.424 and 15.428.
2. Letters. N2 gives one meaning to each letter of the chapter. Where a section uses a letter in another meaning (for example $Q$ is heat in 15.1, 15.6 and 15.7 and a speed in 15.5; $R$ is a distance, a resistance, a gas constant and a number of revolutions; $A$ is $1/J$, a constant of Holtzmann and the area of a piston), N6 gives the section a row and says which meaning of N2 the letter replaces. N2 as seeded from the frame had the speeds $q$ and $Q$ as the meaning of $Q$ for the whole chapter; $W$ and $Q$ (work and heat) are now rows of N2, and the speeds are in the row of §15.5. N6 was checked against the scan: 0 undeclared uses. No letter was hidden to make the scan pass; the one change in the scan was the base-letter rule that ch14 already had.
3. N5. The table of the head had a column "plan number" and a column "fixed in the frame"; both are gone. The blocks are written without brackets so that no number is cited as an anchor that does not exist.
4. Head notes. The notes 150-1 to 150-6 were taken from the frame and rewritten. They have no working names (no ledger, plan, frame or file names). 150-4, 150-5 and 150-6 are "Not a claim about the past"; 150-3 is Type H; 150-1 and 150-2 name the types of their sources.
5. Joins. The frame fixed no tokens, so `JOINS` in `xref_check.py` has tokens that the text states: 1 (Joule, 17 December 1840, Cork, 447 and 530 days, 977 days), 2 (Mayer, Holtzmann, 374, 838, 365), 3 (Joule, 890, 817, 781.5, 6 August 1845, 1163 days, Griesinger), 4 (23 July 1847, 716, 674 and 1879 days), 5 (4 June 1849, 682 days, Oak Field, 772.692), 6 (16 October 1848, 233 days, 6 June 1849), 7 (Bruchsal, 1318 days, 5 February 1855, 15 September 1858). Join 0 (chapter 14 to 15.1): "Chapter 14", 436.08, 425, 365, 30 November 1878 and 13 332 days. Join 8 (15.8 to chapter 16): "chapter 16", Thomson, 5 June 1848 and 11 135 days, in the three closing paragraphs. No text of the sections was changed for a join.
6. Three late edits after the first write (the 890 and 781.8 items, section 2) changed the file by three passages and `assemble.py` by three edits; the file and the script were compared before and after.
7. Line endings. The first write has CRLF (the Windows text mode of Python); the file was changed to LF, as `ch14/chapter14.md` has. The scripts read both forms.

## 5. Joins (checked by `xref_check.py`)

0 (chapter 14 to 15.1), 1 to 7 (the closing paragraphs of 15.k and the first paragraph of 15.k+1 share the dates and the numbers in `JOINS`), 8 (15.8 to chapter 16: the paragraph "The numbers of the chapter that the next chapter needs" names chapter 16, Thomson's paper of Monday 5 June 1848 and the 11 135 days).

## 6. Duplicates (scan of 9-word shingles across sections)

A scan of the text of the sections gave 45 runs of 9 words or more that two sections share, and 7 distinct runs of 14 words or more. The 7 are quotations or conversion rules that two sections use each for its own purpose, and they stay:
- the 44 words of Joule's sentence "The question of priority as to the mechanical equivalent of heat I regarded as ..." in 15.7 and 15.8;
- the rule that one degree Celsius is 1.8 degrees Fahrenheit and the heading of the table of conversion (22 and 19 words) in 15.2 and 15.4;
- "no change of temperature occurs when air is allowed to expand in such a ..." (20 words) in 15.3 and 15.4;
- Joule's list of the masses of the apparatus (19 words) in 15.4 and 15.5;
- the dates of Griesinger's letter (16 words) and the sentence on the citation of Joule's experiment on air (13 words) in 15.4 and 15.5;
- "436.08 is 2.61 per cent above 425 and 19.47 per cent above 365" (14 words) in 15.1 and 15.8 (the join with chapter 14 and the loop that closes it).
No run is a repeated paragraph of one author.

## 7. Working names removed; relaxations of the checks

- The body and the notes have no working name outside quotation marks (the list is the one of ch14). A quoted period word, for example "agent", passes.
- The checks were not relaxed. Three changes of the check are changes of data: the chapter numbers (15, with 8 sections), the range of the equations of section 15.1 ((15.1) to (15.18)) and the tokens of the joins.

## 8. Planted-copy tests of `xref_check.py` (copies in a scratch folder)

1. The body of 15.1 with "This section follows EVIDENCE.md and ...": FAIL (internal citation in body [EVIDENCE], line 72).
2. The body of 15.1 with `The old word "step 3 of the agent" is a quotation.`: PASS.
3. Note 158-2 with "Type H" changed to "Sort X": FAIL (note 158-2 has no type letter D, R or H).
4. Note 158-2 with "See the plan and LEDGER.md." added: FAIL (working name in note 158-2 [the plan], and two more).
5. The body with "(15.479)": FAIL (cited but not anchored).
6. The first paragraph of 15.8 without "1318 days": FAIL (join 7 to 8: '1318 days' is not in the first paragraph of 15.8).

## 9. Checks run (`python -X utf8 -I`, from ROOT)

- `code/ch15/assemble.py`: identical to the file; PASS.
- `code/ch15/xref_check.py`: PASS (130 numbers anchored: 29 with a tag, 122 with a bold label, 21 with both; 260 citations, 130 distinct; 51 notes with 51 distinct markers; 40 citations of (15.1) to (15.18), all equations of 15.1; 26 numbers out of order; joins 0 to 8).
- `code/ch15/symbol_scan.py`: 0 undeclared uses; PASS.
- `code/ch15/problems.py`: 53 checks of the solutions; PASS.
- `code/ch15/units.py` (190 checks), `ch15_modern_values.py` and `ep151_numbers.py` to `ep158_numbers.py` (65, 116, 80, 98, 78, 112, 80 and 127 checks): PASS (each).

## 10. End matter

`<!-- HAND-WRITTEN END MATTER START -->` to `<!-- HAND-WRITTEN END MATTER END -->` holds: "Notation of the chapter" (N1 rules, N2 symbols, N3 values that conflict, N4 uncertainty, N5 numbering, N6 symbols that the sections add), "Not found" (8 items, one per section), "Problems" 15.1 to 15.8 with parts (a) to (d) (15.8 has a part (e)), and "Solutions", which `problems.py` recomputes. The end matter was written once and is kept by the script from the existing file.

## 11. For the main session (files that this stage did not change)

1. `EVIDENCE.md` line 54278 and the frame (15.426): the figure 0.37 per cent for Table V should be 0.38 (the head formula gives 0.9962 of the printed E, 0.38 per cent; chapter 15 states 0.38).
2. `EVIDENCE.md`: 772.546 should be 772.544 (0.998775 times 773.492 is 772.544; 15.8).
3. `EVIDENCE.md` line 3259: Tyndall's letter is dated 11 January 1866 on the image of p. 374; the file has 1865.
4. `EVIDENCE.md` tie T-T2: the letter of Clausius is from Zürich; the file says Bonn.
5. Chapter 17, "Not found" item 38 (about line 2673) and note 170-24 (about line 2789): they say that the first edition of Mayer's book of 1845 was not read or not found. Chapter 15 read pp. 11 and 13 to 16 of the first edition on images (MDZ bsb10134292; 15.3) and states its numbers. The two places in chapter 17 need the same correction; the claims of D15.1 do not change.
6. The open conflict about Joule's £200 (the grant of the Royal Society, Reynolds p. 163, against the funds of the committee of the British Association, 15.8) is stated in the text and in N3. Chapter 17 and the ledger should carry it as open.
7. The ledger and the frame give 781.5 where the paper of 1847 adopts 781.8, the mean of 781.5 and 782.1; the frame (15.306) has 773.762 as the water row where it is series 2 (mercury in air). Both are corrected in the chapter text only.
8. Joule's 1389.5 (the print of 1855) against 1389.6 (772 x 1.8) is a difference of the print (15.7, N3). The ledger should carry it as an open doubt.

## 12. Doubts and open items

- The sections were read in slices: 15.1 to 15.3 and the situations, consequences and notes of the others, with the contexts of the checks. The middle parts of 15.4 to 15.8 were checked by script only (anchors, notes, letters, joins, numbers by the saved code). A reading of each section at proof stage is not done.
- Notes 150-1 and 150-2 give the types of the sources as the frame stated them; the sources were not opened again in this stage.
- The 7 repeated runs (section 6) stay by the rule of ch13 and ch14; a reviewer may ask for pointers in place of some.
- The N6 meanings of $C$ in 15.5 and of $q$ in 15.3 repeat the printed letters and do not give a physical meaning that the print does not give.
- The row ids that stay in the notes (such as `15:L-H15-14`, T-M1) are working labels from the ledger; ch14 keeps the same form. A reviewer may ask for their removal.
- The solutions use the data of the problems, not measurements: they are computations, not claims about the past.
- Join 8 is a statement by this chapter (Thomson, 5 June 1848, 11 135 days); chapter 16 is not read in this stage.
