# Assembly of chapter 21 (stage W3), 2026-12-14

Product: `ch21/chapter21.md`. A plain count with the HTML comments removed gives 105,951 words in all: 89,241 in the body (the head 2,365; the nine sections 82,844; the end matter 4,032) and 16,710 in the 137 notes. With the comments the count is 106,542 words (the script prints this figure). Body words per part (notes excluded; each part from its heading to the next "##" heading): head 2,365; 21.1 5,686; 21.2 6,497; 21.3 12,415; 21.4 11,106; 21.5 9,919; 21.6 9,114; 21.7 8,339; 21.8 7,203; 21.9 12,565; Notation 2,746; Not found 551; Problems 596; Solutions 139. The chapter has 8 figure blocks (Fig. 21.1 to 21.8) with 14 images, 132 code comments, 137 notes (head notes 210-1 to 210-4 and 133 section notes in 211 to 219).

## 1. Order of work

1. `code/ch21/assemble.py` reads the head from `ch21/CH21-FRAME.md` (Part 1) and the sections from `ch21/ep211.md` to `ch21/ep219.md`. It applies 178 edits; each asserts its count. The generic rewrites that run last (working words "script", "episode", references to a program file, `[units.py ...]` tags) assert their counts (units 19, "episode" 214, "Episode" 18, "script" 10, "episodes" 8, and others; the script prints them).
2. `chapter21.md` was made by one plain run with `--kept FILE`. The file did not exist before that run. `--force` was never used. A plain rerun prints "identical to the file" and PASS. The hand-written end matter (Notation N1 to N6, Not found, Problems, Solutions) is between the two END MATTER markers of the file.
3. `xref_check.py`, `symbol_scan.py` and `problems.py` were made from the ch20 versions. `xref_check.py` checks: anchors and citations, the type letter of each note, working words in the body and in the notes, a translation for each foreign quotation (193), the joins 0 to 9 (the closing paragraph of chapter 20 and the hand-on to chapter 22), each file of `ch21/img` placed once with a caption "Fig. 21.n.", 11 claims about earlier chapters (grep of chapters 9, 10, 12, 14 and 20), the forms of the facts with two readings, and the list of the 18 numbers out of order in N5. `symbol_scan.py` reads the declared letters from the math cells of N2 and from the rows of N6 (0 undeclared). `problems.py` runs 72 checks (the values of the Solutions and the weekdays of the dates of the Problems). The nine section programs, `units.py` and `ch21_modern_values.py` all print PASS.
4. The drafts, the frame, `BRIEF.md`, `CH21-PLAN.md`, `img/MANIFEST.md` and the files of other chapters were not changed. Nothing was committed.

## 2. AGENT-REPORTS items (FIX AT ASSEMBLY) and frame errors

"Fixed" means that the assembly changed the text, a note or the head. "Left open" means that the item stays, with the reason.

