# Chapter 26: assembly of the eight rewritten sections

State: FINAL, 23 December 2026. `chapter26.md` and `chapter26.html` hold the eight rewritten sections: 165 equations, 225 notes, 8 problems with solutions, 33 pictures, 12 drawings, about 64,400 words with markup and notes. The text before the rewrite is in git (commit 7d9ac27 and earlier).

## Files

- `CH26-FRAME.md`: new chapter head, new list of tags (Part 2) and joins (Part 3).
- `END-MATTER.md`: new, in the format of Chapter 27 (symbol tables by section, "Not found", eight problems and solutions).
- `FIGURES.md`: anchors corrected. `add_figures.py` reads anchors, captions, text alternatives and links from this file. The plate of the thesis moved from 26.4 to 26.5, whose Situation describes it.
- `../code/ch26/write_chapter.py`: new. It assembles without the working comments; `assemble.py` would keep them.
- `../code/ch26/checks.py`: new. The protected `chapter_checks.py` reads only the old format of problems and symbol tables. `checks.py` calls the same functions through the reader for the Chapter 27 format.
- `../code/ch26/solutions.py`: new, recomputes the eight solutions.
- `../code/ch26/{add_figures,build_html,check_links,render_check}.py`: rewritten, they call the shared scripts of Chapters 28 and 38.
- Unchanged: `../code/ch26/{assemble,chapter_checks,ch26_copy_step6}.py`.

## Removed scripts

No other file loads them: `break_wide.py`, `repair_checks.py`, `units.py`. They read the old chapter text or the old frame. `fig/andrews-pressure-proxy.png` and `fig/maxwell-coexistence.png` are also removed: only the old chapter page used them.

## Edits in the sections

| Section | Edit |
|---|---|
| 26.1 | First sentences join it to §25.8. (26.9), (26.16) and (26.17) broken for narrow screens. Two end-of-proof marks stand on their own line. |
| 26.2 | Cites (26.185) and (26.186) by number. (26.69), (26.71b) and (26.76) broken for narrow screens. |
| 26.3 | (26.121), (26.121a), (26.122), (26.122a), (26.122b) and (26.125a) broken. |
| 26.4 | Cites (26.64), (26.68), (26.71), (26.72), (26.73), (26.76) and (26.77) by number. (26.182c), (26.182d), (26.182g), (26.182n), (26.184), (26.185c) and (26.185d) broken. One inline formula in the proof of Theorem 5 made shorter: it ran 11 px over the page at 768 px. |
| 26.5 | Cites (26.122), (26.182b), (26.183) and (17.155) by number. New comparison of (26.259) with (18.130) of §18.3. (26.241), (26.243), (26.244), (26.247), (26.248), (26.251), (26.254), (26.258) and (26.264) broken or shortened. |
| 26.6 | Cites (26.64), (26.182), (26.186) and (26.189) by number. Units set as upright text. (26.301), (26.303), (26.306), (26.307), (26.312), (26.314) and (26.315) broken. |
| 26.7 | Cites Theorem 26.5-B, (26.244), (26.248) and Theorem 1 of §26.3 by name or number. |
| 26.8 | Cites (26.73), (26.74), (26.244), (26.257), (26.259) and (26.260) by number. The reason why the scaling differs from that in §26.2 is stated. Order of the Consequence changed so that it ends on the question of §27.1. (26.421), (26.422), (26.423), (26.429), (26.430), (26.431) and one display without a number broken; the arguments of $Q_N$ in (26.431) are dropped. |

## Overlaps

- Scaling of the configuration integral: (26.73) scales with the volume of the vessel, (26.430)–(26.431) with the length of the force. Both stay; 26.8 gives the reason.
- $f_v=-p$ is proved once, (26.121b). 26.7 cites it and adds the temperature derivative.
- Cooling: §18.3 has the constant attraction only, (26.259) also has $b$. 26.5 states the two factors.
- The pressures 43 and 36 atmospheres are told in the Consequence of 26.5 and again in part 1 of 26.7, with the quotation there.

## Later chapters

Read: every place in Chapters 27, 29 and 39 that names §§26.3 to 26.7, (26.122) or (26.243). The new text supports each. No other chapter after 26 names an equation or section of Chapter 26.

## Corrections of data and links

- `andrews1869.csv` had five wrong digits in four rows. Printed values, from the page images: Table I row 2, 1/δ = 48.76 (was 48.75), and row 3, 1/ε = 80.90 (was 80.96), p. 581; Table II row 1, 1/δ = 46.70 (was 48.76) and 1/ε = 67.26 (was 67.25), p. 582; Table V row 1, 1/δ = 56.80 (was 56.90), p. 585. `ep261_measurements.py` no longer has a table of corrections. `figures.py` used 80.96 for the trace of air and now uses 80.90. Two drawings changed: `andrews-pressure-proxy.svg` and `trace-of-air.svg`.
- `figures.py` had 38.5 and 58.0 atmospheres for the equal areas at 0° and 28.30°. The rounded results are 38.4 and 57.9, as in the text of 26.7. The curve did not change.
- Thomson's *Collected Papers* of 1912: leaf = page + 109. The page numbers on leaves n386 (p. 277), n389 (p. 280), n390 (p. 281) and n393 (p. 284) were read. `FIGURES.md` and `img/MANIFEST.md` had n389 for p. 277 and n393 for p. 281; they now have n386 and n390. The links in 26.3 and the leaf n76 (p. lxxi) were correct. The two picture files show pp. 277 and 281.

## Renumbering against the old chapter

Fixed for later chapters: (26.122) and (26.243). In 26.7: old (26.362) is (26.364); old (26.363) and (26.364) are (26.369); old (26.365) is (26.373); old (26.366) is (26.371b); old (26.367) is (26.370) with (26.371). (26.121a) and (26.121b) are cited by 26.7 and must stay.

## Checks

- PASS: `write_chapter.py`, `add_figures.py`, `checks.py`, `build_html.py`, `tag_check.py`, `solutions.py`, `figures.py`, the eight section scripts, `check_links.py` offline (686 anchors, 942 links), `render_check.py` at 1400, 768 and 390 px.
- Greatest sideways scrolling of a display at 390 px: 14 px, (26.188).
- `chapter_checks.py` of Chapters 27 to 39: the output is the same as before the assembly. Chapter 33 failed before and fails in the same two places (note 333-25, symbol d in §33.6).

## Open points

- The writer of 26.3 proposed the first print of Thomson's dotted figure (*Proceedings of the Royal Society* 20, p. 4, archive.org proceedingso20187172roya n21). The chapter keeps the reprint of 1912, with the year in the caption.
- `check_links.py --online`: 135 of 139 sources answer. `doi.org/10.1119/1.12877` refuses automated requests (403). Three gave a timeout in three runs: the reproduction of Mendeleev's table (premisrecerca.uvic.cat) and two biographies (resources.huygens.knaw.nl, van der Waals and Rijke). Open them once by hand.
- `chapter_checks.py` of Chapter 26 does not read the new format; use `checks.py`.
- Sources that were not opened are in "Not found" of the chapter.
