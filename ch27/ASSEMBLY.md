# Chapter 27: assembly of the eight rewritten sections

`chapter27.md` and `chapter27.html` are not written. They still hold the text before the rewrite.

## Files

- `CH27-FRAME.md`, Part 1: new chapter head. Parts 2 and 3 are unchanged.
- `END-MATTER.md`: new (symbol tables, "Not found", eight problems and solutions).
- `../code/ch27/solutions.py`: new, recomputes the eight solutions.
- `ep271.md` to `ep278.md`: the edits below. No `####` heading changed.

## Edits in the sections

| Section | Edit |
|---|---|
| 27.1 | Dana and the offer of 1880: one sentence that points to 27.8. Verrill and the funds: one sentence that points to 27.4. Open region `D` is now `\Gamma`. Note 271-6: type label form. |
| 27.2 | Entropy footnote: the uses of the word now point to 27.1. Matrix `H_u` is now `\Lambda_u`; determinant `D` is now `\det\Lambda_u`; `D_\omega^3` is now `\partial_\omega^3`. The clay sentence at the end is now reported, not quoted (27.3 quotes it in full). Note 272-11: type label. |
| 27.3 | "owns" is now "derives". The constructed surface is cited as (27.77). Note 273-17: the journal link that gave 404 is replaced; type labels in 273-9 and 273-17. |
| 27.4 | New lemma with proof: a cone with finitely many generators is closed. The separation step is now proved (nearest point). Euler identity: one sentence that cites (27.241b). Matrix `H` is now `\Lambda`; region `D` is `\Gamma`; minor `D_i` is `({\rm adj}\,\Lambda)_{ii}`; Gibbs's change `D` is `\Delta`. Bare "§n" is now "heading n". |
| 27.5 | Numbers (27.190) and (27.203) added. Heat capacity `C` is now `C_V`. |
| 27.6 | Numbers added (table below). `\Phi_\alpha` is now `\Theta_\alpha` (`\Phi` is the test function of 27.4). "§27.6.1" and "§27.6.2" are now "heading 1" and "heading 2". |
| 27.7 | (27.198) added for the wall. |
| 27.8 | "In 1880" for the Hopkins offer. (27.218) and (27.242) added. Note 278-1: the date July 1878 now cites Gibbs's letter of 11 December 1891. |

The eight frozen displays (27.242), (27.244), (27.245), (27.254), (27.361), (27.363), (27.423) and (27.424) are the same as in `chapter27.md`, compared without spaces.

## Joins

26.8 to 27.1 and 27.8 to 28.1 fit the neighboring chapters without a change. At 27.2 to 27.3, 27.2 now reports the clay-model sentence and 27.3 quotes it.

## Numbers that one section cites from another

These are all the equation numbers that a section cites from another section.

| Place | Number | Content |
|---|---|---|
| 27.3 | (27.77) | Constructed surface |
| 27.4 | (27.241b) | $U=TS-pV+\sum_i\mu_im_i$ |
| 27.5 | (27.77) | Constructed surface |
| 27.5 | (27.190) | $dU$ with potentials |
| 27.5 | (27.203) | Reaction condition, molar |
| 27.6 | (27.194) | Equal $T$, $p$, potentials |
| 27.6 | (27.246) | Gibbs–Duhem |
| 27.6 | (27.206) | Test for a new part |
| 27.6 | (27.197) | Absent component |
| 27.6 | (27.202) | Reaction condition with mass coefficients |
| 27.7 | (27.198) | Wall that passes some substances |
| 27.8 | (27.218) | $C_V>0$ |
| 27.8 | (27.242) | $F$ and its differential |

## Later chapters

Chapters 28, 29, 30, 31, 35, 38 and 39 were searched for "Chapter 27", "Section 27.", "§27." and "(27." numbers. The new text supports the sentences found. One older imprecision: `chapter35.md` line 24 gives (27.361) as "the entropy of mixing". (27.361) is the entropy of the gas mixture; the entropy of mixing is (27.363). The display is unchanged from the previous Chapter 27.

## Open

- Told twice, left as they are: the advance sheets (27.3 heading 7 and 27.4 Situation); the water, hydrogen and oxygen quotations (27.4 and 27.6); the gas cell of Gibbs p. 510 (27.7 Consequence and 27.8 heading 3).
- The tag numbers changed with the rewrite. `FIGURES.md` still names (27.66) for the constructed surface; it is now (27.77). The figure files were not edited.
- Text edits can move an image anchor that is tied to a paragraph. Run `add_figures.py` and check its result.
- `R_k` in 27.4 is Gibbs's own letter for determinants and also differs from the gas constant; the text says so. `C`, `M` and `H_i` in (27.361) and (27.363) are fixed displays; 27.7's symbol table declares them.
