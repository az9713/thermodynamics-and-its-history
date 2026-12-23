f = (__import__('os').path.expanduser('~') + "/Downloads/my_history_book/.ignore/step6/ch21/parts-sunto/06-pagemap-c.md")
t = open(f, encoding="utf-8", newline="").read()
def sub(old, new):
    global t
    assert t.count(old) == 1, old
    t = t.replace(old, new)
sub("| 23 | 30 | `pp. 339-40]` | OCR head | specific heats (heats) | none |",
    "| 23 | 30 | `pp. 339-40]` | OCR | the heat consumed by a molecule is proportional to the number of atoms; \"the weight 200 of mercury also corresponds to half a molecule of free mercury\" is the reading to test against the table of molecular weights (heats) | none |")
sub("| 25 | 32 | `pp. 341-2]` | OCR head | specific heats (heats) | none |",
    "| 25 | 32 | `pp. 341-2]` | OCR | atomic formulae set against the formulae of the molecules (Hg = 200, HCl = 36.5, HBr = 81, HI = 128, HgCl = 235.5, HgBr = 280, HgCl² = 271, HgBr² = 360, HgI² = 454); \"The comparison of these formulae confirms still more the preference which we must give to the atomic formulae\" | none |")
sub("| 26 | 33 | `[P. 342` | OCR head | specific heats (heats) | none |",
    "| 26 | 33 | `[P. 342` | OCR | the atoms of chlorine, bromine, iodine and hydrogen are ½ volume, the atom of mercury a whole volume; the two chlorides of copper; Cu = 63 and its specific heat (heats) | none |")
sub("| 27 | 34 | `PP. 342-3]` | OCR head | specific heats (heats) | none |",
    "| 27 | 34 | `PP. 342-3]` | OCR | table of the compounds of copper (weights, specific heats, number of atoms) (heats) | none |")
sub("| 28 | 35 | `[PP. 343-4` | OCR head | specific heats (heats) | none |",
    "| 28 | 35 | `[PP. 343-4` | OCR | K = 39, Na = 23, Ag = 108 from specific heats; table of chlorides, bromides, iodides of K, Na, Ag (heats) | none |")
sub("| 29 | 36 | `p. 345]` | OCR head | specific heats (heats) | none |",
    "| 29 | 36 | `p. 345]` | IMG | the molecules of K, Na, Li, Ag: \"cannot answer the question directly\"; gold AuCl; metals with MCl² (heats) | none |")
sub("| 30 | 37 | `[PP. 345-6` | OCR head | specific heats (heats) | none |",
    "| 30 | 37 | `[PP. 345-6` | OCR | table of atomic weights and specific heats of I, Hg, Cu, Zn, Pb, Fe, Mn, Sn, Pt, Ca, Mg, Ba (12 rows; heats) | none |")
sub("| 31 | 38 | `P. 347]` | OCR head | specific heats; list of chlorides begins | none |",
    "| 31 | 38 | `P. 347]` | IMG | perchlorides of tin and iron; the atom of zinc and Gerhardt's contemporaries; the print's own warning on the molecules of the metals | none by name (\"other chemists\", \"chemists\") |")
sub("Required pages among these (head `[PP. 338-9` to `P. 350]` is heats's; mine are pp. 22 and 24 names, and the pages 32 to 35 on Gerhardt and the capacity): recorded below.",
    "Required for this task among these: the sentences that name a person (pp. 22, 24, 32, 33, 34) and the print's statements of a gap (pp. 29 and 31, below); the rest is heats's. Pages read on the image: 22, 24, 29, 31, 32, 33, 34, 35. Pages 23, 25 to 28, 30: text layer only (OCR), heads read from the OCR.")
sub("Woestyn and Garnier have shown that the state of combination does not notably change the calorific [capacity]\" (the sentence goes on to p. 23).",
    "Woestyn and Garnier have shown that the state of combination does not notably change the calorific\" (the page ends at \"calorific\"; the sentence goes on to p. 23, OCR: \"capacity of the atoms ; and since this is almost equal in the various elements, the molecules would require, to heat them 1°, quantities of heat proportional to the number of atoms which they contain\").")
t = t.rstrip("\n") + """

### p. 29 (idx 36; head "P. 345]") IMG (the print's gap on the metals)
- quote (IMG): "Are the atoms of potassium, sodium, lithium, and silver equal to ½ molecule, like that of hydrogen, or equal to a whole molecule, like that of mercury ? As the vapour densities of these elements are wanting, we cannot answer the question directly ; I will give you later some reasons which incline me to believe that the molecules of these elements, like that of hydrogen, are composed of two atoms."
- quote (IMG): "Not knowing the density in the gaseous state of these lower or only chlorides, we cannot show directly the quantity of chlorine existing in their molecules, yet the specific heats of these free metals and of their compounds show what I have said above."
- **gap named by the print (R1): for K, Na, Li, Ag the molecule is not known from a vapour density; the atom is not fixed by the law of atoms alone.**

### p. 31 (idx 38; head "P. 347]") IMG (the print's gap on the metals, and zinc)
- quote (IMG): "For zinc there are some volatile compounds which confirm the atomic weight fixed by me. Chemists believing chloride of zinc to be of the same type as hydrochloric acid, made the atom of zinc Zn = 33, that is half of that adopted by me ; having then prepared some compounds of zinc with the alcohol radicals, they were astonished that, expressing the composition by formulae corresponding to gaseous volumes equal to those of other well-known compounds, it was necessary to express the quantity of zinc contained in the molecule by Zn². This is a necessary consequence of the quantity of zinc represented by other chemists by Zn² being only a single atom, which is equivalent in its saturation capacity to two atoms of hydrogen."
- **quote (IMG): "Are the atoms of all these metals equal to their molecules or to a simple sub-multiple of them ? I gave you above the reasons which make me think it probable that the molecules of these metals are similar to that of mercury ; but I warn you now that I do not believe my reasons to be of such value as to lead to that certainty which their vapour densities would give us if we only knew them."** (R1 gap named by the print: for most metals the law of atoms is not shown by a vapour density.)
- the page holds the figures "259.6", "117.6 of tin (= Sn)", "142 of chlorine (= Cl⁴)", "325", "112 of iron (= Fe²)", "213 of chlorine (= Cl⁶)" (IMG); they are rows of T9.
"""
open(f, "w", encoding="utf-8", newline="\n").write(t)
print("ok")
