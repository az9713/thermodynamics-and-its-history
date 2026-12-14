f = "law_of_atoms.py"
t = open(f, encoding="utf-8").read()
t = t.replace('''# atoms as the print states them''', '''# T7 (p. 16, head [PP. 333-4): atoms and molecules, weights as printed: name, weight, {el: q}, formula as printed
T7 = [("Atom of Hydrogen", 1, {"H": 1}, "H"), ("Molecule of Hydrogen", 2, {"H": 2}, "H2"), ("Atom of Oxygen", 16, {"O": 16}, "O"),
      ("Molecule of ordinary Oxygen", 32, {"O": 32}, "O2"), ("Molecule of electrised Oxygen (Ozone)", 128, {"O": 128}, "O8"),
      ("Atom of Sulphur", 32, {"S": 32}, "S"), ("Molecule of Sulphur above 1000 (Bineau)", 64, {"S": 64}, "S2"),
      ("Molecule of Sulphur below 1000", 192, {"S": 192}, "S6"), ("Water", 18, {"O": 16, "H": 2}, "H2O"),
      ("Sulphuretted Hydrogen", 34, {"S": 32, "H": 2}, "H2S")]
# atoms as the print states them''')
t = t.replace('check_sums("T9", T9)\n', 'check_sums("T9", T9)\ncheck_sums("T7", T7)\n')
t = t.replace('for tab, rows in (("T2", T2), ("T6", T6), ("T9", T9)):', 'for tab, rows in (("T2", T2), ("T6", T6), ("T9", T9), ("T7", T7)):')
t = t.replace('"total", len(T2) + len(T3) + len(T4) + len(T5) + len(T6) + len(T9))', '"T7", len(T7), "total", len(T2) + len(T3) + len(T4) + len(T5) + len(T6) + len(T9) + len(T7))')
open(f, "w", encoding="utf-8", newline="\n").write(t)
