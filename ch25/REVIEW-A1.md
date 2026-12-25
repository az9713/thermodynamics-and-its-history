> **Rewrite review before repairs.** The last chapter version committed before this file appeared was [`8e97b13`](https://github.com/az9713/thermodynamics-and-its-history/blob/8e97b13/ch25/chapter25.md). See the [repaired rewrite at `ec062d7`](https://github.com/az9713/thermodynamics-and-its-history/blob/ec062d7/ch25/chapter25.md) before acting on these findings.

STATUS: COMPLETE

# Chapter 25 review A1: head, §§25.1 to 25.4, Problems 25.1 to 25.4

**Verdict: 2 blocking items, 11 non-blocking items.** The displayed equations of the four sections agree with independent derivation. The counts of the chance test, the question marks and the inversions agree with recomputation. The two blocking items are in §25.2: a statement about Newlands's numbers that is false for zinc and yttrium (their exchange raises two of the three test counts by 6), and a statement on an inserted element that is true for only two remainders.

Line numbers: section file first, then `ch25/chapter25.md`. The section files and the reader text of these sections have the same text (compared line by line, links removed).

## Special questions

1. **Chance test.** Counts and means confirmed (n = 53, 71, 106; S = 39, 54, 58; means 6.75, 9.04, 13.49). The null model is stated exactly. The family lists, the cut at 28 and the 13 divisors are stated as choices. The choice of the ordering quantity is stated in subsection 7. Missing: the change of the numbers of zinc and yttrium (A1) and one sentence that the count tests no prediction (B2).
2. **Passages with no result and little history.** Three, in B5.
3. **Inversions.** Confirmed: 7 in the German table, 3 adjacent; 6 in Meyer's.
4. **Question marks.** Confirmed: 10 in the Russian table as printed in the text; 11 in the German print, counted on the page image.

## Blocking

### A1. "'By number' measures the order of the weights" is false, and one choice made after the fact is missing (§25.2)

`ep252.md:202`; `chapter25.md:499`.

The paragraph says that the column "By number" measures the order of the weights, and it names only the four exchanges as moves. The two printed tables differ also in two numbers. The 1865 table (page image `img/newlands-1865-p83.jpg`) has Zn 25 and Y 24. The 1866 table (`img/newlands-1866-p113.jpg`) has Zn 24 and Y 25. Both years cannot follow the order of the weights unless a weight changed. Newlands's own list of July 1864 has yttrium 64 and zinc 65 (read in the machine text of the 1884 reprint, pp. 5–7, note 252-5), and Mendeleev's table in §25.3 has Yt 60 and Zn 65,2. On those values the 1865 numbering follows the weights and the 1866 numbering puts the heavier element first. The 1865 letter itself speaks of "a few slight transpositions" (`img/newlands-1865-p83.jpg`).

The effect on the test: with zinc at 24, all of G 3, Mg 10, Ca 17, Zn 24, Sr 31, Cd 38 and Ba 45 leave remainder 3 on division by 7. With zinc at 25, six of the 21 pairs of that set fail. My recount gives S = 39, 54, 58 for 1866 and 39, 48, 52 for 1865 (the text prints the latter three without the cause).

Replacement for the two sentences from "The four exchanges do not enter" to "...left each element its number.":

> The four exchanges do not enter $S$ by number, because an exchange moved cells between rows and left each element its number. One change of number does enter it. The table of 1865 numbers yttrium 24 and zinc 25; the table of 1866 numbers zinc 24 and yttrium 25, and the print gives no reason. At 24, zinc leaves the same remainder as beryllium, magnesium, calcium, strontium, cadmium and barium. The change raises $S$ from 48 to 54 for the narrow list and from 52 to 58 for the wide list, and leaves it at 39 for Meyer's list, which omits zinc. Newlands's list of July 1864, with 64 for yttrium and 65 for zinc, puts yttrium first.

Replacement for the last sentence of the same paragraph:

> The column "By row" therefore measures the arrangement after Newlands had adjusted it. The column "By number" measures the numbering of 1866, which follows the weights except where Newlands changed it, as at zinc and yttrium.

Three other places need no change: "8 of 56 in 1866" (subsection 4), the Consequence line (`ep252.md:421`; `chapter25.md:728`) and the grid caption "eight cells". Each counts cells that are off their place in the column layout, and zinc and yttrium are not off their places in that sense.

Not checked: the yttrium weight that Newlands used in 1866; the page image of the 1884 reprint.

### A2. An inserted element does not change divisibility for every straddling pair (§25.2, after (25.66))

`ep252.md:237`; `chapter25.md:534`. "A pair that straddles the new element therefore loses or gains divisibility by 7" is false. By (25.66) the difference rises by 1. A difference of 7 becomes 8 and loses divisibility; 6 becomes 7 and gains it; 3 becomes 4 and neither happens. Replacement:

> A pair that straddles the new element therefore loses divisibility by 7 if its difference was a multiple of 7, and gains it if the difference was one less than a multiple of 7, while its difference of atomic weight stays what it was.

## Non-blocking

### B1. The row "Entries out of weight order" mixes two readings (§25.2, subsection 10)

`ep252.md:415`; `chapter25.md:722`. The 1864 cell says that the pair is in order, in a row about entries out of order. The 1866 cell counts exchanges of cells and omits zinc before yttrium. Replacement:

> | Entries out of weight order | None at I 41, Te 42 | 4 exchanges of cells; Zn numbered before Y | 4 falls in columns | 2 reversals in rows |

### B2. The test is not said to be a description after the fact (§25.2, "The conclusion is limited")

`ep252.md:204`; `chapter25.md:501`. The null model is stated exactly, and the text names the chosen families, the cut and the 13 divisors. It does not say that S tests no prediction. Add after "The conclusion is limited.":

> The count describes a finished table. Its author chose the ordering quantity and the numbering after trying other schemes (subsection 7). It is not a test of a prediction made before the arrangement.

### B3. A missing word in §25.4, subsection 3

`ep254.md:135`; `chapter25.md:1202`. "Meyer's weights would still make all three in the order of the abstract" does not say what the three are. Replacement:

> In the order of the abstract, Meyer's weights would still give all three inversions, since 199.8 exceeds 196.2 and 207.5 exceeds both 202.7 and 206.4.

### B4. A premise of the tellurium proposition is not listed (§25.3, part 7)

`ep253.md:227`; `chapter25.md:973`. P1 to P3 do not say that Te and I stand in one column; the proof uses it. The words "with these columns" carry it only indirectly. Replace the P1 sentence:

> (P1) The lines gather elements of like chemistry, so tellurium stands on the line of selenium and iodine on the line of bromine, both in the column that follows Se and Br.

### B5. §25.2, passages that serve no result and little history (special question 2; the section has 8,238 words)

1. `ep252.md:282–344`; `chapter25.md:584–646`: Odling's three difference tables (18, 17 and 10 rows). The later text uses only the ranges, the means, the gold misprint and the two statements on intermediates. Proposed replacement for the three tables and their lead sentences: "Odling then tabulated differences on pages 644 and 645: 18 pairs that differ by 84.5 to 97 (mean of the printed values 90.3), 17 pairs that differ by 39.5 to 49.5 (mean 45.8) and 10 pairs that differ by 15 to 17 (mean 16.1). In the first table the line for gold prints 296.5 for 196.5, and in the second the line for W and V gives 48 for a difference of 47." This keeps every result and removes about 450 words. Keep the tables if the chapter wants Odling's page in full.
2. `ep252.md:129`; `chapter25.md:416`: "Check on the table of 1865". It verifies an identity already proved and checked on 1866. One sentence is enough: "In 1865, 15 cells have a displacement, and 30 steps join cells of equal displacement." It also holds the only list of which cells differ in 1865, so keep the Zn and Y values (see A1).
3. `ep252.md:405–417`; `chapter25.md:712–724`: subsection 10 repeats subsections 2, 3, 8 and 9. Only the last paragraph (iodine before tellurium in 1864) adds a fact.

The other passages serve a result (the divisor table, the cut at 28, the insertion) or a dated act.

### B6. The head (§ "Results used") omits two uses

`chapter25.md:11–17`. §25.1 also takes the diamond value from §38.1, a later chapter, and §25.3 answers a question of §24.8. Neither is listed. Add:

> - §24.8: the calendar of the date 17 February 1869 (§25.3).
> - §38.1, a later chapter: Weber's printing of Regnault's specific heat of diamond (§25.1).

### B7. Solution 25.3 does not say that the exchange is hypothetical for weight

`chapter25.md:2778`. "With the two exchanged, both spacings would be 19" is correct. It does not say that the exchanged list is no longer in order of the printed weights. Add: "That list would not be in the order of the printed weights 128 and 127."

### B8. A working name in a caption (§25.2, the histogram)

`chapter25.md:473` (the caption is made by `code/ch25/add_figures.py`). "with the seed of the section's script" is a working name in reader text. Replacement: "with a fixed seed".

### B9. The status table attributes the family lists to Newlands (chapter head)

`CH25-FRAME.md` Part 1; `chapter25.md:24`. The test uses Meyer's families and this book's lists. Replacement for the row's claim:

> Steps of 7 follow from writing numbers down columns of seven; in the table of Newlands, chemical families stand at multiples of 7 more often than random labels would

### B10. A typo (§25.1, part 3, "Which properties recur")

`ep251.md:135`; `chapter25.md:192`. "*irides*,;" has a comma before the semicolon. Replacement: "*irides*;".

### B11. The 1865 sentence does not give the author's own reservation (§25.2, subsection 3)

`ep252.md:86`; `chapter25.md:373`. The 1865 letter says that the elements are in the order of their equivalents "with a few slight transpositions". The text omits this, and it bears on the null model. Add after "The table of 1865 has the same layout with a few differences.":

> Its author wrote that the elements stand in the order of their equivalents "with a few slight transpositions".

## Checks that passed

- **§25.1.** (25.1) to (25.7), the two-series proposition, both helix propositions, the slopes −15, +17, −3, the crossings 188 and 200, the table of misses (12 covered bodies, 9 exact), 0.19 and 0.46, and the diamond reconstruction (44.25; 44.16 to 44.33).
- **§25.2, chance test (special question 1).** Recomputed with my own code: n = 53, 71, 106; S = 39, 54, 58; by row 48, 69, 75; means 6.75, 9.04, 13.49; all set rows; divisors 2 to 14; 37 and 30 sevens; 8 and 15 displaced cells; insertion range 31 to 58. Exact chances 4.05e-13, 1.98e-13, 4.1e-10, 5.2e-10, 2.7e-8, 0.033, 0.00034; the wide heavy half 0.0062 by 200,000 draws. In my 100,000 draws with another seed the maxima were 35 (wide) and 28 (narrow), so no draw reached 58 or 54. (25.61), (25.62), (25.67), (25.68), the 22 differences and Odling's three means.
- **§25.3 (special question 4).** The table in the text has 66 entries, 62 with a symbol, 63 symbols and 10 question marks. The German page image (`img/mendeleev-1869-p405.jpg`) has 11: the same ten and Bi = 210?. (25.121) to (25.128), the ordered list, places and steps, the recurrence and the absence of a period of 7, the dates and weekdays.
- **§25.4 (special question 3).** From the printed table: 7 inversions, 3 of them adjacent (Te over J, Hg over Au, Bi over Tl); the German page image agrees. Meyer's table: 54 cells, 55 symbols, 11 dashes, 6 inversions. (25.181) to (25.193), the 37 differences, 630, the indium bounds and the atomic volumes.
- **Problems and solutions 25.1 to 25.4.** Each has its data; the results agree.
- **Drawings.** Looked at full renders of the six SVG files of §§25.1 to 25.4 (helix, flat cylinder, grid of sevens, histogram, weight order, atomic volumes). No disagreement with the text apart from B8.

## Not checked

Quotations, translations and printed source values (Reviewer B), except the three page images named above. The Faraday Lecture column of the table in §25.3. The rendered HTML page, at 390 px or any width; the drawings were viewed as SVG files. The symbol tables of §§25.5 to 25.8.