ep211
- The missing "i" in "cioe che volumi eguali" (It. p. 321) against the Liber Liber text: left open. It needs a new look at the image; the stage W3 has no image tool.
- The 1910 date line on p. 55 (OCR garbles "12th"): left open, the same reason. The text keeps the OCR reading and says so.
- A larger image of the nitric oxide cell on It. p. 327: left open, the same reason.
- The join with chapter 20: fixed. Section 21.1 states what chapter 20 ends with (155 and 190 days, "da Gay-Lussac a Clausius", the two meetings at Karlsruhe, the Italian p. 323 not opened). `xref_check.py` checks those words in `ch20/chapter20.md`.
- Two earlier-chapter claims in the head (the memoirs of Avogadro, Ampère): fixed. The anchors are (10.140), (10.270) and (10.240) of chapter 10; the claim about chapter 14 (Regnault's later words about 1840 and 1841) is limited to what chapter 14 quotes.

ep212 and ep213
- Renumber the notes if the note texts disagree with the page images: left open. No new image was read; no disagreement was found in the text. The notes keep their order.
- The relations table in 21.3 points to 21.4 for Gerhardt (21.195) and Regnault (21.196): checked and correct.
- The symbol clash of 21.3: fixed. The numerators of Lemma L are $P_i$ (they were $N_i$), so that $N$ keeps one meaning in 21.3 (the number of molecules of calomel vapour); the display (21.136) uses `\text{}` for "in calomel" and "in the sublimate"; N2 and N6 declare the letters.

ep214 to ep216
- The citations (21.14), (12.190), (12.195), (21.125), (21.126): fixed. `xref_check.py` finds no citation without an anchor.
- Draft terms ("episode", "script", "Part n", "decision Dn", "the first list", "step n", "writer"): fixed by the edit blocks; `xref_check.py` fails on each of them outside a quotation.
- The closing quotation mark of a German quotation in ep216 and the "((21.428))" of ep218: fixed.

ep217 and ep218
- The notes that name other notes ("note 1", "note 2"): fixed. Each now names the section and the first words of the note.
- (21.436) before (21.426) and (21.494) before (21.492): kept on purpose and listed in N5 (the list has 18 numbers).
- The citation of Greenberg and Clark in Nye 1984, made from memory: removed (main-session decision), in 21.429 and in note 218-11.
- The last sentence of ep218 says that Cannizzaro distributed the pamphlet: fixed. Both entries of Treccani name Pavesi; the text says so.
- Note 218-16 says the Piria letters were not seen: fixed. It says that three letters (4 January 1864, 3 March 1865, 8 April 1865) are read as extracts printed in 1883, on the image. The head, 21.434 and the note say "three", not "two".
- Piria's sentence of 1865 typed R: fixed to type D (a quoted letter).
- The word "tie" in (21.434) and in note 218-17: removed.
- Moniteur "Lundi 9 septembre" for Monday 3 September: kept as an error of the print, with both dates.

ep219
- The Kekulé digit (4 or 1), the day of the circular (15 or 16 June 1860), the death of Cannizzaro (10 or 20 May 1910), the start at Alessandria (February, November or the end of 1851): fixed as one form per fact with both readings. `xref_check.py` checks that both readings are present.
- Piria's death (101 days from 8 April 1865 to 18 July 1865): both readings kept in 21.9 and in Problem 21.9 (b).

Other
- Each proof names its premises at the line that uses them, and each general claim is proved or stated as not proved (21.3 Lemma L, 21.5 part 4, 21.6, 21.7, 21.9). A paragraph check over the nine sections found no proof paragraph without a premise or a citation, apart from three introductions.
- "Carlsruhe" is the print's spelling; the text writes Karlsruhe outside quotations. One paraphrase in 21.8 was changed.

## 3. Figures

8 figure blocks, 14 images, each file of `ch21/img` placed once, with its manifest data in the caption: Fig. 21.1 the title page of the Lehrbuch (before 21.6, part 5); Fig. 21.2 the three pages of Couper (21.7, part 2); Fig. 21.3 the two pages of the Revue (21.8, part 1); Fig. 21.4 the Moniteur p. 984 and the Chemical News p. 226 (21.8, part 2); Fig. 21.5 the title page and p. 106 of Meyer, 1864 (21.9, part 3); Fig. 21.6 the portrait of Meyer; Fig. 21.7 the title page of the Orazione of 1863; Fig. 21.8 Wurtz p. 231 and Faraday p. 941 (21.9, part 5).

## 4. Left open, and points for the reviewers

1. The three image items of ep211 (section 2 above) and the ep212 note order.
2. The Orazione of 1863 is shown by its title page only; the text is not read in the chapter, and the caption says so.
3. The studio link of the portrait of Meyer (Hornung) is doubtful in the manifest; the caption keeps the caveat.
4. The Revue circular day (15 or 16 June 1860) and the month of the Nuovo Cimento 7 number (May or 1 December 1858) are not settled; both readings are given (N3, Not found).
5. The 18 numbers out of order are on purpose; N5 lists them. A reviewer should check that no number in the list is out of order by mistake.
6. The Problems use only numbers and dates that stand in the chapter; each date has its weekday checked by `problems.py`.
7. The count "the 14 elements" and other loose phrases of the first problem drafts were replaced by the chapter's own numbers; a reviewer should read the nine Problems once against the text.
