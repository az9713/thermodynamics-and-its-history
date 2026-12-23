# Assembly of Chapter 25

## State

The chapter is the head (`CH25-FRAME.md`, Part 1), the eight sections `ep251.md` to `ep258.md`, and `END-MATTER.md`. The preview has 8 sections, 79 tagged equations, 204 notes, 8 problems and 8 solutions. `chapter25.md` and `chapter25.html` were not written by this step.

Checks: `tag_check.py`, the eight `ep25*_*.py`, `solutions.py`, `assemble.py --preview` and `chapter_checks.py` pass.

## Changed headings (for image anchors)

| Old | New |
|---|---|
| 25.5 `#### 10. Eka-aluminium and eka-silicium` | `#### 10. Eka-aluminum and eka-silicon` |
| 25.6 `#### 3. Ekaaluminium claimed` | `#### 3. Eka-aluminum claimed` |

## Content changes

- Spelling: eka-boron, eka-aluminum, eka-silicon in the book’s text and translations; also “percent” and “analog”. Quotations keep the print.
- Argon and atomic number: one labeled later sentence, in 25.8 part 7. Removed from 25.4 and 25.5.
- Tests of an atomic weight: 25.3 now agrees with 25.5 and with K68 pp. 72–73 (page images n74, n75). Two firm criteria, two aids.
- K68 links: page p is `/page/n{p+2}`. All links already used this rule, except the one in 25.3, which had no page.
- *Berichte* 13, p. 1797, footnote 3: 25.3 part 9 now reports the printed date “18. III. 1. 69” and does not correct it.
- 25.7: masses of oxide and sulfate are `m_o`, `m_s`, because `y` is the height.
- 25.8: the second proof of the vapor density rule is removed; the text cites (25.374).
- 25.5: repeated sentences removed, the Consequence condensed, and the table of numbered places in part 12 removed. 25.2: two sentences removed in part 3 only; part 10 stays because `CH25-PLAN.md` asks for it.
- Cross-references now by number: (25.121) in 25.4, (25.189) in 25.5, (25.305) in 25.7, (25.374) in 25.8. Other references stay as section numbers.
- Notes: “Type” added to the notes of 25.2; wording of note 253-27; new note 253-29; note 255-4 says that a footnote mark is omitted.
- (25.125) is set as a matrix, without the vertical rule, because the symbol check read the column codes as letters.

## Open

- The caption of `scandium-q.svg` in `add_figures.py` writes `Q = 80x/(y − x)`. The text of 25.7 now writes `m_o` and `m_s`. The figure owner must change the caption, and the figure labels if they use x and y.
- 25.5 is about 9,200 words and 25.2 about 8,200. More reduction needs a decision to cut quotations or derivations.
- *Berichte* footnote 3 places the first table on p. 406 of the *Zeitschrift*; the table examined is on p. 405. The note says so.
- Sources that were not opened are listed under “Not found” in `END-MATTER.md`.
