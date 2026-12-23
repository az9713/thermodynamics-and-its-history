f = (__import__('os').path.expanduser('~') + "/Downloads/my_history_book/.ignore/step6/ch21/parts-sunto/03-inventory-symbols.md")
t = open(f, encoding="utf-8", newline="").read()
old = "| ½ molecule, \"O½ = O⅛ ... \" in T7 | half or an eighth of a molecule: the atom as a fraction of the molecule | 16 (T7) | the print's table of atoms against molecules (T7) |"
assert t.count(old) == 1
new = ("| second kind of symbol for the molecule of an element (ornamental capital letters in the first column of T7), with the fractions ½ and ⅛ and ⅙ as exponents, e.g. the atom of oxygen as \"O½ = O⅛\" of the symbols for ordinary and electrised oxygen | "
       "a fraction of the molecule as the atom: the atom of hydrogen is ½ of the molecule of hydrogen, the atom of oxygen ½ of the molecule of ordinary oxygen and ⅛ of electrised oxygen, the atom of sulphur ½ of the molecule above 1000° and ⅙ of the molecule below 1000° | 16 (T7) | "
       "the print says (p. 16): \"I give to the molecules of the elements symbols of a different kind from those employed to represent the atoms\"; the glyphs cannot be written in plain text; the second column of T7 has H, H², O, O², O⁸ (printed \"O^S\" in the OCR), S, S², S⁶, H²O, H²S |")
t = t.replace(old, new)
open(f, "w", encoding="utf-8", newline="\n").write(t)
print("ok")
